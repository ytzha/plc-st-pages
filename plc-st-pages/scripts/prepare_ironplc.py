"""Refresh official main per task, then optionally build that task's pinned SHA."""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
import os
from pathlib import Path
import shutil
import subprocess
import sys
import time

from ironplc_support import digest, read_json, tool_home, write_json

URL = "https://github.com/ironplc/ironplc.git"
PACKAGES = ["ironplc-cli", "ironplc-mcp", "ironplc-vm-cli"]
BINARIES = ["ironplcc", "ironplcmcp", "ironplcvm"]


def command(args, cwd=None, env=None):
    return subprocess.run(args, cwd=cwd, env=env, capture_output=True, text=True,
                          encoding="utf-8", errors="replace", check=True, timeout=120).stdout.strip()


def prepare(args):
    home = args.home.resolve()
    home.mkdir(parents=True, exist_ok=True)
    mutex = home / "prepare.lock"
    try:
        handle = mutex.open("x", encoding="utf-8")
    except FileExistsError:
        raise RuntimeError(f"Another preparation may be active. Inspect {mutex}; do not delete a live lock.")
    try:
        handle.write(str(os.getpid()))
        handle.close()
        source = home / "source"
        if not source.exists():
            command(["git", "clone", "--depth", "1", "--branch", "main", URL, str(source)])
        if command(["git", "remote", "get-url", "origin"], source).rstrip("/") != URL:
            raise ValueError("Tool checkout origin is not the official IronPLC repository")
        if command(["git", "status", "--porcelain", "--untracked-files=no"], source):
            raise ValueError("Managed IronPLC source has tracked changes; refusing to overwrite them")
        if args.task_lock.exists():
            lock = read_json(args.task_lock)
            if lock.get("repository") != URL:
                raise ValueError("Existing task lock belongs to a different repository")
            sha = lock["main_sha"]
        else:
            command(["git", "fetch", "--depth", "1", "origin", "main"], source)
            sha = command(["git", "rev-parse", "FETCH_HEAD"], source)
            lock = {"schema": 1, "repository": URL, "main_sha": sha,
                    "refreshed_at": datetime.now(timezone.utc).isoformat(), "home": str(home)}
        command(["git", "checkout", "--detach", sha], source)
        lock["source_path"] = str(source)
        if args.build:
            binary_dir = home / "builds" / sha
            metadata_path = binary_dir / "build.json"
            existing = read_json(metadata_path) if metadata_path.exists() else None
            if (existing and existing.get("main_sha") == sha and existing.get("repository") == URL
                    and set(existing.get("binaries", {})) == set(BINARIES)
                    and all(Path(v["path"]).is_file() and digest(Path(v["path"])) == v["sha256"]
                            for v in existing["binaries"].values())):
                metadata = existing
            else:
                env = os.environ.copy()
                isolated = home / "toolchain"
                cargo = args.cargo or (isolated / "cargo/bin/cargo.exe" if os.name == "nt" else isolated / "cargo/bin/cargo")
                if not cargo.is_file():
                    found = shutil.which("cargo")
                    if not found:
                        raise RuntimeError("Rust/cargo not found. Install an official toolchain; do not use a release binary as main.")
                    cargo = Path(found)
                if (isolated / "rustup").is_dir():
                    env["RUSTUP_HOME"] = str(isolated / "rustup")
                    env["CARGO_HOME"] = str(isolated / "cargo")
                    env["PATH"] = str(cargo.parent) + os.pathsep + env.get("PATH", "")
                binary_dir.mkdir(parents=True, exist_ok=True)
                cmd = [str(cargo), "build", "--release", "--locked"]
                for package in PACKAGES:
                    cmd.extend(["-p", package])
                start = time.monotonic()
                log_path = binary_dir / "build.log"
                with log_path.open("w", encoding="utf-8") as log:
                    result = subprocess.run(cmd, cwd=source / "compiler", env=env, stdout=log,
                                            stderr=subprocess.STDOUT, timeout=args.build_timeout)
                if result.returncode:
                    raise RuntimeError(f"Latest main build failed; no older-version fallback. See {log_path}")
                metadata = {"schema": 1, "main_sha": sha, "repository": URL,
                            "built_at": datetime.now(timezone.utc).isoformat(),
                            "build_seconds": round(time.monotonic() - start, 3),
                            "cargo_version": command([str(cargo), "--version"], env=env),
                            "build_command": cmd, "build_log": str(log_path), "binaries": {}}
                for name in BINARIES:
                    filename = name + (".exe" if os.name == "nt" else "")
                    target = binary_dir / filename
                    shutil.copy2(source / "compiler/target/release" / filename, target)
                    metadata["binaries"][name] = {"path": str(target), "sha256": digest(target)}
                write_json(metadata_path, metadata)
            lock["build"] = metadata
        write_json(args.task_lock.resolve(), lock)
        print(f"Task main SHA: {sha}; build={'ready' if lock.get('build') else 'not requested'}")
        print(args.task_lock.resolve())
    finally:
        if not handle.closed:
            handle.close()
        mutex.unlink(missing_ok=True)


if __name__ == "__main__":
    from simulation_policy import require_simulation_enabled
    require_simulation_enabled()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--home", type=Path, default=tool_home())
    parser.add_argument("--task-lock", type=Path, required=True)
    parser.add_argument("--build", action="store_true", help="Build tools; does not execute any ST")
    parser.add_argument("--cargo", type=Path)
    parser.add_argument("--build-timeout", type=int, default=1800)
    options = parser.parse_args()
    try:
        if options.build_timeout <= 0:
            raise ValueError("Build timeout must be positive")
        prepare(options)
    except (ValueError, RuntimeError, OSError, subprocess.SubprocessError) as exc:
        print(str(exc), file=sys.stderr)
        sys.exit(1)

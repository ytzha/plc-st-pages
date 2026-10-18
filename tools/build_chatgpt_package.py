"""Generate a private ChatGPT plugin from the canonical Skill; no network or install."""
from __future__ import annotations

import argparse
import hashlib
import io
import json
from pathlib import Path
import re
import sys
import zipfile

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "plc-st-pages"
PLUGIN = ROOT / "plugins" / "plc-st-pages"
CATALOG = ROOT / ".agents" / "plugins" / "marketplace.json"
DOCS = ("README.md", "CREATE_IN_CHATGPT.md", "PROJECT_INSTRUCTIONS.txt")


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def json_bytes(value) -> bytes:
    return (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode("utf-8")


def files_under(root: Path) -> dict[str, bytes]:
    result = {}
    for file in sorted(root.rglob("*")):
        if file.is_symlink():
            raise ValueError(f"Symlink not allowed in package: {file}")
        if file.is_file() and "__pycache__" not in file.parts and file.suffix != ".pyc":
            result[file.relative_to(root).as_posix()] = file.read_bytes()
    return result


def check_skill_links(source: dict[str, bytes]) -> None:
    for name, content in source.items():
        if not name.endswith(".md"):
            continue
        for link in re.findall(r"\]\(([^)]+)\)", content.decode("utf-8-sig")):
            if "://" in link or link.startswith("#"):
                continue
            path = link.split("#", 1)[0]
            resolved = (SOURCE / name).parent.joinpath(path).resolve()
            if not resolved.is_relative_to(SOURCE.resolve()) or not resolved.exists():
                raise ValueError(f"Unresolved Skill resource: {name} -> {path}")


def expected_package() -> tuple[dict[str, bytes], bytes, str]:
    source = files_under(SOURCE)
    check_skill_links(source)
    manifest = json.loads((ROOT / "chatgpt" / "plugin.json").read_text(encoding="utf-8"))
    version_match = re.search(r'^  version: "([^"]+)"$', source["SKILL.md"].decode("utf-8"), re.M)
    if not version_match or manifest["version"] != version_match.group(1):
        raise ValueError("Plugin/Skill version mismatch")
    if manifest["name"] != "plc-st-pages" or manifest.get("mcpServers") or manifest.get("hooks"):
        raise ValueError("Expected a skill-only plc-st-pages plugin")
    ext = manifest["extensions"]["com.openai"]
    if set(ext) != {"interface"}:
        raise ValueError("This package must not add tools, hooks or connections")
    version = manifest["version"]
    package = {"plugin.json": json_bytes(manifest)}
    package.update({f"skills/plc-st-pages/{name}": data for name, data in source.items()})
    for name in DOCS:
        package[name] = (ROOT / "chatgpt" / name).read_bytes()

    sections = ["# PLC-st-pages 规则汇编\n\n由同版本Skill源文件生成，用于ChatGPT项目资料或创建插件时阅读。\n"
                "本文件不安装Skill，也不提供编译器；代码示例仅为参考，不是用户程序。\n"
                "本文内参考章节可直接阅读，其他相对资源位于ZIP中的skills/plc-st-pages目录。\n"]
    names = ["SKILL.md", "references/style-examples.md", "references/plc-review.md",
             "references/c-simulation.md", "references/web-execution.md"]
    anchors = {name: "ref-" + re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-") for name in names}
    for name in names:
        def bundle_link(match):
            link = match.group(1)
            if "://" in link or link.startswith("#"):
                return match.group(0)
            target = (SOURCE / name).parent.joinpath(link.split("#", 1)[0]).resolve()
            relative = target.relative_to(SOURCE.resolve()).as_posix()
            rewritten = "#" + anchors[relative] if relative in anchors else "skills/plc-st-pages/" + relative
            return "](" + rewritten + ")"
        content = re.sub(r"\]\(([^)]+)\)", bundle_link, source[name].decode("utf-8-sig"))
        sections.append(f'\n---\n\n<a id="{anchors[name]}"></a>\n\n## 源文件：{name}\n\n' + content)
    package["REFERENCE_BUNDLE.md"] = "".join(sections).encode("utf-8")
    package["SOURCE-MANIFEST.json"] = json_bytes({
        "name": "plc-st-pages", "version": version, "status": "development; not a new release",
        "canonical_source": "plc-st-pages/", "skill_file_count": len(source),
        "skill_files_sha256": {name: digest(data) for name, data in source.items()},
        "payload_files_sha256": {name: digest(data) for name, data in sorted(package.items())},
        "execution_status": {
            "existing_backend": "Windows x64 / MSVC / C17",
            "cloud_backend_added": False, "remote_execution_service_bundled": False,
            "chatgpt_account_install": "not_performed",
            "chatgpt_cloud_c_execution": "not_performed",
            "chatgpt_independent_readback": "not_performed",
            "target_ide_compile": "not_performed", "plc_machine_test": "not_performed"
        }
    })
    catalog = json_bytes({
        "name": "ytzha-plc-tools", "interface": {"displayName": "PLC ST Pages"},
        "plugins": [{"name": "plc-st-pages", "source": "./plugins/plc-st-pages",
                     "policy": {"installation": "AVAILABLE", "authentication": "ON_INSTALL"},
                     "category": "Productivity"}]
    })
    return package, catalog, version


def zip_bytes(package: dict[str, bytes]) -> bytes:
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for name, data in sorted(package.items()):
            info = zipfile.ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            info.compress_type = zipfile.ZIP_DEFLATED
            archive.writestr(info, data)
    return buffer.getvalue()


def write_checked(path: Path, data: bytes) -> None:
    if not path.resolve().is_relative_to(ROOT.resolve()) or path.is_symlink():
        raise ValueError(f"Write outside package repository: {path}")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Check source, generated plugin and ZIP")
    args = parser.parse_args()
    package, catalog, version = expected_package()
    archive_path = ROOT / "dist" / f"plc-st-pages-chatgpt-{version}.zip"
    expected_zip = zip_bytes(package)
    checksum_path = archive_path.with_suffix(".zip.sha256")
    checksum = f"{digest(expected_zip)}  {archive_path.name}\n".encode("ascii")

    if args.check:
        actual = files_under(PLUGIN) if PLUGIN.exists() else {}
        changed = sorted(name for name in set(actual) | set(package) if actual.get(name) != package.get(name))
        if changed:
            raise ValueError("Generated plugin differs: " + ", ".join(changed))
        for path, data in ((CATALOG, catalog), (archive_path, expected_zip), (checksum_path, checksum)):
            if not path.is_file() or path.read_bytes() != data:
                raise ValueError(f"Generated artifact differs: {path.relative_to(ROOT)}")
    else:
        if PLUGIN.exists():
            unexpected = set(files_under(PLUGIN)) - set(package)
            if unexpected:
                raise ValueError("Unexpected generated files; inspect before rebuilding: " + ", ".join(sorted(unexpected)))
        for name, data in package.items():
            write_checked(PLUGIN / name, data)
        write_checked(CATALOG, catalog)
        write_checked(archive_path, expected_zip)
        write_checked(checksum_path, checksum)

    with zipfile.ZipFile(io.BytesIO(expected_zip)) as archive:
        if archive.testzip() is not None:
            raise ValueError("ZIP integrity check failed")
        if {info.filename: archive.read(info) for info in archive.infolist()} != package:
            raise ValueError("ZIP payload mismatch")
    print(json.dumps({"status": "checked" if args.check else "built", "version": version,
                      "skill_files": len(files_under(SOURCE)), "package_files": len(package),
                      "zip": str(archive_path), "sha256": digest(expected_zip)}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (OSError, ValueError, KeyError) as exc:
        print(f"Package validation failed: {exc}", file=sys.stderr)
        raise SystemExit(1)

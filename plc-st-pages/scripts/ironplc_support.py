"""Shared, standard-library-only support for the IronPLC ST test workflow."""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import queue
import subprocess
import threading
import time


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_json(path: Path, value: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def read_json(path: Path) -> dict:
    value = json.loads(path.read_text(encoding="utf-8-sig"))
    if not isinstance(value, dict):
        raise ValueError(f"Expected an object: {path}")
    return value


def task_file(root: Path, relative: str) -> Path:
    if not isinstance(relative, str) or not relative or Path(relative).is_absolute():
        raise ValueError("Task paths must be nonempty relative paths")
    path = (root / relative).resolve()
    if not path.is_relative_to(root.resolve()) or not path.is_file():
        raise ValueError(f"Missing task file or path outside task directory: {relative}")
    return path


def tool_home() -> Path:
    return Path(os.environ.get("PLC_ST_IRONPLC_HOME", str(Path.home() / ".codex/tools/ironplc"))).resolve()


class McpClient:
    """A bounded JSON-lines client. A hard deadline kills the server even mid-scan."""

    def __init__(self, executable: Path, log_dir: Path, timeout: float = 30):
        self.timeout = timeout
        self.sequence = 0
        self.log_dir = log_dir
        log_dir.mkdir(parents=True, exist_ok=True)
        self.stderr = (log_dir / "mcp-stderr.log").open("w", encoding="utf-8")
        self.proc = subprocess.Popen(
            [str(executable)], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
            stderr=self.stderr, text=True, encoding="utf-8", bufsize=1,
            creationflags=subprocess.CREATE_NO_WINDOW if os.name == "nt" else 0,
        )
        self.messages: queue.Queue = queue.Queue()
        self.reader = threading.Thread(target=self._read, daemon=True)
        self.reader.start()
        try:
            self.rpc("initialize", {"protocolVersion": "2024-11-05", "capabilities": {},
                     "clientInfo": {"name": "plc-st-pages", "version": "1.1.5-dev"}})
            self._send({"jsonrpc": "2.0", "method": "notifications/initialized", "params": {}})
        except BaseException:
            self.close()
            raise

    def _read(self):
        try:
            for line in self.proc.stdout:
                self.messages.put(json.loads(line))
        except BaseException as exc:
            self.messages.put(exc)
        finally:
            self.messages.put(EOFError("IronPLC MCP process closed stdout"))

    def _send(self, value):
        self.proc.stdin.write(json.dumps(value, ensure_ascii=False) + "\n")
        self.proc.stdin.flush()

    def rpc(self, method: str, params: dict):
        self.sequence += 1
        request_id = self.sequence
        self._send({"jsonrpc": "2.0", "id": request_id, "method": method, "params": params})
        deadline = time.monotonic() + self.timeout
        while True:
            remaining = deadline - time.monotonic()
            if remaining <= 0:
                self.close()
                raise TimeoutError(f"Hard timeout during {method}")
            try:
                message = self.messages.get(timeout=remaining)
            except queue.Empty:
                self.close()
                raise TimeoutError(f"Hard timeout during {method}") from None
            if isinstance(message, BaseException):
                raise message
            if message.get("id") != request_id:
                if "id" in message and "method" in message:
                    self._send({"jsonrpc": "2.0", "id": message["id"],
                                "error": {"code": -32601, "message": "Client request not supported"}})
                continue
            if "error" in message:
                raise RuntimeError(f"MCP error: {message['error']}")
            return message["result"]

    def call(self, name: str, arguments: dict):
        value = self.rpc("tools/call", {"name": name, "arguments": arguments})
        if value.get("isError"):
            raise RuntimeError(f"IronPLC tool error: {value}")
        for item in value.get("content", []):
            if item.get("type") == "text":
                return json.loads(item["text"])
        raise RuntimeError(f"Missing structured tool result for {name}")

    def close(self):
        if self.proc.poll() is None:
            self.proc.kill()
        self.proc.wait(timeout=10)
        if self.proc.stdin:
            self.proc.stdin.close()
        if self.proc.stdout:
            self.proc.stdout.close()
        self.stderr.close()

    def __enter__(self):
        return self

    def __exit__(self, *_):
        self.close()

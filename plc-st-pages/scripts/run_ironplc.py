"""Compile final ST and run explicit, single-task scan scenarios through IronPLC."""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
import json
import math
from pathlib import Path
import re
import sys
import time
import uuid

from ironplc_support import McpClient, digest, read_json, task_file, write_json


def mask_st(text: str) -> str:
    """Mask strings/comments without moving offsets; only for standalone Action expansion."""
    out = list(text)
    i = 0
    depth = 0
    quote = None
    line_comment = False
    while i < len(text):
        pair = text[i:i + 2]
        ch = text[i]
        if line_comment:
            if ch in "\r\n":
                line_comment = False
            else:
                out[i] = " "
            i += 1
        elif depth:
            if pair == "(*":
                out[i:i + 2] = "  "
                depth += 1
                i += 2
            elif pair == "*)":
                out[i:i + 2] = "  "
                depth -= 1
                i += 2
            else:
                if ch not in "\r\n":
                    out[i] = " "
                i += 1
        elif quote:
            if ch == "$" and i + 1 < len(text):
                out[i:i + 2] = "  "
                i += 2
            elif ch == quote and i + 1 < len(text) and text[i + 1] == quote:
                out[i:i + 2] = "  "
                i += 2
            else:
                if ch not in "\r\n":
                    out[i] = " "
                if ch == quote:
                    quote = None
                i += 1
        elif pair in ("(*", "//"):
            out[i:i + 2] = "  "
            depth = int(pair == "(*")
            line_comment = pair == "//"
            i += 2
        elif ch in "'\"":
            quote = ch
            out[i] = " "
            i += 1
        else:
            i += 1
    if depth or quote:
        raise ValueError("Unterminated ST comment or string in Action adaptation")
    return "".join(out)


def expand_actions(text, actions, load, stack=()):
    used = set()
    expansions = []
    masked = mask_st(text)
    for name, relative in actions.items():
        if not re.fullmatch(r"[^\W\d]\w*", name, flags=re.UNICODE):
            raise ValueError(f"Invalid Action name: {name}")
        expression = re.compile(r"(?m)^([ \t]*)(" + re.escape(name) + r"[ \t]*\([ \t]*\)[ \t]*;)")
        matches = list(expression.finditer(masked))
        remaining = list(masked)
        for match in matches:
            tail = masked[match.end():].split("\n", 1)[0].strip()
            if tail:
                raise ValueError(f"Action call must occupy its own statement line: {name}")
            if name in stack:
                raise ValueError(f"Recursive Action expansion: {stack + (name,)}")
            raw = load(relative)
            if re.search(r"\bVAR(?:_\w+)?\b", mask_st(raw), flags=re.I):
                raise ValueError("Action declarations belong to the parent POU, not to an Action body")
            body, nested_used, nested_map = expand_actions(raw, actions, load, stack + (name,))
            indent = match.group(1)
            replacement = f"(* Action {name}: begin *)\n" + "\n".join(indent + line for line in body.splitlines())
            replacement += f"\n{indent}(* Action {name}: end *)"
            expansions.append((match.start(2), match.end(2), replacement, name, relative))
            used.add(relative)
            used.update(nested_used)
            expansions.extend((None, None, x, None, None) for x in nested_map)
            for i in range(match.start(), match.end()):
                remaining[i] = " "
        if re.search(r"\b" + re.escape(name) + r"\s*\(", "".join(remaining), flags=re.I):
            raise ValueError(f"Only exact, standalone, parameterless Action calls can be expanded: {name}")
    log = []
    for start, end, replacement, name, relative in sorted(
            (x for x in expansions if x[0] is not None), reverse=True):
        log.append({"action": name, "source": relative, "original_offset": start})
        text = text[:start] + replacement + text[end:]
    log.extend(x[2] for x in expansions if x[0] is None)
    return text, used, log


def same(actual, expected):
    if actual is None:
        return False
    if isinstance(expected, dict):
        if set(expected) != {"near", "abs_tol", "basis"} or not expected["basis"]:
            raise ValueError("Floating tolerance needs near, abs_tol and a written basis")
        target, tol = expected["near"], expected["abs_tol"]
        if isinstance(actual, bool) or not isinstance(actual, (int, float)):
            return False
        if not all(isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v)
                   for v in (actual, target, tol)) or tol <= 0:
            raise ValueError("Floating comparisons need finite numbers and a positive tolerance")
        return abs(actual - target) <= tol
    if isinstance(actual, bool) or isinstance(expected, bool):
        return type(actual) is type(expected) and actual == expected
    if isinstance(actual, (int, float)) and isinstance(expected, (int, float)):
        return math.isfinite(actual) and math.isfinite(expected) and actual == expected
    return type(actual) is type(expected) and actual == expected


def run(manifest_path, timeout):
    root = manifest_path.resolve().parent
    manifest = read_json(manifest_path)
    run_dir = root / ".runs" / (datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ") + "-" + uuid.uuid4().hex[:8])
    run_dir.mkdir(parents=True)
    report = {"schema": 1, "status": "incomplete", "manifest": str(manifest_path.resolve()),
              "started_at": datetime.now(timezone.utc).isoformat(), "cases": [], "inputs": {},
              "validation_boundary": "IronPLC ST execution only; not target IDE, PLC or device validation"}
    report["runner"] = {name: digest(Path(__file__).resolve().parent / name)
                        for name in ("run_ironplc.py", "ironplc_support.py")}
    start = time.monotonic()
    checks = 0

    def load(relative):
        p = task_file(root, relative)
        if p.suffix.lower() != ".st":
            raise ValueError(f"Only ST source is executable in this workflow: {relative}")
        report["inputs"][str(p)] = digest(p)
        return p.read_text(encoding="utf-8-sig")

    def track(relative):
        p = task_file(root, relative)
        report["inputs"][str(p)] = digest(p)
        return p

    try:
        if manifest.get("schema") != 1 or not manifest.get("cases") or not manifest.get("sources"):
            raise ValueError("schema=1, nonempty sources and nonempty cases are required")
        if not math.isfinite(timeout) or timeout <= 0:
            raise ValueError("Hard timeout must be finite and positive")
        period = manifest.get("period_ms")
        if type(period) is not int or period < 1 or not manifest.get("period_basis"):
            raise ValueError("First version requires an explicit integer period >=1 ms and its source/basis")
        lock = read_json(track(manifest["toolchain_lock"]))
        build = lock.get("build", {})
        if build.get("main_sha") != lock.get("main_sha") or len(lock.get("main_sha", "")) != 40:
            raise ValueError("Missing build for the task's main SHA; run prepare_ironplc.py --build")
        if build.get("repository") != "https://github.com/ironplc/ironplc.git":
            raise ValueError("Unexpected tool repository")
        for item in build["binaries"].values():
            p = Path(item["path"])
            if not p.is_file() or digest(p) != item["sha256"]:
                raise ValueError(f"Tool binary hash mismatch: {p}")
        report["toolchain"] = lock
        report["period_ms"] = period
        report["period_basis"] = manifest["period_basis"]
        if not manifest.get("final_st"):
            raise ValueError("Explicit final_st snapshots are required")
        if not manifest.get("mapping"):
            raise ValueError("A page/dependency mapping document is required")
        track(manifest["mapping"])
        for path in manifest.get("contracts", []):
            track(path)
        compiled_business = set()
        sources = []
        business_sources = []
        program_pages = None
        adaptations = []
        roles = {"business", "contract", "adapter"}
        for i, entry in enumerate(manifest["sources"]):
            if entry.get("role") not in roles:
                raise ValueError("Source role must be business, contract or adapter")
            if "program_pages" in entry:
                if program_pages is not None or entry["role"] != "business":
                    raise ValueError("Only one business PROGRAM page assembly is supported")
                pages = entry["program_pages"]
                declaration, body = load(pages["declaration"]), load(pages["body"])
                if not re.match(r"\s*PROGRAM\s+\w+", mask_st(declaration), re.I):
                    raise ValueError("Program declaration page must contain the actual PROGRAM header")
                if re.search(r"\bEND_PROGRAM\b", mask_st(declaration + body), re.I):
                    raise ValueError("Split PROGRAM pages must not already contain END_PROGRAM")
                compiled_business.update([pages["declaration"], pages["body"]])
                program_pages = {"declaration": declaration, "body": body, "actions": entry.get("actions", {})}
                content = body
            else:
                content = load(entry["path"])
                if entry["role"] == "business":
                    compiled_business.add(entry["path"])
                    business_sources.append(content)
            if entry.get("actions"):
                content, used, action_map = expand_actions(content, entry["actions"], load)
                compiled_business.update(used)
                adaptations.extend(action_map)
            if "program_pages" in entry:
                program_pages["body"] = content
            else:
                sources.append({"name": f"source_{i:03d}.st", "content": content})
        if set(manifest["final_st"]) != compiled_business:
            raise ValueError("final_st must exactly name the included business pages and expanded Actions")
        for path in manifest["final_st"]:
            track(path)
        report["action_adaptations"] = adaptations
        track(manifest_path.name)
        write_json(run_dir / "manifest.json", manifest)
        write_json(run_dir / "page-mapping.json", {"sources": manifest["sources"], "adaptations": adaptations})
        exe = Path(build["binaries"]["ironplcmcp"]["path"])
        with McpClient(exe, run_dir, timeout) as client:
            options = {"dialect": manifest.get("dialect", "iec61131-3-ed2")}
            supported = client.call("list_options", {})
            write_json(run_dir / "tool-options.json", supported)
            names = set()
            for index, case in enumerate(manifest["cases"]):
                name = case.get("name")
                if not name or name in names:
                    raise ValueError("Case names must be nonempty and unique")
                names.add(name)
                scans = case.get("scans")
                if type(scans) is not int or not 1 <= scans <= 1000 or scans * period > 60000:
                    raise ValueError("Current MCP case limit: 1..1000 scans and <=60000 simulated ms; no silent shortening")
                expectations = case.get("expected", [])
                always = case.get("always", {})
                if not expectations and not always:
                    raise ValueError("Empty assertions are not a test")
                counter = case.get("scan_counter")
                if not counter:
                    raise ValueError("A test-only scalar scan_counter is required")
                watch = {counter, *always.keys(), *case.get("observe", [])}
                wanted = {}
                for item in expectations:
                    scan = item.get("scan")
                    if type(scan) is not int or not 1 <= scan <= scans or not item.get("values"):
                        raise ValueError("Expectations require an in-range scan and nonempty values")
                    for variable, expected in item["values"].items():
                        if (scan, variable) in wanted:
                            raise ValueError("Duplicate assertion")
                        wanted[scan, variable] = expected
                        watch.add(variable)
                if len(watch) > 64:
                    raise ValueError("Current MCP supports at most 64 observed variables per case")
                case_dir = run_dir / f"case_{index:03d}"
                case_dir.mkdir()
                if program_pages is not None:
                    driver = case["driver"]
                    if not isinstance(driver, dict) or set(driver) != {"declarations", "before", "after"}:
                        raise ValueError("PROGRAM tests need declarations/before/after ST driver pages")
                    driver_decl = load(driver["declarations"])
                    before, after = load(driver["before"]), load(driver["after"])
                    body = (program_pages["declaration"] + "\n" + driver_decl + "\n" + before + "\n"
                            + program_pages["body"] + "\n" + after + "\nEND_PROGRAM\n")
                    packaged = sources + [{"name": "program_test_copy.st", "content": body}]
                else:
                    driver_content = load(case["driver"])
                    bindings = case.get("entry_bindings")
                    if not bindings:
                        raise ValueError("FB/function cases need explicit entry_bindings; compiled-but-uncalled code is not a test")
                    driver_mask = mask_st(driver_content)
                    business_mask = "\n".join(mask_st(x) for x in business_sources)
                    for binding in bindings:
                        pou = binding["pou"]
                        if not re.search(r"\b(?:FUNCTION_BLOCK|FUNCTION)\s+" + re.escape(pou) + r"\b", business_mask, re.I):
                            raise ValueError(f"Entry binding names no compiled business POU: {pou}")
                        instance = binding.get("instance")
                        if instance:
                            if not re.search(r"\b" + re.escape(instance) + r"\s*:\s*" + re.escape(pou) + r"\b", driver_mask, re.I):
                                raise ValueError(f"Driver does not declare {instance} as {pou}")
                        callee = instance or pou
                        if not re.search(r"\b" + re.escape(callee) + r"\s*\(", driver_mask, re.I):
                            raise ValueError(f"Driver contains no call to the bound entry: {callee}")
                    packaged = sources + [{"name": "test_driver.st", "content": driver_content}]
                write_json(case_dir / "compiled-sources.json", packaged)
                record = {"name": name, "status": "incomplete", "requested_scans": scans, "assertions": 0}
                report["cases"].append(record)
                common = {"sources": packaged, "options": options}
                checked = client.call("check", common)
                write_json(case_dir / "check.json", checked)
                if not checked.get("ok"):
                    record["stage"] = "check"
                    raise ValueError(f"ST check failed: {name}; inspect check.json")
                compiled = client.call("compile", {**common, "include_bytes": True})
                write_json(case_dir / "compile.json", compiled)
                if not compiled.get("ok") or not compiled.get("container_id"):
                    record["stage"] = "compile"
                    raise ValueError(f"ST compilation failed or unsupported: {name}; inspect compile.json")
                tasks = compiled.get("tasks", [])
                if len(tasks) != 1 or len(compiled.get("programs", [])) != 1:
                    raise ValueError("Only one task and one test PROGRAM are verified by this runner")
                interval = tasks[0].get("interval_ms")
                if interval is not None and interval != period:
                    raise ValueError("Declared task interval differs from the scenario period")
                outcome = client.call("run", {"container_id": compiled["container_id"],
                    "duration_ms": scans * period, "freewheeling_interval_ms": period,
                    "variables": sorted(watch), "trace_outputs": False,
                    **({"limits": case["limits"]} if "limits" in case else {})})
                write_json(case_dir / "run.json", outcome)
                trace = outcome.get("trace", [])
                with (case_dir / "trace.jsonl").open("w", encoding="utf-8") as file:
                    for sample in trace:
                        file.write(json.dumps(sample, ensure_ascii=False) + "\n")
                if not outcome.get("ok") or outcome.get("truncated") or outcome.get("terminated_reason") != "completed":
                    record["stage"] = "run"
                    raise ValueError(f"Run did not complete: {name}; inspect run.json")
                summary = outcome.get("summary", {})
                if len(trace) != scans or sum(summary.get("completed_cycles", {}).values()) != scans or summary.get("interval_ms") != period:
                    raise ValueError(f"Actual trace/cycle count or interval differs: {name}")
                for scan, sample in enumerate(trace, 1):
                    values = sample.get("variables", {})
                    if sample.get("time_ms") != (scan - 1) * period:
                        raise ValueError(f"Unexpected virtual scan time at {name}:{scan}")
                    if set(values) != watch or any(value is None for value in values.values()):
                        raise ValueError(f"Missing or unsupported observation at {name}:{scan}")
                    if type(values[counter]) is not int or values[counter] != scan:
                        raise ValueError(f"Test driver counter differs from actual scan at {name}:{scan}")
                    scan_expected = {v: e for (s, v), e in wanted.items() if s == scan}
                    for variable, expected in list(always.items()) + list(scan_expected.items()):
                        checks += 1
                        record["assertions"] += 1
                        if not same(values.get(variable), expected):
                            report["status"] = "failed"
                            record.update(status="failed", first_difference={"scan": scan,
                                "variable": variable, "expected": expected, "actual": values.get(variable)})
                            raise AssertionError(f"{name}, scan {scan}, {variable}: expected {expected!r}, got {values.get(variable)!r}")
                record["status"] = "passed"
                record["actual_scans"] = scans
                client.call("container_drop", {"container_id": compiled["container_id"]})
        report["status"] = "passed"
    except (Exception,) as exc:
        report["error"] = f"{type(exc).__name__}: {exc}"
    finally:
        report["assertions"] = checks
        report["elapsed_seconds"] = round(time.monotonic() - start, 3)
        report["finished_at"] = datetime.now(timezone.utc).isoformat()
        report_path = run_dir / "report.json"
        write_json(report_path, report)
        write_json(root / "latest-ironplc.json", {"report": str(report_path), "status": report["status"]})
        print(f"{report['status']}: {checks} assertions; {report_path}")
        if report.get("error"):
            print(report["error"], file=sys.stderr)
    return 0 if report["status"] == "passed" else 1


def verify(report_path):
    report = read_json(report_path)
    if report.get("status") != "passed" or report.get("assertions", 0) <= 0 or not report.get("cases"):
        raise ValueError("Report is not a nonempty passing run")
    current_runner = {name: digest(Path(__file__).resolve().parent / name)
                      for name in ("run_ironplc.py", "ironplc_support.py")}
    if report.get("runner") != current_runner:
        raise ValueError("Report is stale or legacy: runner/validator implementation differs")
    if any(c.get("status") != "passed" or c.get("assertions", 0) < 1
           or c.get("actual_scans") != c.get("requested_scans") for c in report["cases"]):
        raise ValueError("Report contains incomplete cases")
    if sum(c["assertions"] for c in report["cases"]) != report["assertions"]:
        raise ValueError("Report assertion counts are inconsistent")
    for path, expected in report["inputs"].items():
        if not Path(path).is_file() or digest(Path(path)) != expected:
            raise ValueError(f"Report is stale; source, scenario, contract or task lock changed: {path}")
    for item in report["toolchain"]["build"]["binaries"].values():
        if not Path(item["path"]).is_file() or digest(Path(item["path"])) != item["sha256"]:
            raise ValueError("Report tool binary changed")
    print("Report still matches all task inputs and the actual tool binaries.")
    return 0


if __name__ == "__main__":
    from simulation_policy import require_simulation_enabled
    require_simulation_enabled()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", nargs="?", type=Path)
    parser.add_argument("--simulation-requested", action="store_true",
                        help="Use only when the user explicitly requested simulation in this task")
    parser.add_argument("--timeout", type=float, default=30, help="Hard per-request subprocess deadline, seconds")
    parser.add_argument("--verify", type=Path, metavar="REPORT")
    args = parser.parse_args()
    try:
        if args.verify:
            sys.exit(verify(args.verify.resolve()))
        if not args.simulation_requested:
            raise ValueError("No ST execution: current-task explicit simulation request is required")
        if not args.manifest:
            raise ValueError("A simulation manifest is required")
        sys.exit(run(args.manifest.resolve(), args.timeout))
    except (ValueError, OSError, KeyError, TypeError) as exc:
        print(str(exc), file=sys.stderr)
        sys.exit(1)

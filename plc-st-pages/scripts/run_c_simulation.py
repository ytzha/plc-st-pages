"""Build/run task-local C17 models. This is a model gate, not an ST interpreter."""
from __future__ import annotations

import argparse
import csv
from datetime import datetime, timezone
import hashlib
import json
import locale
import math
import os
from pathlib import Path
import subprocess
import sys
import time
import uuid

SCHEMA_VERSION = 1
MAX_LOG_BYTES = 64 * 1024 * 1024
FLAGS = ["/nologo", "/TC", "/std:c17", "/utf-8", "/W4", "/WX", "/Od", "/fp:strict"]


class GateError(Exception):
    def __init__(self, code: str, message: str):
        super().__init__(message)
        self.code = code


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def canonical(value) -> str:
    return hashlib.sha256(json.dumps(value, sort_keys=True, ensure_ascii=False,
                                     separators=(",", ":")).encode("utf-8")).hexdigest()


def load_json(path: Path):
    try:
        return json.loads(path.read_text(encoding="utf-8-sig"))
    except (OSError, ValueError) as exc:
        raise GateError("invalid_input", f"Cannot read JSON: {path.name}: {exc}") from None


def local_file(root: Path, name: str) -> Path:
    if not isinstance(name, str) or not name or Path(name).is_absolute():
        raise GateError("invalid_path", "Input paths must be nonempty task-relative paths")
    target = (root / name).resolve()
    if not target.is_relative_to(root) or not target.is_file():
        raise GateError("invalid_path", f"Missing or outside-task input: {name}")
    return target


def comparison_rules(m: dict, key: str, required: bool):
    rules = m.get(key)
    if not isinstance(rules, list) or (required and not rules):
        raise GateError("invalid_manifest", f"{key} needs explicit trace column pairs")
    for rule in rules:
        if not isinstance(rule, dict) or any(not isinstance(rule.get(k), str) or not rule[k]
                                             for k in ("expected", "actual", "type")):
            raise GateError("invalid_manifest", f"Invalid {key} column pair")
        if rule["expected"] == rule["actual"] or rule["type"] not in ("integer", "float", "text"):
            raise GateError("invalid_manifest", "Trace pairs need distinct columns and an explicit type")
        if rule["type"] == "float":
            for key2 in ("abs_tol", "rel_tol"):
                value = rule.get(key2)
                if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value) or value < 0:
                    raise GateError("invalid_manifest", "Float trace pairs need finite justified tolerances")
            if not rule.get("tolerance_basis"):
                raise GateError("invalid_manifest", "State why this floating tolerance is valid")
    return rules


def paths(root: Path, manifest: dict, key: str, required=False) -> list[str]:
    names = manifest.get(key, [])
    if not isinstance(names, list) or len(names) != len(set(names)):
        raise GateError("invalid_manifest", f"{key} must be a unique list")
    if required and not names:
        raise GateError("missing_model", f"{key} cannot be empty")
    for name in names:
        local_file(root, name)
    return names


def nonnegative(value) -> bool:
    return isinstance(value, int) and not isinstance(value, bool) and value >= 0


def require_int(value, low, high, name):
    if not nonnegative(value) or not low <= value <= high:
        raise GateError("invalid_manifest", f"Invalid {name}: expected {low}..{high}")
    return value


def validate_manifest(root: Path, m: dict, phase: str) -> tuple[dict, dict, dict]:
    if not isinstance(m, dict) or m.get("schema_version") != SCHEMA_VERSION:
        raise GateError("invalid_manifest", "Unsupported manifest schema_version")
    unknowns = m.get("critical_unknowns")
    if not isinstance(unknowns, list):
        raise GateError("invalid_manifest", "critical_unknowns must explicitly be a list")
    if unknowns:
        raise GateError("unmodelled_critical_behavior", "Resolve critical_unknowns: " + "; ".join(map(str, unknowns)))
    profile = m.get("profile")
    if not isinstance(profile, dict):
        raise GateError("invalid_manifest", "Missing profile")
    for key in ("target", "software", "type_semantics", "fb_contracts"):
        if not profile.get(key):
            raise GateError("unconfirmed_semantics", f"Profile needs {key}")
    if profile.get("task_model") != "single_cyclic":
        raise GateError("unsupported_task_model", "This version supports an explicit single_cyclic model")
    require_int(profile.get("cycle_us"), 1, 0xFFFFFFFF, "cycle_us")
    require_int(m.get("seed", 1), 1, 0xFFFFFFFF, "seed")
    require_int(m.get("long_scans", 10000), 1, 0xFFFFFFFF, "long_scans")
    cases = m.get("required_cases")
    if not isinstance(cases, list) or not cases or any(not isinstance(c, str) or not c for c in cases):
        raise GateError("empty_tests", "required_cases must contain explicit nonempty case IDs")
    if len(cases) != len(set(cases)):
        raise GateError("invalid_manifest", "Duplicate required case IDs")
    if not isinstance(m.get("baseline_required"), bool):
        raise GateError("invalid_manifest", "baseline_required must explicitly be true or false")
    comparison_rules(m, "scan_comparisons", True)
    comparison_rules(m, "scan_regressions", m["baseline_required"])
    scan_cases = m.get("scan_cases")
    if not isinstance(scan_cases, list) or not scan_cases or len(scan_cases) != len(set(scan_cases)) or not set(scan_cases).issubset(cases):
        raise GateError("invalid_manifest", "scan_cases must name the required cyclic scenarios")
    if m.get("long_case") not in scan_cases:
        raise GateError("invalid_manifest", "long_case must name the long-sequence scan scenario")
    if not isinstance(m.get("trace_inputs"), list) or not m["trace_inputs"] or any(not isinstance(p, str) or not p for p in m["trace_inputs"]):
        raise GateError("invalid_manifest", "trace_inputs needs the injected input columns")
    primary = paths(root, m, "primary_sources", True)
    baseline = paths(root, m, "baseline_sources", m["baseline_required"])
    support = paths(root, m, "support_files", True)
    private = paths(root, m, "private_support_files")
    if not set(private).issubset(support):
        raise GateError("invalid_manifest", "private_support_files must belong to support_files")
    scenarios = paths(root, m, "scenario_files", True)
    if any(Path(p).suffix.lower() != ".c" for p in primary + baseline):
        raise GateError("invalid_manifest", "Model source files must be .c")
    declared = set(primary + baseline + support + scenarios + m.get("readback_sources", []))
    if any(".runs" in Path(name).parts for name in declared):
        raise GateError("invalid_path", "Run output directories cannot contain source inputs")
    for path in root.rglob("*"):
        relative = path.relative_to(root)
        if path.is_file() and path.suffix.lower() in (".c", ".h"):
            if relative.as_posix() not in declared:
                raise GateError("untracked_dependency", f"Register this C/header input before testing: {relative}")
    names = list(dict.fromkeys(primary + baseline + support + scenarios))
    primary_hashes = {name: sha(local_file(root, name)) for name in names}
    core = {
        "runner_sha256": sha(Path(__file__).resolve()),
        "profile": profile, "flags": FLAGS, "primary_sources": primary,
        "baseline_sources": baseline, "baseline_required": m["baseline_required"],
        "support_files": support, "scenario_files": scenarios,
        "required_cases": cases, "seed": m.get("seed", 1),
        "long_scans": m.get("long_scans", 10000), "input_hashes": primary_hashes,
        "scan_comparisons": m["scan_comparisons"], "scan_regressions": m["scan_regressions"],
        "scan_cases": scan_cases, "long_case": m["long_case"], "trace_inputs": m["trace_inputs"],
        "private_support_files": private,
    }
    fingerprint = canonical(core)
    all_hashes = dict(primary_hashes)
    all_hashes["simulation.json"] = sha(root / "simulation.json")
    final_info = {}
    if phase == "final":
        pointer = load_json(root / "latest-primary.json")
        receipt = local_file(root, pointer.get("report", ""))
        if sha(receipt) != pointer.get("sha256"):
            raise GateError("primary_receipt_stale", "Primary receipt hash differs")
        primary_report = load_json(receipt)
        if primary_report.get("status") != "passed" or primary_report.get("phase") != "primary":
            raise GateError("primary_not_verified", "Run a successful primary phase first")
        if primary_report.get("core_fingerprint") != fingerprint:
            raise GateError("primary_receipt_stale", "Primary inputs/contract/runner changed; rerun primary")
        readback = paths(root, m, "readback_sources", True)
        if any(Path(p).suffix.lower() != ".c" for p in readback):
            raise GateError("missing_model", "Readback sources must be .c")
        if {local_file(root, name) for name in readback} & {local_file(root, name) for name in primary + baseline}:
            raise GateError("not_independent", "Readback must be a separate source, not the primary file")
        st_names = paths(root, m, "final_st", True)
        if any(Path(name).suffix.lower() not in (".st", ".scl", ".txt") for name in st_names):
            raise GateError("invalid_manifest", "final_st must contain final ST/text pages, not C sources")
        if {local_file(root, name) for name in st_names} & {local_file(root, name) for name in primary + baseline + readback + private}:
            raise GateError("not_independent", "Final ST cannot be a primary/baseline/readback/private implementation")
        proof_name = m.get("readback_proof")
        proof_path = local_file(root, proof_name)
        proof = load_json(proof_path)
        if proof.get("method") != "independent_context" or not proof.get("context_id"):
            raise GateError("not_independent", "Record the actual independent context identity")
        readback_materials = paths(root, m, "readback_materials", True)
        if not set(readback_materials).issubset(set(support + scenarios + ["simulation.json"])):
            raise GateError("not_independent", "Readback materials must be approved types/contracts/input files")
        if any(Path(name).suffix.lower() == ".c" for name in readback_materials):
            raise GateError("not_independent", "Do not provide C implementations or the test driver to readback")
        if set(readback_materials) & set(private):
            raise GateError("not_independent", "Private implementation/original-source material cannot go to readback")
        expected_materials = set(st_names + readback_materials)
        materials = proof.get("source_materials")
        if not isinstance(materials, list) or len(materials) != len(expected_materials) or set(materials) != expected_materials:
            raise GateError("invalid_proof", "Readback source_materials must name only the approved ST/contract/input materials")
        if proof.get("primary_report_sha256") != sha(receipt):
            raise GateError("readback_stale", "Readback was not tied to the current primary receipt")
        st_hashes = {name: sha(local_file(root, name)) for name in st_names}
        rb_hashes = {name: sha(local_file(root, name)) for name in readback}
        if proof.get("final_st_sha256") != st_hashes:
            raise GateError("readback_stale", "Final ST changed after independent readback")
        if proof.get("readback_sources_sha256") != rb_hashes:
            raise GateError("readback_stale", "Readback source changed after attestation")
        material_hashes = {name: sha(local_file(root, name)) for name in materials}
        if proof.get("source_materials_sha256") != material_hashes:
            raise GateError("readback_stale", "Readback contract/input material changed")
        final_info = {"readback_sources": readback, "readback_materials": readback_materials, "primary_receipt": str(receipt.relative_to(root)),
                      "primary_receipt_sha256": sha(receipt), "readback_context": proof["context_id"]}
        all_hashes.update(st_hashes)
        all_hashes.update(rb_hashes)
        all_hashes[proof_name] = sha(proof_path)
        all_hashes[str(receipt.relative_to(root))] = sha(receipt)
    return core, all_hashes, final_info


def decode(raw: bytes) -> str:
    try:
        return raw.decode("utf-8")
    except UnicodeDecodeError:
        return raw.decode("mbcs" if os.name == "nt" else locale.getpreferredencoding(False), errors="replace")


def stop_tree(process):
    if os.name == "nt":
        subprocess.run(["taskkill", "/PID", str(process.pid), "/T", "/F"],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=False)
    else:
        process.kill()
    try:
        process.wait(timeout=5)
    except subprocess.TimeoutExpired:
        process.kill()


def execute(argv, cwd, env, timeout, stdout_path, stderr_path):
    start = time.monotonic()
    outcome = "exited"
    flags = subprocess.CREATE_NO_WINDOW | subprocess.CREATE_NEW_PROCESS_GROUP if os.name == "nt" else 0
    with stdout_path.open("wb") as out, stderr_path.open("wb") as err:
        process = subprocess.Popen(argv, cwd=cwd, env=env, stdin=subprocess.DEVNULL,
                                   stdout=out, stderr=err, creationflags=flags)
        while process.poll() is None:
            if time.monotonic() - start > timeout:
                outcome = "timeout"
                stop_tree(process)
                break
            if stdout_path.stat().st_size + stderr_path.stat().st_size > MAX_LOG_BYTES:
                outcome = "output_limit"
                stop_tree(process)
                break
            time.sleep(0.05)
        return_code = process.wait()
    if stdout_path.stat().st_size + stderr_path.stat().st_size > MAX_LOG_BYTES:
        outcome = "output_limit"
    for path in (stdout_path, stderr_path):
        path.write_text(decode(path.read_bytes()), encoding="utf-8")
    return {"returncode": return_code, "outcome": outcome,
            "elapsed_seconds": round(time.monotonic() - start, 3)}


def toolchain(vcvars=None):
    if os.name != "nt":
        raise GateError("toolchain_unavailable", "The first tested backend is Windows MSVC; no untested fallback is used")
    if vcvars is None:
        vswhere = Path(os.environ.get("ProgramFiles(x86)", r"C:\Program Files (x86)")) / "Microsoft Visual Studio/Installer/vswhere.exe"
        if not vswhere.is_file():
            raise GateError("toolchain_unavailable", "vswhere not found; supply --vcvars or install the required tools")
        located = subprocess.run([str(vswhere), "-latest", "-products", "*", "-requires",
                                  "Microsoft.VisualStudio.Component.VC.Tools.x86.x64",
                                  "-property", "installationPath"],
                                 capture_output=True, timeout=15, check=False)
        installation = decode(located.stdout).strip()
        if located.returncode or not installation:
            raise GateError("toolchain_unavailable", "MSVC C/C++ tools not found")
        vcvars = Path(installation) / "VC/Auxiliary/Build/vcvars64.bat"
    else:
        vcvars = Path(vcvars).resolve()
    if not vcvars.is_file() or '"' in str(vcvars) or "%" in str(vcvars):
        raise GateError("toolchain_unavailable", "Invalid or missing vcvars64.bat")
    # Capture environment only in memory. Never save or print the complete set output.
    command = f'call "{vcvars}" >nul && set'
    # cmd.exe does not use the native argv backslash-quote rules for its /c body.
    command_line = 'cmd.exe /d /v:off /s /c "' + command + '"'
    process = subprocess.Popen(command_line,
                               stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                               creationflags=subprocess.CREATE_NO_WINDOW)
    try:
        raw, _ = process.communicate(timeout=60)
    except subprocess.TimeoutExpired:
        stop_tree(process)
        raise GateError("toolchain_setup_failed", "MSVC environment initialization timed out") from None
    if process.returncode:
        raise GateError("toolchain_setup_failed", "MSVC environment initialization failed")
    env = dict(os.environ)
    for line in decode(raw).splitlines():
        if "=" in line and not line.startswith("="):
            key, value = line.split("=", 1)
            env[key] = value
    # Enforce the recorded compiler flags; do not inherit implicit extra flags.
    env.pop("CL", None)
    env.pop("_CL_", None)
    tools_dir = env.get("VCToolsInstallDir")
    compiler = Path(tools_dir or "") / "bin/Hostx64/x64/cl.exe"
    if not tools_dir or not compiler.is_file():
        raise GateError("toolchain_unavailable", "Initialized environment did not locate cl.exe")
    info = {"backend": "MSVC", "compiler": str(compiler), "vcvars": str(vcvars),
            "toolset_version": env.get("VCToolsVersion"), "sdk_version": env.get("WindowsSDKVersion"),
            "standard": "C17", "architecture": "x64"}
    return compiler, env, info


def dependencies(root: Path, directory: Path, sources: list[str], hashes: dict, env: dict, readback: list[str], approved_readback: list[str]):
    system_roots = [Path(env["VCToolsInstallDir"]).resolve() / "include",
                    Path(env["WindowsSdkDir"]).resolve() / "Include" / env["WindowsSDKVersion"].rstrip("\\/")]
    declared = {(root / name).resolve() for name in hashes}
    allowed_readback = {(root / name).resolve() for name in readback + approved_readback}
    result = {}
    for source in sources:
        path = directory / (Path(source).name + ".json")
        data = load_json(path).get("Data", {})
        if Path(data.get("Source", "")).resolve() != local_file(root, source) or not isinstance(data.get("Includes"), list):
            raise GateError("invalid_dependencies", "Compiler dependency inventory is missing or invalid")
        for name in data["Includes"]:
            dependency = Path(name).resolve()
            if source in readback and dependency.is_relative_to(root) and dependency not in allowed_readback:
                raise GateError("not_independent", "Readback source includes an unapproved/private implementation")
            if dependency.is_relative_to(root):
                if dependency not in declared or ".runs" in dependency.relative_to(root).parts:
                    raise GateError("untracked_dependency", f"Register the included file: {dependency.relative_to(root)}")
            elif not any(dependency.is_relative_to(base) for base in system_roots):
                raise GateError("external_dependency", "Copy non-toolchain dependencies into the task and register them: " + str(dependency))
            else:
                result[str(dependency)] = sha(dependency)
    return result


def verify_trace(lines: list[str], manifest: dict, phase: str, metrics: dict):
    if len(lines) < 2:
        raise GateError("missing_trace", "A trace header alone does not record any PLC scans")
    reader = csv.DictReader(lines)
    columns = reader.fieldnames or []
    rules = manifest["scan_regressions"] + (manifest["scan_comparisons"] if phase == "final" else [])
    required = {"case", "scan", "time_us", *manifest["trace_inputs"]}
    required.update(rule[key] for rule in rules for key in ("expected", "actual"))
    if len(columns) != len(set(columns)) or not required.issubset(columns):
        raise GateError("invalid_trace", "Trace has missing or duplicate input/state columns")
    counts, previous = {}, {}
    first_difference = None
    for row in reader:
        if None in row or any(value is None or value == "" for value in row.values()):
            raise GateError("invalid_trace", "Trace row has missing/extra cells")
        case = row["case"]
        if case not in manifest["scan_cases"]:
            raise GateError("invalid_trace", "Trace uses an undeclared cyclic scenario")
        scan, time_us = int(row["scan"]), int(row["time_us"])
        if min(scan, time_us) < 0 or (case not in previous and scan != 0):
            raise GateError("invalid_trace", "A cyclic scenario must start at scan zero")
        if case in previous and (scan != previous[case][0] + 1 or time_us != previous[case][1] + manifest["profile"]["cycle_us"]):
            raise GateError("invalid_trace", "Scans or virtual times were skipped/reordered")
        previous[case] = (scan, time_us)
        counts[case] = counts.get(case, 0) + 1
        for rule in rules:
            convert = int if rule["type"] == "integer" else (float if rule["type"] == "float" else str)
            expected, actual = convert(row[rule["expected"]]), convert(row[rule["actual"]])
            if rule["type"] in ("integer", "text"):
                equal = expected == actual
            else:
                equal = math.isfinite(expected) and math.isfinite(actual) and math.isclose(expected, actual, rel_tol=rule["rel_tol"], abs_tol=rule["abs_tol"])
            if not equal and first_difference is None:
                first_difference = {"case": case, "scan": scan, "time_us": time_us,
                                    "field": rule["actual"], "expected": expected, "actual": actual}
    if sum(counts.values()) != metrics["scans"] or not set(manifest["scan_cases"]).issubset(counts):
        raise GateError("missing_trace", "Trace must cover every executed scan and every cyclic scenario")
    if counts[manifest["long_case"]] != manifest["long_scans"]:
        raise GateError("missing_trace", "Long-sequence trace does not match the requested scan count")
    if metrics["regression_checks"] < metrics["scans"] * len(manifest["scan_regressions"]):
        raise GateError("missing_regression", "Regression assertions do not cover all scans")
    if phase == "final" and metrics["comparison_checks"] < metrics["scans"] * len(manifest["scan_comparisons"]):
        raise GateError("missing_comparison", "Readback assertions do not cover all scans")
    return {"rows": sum(counts.values()), "cases": counts, "first_difference": first_difference,
            "regression_fields": len(manifest["scan_regressions"]),
            "comparison_fields": len(manifest["scan_comparisons"]) if phase == "final" else 0}


def metrics_from(stdout: str, manifest: dict, phase: str):
    result_lines = [line[len("PSIM_RESULT "):] for line in stdout.splitlines() if line.startswith("PSIM_RESULT ")]
    if len(result_lines) != 1:
        raise GateError("invalid_metrics", "Executable must emit exactly one PSIM_RESULT JSON record")
    try:
        result = json.loads(result_lines[0])
    except ValueError:
        raise GateError("invalid_metrics", "Invalid PSIM_RESULT JSON") from None
    count_keys = ("checks", "failures", "scans", "regression_checks", "comparison_checks", "long_sequence_scans", "seed")
    if not isinstance(result, dict) or any(not nonnegative(result.get(k)) for k in count_keys):
        raise GateError("invalid_metrics", "Metrics counts must be nonnegative integers")
    cases = result.get("cases")
    if not isinstance(cases, list) or not cases:
        raise GateError("empty_tests", "No cases actually executed")
    if any(not isinstance(c, dict) or not isinstance(c.get("id"), str)
           or not c["id"] or not nonnegative(c.get("checks"))
           or not nonnegative(c.get("failures")) for c in cases):
        raise GateError("invalid_metrics", "Invalid per-case metrics")
    ids = [c["id"] for c in cases]
    if len(ids) != len(set(ids)):
        raise GateError("invalid_metrics", "Duplicate executed case IDs")
    if not set(manifest["required_cases"]).issubset(ids):
        raise GateError("missing_cases", "Required directed cases were not all executed")
    if result["checks"] == 0 or any(c["checks"] == 0 for c in cases):
        raise GateError("empty_tests", "Zero-assertion cases cannot pass")
    if sum(c["checks"] for c in cases) != result["checks"] or sum(c["failures"] for c in cases) != result["failures"]:
        raise GateError("invalid_metrics", "Case totals differ from session totals")
    if result["seed"] != manifest.get("seed", 1):
        raise GateError("invalid_metrics", "Reported random seed differs from requested seed")
    if result["long_sequence_scans"] != manifest.get("long_scans", 10000):
        raise GateError("missing_cases", "Long sequence was shortened or not run")
    if result["scans"] < result["long_sequence_scans"]:
        raise GateError("invalid_metrics", "Invalid scan counts")
    if manifest["baseline_required"] and result["regression_checks"] == 0:
        raise GateError("missing_regression", "No original-behavior regression checks executed")
    if phase == "final" and result["comparison_checks"] == 0:
        raise GateError("missing_comparison", "No ST readback model comparison executed")
    if phase == "primary" and result["comparison_checks"] != 0:
        raise GateError("invalid_metrics", "Primary phase must precede readback comparison")
    return result


def save_report(root: Path, out: Path, report: dict):
    report_path = out / "report.json"
    report_path.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    lines = [f"# C simulation: {report['status']}", "",
             f"- Phase: {report['phase']}", f"- Gate: {report.get('error_code', 'passed')}",
             f"- Message: {report.get('message', '')}", "",
             "C model tests and readback comparison do not constitute target IDE compilation or machine validation."]
    if report.get("metrics"):
        data = report["metrics"]
        lines += ["", f"- Checks: {data['checks']}; failures: {data['failures']}",
                  f"- Scans: {data['scans']}; seed: {data['seed']}",
                  f"- First failure: {json.dumps(data.get('first_failure'), ensure_ascii=False)}"]
    lines += ["", "Re-run:", "", report["rerun_command"]]
    (out / "summary.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    pointer = {"report": report_path.relative_to(root).as_posix(), "sha256": sha(report_path)}
    (root / f"latest-{report['phase']}.json").write_text(json.dumps(pointer, indent=2), encoding="utf-8")
    return report_path


def verify_report(root: Path, report_path: Path):
    report = load_json(report_path)
    if report.get("status") != "passed" or report.get("phase") != "final":
        raise GateError("not_verified", "Only a passed final report can authorize final ST delivery")
    if report.get("runner_sha256") != sha(Path(__file__).resolve()):
        raise GateError("report_stale", "Runner changed after verification")
    hashes = report.get("source_hashes")
    if not isinstance(hashes, dict) or not hashes:
        raise GateError("report_stale", "Report has no source hashes")
    for name, expected in hashes.items():
        if sha(local_file(root, name)) != expected:
            raise GateError("report_stale", f"Verified input changed: {name}")
    for name, expected in report.get("system_dependencies_sha256", {}).items():
        if not Path(name).is_file() or sha(Path(name)) != expected:
            raise GateError("report_stale", "Compiler/SDK included header changed")
    # Revalidate the receipt/proof structure, not just individual file bytes.
    manifest = load_json(root / "simulation.json")
    core, _, _ = validate_manifest(root, manifest, "final")
    if report.get("core_fingerprint") != canonical(core):
        raise GateError("report_stale", "Core model profile changed")
    return report


def run(args):
    root = Path(args.task_dir).resolve()
    if not root.is_dir():
        raise GateError("invalid_path", "Task directory does not exist")
    if args.check_report:
        verified = verify_report(root, Path(args.check_report).resolve())
        print(json.dumps({"status": "verified_current", "phase": verified["phase"],
                          "target_ide_compile": "not_performed"}, ensure_ascii=False))
        return 0
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S") + "-" + args.phase + "-" + uuid.uuid4().hex[:6]
    out = root / ".runs" / stamp
    out.mkdir(parents=True, exist_ok=False)
    report = {
        "schema_version": SCHEMA_VERSION, "status": "blocked", "phase": args.phase,
        "created_at_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "task_dir": str(root), "runner_sha256": sha(Path(__file__).resolve()),
        "target_ide_compile": "not_performed", "machine_test": "not_performed",
        "c_model_passed": False, "st_readback_model_consistent": None,
        "compile_timeout_seconds": args.compile_timeout, "run_timeout_seconds": args.run_timeout,
        "rerun_command": subprocess.list2cmdline([sys.executable, str(Path(__file__).resolve()),
                                                 str(root), "--phase", args.phase,
                                                 "--compile-timeout", str(args.compile_timeout),
                                                 "--run-timeout", str(args.run_timeout)]
                                                + (["--vcvars", args.vcvars] if args.vcvars else [])),
    }
    manifest = None
    try:
        manifest = load_json(root / "simulation.json")
        core, all_hashes, final_info = validate_manifest(root, manifest, args.phase)
        report.update(profile=core["profile"], source_hashes=all_hashes,
                      core_fingerprint=canonical(core), readback=final_info)
        sources = list(dict.fromkeys(core["primary_sources"] + core["baseline_sources"]
                                     + final_info.get("readback_sources", [])))
        stems = [Path(name).stem.lower() for name in sources]
        if len(stems) != len(set(stems)):
            raise GateError("invalid_manifest", "Use unique .c basenames to avoid object-file collisions")
        compiler, env, info = toolchain(args.vcvars)
        report["compiler"] = info
        if args.phase == "final":
            receipt = load_json(root / final_info["primary_receipt"])
            if receipt.get("compiler") != info:
                raise GateError("primary_receipt_stale", "Compiler/SDK changed; rerun primary and readback")
        executable = out / "simulation.exe"
        deps_dir = out / "dependencies"
        deps_dir.mkdir()
        argv = [str(compiler)] + FLAGS + [
            f"/DPSIM_WITH_READBACK={1 if args.phase == 'final' else 0}",
            f"/DPSIM_CYCLE_US={core['profile']['cycle_us']}",
            "/I" + str(root), "/Fo" + str(out) + os.sep, "/Fe" + str(executable),
            "/sourceDependencies", str(deps_dir),
        ] + [str(local_file(root, name)) for name in sources]
        report["compile_command"] = subprocess.list2cmdline(argv)
        compiled = execute(argv, out, env, args.compile_timeout, out / "compile.stdout.log", out / "compile.stderr.log")
        report["compile"] = compiled
        if compiled["outcome"] != "exited":
            raise GateError("compile_" + compiled["outcome"], "Compilation did not complete")
        if compiled["returncode"] != 0 or not executable.is_file():
            raise GateError("compile_failed", "C compilation/link failed; see compile logs")
        system_hashes = dependencies(root, deps_dir, sources, all_hashes, env, final_info.get("readback_sources", []), final_info.get("readback_materials", []))
        report["system_dependencies_sha256"] = system_hashes
        if args.phase == "final":
            original_dependencies = receipt.get("system_dependencies_sha256", {})
            if any(system_hashes.get(name) != digest for name, digest in original_dependencies.items()):
                raise GateError("primary_receipt_stale", "Compiler/SDK header inputs changed; rerun primary")
        executed = execute([str(executable), "--seed", str(core["seed"]), "--long-scans", str(core["long_scans"])],
                           out, env, args.run_timeout, out / "run.stdout.log", out / "run.stderr.log")
        report["execute"] = executed
        stdout = (out / "run.stdout.log").read_text(encoding="utf-8")
        raw_results = [line[len("PSIM_RESULT "):] for line in stdout.splitlines() if line.startswith("PSIM_RESULT ")]
        if len(raw_results) == 1:
            try:
                partial = json.loads(raw_results[0])
                if isinstance(partial, dict) and all(nonnegative(partial.get(k)) for k in ("checks", "failures", "scans", "seed")):
                    report["metrics"] = partial
            except ValueError:
                pass
        trace = [line[len("PSIM_TRACE "):] for line in stdout.splitlines() if line.startswith("PSIM_TRACE ")]
        (out / "trace.csv").write_text("\n".join(trace) + ("\n" if trace else ""), encoding="utf-8")
        if executed["outcome"] != "exited":
            raise GateError("run_" + executed["outcome"], "C model run did not complete")
        try:
            metrics = metrics_from(stdout, manifest, args.phase)
            report["metrics"] = metrics
        except GateError:
            if executed["returncode"] != 0:
                raise GateError("runtime_failed", "C model exited unsuccessfully; see run logs") from None
            raise
        report["trace_verification"] = verify_trace(trace, manifest, args.phase, metrics)
        if executed["returncode"] != 0 or metrics["failures"] != 0 or report["trace_verification"]["first_difference"] is not None:
            raise GateError("test_failed", "C assertions/model comparison failed")
        for name, expected in all_hashes.items():
            if sha(local_file(root, name)) != expected:
                raise GateError("input_changed_during_run", f"Input changed while tests ran: {name}")
        report.update(status="passed", message="C model gate passed",
                      c_model_passed=True, st_readback_model_consistent=True if args.phase == "final" else None)
    except GateError as exc:
        report.update(status="failed" if "compile" in report or "execute" in report else "blocked",
                      error_code=exc.code, message=str(exc))
    except (OSError, subprocess.SubprocessError, ValueError, TypeError, KeyError) as exc:
        report.update(status="failed", error_code="runner_error", message=f"{type(exc).__name__}: {exc}")
    path = save_report(root, out, report)
    print(json.dumps({"status": report["status"], "phase": args.phase, "report": str(path),
                      "error_code": report.get("error_code"), "message": report["message"],
                      "checks": report.get("metrics", {}).get("checks"),
                      "first_failure": report.get("metrics", {}).get("first_failure")}, ensure_ascii=False))
    return 0 if report["status"] == "passed" else 1


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("task_dir")
    parser.add_argument("--phase", choices=("primary", "final"), default="final")
    parser.add_argument("--vcvars")
    parser.add_argument("--compile-timeout", type=float, default=60.0)
    parser.add_argument("--run-timeout", type=float, default=30.0)
    parser.add_argument("--check-report")
    args = parser.parse_args()
    if not math.isfinite(args.compile_timeout) or not math.isfinite(args.run_timeout) or args.compile_timeout <= 0 or args.run_timeout <= 0:
        parser.error("Timeouts must be positive")
    try:
        return run(args)
    except GateError as exc:
        print(json.dumps({"status": "blocked", "error_code": exc.code, "message": str(exc)}, ensure_ascii=False))
        return 1


if __name__ == "__main__":
    from simulation_policy import require_simulation_enabled
    require_simulation_enabled()
    sys.exit(main())

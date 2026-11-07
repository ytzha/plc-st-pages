"""Actual ST execution plus rejection tests; capability gaps are reported, never hidden."""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import shutil
import subprocess
import sys
import time
import uuid

from ironplc_support import read_json, write_json


def acceptance(args):
    start = time.monotonic()
    scripts = Path(__file__).resolve().parent
    fixtures = scripts.parent / "assets/ironplc"
    out = args.output.resolve() / (datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ") + "-" + uuid.uuid4().hex[:8])
    out.mkdir(parents=True)
    results = {"schema": 1, "runner_gates": [], "positive_features": [], "capability_probes": [],
               "main_sha": read_json(args.toolchain_lock)["main_sha"],
               "boundary": "Actual IronPLC only; no C model, target IDE, PLC or hardware execution"}

    def copy(group, name):
        dest = out / name
        shutil.copytree(fixtures / group, dest)
        shutil.copy2(args.toolchain_lock, dest / "toolchain.json")
        return dest

    def execute(dest, timeout=20, authorized=True):
        cmd = [sys.executable, str(scripts / "run_ironplc.py"), str(dest / "simulation.json"),
               "--timeout", str(timeout)]
        if authorized:
            cmd.append("--simulation-requested")
        begin = time.monotonic()
        proc = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", timeout=timeout + 20)
        (dest / "runner-output.log").write_text(proc.stdout + proc.stderr, encoding="utf-8")
        pointer = dest / "latest-ironplc.json"
        report = read_json(Path(read_json(pointer)["report"])) if pointer.exists() else {}
        result = {"name": dest.name, "exit": proc.returncode, "status": report.get("status", "not_executed"),
                  "seconds": round(time.monotonic() - begin, 3), "assertions": report.get("assertions", 0),
                  "report": read_json(pointer)["report"] if pointer.exists() else None,
                  "error": report.get("error", proc.stderr.strip())}
        print(f"{dest.name}: {result['status']} ({result['seconds']}s)", flush=True)
        return result

    def mutate(name, edit, expected="reject", group="scalar-handshake", timeout=20):
        dest = copy(group, name)
        p = dest / "simulation.json"
        manifest = read_json(p)
        edit(dest, manifest)
        write_json(p, manifest)
        result = execute(dest, timeout)
        result["gate_passed"] = result["exit"] != 0 and result["status"] != "passed"
        if expected == "assertion":
            result["gate_passed"] = result["gate_passed"] and result["status"] == "failed"
        results["runner_gates"].append(result)
        return dest, result

    for group in ["scalar-handshake", "program-timing", "program-numeric", "program-actions", "program-feedback"]:
        results["positive_features"].append(execute(copy(group, "positive_" + group)))
    for group in ["sequence", "numeric", "dependency-feedback"]:
        # These are full original FB samples. A failure is retained as a capability gap,
        # not replaced by the separate PROGRAM samples above.
        results["capability_probes"].append(execute(copy(group, "capability_" + group)))

    mutate("empty_tests", lambda d, m: m.update(cases=[]))
    mutate("empty_assertions", lambda d, m: m["cases"][0].update(expected=[]))
    mutate("missing_final_page", lambda d, m: m.update(final_st=[]))
    mutate("wrong_expected", lambda d, m: m["cases"][0]["expected"][0]["values"].update({"Test.iResult": 999}), "assertion")
    mutate("conflicting_always", lambda d, m: m["cases"][0].update(always={"Test.xDone": True}), "assertion")
    mutate("unsupported_observation", lambda d, m: m["cases"][0].update(observe=["Test.uut"]))
    mutate("oversized_case", lambda d, m: m["cases"][0].update(scans=1001))
    mutate("sample_truncation", lambda d, m: m["cases"][0].update(limits={"max_samples": 2}))
    mutate("missing_period", lambda d, m: m.pop("period_ms"))

    def change_business(dest, manifest):
        p = dest / "final/counter_job.st"
        p.write_text(p.read_text(encoding="utf-8").replace("iCount = 3", "iCount = 2"), encoding="utf-8")
    mutate("mutated_completion_condition", change_business, "assertion")

    def change_order(dest, manifest):
        p = dest / "final/parent_body.st"
        p.write_text(p.read_text(encoding="utf-8").replace("actRecord();\niValue := iValue + 10;",
                     "iValue := iValue + 10;\nactRecord();"), encoding="utf-8")
    mutate("mutated_action_order", change_order, "assertion", "program-actions")

    def no_call(dest, manifest):
        p = dest / "tests/held.st"
        p.write_text(p.read_text(encoding="utf-8").replace("uut(xExecute := xCmd, xReset := FALSE);", ""), encoding="utf-8")
    mutate("declared_but_uncalled", no_call)

    def syntax_error(dest, manifest):
        p = dest / "final/counter_job.st"
        p.write_text(p.read_text(encoding="utf-8").replace("iStep : INT;", "iStep : MissingType;"), encoding="utf-8")
    mutate("invalid_type", syntax_error)

    def infinite(dest, manifest):
        (dest / "final/parent_body.st").write_text("WHILE TRUE DO\n iValue := iValue + 1;\nEND_WHILE;\n", encoding="utf-8")
        manifest["sources"][0].pop("actions")
        manifest["final_st"].remove("final/actRecord.st")
    mutate("single_scan_infinite_loop", infinite, group="program-actions", timeout=2)

    chinese = copy("scalar-handshake", "capability_chinese_identifier")
    p = chinese / "final/counter_job.st"
    p.write_text(p.read_text(encoding="utf-8").replace("iStep", "i流程步"), encoding="utf-8")
    for p in (chinese / "tests").glob("*.st"):
        p.write_text(p.read_text(encoding="utf-8").replace("uut.iStep", "uut.i流程步"), encoding="utf-8")
    results["capability_probes"].append(execute(chinese))

    no_auth = execute(copy("scalar-handshake", "no_current_task_request"), authorized=False)
    no_auth["gate_passed"] = no_auth["exit"] != 0 and no_auth["status"] == "not_executed"
    results["runner_gates"].append(no_auth)

    # Actual boundary run: one VM, 1000 scans. No restarting to fake continuity.
    long = copy("scalar-handshake", "boundary_1000_scans")
    m = read_json(long / "simulation.json")
    m["cases"] = [m["cases"][0]]
    m["cases"][0]["scans"] = 1000
    m["cases"][0]["expected"].append({"scan": 1000, "values": {"Test.xDone": False, "Test.iResult": 9, "Test.iObservedStep": 0}})
    write_json(long / "simulation.json", m)
    results["positive_features"].append(execute(long))

    # Fresh report succeeds, source mutation fails, and legacy validator reports fail.
    positive = results["positive_features"][0]
    report_path = Path(positive["report"])
    fresh = subprocess.run([sys.executable, str(scripts / "run_ironplc.py"), "--verify", str(report_path)], capture_output=True, text=True)
    results["runner_gates"].append({"name": "fresh_report", "gate_passed": fresh.returncode == 0})
    business = report_path.parents[2] / "final/counter_job.st"
    original = business.read_bytes()
    business.write_bytes(original + b"\n(* final ST changed after test *)\n")
    stale = subprocess.run([sys.executable, str(scripts / "run_ironplc.py"), "--verify", str(report_path)], capture_output=True, text=True)
    business.write_bytes(original)
    results["runner_gates"].append({"name": "stale_final_st", "gate_passed": stale.returncode != 0})
    legacy = read_json(report_path)
    legacy.pop("runner", None)
    write_json(out / "legacy-report.json", legacy)
    old = subprocess.run([sys.executable, str(scripts / "run_ironplc.py"), "--verify", str(out / "legacy-report.json")], capture_output=True, text=True)
    results["runner_gates"].append({"name": "old_runner_report", "gate_passed": old.returncode != 0})

    results["runner_gates_passed"] = all(x["gate_passed"] for x in results["runner_gates"])
    results["supported_feature_tests_passed"] = all(x["status"] == "passed" for x in results["positive_features"])
    results["tool_capability_gaps"] = [x["name"] for x in results["capability_probes"] if x["status"] != "passed"]
    results["all_feature_groups_passed"] = results["supported_feature_tests_passed"] and not results["tool_capability_gaps"]
    results["elapsed_seconds"] = round(time.monotonic() - start, 3)
    write_json(out / "acceptance.json", results)
    print(json.dumps({k: results[k] for k in ["runner_gates_passed", "supported_feature_tests_passed", "tool_capability_gaps", "elapsed_seconds"]}, ensure_ascii=False))
    print(out / "acceptance.json")
    return 0 if results["runner_gates_passed"] and results["supported_feature_tests_passed"] else 1


if __name__ == "__main__":
    from simulation_policy import require_simulation_enabled
    require_simulation_enabled()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--toolchain-lock", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--simulation-requested", action="store_true")
    options = parser.parse_args()
    if not options.simulation_requested:
        parser.error("Explicit current-task simulation request required")
    sys.exit(acceptance(options))

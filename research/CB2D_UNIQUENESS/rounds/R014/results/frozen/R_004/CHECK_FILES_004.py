"""Stage-004 artifact freeze. Do not rerun after FREEZE_004 exists."""
from pathlib import Path
import ast, datetime, hashlib, json, time

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "results/R014_R"
assert not (OUT / "FREEZE_004.json").exists(), "Preserve frozen 004 bytes"
def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def read_json(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))
clock = read_json(ROOT / "input/RUN_CLOCK.json")
assert time.time() < clock["hard_end_epoch"]
read_specs = [
    ("input/USER_REQUEST.md", "Complete current authorization"),
    ("input/TASK.md", "Complete current contract"),
    ("input/MATHEMATICAL_TARGETS.md", "Complete fixed targets and unaccepted interfaces"),
    ("input/SOURCE_MAP.json", "Complete source map; no linked source presumed read"),
    ("input/RUN_CLOCK.json", "Complete clock; activation/deadline preserved"),
    ("input/PROJECT_BINDING.json", "Complete original identity"),
    ("data/cb2d/CB2D-R001-20261016.md", "Complete original problem"),
    ("input/coordinator/COORDINATOR_FULL_SOURCE_SYMBOL_010.md", "Complete; full carrying reconstruction"),
    ("input/coordinator/COORDINATOR_SYMBOL_CERTIFICATE_012.md", "Complete; full carrying reconstruction"),
    ("input/coordinator/coordinator_probe_010/ACTUAL_SOURCE_SYMBOL.json", "Complete; uncertified diagnostic only"),
    ("input/coordinator/coordinator_certificate_012/SYMBOL_CONTOUR_CERTIFICATE.json", "All records parsed and all mathematical fields compared; exact endpoints/radii/crossings audited; initial raw display truncated"),
    ("input/coordinator/certificate_scripts/certify_symbol_011.py", "Complete source read; preserved failure, not executed"),
    ("input/coordinator/certificate_scripts/certify_symbol_012.py", "Complete source read; only a path-adapted copy executed"),
    ("input/coordinator/certificate_scripts/SYMBOL_CERTIFICATE_011_FAILURE_AND_012_REPAIR.json", "Complete failure and repair receipt"),
    ("input/inbox/C_002/PERSONAL_CONSTRUCTION_002.md", "Complete with missing initial display segment recovered; carrying audit limited to source conventions, explicit series and exact two-field equation"),
    ("results/R014_R/RESULT_003.md", "Complete scope preservation read"),
    ("results/R014_R/STATE_DELTA_003.json", "Complete scope preservation read")
]
expected = {
    "input/coordinator/COORDINATOR_FULL_SOURCE_SYMBOL_010.md": "9835565bd271f44647988c4cfa1c578f2fb6e5302d085375ce9a0f95e19a1f63",
    "input/coordinator/COORDINATOR_SYMBOL_CERTIFICATE_012.md": "308ddd1f1e1fcdad616cd0b22f71f4b0dafa4251ae8d66f72e2e099422da06bd",
    "input/coordinator/coordinator_probe_010/ACTUAL_SOURCE_SYMBOL.json": "f3a5eaa20cb35ef3bcfbf8f54c4d620b1f91167df767fe40bca8cc3f5c499ea9",
    "input/coordinator/coordinator_certificate_012/SYMBOL_CONTOUR_CERTIFICATE.json": "f0cf0230d6bc39cd292034839d94c95c1a6aaf4dfee9bc34b19c74041a2f9b14",
    "input/coordinator/certificate_scripts/certify_symbol_011.py": "2460187bf51a2a4620e4c007dd9f90ae7f902767b730e878b691da1ae60ad885",
    "input/coordinator/certificate_scripts/certify_symbol_012.py": "191452e72dae8524965c3d972c1dbf7c19c6afb3aedc6f2c5c68985f502878ad",
    "input/coordinator/certificate_scripts/SYMBOL_CERTIFICATE_011_FAILURE_AND_012_REPAIR.json": "7a2c59ee66d4298c2ff72274aa93d843d39f1c861c9f0399a171d2753dad9ac8",
    "input/inbox/C_002/PERSONAL_CONSTRUCTION_002.md": "425cd4e4a54098f64aff52da59db3857d2b72849adc38df5be36b16b3f050f97",
    "data/cb2d/CB2D-R001-20261016.md": "6b867320266349f2107825a4e83cdd26d1d25988263598c7ec4fb47976f3f876"
}
index = []
for name, scope in read_specs:
    p = ROOT / name
    data = p.read_bytes()
    value = sha(p)
    if name in expected:
        assert value == expected[name], name
    row = {"path": name, "bytes": len(data), "sha256": value, "read_scope": scope}
    if name.endswith(".py"):
        row["raw_CRLF_count"] = data.count(b"\r\n")
        row["raw_LF_not_CRLF_count"] = data.count(b"\n")-data.count(b"\r\n")
    index.append(row)
(OUT / "READ_INDEX_004.json").write_text(json.dumps(index, indent=2)+"\n", encoding="utf-8")

checks = []
for old in read_json(OUT / "PRESERVATION_BASELINE_004.json"):
    p = ROOT / old["path"]
    assert p.stat().st_size == old["bytes"] and sha(p) == old["sha256"], old["path"]
    checks.append({"check": "old_file_preserved", "path": old["path"], "sha256": old["sha256"]})
binding = read_json(OUT / "FIRST_REPORT_BINDING_004.json")
assert sha(ROOT / binding["path"]) == binding["sha256"] == "b0e0af715f54eeacba3670f3c27529d8fa5d99973e3f8d27bac29179b4117ffd"
assert binding["before_any_repair_or_reproduction"]
checks.append({"check": "first_report_binding_and_order", "pass": True})
adapt = read_json(OUT / "REPRODUCTION_PATH_CHANGES_004.json")
orig = (ROOT / adapt["original_path"]).read_bytes()
changed = (ROOT / adapt["reproduction_path"]).read_bytes()
reversed_bytes = changed
for change in adapt["changes"]:
    old, new = change["old"].encode("utf-8"), change["new"].encode("utf-8")
    assert reversed_bytes.count(new) == 1
    reversed_bytes = reversed_bytes.replace(new, old)
assert reversed_bytes == orig
assert sha(ROOT / adapt["original_path"]) == adapt["original_sha256"]
assert sha(ROOT / adapt["reproduction_path"]) == adapt["reproduction_sha256"]
checks.append({"check": "path_only_adaptation_exact_byte_roundtrip", "pass": True})
assert read_json(OUT / "REPRODUCTION_RUN_004.json")["exit_code"] == 0
audit_run = read_json(OUT / "EXACT_ENDPOINT_RUN_004.json")
assert audit_run["exit_code"] == 0
assert audit_run["script_sha256"] == sha(OUT / "audit_certificate_004.py")
audit = read_json(OUT / "EXACT_ENDPOINT_AUDIT_004.json")
assert audit["reproduction_mathematical_fields_identical"]
assert audit["value_nodes_enclosed"] == 16385 and audit["derivative_nodes_enclosed"] == 16384
assert audit["symbol_winding"] == 6 and audit["polygon_winding"] == 86
assert audit["strict_minimum_margin_exact"] == "4536614649359799/2251799813685248"
checks.append({"check": "executed_reproduction_and_exact_audit_receipts", "pass": True})
for p in OUT.rglob("*"):
    if not p.is_file() or not ("004" in p.name or "reproduction_004" in p.parts):
        continue
    if p.suffix == ".json":
        read_json(p)
    if p.suffix == ".py":
        ast.parse(p.read_text(encoding="utf-8"))
state = read_json(OUT / "STATE_DELTA_004.json")
assert state["verdict"] == "CHECKPOINT"
assert all(state["terminal"][key] == "ABSENT" for key in ("U", "B", "N"))
assert state["operations"]["round_closed"] is False
assert clock["hard_end_utc"].startswith("2026-10-20T21:03:52")
checks.append({"check": "artifact_syntax_terminal_scope_and_unchanged_deadline", "pass": True})
receipt = {
    "at_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
    "all_checks_passed": True,
    "checks": checks,
    "old_files_preserved": len(read_json(OUT / "PRESERVATION_BASELINE_004.json")),
    "exact_input_versions_checked": len(expected),
    "checks_are_not_whole_problem_verification": True
}
(OUT / "ARTIFACT_CHECKS_004.json").write_text(json.dumps(receipt, indent=2)+"\n", encoding="utf-8")
freeze = {
    "frozen_at_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
    "stage": "004",
    "verdict": "CHECKPOINT",
    "first_report_sha256": sha(OUT / "FIRST_REPORT_004.md"),
    "challenge_sha256": sha(OUT / "SYMBOL_CERTIFICATE_CHALLENGE_004.md"),
    "result_sha256": sha(OUT / "RESULT_004.md"),
    "hard_end_utc": clock["hard_end_utc"],
    "before_deadline": time.time() < clock["hard_end_epoch"],
    "all_001_002_003_files_preserved": True,
    "active_child_models": 0,
    "remaining_reproduction_processes": 0,
    "round_closed": False,
    "review_boundary": "Participating coordinator check plus separately identified R author endpoint audit; no two-fresh or terminal acceptance"
}
(OUT / "FREEZE_004.json").write_text(json.dumps(freeze, indent=2)+"\n", encoding="utf-8")
files = sorted(p for p in OUT.rglob("*") if p.is_file()
               and ("004" in p.name or "reproduction_004" in p.parts)
               and p.name != "CHECKSUMS_004.sha256")
manifest = "".join(sha(p)+"  "+p.relative_to(OUT).as_posix()+"\n" for p in files)
(OUT / "CHECKSUMS_004.sha256").write_text(manifest, encoding="ascii")
for line in manifest.splitlines():
    digest, name = line.split("  ", 1)
    assert sha(OUT / name) == digest
print(json.dumps({"frozen": True, "payload_files": len(files),
                  "payload_bytes": sum(p.stat().st_size for p in files),
                  "checks": len(checks), "old_preserved": receipt["old_files_preserved"],
                  "manifest_sha256": sha(OUT / "CHECKSUMS_004.sha256"),
                  "challenge_sha256": freeze["challenge_sha256"]}), flush=True)

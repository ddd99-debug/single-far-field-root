"""Exact C003 record checks and stage-005 artifact freeze.

This is supporting finite record verification, not an all-tail proof or
an unrestricted range/coercivity calculation. Do not rerun after freeze.
"""
from pathlib import Path
from fractions import Fraction as F
import ast, datetime, hashlib, json, math, time

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "results/R014_R"
IN = ROOT / "input/inbox/C_003"
assert not (OUT / "FREEZE_005.json").exists(), "Preserve frozen 005 bytes"
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def read(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))
clock = read(ROOT / "input/RUN_CLOCK.json")
assert time.time() < clock["hard_end_epoch"] - 300

cert = read(IN / "interval_certificate_003.json")
vector = read(IN / "dual_exact_003.json")
assert cert["dual"]["numerators"] == vector["numerators"]
assert cert["dual"]["denominator"] == vector["denominator"]
nums = [int(v) for v in vector["numerators"]]
den = int(vector["denominator"])
assert len(nums) == 92 and nums[-1] != 0 and den == 10**10
wnorm = sum((F(v, den)**2 for v in nums), F(0))
assert wnorm == F(99999999997924678049, 10**20) < 1

def interval(obj):
    lo, hi = F(obj["lower"]), F(obj["upper"])
    assert lo <= hi
    return lo, hi
def square_bounds(ab):
    lo, hi = ab
    return (F(0) if lo <= 0 <= hi else min(lo*lo, hi*hi),
            max(lo*lo, hi*hi))
S = 10**80
for obj in cert["constants"].values():
    interval(obj)
for obj in cert["bounds"].values():
    if isinstance(obj, dict):
        interval(obj)
adj = [interval(v) for v in cert["adjointIntervals"]]
assert len(adj) == 161
low, high = F(0), F(0)
for n, ab in enumerate(adj):
    al, au = square_bounds(ab)
    weight = 1 if n == 0 else 2
    low += weight*al
    high += weight*au
declared_low, declared_high = interval(cert["bounds"]["adjFiniteSquared"])
assert declared_low <= low <= high <= declared_high
wlo, whi = interval(cert["bounds"]["wNormSquared"])
assert wlo == whi == wnorm
plo, phi = interval(cert["bounds"]["pairing"])
alo, ahi = interval(cert["bounds"]["totalAdjNorm"])
flo, fhi = interval(cert["bounds"]["fNormUpperEnclosure"])
assert phi < -71 and ahi < F(1, 32) and fhi < 800
assert all(cert["checks"].values())
inner_error = interval(cert["bounds"]["adjTruncError"])[1]
output_error = interval(cert["bounds"]["adjOutputTail"])[1]
adj_sq_lattice = declared_high*S
assert adj_sq_lattice.denominator == 1
sqrt_upper = F(math.isqrt(adj_sq_lattice.numerator*S)+1, S)
assert ahi >= sqrt_upper + inner_error + output_error
f_sq_upper = interval(cert["bounds"]["fFiniteSquared"])[1]
f_sq_lattice = f_sq_upper*S
assert f_sq_lattice.denominator == 1
f_sqrt_upper = F(math.isqrt(f_sq_lattice.numerator*S)+1, S)
assert fhi >= f_sqrt_upper + interval(cert["bounds"]["fTruncError"])[1] + interval(cert["bounds"]["fOutputTail"])[1]
assert adj[0][1] + inner_error < 0
assert interval(cert["bounds"]["actualT0Real"])[0] > F(23, 100)
assert F(cert["bounds"]["mFiniteMaxUpperSquared"]) < 144
assert interval(cert["bounds"]["highOrderRegularBound"])[1] < F(1, 10**12)
assert interval(cert["bounds"]["Q2W2"])[1] < 25
assert interval(cert["bounds"]["Q6W6"])[1] < 600000000
record = {
    "at_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
    "scope": "Exact checks of saved finite interval records; the all-tail reasoning is in ACTUAL_RHS_CHALLENGE_005.md",
    "all_checks_passed": True,
    "vector_numerator_count": len(nums),
    "exact_vector_norm_squared": str(wnorm),
    "adjoint_interval_count": len(adj),
    "reported_adjoint_squared_interval_contains_recomputed_interval": True,
    "recomputed_adjoint_squared_lower": str(low),
    "recomputed_adjoint_squared_upper": str(high),
    "pairing_upper_less_than_minus_71": True,
    "adjoint_upper_less_than_one_over_32": True,
    "actual_rhs_upper_less_than_800": True,
    "positive_tail_terms_in_total_bounds_checked": True,
    "full_adjoint_zero_coefficient_upper_is_negative": True,
    "zero_coefficient_upper_after_inner_tail": str(adj[0][1]+inner_error),
    "unrestricted_range_or_coercivity_estimate_checked": False,
    "new_independent_acceptance": False
}
(OUT / "CERTIFICATE_RECORD_CHECKS_005.json").write_text(json.dumps(record, indent=2)+"\n", encoding="utf-8")

expected = {
    "PERSONAL_CONSTRUCTION_003.md": "3d436ba910c1114545bb7ac20cc9999f77252df887ae67449bb33b73fcffc5a4",
    "interval_certificate_003.cjs": "197f48dbfd0a7a5268769da8f7581f5210bd721863878c3f8e76651361fe68e8",
    "dual_exact_003.json": "7ac9bde7cc2b3dbc7d36865e1024590d73daf86002867d3589b2d7f7dfefbafc",
    "interval_certificate_003.json": "ed73877a0a1b8bd67c389b38bc4c5b27dec36bb1fcfc5d9e481cad0d028cb8de",
    "RUN_LOG_003.md": "1ffb5def1663684161d7ca291206ab61b6b57f14b33bae2f22d798dadcaa5595",
    "FROZEN_MANIFEST.json": "272cb58becab3b483ae88b16ca55cc270e48674fd9c42d4c0efe729f07d3de88"
}
manifest = read(IN / "FROZEN_MANIFEST.json")
available_manifest_checked, unavailable_manifest_files = [], []
for entry in manifest["files"]:
    p = IN / entry["path"]
    if not p.exists():
        unavailable_manifest_files.append(entry["path"])
        continue
    assert digest(p) == entry["sha256"] and p.stat().st_size == entry["bytes"]
    available_manifest_checked.append(entry["path"])
specs = [
    ("input/RUN_CLOCK.json", "Complete current-stage read"),
    ("input/PROJECT_BINDING.json", "Complete current-stage identity read"),
    ("results/R014_R/FREEZE_004.json", "Complete stage-004 preservation/scope read"),
    ("input/inbox/C_003/PERSONAL_CONSTRUCTION_003.md", "Complete; full carrying mathematical reconstruction"),
    ("input/inbox/C_003/interval_certificate_003.cjs", "Complete source; all carrying operations inspected"),
    ("input/inbox/C_003/dual_exact_003.json", "Complete exact 92-integer vector"),
    ("input/inbox/C_003/interval_certificate_003.json", "All records parsed and exact finite norm/predicate checks performed; initial raw display truncated"),
    ("input/inbox/C_003/RUN_LOG_003.md", "Complete execution/failure account; original absent raw logs not claimed read"),
    ("input/inbox/C_003/FROZEN_MANIFEST.json", "Complete; all supplied files compared, absent listed logs disclosed"),
    ("input/inbox/C_003/RESULT_003.md", "Complete scope read"),
    ("input/inbox/C_003/STATE_DELTA_003.json", "Complete scope read"),
    ("input/inbox/C_003/READ_LEDGER_003.md", "Complete provenance/read-scope read")
]
index = []
for name, scope in specs:
    p = ROOT / name
    if p.parent == IN and p.name in expected:
        assert digest(p) == expected[p.name], name
    index.append({"path": name, "bytes": p.stat().st_size, "sha256": digest(p), "read_scope": scope})
(OUT / "READ_INDEX_005.json").write_text(json.dumps(index, indent=2)+"\n", encoding="utf-8")

old_records = read(OUT / "PRESERVATION_BASELINE_005.json")
checks = []
for old in old_records:
    p = ROOT / old["path"]
    assert digest(p) == old["sha256"] and p.stat().st_size == old["bytes"], old["path"]
    checks.append({"check": "old_file_preserved", "path": old["path"], "sha256": old["sha256"]})
first = read(OUT / "FIRST_REPORT_BINDING_005.json")
assert digest(ROOT / first["path"]) == first["sha256"] == "518c60abe64776ff795033bf020f8ae26d008b3fde74659b4462bf219cc9f831"
assert first["before_repairs_and_reproduction"]
checks.append({"check": "first_report_binding_before_reproduction", "pass": True})
for name in ("interval_certificate_003.cjs", "dual_exact_003.json", "interval_certificate_003.json"):
    assert (IN / name).read_bytes() == (OUT / "reproduction_005" / name).read_bytes()
run = read(OUT / "REPRODUCTION_RUN_005.json")
assert run["exit_code"] == 0 and run["byte_identical_to_input"]
checks.append({"check": "identical_source_vector_and_output_reproduction", "pass": True})
checks.append({"check": "exact_certificate_record_checks", "pass": True})
for p in OUT.rglob("*"):
    if not p.is_file() or not ("005" in p.name or "reproduction_005" in p.parts):
        continue
    if p.suffix == ".json":
        read(p)
    if p.suffix == ".py":
        ast.parse(p.read_text(encoding="utf-8"))
state = read(OUT / "STATE_DELTA_005.json")
assert state["verdict"] == "CHECKPOINT"
assert all(state["terminal"][k] == "ABSENT" for k in ("U", "B", "N"))
assert state["C004_boundary"]["proved_here"] is False
assert state["operations"]["round_closed"] is False
assert clock["hard_end_utc"].startswith("2026-10-20T21:03:52")
checks.append({"check": "syntax_and_exact_scope_boundary", "pass": True})
receipt = {
    "at_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
    "all_checks_passed": True,
    "checks": checks,
    "old_files_preserved": len(old_records),
    "available_C003_manifest_files_checked": available_manifest_checked,
    "unavailable_original_manifest_files_not_claimed_read": unavailable_manifest_files,
    "whole_problem_verification": False
}
(OUT / "ARTIFACT_CHECKS_005.json").write_text(json.dumps(receipt, indent=2)+"\n", encoding="utf-8")
freeze = {
    "frozen_at_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
    "stage": "005", "verdict": "CHECKPOINT",
    "first_report_sha256": digest(OUT / "FIRST_REPORT_005.md"),
    "challenge_sha256": digest(OUT / "ACTUAL_RHS_CHALLENGE_005.md"),
    "result_sha256": digest(OUT / "RESULT_005.md"),
    "hard_end_utc": clock["hard_end_utc"],
    "before_deadline": time.time() < clock["hard_end_epoch"],
    "all_001_through_004_files_preserved": True,
    "active_child_models": 0, "remaining_reproduction_processes": 0,
    "round_closed": False,
    "review_boundary": "Participating nonauthor full reconstruction of C003 local cost; no repair, no C004 upgrade, no two-fresh terminal acceptance"
}
(OUT / "FREEZE_005.json").write_text(json.dumps(freeze, indent=2)+"\n", encoding="utf-8")
files = sorted(p for p in OUT.rglob("*") if p.is_file()
               and ("005" in p.name or "reproduction_005" in p.parts)
               and p.name != "CHECKSUMS_005.sha256")
checksums = "".join(digest(p)+"  "+p.relative_to(OUT).as_posix()+"\n" for p in files)
(OUT / "CHECKSUMS_005.sha256").write_text(checksums, encoding="ascii")
for line in checksums.splitlines():
    value, name = line.split("  ", 1)
    assert digest(OUT / name) == value
print(json.dumps({"frozen": True, "payload_files": len(files),
                  "payload_bytes": sum(p.stat().st_size for p in files),
                  "old_preserved": len(old_records), "checks": len(checks),
                  "manifest_sha256": digest(OUT / "CHECKSUMS_005.sha256"),
                  "challenge_sha256": freeze["challenge_sha256"]}), flush=True)

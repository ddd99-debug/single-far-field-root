"""Local read-only scope/receipt comparison; writes only this review directory."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import difflib
import ast
import json

OUT = Path(__file__).resolve().parent
RELAY = OUT.parent.parent
C = RELAY / "continuation_010"
files, checks = {}, []

def data(p):
    b = p.read_bytes()
    b.decode("utf-8-sig")
    files[p.relative_to(RELAY).as_posix()] = {"bytes": len(b), "sha256": hashlib.sha256(b).hexdigest()}
    return b

def text(p):
    return data(p).decode("utf-8-sig")

def obj(p):
    return json.loads(text(p))

def sha(p):
    return hashlib.sha256(data(p)).hexdigest()

def norm(s):
    return s.replace("\r\n", "\n").replace("\r", "\n").strip()

def ck(name, truth):
    checks.append({"check": name, "passed": bool(truth)})

snap = OUT / "snapshots"
snap.mkdir(exist_ok=True)

def snapshot(p, name):
    b = data(p)
    q = snap / name
    if q.exists():
        assert q.read_bytes() == b, (name, "snapshot change: use a new review version")
    else:
        q.write_bytes(b)
    return b

v1p = C / "research/native/second_pass/physical_mechanism.md"
v2p = C / "research/native/second_pass/physical_mechanism_v2.md"
v1 = snapshot(v1p, "physical_mechanism_v1.md")
v2 = snapshot(v2p, "physical_mechanism_v2.md")
changed_start = b"## First failed strengthening and the one remaining physical arrow"
changed_end = b"## Reproducibility and author provenance"
ck("entire prefix before unproved-arrow section unchanged", v1.split(changed_start)[0] == v2.split(changed_start)[0])
ck("entire suffix after unproved-arrow section unchanged", v1.split(changed_end)[1] == v2.split(changed_end)[1])
units = []
for n in range(1, 8):
    start = ("# Lemma " + str(n) + ".").encode()
    end = ("# Lemma " + str(n+1) + ".").encode() if n < 7 else b"# Exact countertests and scope"
    a = v1[v1.index(start):v1.index(end)]
    b = v2[v2.index(start):v2.index(end)]
    ck("Lemma " + str(n) + " whole statement/proof bytes unchanged", a == b)
    units.append({"unit": "Lemma " + str(n), "bytes": len(a), "sha256": hashlib.sha256(a).hexdigest(), "byte_equal": a == b})
start = b"# Theorem. Visible-contact restrictions"
a, b = v1[v1.index(start):], v2[v2.index(start):]
ck("final theorem statement/proof bytes unchanged", a == b)
units.append({"unit": "Final theorem and terminal line", "bytes": len(a), "sha256": hashlib.sha256(a).hexdigest(), "byte_equal": a == b})
diff = "".join(difflib.unified_diff(v1.decode("utf-8").splitlines(True), v2.decode("utf-8").splitlines(True), fromfile="physical_mechanism.md", tofile="physical_mechanism_v2.md"))
(OUT / "PHYSICAL_V1_V2_DIFF.txt").write_text(diff, encoding="utf-8")

expected = {
    "M58_analytic_realization_of_all_canonical_annular_jets",
    "M59_analytic_Cauchy_range_and_parameter_dichotomy",
    "M60_highest_azimuthal_reduction_and_outgoing_countertest",
    "M61_visible_contact_rigidity_for_physical_equal_data",
    "M62_exact_analytic_two_boundaries_zero_global_radius",
}
report_paths = [C / n for n in ("RESULT.md", "VERIFICATION_INDEX.md", "ISSUE_REPORT.md", "STATE_DELTA.json", "RESUME.md")]
report_paths += [RELAY / n for n in ("PR_BODY.md", "RESUME.md")]
docs = {}
for p in report_paths:
    label = ("root_" if p.parent == RELAY else "c010_") + p.name
    docs[p.relative_to(RELAY).as_posix()] = snapshot(p, label).decode("utf-8-sig")
index = docs["continuation_010/VERIFICATION_INDEX.md"]
completed = obj(C / "runtime/COMPLETED_NATIVE_RUNS.json")
ck("exactly five expected completed requests", len(completed) == 5 and {x["candidate"] for x in completed} == expected)
run_ids = []
for row in completed:
    name = row["candidate"]
    p = C / "verification" / name
    binding = obj(p / "NATIVE_RUN_BINDING.json")
    req = obj(p / "request.json")
    transport = obj(p / "TRANSPORT.json")
    verdict = obj(p / "verification.json")
    raw = obj(p / "response.raw.json")
    ck(name + ": individual binding agrees", binding == row and binding["candidate"] == name)
    ck(name + ": original request hash", sha(p / "request.json") == row["request_sha256"] == transport["request_sha256"])
    ck(name + ": actual HTTP finished", transport["state"] == "FINISHED")
    ck(name + ": actual HTTP raw hash", sha(p / "response.raw.json") == transport["response_sha256"])
    ck(name + ": full raw/native verdict objects equal", raw == verdict)
    ck(name + ": terminal correct with zero errors/gaps", verdict["verdict"] == "correct" and verdict["verification_report"]["critical_errors"] == [] and verdict["verification_report"]["gaps"] == [])
    ck(name + ": native JSON hash", sha(p / "verification.json") == row["native_verdict_sha256"])
    for key in ("statement", "proof"):
        ck(name + ": full submitted " + key + " text binding", norm(req[key]) == norm(text(p / (key + ".md"))))
    prompt = text(p / "NATIVE_PROMPT.md")
    st = norm(prompt.split("Statement:", 1)[1].split("Proof:", 1)[0])
    pr = norm(prompt.split("Proof:", 1)[1].rsplit("Use AGENTS.md to verify the above proof for the statement.", 1)[0])
    s0 = norm(req["statement"])
    ck(name + ": complete native protocol statement", st.startswith(s0) and st[len(s0):].strip() in ("", "."))
    ck(name + ": complete native protocol proof", pr == norm(req["proof"]))
    ck(name + ": native prompt hash", sha(p / "NATIVE_PROMPT.md") == row["native_prompt_sha256"])
    for key in ("run_id", "native_session_id", "request_sha256", "native_verdict_sha256"):
        ck(name + ": actual index " + key, row[key] in index)
    run_ids.append(row["run_id"])
    if name.startswith("M61_"):
        source = norm(v1.decode("utf-8"))
        submitted = norm(req["proof"])
        ck("M61 contains original v1 exactly once at start", submitted.startswith(source) and submitted.count(source) == 1)
        ck("M61 does not submit replacement v2 full text", norm(v2.decode("utf-8")) not in submitted)
        ck("M61 original author-source hash is v1", transport["author_source_sha256"] == hashlib.sha256(v1).hexdigest())
        suffix = submitted[len(source):]
        (OUT / "M61_ACTUAL_SUBMISSION_SUFFIX.txt").write_text(suffix + "\n", encoding="utf-8")
        native_result = snapshot(p / "native_RESULT.md", "M61_native_RESULT.md").decode("utf-8-sig")
        ck("M61 formal statement quantifies visible points only", "intersection boundary(G_infinity)" in req["statement"])
        ck("M61 native deduction explicitly limits visibility", "Visibility refers exclusively to the boundary of the unbounded component" in native_result)
        ck("M61 native historical residual enumeration retained", "Exactly one physical arrow remains" in native_result)
ck("five distinct run ids", len(set(run_ids)) == 5)

lead = obj(C / "runtime/NATIVE_LEAD_COMPLETION_BINDING.json")
ck("both lead calls actually terminal zero", len(lead["runs"]) == 2 and all(x["actual_status"]["state"] == "terminal" and x["actual_status"]["exit_code"] == 0 for x in lead["runs"]))
sd = json.loads(docs["continuation_010/STATE_DELTA.json"])
ck("state delta five scopes and original Goal unresolved", set(sd["complete_native_requests"]) == expected and sd["accepted_scoped_groups"] == 5 and sd["original_goal"] == "ACTIVE_UNRESOLVED" and not sd["original_uniqueness_proof"] and not sd["exact_original_physical_counterpair"])
fb = obj(C / "runtime/FINAL_REPORT_INPUT_BINDING.json")
for item in fb["native_bindings"] + fb["report_files"]:
    ck("final generation binding " + item["path"], sha(RELAY / item["path"]) == item["sha256"])
ck("no publication or Goal completion preclaim", fb["publication_checks_claimed_complete"] is False and fb["original_goal_completed"] is False)
script = snapshot(RELAY / ".runtime/finalize_c010_reports.py", "finalize_c010_reports.py").decode("utf-8-sig")
tree = ast.parse(script)
desc = next(ast.literal_eval(n.value) for n in tree.body if isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id == "desc" for t in n.targets))
ck("generator exact five named scopes", set(desc) == expected)

for rel, body in docs.items():
    ck("reviewed final bytes stable " + rel, text(RELAY / rel) == body)
result = {
    "utc": datetime.now(timezone.utc).isoformat(),
    "scope": "Final local publication scope and actual five-request bindings, not mathematical replay or Git/index/HEAD/CI/publication verification",
    "workflow_transition": "Root initially reported M62 handle6594 running; later explicitly reported consumed exit0 and final document generation. This record binds actual final artifacts only; it does not retroactively mark the earlier pending phase complete.",
    "physical_unit_comparison": units,
    "checks": checks,
    "failed_checks": [x for x in checks if not x["passed"]],
    "input_files": files,
    "handle_consumption_evidence": "Controller message, not independently queried app state",
    "unexecuted": ["native request", "numeric replay", "Git", "publication", "Lean build", "B", "extra worker"],
    "original_goal_completed": False,
}
(OUT / "FINAL_BINDING.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(json.dumps({"checks": len(checks), "failures": result["failed_checks"], "bound_inputs": len(files), "all_eight_mathematical_units_identical": all(u["byte_equal"] for u in units)}))
raise SystemExit(bool(result["failed_checks"]))

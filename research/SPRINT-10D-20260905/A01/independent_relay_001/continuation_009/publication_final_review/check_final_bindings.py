"""Read-only publication-evidence join; no Git, network or mathematical replay."""
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

OUT = Path(__file__).resolve().parent
C9 = OUT.parent
RELAY = C9.parent
bound = {}
checks = []

def read(p):
    b = p.read_bytes()
    bound[p.relative_to(RELAY).as_posix()] = {
        "bytes": len(b), "sha256": hashlib.sha256(b).hexdigest()
    }
    return b.decode("utf-8-sig")

def obj(p):
    return json.loads(read(p))

def sha(p):
    read(p)
    return bound[p.relative_to(RELAY).as_posix()]["sha256"]

def norm(s):
    return s.replace("\r\n", "\n").replace("\r", "\n").strip()

def check(name, ok):
    checks.append({"name": name, "passed": bool(ok)})

docs = [C9 / n for n in ("RESULT.md", "VERIFICATION_INDEX.md", "ISSUE_REPORT.md")]
docs += [RELAY / n for n in ("PR_BODY.md", "RESUME.md")]
texts = {p.relative_to(RELAY).as_posix(): read(p) for p in docs}
index = texts["continuation_009/VERIFICATION_INDEX.md"]
completed = obj(C9 / "runtime/COMPLETED_NATIVE_RUNS.json")
check("nine distinct actual requests", len(completed) == 9 == len({x["candidate"] for x in completed}))
prefixes = {x["candidate"].split("_", 1)[0] for x in completed}
check("exact expected scope labels", prefixes == {"M50", "M51", "M52", "M53", "M54", "M55", "M55v2", "M56", "M57"})
runs = []
for row in completed:
    name = row["candidate"]
    p = C9 / "verification" / name
    binding = obj(p / "NATIVE_RUN_BINDING.json")
    check(name + ": completed list equals individual binding", row == binding)
    req = obj(p / "request.json")
    check(name + ": request hash", sha(p / "request.json") == row["request_sha256"])
    for key in ("statement", "proof"):
        check(name + ": exact submitted " + key, norm(req[key]) == norm(read(p / (key + ".md"))))
    prompt = read(p / "NATIVE_PROMPT.md")
    st = norm(prompt.split("Statement:", 1)[1].split("Proof:", 1)[0])
    pr = norm(prompt.split("Proof:", 1)[1].rsplit("Use AGENTS.md to verify the above proof for the statement.", 1)[0])
    s0 = norm(req["statement"])
    check(name + ": native statement protocol", st.startswith(s0) and st[len(s0):].strip() in ("", "."))
    check(name + ": native full proof", pr == norm(req["proof"]))
    check(name + ": native prompt hash", sha(p / "NATIVE_PROMPT.md") == row["native_prompt_sha256"])
    v = obj(p / "verification.json")
    check(name + ": verdict hash", sha(p / "verification.json") == row["native_verdict_sha256"])
    check(name + ": actual correct zero errors and gaps", v["verdict"] == "correct" and v["verification_report"]["critical_errors"] == [] and v["verification_report"]["gaps"] == [])
    tr = obj(p / "TRANSPORT.json")
    check(name + ": original request transport hash", tr["request_sha256"] == row["request_sha256"])
    resumed = row.get("http_response_available") is False
    raw_name = "resumed_result.raw.json" if resumed else "response.raw.json"
    check(name + ": saved complete verdict object", obj(p / raw_name) == v)
    if resumed:
        rt = obj(p / "RESUMED_TRANSPORT.json")
        check(name + ": failed original HTTP retained", tr["state"] == "TRANSPORT_UNCERTAIN" and not (p / "response.raw.json").exists())
        check(name + ": actual resume terminal zero", rt["state"] == "TERMINAL" and rt["exit_code"] == 0)
        check(name + ": same run and session", rt["run_id"] == row["run_id"] and rt["session_id"] == row["native_session_id"])
        check(name + ": preserved original audit inputs", rt["original_request_sha256"] == row["request_sha256"] and rt["original_prompt_sha256"] == row["native_prompt_sha256"] and rt["original_private_log_sha256"] == row["native_private_log_sha256"])
        check(name + ": resume receipt hash", sha(p / "RESUMED_TRANSPORT.json") == row["resumed_transport_sha256"])
        check(name + ": resume verdict binding", rt["native_verdict_sha256"] == row["native_verdict_sha256"] and rt["changed_prior_result_files"] == [])
    else:
        check(name + ": actual HTTP finished", tr["state"] == "FINISHED")
        check(name + ": actual HTTP raw hash", sha(p / raw_name) == tr["response_sha256"])
    for key in ("run_id", "native_session_id", "request_sha256", "native_verdict_sha256"):
        check(name + ": published index " + key, row[key] in index)
    check(name + ": new research proposal not submitted", "NEXT_RESEARCH_INPUT.md" not in req["proof"] and "analytic_gauge_precheck" not in req["proof"])
    runs.append({"candidate": name, "run_id": row["run_id"], "mode": "same-session resume" if resumed else "HTTP", "adopted": not name.startswith("M55_single_")})

fb = obj(C9 / "runtime/FINAL_REPORT_INPUT_BINDING.json")
for item in fb["native_bindings"] + fb["report_files"]:
    check("report-input binding: " + item["path"], sha(RELAY / item["path"]) == item["sha256"])
check("report generator has not claimed publication or Goal completion", fb["publication_checks_claimed_complete"] is False and fb["original_goal_completed"] is False)
lead = obj(C9 / "runtime/NATIVE_LEAD_COMPLETION_BINDING.json")
check("three native lead actual exits 0 0 1", [r["actual_status"]["exit_code"] for r in lead["runs"]] == [0, 0, 1])
assembly = obj(C9 / "runtime/CONTROLLER_POST_INTERRUPT_ASSEMBLY.json")
check("controller assembly exits distinct from native", [r["exit_code"] for r in assembly["executions"]] == [0, 0] and "not native model completion" in assembly["origin"])
read(C9 / "NEXT_RESEARCH_INPUT.md")
read(C9 / "analytic_gauge_precheck/AUTHORING_NOTE.md")
pre = obj(C9 / "analytic_gauge_precheck/PRECHECK_OUTCOME.json")
check("new gauge author candidate not fresh-accepted", "fresh check pending" in pre["status"] and "native request" in pre["actions_not_taken"])
for p in docs:
    key = p.relative_to(RELAY).as_posix()
    check("final read remained stable: " + key, p.read_bytes().decode("utf-8-sig") == texts[key])

result = {
    "utc": datetime.now(timezone.utc).isoformat(),
    "scope": "Local read-only final report/actual receipt consistency; not new mathematics, Git/index/HEAD verification, publication or Goal completion",
    "actual_requests": 9, "accepted_groups": 8,
    "http_completed": 7, "same_session_resumed": 2,
    "runs": runs,
    "checks": checks,
    "failed_checks": [c for c in checks if not c["passed"]],
    "bound_files": bound,
    "unexecuted_here": ["Git", "native verification", "numerical replay", "publication", "Lean build"],
    "controller_handle_consumption": "Root explicitly reported all handles consumed, including M55v2 handle32276 exit0; this script does not independently access app handle state."
}
(OUT / "MECHANICAL_BINDING.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(json.dumps({"checks": len(checks), "failed": result["failed_checks"], "files": len(bound)}, ensure_ascii=False))
raise SystemExit(bool(result["failed_checks"]))

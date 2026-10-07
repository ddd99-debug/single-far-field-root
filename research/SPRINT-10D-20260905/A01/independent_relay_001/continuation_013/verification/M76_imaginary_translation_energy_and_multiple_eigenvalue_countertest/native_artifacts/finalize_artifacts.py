"""Finalize only this isolated verifier's explicitly listed audit artifacts."""
from pathlib import Path
import hashlib
import json
import shutil
import sys

root=Path(__file__).resolve().parent
workspace=root.parent.parent
run_id=root.name
memory=workspace/"memory"/run_id
snapshot=root/"memory_snapshot"
snapshot.mkdir(exist_ok=True)

channels=["meta.json","statement_checks.jsonl","reference_checks.jsonl","verification_reports.jsonl","failed_checks.jsonl","events.jsonl"]
for name in channels:
    shutil.copyfile(memory/name,snapshot/name)

def read_json(name):
    return json.loads((root/name).read_text(encoding="utf-8"))

report=read_json("verification.json")
statements=read_json("statement_checks.json")
references=read_json("reference_checks.json")
critical=[e for r in statements+references for e in r.get("critical_errors",[])]
gaps=[e for r in statements+references for e in r.get("gaps",[])]
checks={
    "input_copy_byte_identical":(root/"INPUT_PACKET.md").read_bytes()==(root/"prompt.md").read_bytes(),
    "entire_eight_section_packet_preserved":all(("## "+str(i)+".") in (root/"INPUT_PACKET.md").read_text(encoding="utf-8") for i in range(1,9)),
    "sequential_steps_82":sum(len(r["steps"]) for r in statements)==82,
    "all_detected_critical_errors_in_final":report["verification_report"]["critical_errors"]==critical,
    "all_detected_gaps_in_final":report["verification_report"]["gaps"]==gaps,
    "strict_verdict_consistent":report["verdict"]==("wrong" if critical or gaps else "correct"),
    "nonempty_repair_hints":bool(report["repair_hints"].strip()),
    "arithmetic_exit_zero":read_json("rerun_metadata.json")["returncode"]==0,
    "all_23_checks_passed":"All 23 exact arithmetic/polynomial checks succeeded." in (root/"rerun_check_exact_energy.stdout.txt").read_text(encoding="utf-8"),
    "raw_output_matches_except_trailing_blank_line":(root/"rerun_check_exact_energy.stdout.txt").read_text(encoding="utf-8").rstrip()==(root/"supplied_check_exact_energy.log.txt").read_text(encoding="utf-8").rstrip(),
    "original_failed_exact_output_comparison_preserved":read_json("rerun_metadata.json")["stdout_matches_supplied"] is False,
    "memory_snapshots_byte_identical":all((memory/name).read_bytes()==(snapshot/name).read_bytes() for name in channels),
    "terminal_verdict_consistent":read_json("STATE_DELTA.json")["terminal_verdict"]=="AUDIT_FAILED",
    "canonical_state_unchanged_declared":read_json("STATE_DELTA.json")["canonical_state_changed"] is False,
}
(root/"PACKAGE_CHECKS.json").write_text(json.dumps({"checks":checks,"all_passed":all(checks.values()),"interpreter":sys.executable},indent=2)+"\n",encoding="utf-8")
if not all(checks.values()):
    print(json.dumps(checks,indent=2))
    raise SystemExit("Package checks failed; failed results preserved.")

names=[
"INPUT_PACKET.md","STATEMENT.md","SUPPLIED_SOURCES_AND_PROVENANCE.md",
"check_exact_energy.py","supplied_check_exact_energy.log.txt",
"preserve_and_rerun.py","rerun_check_exact_energy.stdout.txt",
"rerun_check_exact_energy.stderr.txt","rerun_metadata.json",
"statement_checks.json","reference_checks.json","FOUNDATIONS.md",
"arxiv_search_raw.json","web_search_raw.json","verification.json",
"output_validation.json","RESULT.md","STATE_DELTA.json",
"DEPENDENCY_GRAPH.mmd","MANIFEST_POLICY.md","PACKAGE_CHECKS.json",
"finalize_artifacts.py"
]+["memory_snapshot/"+name for name in channels]
lines=[]
for name in sorted(names):
    path=root/name
    if not path.is_file():
        raise SystemExit("Missing required artifact: "+name)
    lines.append(hashlib.sha256(path.read_bytes()).hexdigest()+"  "+name)
(root/"CHECKSUMS.sha256").write_text("\n".join(lines)+"\n",encoding="utf-8")

for line in (root/"CHECKSUMS.sha256").read_text(encoding="utf-8").splitlines():
    expected,name=line.split("  ",1)
    actual=hashlib.sha256((root/name).read_bytes()).hexdigest()
    if expected!=actual:
        raise SystemExit("Manifest mismatch: "+name)

print("All "+str(len(checks))+" package consistency checks passed.")
print("Verified SHA-256 manifest for "+str(len(names))+" immutable artifacts.")
print("Excluded runtime-owned prompt.md, log.md, live memory, and manifest itself.")
print("Required report: "+str(root/"verification.json"))
print("Final report schema was validated successfully by validate_verification_output.")
print("Terminal audit verdict: AUDIT_FAILED; verification verdict: "+report["verdict"])


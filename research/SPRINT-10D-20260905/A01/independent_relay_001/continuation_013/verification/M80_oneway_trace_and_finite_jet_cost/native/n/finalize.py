from pathlib import Path
import hashlib
import json
import shutil

ROOT=Path(__file__).resolve().parent
run_id=ROOT.name
payload=json.loads((ROOT/"verification.json").read_text(encoding="utf-8"))
statements=json.loads((ROOT/"SEQUENTIAL_CHECKS.json").read_text(encoding="utf-8"))
references=json.loads((ROOT/"FOUNDATIONAL_AND_REFERENCE_CHECKS.json").read_text(encoding="utf-8"))
assert payload["verdict"]=="correct"
assert payload["verification_report"]["critical_errors"]==[]
assert payload["verification_report"]["gaps"]==[]
assert payload["repair_hints"]==""
assert len(statements)==18 and len(references)==9
assert all(not r.get("critical_errors") and not r.get("gaps") for r in statements+references)
comparison=json.loads((ROOT/"arithmetic_rerun_v2/RERUN_COMPARISON.json").read_text(encoding="utf-8"))
assert comparison["all_equal"] and comparison["check_count"]==16
state=json.loads((ROOT/"STATE_DELTA.json").read_text(encoding="utf-8"))
state["done_when"]["verification_json_written"]=True
state["note"]="All declared verification-output conditions met. The broader research first open arrow remains LG."
(ROOT/"STATE_DELTA.json").write_text(json.dumps(state,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
memory_source=ROOT.parent.parent/"memory"/run_id
memory_dest=ROOT/"memory_snapshot"
memory_dest.mkdir(exist_ok=True)
for name in ["meta.json","statement_checks.jsonl","reference_checks.jsonl","verification_reports.jsonl","failed_checks.jsonl","events.jsonl"]:
    shutil.copyfile(memory_source/name,memory_dest/name)
record={
"run_id":run_id,
"verification_json_written":True,
"verification_schema_validated_by_native_tool":True,
"candidate_verdict":payload["verdict"],
"research_terminal_verdict":"CHECKPOINT",
"statement_check_items":len(statements),
"small_deduction_checks":sum(len(r["steps"]) for r in statements),
"foundational_and_contextual_checks":len(references),
"arithmetic_check_count":16,
"all_arithmetic_results_reproduced":True,
"verification_sha256":hashlib.sha256((ROOT/"verification.json").read_bytes()).hexdigest(),
"excluded_from_checksum":["CHECKSUMS.sha256 (self)","log.md (runner-owned, still mutable)"],
"canonical_state_changed":False,
"new_outputs_confined_to_verification_workspace":True
}
(ROOT/"FINALIZATION.json").write_text(json.dumps(record,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
items=[]
for file in sorted(ROOT.rglob("*")):
    if file.is_file() and file.relative_to(ROOT).as_posix() not in {"CHECKSUMS.sha256","log.md"}:
        digest=hashlib.sha256(file.read_bytes()).hexdigest()
        items.append((digest,file.relative_to(ROOT).as_posix()))
(ROOT/"CHECKSUMS.sha256").write_text("".join(d+"  "+p+"\n" for d,p in items),encoding="utf-8")
for digest,relative in items:
    assert hashlib.sha256((ROOT/relative).read_bytes()).hexdigest()==digest
record["sealed_file_count"]=len(items)
record["checksum_manifest_sha256"]=hashlib.sha256((ROOT/"CHECKSUMS.sha256").read_bytes()).hexdigest()
print(json.dumps(record,ensure_ascii=False,indent=2))


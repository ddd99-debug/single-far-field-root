"""Freeze only this new receipt directory; hash/read old sources, never execute them."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json

HERE=Path(__file__).resolve().parent
RELAY=HERE.parent.parent
RID="20260909T002735Z_cc09b51f4648"
V=RELAY/".runtime/verification"
RUN=V/"results"/RID
MEM=V/"memory"/RID
RESUME=V/"resumes"/RID/"attempt_01"
PUB=RELAY/"continuation_009/verification/M56_analytic_annular_realization_of_actual_tangent"
def info(p):
    b=p.read_bytes()
    return {"path":str(p),"bytes":len(b),"sha256":hashlib.sha256(b).hexdigest()}
def save(name,obj):
    (HERE/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
def add(p,level,note):
    rows.append({**info(p),"read_level":level,"scope":note})
rows=[]
for name in ("PROOF.md","STATEMENT.md"):
    add(RELAY/"continuation_009/local_spectral_realization"/name,"whole_text_read",
        "Original author source read completely; this reviewer authored it, so this is not a new independent mathematical audit.")
for name in ("RESULT.md","verification.json","STATE_DELTA.json","DEPENDENCY_GRAPH.mmd"):
    add(RUN/name,"whole_text_read","Complete native conclusion, reconstruction and exact scope read.")
for name in ("SEED_AUDIT_COMPLETED.md","FUNCTION_SPACE_AND_LINEAR_SCALE_AUDIT.md"):
    add(RUN/"seed_audit"/name,"whole_text_read","Entire completed seed/helper report, including its limits, read.")
for name in ("MAIN_SPECTRAL_AUDIT.md","FINITE_N_AND_THIRD_AUDIT.md"):
    add(RUN/"spectral_resume"/name,"whole_text_read","Entire actual resumed helper report read.")
for name in ("certify_complex_dipole.py","certificate_replay.log"):
    add(RUN/"seed_audit"/name,"whole_text_read_no_execution","Existing code/stdout read completely; not executed here.")
add(RUN/"seed_audit/independent_certificate.json","whole_JSON_parsed",
    "All 128 finite inverse-row enclosures and root data present; whole object equals supplied prompt JSON; no arithmetic reevaluation.")
add(RUN/"statement_checks.final.json","whole_substantive_records_read_and_parsed",
    "All 76 complete mathematical records read, and full payload/timestamp equality with memory checked.")
add(RUN/"reference_checks.final.json","all_seven_semantic_records_read_and_whole_JSON_parsed",
    "Raw unrelated search returns excluded from semantic re-review; access/applicability records read. No new web search or PDF read.")
add(RUN/"failed_checks.final.json","whole_JSON_read","Zero records, equal to underlying empty failed-check log.")
for name in ("request.json","proof.md","statement.md"):
    add(PUB/name,"whole_bytes_and_full_normalized_content_compared",
        "Full request/statement/proof binding, not a new independent line-by-line review of the historical 533337-byte M48 text.")
add(RUN/"prompt.md","whole_bytes_and_full_normalized_content_compared",
    "Exact protocol wrapper removal and whole request equality; complete source/JSON occurrence tests.")
add(RELAY/"continuation_008/verification/M48_finite_order_realization_and_entire_space_countertests/proof.md",
    "whole_bytes_and_full_normalized_content_compared",
    "Complete actual carrying proof appended; receipt does not claim a fresh independent re-verification of every historical assertion.")
for name in ("TRANSPORT.json","RESUMED_TRANSPORT.json","NATIVE_RUN_BINDING.json","resumed_result.raw.json"):
    add(PUB/name,"whole_JSON_read_and_hash_joined","Actual request/prompt/log/terminal joins checked.")
for name in ("BASELINE.json","resume_prompt.md","final.md"):
    add(RESUME/name,"whole_text_or_JSON_read","Original continuation instruction, preserved baseline, and final payload.")
for p in (RUN/"log.md",RESUME/"native_resume.log"):
    add(p,"whole_bytes_hashed_and_selected_operational_lines_read",
        "Session/model banner, quota failure or successful output-tool/terminal records and operational issues; no claim of rereading the full private transcript; not exported.")
for name in ("statement_checks.jsonl","reference_checks.jsonl","failed_checks.jsonl","verification_reports.jsonl"):
    add(MEM/name,"whole_JSONL_parsed",
        "Complete final snapshot/public-copy equality and timestamp instants checked; mathematical content read through the final snapshots. No new raw-memory export.")
add(MEM/"events.jsonl","whole_JSONL_parsed_selected_resume_events_read",
    "Named resume/access/error/completion events read, including certificate replay timing; legacy raw events not broadly re-audited or exported.")
for p in (RUN/"CHECKSUMS.sha256",RUN/"spectral_resume/CHECKSUMS.sha256",RUN/"spectral_resume/FINITE_N_AND_THIRD_CHECKSUMS.sha256"):
    add(p,"whole_manifest_read_and_each_actual_file_hashed",
        "Root exact path set excluding its own self-hash; submanifests bind their explicitly listed single files.")
save("SOURCE_READ_SCOPE.json",{
    "observed_utc":datetime.now(timezone.utc).isoformat(),
    "review_kind":"Same-session receipt and source-scope check, not a new independent mathematical audit",
    "source_count":len(rows),"sources":rows,
    "mathematical_programs_executed":[],"new_private_source_copies":[],
    "controller_confirmation":"Root explicitly confirmed actual handle30549 exit0 and completed public export before finalization."})
names=[p.name for p in sorted(HERE.iterdir()) if p.is_file() and p.name not in ("FREEZE_MANIFEST.json","CHECKSUMS.sha256")]
manifest={
    "frozen_utc":datetime.now(timezone.utc).isoformat(),"candidate":"M56 receipt review",
    "type":"Receipt/integrity/scope review; no new native verdict or arithmetic replay",
    "original_run_id":RID,"original_session_id":"01a08390-23a2-7652-8826-7220ece22610",
    "native_verdict":"correct","native_critical_errors":0,"native_gaps":0,
    "result":"No remaining binding or scope discrepancy in the checked set",
    "preserved_local_failure":"Initial receipt schema assertion and its original program/output retained; corrected only in this new directory.",
    "files":[{"file":n,"bytes":info(HERE/n)["bytes"],"sha256":info(HERE/n)["sha256"]} for n in names]}
save("FREEZE_MANIFEST.json",manifest)
hash_names=sorted(names+["FREEZE_MANIFEST.json"])
(HERE/"CHECKSUMS.sha256").write_text("".join(info(HERE/n)["sha256"]+"  "+n+"\n" for n in hash_names),encoding="utf-8")
for name in ("AUDIT.md","REQUEST_AND_PRESERVATION_CHECK.json","COMPUTATION_RECEIPT.json","CHECK_SCOPE_INDEX.json","SOURCE_READ_SCOPE.json","FREEZE_MANIFEST.json"):
    print(json.dumps(info(HERE/name),ensure_ascii=False))

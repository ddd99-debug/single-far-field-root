"""Freeze receipt-review outputs only; no mathematical or native execution."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
HERE=Path(__file__).resolve().parent
RELAY=HERE.parent.parent
RID="20260909T001930Z_7cfee0c8559e"
V=RELAY/".runtime/verification"
RUN=V/"results"/RID
PUB=RELAY/"continuation_009/verification/M54_actual_curvature_and_entire_countertests"
def info(p):return {"path":str(p),"bytes":p.stat().st_size,"sha256":hashlib.sha256(p.read_bytes()).hexdigest()}
def write(name,o):(HERE/name).write_text(json.dumps(o,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
readscopes=[
 (PUB/"statement.md","Complete human/model read."),
 (RUN/"prompt.md","Complete-byte and full normalized Statement/Proof comparison; complete embedded-code binding. Direct reading of protocol, complete submitted statement, actual-curvature source and M51 Fourier/dyadic/topology portions. Not a fresh complete 790 KB mathematical audit."),
 (RUN/"RESULT.md","Complete human/model read."),
 (RUN/"verification.json","Complete human/model read."),
 (RUN/"STATE_DELTA.json","Complete human/model read."),
 (RUN/"DEPENDENCY_GRAPH.mmd","Complete human/model read."),
 (RUN/"CHECKSUMS.sha256","Complete read and actual file/path/hash verification."),
 (RUN/"audit_physical/RESULT.md","Complete human/model read."),
 (RUN/"audit_countertests/RESULT.md","Complete human/model read."),
 (RUN/"audit_countertests/PHYSICAL_RAY_REVIEW.md","Complete human/model read."),
 (RUN/"audit_countertests/statement_checks.json","Complete human/model read."),
 (RUN/"audit_countertests/reference_checks.json","Complete human/model read."),
 (RUN/"audit_countertests/physical_ray_checks.json","Complete human/model read."),
 (V/"memory"/RID/"statement_checks.jsonl","All 49 records read; scope/ordinal index exported, raw memory not copied."),
 (V/"memory"/RID/"reference_checks.jsonl","All four records read; scope summarized, raw memory not copied."),
 (V/"memory"/RID/"events.jsonl","Complete read for original and resumed timing; raw memory not copied."),
 (V/"memory"/RID/"verification_reports.jsonl","Complete read and final JSON object binding; raw memory not copied."),
 (V/"memory"/RID/"failed_checks.jsonl","Empty actual file confirmed."),
 (RUN/"log.md","Full-byte hash and selected original header/end examined, not a complete log review."),
 (V/"resumes"/RID/"attempt_01/native_resume.log","Full-byte hash and selected header/native-call/end markers examined, not a complete log review."),
 (PUB/"TRANSPORT.json","Complete read; original HTTP failure retained."),
 (PUB/"RESUMED_TRANSPORT.json","Complete read and every material binding verified."),
 (PUB/"NATIVE_RUN_BINDING.json","Complete read and every material binding verified."),
 (PUB/"resume_evidence/BASELINE.json","Complete read; all 33 entries verified against actual files."),
 (PUB/"resume_evidence/resume_prompt.md","Complete read; same-session operational scope examined."),
 (PUB/"resume_evidence/final.md","Complete read and native output equivalence."),
 (RELAY/"continuation_009/actual_curvature_synthesis/PROOF.md","Complete human/model read for actual physical implication and normalization scope."),
]
for p in list((RUN/"audit_physical").glob("*.py"))+list((RUN/"audit_asymptotic").glob("*.py")):
    readscopes.append((p,"Complete code read, actual source hash and prompt binding checked. No execution. The initial missing-print version was compared with the complete source."))
for p in list((RUN/"audit_physical").glob("*.json"))+list((RUN/"audit_asymptotic").glob("*.json")):
    readscopes.append((p,"Complete JSON parsed and hashed. Counts, schema, source identity and raw-log correspondence checked; no interval arithmetic replay."))
write("SOURCE_READ_SCOPE.json",{
 "created_utc":datetime.now(timezone.utc).isoformat(),
 "sources":[dict(info(p),read_scope=scope) for p,scope in readscopes],
 "review_scope":"Independent receipt and scope review; not a new independent native audit, HTTP result or certificate replay.",
 "no_full_private_log_or_memory_export":True,
 "mathematical_programs_executed":[],
 "receipt_checker_executed":"check_receipt.py, exit 0, output receipt_check_output.txt"
})
files=sorted(p for p in HERE.iterdir() if p.is_file() and p.name not in {"FREEZE_MANIFEST.json","CHECKSUMS.sha256"})
write("FREEZE_MANIFEST.json",{
 "frozen_utc":datetime.now(timezone.utc).isoformat(),
 "status":"Receipt binding and scope checked; native same-audit verdict correct/0/0 faithfully recorded.",
 "new_independent_native_audit":False,"http_response":False,"certificates_rerun":False,
 "files":[dict(name=p.name,bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest()) for p in files]
})
files=sorted(p for p in HERE.iterdir() if p.is_file() and p.name!="CHECKSUMS.sha256")
(HERE/"CHECKSUMS.sha256").write_text("".join(hashlib.sha256(p.read_bytes()).hexdigest()+"  "+p.name+"\n" for p in files),encoding="utf-8")
print(json.dumps({x:info(HERE/x) for x in ["AUDIT.md","REQUEST_AND_PRESERVATION_CHECK.json","COMPUTATION_RECEIPTS.json","CHECK_SCOPE_INDEX.json","SOURCE_READ_SCOPE.json","FREEZE_MANIFEST.json"]},indent=2))


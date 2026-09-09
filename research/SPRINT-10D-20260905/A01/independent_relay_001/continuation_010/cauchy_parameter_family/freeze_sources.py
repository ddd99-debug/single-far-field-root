"""Hash this private author packet and its scoped inputs; no mathematical execution."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib,json

HERE=Path(__file__).resolve().parent
RELAY=HERE.parent.parent
def info(p):
    b=p.read_bytes()
    return {"path":str(p),"bytes":len(b),"sha256":hashlib.sha256(b).hexdigest()}
def save(name,obj):
    (HERE/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
sources=[
 ("continuation_009/NEXT_RESEARCH_INPUT.md","Full text read; exploratory input only, not a proved premise."),
 ("continuation_009/local_spectral_realization/PROOF.md","Full original proof read; analytic pullback and moving-surface setting. It only fixes the first tangent, not the proposed all-jet gauge."),
 ("continuation_008/third_order_attack/FINITE_ORDER_REALIZATION.md","Full proof reread; exact actual canonical load/Cramer formulas, finite azimuthal support, zero regular l=1 gauge for later jets, and lack of n-uniform constants."),
 ("continuation_009/flat_correction_review/PROOF.md","Earlier complete authored proof; Sections1–3 reread here for conventions. The current radial and coefficient estimates are rederived in full, not accepted from a verdict."),
 ("continuation_009/herglotz_curvature/ACTUAL_HERGLOTZ_OBSTRUCTION.md","Earlier complete authored theorem; contextual boundary only. Non-Herglotz v2 does not settle entire range and is not a proof premise of Sections1–6.")]
save("SOURCE_BINDING.json",{
 "observed_utc":datetime.now(timezone.utc).isoformat(),
 "source_scope":"Complete new analytic/Cauchy lemmas proved in this packet; canonical specialization conditional on actual all-jet gauge. No verifier verdict is a premise.",
 "sources":[{**info(RELAY/p),"read_and_use_scope":s} for p,s in sources],
 "external_searches":[],"numerical_or_symbolic_programs_run":[],
 "original_goal":"Unchanged: original fixed coefficient-one plane uniqueness or an exact physical distinct pair remains unresolved."})
names=["CAUCHY_RANGE_AND_PARAMETER_DICHOTOMY.md","STATEMENT.md","HOSTILE_TESTS_AND_RESUME.md","SOURCE_BINDING.json","freeze_sources.py",
       "CAUCHY_RANGE_AND_PARAMETER_DICHOTOMY_V1_MISSING_FINITE_JET_GATE.md","STATEMENT_V1_MISSING_FINITE_JET_GATE.md"]
save("FREEZE_MANIFEST.json",{
 "frozen_utc":datetime.now(timezone.utc).isoformat(),"status":"PRIVATE_AUTHOR_CANDIDATE_NOT_NATIVE_VERIFIED",
 "scope":"Automatic outgoing analytic family; exact irregular Cauchy range; positive-measure parameter dichotomy; conditional actual canonical mixed-jet test.",
 "files":[{"file":n,"bytes":info(HERE/n)["bytes"],"sha256":info(HERE/n)["sha256"]} for n in names]})
(HERE/"CHECKSUMS.sha256").write_text("".join(info(HERE/n)["sha256"]+"  "+n+"\n" for n in names+["FREEZE_MANIFEST.json"]),encoding="utf-8")
for name in names+["FREEZE_MANIFEST.json"]:print(json.dumps(info(HERE/name)))

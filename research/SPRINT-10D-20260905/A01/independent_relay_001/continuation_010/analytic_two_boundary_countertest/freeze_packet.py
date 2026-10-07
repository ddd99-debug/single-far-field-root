"""Freeze the private explicit two-boundary author packet; hash only, no arithmetic probe."""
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
comparison=RELAY/"continuation_009/flat_correction_review/PROOF.md"
save("SOURCE_BINDING.json",{
    "observed_utc":datetime.now(timezone.utc).isoformat(),
    "construction_input":info(HERE/"TASK_INPUT_AND_SCOPE.md"),
    "retained_comparison":{**info(comparison),"scope":"Section7 finite entire Herglotz exact-zero family read; comparison only, not a carrying dependency or full-repository novelty search."},
    "proof_dependencies":"Complete series, integral, IFT, positivity, coefficient and norm arguments are in PROOF.md. Only standard analytic IFT and elementary Helmholtz uniqueness are used externally.",
    "minimum_fresh_mathematical_input":["STATEMENT.md","PROOF.md"],
    "native_verdicts_used_as_premises":[],"external_primary_pages_newly_read":[],
    "mathematical_programs_run":[],"original_goal_completed":False})
names=["STATEMENT.md","PROOF.md","TASK_INPUT_AND_SCOPE.md","SOURCE_BINDING.json","freeze_packet.py"]
save("FREEZE_MANIFEST.json",{
    "frozen_utc":datetime.now(timezone.utc).isoformat(),
    "status":"PRIVATE_AUTHOR_CANDIDATE_NOT_NATIVE_VERIFIED",
    "scope":"Exact analytic local two-zero-boundary family, all base jets entire, no positive common global entire-incidence radius, no alternative outgoing split for positive parameter.",
    "not_claimed":"Not the canonical tangent/higher jets; not an original fixed-plane obstacle pair or uniqueness result.",
    "files":[{"file":n,"bytes":info(HERE/n)["bytes"],"sha256":info(HERE/n)["sha256"]} for n in names]})
(HERE/"CHECKSUMS.sha256").write_text("".join(info(HERE/n)["sha256"]+"  "+n+"\n" for n in names+["FREEZE_MANIFEST.json"]),encoding="utf-8")
for name in names+["FREEZE_MANIFEST.json"]:print(json.dumps(info(HERE/name)))

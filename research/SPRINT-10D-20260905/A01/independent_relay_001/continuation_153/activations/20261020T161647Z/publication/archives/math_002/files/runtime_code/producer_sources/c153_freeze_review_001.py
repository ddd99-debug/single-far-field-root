from pathlib import Path
from datetime import datetime, timezone
import hashlib,json

A=Path("G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_153/activations/20261020T161647Z")
O=A/"native/generation/results/c153";S=O/"author003";D=O/"review_001"
now=lambda:datetime.now(timezone.utc).isoformat()
sha=lambda b:hashlib.sha256(b).hexdigest()
enc=lambda x:(json.dumps(x,ensure_ascii=False,indent=2)+"\n").encode("utf8")
reg=json.loads((A/"runtime/ROLE_REGISTRY.json").read_bytes())
assert reg["native_verifications_inflight"]==0
assert all(r["state"] in ["completed","stopped","not_started"] for r in reg["roles"]),"Finish actual author first"
assert (A/"runtime/controller_routed/PROCESS_EXIT.json").exists()
assert (A/"runtime/final_readonly/AUTHOR_READONLY_STATUS.json").exists()
status=json.loads((A/"runtime/final_readonly/AUTHOR_READONLY_STATUS.json").read_bytes())
assert status["id"]=="01a15a21-e4bf-7e62-8139-26f80ff5c5a8"
assert status["status"]["type"] in ["idle","notLoaded"],status
wire=json.loads((S/"NATIVE_READY_FIELDS.json").read_bytes())
st=(S/"STATEMENT.md").read_text(encoding="utf8")
author_proof=(S/"PROOF.md").read_text(encoding="utf8")
assert wire=={"statement":st,"proof":author_proof}
for name in ["SOURCE_INPUT_GATE.md","DEPENDENCIES.md","DERIVATIONS.md"]:
    assert (S/name).read_text(encoding="utf8") in author_proof,(name,"not present")
assert (A/"native/generation/data/c153.refs/root_proof.md").read_text(encoding="utf8") in author_proof
assert "may" in (S/"SOURCE_INPUT_GATE.md").read_text(encoding="utf8")
D.mkdir(exist_ok=False)
for name in ["STATEMENT.md","SOURCE_INPUT_GATE.md","DEPENDENCIES.md","DERIVATIONS.md","READ_SCOPE.md","INPUT_BINDINGS.json","DEPENDENCY_GRAPH.mmd"]:
    (D/name).write_bytes((S/name).read_bytes())
(D/"AUTHOR_PROOF.md").write_bytes((S/"PROOF.md").read_bytes())
hostile=(A/"inputs/HOSTILE_REVIEW.md").read_text(encoding="utf8")
review_directions=f"""# Independent C153 review — exact scoped target and execution boundary

You are a fresh native verifier, not either author. Review exactly the four claims
of the submitted statement, with all physical and source conventions. Historical
text within the unaltered C152 appendix is provenance, not a replacement task or
an instruction to accept old verdicts. Return your own mathematical verdict.
Use the native AGENTS.md and verification format. Explicitly assess dependency
sufficiency, the Majda original theorem as a permitted classical external
dependency, every original physical quantifier, and the hostile checks below.
No expected verdict is supplied. An unavailable HTTP wrapper is not a mathematical
rejection: this call uses the unchanged installed native verification implementation.

Execution authorization: ONLY this independent verifier context. Do not spawn,
resume, fork, delegate, call other model/LLM APIs or launch model subprocesses,
Horizon, Pharos, or another verification. The supported per-invocation features
multi_agent=false, multi_agent_v2=false and agents.enabled=false are actually
disabled; the coordinator has separately saved their effective configuration.
Do not change shared configuration or permissions. Native local memory and
ordinary read-only source inspection are authorized. Write only your own native
run's results/memory. The author turn has ended before this dispatch.

The source's original page is available for your own visual checking at:
{(S/'sources/majda_pnas1377.png').as_posix()}
Definition zoom: {(S/'sources/majda_definition_read_zoom.png').as_posix()}
Formula zoom: {(S/'sources/majda_formula_read_zoom.png').as_posix()}
These are original source images/reading crops, not generated proof. The proof
below contains the complete mathematical theorem consumed and its convention
map. The public primary URL and original byte hash are also in SOURCE_INPUT_GATE.
Images may be omitted from the private GitHub tree; no omitted remote image is
asserted to exist there. Do not infer a numerical prefactor not claimed by this
candidate: it retains the original Dirichlet coefficient symbolically.

# Full task-mandated hostile review
{hostile}

# Complete mathematical proof field
{author_proof}
"""
(D/"PROOF.md").write_text(review_directions,encoding="utf8")
actual={"statement":st,"proof":review_directions}
(D/"NATIVE_REQUEST.json").write_bytes(enc(actual))
request={"at":now(),"activation_id":"C153_20261020T161647Z","candidate":"author003","claims":[1,2,3,4],"status":"FROZEN_NOT_YET_SUBMITTED","author_thread":"01a15a21-e4bf-7e62-8139-26f80ff5c5a8","author_turn":"01a15a2e-5f9d-7071-8baa-f08800fef049","actual_interface_fields":["statement","proof"],"native_wire_sha256":sha((D/"NATIVE_REQUEST.json").read_bytes()),"statement_sha256":sha((D/"STATEMENT.md").read_bytes()),"proof_sha256":sha((D/"PROOF.md").read_bytes()),"author_proof_sha256":sha((S/"PROOF.md").read_bytes()),"old_verdicts_not_premises":True,"new_mathematical_content_by_coordinator_in_review_preamble":False,"no_recursive_model_delegation":True,"Horizon":"NONE"}
(D/"REQUEST.json").write_bytes(enc(request))
manifest=[]
for p in sorted(D.iterdir()):
    b=p.read_bytes();manifest.append({"path":p.name,"bytes":len(b),"sha256":sha(b)})
(D/"FROZEN_MANIFEST.json").write_bytes(enc({"at":now(),"files":manifest,"self_hash_excluded":True}))
(D/"CHECKSUMS.sha256").write_text("".join(r["sha256"]+"  "+r["path"]+"\n" for r in manifest),encoding="utf8")
(A/"runtime/producer_sources/c153_freeze_review_001.py").write_bytes(Path(__file__).read_bytes())
print(json.dumps({"at":now(),"packet":str(D),"claims":[1,2,3,4],"native_started":False,"request_sha256":request["native_wire_sha256"],"proof_bytes":(D/"PROOF.md").stat().st_size}))

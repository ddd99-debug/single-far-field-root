"""Assemble a complete scoped verifier input; never submits any request."""
from pathlib import Path
import hashlib,json,datetime
HERE=Path(__file__).resolve().parent
BASE=HERE.parent.parent
def digest(data): return hashlib.sha256(data).hexdigest()
def emit(name,obj):
    (HERE/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+"\n",encoding="utf-8",newline="\n")
def src(rel,role,expected=None):
    data=(BASE/rel).read_bytes()
    if expected: assert digest(data)==expected,(rel,digest(data),expected)
    return {"path":rel,"bytes":len(data),"sha256":digest(data),"role":role}
oldrel="continuation_005/complex_envelope_refinement/PROOF.md"
old=(BASE/oldrel).read_bytes()
old.decode("utf-8")
(HERE/"dependencies").mkdir(exist_ok=True)
copy=HERE/"dependencies/COMPLEX_ENVELOPE_PROOF.md"
if copy.exists(): assert copy.read_bytes()==old
else: copy.write_bytes(old)
pieces=[
 ("new independent proof","PROOF_MAIN.md"),
 ("exact primary quantitative dependency","PRIMARY_DEPENDENCY.md"),
 ("complete retained complex-envelope proof; its old factor-two conclusion is unchanged",
  "dependencies/COMPLEX_ENVELOPE_PROOF.md")]
parts=[]
fence=chr(96)*8
for label,p in pieces:
    value=(HERE/p).read_text(encoding="utf-8").strip()
    assert fence not in value
    if not parts: parts.append(value)
    else: parts.append("\n\n# Complete accompanying file: "+p+"\n\nRole: "+label+".\n\n"+fence+"text\n"+value+"\n"+fence)
whole="".join(parts)+"\n"
(HERE/"proof.md").write_text(whole,encoding="utf-8",newline="\n")
for _,p in pieces: assert (HERE/p).read_text(encoding="utf-8").strip() in whole
records=[
 src(oldrel,"minimum complete retained mathematical dependency; appended in full"),
 src("continuation_005/complex_envelope_refinement/STATEMENT.md","old statement for scope comparison; not a substitute proof"),
 src(".runtime/generation/results/relay001/continuation_009/NODAL_REGION_GEOMETRY.md",
     "complete independently read native source of the strict-volume candidate; new proof reconstructs all needed arguments",
     "58f11c376e02297934459d494be560f112ed18fffc264e05e463745a09cb82e2"),
 src("continuation_009/native_delta_review/THREE_DIMENSION_COUNT.md",
     "frozen complete count derivation; reproduced independently in new proof",
     "35263658848338d14d3bf91ec1ae7711826692ae46d891981a85f293fcc99cd9"),
 src("continuation_009/native_delta_review/DELTA_REVIEW.md",
     "bounded overlap/provenance context; no novelty or mathematical verdict premise",
     "b646a0236a818207a93fd08e4da523023fae3395a76554abbb0a6de7af1a8c13"),
 src(".runtime/generation/data/relay001/continuation_009.refs/nodal_brasco_franzina_hks.pdf",
     "primary full PDF retained privately; not exported"),
 src(".runtime/generation/data/relay001/continuation_009.refs/nodal_brasco_franzina_hks.txt",
     "existing primary extraction directly read through printed Section 3; not exported")
]
emit("SOURCE_MANIFEST.json",{"base":"independent_relay_001","sources":records,
    "minimum_appended_old_dependency":[oldrel],
    "standard_quantitative_dependency":"Faber-Krahn p=2,N=3 with equality only modulo null sets",
    "prior_verdicts_used":False,"old_sources_modified":False,
    "full_primary_papers_exported":False})
emit("ASSEMBLY_CHECK.json",{"status":"COMPLETE_BYTE_BINDING_ONLY",
    "original_old_proof_equals_dependency_copy":copy.read_bytes()==old,
    "all_three_complete_components_contained_after_newline_normalization":True,
    "assembled_component_paths":[p for _,p in pieces],
    "new_native_calls":0,"new_numerical_experiments":0,
    "preparation_tool_failure_and_repair":"ASSEMBLY_FAILURE_AND_REPAIR.txt",
    "old_scientific_or_runtime_files_modified":False})
def own(name):
    data=(HERE/name).read_bytes()
    data.decode("utf-8")
    return {"path":name,"bytes":len(data),"sha256":digest(data)}
binding={"status":"PREPARED_NOT_SUBMITTED","controller_reserved_label":"M52",
    "statement":own("statement.md"),"proof":own("proof.md"),
    "submission_handle":None,"submitted_by_author":False,
    "original_goal_solved":False,"full_dependencies_inside_proof":True}
emit("PACKAGE_BINDING.json",binding)
names=["statement.md","proof.md","PROOF_MAIN.md","PRIMARY_DEPENDENCY.md",
       "README.md","dependencies/COMPLEX_ENVELOPE_PROOF.md","SOURCE_MANIFEST.json",
       "ASSEMBLY_CHECK.json","PACKAGE_BINDING.json","prepare_packet.py",
       "ASSEMBLY_FAILURE_AND_REPAIR.txt"]
emit("FREEZE_MANIFEST.json",{"frozen_at_utc":datetime.datetime.now(datetime.timezone.utc).isoformat(),
    "status":"PREPARED_NOT_SUBMITTED","files":[own(p) for p in names],
    "no_original_uniqueness_claim":True,"no_phase_winding_reverification_claim":True})
for p in ["statement.md","proof.md","PROOF_MAIN.md","SOURCE_MANIFEST.json","FREEZE_MANIFEST.json"]:
    print(json.dumps(own(p)))
print("Prepared only; original old proof equals dependency copy; all complete components contained.")


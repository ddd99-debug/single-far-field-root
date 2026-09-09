"""Read-only source comparisons; byte-exact copies of four math outputs only."""
from pathlib import Path
import hashlib,json,datetime
HERE=Path(__file__).resolve().parent
BASE=HERE.parent.parent
NATIVE=BASE/".runtime/generation/results/relay001/continuation_009"
def sha(data): return hashlib.sha256(data).hexdigest()
def emit(name,data):
    (HERE/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n",encoding="utf-8",newline="\n")
def record(rel,role):
    data=(BASE/rel).read_bytes()
    data.decode("utf-8")
    return {"path":rel,"bytes":len(data),"sha256":sha(data),"read_scope":role}
expected={}
for line in (NATIVE/"CHECKSUMS.sha256").read_text(encoding="utf-8").splitlines():
    h,sep,p=line.partition("  ")
    if sep: expected[p]=h.lower()
snapshots=[]
(HERE/"native_source_snapshots").mkdir(exist_ok=True)
for name in ["SCOPED_THEOREM_PACKET.md","NODAL_REGION_GEOMETRY.md","PHYSICAL_BRIDGE_ATTACK.md","RESULT.md"]:
    data=(NATIVE/name).read_bytes()
    data.decode("utf-8")
    assert sha(data)==expected["results/relay001/continuation_009/"+name]
    target=HERE/"native_source_snapshots"/name
    if target.exists(): assert target.read_bytes()==data
    else: target.write_bytes(data)
    snapshots.append({"source":str((NATIVE/name).relative_to(BASE)).replace("\\","/"),
        "target":"native_source_snapshots/"+name,"bytes":len(data),
        "sha256":sha(data),"source_native_checksum_match":True,"byte_exact":True})
native=[record(str((NATIVE/n).relative_to(BASE)).replace("\\","/"),"complete read; fresh author proof or result")
        for n in ["SCOPED_THEOREM_PACKET.md","NODAL_REGION_GEOMETRY.md","PHYSICAL_BRIDGE_ATTACK.md","RESULT.md"]]
native +=[record(str((NATIVE/n).relative_to(BASE)).replace("\\","/"),"scope/provenance only; not a mathematical premise")
        for n in ["INITIAL_JUDGMENT.md","FAILED_TESTS.md","FREEZE.json","CHECKSUMS.sha256"]]
old=[
 ("continuation_002/pair_level_attack/PROOF.md","complete proof compared"),
 ("continuation_002/pair_level_attack/AUXILIARY_VORTEX.md","complete proof compared"),
 ("continuation_003/axisymmetric_node_attack/ROTATIONAL_NODE_OBSTRUCTION.md","complete proof compared"),
 ("continuation_003/verification/N2_time_reversal_v1/proof.md","complete proof compared"),
 ("continuation_005/verification/N_finite_envelopes_v1/proof.md","complete proof compared"),
 ("continuation_005/complex_envelope_refinement/PROOF.md","complete proof compared; carrying dependency for count refinement"),
 ("continuation_006/analytic_boundary_bridge/CLOSED_ZERO_SURFACE_CATALOG.md","complete proof compared"),
 ("continuation_006/shape_incidence_continuation/COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md","complete proof compared; base identity only used for overlap"),
 ("continuation_002/verification/M8_three_independence_v1/SOURCE_AUDIT.md","complete source-audit record; unidentified earlier nodal-volume attribution only"),
 ("continuation_002/research/native/physical_branch_attack/SOURCE_AUDIT.md","complete duplicate source-audit record; attribution only"),
 ("continuation_003/research/native/selfadjoint_operator/HOSTILE_TESTS.md","complete source-audit record; superseded for mathematical comparison by full N2 proof"),
 ("continuation_003/research/native/layer_sign_v1/statement.md","complete locator statement; not adopted as a proof premise")
]
emit("SOURCE_BINDING.json",{"kind":"bounded comparison; no verdict premises",
    "native_sources":native,"retained_sources":[record(p,r) for p,r in old],
    "unidentified_earlier_nodal_volume_reference":True,
    "not_a_whole_repository_or_literature_novelty_audit":True})
emit("SNAPSHOT_BINDING.json",{"snapshots":snapshots,"no_full_native_logs_or_papers_exported":True})
emit("MECHANICAL_CHECK.json",{"exit_status":0,"four_native_math_snapshots_match_recorded_native_checksums":True,
    "retained_files_modified":False,"native_files_modified":False,
    "new_native_calls":0,"new_math_numeric_runs":0,
    "actual_search_note":"Initial default rg missed ignored files; targeted --no-ignore searches were then used. One guessed initial-note path and continuation_001 directory were absent; neither was relied on."})
names=["DELTA_REVIEW.md","THREE_DIMENSION_COUNT.md","COUNT_STATEMENT.md","SOURCE_BINDING.json",
       "SNAPSHOT_BINDING.json","MECHANICAL_CHECK.json","freeze_review.py"]
files=[]
for n in names:
    data=(HERE/n).read_bytes()
    data.decode("utf-8")
    files.append({"path":n,"bytes":len(data),"sha256":sha(data)})
files +=[{"path":r["target"],"bytes":r["bytes"],"sha256":r["sha256"]} for r in snapshots]
emit("FREEZE_MANIFEST.json",{"frozen_at_utc":datetime.datetime.now(datetime.timezone.utc).isoformat(),
   "scope":"bounded native-delta comparison and complete three-dimensional component-count refinement",
   "files":files,"native_check_performed":False,"original_goal_solved":False})
for r in files[:3]: print(json.dumps(r))
data=(HERE/"FREEZE_MANIFEST.json").read_bytes()
print(json.dumps({"path":"FREEZE_MANIFEST.json","bytes":len(data),"sha256":sha(data)}))
print("4 native byte snapshots and native CHECKSUMS matched; no source mutations.")


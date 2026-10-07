"""Byte bindings only; no mathematical numerical experiment or native call."""
from pathlib import Path
import hashlib,json,datetime
HERE=Path(__file__).resolve().parent
BASE=HERE.parent.parent
def rawrecord(rel):
    data=(BASE/rel).read_bytes()
    data.decode("utf-8")
    return {"path":rel,"bytes":len(data),"sha256":hashlib.sha256(data).hexdigest()}
def emit(name,obj):
    (HERE/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+"\n",encoding="utf-8",newline="\n")
expected={}
for path in [
    "continuation_009/physical_ray_stokes/SOURCE_BINDING.json",
    "continuation_008/actual_endpoint_attack/final_contrast/completed_sector_transfer/all_first_order_corollary/SOURCE_BINDING.json"]:
    records=json.loads((BASE/path).read_text(encoding="utf-8"))["sources"]
    for r in records:
        if r["path"] in expected:
            assert r["sha256"]==expected[r["path"]]["sha256"]
        expected[r["path"]]=r
chosen=[r["path"] for r in json.loads((BASE/"continuation_009/physical_ray_stokes/SOURCE_BINDING.json").read_text(encoding="utf-8"))["sources"]]
chosen=[r for r in chosen if not any(z in r for z in ["SOURCE_BINDING.json","INITIAL_JUDGMENT.md","CERTIFICATE_REPLAY.certificate.json"])]
chosen += [
 "continuation_006/second_order_independent_attack/HOMOGENEOUS_KERNEL_AND_ROBUSTNESS.md",
 "continuation_007/physical_two_jet/PHYSICAL_TWO_JET_EQUIVALENCE_FROZEN.md",
 "continuation_007/physical_two_jet_hostile_review/COLLAR_AND_STRONG_TAYLOR_SUPPLEMENT.md",
 "continuation_006/shape_incidence_continuation/FAR_FIELD_TOPOLOGY_ADDENDUM.md",
 "continuation_009/physical_ray_stokes/PROOF.md"]
chosen=list(dict.fromkeys(chosen))
expected["continuation_009/physical_ray_stokes/PROOF.md"]={"sha256":"972c07742f0607579bd657dfadb6651502739852fe25862cdf8b0a56b7c72f14","bytes":26099}
source_records=[]
for p in chosen:
    r=rawrecord(p)
    if p in expected:
        assert r["sha256"]==expected[p]["sha256"],(p,r,expected[p])
        assert r["bytes"]==expected[p]["bytes"]
    r["role"]="complete mathematical proof or exact carrying certificate; no verdict premise"
    source_records.append(r)
emit("SOURCE_BINDING.json",{"base":"independent_relay_001","sources":source_records,
     "all_existing_expected_source_hashes_match":True,
     "new_numerical_or_native_run":False,"sources_modified":False})
packetpath="continuation_008/verification/M46_actual_contrast_and_all_first_velocities/proof.md"
packet=rawrecord(packetpath)
whole=(BASE/packetpath).read_text(encoding="utf-8").strip()
contain=[]
additional=[]
for p in chosen:
    if p.startswith("continuation_009/"):
        additional.append(p)
        continue
    text=(BASE/p).read_text(encoding="utf-8").strip()
    present=text in whole
    contain.append({"path":p,"complete_normalized_text_contained":present})
    if not present: additional.append(p)
emit("MINIMAL_PACKET.json",{
 "assembled_old_complete_body":packet,
 "new_statement":"continuation_009/herglotz_curvature/STATEMENT.md",
 "new_proofs":["continuation_009/herglotz_curvature/PROOF.md","continuation_009/herglotz_curvature/ACTUAL_HERGLOTZ_OBSTRUCTION.md"],
 "additional_complete_sources_beyond_old_body":additional,
 "containment_checks":contain,
 "normalization":"Python read_text universal newlines plus strip; all source original bytes are separately hashed",
 "verdicts_used":False})
emit("MECHANICAL_CHECK.json",{"kind":"byte/source/UTF8 and complete-normalized-text containment only",
    "exit_status":0,"source_count":len(source_records),"old_container_bytes":packet["bytes"],
    "contained_old_sources":sum(c["complete_normalized_text_contained"] for c in contain),
    "old_sources_tested":len(contain),
    "extra_sources_beyond_old_body":additional,
    "no_new_math_numerics":True,"no_native_run":True})
names=["PROOF.md","ACTUAL_HERGLOTZ_OBSTRUCTION.md","STATEMENT.md","DEPENDENCIES.md",
       "SOURCE_BINDING.json","MINIMAL_PACKET.json","MECHANICAL_CHECK.json","freeze_sources.py"]
own=[]
for name in names:
    data=(HERE/name).read_bytes()
    data.decode("utf-8")
    own.append({"path":name,"bytes":len(data),"sha256":hashlib.sha256(data).hexdigest()})
emit("FREEZE_MANIFEST.json",{"frozen_at_utc":datetime.datetime.now(datetime.timezone.utc).isoformat(),
 "scope":"exact mapping, forcing countertest, and actual distribution-Herglotz second-jet obstruction",
 "files":own,"source_count":len(source_records),"no_prior_verdict_premise":True,
 "scope_excludes_pointwise_Herglotz_paths_with_nonHerglotz_local_second_jet":True,
 "new_native_or_math_numerical_run":False})
for r in own[:3]: print(json.dumps(r))
data=(HERE/"FREEZE_MANIFEST.json").read_bytes()
print(json.dumps({"path":"FREEZE_MANIFEST.json","bytes":len(data),"sha256":hashlib.sha256(data).hexdigest()}))
print(json.dumps({"additional_complete_sources_beyond_old_body":additional,
    "contained_old_sources":sum(c["complete_normalized_text_contained"] for c in contain),
    "old_sources_tested":len(contain),"source_count":len(source_records)}))


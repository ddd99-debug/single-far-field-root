"""Mechanical source-byte check and freeze; no numerical or native execution."""
from pathlib import Path
import hashlib
import json

HERE=Path(__file__).resolve().parent
BASE=HERE.parent.parent
assert HERE.name=="log_radius_inverse_test"
assert HERE.parent.name=="continuation_008"
THIRD=BASE/"continuation_008"/"third_order_attack"
ENTIRE=BASE/"continuation_008"/"entire_continuation_attack"

def digest(data):
    return hashlib.sha256(data).hexdigest()
def rec(path, role):
    raw=path.read_bytes()
    return {"path":path.relative_to(BASE).as_posix(),"bytes":len(raw),
            "sha256":digest(raw),"role":role}
def dump(name,obj):
    p=HERE/name
    assert p.resolve().parent==HERE
    p.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+"\n",
                 encoding="utf-8",newline="\n")

expected={
    THIRD/"PROOF.md":"c0d6043285cafe9310278588a39539326a84e924e116fb82f3273104a773847e",
    THIRD/"FINITE_ORDER_REALIZATION.md":"d970b94fd797fc595a023d5809c8b273c5ab77813f99938eb6d24081237d00b0",
    THIRD/"STATEMENT.md":"fd2c44ae46e2ab1e112eb191d5c2ec7f9e9f1d2f084ff4c46e891a9091f93f50",
    THIRD/"FREEZE_MANIFEST.json":"1d7f2918dbdf0f9179327ba4f70a018bc5caf050c6cc345ab05f3f7994ce2a6f",
    ENTIRE/"PROOF.md":"f805692049984d3d3d4635e533c81d138aad5be5c4a0b205256d45ca397a2733",
    ENTIRE/"LINEAR_SCALE_DIAGNOSTIC.md":"00511cea839e0ac03d6e4741a1580cf2fb4afb77b106d022ff043ad7e1e03530",
    ENTIRE/"STATEMENT.md":"d876bd1504c6e99707e200bf49a73588fb1bf2c1143fdcfbc6512588b915cf1d",
    ENTIRE/"SOURCE_BINDING.json":"aed0ad08fe6dfdcd02f4b77f3d4092c8a8fe21c36fe64c5dafedee391fc48f8c",
}
sources={}
for path,expected_sha in expected.items():
    item=rec(path,"complete frozen mathematical source" if path.suffix==".md"
             else "frozen provenance; not a verdict premise")
    assert item["sha256"]==expected_sha,str(path)
    sources[item["path"]]=item

third_manifest=json.loads((THIRD/"FREEZE_MANIFEST.json").read_text(encoding="utf-8"))
binding_info=next(x for x in third_manifest["frozen_files"]
                  if x["path"]=="SOURCE_BINDING.json")
binding_item=rec(THIRD/"SOURCE_BINDING.json","complete frozen dependency mapping")
assert binding_item["bytes"]==binding_info["bytes"]
assert binding_item["sha256"]==binding_info["sha256"]
sources[binding_item["path"]]=binding_item

old=json.loads((THIRD/"SOURCE_BINDING.json").read_text(encoding="utf-8"))
for src in old["sources"]:
    item=rec(BASE/src["path"],src.get("role","complete inherited carrying source"))
    assert item["bytes"]==src["bytes"],src["path"]
    assert item["sha256"]==src["sha256"],src["path"]
    sources[item["path"]]=item

old_entire=json.loads((ENTIRE/"SOURCE_BINDING.json").read_text(encoding="utf-8"))
for src in old_entire["sources"]:
    item=rec(BASE/src["path"],"complete inherited entire-continuation carrying source")
    assert item["bytes"]==src["bytes"],src["path"]
    assert item["sha256"]==src["sha256"],src["path"]
    if item["path"] not in sources:
        sources[item["path"]]=item

dump("SOURCE_BINDING.json",{
    "kind":"complete byte-bound sources; no native verdict premise",
    "base":"independent_relay_001",
    "sources":list(sources.values()),
    "fixed_source_hashes_verified":True,
    "old_source_bytes_changed":False,
    "numerical_replay_or_native_call_by_author":False,
})
dump("MECHANICAL_CHECK.json",{
    "kind":"source byte audit only; not a mathematical test",
    "source_count":len(sources),
    "explicit_expected_hash_checks":len(expected),
    "third_order_source_binding_verified_against_frozen_manifest":True,
    "all_inherited_sources_match":True,
    "new_numeric_or_native_run":False,
    "writes_restricted_to":HERE.relative_to(BASE).as_posix(),
})
names=["PROOF.md","FRECHET_INVERSE_COUNTERMODEL.md","STATEMENT.md",
       "SOURCE_AND_SCOPE.md","SOURCE_BINDING.json","MECHANICAL_CHECK.json",
       "freeze_packet.py"]
files=[]
for name in names:
    item=rec(HERE/name,"new candidate file")
    item["path"]=name
    files.append(item)
dump("FREEZE_MANIFEST.json",{
    "kind":"frozen complete bounded log-radius inverse test",
    "status":"author proof candidate; no author native submission",
    "statement":"STATEMENT.md",
    "complete_proofs":["PROOF.md","FRECHET_INVERSE_COUNTERMODEL.md"],
    "files":files,
    "manifest_self_hash_excluded":True,
    "scope":"actual map and cokernel reduction; specified tame failure; separate scalar inverse countermodel",
    "exact_physical_family_constructed_or_excluded":False,
})
for item in files[:3]:
    print(item["path"],item["bytes"],item["sha256"])
manifest=rec(HERE/"FREEZE_MANIFEST.json","manifest")
print("FREEZE_MANIFEST.json",manifest["bytes"],manifest["sha256"])
print("Source records:",len(sources))
print("All old byte checks OK; no mathematical computation or native run.")


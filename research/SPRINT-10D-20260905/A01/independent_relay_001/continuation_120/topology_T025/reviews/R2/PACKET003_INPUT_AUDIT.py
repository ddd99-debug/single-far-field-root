from pathlib import Path
import hashlib, json, difflib

base=Path.cwd()/"results/c018_topology/T025"
old=base/"review_packet002"
new=base/"review_packet003"
own=base/"reviews/R2"
record=base/"records/PACKET002_TO_003_EXACT_CHANGED_TEXT.json"
sha=lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
bind=json.loads((new/"BINDING.json").read_text(encoding="utf-8-sig"))
sources=json.loads((new/"SOURCE_BINDINGS.json").read_text(encoding="utf-8-sig"))
changes=json.loads(record.read_text(encoding="utf-8-sig"))
prior=json.loads((own/"BYTE_BINDINGS_INITIAL.json").read_text(encoding="utf-8-sig"))
prior_hash={entry["name"]:entry["sha256"] for entry in prior["all_files"]}
expected="5b592c2d3c77cc7aee8f1c65eb3c270d68e29092ca4a12b64ac122f10fd312ac"
assert sha(new/"BINDING.json")==expected
mds={e["name"] for e in bind["files"] if e["name"].endswith(".md")}
assert len(mds)==9
assert {e["name"] for e in sources["transformations"]}==mds
assert sha(old/"BINDING.json")==sources["predecessor_binding_sha256"]==prior_hash["BINDING.json"]
summary={"packet":"review_packet003","binding_sha256":expected,
         "changed_text_json_sha256":sha(record),"source_transformations":[],
         "changed_record_checks":[],"read_counts":{}}
changed=set()
for e in sources["transformations"]:
    name=e["name"]
    assert name in mds and Path(name).name==name
    oh,nh=sha(old/name),sha(new/name)
    assert oh==e["old_sha256"]==prior_hash[name],name
    assert nh==e["new_sha256"],name
    assert (oh!=nh)==e["changed"],name
    if oh!=nh: changed.add(name)
    summary["source_transformations"].append({"name":name,"old_sha256":oh,
        "new_sha256":nh,"matches":True,"changed":e["changed"]})
    summary["read_counts"][name]=len((new/name).read_text(encoding="utf-8-sig").splitlines())
assert {e["name"] for e in changes}==changed
print("All 9 source transformations match actual old and new file hashes.")
print("All old file hashes also match R2's packet002 initial byte binding.")
print("Changed-text record SHA256:",sha(record))
for e in changes:
    name=e["name"]
    assert name in changed
    old_lines=(old/name).read_text(encoding="utf-8-sig").splitlines()
    new_lines=(new/name).read_text(encoding="utf-8-sig").splitlines()
    assert old_lines==e["old_lines"],("old text",name)
    assert new_lines==e["new_lines"],("new text",name)
    assert sha(old/name)==e["old_sha256"] and sha(new/name)==e["new_sha256"]
    summary["changed_record_checks"].append({"name":name,
        "old_text_matches":True,"new_text_matches":True,"hashes_match":True})
    print("\nEXACT CHANGE:",name)
    print("\n".join(difflib.unified_diff(old_lines,new_lines,
        fromfile="packet002/"+name,tofile="packet003/"+name,lineterm="",n=1)))
summary["all_passed"]=True
(own/"PACKET003_TEXT_COMPARISON.json").write_text(json.dumps(summary,indent=2)+"\n",encoding="utf-8")
print("\nComplete changed-text record checked:",len(changes),"changed files; all passed.")
print("No mathematical computation, algebra replay, numerical solver or service request.")


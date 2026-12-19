"""Run with Python 3 in the extracted folder. Checks provenance and bytes only."""
from hashlib import sha256
from pathlib import Path
import csv
import json
import sys

if not __debug__:
    sys.exit("Run without -O")
base = Path(__file__).resolve().parent
def require_sha(b):
    return sha256(b).hexdigest()
def obj(p):
    return json.loads(p.read_bytes())
def rec(name):
    return [json.loads(s)["record"] for s in (base/name).read_bytes().splitlines() if s]
def digest(f):
    return require_sha(f.read_bytes())

rows = (base/"SHA256SUMS.txt").read_text(encoding="utf8").splitlines()
files = set()
for row in rows:
    h, name = row.split("  ", 1)
    path = (base/name).resolve()
    assert base in path.parents and name not in files and digest(path) == h, name
    files.add(name)
assert files == {p.relative_to(base).as_posix() for p in base.rglob("*") if p.is_file()
                 and p.name not in ("CB-BAND-20261219.zip", "SHA256SUMS.txt")
                 and "__pycache__" not in p.parts}
from hashlib import sha1
historical=base/'baseline'
with (base/'sources.tsv').open(encoding='utf8', newline='') as f:
    sources={r['path']:r['sha256'] for r in csv.DictReader(f,delimiter='\t')}
with (historical/'files.tsv').open(encoding='utf8', newline='') as f:
    for row in csv.DictReader(f,delimiter='\t'):
        assert digest(historical/row['local_name'])==row['sha256']==sources[row['path_in_repository']]
raw=(historical/'C095-blob.txt').read_bytes()
assert sha1(b'blob '+str(len(raw)).encode()+b'\x00'+raw).hexdigest()=='aad2488611d5e0b451474284eecbd49bc3db2687'
for binding in historical.glob('*-binding.json'):
    name=binding.name.split('-')[0]
    b=obj(binding)
    assert digest(historical/(name+'.md'))==b['proof_sha256']
    assert digest(historical/(name+'-verification.json'))==b['service_sources_sha256']['verification.json']
    assert b['verdict']==obj(historical/(name+'-verification.json'))['verdict']
assert rec('baseline/proof_steps.jsonl')[0]['id']=='75-C1'
assert rec('baseline/failed_paths.jsonl')[0]['id']=='75-CF'
s = obj(base/"status.json")
scope = obj(base/"scope.json")
assert s["status"] == "INCOMPLETE — OPEN" and s["paused"]
assert s["attempts"] == [r["id"] for r in rec("native/band/subgoals.jsonl")]
assert {r.get("branch_id") for r in rec("native/band/failed_paths.jsonl")} >= set(s["attempts"])
assert not s["main_candidate_submitted"] and not s["exact_counterexample"] and not s["formalized"]
assert s["prior_queue_resumed"] == scope["prior_queue_resumed"] == scope["old_goal_resumed"] == False
assert scope["baseline"] == "1373d06f57b2c1befb27d01acbba505819c1a408"
with (base/"sources.tsv").open("r",encoding="utf8", newline="") as f:
    for r in csv.DictReader(f,delimiter="\t"):
        assert len(r["sha256"]) == 64 and r["commit"] == scope["baseline"]
assert digest(base/"prompt.txt") == "f607cc18d616251e4ec267f6b1f281c9a23f7f6bb169cdd57102645b737fd19e"
assert not (base/"native/band/verification_reports.jsonl").exists()
assert any(r.get("id")=="physical-gap" and r["proof"].encode("utf8")==(base/"physical-gap.md").read_bytes() for r in rec("native/band/proof_steps.jsonl"))
assert set(s["reviews"]) >= {"review-"+k for k in ["path","pathv2"]}
assert set(s["usable_scopes"])==set(s["reviews"])-set(s["superseded"])
assert all(s["reviews"][z]["verdict"]=="correct" for z in s["usable_scopes"])
assert not s["full_chain_review"]
assert (base/"work-log.md").read_text("utf8").splitlines()[0]==(base/"prompt.txt").read_text("utf-8-sig").splitlines()[2].split("把这句话")[0]
assert digest(base/"problem.md")=="7884878eb371c879995f9b147f085be054b6f66f1ab8394df5b1cf88bac4166d"
assert {z.name for z in base.glob("review-*")} == set(s["reviews"])
events=[json.loads(l).get("record",{}) for l in (base/"native/band/events.jsonl").read_bytes().splitlines()]
assert {z.stem for z in (base/"receipts").glob("*.jsonl")} == set(s["reviews"])
assert s["research_stopped_by_utc"]==(base/"stop.txt").read_text().strip()
for p in base.rglob("*.jsonl"):
    for line in p.read_bytes().splitlines():
        assert json.loads(line) is not None
for tag, details in s["reviews"].items():
    receipt,=(base/"receipts"/(tag+".jsonl")).read_bytes().splitlines()
    assert events.count(json.loads(receipt))==1
    d = base/tag
    b = obj(d/"binding.json")
    scope = obj(d/"scope.json")
    q = obj(d/"request.json")
    reply = obj(d/"return.json")
    result = obj(d/"verification.json")
    target = base/"native"/details["target"]
    for name, h in b["file_sha256"].items():
        assert digest(d/name) == h, (tag,name)
    assert result == obj(d/"response-body.json")
    assert any(x.get("run_id")==b["run_id"] and x.get("report")==reply for x in events)
    assert details["run_id"] == b["run_id"]
    assert details["sha256_proof"] == scope["proof_sha256"]
    assert details["critical_error_count"] == len(result["verification_report"]["critical_errors"])
    assert details["gap_count"] == len(result["verification_report"]["gaps"])
    assert all(result[k] == reply[k] for k in ("verdict","verification_report","repair_hints"))
    assert result["verdict"] == details["verdict"] == b["verdict"]
    assert obj(target/"meta.json")["problem_id"] == scope["problem_id"]
    assert reply["statement"] == q["statement"] == (target/"statement.md").read_bytes().decode("utf8")
    assert reply in rec((target/"verification_reports.jsonl").relative_to(base))
    assert scope["statement_sha256"] == digest(target/"statement.md")
    assert q["proof"].encode("utf8") == (d/"manuscript.md").read_bytes()
    draft=base/"drafts"/(details["target"]+".md")
    assert draft.read_text(encoding="utf8").strip()==q["proof"].strip()
    assert q["proof"].split("## statement\n")[-1].split("\n\n## proof")[0] == q["statement"]
    assert scope["proof_sha256"] == digest(d/"manuscript.md")
    prompt = (d/"prompt.md").read_text(encoding="utf8")
    assert b["run_id"] in prompt and q["proof"] in prompt and q["statement"] in prompt
    if result["verdict"] == "correct":
        assert not result["verification_report"]["critical_errors"]
        assert not result["verification_report"]["gaps"]
    print(tag, b["run_id"], result["verdict"], scope["scope"])
print("Archive integrity and input/output bindings OK. No mathematical verification performed by this script.")

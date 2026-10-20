from pathlib import Path
from datetime import datetime, timezone, timedelta
import importlib.util, hashlib, json, os, re

ROOT = Path("G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001")
A = ROOT / "continuation_153/activations/20261020T161647Z"
REF = "b24ad4cbc8eace0f27997877c4fcfc739235b3db"
REMOTE = "prompts/RETHLAS_C153_PHYSICAL_HIGH_FREQUENCY_20261020"
OLD = ROOT / "continuation_152/activations/20261020T142647Z"
assert not A.exists(), "Existing activation: inspect, never overwrite"
A.mkdir(parents=True)
(A/"inputs").mkdir()
(A/"runtime").mkdir()
now=lambda: datetime.now(timezone.utc).isoformat()
def save(p,v):
    p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+"\n",encoding="utf8")
t0=datetime(2026,10,20,16,16,47,tzinfo=timezone.utc)
save(A/"RUN_CONTRACT.json", {
    "activation_id":"C153_20261020T161647Z", "run_id":"C153_20261020T161647Z",
    "task":"C153","T0_utc":t0.isoformat(),"hard_end_utc":(t0+timedelta(hours=10)).isoformat(),
    "status":"INPUT_READING_NOT_ACTIVE","T0_basis":"first actual clock tool observation for this authorization; never reset after preparation",
    "max_active_model_roles_recursive":3,"max_native_verification_inflight":1,
    "old_goal_readonly":True,"no_next_round":True,"no_model_dispatched":True
})
spec=importlib.util.spec_from_file_location("c153_existing_private_read",OLD/"publication/archive_nonmodel_002.py")
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
m.OP=A/"runtime";m.WRITE=False
entries=m.api("contents/"+REMOTE+"?ref="+REF)
rows=[]
for e in entries:
    assert e["type"]=="file", "Unexpected input subdirectory; inspect separately"
    b=m.api("contents/"+e["path"]+"?ref="+REF,raw=True)
    assert hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()==e["sha"]
    (A/"inputs"/e["name"]).write_bytes(b)
    rows.append({"path":e["path"],"commit":REF,"bytes":len(b),"sha256":hashlib.sha256(b).hexdigest(),"git_blob_sha1":e["sha"]})
save(A/"runtime/INPUT_BYTE_BINDINGS.json",rows)
checks=A/"inputs/CHECKSUMS.sha256"
if checks.exists():
    verified=[]
    for line in checks.read_text(encoding="utf8-sig").splitlines():
        if not line.strip() or line.startswith("#"):continue
        h,p=line.split(maxsplit=1);p=p.lstrip("*")
        target=A/"inputs"/Path(p).name
        assert target.is_file(),p
        assert hashlib.sha256(target.read_bytes()).hexdigest()==h,p
        verified.append(p)
    save(A/"runtime/CHECKSUM_VERIFICATION.json",{"verified":verified,"all_equal":True,"at":now()})
refs=m.api("git/matching-refs/heads/author/rethlas-c153")
save(A/"runtime/REMOTE_C153_BRANCHES.json",refs)
print(json.dumps({"activation":str(A),"inputs":rows,"remote_c153_refs":refs},ensure_ascii=False))

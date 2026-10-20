from pathlib import Path
from datetime import datetime,timezone
import ctypes,hashlib,json,subprocess,sys

A=Path("G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_153/activations/20261020T161647Z")
R=A/"runtime";D=A/"native/generation/results/c153/review_001"
sys.path.insert(0,str(R));from hard_stop_watchdog import process_time
sha=lambda b:hashlib.sha256(b).hexdigest()
now=lambda:datetime.now(timezone.utc).isoformat()
assert not (R/"NATIVE_REVIEW_LAUNCH_001.json").exists()
reg=json.loads((R/"ROLE_REGISTRY.json").read_bytes())
assert all(x["state"] in ("stopped","completed","not_started") for x in reg["roles"])
assert reg["native_verifications_inflight"]==0
assert not (D/"NATIVE_CALL_STARTED.json").exists()
assert (D/"FROZEN_MANIFEST.json").exists()
quota=json.loads((R/"PRE_REVIEW_QUOTA_GATE.json").read_bytes())
assert quota["ordinary_usage_allowed"] and quota["weekly_remaining_percent"]>5
assert (datetime.now(timezone.utc)-datetime.fromisoformat(quota["at_utc"].replace("Z","+00:00"))).total_seconds()<900
argv=["C:/Users/dell/src/Rethlas/agents/verification/.venv-win/Scripts/python.exe",str(R/"native_review_owned_001.py"),str(D)]
out=open(D/"LAUNCH_STDOUT.txt","wb");err=open(D/"LAUNCH_STDERR.txt","wb")
p=subprocess.Popen(argv,cwd=R,stdout=out,stderr=err,creationflags=subprocess.CREATE_NO_WINDOW)
out.close();err.close()
record={"at":now(),"activation_id":"C153_20261020T161647Z","pid":p.pid,"creation_time_100ns":process_time(p.pid),"argv":argv,"owner":"C153 coordinator","role":"native_verifier_review_001","parent":"root coordinator","requested_model":"gpt-6-astra","requested_effort":"ultra","requested_tier":"priority","backend_attestation":"UNKNOWN","runner_sha256":sha((R/"native_review_owned_001.py").read_bytes()),"request_sha256":sha((D/"NATIVE_REQUEST.json").read_bytes()),"native_run_pending_allocation":True,"no_new_goal":True,"no_recursive_delegation":True}
(R/"NATIVE_REVIEW_LAUNCH_001.json").write_text(json.dumps(record,ensure_ascii=False,indent=2)+"\n",encoding="utf8")
(R/"producer_sources/c153_launch_review_001.py").write_bytes(Path(__file__).read_bytes())
print(json.dumps(record,ensure_ascii=False))

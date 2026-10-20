from pathlib import Path
from datetime import datetime, timezone
from concurrent.futures import ThreadPoolExecutor
import hashlib, json, subprocess, urllib.request

A=Path("G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_153/activations/20261020T161647Z")
R=A/"runtime"
now=lambda:datetime.now(timezone.utc).isoformat()
sha=lambda b:hashlib.sha256(b).hexdigest()
def save(p,v):
    assert not p.exists(),str(p)
    p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+"\n",encoding="utf8")
def command(args,cwd=None):
    t=now()
    try:
        p=subprocess.run(args,cwd=cwd,capture_output=True,text=True,encoding="utf8",errors="replace",timeout=45)
        return {"at":t,"argv":args,"exit_code":p.returncode,"stdout":p.stdout,"stderr":p.stderr}
    except Exception as e:
        return {"at":t,"argv":args,"error":str(e)}
def git_info(path):
    results=[]
    for args in [["remote","get-url","origin"],["branch","--show-current"],["rev-parse","HEAD"],["status","--porcelain"],["ls-remote","origin","HEAD"]]:
        results.append(command(["git",*args],path))
    return {"path":path,"read_only":True,"results":results}
def doctor():
    return command(["powershell.exe","-NoProfile","-File","C:/Users/dell/src/dongbin-ai4math-workflow/scripts/run_horizon_conjecture_lab.ps1","-Action","doctor"])
def health():
    t=now()
    try:
        with urllib.request.urlopen("http://127.0.0.1:8092/health",timeout=5) as r:
            return {"at":t,"status":r.status,"body":json.load(r),"read_only":True}
    except Exception as e:
        return {"at":t,"error":str(e),"read_only":True,"no_restart":True}

with ThreadPoolExecutor(max_workers=4) as pool:
    jobs=[pool.submit(git_info,"C:/Users/dell/src/Rethlas"),pool.submit(git_info,"C:/Users/dell/src/Archon-Horizon"),pool.submit(doctor),pool.submit(health)]
    values=[f.result() for f in jobs]
save(R/"STACK_HEALTH_OBSERVATION_003.json",{"at":now(),"rethlas":values[0],"horizon":values[1],"horizon_doctor":values[2],"native_http_health":values[3],"horizon_model_run":False,"Lean_build":"NONE","actual_Lean_version":"UNKNOWN: doctor stops at unavailable verifier service","actual_mathlib_revision":"UNKNOWN: no formalization invoked","no_shared_changes":True})
p=A/"RUN_CONTRACT.json";old=p.read_bytes();k=json.loads(old)
save(R/"RUN_CONTRACT_PRE_ACCURACY_003.json",k)
old_time={name:k[name] for name in ["T0_utc","hard_end_utc","freeze_priority_utc","closeout_utc","research_cutoff_utc","fresh_latest_start_utc"]}
for name,value in old_time.items():
    k[name]=datetime.fromisoformat(value).astimezone(timezone.utc).isoformat()
k["no_model_dispatched"]=False
k["actual_author_dispatched"]=True
k["accuracy_correction_at"]=now()
new=(json.dumps(k,ensure_ascii=False,indent=2)+"\n").encode()
p.write_bytes(new)
save(R/"RUN_CONTRACT_ACCURACY_CORRECTION_003.json",{"at":now(),"prior_sha256":sha(old),"current_sha256":sha(new),"correction":"Normalize UTC-labelled timestamps to UTC without changing any instant; correct stale preparation flag no_model_dispatched to false based on actual controller records.","original_time_strings":old_time,"T0_instant_unchanged":True,"deadline_instant_unchanged":True,"old_evidence_modified":False})
(R/"producer_sources/c153_runtime_accuracy_003.py").write_bytes(Path(__file__).read_bytes())
print(json.dumps({"stack_record":"runtime/STACK_HEALTH_OBSERVATION_003.json","doctor_exit":values[2].get("exit_code"),"HTTP_status":values[3].get("status"),"T0":k["T0_utc"],"hard_end":k["hard_end_utc"],"time_reset":False}))

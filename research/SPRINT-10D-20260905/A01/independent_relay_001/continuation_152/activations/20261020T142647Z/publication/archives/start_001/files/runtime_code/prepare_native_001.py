from pathlib import Path
from datetime import datetime,timezone
import json,hashlib,importlib.util,base64,concurrent.futures,shutil,subprocess,urllib.request,os
A=Path(__file__).resolve().parents[1];R=A.parents[2];REPO=R.parents[3]
OLD=R/"continuation_151/activations/20261020T080540Z";N=A/"native/generation"
sha=lambda b:hashlib.sha256(b).hexdigest()
def save(p,v):
 p.parent.mkdir(parents=True,exist_ok=True);t=p.with_suffix(p.suffix+".tmp");t.write_text(json.dumps(v,ensure_ascii=False,indent=2)+"\n",encoding="utf8");os.replace(t,p)
spec=importlib.util.spec_from_file_location("c152_source_channel",OLD/"publication/archive_nonmodel_001.py")
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);m.OP=A/"runtime";m.WRITE=False;m.channel()
rows=json.loads((A/"inputs/SOURCE_BINDINGS.json").read_bytes())["sources"]
dest=N/"data/c152.refs";dest.mkdir(parents=True,exist_ok=True)
# Existing exact local snapshots and previous source copies are only caches.
cache={}
for root in [OLD/"publication/snapshots",OLD/"native/generation/data/c151.refs"]:
 for p in root.rglob("*"):
  if p.is_file() and p.stat().st_size<2000000:
   b=p.read_bytes();cache.setdefault(sha(b),p)
def get(e):
 p=dest/e["id"];cached=cache.get(e["sha256"])
 if cached:b=cached.read_bytes();provenance="exact local immutable cache"
 else:b=m.api("contents/"+e["repository_path"]+"?ref="+e["immutable_commit"],raw=True);provenance="GitHub fixed-ref raw"
 assert len(b)==e["bytes"] and sha(b)==e["sha256"],e["id"]
 blob=hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest();assert blob==e["git_blob_sha1"]
 p.write_bytes(b)
 return {"id":e["id"],"label":e["repository_path"],"local":str(p.relative_to(N)).replace("\\","/"),
         "ref":e["immutable_commit"],"remote_path":e["repository_path"],"path":e["repository_path"],
         "bytes":len(b),"sha256":sha(b),"git_blob_sha1":blob,"restored_exact":True,
         "retrieval":provenance,"read_scope":"RESTORED_NOT_YET_READ"}
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:restored=list(pool.map(get,rows))
save(dest/"FIXED_SOURCE_MAP.json",restored);save(A/"runtime/SOURCE_RESTORE.json",restored)
for name in ["AGENTS.md",".codex",".agents"]:
 s=Path("C:/Users/dell/src/Rethlas/agents/generation")/name
 if s.is_dir():shutil.copytree(s,N/name,ignore=shutil.ignore_patterns("__pycache__","*.pyc"))
 elif s.is_file():shutil.copyfile(s,N/name)
shutil.copytree(A/"inputs",dest/"fixed_input")
shutil.copyfile(A/"START_AUTHORIZATION.md",dest/"START_AUTHORIZATION.md")
shutil.copyfile(A/"inputs/TASK.md",N/"data/c152.md")
for name in ["hard_stop_watchdog.py","deadline_archive_001.py","native_review_owned.py","native_controller_002.py","read_final_native_state_001.py","finish_c151_controls_002.py","prepare_review_001.py","bind_native_review_001.py"]:
 s=(OLD/"runtime"/name).read_text(encoding="utf8").replace("C151","C152").replace("c151","c152").replace("20261020T080540Z","20261020T142647Z")
 out=A/"runtime"/name.replace("c151","c152");out.write_text(s,encoding="utf8");compile(s,str(out),"exec")
s=(OLD/"publication/archive_nonmodel_001.py").read_text(encoding="utf8").replace("C151","C152").replace("c151","c152").replace("20261020T080540Z","20261020T142647Z")
s=s.replace("173d99f711afff7e0bc70d22aaeec05fb57dbcbf","7de56cf2d0482149f1139a88f9949354986068aa")
s=s.replace("author/rethlas-c152-inner-disk-cauchy-20261020","author/rethlas-c152-physical-realizability-20261020")
(A/"publication/archive_nonmodel_001.py").write_text(s,encoding="utf8");compile(s,"c152_archive","exec")
save(A/"publication/ARCHIVER_IDENTITY.json",{"sha256":sha(s.encode()),"derived_from":"C151 existing private single-writer nonmodel archive","branch":"author/rethlas-c152-physical-realizability-20261020","baseline":"7de56cf2d0482149f1139a88f9949354986068aa","shared_files_modified":False})
st=[]
for repo in ["C:/Users/dell/src/Rethlas","C:/Users/dell/src/Archon-Horizon"]:
 item={"repo":repo}
 for key,args in [("HEAD",["rev-parse","HEAD"]),("branch",["branch","--show-current"]),("remote",["remote","-v"]),("status",["status","--short"]),("upstream",["ls-remote","origin","HEAD"])]:
  try:
   z=subprocess.run(["git","-C",repo]+args,capture_output=True,text=True,encoding="utf8",timeout=30);item[key]={"returncode":z.returncode,"output":z.stdout,"error":z.stderr}
  except Exception as e:item[key]={"error":str(e)}
 st.append(item)
save(A/"runtime/STACK_IDENTITY.json",st)
try:
 with urllib.request.urlopen("http://127.0.0.1:8092/health",timeout=5) as f:v=json.load(f)
except Exception as e:v={"status":"UNAVAILABLE","error_type":type(e).__name__,"error":str(e),"no_restart":True}
save(A/"runtime/VERIFIER_HEALTH.json",v)
ps="C:/Users/dell/.cache/codex-runtimes/codex-primary-runtime/dependencies/native/powershell/pwsh.exe"
z=subprocess.run([ps,"-NoProfile","-File","C:/Users/dell/src/dongbin-ai4math-workflow/scripts/run_horizon_conjecture_lab.ps1","doctor"],capture_output=True,timeout=30)
(A/"runtime/HORIZON_DOCTOR.txt").write_bytes(z.stdout+z.stderr)
save(A/"runtime/HORIZON_DOCTOR_STATUS.json",{"returncode":z.returncode,"no_restart":True,"no_model_request":True})
K=json.loads((A/"RUN_CONTRACT.json").read_bytes())
save(A/"runtime/ROLE_REGISTRY.json",{"activation_id":K["run_id"],"hard_end_utc":K["hard_end_utc"],"native_verifications_inflight":0,"roles":[]})
(A/"runtime/commands").mkdir(exist_ok=True)
save(A/"runtime/BOOTSTRAP_FAILURE_RECORD.json",{"failure":"initial root-log pattern required exact suffix; archived root log has additional immutable id suffix","repair":"matched same root id prefix only; exactly one log; exported only authorization and task metadata","mathematical_rejection":False,"T0_preserved":True,"no_model_dispatch_before_fix":True})
print(json.dumps({"sources":len(restored),"native_workspace":str(N),"prepared":True}))

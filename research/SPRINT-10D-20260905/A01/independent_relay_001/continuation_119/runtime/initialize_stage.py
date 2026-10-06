"""C119 authentic inputs/boundaries only, existing native read-only entry reused."""
from pathlib import Path
from datetime import datetime,timezone,timedelta
import hashlib,json,subprocess
A=Path(__file__).resolve().parents[1];R=A.parent;OLD=R/"continuation_118";REPO=R.parents[3]
G=R/"continuation_097/native/generation";P=G/"results/c018_topology/T024"
BASE="52d0461bb7dff49fc4d004d37ed95f0467fb75ca";T0=datetime.fromisoformat("2026-10-06T09:49:19+00:00")
sha=lambda b:hashlib.sha256(b).hexdigest()
def new(p,b):
    assert not p.exists(),str(p)
    p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(b)
def js(p,v):new(p,(json.dumps(v,ensure_ascii=False,indent=2)+"\n").encode("utf-8"))
def git(*a):return subprocess.run(["git","-c","core.longpaths=true","-c","core.fsmonitor=false",*a],cwd=REPO,capture_output=True,check=True).stdout
raw=Path("C:/Users/dell/Downloads/C119_FIELD_TRANSPORT_AND_STRONG_RESPONSE_TASK.md").read_bytes()
assert sha(raw)=="48b284d87bfaa677abd69d729e456e2ea2c7f132989a25debe867d75a01c5d1a"
assert not (G/"data/c018_topology/T024.md").exists() and not P.exists()
new(A/"USER_TASK.md",raw);new(A/"CURRENT_GOAL_OBJECTIVE.md",(OLD/"CURRENT_GOAL_OBJECTIVE.md").read_bytes())
bound={"T0":T0.isoformat(),"T0_basis":"First current clock observation after complete attachment read; never reset","checkpoint_utc":(T0+timedelta(hours=3)).isoformat(),"stop_new_discovery_utc":(T0+timedelta(hours=9)).isoformat(),"hard_deadline_utc":(T0+timedelta(hours=12)).isoformat(),"review_closeout_reserved_hours":3,
"baseline":BASE,"same_goal_native":"01a0fb2c-a632-7ac3-bb69-45d6ec7d9611","old_goal":"01a080e3-282a-72b1-9b37-66bc1ef76205","native_workspace":str(G),"native_problem":"c018_topology/T024","native_results":str(P),"new_goal_or_lead":False,"max_authors":3,"max_independent_reviewers":2,"native_peak_cap":4,"requested_math_model":"gpt-6-astra","requested_math_effort":"ultra","upstream_execution_identity":"UNKNOWN","automatic_C120":False,"RH_MODE":"RETHLAS_ONLY","history_visibility":"HISTORY_AWARE targeted exact scope; C107 index reused not rebuilt","default_fixed_source_labels":True,"control_drift":"determined by full including-c walls, not prescribed damping","control_plane":"Supported finite owner-message entry; no supported Goal resume claim","new_floating_scattering":0,"new_optimization_scan":0,"new_numerical_continuation":0,"new_large_interval_sweep":0,"frozen_predictors":["C115 affine","C115 repaired beta secant"],"legacy_read_handle34478":"UNKNOWN, unprobed/not killed"}
js(A/"BOUNDARY.json",bound)
head=git("rev-parse","HEAD").decode().strip();branch=git("branch","--show-current").decode().strip()
assert head=="006686eddaa0575e1fe113c3b28612000d0020ee" and branch=="author/sprint10d-a01-independent-control"
remote=git("ls-remote","origin","refs/heads/"+branch).decode().split()[0];assert remote==BASE
status=git("status","--porcelain=v1","-z");new(A/"runtime/INITIAL_LOCAL_STATUS.z",status)
js(A/"runtime/T0_INPUT_RECEIPT.json",{"T0":bound["T0"],"at":datetime.now(timezone.utc).isoformat(),"task_bytes":len(raw),"task_sha256":sha(raw),"local_head":head,"branch":branch,"remote_author_head":remote,"index_sha256":sha((REPO/".git/index").read_bytes()),"status_sha256":sha(status),"model_test_requests":0,"goal_mutations":0,"history_reset":False})
configs=json.loads((OLD/"runtime/UNCHANGED_NATIVE_CONFIG_SOURCES.json").read_bytes())
for row in configs:
    b=Path(row["path"]).read_bytes();assert len(b)==row["bytes"] and sha(b)==row["sha256"]
js(A/"runtime/UNCHANGED_NATIVE_CONFIG_SOURCES.json",configs)
old=[]
for top in ("data","memory","results"):
    for f in sorted((G/top).rglob("*")):
        if f.is_file():
            b=f.read_bytes();old.append({"path":f.relative_to(G).as_posix(),"bytes":len(b),"sha256":sha(b)})
js(A/"runtime/OLD_NATIVE_BOUNDARY_HASHES.json",{"at":datetime.now(timezone.utc).isoformat(),"files":old,"scope":"Prior data/memory/results before T024; byte guards not semantic reads"})
entries=json.loads((OLD/"INPUT_MANIFEST.json").read_bytes())["entries"]
for row in entries:
    b=(G/row["staged_path"]).read_bytes();assert len(b)==row["bytes"] and sha(b)==row["sha256"]
    row["reuse_status"]="EXACT_EXISTING_ALIAS; old proof scope only, no verdict inheritance"
names=["RESULT.md","RESUME.md","ROOT_MATHEMATICAL_ADJUDICATION.md","ROOT_READ_SCOPE.md","VERIFICATION_DISPOSITION.md"]
names.extend(f.relative_to(OLD).as_posix() for f in sorted((OLD/"topology_T023").rglob("*.md")) if "prompt_lineage" not in f.parts)
for rel in dict.fromkeys(names):
    f=OLD/rel;b=f.read_bytes();rp=f.relative_to(REPO).as_posix()
    assert git("show",BASE+":"+rp)==b,rp
    dst="inputs/c119/C118/"+rel;new(G/dst,b)
    entries.append({"source_commit":BASE,"source_repo_path":rp,"staged_path":dst,"bytes":len(b),"sha256":sha(b),"reuse_status":"C118 AUTHOR_RESEARCH only; independently reconstruct before carrying, no verdict inheritance"})
for rel in ('RESUME_POST_ARCHIVE004.md','FINAL_STAGE_READBACK.json'):
    f=OLD/rel;b=f.read_bytes();dst='inputs/c119/C118/'+rel;new(G/dst,b)
    entries.append({'source_commit':None,'source_local_path':str(f),'staged_path':dst,'bytes':len(b),'sha256':sha(b),'reuse_status':'LOCAL genuine post-archive recovery observation, no acceptance inheritance'})
manifest={"schema":"c119-exact-inputs-v1","baseline":BASE,"entries":entries,"corpus_rebuilt":False,"acceptance_inherited":False,"authority":"Actual human C119 task and authorization; C118 exact frozen sources with erratum","privacy":"No hidden/full private transcript/credential export"}
js(A/"INPUT_MANIFEST.json",manifest);new(G/"INPUT_MANIFEST_C119.json",(A/"INPUT_MANIFEST.json").read_bytes())
new(G/"BOUNDARY_C119.json",(A/"BOUNDARY.json").read_bytes());new(G/"CURRENT_GOAL_OBJECTIVE_C119.md",(A/"CURRENT_GOAL_OBJECTIVE.md").read_bytes())
prompt=(A/"NATIVE_STAGE_PROMPT.md").read_bytes()
new(G/"data/c018_topology/T024.md",prompt);new(G/"data/c018_topology/T024/refs/USER_TASK.md",raw);new(G/"data/c018_topology/T024/refs/USER_AUTHORIZATION.md",(A/"USER_AUTHORIZATION.md").read_bytes())
new(G/"inputs/c119/CURRENT_DISPATCH/lead_001.md",prompt);js(P/"INPUT_BOUNDARY.json",bound)
records=[]
for src,rel,kind in ((A/"USER_TASK.md","web_tasks/C119_FIELD_TRANSPORT_AND_STRONG_RESPONSE_TASK.md","ORIGINAL_ATTACHMENT_BYTES"),(A/"USER_AUTHORIZATION.md","received_request/C119_USER_AUTHORIZATION.md","ACTUAL_VISIBLE_USER_TEXT_UTF8_SERIALIZATION"),(A/"NATIVE_STAGE_PROMPT.md","dispatch/lead_001.md","ACTUAL_VISIBLE_PREBOUND_PROMPT")):
    b=src.read_bytes();new(A/"prompt_lineage"/rel,b);records.append({"kind":kind,"archive":rel,"bytes":len(b),"sha256":sha(b),"reconstructed":False})
js(A/"prompt_lineage/SOURCE_MANIFEST_INITIAL.json",{"records":records,"baseline":BASE,"dispatch_pending":True,"old_prompts":"True existing C118 originals referenced; not reconstructed","hidden_private_transcript_exported":False})
src=OLD/"runtime/read_native_state.py"
new(A/"runtime/read_native_state.py",src.read_text(encoding="utf-8").replace("c116","c119").replace("C118","C119").encode("utf-8"))
js(A/"runtime/ENTRY_ADAPTATION.json",{"source":str(src),"source_sha256":sha(src.read_bytes()),"destination":"runtime/read_native_state.py","change":"Labels only; same read-only supported APIs, no Goal mutation/turn/model-test/service restart"})
new(A/"CURRENT_STAGE_REGISTRATION.md",b"C119 T024 same Goal/native; same actual field, two-wall transport, full-tail correlation and strong wall budget. No C120.\n")
new(A/"RESUME.md",b"C119 authorized authentic input frozen. Main native NOT_STARTED pending supported binding/read-only delta checks. CB/SC UNRESOLVED. No Goal resume claim.\n")
js(A/"runtime/INPUT_SETUP_RECEIPT.json",{"at":datetime.now(timezone.utc).isoformat(),"task_bytes":len(raw),"task_sha256":sha(raw),"old_files_pinned":len(old),"entries":len(entries),"source_commit":BASE,"old_files_modified":False})
print(json.dumps({"T0":bound["T0"],"hard_deadline":bound["hard_deadline_utc"],"task_bytes":len(raw),"task_sha256":sha(raw),"old_files_pinned":len(old),"entries":len(entries),"new_model_requests":0}))

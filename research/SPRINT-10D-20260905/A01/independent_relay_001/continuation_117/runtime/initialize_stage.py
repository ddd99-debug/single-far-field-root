"""C117 authentic inputs/boundaries only, existing native read-only entry reused."""
from pathlib import Path
from datetime import datetime,timezone,timedelta
import hashlib,json,subprocess
A=Path(__file__).resolve().parents[1];R=A.parent;OLD=R/"continuation_116";REPO=R.parents[3]
G=R/"continuation_097/native/generation";P=G/"results/c018_topology/T022"
BASE="2958c1110f73ee3bc1afc0edc7f8f4a035d5c5b6";T0=datetime.fromisoformat("2026-10-06T03:25:26+00:00")
sha=lambda b:hashlib.sha256(b).hexdigest()
def new(p,b):
    assert not p.exists(),str(p)
    p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(b)
def js(p,v):new(p,(json.dumps(v,ensure_ascii=False,indent=2)+"\n").encode("utf-8"))
def git(*a):return subprocess.run(["git","-c","core.longpaths=true","-c","core.fsmonitor=false",*a],cwd=REPO,capture_output=True,check=True).stdout
raw=Path("C:/Users/dell/Downloads/C117_FREE_CONTROL_DRIFT_AND_NORMALIZED_FAMILY_TASK.md").read_bytes()
assert sha(raw)=="4b2694ac4fc03f05dea4b43cc8b100db6691eff50459556ea02c9be1b4b07652"
assert not (G/"data/c018_topology/T022.md").exists() and not P.exists()
new(A/"USER_TASK.md",raw);new(A/"CURRENT_GOAL_OBJECTIVE.md",(OLD/"CURRENT_GOAL_OBJECTIVE.md").read_bytes())
bound={"T0":T0.isoformat(),"T0_basis":"First current clock observation after complete attachment read; never reset","checkpoint_utc":(T0+timedelta(hours=3)).isoformat(),"stop_new_discovery_utc":(T0+timedelta(hours=9)).isoformat(),"hard_deadline_utc":(T0+timedelta(hours=12)).isoformat(),"review_closeout_reserved_hours":3,
"baseline":BASE,"same_goal_native":"01a0fb2c-a632-7ac3-bb69-45d6ec7d9611","old_goal":"01a080e3-282a-72b1-9b37-66bc1ef76205","native_workspace":str(G),"native_problem":"c018_topology/T022","native_results":str(P),"new_goal_or_lead":False,"max_authors":3,"max_independent_reviewers":2,"native_peak_cap":4,"requested_math_model":"gpt-6-astra","requested_math_effort":"ultra","upstream_execution_identity":"UNKNOWN","automatic_C118":False,"RH_MODE":"RETHLAS_ONLY","history_visibility":"HISTORY_AWARE targeted exact scope; C107 index reused not rebuilt","default_fixed_source_labels":True,"control_drift":"determined by full including-c walls, not prescribed damping","control_plane":"Supported finite owner-message entry; no supported Goal resume claim","new_floating_scattering":0,"new_optimization_scan":0,"new_numerical_continuation":0,"new_large_interval_sweep":0,"frozen_predictors":["C115 affine","C115 repaired beta secant"],"legacy_read_handle34478":"UNKNOWN, unprobed/not killed"}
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
js(A/"runtime/OLD_NATIVE_BOUNDARY_HASHES.json",{"at":datetime.now(timezone.utc).isoformat(),"files":old,"scope":"Prior data/memory/results before T022; byte guards not semantic reads"})
entries=json.loads((OLD/"INPUT_MANIFEST.json").read_bytes())["entries"]
for row in entries:
    b=(G/row["staged_path"]).read_bytes();assert len(b)==row["bytes"] and sha(b)==row["sha256"]
    row["reuse_status"]="EXACT_EXISTING_ALIAS; old proof scope only, no verdict inheritance"
names=["RESULT.md","RESUME.md","ROOT_REVIEW_ADJUDICATION.md","ROOT_READ_SCOPE.md","VERIFICATION_DISPOSITION.md","topology_T021/ACTUAL_AUGMENTED_SEED_FAMILY.md","topology_T021/AUGMENTED_RESPONSE_AND_CONTROL_DRIFT.md","topology_T021/ERRATA_AND_SCOPE_QUALIFICATION.md","topology_T021/REVIEW_PROVENANCE_CLARIFICATION_001.md"]
names.extend(f.relative_to(OLD).as_posix() for f in sorted((OLD/"topology_T021/review_packet001").rglob("*")) if f.is_file())
names.extend(f.relative_to(OLD).as_posix() for f in sorted((OLD/"topology_T021/reviews").rglob("*")) if f.is_file() and f.suffix.lower() in (".md",".json",".sha256"))
for rel in dict.fromkeys(names):
    f=OLD/rel;b=f.read_bytes();rp=f.relative_to(REPO).as_posix()
    assert git("show",BASE+":"+rp)==b,rp
    dst="inputs/c117/C116/"+rel;new(G/dst,b)
    entries.append({"source_commit":BASE,"source_repo_path":rp,"staged_path":dst,"bytes":len(b),"sha256":sha(b),"reuse_status":"C116 bounded finding with separate qualification; all old carrying premises explicitly retained"})
manifest={"schema":"c117-exact-inputs-v1","baseline":BASE,"entries":entries,"corpus_rebuilt":False,"acceptance_inherited":False,"authority":"Actual human C117 task and authorization; C116 exact frozen sources with erratum","privacy":"No hidden/full private transcript/credential export"}
js(A/"INPUT_MANIFEST.json",manifest);new(G/"INPUT_MANIFEST_C117.json",(A/"INPUT_MANIFEST.json").read_bytes())
new(G/"BOUNDARY_C117.json",(A/"BOUNDARY.json").read_bytes());new(G/"CURRENT_GOAL_OBJECTIVE_C117.md",(A/"CURRENT_GOAL_OBJECTIVE.md").read_bytes())
prompt=(A/"NATIVE_STAGE_PROMPT.md").read_bytes()
new(G/"data/c018_topology/T022.md",prompt);new(G/"data/c018_topology/T022/refs/USER_TASK.md",raw);new(G/"data/c018_topology/T022/refs/USER_AUTHORIZATION.md",(A/"USER_AUTHORIZATION.md").read_bytes())
new(G/"inputs/c117/CURRENT_DISPATCH/lead_001.md",prompt);js(P/"INPUT_BOUNDARY.json",bound)
records=[]
for src,rel,kind in ((A/"USER_TASK.md","web_tasks/C117_FREE_CONTROL_DRIFT_AND_NORMALIZED_FAMILY_TASK.md","ORIGINAL_ATTACHMENT_BYTES"),(A/"USER_AUTHORIZATION.md","received_request/C117_USER_AUTHORIZATION.md","ACTUAL_VISIBLE_USER_TEXT_UTF8_SERIALIZATION"),(A/"NATIVE_STAGE_PROMPT.md","dispatch/lead_001.md","ACTUAL_VISIBLE_PREBOUND_PROMPT")):
    b=src.read_bytes();new(A/"prompt_lineage"/rel,b);records.append({"kind":kind,"archive":rel,"bytes":len(b),"sha256":sha(b),"reconstructed":False})
js(A/"prompt_lineage/SOURCE_MANIFEST_INITIAL.json",{"records":records,"baseline":BASE,"dispatch_pending":True,"old_prompts":"True existing C116 originals referenced; not reconstructed","hidden_private_transcript_exported":False})
src=OLD/"runtime/read_native_state.py"
new(A/"runtime/read_native_state.py",src.read_text(encoding="utf-8").replace("c116","c117").replace("C116","C117").encode("utf-8"))
js(A/"runtime/ENTRY_ADAPTATION.json",{"source":str(src),"source_sha256":sha(src.read_bytes()),"destination":"runtime/read_native_state.py","change":"Labels only; same read-only supported APIs, no Goal mutation/turn/model-test/service restart"})
new(A/"CURRENT_STAGE_REGISTRATION.md",b"C117 T022 same Goal/native; fixed labels, free real controls, complete walls/source/geometry and terminal control map. No C118.\n")
new(A/"RESUME.md",b"C117 authorized authentic input frozen. Main native NOT_STARTED pending supported binding/read-only delta checks. CB/SC UNRESOLVED. No Goal resume claim.\n")
js(A/"runtime/INPUT_SETUP_RECEIPT.json",{"at":datetime.now(timezone.utc).isoformat(),"task_bytes":len(raw),"task_sha256":sha(raw),"old_files_pinned":len(old),"entries":len(entries),"source_commit":BASE,"old_files_modified":False})
print(json.dumps({"T0":bound["T0"],"hard_deadline":bound["hard_deadline_utc"],"task_bytes":len(raw),"task_sha256":sha(raw),"old_files_pinned":len(old),"entries":len(entries),"new_model_requests":0}))

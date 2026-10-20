from pathlib import Path
from datetime import datetime, timezone, timedelta
import hashlib, importlib.util, json, shutil, os
ROOT=Path("G:/RH_A01_20260908_001")
RELAY=ROOT/"publication/research/SPRINT-10D-20260905/A01/independent_relay_001"
A=RELAY/"continuation_154/activations/20261020T180002Z"
OLD=RELAY/"continuation_153/activations/20261020T161647Z"
INPUT=ROOT/"C154_INPUT_READ_20261020T180002Z"
boot=json.loads((ROOT/"C154_BOOTSTRAP_20261020T180002Z.json").read_text(encoding="utf-8-sig"))
readback=json.loads((INPUT/"INPUT_READBACK.json").read_bytes())
assert not readback["author_branch_C154_or_successor_matches"]
assert not A.exists(), "Reconcile existing activation; never overwrite"
A.mkdir(parents=True)
N=A/"native/generation"; R=A/"runtime"; P=A/"publication"
for p in (N,R,P,A/"coordinator",R/"commands",R/"producer_sources"):p.mkdir(parents=True,exist_ok=True)
def save(p,v):
    p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+"\n",encoding="utf8")
sha=lambda b:hashlib.sha256(b).hexdigest()
shutil.copytree(INPUT,A/"inputs",ignore=shutil.ignore_patterns("github_get_logs"))
shutil.copyfile(ROOT/"C154_BOOTSTRAP_20261020T180002Z.json",R/"T0_BINDING.json")
for p in Path("G:/").glob("c154_*.py"):shutil.copyfile(p,R/"producer_sources"/p.name)
save(R/"BOOTSTRAP_FAILURES.json",{"errors":[
    "001: private operation log directory omitted; API refused before access",
    "002: fixed directory contains coordinator_audits; file-only assertion failed",
    "003: checksum nested path flattened; FileNotFoundError",
    "004: full recursive input read and all 19 checks completed"],
    "permission_rejections":False,"remote_mutations":0,"clock_unchanged":True})
installed=Path("C:/Users/dell/src/Rethlas/agents/generation")
for name in ("AGENTS.md",".codex",".agents","mcp"):
    s=installed/name;d=N/name
    if s.is_dir():shutil.copytree(s,d,ignore=shutil.ignore_patterns("__pycache__","*.pyc"))
    elif s.exists():shutil.copyfile(s,d)
refs=N/"data/c154.refs";refs.mkdir(parents=True)
shutil.copytree(A/"inputs",refs/"fixed_input")
shutil.copyfile(A/"inputs/TASK.md",N/"data/c154.md")
(N/"results/c154").mkdir(parents=True)
spec=importlib.util.spec_from_file_location("channel",OLD/"publication/archive_nonmodel_002.py")
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);m.OP=R;m.WRITE=False
cache={}
for directory in (OLD/"publication/snapshots",OLD/"native/generation/results/c153",
                  RELAY/"continuation_152/activations/20261020T142647Z/native/generation/results/c152"):
    for path in m.longpath(directory).rglob("*"):
        if path.is_file() and path.stat().st_size<2_000_000:
            b=path.read_bytes();cache.setdefault(sha(b),path)
restored=[]
for e in json.loads((A/"inputs/SOURCE_BINDINGS.json").read_bytes())["objects"]:
    local=cache.get(e["sha256"])
    b=local.read_bytes() if local else m.api("contents/"+e["path"]+"?ref="+e["commit"],raw=True)
    assert len(b)==e["bytes"] and sha(b)==e["sha256"] and m.blob(b)==e["git_blob_sha1"]
    dst=refs/(e["id"]+Path(e["path"]).suffix);dst.write_bytes(b)
    restored.append({**e,"local":dst.relative_to(N).as_posix(),"restored_exact":True,
                     "read_scope":"RESTORED_NOT_YET_READ","retrieval":"hash-bound immutable local bytes" if local else "fixed GitHub raw"})
save(refs/"FIXED_SOURCE_MAP.json",restored);save(R/"SOURCE_RESTORE.json",restored)
t0=datetime.fromisoformat(boot["first_local_consumption_utc"])
contract={"task":"C154","run_id":"C154_20261020T180002Z","activation_id":"C154_20261020T180002Z",
          "T0_utc":t0.isoformat(),"hard_end_utc":(t0+timedelta(hours=10)).isoformat(),
          "freeze_priority_utc":(t0+timedelta(hours=8)).isoformat(),
          "closeout_utc":(t0+timedelta(hours=9.5)).isoformat(),
          "research_cutoff_utc":(t0+timedelta(hours=9.5)).isoformat(),
          "fresh_latest_start_utc":(t0+timedelta(hours=8.5)).isoformat(),
          "old_topology_goal":"01a0fb2c-a632-7ac3-bb69-45d6ec7d9611",
          "native_workspace":str(N),"output":str(N/"results/c154"),
          "max_active_model_roles_recursive":3,"max_native_verification_inflight":1,
          "mathematical_checkpoints_seconds":[5400,10800,21600,28800],
          "requested_model":"gpt-6-astra","requested_effort":"ultra","requested_tier":"priority",
          "backend_attestation":"UNKNOWN","quota_stop_remaining_percent":5,
          "native_verifier_timeout_seconds":3600,
          "device":"A current authorized entry","device_B":"No available configured entry observed; no platform/account change",
          "branch":"author/rethlas-c154-middle-frequency-source-20261021",
          "base":"75d65f31604dbba429741c391a7322c8f797fc42",
          "RH_MODE":"RETHLAS_ONLY","HISTORY_VISIBILITY":"V2_FULL_HISTORY",
          "status":"PREPARED_CAPABILITY_GATE_REQUIRED","old_goal_readonly":True,
          "no_next_round":True,"no_model_dispatched":True}
save(A/"RUN_CONTRACT.json",contract)
save(R/"ROLE_REGISTRY.json",{"activation_id":contract["run_id"],"hard_end_utc":contract["hard_end_utc"],"native_verifications_inflight":0,"roles":[]})
for name in ("hard_stop_watchdog.py","deadline_archive_001.py"):
    s=(OLD/"runtime"/name).read_text(encoding="utf8").replace("C153","C154").replace("c153","c154").replace("20261020T161647Z","20261020T180002Z")
    if name=="hard_stop_watchdog.py":
        s=s.replace("  if (R/'WATCHDOG_CLOSE.json').exists():\n   x=json.loads((R/'WATCHDOG_CLOSE.json').read_bytes());assert x['activation_id']==K['run_id']",
"""  if (R/'WATCHDOG_CLOSE.json').exists():
   try:x=json.loads((R/'WATCHDOG_CLOSE.json').read_bytes())
   except (OSError,json.JSONDecodeError) as exc:
    error_file=W/('CLOSE_READ_ERROR_'+str(time.time_ns())+'.json')
    save(error_file,{'at':now(),'error':repr(exc),'model_start_allowed':False})
    save(R/'STOP_LONG_DISPATCH.json',{'at':now(),'reason':'CLOSE_MARKER_READ_ERROR'})
    time.sleep(.5);continue
   assert x['activation_id']==K['run_id']""")
    (R/name).write_text(s,encoding="utf8");compile(s,name,"exec")
s=(OLD/"publication/archive_nonmodel_002.py").read_text(encoding="utf8")
s=s.replace("C153","C154").replace("c153","c154").replace("20261020T161647Z","20261020T180002Z")
s=s.replace("5fdb15df362ed417e3ce3662b50f1be36fdb0a03",contract["base"])
s=s.replace("author/rethlas-c154-physical-high-frequency-20261020",contract["branch"])
(P/"archive_nonmodel_002.py").write_text(s,encoding="utf8")
src=(OLD/"runtime/native_controller_004.py").read_text(encoding="utf8")
src=src.replace("C153","C154").replace("c153","c154").replace("20261020T161647Z","20261020T180002Z")
src=src.replace("runtime/controller_routed","runtime/controller")
src=src.replace("rpc('thread/resume',{'threadId':'01a15a21-e4bf-7e62-8139-26f80ff5c5a8',","rpc('thread/start',{")
src=src.replace("start('AUTHOR_ROUTE_RESUME_003.txt')","start('ACTUAL_MAIN_PROMPT.txt')")
src=src.replace("K['weekly_remaining_before']=qr['remaining_percent'];K['week_resets_at']=qr['resets_at'];atomic(R/'RUN_CONTRACT.json',K)",
                "K['weekly_remaining_before']=qr['remaining_percent'];K['week_resets_at']=qr['resets_at'];atomic(R/'RUN_CONTRACT.json',K)")
needle=" start('ACTUAL_MAIN_PROMPT.txt');print"
src=src.replace(needle," K.update(status='ACTIVE',no_model_dispatched=False,author_thread=tid,actual_author_dispatched=True);atomic(R/'RUN_CONTRACT.json',K)\n start('ACTUAL_MAIN_PROMPT.txt');print")
(R/"native_controller_001.py").write_text(src,encoding="utf8");compile(src,"native_controller_001.py","exec")
save(R/"PREPARE_BINDING.json",{"at":datetime.now(timezone.utc).isoformat(),"source_objects":len(restored),
    "installed_mcp_sha256":sha((installed/"mcp/server.py").read_bytes()),
    "copied_mcp_sha256":sha((N/"mcp/server.py").read_bytes()),
    "shared_configuration_changed":False,"new_thread_start_not_resume":True,
    "T0_never_reset":True,"watchdog_close_read_error_preserved_and_fail_closed":True})
print(json.dumps({"activation":str(A),"restored":len(restored),"T0":contract["T0_utc"],"hard_end":contract["hard_end_utc"],"models_started":0}))

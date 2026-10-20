from pathlib import Path
from datetime import datetime,timezone,timedelta
import json,hashlib,importlib.util,shutil,subprocess,urllib.request,os
R=Path("G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001")
A=R/"continuation_153/activations/20261020T161647Z"
OLD=R/"continuation_152/activations/20261020T142647Z";N=A/"native/generation"
sha=lambda b:hashlib.sha256(b).hexdigest()
def save(p,v):
 p.parent.mkdir(parents=True,exist_ok=True);t=p.with_suffix(p.suffix+".tmp");t.write_text(json.dumps(v,ensure_ascii=False,indent=2)+"\n",encoding="utf8");os.replace(t,p)
assert not N.exists(),"No overwrite"
dest=N/"data/c153.refs";dest.mkdir(parents=True)
spec=importlib.util.spec_from_file_location("c153_read",OLD/"publication/archive_nonmodel_002.py")
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);m.OP=A/"runtime";m.WRITE=False
cache={}
for root in [OLD/"publication/snapshots",OLD/"native/generation/results/c152",OLD/"coordinator",OLD/"native/generation/data/c152.refs"]:
 for p in root.rglob("*"):
  if p.is_file() and p.stat().st_size<2000000:
   b=p.read_bytes();cache.setdefault(sha(b),p)
restored=[]
for e in json.loads((A/"inputs/SOURCE_BINDINGS.json").read_bytes())["objects"]:
 cached=cache.get(e["sha256"])
 b=cached.read_bytes() if cached else m.api("contents/"+e["path"]+"?ref="+e["commit"],raw=True)
 assert len(b)==e["bytes"] and sha(b)==e["sha256"] and hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()==e["git_blob_sha1"]
 suffix=Path(e["path"]).suffix;p=dest/(e["id"]+suffix);p.write_bytes(b)
 restored.append({**e,"local":p.relative_to(N).as_posix(),"restored_exact":True,"retrieval_this_round":"blob-verified local immutable cache" if cached else "fixed-ref GitHub raw","read_scope_this_round":"RESTORED_NOT_YET_READ"})
save(dest/"FIXED_SOURCE_MAP.json",restored);save(A/"runtime/SOURCE_RESTORE.json",restored)
for name in ["AGENTS.md",".codex",".agents"]:
 s=Path("C:/Users/dell/src/Rethlas/agents/generation")/name
 if s.is_dir():shutil.copytree(s,N/name,ignore=shutil.ignore_patterns("__pycache__","*.pyc"))
 elif s.is_file():shutil.copyfile(s,N/name)
shutil.copytree(A/"inputs",dest/"fixed_input")
shutil.copyfile(A/"inputs/TASK.md",N/"data/c153.md")
(N/"results/c153").mkdir(parents=True)
authorization="""执行 C153。请从固定提交 `b24ad4cbc8eace0f27997877c4fcfc739235b3db` 消费 `prompts/RETHLAS_C153_PHYSICAL_HIGH_FREQUENCY_20261020/TASK.md` 及其指定依赖，建立新的 continuation_153 activation。 &#x20;
主攻原固定 \\\\(K\\\\)、原固定入射方向下的真实未滤波高频远场输入，完成完整高频共振块的实际源严格分离，并争取固定方向全正频碰撞集合有限性。允许按任务中的逐角 \\\\(o(1)\\\\) 出口交付定性结果；只有条件推论不算主目标完成。 &#x20;
严格执行十小时唯一时钟、全部递归角色最多三、native 在途最多一和真实派发能力门。保护对象与旧 Goal 不改，不恢复旧任务，不自动启动 C154。冻结后按准确证据等级审查、私有上传并逐路径原字节回读。
"""
(A/"START_AUTHORIZATION.md").write_text(authorization,encoding="utf8")
shutil.copyfile(A/"START_AUTHORIZATION.md",dest/"START_AUTHORIZATION.md")
K=json.loads((A/"RUN_CONTRACT.json").read_bytes());t0=datetime.fromisoformat(K["T0_utc"])
K.update({"freeze_priority_utc":(t0+timedelta(hours=8)).isoformat(),"closeout_utc":(t0+timedelta(hours=9.5)).isoformat(),"research_cutoff_utc":(t0+timedelta(hours=9.5)).isoformat(),"fresh_latest_start_utc":(t0+timedelta(hours=8.5)).isoformat(),
 "old_topology_goal":"01a0fb2c-a632-7ac3-bb69-45d6ec7d9611","native_workspace":str(N),"output":str(N/"results/c153"),
 "max_active_model_roles":3,"requested_model":"gpt-6-astra","requested_effort":"ultra","requested_tier":"priority","backend_attestation":"UNKNOWN",
 "quota_stop_remaining_percent":5,"native_verifier_timeout_seconds":3600,"device":"A existing authorized local entry","device_B":"No currently configured Device B entry; no new deployment",
 "branch":"author/rethlas-c153-physical-high-frequency-20261020","base":"5fdb15df362ed417e3ce3662b50f1be36fdb0a03",
 "status":"PREPARED_CAPABILITY_GATE_REQUIRED"})
save(A/"RUN_CONTRACT.json",K)
for name in ["hard_stop_watchdog.py","deadline_archive_001.py","launch_owned_001.py","native_controller_002.py","read_final_native_state_001.py"]:
 s=(OLD/"runtime"/name).read_text(encoding="utf8").replace("C152","C153").replace("c152","c153").replace("20261020T142647Z","20261020T161647Z")
 if name=="native_controller_002.py":
  s=s.replace("'app-server','--stdio'","'app-server','--stdio','--disable','multi_agent','--disable','multi_agent_v2','-c','agents.enabled=false','-c','mcp_servers.reasoning_agent.disabled_tools=[\"verify_proof_service\"]'")
  s=s.replace("'config':{'model_reasoning_effort':'ultra'}","'config':{'model_reasoning_effort':'ultra','features.multi_agent':False,'features.multi_agent_v2':False,'agents.enabled':False,'mcp_servers.reasoning_agent.disabled_tools':['verify_proof_service']}")
  anchor=" old=rpc('thread/goal/get'"
  inserted=""" effective=rpc('config/read',{'includeLayers':False,'cwd':str(G)})
 cfg=effective.get('config',{})
 gate={'at':now(),'argv':cmd,'features':{k:cfg.get('features',{}).get(k) for k in ('multi_agent','multi_agent_v2')},'agents_enabled':cfg.get('agents',{}).get('enabled'),'reasoning_agent_disabled_tools':cfg.get('mcp_servers',{}).get('reasoning_agent',{}).get('disabled_tools'),'no_model_request_yet':True}
 save('EFFECTIVE_CAPABILITY_GATE.json',gate)
 assert gate['features']['multi_agent'] is False and gate['features']['multi_agent_v2'] is False and gate['agents_enabled'] is False,'Per-invocation effective delegation disable not confirmed; no model dispatched'
 assert 'verify_proof_service' in (gate['reasoning_agent_disabled_tools'] or []),'Author native verify capability not disabled'
 old=rpc('thread/goal/get'"""
  assert anchor in s;s=s.replace(anchor,inserted)
  s=s.replace("'no_model_dispatched':True","'no_model_dispatched':False")
 out=A/"runtime"/name;out.write_text(s,encoding="utf8");compile(s,str(out),"exec")
P=A/"publication";P.mkdir(exist_ok=True)
s=(OLD/"publication/archive_nonmodel_002.py").read_text(encoding="utf8").replace("C152","C153").replace("c152","c153").replace("20261020T142647Z","20261020T161647Z")
s=s.replace("7de56cf2d0482149f1139a88f9949354986068aa",K["base"]).replace("author/rethlas-c153-physical-realizability-20261020",K["branch"])
(P/"archive_nonmodel_002.py").write_text(s,encoding="utf8");compile(s,"c153_archive","exec")
save(A/"runtime/ROLE_REGISTRY.json",{"activation_id":K["run_id"],"hard_end_utc":K["hard_end_utc"],"native_verifications_inflight":0,"roles":[]})
(A/"runtime/commands").mkdir(exist_ok=True)
save(A/"runtime/DISPATCH_CAPABILITY_DESIGN.json",{
 "official_reference":"https://learn.chatgpt.com/docs/config-file/config-reference","scope":"per invocation, not shared config",
 "supported_feature":"multi_agent and multi_agent_v2 disabled via CLI --disable; agents.enabled=false disables collaboration tools",
 "additional_author_MCP_deny":"mcp_servers.reasoning_agent.disabled_tools=['verify_proof_service']",
 "required_effective_readback":"config/read before thread/start and before turn/start; fail closed",
 "native_verifier":"NOT_YET_AUTHORIZED_BY_GATE; separately prove exact native invocation capability configuration before call",
 "implementation_changes":False,"OS_job_not_role_cap":True,"semantic_no_alternate_dispatch_required":True})
print(json.dumps({"restored":len(restored),"prepared_native":str(N),"T0":K["T0_utc"],"deadline":K["hard_end_utc"]}))

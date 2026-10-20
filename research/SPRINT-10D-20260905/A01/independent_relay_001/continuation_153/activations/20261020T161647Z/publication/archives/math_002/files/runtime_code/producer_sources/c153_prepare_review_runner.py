from pathlib import Path
import hashlib,json
A=Path("G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_153/activations/20261020T161647Z")
old=Path("G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_152/activations/20261020T142647Z/runtime/native_review_owned.py")
src=old.read_text(encoding="utf8").replace("results/c152","results/c153")
src=src.replace("V=Path('C:/Users/dell/src/Rethlas/agents/verification')","V=A/'native/verification'")
target="sys.path.insert(0,str(V));from api import server as native"
replacement="""gate=json.loads((A/'runtime/verifier_gate/EFFECTIVE_NATIVE_CAPABILITY_GATE.json').read_bytes())
assert gate['model_requests']==0 and gate['thread_starts']==0
assert gate['features']=={'multi_agent':False,'multi_agent_v2':False} and gate['agents_enabled'] is False
wrapper=Path(gate['wrapper'])
assert sha(wrapper.read_bytes())==gate['wrapper_sha256']
assert sha(Path(gate['actual_binary']).read_bytes())==gate['actual_binary_sha256']
binding=json.loads((A/'runtime/verifier_gate/NATIVE_IMPLEMENTATION_BINDING.json').read_bytes())
for row in binding['files']:
 assert sha((V/row['path']).read_bytes())==row['sha256'],'Native implementation copy changed'
assert not any(r.get('state')=='active' for r in json.loads((A/'runtime/ROLE_REGISTRY.json').read_bytes())['roles']),'Author must be terminal before review'
assert set(request)=={'statement','proof'},'Native interface consumes exactly statement and proof'
os.environ['CODEX_BIN']=str(wrapper)
os.environ['CODEX_MODEL']='gpt-6-astra'
os.environ['CODEX_REASONING_EFFORT']='ultra'
os.environ['CODEX_TIMEOUT_SECONDS']='3600'
sys.path.insert(0,str(V));from api import server as native"""
assert target in src
src=src.replace(target,replacement)
src=src.replace("native.CODEX_TIMEOUT_SECONDS=3600  # per-call bound, not a service/environment/configuration mutation","assert native.CODEX_TIMEOUT_SECONDS==3600  # existing supported invocation-local environment setting")
src=src.replace("'native_implementation':str(V/'api/server.py')","'native_implementation':str(V/'api/server.py'),'installed_source':'C:/Users/dell/src/Rethlas/agents/verification/api/server.py','byte_identical_local_copy':True,'capability_gate':'runtime/verifier_gate/EFFECTIVE_NATIVE_CAPABILITY_GATE.json','recursive_delegation_disabled_per_invocation':True,'actual_role_upper_bound_in_this_stage':2")
src=src.replace("'job_containment_active':True","'job_containment_active':True,'job_containment_is_not_role_cap':True")
dst=A/"runtime/native_review_owned_001.py"
assert not dst.exists()
dst.write_text(src,encoding="utf8")
print(json.dumps({"runner_prepared":True,"sha256":hashlib.sha256(dst.read_bytes()).hexdigest(),"native_model_dispatched":False,"shared_implementation_changed":False}))

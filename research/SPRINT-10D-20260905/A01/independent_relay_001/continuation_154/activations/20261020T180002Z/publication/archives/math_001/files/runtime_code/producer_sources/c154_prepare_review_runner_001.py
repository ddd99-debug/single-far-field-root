from pathlib import Path
import hashlib, json

A=Path("G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_154/activations/20261020T180002Z")
old=A.parents[2]/"continuation_153/activations/20261020T161647Z/runtime/native_review_owned_001.py"
old=Path("G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_153/activations/20261020T161647Z/runtime/native_review_owned_001.py")
src=old.read_text(encoding="utf8").replace("results/c153","results/c154")
begin=src.index("gate=json.loads(")
end=src.index("binding=json.loads(", begin)
replacement='''gate=json.loads((A/'runtime/verifier_gate/FINAL_BUILDER_CAPABILITY_GATE.json').read_bytes())
assert gate['model_requests_in_probe']==0
assert gate['features']=={'multi_agent':False,'multi_agent_v2':False} and gate['agents_enabled'] is False
assert gate['effort']=='ultra' and gate['service_tier']=='priority'
exact=json.loads((A/'runtime/verifier_gate/REVIEW_CAPABILITY_BINDING.json').read_bytes())
wrapper=A/'runtime/verifier_gate/codex_controlled.cmd'
for name,value in exact['local_files'].items():
 assert sha((A/'runtime/verifier_gate'/name).read_bytes())==value,'Exact final builder capability input changed'
assert sha(Path(gate['final_native_argv'][0]).read_bytes())==gate['binary_sha256']
'''
src=src[:begin]+replacement+src[end:]
src=src.replace("runtime/verifier_gate/EFFECTIVE_NATIVE_CAPABILITY_GATE.json","runtime/verifier_gate/FINAL_BUILDER_CAPABILITY_GATE.json")
dst=A/"runtime/native_review_owned_001.py"
assert not dst.exists()
dst.write_text(src,encoding="utf8",newline="\n")
files={}
for name in ("native_cli_bridge.py","codex_controlled.cmd","FINAL_BUILDER_CAPABILITY_GATE.json","EXACT_BUILDER_BINDING.json","NATIVE_IMPLEMENTATION_BINDING.json"):
    files[name]=hashlib.sha256((A/"runtime/verifier_gate"/name).read_bytes()).hexdigest()
binding={"local_files":files,"native_model_dispatched":False,"shared_implementation_changed":False,
         "gate_scope":"Exact native builder argv after all builder additions; invocation-local capability probe; actual call repeats gate."}
(A/"runtime/verifier_gate/REVIEW_CAPABILITY_BINDING.json").write_text(json.dumps(binding,indent=2)+"\n",encoding="utf8")
print(json.dumps({"prepared":str(dst),"runner_sha256":hashlib.sha256(dst.read_bytes()).hexdigest(),"native_model_dispatched":False}))

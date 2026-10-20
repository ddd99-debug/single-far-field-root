from pathlib import Path
import hashlib,json
A=Path('G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_155/activations/20261020T201109Z')
old=A.parents[2]/'continuation_154/activations/20261020T180002Z/runtime/native_review_owned_001.py'
src=old.read_text(encoding='utf8').replace('results/c154','results/c155')
src=src.replace('No service or shared configuration changes. The upstream build_prompt,','No service or shared configuration changes. The invocation-local bridge removes the native builder bypass flag and adds no permission override. The upstream build_prompt,')
dst=A/'runtime/native_review_owned_001.py'
assert not dst.exists()
dst.write_text(src,encoding='utf8',newline='\n')
g=A/'runtime/verifier_gate'
names=('native_cli_bridge.py','codex_controlled.cmd','FINAL_BUILDER_CAPABILITY_GATE.json','EXACT_BUILDER_BINDING.json','NATIVE_IMPLEMENTATION_BINDING.json')
binding={'local_files':{n:hashlib.sha256((g/n).read_bytes()).hexdigest() for n in names},'native_model_dispatched':False,'shared_implementation_changed':False,'permission_override_added':False,'removed_native_builder_bypass_flag':True,'gate_scope':'Complete native builder argv; invocation-local controls last; repeated at actual dispatch.'}
(g/'REVIEW_CAPABILITY_BINDING.json').write_text(json.dumps(binding,indent=2)+'\n',encoding='utf8')
print(json.dumps({'prepared':str(dst),'runner_sha256':hashlib.sha256(dst.read_bytes()).hexdigest(),'model_dispatched':False}))

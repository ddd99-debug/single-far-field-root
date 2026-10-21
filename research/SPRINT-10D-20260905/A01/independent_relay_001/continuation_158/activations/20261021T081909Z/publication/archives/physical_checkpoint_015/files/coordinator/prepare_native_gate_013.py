"""C158 preparation of existing native verification, without a model dispatch."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,shutil,subprocess
A=Path(__file__).resolve().parents[1]
OLD=A.parents[2]/'continuation_157/activations/20261021T031027Z'
S=Path('C:/Users/dell/src/Rethlas/agents/verification')
V=A/'native/verification'; G=A/'runtime/verifier_gate'
assert not V.exists() and not G.exists(), 'Never overwrite a prepared verifier.'
V.mkdir();G.mkdir()
rows=[]
for name in ('AGENTS.md','api','mcp','schemas','.agents','.codex'):
    s=S/name;d=V/name
    if s.is_dir():shutil.copytree(s,d,ignore=shutil.ignore_patterns('__pycache__','*.pyc'))
    else:shutil.copyfile(s,d)
for p in sorted(V.rglob('*')):
    if not p.is_file():continue
    b=p.read_bytes();assert b==(S/p.relative_to(V)).read_bytes()
    rows.append(dict(path=p.relative_to(V).as_posix(),bytes=len(b),sha256=hashlib.sha256(b).hexdigest()))
(G/'NATIVE_IMPLEMENTATION_BINDING.json').write_text(json.dumps(dict(at=datetime.now(timezone.utc).isoformat(),source=str(S),isolated_workspace=str(V),files=rows,all_copied_bytes_identical=True,shared_implementation_modified=False,model_requests=0),indent=2)+'\n',encoding='utf8')
oldbridge=OLD/'runtime/verifier_gate/native_cli_bridge.py'
b=oldbridge.read_text(encoding='utf8')
assert '896a0166b774037a' in b and 'fixed_research_deadline' in b
b=b.replace('896a0166b774037a','6257d9e8f63c0f2b').replace('c157_final_native_config_gate','c158_final_native_config_gate')
(G/'native_cli_bridge.py').write_text(b,encoding='utf8')
py='C:/Users/dell/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe'
(G/'codex_controlled.cmd').write_text('@echo off\n"'+py+'" "'+str(G/'native_cli_bridge.py')+'" %*\n',encoding='utf8')
p=(OLD/'runtime/verifier_gate/probe_final_builder.py').read_bytes()
(G/'probe_final_builder.py').write_bytes(p)
(G/'ADAPTATION.json').write_text(json.dumps(dict(source_bridge=str(oldbridge),source_bridge_sha256=hashlib.sha256(oldbridge.read_bytes()).hexdigest(),new_bridge_sha256=hashlib.sha256((G/'native_cli_bridge.py').read_bytes()).hexdigest(),changes=['Use existing complete runtime6257 instead of broken896','C158 probe label; paths resolve relative to the new activation'],no_model_request=True,no_shared_permission_changes=True),indent=2)+'\n',encoding='utf8')
r=subprocess.run([str(S/'.venv-win/Scripts/python.exe'),'-X','utf8','-B',str(G/'probe_final_builder.py')],capture_output=True,text=True,encoding='utf8')
(G/'PRE_DISPATCH_GATE_STDOUT.txt').write_text(r.stdout,encoding='utf8')
(G/'PRE_DISPATCH_GATE_STDERR.txt').write_text(r.stderr,encoding='utf8')
assert r.returncode==0,r.stderr
v=json.loads((G/'FINAL_BUILDER_CAPABILITY_GATE.json').read_bytes())
print(json.dumps({k:v[k] for k in ['features','agents_enabled','model','effort','service_tier','model_requests_in_probe','backend_attestation','shared_config_changed','permission_override_added']}))

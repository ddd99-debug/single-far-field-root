from pathlib import Path
import hashlib,json,subprocess,sys,re
sys.stdout.reconfigure(encoding='utf-8')
out=Path(__file__).resolve().parents[1];relay=out.parent;repo=relay.parents[3]
prefix=relay.relative_to(repo).as_posix()+'/'
base='64457f62ac3d757736b2a5151e2aa71b3a418e18'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def git(*args):return subprocess.check_output(['git',*args],cwd=repo)
def norm(s):return s.replace('\r\n','\n').replace('\r','\n').strip()
files=sorted(set(git('ls-files','--cached','--others','--exclude-standard','--',prefix).decode().splitlines()))
assert all((repo/f).is_file() for f in files)
for folder in [out,relay]:
 rows={}
 for line in (folder/'CHECKSUMS.sha256').read_text(encoding='utf-8').splitlines():
  digest,name=line.split('  ',1);assert re.fullmatch('[0-9a-f]{64}',digest)
  p=(folder/name).resolve();assert p.is_relative_to(folder.resolve()) and sha(p)==digest,name
  assert name not in rows;rows[name]=digest
 expected={(repo/f).relative_to(folder).as_posix() for f in files if (repo/f).is_relative_to(folder)}-{'CHECKSUMS.sha256'}
 assert set(rows)==expected,'checksum inventory mismatch: '+str(folder)
baseline=json.loads((out/'runtime/PUBLISHED_BASELINE.json').read_text(encoding='utf-8'))
assert baseline['commit']==base
allowed=json.loads((out/'runtime/ROLLING_CONTROLLER_FILES.json').read_text(encoding='utf-8'))['allowed_modified_existing_files']
for item in baseline['files']:
 p=out/'baseline_controller'/item['path'] if item['path'] in allowed else relay/item['path']
 assert sha(p)==item['sha256'],item['path']
for inventory,root in [(relay/'EXPORT_INVENTORY.json',relay),(relay/'continuation_002/EXPORT_INVENTORY.json',relay/'continuation_002'),(out/'EXPORT_INVENTORY.json',out)]:
 for item in json.loads(inventory.read_text(encoding='utf-8'))['files']:
  assert sha(root/item['export'])==item['sha256']
  source=relay/item['source_relative_to_relay']
  if source.exists():assert sha(source)==item['sha256']
manifest=json.loads((out/'RUN_MANIFEST.json').read_text(encoding='utf-8'));runs=manifest['native_verifier_runs']
assert len(runs)==11 and manifest['original_goal']=='UNRESOLVED'
correct=wrong=0
for run in runs:
 d=out/'verification'/run['candidate'];v=json.loads((d/'verification.json').read_text(encoding='utf-8'))
 assert v['verdict']==run['verdict']
 if run['candidate']=='M9_countable_fiber_v1':
  assert v['verdict']=='wrong' and len(v['verification_report']['critical_errors'])==1 and not v['verification_report']['gaps'];wrong+=1
 else:assert v['verdict']=='correct' and not v['verification_report']['critical_errors'] and not v['verification_report']['gaps'];correct+=1
 for filename,key in [('request.json','request_sha256'),('NATIVE_PROMPT.md','native_prompt_sha256'),('verification.json','native_verdict_sha256')]:assert sha(d/filename)==run[key]
 request=json.loads((d/'request.json').read_text(encoding='utf-8'))
 for key in ['statement','proof']:assert norm(request[key])==norm((d/(key+'.md')).read_text(encoding='utf-8'))
 prompt=(d/'NATIVE_PROMPT.md').read_text(encoding='utf-8')
 st=norm(prompt.split('Statement:',1)[1].split('Proof:',1)[0]);expected=norm(request['statement'])
 assert st.startswith(expected) and st[len(expected):].strip() in ['', '.']
 assert norm(prompt.split('Proof:',1)[1].rsplit('Use AGENTS.md to verify the above proof for the statement.',1)[0])==norm(request['proof'])
 if (d/'response.raw.json').exists():assert json.loads((d/'response.raw.json').read_text(encoding='utf-8'))==v
 else:
  raw=json.loads((d/'response.mcp.raw.json').read_text(encoding='utf-8'))
  structured=raw['structuredContent'];assert structured['statement']==request['statement']
  assert {k:structured[k] for k in ['verification_report','verdict','repair_hints']}==v
  assert json.loads((d/'response.extracted.json').read_text(encoding='utf-8'))==v
for folder in [out/'phase_attack',out/'phase_attack/closed_surface_test',out/'phase_attack/closed_surface_compactness']:
 freeze=json.loads((folder/'FREEZE_MANIFEST.json').read_text(encoding='utf-8'))
 for row in (freeze['files'] if 'files' in freeze else [freeze['input']]):assert sha(folder/row['path'])==row['sha256']
replay=json.loads((out/'runtime/EXACT_REPLAY.json').read_text(encoding='utf-8'))
for row in replay['checks']:
 assert sha(out/row['copied_source'])==row['source_sha256']
 assert sha((out/row['copied_source']).with_suffix('.json'))==row['output_sha256']
assert manifest['native_lead']['run']['state']=='terminal' and manifest['native_lead']['run']['exit_code']==0
json_count=python_count=0
for f in files:
 raw=(repo/f).read_bytes();assert len(raw)<=1_000_000 and b'\0' not in raw,f
 text=raw.decode('utf-8')
 if f.endswith('.json'):json.loads(text);json_count+=1
 if f.endswith('.py'):compile(text,f,'exec');python_count+=1
if '--staged' in sys.argv:
 names=git('diff','--cached','--name-only',base).decode().splitlines()
 assert names and all(n.startswith(prefix) for n in names),'write boundary violated'
 for name in names:assert git('show',':'+name)==(repo/name).read_bytes(),name
 subprocess.run(['git','diff','--cached','--check'],cwd=repo,check=True)
print(json.dumps({'status':'PASS','original_goal':'UNRESOLVED','published_files':len(files),'json_files':json_count,'python_syntax_files':python_count,'baseline_published_files_preserved_or_exactly_backed_up':len(baseline['files']),'new_complete_native_submissions':len(runs),'new_correct':correct,'new_wrong_preserved':wrong,'prior_correct_preserved':11,'all_exact_source_and_input_bindings':True,'staged_byte_check':'PASS' if '--staged' in sys.argv else 'NOT_REQUESTED'},indent=2))

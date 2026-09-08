"""Validate the exact publication record, not the mathematical Goal."""
from pathlib import Path
import hashlib, json, subprocess, sys, re
sys.stdout.reconfigure(encoding='utf-8')
out=Path(__file__).resolve().parents[1]
relay=out.parent
repo=relay.parents[3]
prefix=relay.relative_to(repo).as_posix()+'/'
base='2dd5ec4614616fc5cf733fa66c9fb42e2003c935'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def git(*args):return subprocess.check_output(['git',*args],cwd=repo)
def norm(s):return s.replace('\r\n','\n').replace('\r','\n').strip()
files=sorted(set(git('ls-files','--cached','--others','--exclude-standard','--',prefix).decode().splitlines()))
for folder in [out,relay]:
 rows={}
 for line in (folder/'CHECKSUMS.sha256').read_text(encoding='utf-8').splitlines():
  digest,name=line.split('  ',1)
  assert re.fullmatch('[0-9a-f]{64}',digest)
  p=(folder/name).resolve()
  assert p.is_relative_to(folder.resolve()) and sha(p)==digest,name
  assert name not in rows
  rows[name]=digest
 expected={(repo/f).relative_to(folder).as_posix() for f in files if (repo/f).is_relative_to(folder)}-{'CHECKSUMS.sha256'}
 assert set(rows)==expected,('checksum inventory mismatch',folder)
baseline=json.loads((out/'runtime/PUBLISHED_BASELINE.json').read_text(encoding='utf-8'))
assert baseline['commit']==base
allowed=json.loads((out/'runtime/ROLLING_CONTROLLER_FILES.json').read_text(encoding='utf-8'))['allowed_modified_existing_files']
for row in baseline['files']:
 p=out/'baseline_controller'/row['path'] if row['path'] in allowed else relay/row['path']
 assert sha(p)==row['sha256'],row['path']
for inventory in [relay/'EXPORT_INVENTORY.json',*sorted(relay.glob('continuation_*/EXPORT_INVENTORY.json'))]:
 root=inventory.parent
 for row in json.loads(inventory.read_text(encoding='utf-8'))['files']:
  assert sha(root/row['export'])==row['sha256'],row['export']
  source=relay/row['source_relative_to_relay']
  if source.exists():assert sha(source)==row['sha256'],row['source_relative_to_relay']
manifest=json.loads((out/'RUN_MANIFEST.json').read_text(encoding='utf-8'))
runs=manifest['native_verifier_runs']
assert manifest['original_goal']=='UNRESOLVED'
assert {r['candidate'] for r in runs}=={p.parent.name for p in (out/'verification').glob('*/request.json')}
correct=wrong=0
for run in runs:
 d=out/'verification'/run['candidate']
 v=json.loads((d/'verification.json').read_text(encoding='utf-8'))
 assert v['verdict']==run['verdict']
 assert len(v['verification_report']['critical_errors'])==run['critical_errors']
 assert len(v['verification_report']['gaps'])==run['gaps']
 if v['verdict']=='correct':
  assert run['critical_errors']==run['gaps']==0
  correct+=1
 else:wrong+=1
 for filename,key in [('request.json','request_sha256'),('NATIVE_PROMPT.md','native_prompt_sha256'),('verification.json','native_verdict_sha256')]:
  assert sha(d/filename)==run[key],(run['candidate'],filename)
 request=json.loads((d/'request.json').read_text(encoding='utf-8'))
 for key in ['statement','proof']:
  assert norm(request[key])==norm((d/(key+'.md')).read_text(encoding='utf-8'))
 prompt=(d/'NATIVE_PROMPT.md').read_text(encoding='utf-8')
 st=norm(prompt.split('Statement:',1)[1].split('Proof:',1)[0])
 expected=norm(request['statement'])
 assert st.startswith(expected) and st[len(expected):].strip() in ['', '.']
 assert norm(prompt.split('Proof:',1)[1].rsplit('Use AGENTS.md to verify the above proof for the statement.',1)[0])==norm(request['proof'])
 if (d/'response.raw.json').exists():
  assert json.loads((d/'response.raw.json').read_text(encoding='utf-8'))==v
  transport=json.loads((d/'TRANSPORT.json').read_text(encoding='utf-8'))
  assert transport['state']=='FINISHED'
  assert sha(d/'request.json')==transport['request_sha256']
  assert sha(d/'response.raw.json')==transport['response_sha256']
  if 'author_source_sha256' in transport:
   author=(relay/transport['author_source']).resolve()
   assert author.is_relative_to(relay.resolve()) and sha(author)==transport['author_source_sha256']
  if 'author_statement_sha256' in transport:
   author_statement=(relay/transport['author_statement']).resolve()
   assert author_statement.is_relative_to(relay.resolve())
   assert sha(author_statement)==transport['author_statement_sha256']
 else:
  raw=json.loads((d/'response.mcp.raw.json').read_text(encoding='utf-8'))
  structured=raw['structuredContent']
  assert structured['statement']==request['statement']
  assert {k:structured[k] for k in ['verification_report','verdict','repair_hints']}==v
  assert json.loads((d/'response.extracted.json').read_text(encoding='utf-8'))==v
for checkpoint in out.rglob('CHECKSUMS.sha256'):
 if checkpoint.parent in [out,out/'baseline_controller'] or 'research' in checkpoint.relative_to(out).parts:continue
 for line in checkpoint.read_text(encoding='utf-8').splitlines():
  if not line.strip():continue
  digest,name=line.split('  ',1)
  assert re.fullmatch('[0-9a-f]{64}',digest)
  target=(checkpoint.parent/name).resolve()
  assert target.is_relative_to(relay.resolve()) and sha(target)==digest,(checkpoint,name)
lead=manifest['native_lead']['run']
assert lead['state']=='terminal' and lead['exit_code']==0
assert correct==manifest['new_correct_submissions'] and wrong==manifest['new_rejected_submissions']
json_count=python_count=0
for f in files:
 raw=(repo/f).read_bytes()
 assert len(raw)<=1_000_000 and b'\0' not in raw,f
 text=raw.decode('utf-8-sig')
 if f.endswith('.json'):
  json.loads(text)
  json_count+=1
 if f.endswith('.py'):
  compile(text,f,'exec')
  python_count+=1
if '--staged' in sys.argv:
 names=git('diff','--cached','--name-only',base).decode().splitlines()
 assert names and all(n.startswith(prefix) for n in names),'write boundary violated'
 for name in names:assert git('show',':'+name)==(repo/name).read_bytes(),name
 subprocess.run(['git','diff','--cached','--check'],cwd=repo,check=True)
print(json.dumps({'status':'PASS','original_goal':'UNRESOLVED','published_files':len(files),'json_files':json_count,'python_syntax_files':python_count,'baseline_published_files_preserved_or_exactly_backed_up':len(baseline['files']),'new_complete_native_submissions':len(runs),'new_correct':correct,'new_wrong_preserved':wrong,'all_exact_source_and_input_bindings':True,'staged_byte_check':'PASS' if '--staged' in sys.argv else 'NOT_REQUESTED'},indent=2))

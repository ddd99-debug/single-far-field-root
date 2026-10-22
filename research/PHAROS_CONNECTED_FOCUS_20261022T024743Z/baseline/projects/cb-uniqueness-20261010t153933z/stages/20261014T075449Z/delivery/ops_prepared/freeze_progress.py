"""Nonmodel incremental freeze. Summary is supplied after actual role/state reads."""
from pathlib import Path
import json,hashlib,datetime,argparse
O=Path(__file__).resolve().parent;c=json.loads((O/'stage.json').read_text());S=Path(c['stage_dir']);P=Path(c['project_dir']);R=Path(c['worktree'])
ap=argparse.ArgumentParser();ap.add_argument('--summary',required=True);ap.add_argument('--label',required=True);a=ap.parse_args()
summary=Path(a.summary).resolve();assert summary.is_relative_to(O.resolve()) and summary.is_file()
reg=json.loads((O/'PUBLISHED_SNAPSHOTS.json').read_text());seen={}
for e in reg['snapshots']:
 q=json.loads((O/e['readback_receipt']).read_text());assert q['all_paths_readback']
 for f in q['files']:
  assert f['path_bound'] and f['remote_bytes_equal']
  seen.setdefault(f['sha256'],[]).append(dict(commit=q['payload_commit'],path=f['path'],bytes=f['bytes'],sha256=f['sha256']))
now=datetime.datetime.now(datetime.timezone.utc);rel='research/PHAROS_CB_STAGE11_12H/'+c['stage_id']+'/progress_'+now.strftime('%Y%m%dT%H%M%SZ');D=R/rel;D.mkdir(parents=True)
entries=[];coverage=[];new={}
def put(n,b,src,status):
 if isinstance(b,str):b=b.encode()
 f=D/n;f.parent.mkdir(parents=True,exist_ok=True);f.write_bytes(b);entries.append(dict(path=n,repository_path=rel+'/'+n,source=src,status=status,bytes=len(b),sha256=hashlib.sha256(b).hexdigest()))
def add(f,n,status):
 b=f.read_bytes();assert b==f.read_bytes(),'Source changed during freeze: '+str(f)
 h=hashlib.sha256(b).hexdigest();matches=[x for x in seen.get(h,[]) if x['bytes']==len(b)]
 dest=None
 if not matches:
  if h not in new:put(n,b,str(f),status);new[h]=rel+'/'+n
  dest=new[h]
 coverage.append(dict(source=str(f),sha256=h,bytes=len(b),previous_fixed_matches=matches,new_payload_path=dest,status=status))
files=set(S.glob('*.md'))|set(S.glob('*.mmd'))
files.update((S/'materials/task_packet').glob('*'))
files.update((S/'materials').glob('SOURCE_INDEX.json'))
files.update((S/'baseline').glob('*.json'))
files.update((S/'control').rglob('*.json'))
files.update((S/'results').rglob('*.json'))
for dn in ['math-main','results','delivery','author','authors','independent','comparison']:
 files.update(f for f in (S/dn).rglob('*.md'))
names={'FROZEN_PAYLOAD.json','FROZEN_BINDINGS.json','NATIVE_RESPONSE.json','NATIVE_FACT_SUBMIT_RESPONSE.json','TERMINAL_BINDINGS.json','VERIFICATION_REPORT.json','FINAL_INTEGRITY.json','CONTENT_BINDING.json'}
names.update({'NATIVE_SUBMIT_RESPONSE.json','NATIVE_FACT_READBACK.json','TERMINAL_BINDING.json','PERSISTED_EXTERNAL_REFS.json','PREDECESSOR_GRAPH_BINDING.json','FREEZE_MANIFEST.json','EXTERNAL_REFS.json'})
names.update({'NATIVE_REQUEST.json','PRECALL_QUEUE_CHECK.json','PREDECESSOR_NATIVE_GET.json','SOURCE_FINDING_RETURN.json'})
names.update({'FROZEN_MANIFEST.json','NATIVE_CALL_START.json'})
names.update({'FINAL_READBACK.json'})
names.update({'NATIVE_RETURN.json','VERIFICATION.json','NATIVE_FACT_GET_WITH_PROOF.json'})
names.update({'SUBMITTED_PAYLOAD_v1.json','FROZEN_HASHES.json','CALL_STATE_PRE_SUBMIT.json','PRE_SUBMISSION_NATIVE_AND_SCOPE.json','FROZEN_GM_IDENTITY.json'})
names.update({'SUBMISSION_PAYLOAD.json','CALL_START.json','FROZEN_FIELDS.json','WHOLE_GM_ADD_RECEIPT.json','WHOLE_GM_READBACK.json','PREDECESSOR_BINDING.json','PREPARATION_BYTES.json','QUEUE_READBACK_BEFORE_SUBMISSION.json','INFLIGHT_ACTOR_READBACK.json','INFLIGHT_FROZEN_CHECK.json','SOURCE_CORRECTIONS.json','BASELINE_25_PRESERVATION.json','NATIVE_SUBMISSION_RETURN.json','FACT_GET_ACCEPTED.json','NATIVE_VERIFICATION_GM.json','TERMINAL_FIELD_BINDING.json','COMPLETE_TERMINAL_BINDING.json','VERIFICATION.json'})
names.update({'FROZEN_GM_EVIDENCE.json','NATIVE_FACT_GET.json','CALL_STARTED.json','RESULT.json','TERMINAL_QUEUE_READBACK.json','PRE_SUBMISSION_QUEUE_ACTOR_READBACK.json','SOURCE_READBACKS.json','PREPARATION_QUEUE_ACTOR_READBACK.json','PREDECESSOR_NATIVE.json'})
names.update({'PAYLOAD.json','ACTUAL_NATIVE_FACT.json','PREDECESSOR_SCOPE.json','PRECALL_READBACK.json','PENDING_ACTOR_READBACK.json','PENDING_CALL.json'})
files.update(f for f in (S/'results').rglob('*.json') if f.name in names)
for dn in ['author','authors','independent','comparison','delivery','math-main']:
 files.update(f for f in (S/dn).rglob('*') if f.is_file() and f.suffix.lower() in ['.json','.py','.txt','.sha256','.mmd','.tex','.log','.pydata'] and '__pycache__' not in f.parts)
files.update(S.glob('*INDEX*.json'))
for dn in ['independent','author','authors','comparison','delivery']:
 files.update(f for f in (S/dn).rglob('*') if f.is_file() and f.name in ['SHA256SUMS','MANIFEST'])
files.update((S/'delivery/A32_ACCEPTANCE_EVIDENCE').glob('*.json'))
files.update((S/'delivery/B33_ACCEPTANCE_EVIDENCE').glob('*.json'))
files.update((S/'delivery/B34_ACCEPTANCE_EVIDENCE').glob('*.json'))
files.update((S/'control').glob('*.md'));files.update((S/'control').glob('FACT_BINDING_*_MAIN.json'));files.update((S/'control').glob('MAIN_READING*.json'))
files.update((S/'control').glob('HEARTBEAT_*_READ_BINDING.json'))
files.update((S/'control').glob('HEARTBEAT_*_NATIVE_RUN.json'))
for f in sorted(files):
 if f.is_file():
  local=f.relative_to(S).as_posix();assert 'C064' not in local.upper()
  if local=='control/ROUTES_ENTRY_STAGE06_HISTORY.md':
   coverage.append(dict(source=str(f),status='Historical route copy excluded; unchanged old basis referenced by SOURCE_INDEX and baseline',new_payload_path=None));continue
  if f.name.startswith('FACT_') and f.name.endswith('.md'):
   fid=f.stem[5:];native=S/'baseline/native'/(fid+'.json')
   if native.exists():
    try:
     nd=json.loads(native.read_text())
     while 'content' in nd:nd=json.loads(nd['content'][0]['text'])
     txt=f.read_text()
     if nd['statement'].strip() in txt and nd['proof'].strip() in txt:
      bb=f.read_bytes()
      coverage.append(dict(source=str(f),sha256=hashlib.sha256(bb).hexdigest(),bytes=len(bb),previous_fixed_matches=[],new_payload_path=None,status='Unchanged accepted ENTRY fact source copy; exact statement and proof checked against pinned baseline/native. Input only, not new mathematics. See fixed startup SOURCE_INDEX and ENTRY_FACT_BINDINGS.',fact_id=fid))
      continue
    except (ValueError,KeyError):pass
  add(f,'stage/'+local,'Exact current author/accepted/status bytes; only actual native terminal proof binding grants acceptance')
for n in ['stage.json','CONTINUATION_HANDOFF.md','CURRENT_RUNTIME.json','CURRENT_GOAL.json','CURRENT_QUEUE_OBSERVATION.json','AUTOMATION_READBACK.json','STOPPED.json','STOP_REQUESTED.json','native-goal-pause.json','native-goal-post-stop.json','ACTIVATION_RECEIPT.json','ROLE_START_READBACK.json','ROLE_PROVISIONING.json','STAGE11_AUTOMATION_ABSENCE_QUERY.json','WATCHDOG_READY.json','QUOTA_WATCH_READY.json','CONTINUOUS_ARCHIVE_READY.json','PREPARED_OPS_SCRIPTS.json','FIXED_TASK_INPUT_READBACK.json']:
 f=O/n
 if f.is_file():add(f,'control/'+n,'Actual control/readback, timestamp scoped')
ids=sorted(f.stem for f in (P/'fact_graph/facts').glob('*.md') if not (P/'fact_graph/_revoked'/f.name).exists())
baseline=json.loads((S/'baseline/ENTRY_FACT_BINDINGS.json').read_text());old={x['fact_id'] for x in baseline['bindings']}
state=dict(at_utc=now.isoformat(),accepted_count=len(ids),accepted_ids=ids,new_vs_entry=sorted(set(ids)-old),revoked_vs_entry=sorted(old-set(ids)),T0=c['t0_utc'],T_stop=c['hard_deadline_utc'],stage_status=c['status'],source_status_semantics='Graph identity is not novelty/general theorem. N/X/CB/SC statuses require actual proof in supplied report.')
put('ACTUAL_STATE.json',json.dumps(state,indent=2)+'\n','Actual unrevoked fact graph and immutable stage','Time-scoped actual state')
put('PROGRESS.md',summary.read_bytes(),str(summary),'Ops actual report; preserves proofs/acceptance and gaps separately')
put('SOURCE_COVERAGE.json',json.dumps(dict(at_utc=now.isoformat(),entries=coverage,scope='Changed public stage Markdown mathematics/role control and selected exact submission/evidence. Not filesystem mirror. Old task/history/unchanged proof content remains fixed by prior links. New path only confirmed after actual remote readback.'),indent=2)+'\n','Current stable source bytes and previous authenticated receipts','Incremental content binding')
put('BASELINE_USE.md',(S/'BASELINE_USE.md').read_bytes() if (S/'BASELINE_USE.md').exists() else '# Actual dependencies\n\nUse baseline/ENTRY_FACT_BINDINGS.json and prior fixed startup BASELINE_USE; no new claim promoted by freeze. Every proof retains its explicit current scope.\n','Current main dependency use or prior startup scope','Exact accepted premises; author materials not facts')
put('PRIOR_PUBLICATIONS.json',json.dumps(reg,indent=2)+'\n','Actual publication registry','Fixed prior proofs and receipts')
(D/'MANIFEST.json').write_text(json.dumps(dict(at_utc=now.isoformat(),archive_relative_path=rel,entries=entries),indent=2)+'\n')
fs=sorted(f for f in D.rglob('*') if f.is_file());(D/'CHECKSUMS.sha256').write_text(''.join(hashlib.sha256(f.read_bytes()).hexdigest()+'  '+f.relative_to(D).as_posix()+'\n' for f in fs))
out=dict(relative=rel,label=a.label,files=len(fs)+1);(O/(a.label+'_FREEZE.json')).write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out))

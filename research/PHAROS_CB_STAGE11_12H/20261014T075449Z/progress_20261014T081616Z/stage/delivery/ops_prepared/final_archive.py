"""Prepared nonmodel end-of-stage archival. No model calls or mathematical rewriting."""
from pathlib import Path
import json,datetime,hashlib,subprocess,os,time,tomllib
O=Path(__file__).resolve().parent
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def dump(p,v):p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n')
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 c=json.loads((O/'stage.json').read_text());S=Path(c['stage_dir']);R=Path(c['worktree'])
 assert (O/'STOPPED.json').exists(),'Actual stop receipt required'
 stop=json.loads((O/'STOPPED.json').read_text());assert stop['local_stop_confirmed'] and not stop['local_project_processes_remaining']
 fd=os.open(O/'final-archive-once.lock',os.O_CREAT|os.O_EXCL|os.O_WRONLY);os.close(fd)
 # Prepared post-stop observation only: no model, math edit or new research.
 wpid=int((O/'watchdog.pid').read_text());wd=Path('/proc')/str(wpid)
 for unused in range(30):
  if not wd.exists():break
  args=(wd/'cmdline').read_bytes().replace(b'\0',b' ').decode(errors='replace') if (wd/'cmdline').exists() else ''
  if str(O/'stage_control.py') not in args or ' watch' not in args:break
  time.sleep(0.2)
 args=(wd/'cmdline').read_bytes().replace(b'\0',b' ').decode(errors='replace') if (wd/'cmdline').exists() else ''
 watchdog={'at_utc':now(),'pid':wpid,'same_watchdog_alive':str(O/'stage_control.py') in args and ' watch' in args,'observed_command':args,'done_marker':(O/'WATCHDOG_DONE').exists()}
 dump(O/'WATCHDOG_FINAL_READBACK.json',watchdog)
 automation_path=Path('/mnt/c/Users/dell/.codex/automations/pharos/automation.toml')
 try:
  if automation_path.exists():
   automation=tomllib.loads(automation_path.read_text())
   audit={'at_utc':now(),'id':automation.get('id'),'status':automation.get('status','UNKNOWN'),'scope':'current desktop automation store','configuration_exists':True}
  else:
   query=json.loads((O/'STAGE11_AUTOMATION_ABSENCE_QUERY.json').read_text())
   confirmed=query.get('enumerationComplete') and not query.get('pharosExists')
   automation={'id':'pharos','status':'ABSENT_CONFIRMED' if confirmed else 'UNKNOWN'}
   audit={'at_utc':now(),**automation,'query':query,'configuration_exists':False,'not_recreated':True}
 except Exception as exc:
  automation={'id':'pharos','status':'UNKNOWN'}
  audit={'at_utc':now(),**automation,'error_type':type(exc).__name__,'error':str(exc),'archive_continues':True}
 dump(O/'AUTOMATION_FINAL_READBACK.json',audit)
 try:
  goal=json.loads((O/'native-goal-post-stop.json').read_text()) if (O/'native-goal-post-stop.json').exists() else {}
 except Exception as exc:
  goal={}
  dump(O/'FINAL_GOAL_READ_ERROR.json',{'at':now(),'error_type':type(exc).__name__,'error':str(exc),'archive_continues':True})
 dump(O/'STOP_AUDIT.json',{'at_utc':now(),'hard_deadline_utc':c['hard_deadline_utc'],'actual_local_stop_utc':stop['at'],'native_goal_status':goal.get('after',{}).get('goal',{}).get('status','UNKNOWN'),'native_goal_thread':goal.get('after',{}).get('goal',{}).get('threadId','UNKNOWN'),'local_stop_confirmed':stop['local_stop_confirmed'],'remaining_project_processes':stop['local_project_processes_remaining'],'watchdog':watchdog,'automation_status':automation['status'],'provider_cancellation':'UNKNOWN','no_new_model_or_math':True})
 # Update only operator metadata based on actual stop evidence, never the native Goal DB.
 c['status']='STOPPED';c['actual_stop_utc']=stop['at']
 (O/'stage.json').write_text(json.dumps(c,indent=2)+'\n')
 stamp=datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%SZ')
 rel='research/PHAROS_CB_STAGE11_12H/'+c['stage_id']+'/progress_'+stamp
 D=R/rel;D.mkdir(parents=True)
 reg=json.loads((O/'PUBLISHED_SNAPSHOTS.json').read_text());seen={}
 for q in reg['snapshots']:
  rr=json.loads((O/q['readback_receipt']).read_text());assert rr['all_paths_readback']
  for f in rr['files']:seen.setdefault(f['sha256'],[]).append({'commit':q['payload_commit'],'path':f['path'],'bytes':f['bytes']})
 manifest=[];coverage=[]
 def put(n,b,src):
  if isinstance(b,str):b=b.encode()
  d=D/n;d.parent.mkdir(parents=True,exist_ok=True);d.write_bytes(b)
  manifest.append(dict(path=n,repository_path=rel+'/'+n,bytes=len(b),sha256=sha(b),source=src))
 # Only current-stage public sources, no actor homes/auth/worker memory or unrelated trees.
 selected=[]
 for f in S.rglob('*'):
  if not f.is_file():continue
  local=f.relative_to(S).as_posix()
  if local.startswith('materials/') or local.startswith('baseline/native/'):continue
  if any(x in f.parts for x in ['.codex-home','.git','__pycache__']):continue
  if f.suffix.lower() not in ['.md','.mmd','.tex','.json','.txt','.sha256','.py','.log','.pydata'] and f.name not in ['SHA256SUMS','MANIFEST']:continue
  if 'C064' in local.upper():raise ValueError('Protected path unexpectedly selected')
  selected.append(f)
 for f in sorted(selected):
  b=f.read_bytes();assert b==f.read_bytes(),'Unstable source after stop'
  h=sha(b);prior=[x for x in seen.get(h,[]) if x['bytes']==len(b)]
  local=f.relative_to(S).as_posix()
  if not prior:put('stage/'+local,b,str(f))
  coverage.append(dict(stage_path=local,bytes=len(b),sha256=h,previous_fixed_matches=prior,new_payload_path=None if prior else rel+'/stage/'+local))
 for n in ['stage.json','STOPPED.json','STOP_REQUESTED.json','native-goal-pause.json','native-goal-post-stop.json','AUTOMATION_PAUSE_READBACK.json','after-full-stop-recheck.json','ABSOLUTE_DEADLINE_READBACK.json','ACTIVATION_RECEIPT.json','WATCHDOG_FINAL_READBACK.json','AUTOMATION_FINAL_READBACK.json','STOP_AUDIT.json','FINAL_GOAL_READ_ERROR.json','FINAL_ARCHIVE_ERROR.json','STAGE09_ARCHIVE_REPAIR_COMPLETE.json','AUTOMATION_READBACK.json']:
  f=O/n
  if f.is_file():put('stop/'+n,f.read_bytes(),str(f))
 # Preprepared mechanical role/status/index and usage views: no mathematical rewrite.
 put('USAGE.json',json.dumps({'initial_visible_weekly_remaining_percent':c.get('initial_visible_weekly_remaining_percent','UNKNOWN'),'latest':({k:v for k,v in json.loads((O/'QUOTA_LATEST.json').read_text()).items() if k!='raw'}) if (O/'QUOTA_LATEST.json').exists() else 'UNKNOWN','not_token_conversion':True,'credits_hardblock':'UNKNOWN; conservative quota guard used'},indent=2)+'\n','actual native quota observations')
 put('RESULTS_INDEX.md','# Mechanical full-stage index\n\nAll recorded objects and exact versions are listed in FULL_STAGE_OBJECT_INDEX.json. Mathematical judgments are in unchanged stage/delivery/RESULT.md and per-role STATUS/PROOF. Missing bodies remain missing; interrupted calls are not accepted.\n','preprepared index template')
 put('UNUPLOADED.json',json.dumps({'scope':'all selected current stage public bytes','unuploaded_selected_math':[],'outside_stage_math':'UNKNOWN unless author index explicitly records it','protected_private_exclusions':['credentials','actorhomes','C064','canonical/control','otherprojects']},indent=2)+'\n','mechanical selected-source coverage')
 put('FULL_STAGE_OBJECT_INDEX.json',json.dumps({'at_utc':now(),'objects':coverage,'prior_publications':reg,'scope':'Stage public mathematical/control sources only. Not complete local filesystem mirror. Mathematical status follows original authors and native bindings, not this script.'},indent=2)+'\n','prepared script actual byte inventory')
 put('CHECKPOINT.md','# Stage11 stopped: prepared nonmodel checkpoint\n\nOriginal T0: '+c['t0_utc']+'\nAbsolute stop: '+str(c.get('hard_deadline_utc') or 'Cancelled by user; quota exhaustion endpoint')+'\nActual local stop: '+stop['at']+'\n\nExisting mathematical statements and gaps are preserved unchanged under stage/. See FULL_STAGE_OBJECT_INDEX.json for all current objects and prior fixed versions. Missing author final statements remain missing; this script generates no mathematics. Native pause/actual process receipts are under stop/. Provider cancellation UNKNOWN unless separately observed. No automatic next stage.\n','prepared template with actual stop fields')
 put('PROGRESS.md','# Stage11 final nonmodel archive\n\nResearch already stopped. This archive was generated by a pre-prepared nonmodel script at '+now()+'. All proof bytes, scopes and statuses are retained as authored, with actual native receipts where available. This is not a new acceptance or a general uniqueness conclusion. See CHECKPOINT.md, FULL_STAGE_OBJECT_INDEX.json and stop/.\n','prepared template')
 put('BASELINE_USE.md',(S/'BASELINE_USE.md').read_bytes() if (S/'BASELINE_USE.md').exists() else '# Dependencies\nSee unchanged entry bindings and each actual manuscript. No new premise is promoted by archival.\n','existing author dependencies')
 put('EXCLUSIONS.json',json.dumps({'not_filesystem_mirror':True,'excluded':['unchanged old material caches referenced by fixed source index','private credentials and actor homes','worker-local memories','unrelated projects and protected paths'],'unuploaded_selected_mathematical_bodies':0,'outside_stage_new_math':'UNKNOWN unless author indexes declare otherwise'},indent=2)+'\n','predefined selection scope, honest unknown')
 dump(D/'MANIFEST.json',{'at_utc':now(),'archive_relative_path':rel,'entries':manifest})
 (D/'CHECKSUMS.sha256').write_text(''.join(sha(f.read_bytes())+'  '+f.relative_to(D).as_posix()+'\n' for f in sorted(D.rglob('*')) if f.is_file()))
 from publish_progress import publish as first_publish,readback,git,BRANCH
 def publish(relative,message,label):
  try:return first_publish(relative,message,label)
  except Exception as initial_error:
   pending_path=O/(label+'_COMMIT.json')
   if not pending_path.exists():raise
   pending=json.loads(pending_path.read_text());commit=pending['payload_commit']
   assert pending['archive_relative_path']==relative and git('rev-parse','HEAD')==commit
   errors=[repr(initial_error)]
   for attempt in range(3):
    try:
     subprocess.run(['git','push','origin',commit+':refs/heads/'+BRANCH],cwd=R,check=True,capture_output=True)
     rr=readback(commit,relative,label+'_REMOTE_READBACK')
     registry=json.loads((O/'PUBLISHED_SNAPSHOTS.json').read_text())
     matches=[x for x in registry['snapshots'] if x['archive_relative_path']==relative]
     assert not matches or matches[0]['payload_commit']==commit
     if not matches:
      registry['snapshots'].append({'payload_commit':commit,'branch':BRANCH,'archive_relative_path':relative,'files':rr['files_count'],'all_paths_readback':True,'readback_receipt':label+'_REMOTE_READBACK.json'})
      dump(O/'PUBLISHED_SNAPSHOTS.json',registry)
     dump(O/(label+'_TRANSPORT_RECOVERY.json'),{'at_utc':now(),'errors':errors,'fixed_commit':commit,'successful_attempt':attempt+1,'no_new_commit_or_math':True})
     return {k:v for k,v in rr.items() if k!='files'}
    except Exception as retry_error:
     errors.append(repr(retry_error));time.sleep(2)
   raise RuntimeError('Exact-commit transport recovery failed: '+repr(errors))
 first=publish(rel,'Archive stopped stage11 existing mathematical objects and native stop evidence','STAGE11_FINAL')
 # Subsequent receipt-only commit and a second authenticated remote readback.
 stamp2=datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%SZ')
 rel2='research/PHAROS_CB_STAGE11_12H/'+c['stage_id']+'/progress_'+stamp2
 if rel2==rel:raise RuntimeError('Receipt timestamp collision; use original payload receipt and report')
 D2=R/rel2;D2.mkdir(parents=True)
 (D2/'REMOTE_READBACK.json').write_bytes((O/'STAGE11_FINAL_REMOTE_READBACK.json').read_bytes())
 dump(D2/'PRIOR_PUBLICATIONS.json',json.loads((O/'PUBLISHED_SNAPSHOTS.json').read_text()))
 (D2/'PROGRESS.md').write_text('# Final remote receipt\n\nPayload fixed commit '+first['payload_commit']+'; every payload path byte/SHA256/Gitblob/path checked. No new mathematics. All model work remains stopped.\n')
 (D2/'CHECKSUMS.sha256').write_text(''.join(sha(f.read_bytes())+'  '+f.name+'\n' for f in sorted(D2.iterdir())))
 second=publish(rel2,'Record stage11 final authenticated readback receipt','STAGE11_FINAL_RECEIPT')
 dump(O/'FINAL_ARCHIVE_COMPLETE.json',{'at_utc':now(),'payload':first,'receipt':second,'nonmodel_only':True})
 with (O/'CONTINUATION_HANDOFF.md').open('a') as f:f.write('\n## STOPPED: no restart\n'+json.dumps({'payload':first,'receipt':second},indent=2)+'\n')
 print(json.dumps({'payload':first,'receipt':second,'nonmodel_only':True}))
if __name__=='__main__':
 try:main()
 except BaseException as e:
  dump(O/'FINAL_ARCHIVE_ERROR.json',{'at_utc':now(),'error_type':type(e).__name__,'error':str(e),'models_must_remain_stopped':True})
  raise

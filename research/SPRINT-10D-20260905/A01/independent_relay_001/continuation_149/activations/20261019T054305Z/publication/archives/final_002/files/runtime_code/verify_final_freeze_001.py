"""Nonmodel readback of the author's frozen mathematical bytes and own shutdown."""
from pathlib import Path
from datetime import datetime,timezone
import json,hashlib,os
from hard_stop_watchdog import process_time
R=Path('\\\\?\\'+str(Path(__file__).resolve().parents[1]));M=R/'native/generation/results/c149';G=R/'native/generation'
now=lambda:datetime.now(timezone.utc).isoformat()
get=lambda p:json.loads(p.read_bytes())
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
frozen=get(M/'CLOSEOUT_FREEZE.json');checked=[]
for row in frozen['files']:
    p=G/row['path']
    assert p.is_file(),row['path']
    assert len(p.read_bytes())==row['bytes'] and sha(p)==row['sha256'],row['path']
    checked.append(row['path'])
manifest=[]
for line in (M/'CHECKSUMS.sha256').read_text(encoding='utf-8-sig').splitlines():
    if not line.strip():continue
    h,p=line.split(maxsplit=1);p=p.lstrip('* ')
    candidates=[Path(os.path.normpath(str(G/p))),Path(os.path.normpath(str(M/p)))]
    hit=next((v for v in candidates if v.is_file()),None)
    assert hit is not None,p
    assert sha(hit)==h.lower(),p
    manifest.append(p)
audit={'at':now(),'activation_id':'C149_20261019T054305Z','author_freeze_utc':frozen['frozen_utc'],'freeze_file_sha256':sha(M/'CLOSEOUT_FREEZE.json'),'frozen_files_checked':checked,'sha_manifest_entries_checked':manifest,'all_frozen_bytes_unchanged':True,'scope':'Byte audit only; not a mathematical review or an upgrade of follow-ons','old_frozen_material_mutated':False}
(M/'FINAL_FREEZE_BINDING.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
reg=get(R/'runtime/ROLE_REGISTRY.json');proc=get(R/'runtime/FINAL_PROCESS_STATE.json')
assert reg['native_verifications_inflight']==0 and all(x['state'] in ('stopped','completed') for x in reg['roles'])
for role in reg['roles']:
    for p in role['owned_processes']:assert process_time(p['pid'])!=p['creation_time_100ns']
wd=get(R/'runtime/watchdog/READY.json');alive=process_time(wd['pid'])==wd['creation_time_100ns']
assert not alive
err=R/'runtime/watchdog_stderr.txt';text=err.read_text(encoding='utf8')
assert 'JSONDecodeError' in text and 'WATCHDOG_CLOSE.json' in text
observed={'at':now(),'activation_id':reg['activation_id'],'native_author_and_verifiers_closed':True,'native_verifications_inflight':0,'registered_model_process_audit':proc,'old_goal_readonly':get(R/'runtime/OLD_GOAL_FINAL_READONLY.json'),'watchdog':{'pid':wd['pid'],'creation_time_100ns':wd['creation_time_100ns'],'same_owned_process_alive':False,'normal_closed_record_exists':(R/'runtime/watchdog/CLOSED.json').exists(),'actual_status':'EXITED_WITH_JSON_DECODE_ERROR_READING_CLOSE_SIGNAL_AFTER_NATIVE_WORK_CLOSED','observed_stderr_sha256':sha(err),'exact_stderr':text,'cause':'Observed empty JSON at close-signal read; a non-atomic write/read race is the inferred cause','restarted':False,'provider_side_cancellation':'UNKNOWN'},'deadline_archiver':'Still nonmodel-only waiting for FINAL_ARCHIVE_DONE; final receipt records its terminal state','dispatch_gate':get(R/'runtime/STOP_LONG_DISPATCH.json'),'no_new_human_stop_instruction':True,'new_round_started':False,'shared_services_or_other_projects_managed':False}
(M/'FINAL_PROCESS_STATE.json').write_text(json.dumps(observed,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
print(json.dumps({'freeze_audit':'PASS','frozen_files':len(checked),'checksum_entries':len(manifest),'native_inflight':0,'watchdog_status':observed['watchdog']['actual_status'],'old_goal_status':observed['old_goal_readonly']['status']}))

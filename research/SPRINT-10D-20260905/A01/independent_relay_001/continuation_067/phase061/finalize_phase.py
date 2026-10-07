from pathlib import Path
import hashlib,json,datetime
p=Path(__file__).resolve().parent
now=datetime.datetime.now(datetime.timezone.utc).isoformat()
def digest(b): return hashlib.sha256(b).hexdigest()
req=json.loads((p/'req1.json').read_text(encoding='utf-8'))
resp=json.loads((p/'resp1_structured.json').read_text(encoding='utf-8'))
assert req['statement']==(p/'SUBMITTED_STATEMENT.md').read_text(encoding='utf-8')==resp['statement']
assert req['proof']==(p/'SUBMITTED_PROOF.md').read_text(encoding='utf-8')
assert digest((p/'SUBMITTED_STATEMENT.md').read_bytes())=='54cf40745d1d1a12522a66d5bbd54eca6f73d3e8bf1196050ba20c5a7ba2120c'
assert digest((p/'SUBMITTED_PROOF.md').read_bytes())=='940d080a09a0a342950c4e5f4fa97fdd72bd2e42077c26a36e240be23e5117da'
assert resp['verdict']=='correct'
assert not resp['verification_report']['critical_errors'] and not resp['verification_report']['gaps']
status=json.loads((p/'REQUEST_STATUS.json').read_text(encoding='utf-8'))
assert status['pending'] is False
support=p/'transplantation'
checked=0
for line in (support/'CHECKSUMS.sha256').read_text(encoding='utf-8').splitlines():
    if not line.strip(): continue
    wanted,name=line.split('  ',1)
    target=(support/name).resolve()
    target.relative_to(support.resolve())
    assert digest(target.read_bytes())==wanted, name
    checked+=1
progress=json.loads((p/'PROGRESS.json').read_text(encoding='utf-8'))
progress.update(utc=now,status='CHECKPOINT_SAVED_NO_MORE_DISPATCH',stage_closed=True,fresh_pending=False,helper_in_flight=None)
(p/'PROGRESS.json').write_text(json.dumps(progress,indent=2)+'\n',encoding='utf-8',newline='\n')
delta=json.loads((p/'STATE_DELTA.json').read_text(encoding='utf-8'))
delta.update(final_save_utc=now,support_static_checks_verified=checked,pending_work=0)
(p/'STATE_DELTA.json').write_text(json.dumps(delta,indent=2)+'\n',encoding='utf-8',newline='\n')
for name in ['RESULT.md','RESUME.md']:
    text=(p/name).read_text(encoding='utf-8')
    text+='\nFinal save observed UTC: '+now+'. No pending helper or verifier.\n'
    (p/name).write_text(text,encoding='utf-8',newline='\n')
excluded={'CHECKSUMS.sha256','FILE_INVENTORY.json'}
payload=[]
for f in sorted(p.rglob('*')):
    if not f.is_file():continue
    rel=f.relative_to(p).as_posix()
    if rel in excluded:continue
    b=f.read_bytes()
    payload.append({'path':rel,'bytes':len(b),'sha256':digest(b)})
inventory={'phase':'061','utc':now,'payload_count':len(payload),'manifest_entries_expected':len(payload)+1,'manifest_excludes_itself':True,'inventory_excludes_itself_and_parent_manifest':True,'support_static_checks_verified':checked,'files':payload}
(p/'FILE_INVENTORY.json').write_text(json.dumps(inventory,indent=2)+'\n',encoding='utf-8',newline='\n')
all_entries=payload+[{'path':'FILE_INVENTORY.json','sha256':digest((p/'FILE_INVENTORY.json').read_bytes())}]
all_entries.sort(key=lambda x:x['path'])
(p/'CHECKSUMS.sha256').write_text(''.join(e['sha256']+'  '+e['path']+'\n' for e in all_entries),encoding='utf-8',newline='\n')
for e in all_entries: assert digest((p/e['path']).read_bytes())==e['sha256']
print(json.dumps({'final_save_utc':now,'manifest_entries':len(all_entries),'total_phase_files':len(all_entries)+1,'support_checks_verified':checked,'input_response_bindings_verified':True,'pending_work':0,'manifest_sha256':digest((p/'CHECKSUMS.sha256').read_bytes()),'original':'UNRESOLVED','outer_goal_actual':'paused'},indent=2))


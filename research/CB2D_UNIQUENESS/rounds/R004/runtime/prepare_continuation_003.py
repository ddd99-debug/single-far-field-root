import hashlib,json
from datetime import datetime,timezone
from pathlib import Path
R=Path(__file__).resolve().parent;G=R/'native/generation';A=R/'attempts/003';OLD=R/'attempts/002'
assert not A.exists();assert json.loads((OLD/'NATIVE_PROCESS_STOP.json').read_text())['native_exit_code']==0
A.mkdir(parents=True)
prompt=(R.parent/'input/SUPERVISOR_RESUME_004.md').read_bytes();(G/'input/SUPERVISOR_RESUME_004.md').write_bytes(prompt)
record={'at_utc':datetime.now(timezone.utc).isoformat(),'round':'CB2D-R004','target_RUN_ID':'01a142a8-a0ec-7a13-bc4a-d08725f2f8cf','ACTIVATION_ID':'01a1470b-b542-7c11-9467-994a47469d0c','prompt_path':'input/SUPERVISOR_RESUME_004.md','bytes':len(prompt),'sha256':hashlib.sha256(prompt).hexdigest(),'mechanism':'Same native main continuation with supported actual automatic approval reviewer; no bypass or clock reset'}
(A/'DISPATCH_LEDGER.jsonl').write_text(json.dumps(record,ensure_ascii=False)+'\n',encoding='utf-8')
s=(OLD/'run.py').read_text(encoding='utf-8').replace('SUPERVISOR_RESUME_001.md','SUPERVISOR_RESUME_004.md')
s=s.replace("'-c','approval_policy=\"never\"'", "'-c','approval_policy=\"on-request\"','-c','approvals_reviewer=\"auto_review\"'")
s=s.replace("'approval_policy','sandbox_policy'", "'approval_policy','approvals_reviewer','sandbox_policy'")
s=s.replace("binding['continuation_of_attempt']='001'", "binding['continuation_of_attempt']='002'")
assert 'approval_policy="never"' not in s and 'approvals_reviewer="auto_review"' in s
(A/'run.py').write_text(s,encoding='utf-8')
(R/'CURRENT_EXECUTION_ATTEMPT.json').write_text(json.dumps({'attempt':'003','relative_path':'attempts/003','initial_ACTIVATION_ID':record['ACTIVATION_ID'],'T0_reset':False},indent=2)+'\n',encoding='utf-8')
# Reset only the observer cursor for the new execution log, retaining public file-version history.
p=R/'SUPERVISOR_MONITOR_CURSOR.json'
if p.exists():
    c=json.loads(p.read_text());c['offset']=0;p.write_text(json.dumps(c),encoding='utf-8')
print(json.dumps(record))

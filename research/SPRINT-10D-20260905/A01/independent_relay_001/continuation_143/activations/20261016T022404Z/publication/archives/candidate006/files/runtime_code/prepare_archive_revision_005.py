from pathlib import Path
import hashlib,json
A=Path(__file__).resolve().parents[1];P=A/'publication';old=P/'archive_nonmodel_001.py';new=P/'archive_nonmodel_002.py'
assert not new.exists()
s=old.read_text(encoding='utf8')
needle="    for name in ('READY.json','HEARTBEAT.json','HARD_STOP_RESULT.json','CLOSED.json'):"
extra="""    # Additive same-activation recovery evidence; never overwrite first interruption.
    for name in safe_controller+('ACTUAL_THREAD_RESUME_PUBLIC.json','RECOVERY_BINDING.json','METER_CONFIRMATIONS.jsonl'):
        p=RUN/'runtime/controller_recovery_002'/name
        if p.exists():add('controller_recovery_002/'+name,p)
    for p in sorted((RUN/'runtime/controller_recovery_002').glob('STEER_*.json')):
        add('controller_recovery_002/'+p.name,p)
    for name in ('AUTHOR_READONLY_STATUS.json','QUOTA_READONLY.json','OLD_GOAL_READONLY.json','PROCESS_START.json','PROCESS_EXIT.json'):
        p=RUN/'runtime/controller_recovery_probe'/name
        if p.exists():add('recovery_readonly/'+name,p)
    for name in ('native_controller_002.py','prepare_recovery_002.py','native_recovery_probe_002.py','prepare_review_006.py','prepare_archive_revision_005.py'):
        p=RUN/'runtime'/name
        if p.exists():add('runtime_code/'+name,p)
    p=RUN/'ACTUAL_RECOVERY_PROMPT_002.txt'
    if p.exists():add('actual_dispatch/ACTUAL_RECOVERY_PROMPT_002.txt',p)
    add('archiver/archive_nonmodel_002.py',Path(__file__))
"""
assert needle in s;s=s.replace(needle,extra+needle)
s=s.replace("    quota=frozen_json('controller/LATEST_QUOTA.json');stop=frozen_json('controller/STOP_EVIDENCE.json')","""    quota=frozen_json('controller_recovery_002/LATEST_QUOTA.json') or frozen_json('controller/LATEST_QUOTA.json')
    stop=frozen_json('controller_recovery_002/STOP_EVIDENCE.json') or frozen_json('controller/STOP_EVIDENCE.json')""")
compile(s,str(new),'exec');new.write_text(s,encoding='utf8')
v={'purpose':'additive collection of same-activation recovery evidence and current selected quota/stop; old helper bytes preserved','helper':str(new),'sha256':hashlib.sha256(new.read_bytes()).hexdigest(),'remote_or_git_mutations':0}
(P/'ARCHIVER_IDENTITY_005.json').write_text(json.dumps(v,indent=2)+'\n',encoding='utf8')
print(json.dumps(v))


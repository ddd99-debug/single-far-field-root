from pathlib import Path
from datetime import datetime, timezone
import hashlib,json
A=Path(__file__).resolve().parents[1]
P=A/'publication'
source=P/'archive_nonmodel_002.py'
target=P/'archive_nonmodel_003.py'
assert not target.exists()
s=source.read_text(encoding='utf8')
old="""    for name in safe_controller+('ACTUAL_THREAD_RESUME_PUBLIC.json','RECOVERY_BINDING.json','METER_CONFIRMATIONS.jsonl'):
        p=RUN/'runtime/controller_recovery_002'/name
        if p.exists():add('controller_recovery_002/'+name,p)
    for p in sorted((RUN/'runtime/controller_recovery_002').glob('STEER_*.json')):
        add('controller_recovery_002/'+p.name,p)
"""
new="""    controllers=[RUN/'runtime/controller']+sorted((RUN/'runtime').glob('controller_recovery_[0-9][0-9][0-9]'))
    active_controller='controller'
    for directory in controllers[1:]:
        if (directory/'ACTUAL_THREAD_RESUME_PUBLIC.json').exists():
            active_controller=directory.name
        for name in safe_controller+('ACTUAL_THREAD_RESUME_PUBLIC.json','RECOVERY_BINDING.json','METER_CONFIRMATIONS.jsonl','CONTROLLER_ERROR.json','LIVE_STATUS.json','OWNED_LIVENESS.jsonl'):
            p=directory/name
            if p.exists():add(directory.name+'/'+name,p)
        for p in sorted(directory.glob('STEER_*.json')):
            add(directory.name+'/'+p.name,p)
"""
assert old in s
s=s.replace(old,new)
needle="    add('archiver/archive_nonmodel_002.py',Path(__file__))"
replacement="""    for directory in sorted((RUN/'runtime').glob('controller_recovery_probe*')):
        if not directory.is_dir():continue
        for name in ('AUTHOR_READONLY_STATUS.json','QUOTA_READONLY.json','OLD_GOAL_READONLY.json','PROCESS_START.json','PROCESS_EXIT.json'):
            p=directory/name
            if p.exists():add('recovery_readonly/'+directory.name+'/'+name,p)
    for name in ('native_controller_003.py','native_controller_004.py','prepare_recovery_003.py','prepare_recovery_004.py','native_recovery_probe_003.py','prepare_probe_003.py','read_process_liveness_004.py','PROCESS_LIVENESS_READONLY_004.json','prepare_bind_review_006.py','bind_review_006.py','prepare_archive_revision_006.py'):
        p=RUN/'runtime'/name
        if p.exists():add('runtime_code/'+name,p)
    for p in sorted(RUN.glob('ACTUAL_RECOVERY_PROMPT_*.txt')):
        add('actual_dispatch/'+p.name,p)
    add('archiver/archive_nonmodel_003.py',Path(__file__))"""
assert needle in s;s=s.replace(needle,replacement)
old="""    stop_path=RUN/'runtime/controller/STOP_EVIDENCE.json'
    need(not stopped or 'controller/STOP_EVIDENCE.json' in items,'Stop snapshot requires stable readable STOP_EVIDENCE')"""
new="""    need(not stopped or active_controller+'/STOP_EVIDENCE.json' in items or 'hard_stop/HARD_STOP_RESULT.json' in items,'Stop snapshot requires current-controller or watchdog stop evidence')"""
assert old in s;s=s.replace(old,new)
old="""    quota=frozen_json('controller_recovery_002/LATEST_QUOTA.json') or frozen_json('controller/LATEST_QUOTA.json')
    stop=frozen_json('controller_recovery_002/STOP_EVIDENCE.json') or frozen_json('controller/STOP_EVIDENCE.json')"""
new="""    quota=frozen_json(active_controller+'/LATEST_QUOTA.json')
    stop=frozen_json(active_controller+'/STOP_EVIDENCE.json')
    if not stop and stopped:stop=frozen_json('hard_stop/HARD_STOP_RESULT.json')
    # Earlier interrupted turns remain evidence, not the current activation's stop state."""
assert old in s;s=s.replace(old,new)
s=s.replace("'stop_evidence':stop if stopped else {'status':'NOT_OBSERVED'},","'active_controller':active_controller,'stop_evidence':stop if stopped else {'status':'NOT_OBSERVED'},")
compile(s,str(target),'exec')
target.write_text(s,encoding='utf8')
record={'at':datetime.now(timezone.utc).isoformat(),'helper':target.name,'sha256':hashlib.sha256(target.read_bytes()).hexdigest(),'previous_helper_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'new_model_calls':0,'shared_configuration_changed':False,'change':'Additive current recovery metadata selection; preserve older stops; collect safe recovery003/004 and exact dispatch. No remote or local Git mutations.'}
(P/'ARCHIVER_IDENTITY_006.json').write_text(json.dumps(record,indent=2)+'\n',encoding='utf8')
print(json.dumps(record))


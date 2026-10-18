"""Non-model observation and byte preservation for the interrupted C145 archive."""
from pathlib import Path
from datetime import datetime, timezone
import ctypes, hashlib, json
A=Path(__file__).resolve().parents[1]
M=A/'native/generation/results/c145'
O=M/'ops_archive_recovery_001'
O.mkdir(exist_ok=True)
k=ctypes.WinDLL('kernel32',use_last_error=True)
k.OpenProcess.argtypes=[ctypes.c_uint32,ctypes.c_int,ctypes.c_uint32]
k.OpenProcess.restype=ctypes.c_void_p
k.GetProcessTimes.argtypes=[ctypes.c_void_p]*5
k.CloseHandle.argtypes=[ctypes.c_void_p]
def observe(pid, expected):
    ctypes.set_last_error(0)
    h=k.OpenProcess(0x1000,False,pid)
    if not h:
        err=ctypes.get_last_error()
        return {'pid':pid,'expected_creation_100ns':expected,'winerror':err,
                'observed_creation_100ns':None,
                'same_owned_process_alive':False if err==87 else 'UNKNOWN'}
    try:
        times=[ctypes.c_uint64() for _ in range(4)]
        if not k.GetProcessTimes(h,*[ctypes.byref(x) for x in times]):
            return {'pid':pid,'same_owned_process_alive':'UNKNOWN','winerror':ctypes.get_last_error()}
        actual=times[0].value
        return {'pid':pid,'expected_creation_100ns':expected,'observed_creation_100ns':actual,
                'same_owned_process_alive':actual==expected}
    finally:k.CloseHandle(h)
def load(p):return json.loads(p.read_bytes().decode('utf-8-sig'))
def frozen(p):
    b=p.read_bytes()
    return {'source':str(p.relative_to(A)),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),
            'source_utf8':b.decode('utf-8')}
reg=load(A/'runtime/ROLE_REGISTRY.json')
rows=[]
for role in reg['roles']:
    for proc in role.get('owned_processes',[]):
        rows.append({'role':role['role'],**observe(proc['pid'],proc['creation_time_100ns'])})
for name in ['watchdog','resource_stop_relay','deadline_archive']:
    ready=load(A/('runtime/'+name+'/READY.json'))
    rows.append({'role':name,**observe(ready['pid'],ready['creation_time_100ns']),
                 'existing_closed_receipt':(A/('runtime/'+name+'/CLOSED.json')).exists()})
instruction='从中断处继续直到完成这轮任务'
receipt={'at':datetime.now(timezone.utc).isoformat(),'activation':'C145_20261017T013338Z',
 'purpose':'Recover existing-byte publication after the interruption; no mathematical continuation',
 'user_instruction_utf8':instruction,'user_instruction_bytes':len(instruction.encode()),
 'user_instruction_sha256':hashlib.sha256(instruction.encode()).hexdigest(),
 'original_hard_end_utc':'2026-10-17T11:33:38Z','T0_changed':False,
 'new_model_requests':0,'new_reviews':0,'goal_mutations':0,
 'observed_processes':rows,'native_inflight_record':reg['native_verifications_inflight'],
 'old_goal_last_readonly':load(A/'runtime/OLD_GOAL_AFTER_READONLY.json'),
 'interrupted_prepare_failure':frozen(A/'publication/operations/20261017T043204_542406Z_prepare/FAILURE.json'),
 'failed_operation_writes_enabled':False,
 'deadline_archiver_exit_cause':'UNKNOWN; no CLOSED receipt, no restart requested',
 'mathematical_status':'UNCHANGED; frozen evidence only','next_round_started':False}
target=O/'NONMODEL_PUBLIC_RECEIPT.json'
with target.open('x',encoding='utf-8',newline='\n') as f:
    json.dump(receipt,f,ensure_ascii=False,indent=2);f.write('\n')
source=O/Path(__file__).name
with source.open('xb') as f:f.write(Path(__file__).read_bytes())
print(json.dumps({'saved':str(target),'observations':rows,'new_model_requests':0}))


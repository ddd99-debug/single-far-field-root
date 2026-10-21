"""One actual upstream-native verification, on a completed frozen C158 packet.
No dispatch occurs until all byte, author-exit, resource and role gates pass.
"""
from pathlib import Path
from datetime import datetime,timezone
import ctypes,hashlib,importlib.util,json,os,sys,traceback
A=Path(__file__).resolve().parents[1];R=A/'runtime';V=A/'native/verification'
P=A/'coordinator/review_packet_001';D=R/'native_review002'
now=lambda:datetime.now(timezone.utc).isoformat()
sha=lambda b:hashlib.sha256(b).hexdigest()
def save(p,v):
    t=p.with_suffix(p.suffix+'.tmp');t.write_bytes((json.dumps(v,ensure_ascii=False,indent=2)+'\n').encode());os.replace(t,p)

class Basic(ctypes.Structure):
    _fields_=[('PerProcessUserTimeLimit',ctypes.c_int64),('PerJobUserTimeLimit',ctypes.c_int64),('LimitFlags',ctypes.c_uint32),('MinimumWorkingSetSize',ctypes.c_size_t),('MaximumWorkingSetSize',ctypes.c_size_t),('ActiveProcessLimit',ctypes.c_uint32),('Affinity',ctypes.c_size_t),('PriorityClass',ctypes.c_uint32),('SchedulingClass',ctypes.c_uint32)]
class IO(ctypes.Structure):
    _fields_=[(n,ctypes.c_uint64) for n in ('ReadOperationCount','WriteOperationCount','OtherOperationCount','ReadTransferCount','WriteTransferCount','OtherTransferCount')]
class Extended(ctypes.Structure):
    _fields_=[('BasicLimitInformation',Basic),('IoInfo',IO),('ProcessMemoryLimit',ctypes.c_size_t),('JobMemoryLimit',ctypes.c_size_t),('PeakProcessMemoryUsed',ctypes.c_size_t),('PeakJobMemoryUsed',ctypes.c_size_t)]

def main():
    assert not D.exists(),'Do not duplicate a native request.'
    K=json.loads((A/'RUN_CONTRACT.json').read_bytes());assert K['fixed_research_deadline'] is None
    assert not (R/'STOP_NOW.json').exists()
    reg=json.loads((R/'ROLE_REGISTRY.json').read_bytes())
    assert reg['native_verifications_inflight']==0
    assert all(x['state'] in ('completed','stopped','not_started') for x in reg['roles'])
    spec=importlib.util.spec_from_file_location('c158_owned_guard',R/'process_identity_016.py')
    guard=importlib.util.module_from_spec(spec);spec.loader.exec_module(guard)
    for role in reg['roles']:
        for old in role.get('owned_processes',[]):
            assert guard.process_time(old['pid'])!=old['creation_time_100ns'],'Old owned process still live.'
    # Complete the check also for every numerical process, not merely model owners.
    hist=json.loads((A/'native/generation/results/c158/OWNED_COMPUTATIONS.json').read_bytes())['history']
    ended={(r['process']['pid'],r['process']['creation_time_100ns']) for r in hist if r['event']=='finished'}
    for r in hist:
        if r['event']!='started':continue
        x=r['process'];key=(x['pid'],x['creation_time_100ns'])
        assert guard.process_time(x['pid'])!=x['creation_time_100ns'],'C158 computation still alive.'
        assert key in ended,'C158 computation has no actual terminal record.'
    binding=json.loads((P/'SUBMISSION_BINDING.json').read_bytes())
    raw=(P/'REQUEST.json').read_bytes();assert sha(raw)==binding['request_sha256']
    req=json.loads(raw)
    assert sha(req['statement'].encode())==binding['statement_utf8_sha256']
    assert sha(req['proof'].encode())==binding['proof_utf8_sha256']
    for row in json.loads((P/'FILE_MANIFEST.json').read_bytes())['files']:
        b=Path(row['frozen_path']).read_bytes();assert len(b)==row['bytes'] and sha(b)==row['sha256']
    D.mkdir()
    kernel=ctypes.WinDLL('kernel32',use_last_error=True)
    kernel.CreateJobObjectW.argtypes=[ctypes.c_void_p,ctypes.c_wchar_p];kernel.CreateJobObjectW.restype=ctypes.c_void_p
    kernel.SetInformationJobObject.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_void_p,ctypes.c_uint32]
    kernel.AssignProcessToJobObject.argtypes=[ctypes.c_void_p,ctypes.c_void_p]
    kernel.GetCurrentProcess.restype=ctypes.c_void_p
    kernel.CloseHandle.argtypes=[ctypes.c_void_p]
    job=kernel.CreateJobObjectW(None,None);assert job
    limits=Extended();limits.BasicLimitInformation.LimitFlags=0x2000
    assert kernel.SetInformationJobObject(job,9,ctypes.byref(limits),ctypes.sizeof(limits))
    assert kernel.AssignProcessToJobObject(job,kernel.GetCurrentProcess())
    identity={'pid':os.getpid(),'creation_time_100ns':guard.process_time(os.getpid()),'kind':'owned_native_verifier_kill_on_close_job'}
    reg['native_verifications_inflight']=1
    reg['roles'].append({'role':'verifier','state':'active','thread_id':'UNKNOWN_UNTIL_ACTUAL_CLI_RESPONSE','owned_processes':[identity]})
    save(R/'ROLE_REGISTRY.json',reg)
    save(D/'STARTED.json',{'at':now(),'activation_id':K['activation_id'],'identity':identity,'root_plus_verifier_active_roles':2,'native_inflight':1,'request_sha256':sha(raw),'fixed_research_deadline':None})
    os.environ['CODEX_BIN']=str(R/'verifier_gate/codex_controlled.cmd')
    os.environ['CODEX_MODEL']='gpt-6-astra';os.environ['CODEX_REASONING_EFFORT']='ultra'
    os.environ['PYTHONIOENCODING']='utf-8'
    sys.path.insert(0,str(V))
    from api import server
    rid=server._allocate_run_id(req['statement'])
    stdin=server.build_prompt(rid,req['statement'],req['proof']).encode()
    save(D/'ACTUAL_REQUEST.json',{'at':now(),'run_id':rid,'request_file':str(P/'REQUEST.json'),'request_sha256':sha(raw),'stdin_utf8_bytes':len(stdin),'stdin_utf8_sha256':sha(stdin),'native_api_source_sha256':sha((V/'api/server.py').read_bytes()),'native_timeout_seconds':server.CODEX_TIMEOUT_SECONDS,'runner_sha256':sha(Path(__file__).read_bytes())})
    (P/'ACTUAL_SUBMITTED_NATIVE_PROMPT.md').write_bytes(stdin)
    (P/'ACTUAL_REQUEST_METADATA.json').write_bytes((D/'ACTUAL_REQUEST.json').read_bytes())
    try:
        response=server.run_codex_verification(rid,req['statement'],req['proof'])
        save(D/'ACTUAL_RETURN.json',{'at':now(),'run_id':rid,'response':response})
        vp=server._verification_path(rid);saved=server._prompt_path(rid)
        save(P/'NATIVE_RETURN_BINDING.json',{'at':now(),'run_id':rid,'request_sha256':sha(raw),'stdin_sha256':sha(stdin),'saved_prompt_sha256':sha(saved.read_bytes()),'saved_prompt_raw_equals_stdin':saved.read_bytes()==stdin,'saved_prompt_note':'The upstream Windows text writer can translate LF to CRLF; the actual stdin bytes are separately fixed.','verification_path':str(vp),'verification_sha256':sha(vp.read_bytes()),'native_actual_response':response,'scope':'Only the exact submitted statement/proof and dependencies. Root adjudication is separate.'})
        (P/'ACTUAL_VERIFICATION.json').write_bytes(vp.read_bytes())
        frozen_checks=[]
        for row in json.loads((P/'FILE_MANIFEST.json').read_bytes())['files']:
            fb=Path(row['frozen_path']).read_bytes()
            frozen_checks.append({'path':row['relative_path'],'bytes_equal':len(fb)==row['bytes'] and sha(fb)==row['sha256']})
        saved_bytes=saved.read_bytes()
        save(P/'POST_REVIEW_INPUT_BINDING.json',{'at':now(),'run_id':rid,
            'files':frozen_checks,'all_frozen_input_bytes_preserved':all(x['bytes_equal'] for x in frozen_checks),
            'actual_stdin_sha256':sha(stdin),'saved_prompt_sha256':sha(saved_bytes),
            'saved_prompt_raw_equals_stdin':saved_bytes==stdin,
            'saved_prompt_lf_normalized_equals_stdin':saved_bytes.replace(b'\r\n',b'\n')==stdin.replace(b'\r\n',b'\n'),
            'root_acceptance_requires_valid_binding':True})

        for n in ('ACTUAL_FINAL_NATIVE_CAPABILITY.json','ACTUAL_FINAL_NATIVE_CAPABILITY_PROBE_EXIT.json','ACTUAL_NATIVE_ARGV.json'):
            q=R/'verifier_gate'/n
            if q.exists():(P/n).write_bytes(q.read_bytes())
        lp=server._log_path(rid)
        if lp.exists():
            import re
            lb=lp.read_bytes();m=re.search(rb'session id:\s*([0-9a-f-]{36})',lb)
            save(P/'NATIVE_RUNTIME_IDENTITY.json',{'at':now(),'run_id':rid,'native_session_id':m.group(1).decode() if m else 'UNKNOWN',
                'requested_model':'gpt-6-astra','requested_effort':'ultra','requested_service_tier':'priority',
                'provider_backend_attestation':'UNKNOWN','local_log_sha256':sha(lb),'local_log_bytes':len(lb),
                'private_cli_transcript_exported':False})
        state='completed'
    except BaseException as exc:
        (D/'TOOL_FAILURE.txt').write_text(traceback.format_exc(),encoding='utf8')
        save(D/'TOOL_FAILURE.json',{'at':now(),'run_id':rid,'error':repr(exc),'mathematical_verdict':'NONE_FROM_TOOL_ERROR','provider_inflight':'UNKNOWN','automatic_retry':False})
        state='stopped_unknown_provider'
    finally:
        reg=json.loads((R/'ROLE_REGISTRY.json').read_bytes())
        reg['roles'][-1]['state']=state
        reg['native_verifications_inflight']=0 if state=='completed' else 'UNKNOWN'
        save(R/'ROLE_REGISTRY.json',reg)
        save(D/'EXITING.json',{'at':now(),'run_id':rid,'state':state,'native_inflight':reg['native_verifications_inflight']})
        # The wrapper itself is inside this job. Keep the non-inheritable
        # handle open until process exit; closing it here would terminate
        # the wrapper before its ordinary final return. OS exit closes it
        # and therefore cannot leave descendant processes behind.
    print(json.dumps({'run_id':rid,'state':state}))
if __name__=='__main__':main()

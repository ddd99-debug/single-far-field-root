from pathlib import Path
import datetime,difflib,hashlib,json
D=Path(__file__).resolve().parent;N=D.parent/'.runtime/c018_native_lead_001/generation/results/c018_original/C018_NATIVE_LEAD_001/phase_074'
sha=lambda b:hashlib.sha256(b).hexdigest()
oldpath=D/'prepared_inputs/req3_pre_dispatch_001'; current=D/'request_snapshots/req3'
old=json.loads((oldpath/'request.json').read_bytes());new=json.loads((current/'request.json').read_bytes())
assert (oldpath/'request.json').read_bytes()==(N/'req3_prepared_v0.json').read_bytes()
assert (current/'request.json').read_bytes()==(N/'req3.json').read_bytes()
assert old['statement']==new['statement']
ops=[]
for tag,i,j,a,b in difflib.SequenceMatcher(None,old['proof'],new['proof'],autojunk=False).get_opcodes():
    if tag=='equal':continue
    assert tag=='delete' and old['proof'][i:j]=='\n' and a==b
    ops.append({'tag':tag,'removed':repr(old['proof'][i:j]),'offset':i})
assert len(ops)==5
rows=[]
for name in ['sphere_real_dual_and_curvature_certificate.py','nonzonal_shape_hessian_certificate.py','nonzonal_finite_taylor_test_v4.py','nonzonal_finite_followthrough.py','nonzonal_finite_compact_checks_v2.py']:
    body=new['proof'].split('## '+name+'\n',1)[1].split('```python\n',1)[1].split('\n```',1)[0]+'\n'
    assert body.encode()==(N/name).read_bytes()
    replay=(D/'root_replay_req3'/name).read_bytes()
    assert replay==body.encode()+b'\n'
    rows.append({'name':name,'actual_submitted_code_sha256':sha(body.encode()),'native_source_byte_equal':True,'replayed_code_sha256':sha(replay),'replay_relation':'Exactly one additional terminal LF; every executable byte otherwise equal'})
rec={'observed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'prepared_v0_not_dispatched':True,'prepared_snapshot':str(oldpath.relative_to(D)),'prepared_raw_proof_sha256':sha(old['proof'].encode()),'actual_proof_sha256':sha(new['proof'].encode()),'actual_request_sha256':sha((current/'request.json').read_bytes()),'actual_dispatch_observation':'request_snapshots/req3/DISPATCH_OBSERVATION.json','change':'Before dispatch the native author removed five extra terminal LFs in code blocks; statement and executable program content unchanged','difference_operations':ops,'source_and_replay_binding':rows,'earlier_content_check_qualification':'ROOT_E_SUBMISSION_CONTENT_CHECK.json was made from the prepared-v0 proof using text-mode newline normalization. Its proof_sha256 is the normalized prepared text hash, not the actual dispatched proof hash. This additive record binds the actual raw UTF8 input. No return is attached to prepared-v0.'}
(D/'ROOT_E_ACTUAL_SUBMISSION_BINDING.json').write_text(json.dumps(rec,indent=2),encoding='utf-8')
md='# Root pre-dispatch input materialization correction\n\nNative req3 prepared-v0 was snapshotted at11:46:53Z. Before the actual dispatch at11:47:54Z, the author preserved that version and removed exactly five extraneous terminal LFs in the Python code blocks. The statement and all executable content stayed unchanged. Root’s capture guard rejected associating the early snapshot with this later request. The old snapshot was preserved under prepared_inputs/req3_pre_dispatch_001; the actual version was separately frozen and bound to the real third tool start.\n\nOnly req3.json in request_snapshots/req3 is the dispatched third input. The prepared-v0 is neither a call nor a rejection. ROOT_E_ACTUAL_SUBMISSION_BINDING.json supplies raw UTF8 proof and source hashes, and explicitly qualifies the earlier text-normalized content-check hash. The operator replay uses the same program bytes with one extra terminal LF; its actual executed files and receipts remain unchanged.\n'
(D/'ROOT_PRE_DISPATCH_INPUT_CHANGE.md').write_text(md,encoding='utf-8')
print(json.dumps(rec,indent=2))

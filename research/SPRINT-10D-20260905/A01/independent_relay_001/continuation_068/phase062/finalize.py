from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
p=Path(__file__).resolve().parent
sha=lambda b:hashlib.sha256(b).hexdigest()
now=datetime.now(timezone.utc).isoformat()
checks=[]
for i in (1,2):
    suffix='' if i==1 else '_REQ2'
    s=(p/f'SUBMITTED_STATEMENT{suffix}.md').read_bytes()
    proof=(p/f'SUBMITTED_PROOF{suffix}.md').read_bytes()
    req=json.loads((p/f'req{i}.json').read_text(encoding='utf-8'))
    w=json.loads((p/f'resp{i}_wrapper.json').read_text(encoding='utf-8'))
    text=(p/f'resp{i}_text.exact.txt').read_bytes()
    r=json.loads(text.decode('utf-8'))
    assert req['statement'].encode('utf-8')==s and req['proof'].encode('utf-8')==proof
    assert r==w['structuredContent']==json.loads((p/f'resp{i}_structured.json').read_text(encoding='utf-8'))
    assert w['content'][0]['text'].encode('utf-8')==text
    assert r['statement'].encode('utf-8')==s
    assert r['verdict']=='correct' and not r['verification_report']['critical_errors'] and not r['verification_report']['gaps']
    binding=json.loads((p/f'RESPONSE_BINDING_REQ{i}.json').read_text(encoding='utf-8'))
    assert binding['statement_sha256']==sha(s) and binding['proof_sha256']==sha(proof)
    checks.append({'request':i,'exact_input_return_bindings':True,'statement_bytes':len(s),'statement_sha256':sha(s),'statement_CRLF_count':s.count(b'\r\n'),'statement_LF_count':s.count(b'\n'),'proof_bytes':len(proof),'proof_sha256':sha(proof),'proof_CRLF_count':proof.count(b'\r\n'),'proof_LF_count':proof.count(b'\n'),'verdict':'correct','critical_errors':0,'gaps':0})
d=p.parent/'phase_061'/'continuation_003'
ds=(d/'SUBMITTED_STATEMENT_REQ2.md').read_bytes();dp=(d/'SUBMITTED_PROOF_REQ2.md').read_bytes()
assert sha(ds)=='fd021720faf12c0c26214612b63a41f56b5359bd0822c63b0eadd50ffa5facec'
assert sha(dp)=='4a1fd659ece98c32cb5bcb7fe655b7c6baa1f94b0322081b5f6c99f10b9bb820'
for name in ('SUBMITTED_PROOF.md','SUBMITTED_PROOF_REQ2.md'):
    b=(p/name).read_bytes();assert ds in b and b.endswith(dp)
progress=json.loads((p/'PROGRESS.json').read_text(encoding='utf-8'))
progress.update(utc=now,stage_status='saved_researched_checkpoint',question='General self-consistent stationary semistability outside exact tests remains open',first_open_arrow='Realize or exclude a genuine nonzero stationary geometry satisfying the full Hessian condition; no free-dual or auxiliary-field substitution',in_flight_verification=None,in_flight_helpers=[],new_stage_verifier_requests=2,completed_stage_verifier_requests=2,mathematical_rejections_this_stage=0,service_failures_this_stage=0,original_status='UNRESOLVED',final_verdict='CHECKPOINT',stop_reason='Researched P boundary after actual dependent tests; not a quota, service or deadline blockage',next_decision='Test actual whole-B TP and whole-C stationarity for two-physical-response adjoint with fixed E/Q; no finite projected substitute',auto_redispatch_scheduled=False)
(p/'PROGRESS.json').write_text(json.dumps(progress,indent=2)+'\n',encoding='utf-8')
inputfile=Path('data/c018_original/C018_NATIVE_LEAD_001.md')
report={'utc':now,'checks':checks,'old_dependency_hashes_unchanged':True,'complete_old_bytes_in_both_requests':True,'original_input_sha256':sha(inputfile.read_bytes()),'pending_requests':0,'new_stage_request_count':2,'new_helpers':0,'mathematical_replay_performed':False,'purpose':'Final input/return/source binding, not a repeat mathematical certificate or theorem proof','limitations':'No private service transcript or HTTP-wire proof echo exposed; complete actual native wrapper/text/structured outputs preserved.'}
(p/'FINAL_BINDING_CHECK.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
files=sorted(f for f in p.rglob('*') if f.is_file() and f.name!='CHECKSUMS.sha256')
manifest=''.join(f'{sha(f.read_bytes())}  {f.relative_to(p).as_posix()}\n' for f in files)
(p/'CHECKSUMS.sha256').write_text(manifest,encoding='utf-8',newline='\n')
print(json.dumps({'utc':now,'verified_requests':len(checks),'pending':0,'manifest_entries':len(files),'files_including_manifest':len(files)+1,'manifest_sha256':sha(manifest.encode('utf-8')),'old_dependency_unchanged':True},ensure_ascii=True))

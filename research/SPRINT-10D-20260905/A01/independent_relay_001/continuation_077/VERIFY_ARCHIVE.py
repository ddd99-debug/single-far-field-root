"""Read-only exact archived input/return/dependency binding; not mathematical verification."""
from pathlib import Path
import hashlib,json
A=Path(__file__).resolve().parent; P=A/'phase071'
sha=lambda b:hashlib.sha256(b).hexdigest()
load=lambda p:json.loads(p.read_bytes())
manifest=A/'CHECKSUMS.sha256'
checked=0
for line in manifest.read_text(encoding='utf-8').splitlines():
    h,n=line.split('  ',1); f=(A/n).resolve()
    assert f.is_relative_to(A.resolve()) and sha(f.read_bytes())==h,n
    checked+=1
source=load(A/'SOURCE_MANIFEST.json')
for row in source['copies']:
    raw=(A/row['archive']).read_bytes()
    assert len(raw)==row['bytes'] and sha(raw)==row['sha256'],row['archive']
bindings=load(A/'ROOT_ARCHIVE_BINDING.json')['bindings']
for b in bindings:
    req=load(P/b['native_request']); snap=A/'root_checks'/b['snapshot']
    assert (P/b['native_request']).read_bytes()==(snap/'request.json').read_bytes()
    for key,name in [('statement','SUBMITTED_STATEMENT.md'),('proof','SUBMITTED_PROOF.md')]:
        raw=req[key].encode()
        assert raw==(snap/name).read_bytes()
        assert sha(raw)==b[key+'_sha256'] and len(raw)==b[key+'_bytes']
    ret=load(P/b['actual_return'])
    assert (P/b['actual_return']).read_bytes()==(snap/'ACTUAL_RETURN.json').read_bytes()
    assert sha((P/b['actual_return']).read_bytes())==b['actual_return_sha256']
    assert ret['statement']==req['statement'] and ret['verdict']==b['verdict']
    i=b['native_request'].removeprefix('req').removesuffix('.json')
    wrapper=load(P/f'resp{i}_exposed_wrapper.json')
    blocks=[v['text'] for v in wrapper['content'] if v.get('type')=='text']
    assert len(blocks)==1 and json.loads(blocks[0])==ret==wrapper['structuredContent']
    assert blocks[0].encode()==(snap/'WRAPPER_TEXTBLOCK0_EXACT.txt').read_bytes()
    native_path=P/f'resp{i}_text_0.txt'
    if not native_path.exists(): native_path=P/f'resp{i}_text_0_exact.txt'
    native_text=native_path.read_bytes()
    assert native_text in (blocks[0].encode(),blocks[0].encode()+b'\n')
    exact_text=P/f'resp{i}_text_0_exact.txt'
    if exact_text.exists(): assert exact_text.read_bytes()==blocks[0].encode()
    assert not wrapper.get('isError',False)
    dispatch=load(snap/'DISPATCH_OBSERVATION.json')
    assert dispatch['request_sha256']==sha((P/b['native_request']).read_bytes())
    assert dispatch['proof_sha256']==sha(req['proof'].encode())
    assert dispatch['statement_sha256']==sha(req['statement'].encode())
p1=(P/'SUBMITTED_PROOF.md').read_bytes()
for dep in ['C033.md','CIRCULAR_ALGEBRA_EXACT.md']:
    raw=(P/'dependencies'/dep).read_bytes()
    assert raw.strip() in p1,dep
assert (P/'P_CORE.md').read_bytes().strip() in p1
receipt=load(A/'EXECUTION_RECEIPT.json')
status=receipt['final_native_request_status']; rs=status.get('requests',status)
assert rs['pending']==0 and rs['dispatched']==rs['completed']==len(bindings)
assert receipt['native_fresh_requests_this_stage']==len(bindings)
assert all(t['exit_code']==0 for t in receipt['native_executions'])
assert status['helpers']=={'dispatched':1,'completed':1,'pending':0}
assert receipt['new_helpers']==1 and len(bindings)==1
assert bindings[0]['verdict']=='correct'
assert not ret['verification_report']['critical_errors'] and not ret['verification_report']['gaps']
print(json.dumps({'checksum_files':checked,'source_copies':len(source['copies']),'actual_requests_bound':len(bindings),'full_C033_and_exact_circular_algebra_embedded':True,'F040_used':False,'proof_echo_or_private_verifier_transcript_claimed':False,'original':'UNRESOLVED'},indent=2))

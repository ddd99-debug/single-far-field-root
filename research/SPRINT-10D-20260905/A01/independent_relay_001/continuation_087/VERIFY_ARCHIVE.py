from pathlib import Path
import json, hashlib
R=Path(__file__).resolve().parent
count=0
for line in (R/'CHECKSUMS.sha256').read_text(encoding='utf-8').splitlines():
    digest,rel=line.split('  ',1)
    path=(R/rel).resolve()
    assert path.is_relative_to(R) and path.is_file(),rel
    assert hashlib.sha256(path.read_bytes()).hexdigest()==digest,rel
    count+=1
for i in range(1,5):
    P=R/'phase081'; Q=R/f'root_checks/request_snapshots/req{i}'
    req=json.loads((P/f'req{i}.json').read_bytes())
    ret=json.loads((P/f'resp{i}_structured.json').read_bytes())
    assert req['statement']==ret['statement']
    assert req['statement'].encode()==(P/f'SUBMITTED_STATEMENT_REQ{i}.md').read_bytes()==(Q/'SUBMITTED_STATEMENT.md').read_bytes()
    assert req['proof'].encode()==(P/f'SUBMITTED_PROOF_REQ{i}.md').read_bytes()==(Q/'SUBMITTED_PROOF.md').read_bytes()
    assert (P/f'req{i}.json').read_bytes()==(Q/'request.json').read_bytes()
    assert (P/f'resp{i}_structured.json').read_bytes()==(Q/'ACTUAL_RETURN.json').read_bytes()
    wrapper=json.loads((P/f'resp{i}_wrapper.json').read_bytes())
    blocks=[x['text'] for x in wrapper['content'] if x.get('type')=='text']
    assert len(blocks)==1 and json.loads(blocks[0])==ret
    assert blocks[0].encode()==(P/f'resp{i}_exposed_text.txt').read_bytes()
    assert ret['verdict']=='correct'
print(json.dumps({'checksummed_files':count,'exact_request_return_bindings':4,'mathematical_proof_checker':False,'original':'UNRESOLVED'}))

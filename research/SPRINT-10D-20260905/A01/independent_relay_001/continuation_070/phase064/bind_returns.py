from pathlib import Path
import json,hashlib,datetime,sys
P=Path(__file__).resolve().parent
sha=lambda b:hashlib.sha256(b).hexdigest()
for a in sys.argv[1:]:
    n=int(a)
    request=json.loads((P/f'request{n}_actual.json').read_text(encoding='utf8'))
    wrapper=json.loads((P/f'resp{n}_wrapper.json').read_text(encoding='utf8'))
    blocks=[x['text'] for x in wrapper.get('content',[]) if x.get('type')=='text']
    for i,t in enumerate(blocks):
        q=P/f'resp{n}_textblock{i}_exact.txt'
        assert not q.exists(),str(q)
        q.write_bytes(t.encode('utf8'))
    joined='\n'.join(blocks)
    obj=wrapper.get('structuredContent')
    if obj is None:obj=json.loads(joined)
    exported=json.loads((P/f'resp{n}_structured.json').read_text(encoding='utf8'))
    assert obj==exported,'structured representation differs'
    assert obj['statement']==request['statement'],'returned statement mismatch'
    sb=(P/f'SUBMITTED_STATEMENT_REQ{n}.md').read_bytes()
    pb=(P/f'SUBMITTED_PROOF_REQ{n}.md').read_bytes()
    assert sb.decode('utf8')==request['statement']
    assert pb.decode('utf8')==request['proof']
    report=obj['verification_report']
    b={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'stage_request':n,'request_statement_exact':True,'request_proof_exact':True,'returned_statement_exact':True,'wrapper_structured_export_equal':True,'text_blocks':len(blocks),'text_block_lengths_utf8':[len(t.encode('utf8')) for t in blocks],'patch_text_representation':'respN_text.patch.txt is patch materialization; exact tool text blocks now saved separately without injected final newline','statement_sha256':sha(sb),'proof_sha256':sha(pb),'wrapper_file_sha256':sha((P/f'resp{n}_wrapper.json').read_bytes()),'verdict':obj['verdict'],'critical_errors':report.get('critical_errors',[]),'gaps':report.get('gaps',[]),'tool_is_error':wrapper.get('isError',False),'provenance':'actual native tool result serialization; not raw HTTP bytes; no private transcript access'}
    (P/f'RETURN_BINDING_REQ{n}.json').write_bytes(json.dumps(b,ensure_ascii=False,indent=2).encode('utf8'))
    print(json.dumps(b,ensure_ascii=False))

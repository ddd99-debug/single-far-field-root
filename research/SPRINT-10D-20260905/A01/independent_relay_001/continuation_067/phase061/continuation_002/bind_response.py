from pathlib import Path
import json,hashlib,sys,datetime

B=Path(__file__).resolve().parent
n=int(sys.argv[1]); suf='' if n==1 else '_2'
wrapper=json.loads((B/f'resp{n}_exposed_wrapper.json').read_bytes())
texts=[b['text'] for b in wrapper.get('content',[]) if b.get('type')=='text']
if len(texts)!=1: raise RuntimeError(f'Expected one exposed text block, got {len(texts)}')
txt=texts[0]; obj=json.loads(txt)
(B/f'resp{n}_exposed_text.txt').write_bytes(txt.encode('utf-8'))
(B/f'resp{n}_structured.json').write_bytes(json.dumps(obj,ensure_ascii=False,indent=2).encode('utf-8'))
if wrapper.get('structuredContent') is not None and wrapper['structuredContent']!=obj:
    raise RuntimeError('Actual structuredContent differs from parsed exposed text')
req=json.loads((B/f'req{n}.json').read_bytes())
assert req['statement'].encode('utf-8')==(B/f'SUBMITTED_STATEMENT{suf}.md').read_bytes()
assert req['proof'].encode('utf-8')==(B/f'SUBMITTED_PROOF{suf}.md').read_bytes()
report=obj.get('verification_report',{})
if obj.get('statement') is not None: assert obj['statement']==req['statement']
if obj.get('proof') is not None: assert obj['proof']==req['proof']
def h(p):
    v=p.read_bytes();return {'file':p.name,'bytes':len(v),'sha256':hashlib.sha256(v).hexdigest()}
binding={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'request':h(B/f'req{n}.json'),'submitted_statement':h(B/f'SUBMITTED_STATEMENT{suf}.md'),'submitted_proof':h(B/f'SUBMITTED_PROOF{suf}.md'),'exposed_wrapper':h(B/f'resp{n}_exposed_wrapper.json'),'exposed_text':h(B/f'resp{n}_exposed_text.txt'),'actual_returned_keys':list(obj),'statement_echo_exposed':'statement' in obj,'proof_echo_exposed':'proof' in obj,'text_structured_equal':wrapper.get('structuredContent',obj)==obj,'raw_http_claimed':False,'private_transcript_access_claimed':False,'verdict':obj.get('verdict'),'critical_errors':report.get('critical_errors'),'gaps':report.get('gaps')}
(B/f'RETURN_BINDING_{n}.json').write_bytes(json.dumps(binding,ensure_ascii=False,indent=2).encode('utf-8'))
(B/f'REPORT_{n}.md').write_bytes(('# Complete exposed fresh report\n\n'+json.dumps(report,ensure_ascii=False,indent=2)+'\n\n## Exact exposed repair hints\n\n'+str(obj.get('repair_hints',''))+'\n').encode('utf-8'))
print(json.dumps(binding,ensure_ascii=False))

"""Bind one actual completed native verifier item to exact mathematical archive bytes."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
A=Path(__file__).resolve().parents[1]
G=Path(json.loads((A/'BOUNDARY.json').read_bytes())['native_workspace'])
P=G/'results/c018_topology/T014';E=A/'runtime/native_execution_001'
def sha(b):return hashlib.sha256(b).hexdigest()
argsraw=(P/'verification01/ACTUAL_ARGUMENTS.json').read_bytes();args=json.loads(argsraw)
retpath=P/'verification01/ACTUAL_RETURN.json';retraw=retpath.read_bytes();archived=json.loads(retraw)
started={};completed={}
for line in (E/'native_events.jsonl').open(encoding='utf-8'):
    row=json.loads(line);ev=row['event'];pa=ev.get('params',{});it=pa.get('item',{})
    if it.get('type')=='mcpToolCall' and it.get('tool')=='verify_proof_service':
        target=started if ev.get('method')=='item/started' else completed if ev.get('method')=='item/completed' else None
        if target is not None:target[it['id']]=(row['observed_utc'],pa.get('threadId'),it)
assert len(started)==len(completed)==1 and set(started)==set(completed)
identifier=next(iter(started));sutc,sth,sit=started[identifier];eutc,eth,eit=completed[identifier]
actual=json.loads(sit['arguments']) if isinstance(sit['arguments'],str) else sit['arguments']
assert actual==args
assert sth==eth=='01a0fb2c-a632-7ac3-bb69-45d6ec7d9611'
assert eit['status']=='completed' and eit.get('error') is None
result=eit['result']
if isinstance(result,str):result=json.loads(result)
assert result['content']==archived['content']
assert result['structuredContent']==archived['structuredContent']
assert not archived.get('isError',False)
assert result.get('isError',False)==archived.get('isError',False)
structured=archived['structuredContent'];ct=json.loads(archived['content'][0]['text'])
assert ct==structured
assert structured['verdict']=='correct'
assert structured['verification_report']['critical_errors']==[]
assert structured['verification_report']['gaps']==[]
echo=structured['statement']
echo_exact=(echo==args['statement'])
echo_escape_equivalent=(echo==args['statement'].replace('\n','\\n'))
assert echo_exact or echo_escape_equivalent
binding={'schema':'c109-root-actual-service-binding-v1','observed_utc':datetime.now(timezone.utc).isoformat(),'actual_item_id':identifier,'actual_started_utc':sutc,'actual_returned_utc':eutc,'actual_threadId':sth,'actual_tool':sit['tool'],'actual_status':eit['status'],'actual_error':eit.get('error'),'actual_input_exact_packet_match':True,'actual_content_and_structuredContent_exact_archive_match':True,'actual_arguments_sha256':sha(argsraw),'statement_sha256':sha(args['statement'].encode()),'full_proof_argument_sha256':sha(args['proof'].encode()),'archived_return':'verification01/ACTUAL_RETURN.json','archived_return_bytes':len(retraw),'archived_return_sha256':sha(retraw),'returned_verdict':structured['verdict'],'critical_errors':[],'gaps':[],'returned_statement_bytes_equal':echo_exact,'returned_statement_newline_escape_equivalent':echo_escape_equivalent,'echo_scope_note':'Raw response kept unchanged; escaped newlines, if present, are reported rather than silently rewritten. Actual request bytes are independently bound.','scope':'Complete packet02 five-conclusion axisymmetric complex outgoing forward theorem only; no actual zero-control enlargement, real shape inverse or original CB/SC endpoint.','peer_first_reports':'Independent frozen before outcome exposure; addenda outcome-aware and explicitly disclosed.','canonical_promotion':False,'backend_identity':'UNKNOWN','hidden_upstream_queue':'UNKNOWN','event_stream':'LOCAL_ONLY; exact start/completion fields and mathematical return are bound.'}
dst=A/'runtime/ACTUAL_SERVICE_BINDING_001.json';assert not dst.exists();dst.write_text(json.dumps(binding,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps(binding,ensure_ascii=False,indent=2))

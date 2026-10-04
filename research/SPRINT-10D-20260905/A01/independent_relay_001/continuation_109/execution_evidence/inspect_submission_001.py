"""Read-only packet/input equality checks; no verdict, network, Goal or model request."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,difflib
A=Path(__file__).resolve().parents[1]
G=Path(json.loads((A/'BOUNDARY.json').read_bytes())['native_workspace'])
P=G/'results/c018_topology/T014'
E=A/'runtime/native_execution_001'
def sha(b):return hashlib.sha256(b).hexdigest()
records=[]
for rel in ('STATEMENT.md','PROOF.md','DEPENDENCIES.md','priors/C037_A.md'):
    x=(P/'packet01'/rel).read_bytes();y=(P/'packet02'/rel).read_bytes()
    if rel=='STATEMENT.md':
        assert y==x.replace(b'At any level c with positive width',b'At any level c in [a,b] with positive width',1)
        delta=''.join(difflib.unified_diff(x.decode().splitlines(True),y.decode().splitlines(True),fromfile='packet01/STATEMENT.md',tofile='packet02/STATEMENT.md'))
    else:assert x==y
    records.append({'path':rel,'packet01_bytes':len(x),'packet02_bytes':len(y),'packet01_sha256':sha(x),'packet02_sha256':sha(y),'unchanged':x==y})
argsraw=(P/'verification01/ACTUAL_ARGUMENTS.json').read_bytes()
args=json.loads(argsraw)
assert set(args)=={'statement','proof'}
assert args['statement']==(P/'packet02/STATEMENT.md').read_bytes().decode('utf-8')
assert args['statement']==(P/'verification01/STATEMENT.md').read_bytes().decode('utf-8')
assert args['proof']==(P/'verification01/FULL_PROOF_ARGUMENT.md').read_bytes().decode('utf-8')
assert (P/'packet02/PROOF.md').read_bytes().decode('utf-8') in args['proof']
assert (P/'packet02/DEPENDENCIES.md').read_bytes().decode('utf-8') in args['proof']
assert (P/'packet02/priors/C037_A.md').read_bytes().decode('utf-8') in args['proof']
calls=[]
for line in (E/'native_events.jsonl').open(encoding='utf-8'):
    row=json.loads(line);event=row['event'];params=event.get('params',{});item=params.get('item',{})
    if event.get('method')=='item/started' and item.get('type')=='mcpToolCall' and item.get('tool')=='verify_proof_service':
        raw=item['arguments'];actual=json.loads(raw) if isinstance(raw,str) else raw
        assert actual==args
        calls.append({'actual_item_id':item['id'],'actual_start_utc':row['observed_utc'],'threadId':params.get('threadId'),'tool':item['tool'],'exact_arguments_match':True})
assert len(calls)==1
report={'schema':'c109-root-submission-input-check-v1','observed_utc':datetime.now(timezone.utc).isoformat(),'packet_comparison':records,'actual_arguments_sha256':sha(argsraw),'statement_sha256':sha(args['statement'].encode()),'full_proof_argument_sha256':sha(args['proof'].encode()),'actual_native_call':calls[0],'actual_return_checked':False,'verdict':'PENDING_NOT_INFERRED','scope':'packet02 whole five-conclusion forward theorem, not new state or CB/SC','byte_change':'Only nine bytes in conclusion 4; proof, dependency scope and complete prior unchanged.'}
dst=A/'runtime/ROOT_SUBMISSION_INPUT_CHECK_001.json';assert not dst.exists();dst.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
diff=A/'runtime/PACKET02_EXACT_DIFF.diff';assert not diff.exists();diff.write_text(delta,encoding='utf-8',newline='\n')
print(json.dumps(report,ensure_ascii=False,indent=2))

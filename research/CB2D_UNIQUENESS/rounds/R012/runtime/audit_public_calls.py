"""Inventory this round's public native tool-call envelopes, never reasoning items."""
from pathlib import Path
import json,sys,hashlib,datetime
ROOT=Path(__file__).resolve().parents[1]
stage=sys.argv[1];out=ROOT/'runtime/dispatches'/stage
dispatch=json.loads((out/'DISPATCH.json').read_text(encoding='utf-8'))
obs=json.loads((out/'PUBLIC_OBSERVATION.json').read_text(encoding='utf-8'))
start=dispatch['at_utc'];endfile=out/'COMPLETION.json' if (out/'COMPLETION.json').exists() else out/'INTERRUPTION.json';end=json.loads(endfile.read_text(encoding='utf-8'))['at_utc']
calls=[];outputs={}
for tid in obs['thread_ids']:
 for f in Path(r'C:\Users\dell\.codex\sessions').rglob('*'+tid+'.jsonl'):
  for n,line in enumerate(f.open('rb'),1):
   try:e=json.loads(line)
   except ValueError:continue
   stamp=e.get('timestamp','')
   if stamp<start[:19] or stamp>end or e.get('type')!='response_item':continue
   p=e.get('payload',{});kind=p.get('type')
   if kind in {'function_call','custom_tool_call'}:
    arg=p.get('arguments',p.get('input',''));arg=arg if isinstance(arg,str) else json.dumps(arg,ensure_ascii=False)
    calls.append({'source_file':str(f),'line':n,'at_utc':stamp,'call_id':p.get('call_id'),'name':p.get('name'),'arguments_sha256':hashlib.sha256(arg.encode()).hexdigest(),'bigint_or_check_reference':any(x in arg for x in ['BigInt','runAlgebraChecks','EXACT_POLYNOMIAL_CHECK_PASS']),'arguments':arg})
   elif kind in {'function_call_output','custom_tool_call_output'}:
    result=p.get('output','');result=result if isinstance(result,str) else json.dumps(result,ensure_ascii=False)
    outputs[p.get('call_id')]={'source_file':str(f),'line':n,'at_utc':stamp,'output_sha256':hashlib.sha256(result.encode()).hexdigest(),'output':result}
packet={'recorded_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'stage':stage,'scope':'Actual public tool calls and tool outputs in this bounded R012 native stage only; no reasoning messages','stage_end_evidence':endfile.name,'calls':calls,'outputs':outputs}
dest=out/'PUBLIC_TOOL_CALLS_AUDIT.json'
with dest.open('x',encoding='utf-8') as f:json.dump(packet,f,ensure_ascii=False,indent=2);f.write('\n')
print(json.dumps({'stage':stage,'calls':len(calls),'names':sorted(set(x['name'] for x in calls)),'matching_checks':[{'name':x['name'],'call_id':x['call_id'],'output':outputs.get(x['call_id'],{}).get('output','')[:700]} for x in calls if x['bigint_or_check_reference']]},ensure_ascii=True))

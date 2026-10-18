from pathlib import Path
import json,hashlib,datetime,sys
ROOT=Path(__file__).resolve().parents[1];R=ROOT/'runtime';role=sys.argv[1]
obs=json.loads((R/role/'PUBLIC_OBSERVATION.json').read_text(encoding='utf-8'))
prompt=Path(json.loads((R/role/'PROMPT_MANIFEST.json').read_text(encoding='utf-8'))['file']);prepared=prompt.read_bytes();first=prepared.decode().splitlines()[0]
hits=[]
for identity in obs['thread_ids']:
 for p in Path(r'C:\Users\dell\.codex\sessions').rglob('*'+identity+'.jsonl'):
  with p.open('rb') as f:
   for line_no,raw in enumerate(f,1):
    try:e=json.loads(raw)
    except ValueError:continue
    q=e.get('payload',{})
    if e.get('type')!='response_item' or q.get('type')!='message' or q.get('role')!='user' or e.get('timestamp','')<'2026-10-18T13:19':continue
    txt=''.join(x.get('text','') for x in q.get('content',[]) if x.get('type') in ['input_text','text'])
    if txt.startswith(first):hits.append({'source_file':str(p),'line':line_no,'at_utc':e.get('timestamp'),'text':txt})
report={'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'role':role,'prepared_sha256':hashlib.sha256(prepared).hexdigest(),'matching_public_records':len(hits),'protected_payloads_decrypted':False}
if hits:
 hit=hits[0];actual=hit.pop('text').encode('utf-8');dest=R/role/'ACTUAL_VISIBLE_PROMPT.md';dest.write_bytes(actual)
 report.update(actual_source=hit,actual_sha256=hashlib.sha256(actual).hexdigest(),exact_bytes_equal=actual==prepared,terminal_whitespace_only=actual.rstrip()==prepared.rstrip())
 if actual!=prepared:report['resolution']='Actual text saved separately; original prepared prompt retained. If non-whitespace content differs, dispatch must be corrected before relying on it.'
else:report['status']='ACTUAL_VISIBLE_PLAINTEXT_NOT_FOUND; stdin byte receipt remains; do not fabricate received text'
(R/role/'VISIBLE_DISPATCH_AUDIT.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print(json.dumps(report,ensure_ascii=True))

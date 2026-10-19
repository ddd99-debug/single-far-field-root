from pathlib import Path
import json,hashlib,datetime,sys
ROOT=Path(__file__).resolve().parents[1];tag=sys.argv[1];rows=[]
for earlier,later in [('MAIN_001','MAIN_002'),('MAIN_002','MAIN_003'),('C_001','C_002')]:
 a=ROOT/'results/frozen'/earlier;b=ROOT/'results/frozen'/later
 assert (b/'FROZEN_MANIFEST.json').exists(),later
 m=json.loads((a/'FROZEN_MANIFEST.json').read_text(encoding='utf-8'));bad=[]
 for x in m['files']:
  p=b/x['path']
  if not p.is_file() or hashlib.sha256(p.read_bytes()).hexdigest()!=x['sha256']:bad.append(x['path'])
 rows.append({'earlier':earlier,'later':later,'earlier_files':len(m['files']),'all_earlier_payload_bytes_preserved':not bad,'differences':bad})
out={'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'scope':'Frozen same-round earlier author payloads survive later stages unchanged; separate new files carry new arguments/status','pairs':rows,'all_preserved':all(r['all_earlier_payload_bytes_preserved'] for r in rows)}
with (ROOT/'delivery'/f'{tag}_EARLIER_STAGE_PRESERVATION.json').open('x',encoding='utf-8') as f:json.dump(out,f,ensure_ascii=False,indent=2);f.write('\n')
print(json.dumps({'pairs':len(rows),'all_preserved':out['all_preserved']}));assert out['all_preserved']

"""Read-only privacy/inventory snapshot; not final curation or mathematical acceptance."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib,json,sys
B=Path(__file__).resolve().parents[1]
N=B.parents[1]/'continuation_097/native/generation/results/c018_topology/T036'
sys.path.insert(0,str(B/'runtime/publication'))
from cb_exact_mechanism_01_contract import privacy_guard
class Guard:
 @staticmethod
 def need(ok,msg):
  if not ok: raise AssertionError(msg)
allowed={'.md','.json','.txt','.mmd','.py','.ps1','.js','.mjs','.cjs','.tex','.sha256','.diff','.csv'}
rows=[];errors=[]
for f in sorted(N.rglob('*')):
 if not f.is_file():continue
 raw=f.read_bytes()
 rr={'path':f.relative_to(N).as_posix(),'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest()}
 if f.suffix.lower() not in allowed:
  rr['disposition']='LOCAL_ONLY_EXTENSION_REQUIRES_EXPLICIT_EVIDENCE_PROJECTION_IF_NEEDED'
 else:
  try:
   raw.decode('utf-8');assert b'\0' not in raw
   privacy_guard(Guard,f,raw)
  except Exception as e:
   rr['disposition']='LOCAL_ONLY_PRIVACY_OR_ENCODING_REVIEW_REQUIRED'
   errors.append({'path':rr['path'],'error':str(e)})
  else:rr['disposition']='ELIGIBLE_TEXT_NOT_YET_CURATED'
 rows.append(rr)
frozen=N/'review_packet002/FROZEN_BINDING.json'
v=json.loads(frozen.read_bytes())
for r in v['files']:
 raw=(frozen.parent/r['packet_path']).read_bytes()
 assert len(raw)==r['bytes'] and hashlib.sha256(raw).hexdigest()==r['sha256']
out={'at':datetime.now(timezone.utc).isoformat(),'final_curation':False,'math_acceptance':False,'raw_hidden_items_exported':False,'rows':rows,'privacy_or_encoding_errors':errors,'review_packet002_bytes_unchanged':True}
dest=B/'runtime/ROOT_PRELIMINARY_INVENTORY_001.json';assert not dest.exists()
dest.write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps({'files':len(rows),'eligible':sum(x['disposition']=='ELIGIBLE_TEXT_NOT_YET_CURATED' for x in rows),'review_required_paths':[x['path'] for x in errors],'packet002_unchanged':True,'final_curated':False}))


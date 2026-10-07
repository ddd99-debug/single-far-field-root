from pathlib import Path
from datetime import datetime,timezone
import ast,hashlib,json
R=Path('G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001')
OLD=R/'continuation_124/CB_NEXT_02/runtime/publication'; H=R/'continuation_125/CB_NEXT_03/runtime/publication'
assert not H.exists(); H.mkdir()
changes=[('5efdebc2ad91c9ddda75912f0191c081dcde437f','1e7a67d9cca2abd19621d2a1ce2d02bed1f4ee36'),('continuation_124/CB_NEXT_02','continuation_125/CB_NEXT_03'),('cb_next_02','cb_next_03'),('cb-next-02','cb-next-03'),('CB-NEXT-02','CB-NEXT-03'),('CB_NEXT_02','CB_NEXT_03'),('topology_T029','topology_T030')]
rows=[]
for name,dest in [('cb_next_02_contract.py','cb_next_03_contract.py'),('publish_private_ref.py','publish_private_ref.py'),('curate_cb_next_02_v003.py','curate_cb_next_03.py'),('review_exact_whitespace.py','review_exact_whitespace.py')]:
 src=OLD/name; raw=src.read_bytes(); code=raw.decode('utf-8'); applied=[]
 for a,b in changes:
  count=code.count(a)
  if count:code=code.replace(a,b);applied.append({'before':a,'after':b,'occurrences':count})
 ast.parse(code); f=H/dest; assert not f.exists();f.write_text(code,encoding='utf-8',newline='\n')
 rows.append({'source':str(src),'source_sha256':hashlib.sha256(raw).hexdigest(),'adapted':dest,'adapted_sha256':hashlib.sha256(f.read_bytes()).hexdigest(),'changes':applied})
rec={'observed_utc':datetime.now(timezone.utc).isoformat(),'stage':'CB-NEXT-03','sources':rows,'latest_curation_privacy_exclusions_preserved':True,'existing_privacy_scope_C064_exclusions_original_author_guards_preserved':True,'new_goal_or_native_platform':False,'remote_writes':0,'root_approval_generated':False,'mathematical_verdict':False,'inherited_whitespace_exception':False}
(H/'PUBLICATION_ADAPTATION.json').write_text(json.dumps(rec,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps({'adapted_sources':len(rows),'new_remote_writes':0,'approval_generated':False,'parent':'1e7a67d9cca2abd19621d2a1ce2d02bed1f4ee36'}))
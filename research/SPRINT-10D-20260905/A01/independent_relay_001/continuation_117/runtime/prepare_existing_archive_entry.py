from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
A=Path(r'G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_117'); O=A.parent/'continuation_116'
rows=[]
for rel in ('runtime/check_preservation.py','runtime/publication/publish_stage.py','runtime/publication/c116_contract.py','runtime/publication/curate_stage.py'):
 src=O/rel; raw=src.read_bytes(); text=raw.decode('utf-8')
 if rel.endswith('publish_stage.py'):
  old_tail="<!-- A01-C115-T -->\\nC115: #89; CB/SC UNRESOLVED."
  assert old_tail in text
  text=text.replace(old_tail,'__C117_PREDECESSOR_COMPACT_POINTER__')
 text=text.replace('C116','C117').replace('c116','c117').replace('T021','T022').replace('continuation_116','continuation_117')
 text=text.replace('fe4bc894003a6c3c7102ec5088993f4a6d47f71a','2958c1110f73ee3bc1afc0edc7f8f4a035d5c5b6')
 if rel.endswith('publish_stage.py'):
  text=text.replace('__C117_PREDECESSOR_COMPACT_POINTER__',"<!-- A01-C116-T -->\\nC116: #89; CB/SC UNRESOLVED.")
  text=text.replace('stage116.index','stage117.index')
  text=text.replace('Archive C117 augmented family and terminal-control research','Archive C117 free-control response and normalized-family research')
 if rel.endswith('curate_stage.py'):
  text=text.replace("'STARTING.json','OLD_GOAL_BEFORE.json'","'STARTING.json','NATIVE_TURN_STARTED.json','NATIVE_TURN_COMPLETED.json','OLD_GOAL_BEFORE.json'")
 dst=A/rel.replace('c116_contract.py','c117_contract.py')
 assert not dst.exists(),str(dst)
 dst.parent.mkdir(parents=True,exist_ok=True)
 dst.write_text(text,encoding='utf-8',newline='\n')
 rows.append({'source':str(src),'source_sha256':hashlib.sha256(raw).hexdigest(),'destination':dst.relative_to(A).as_posix(),'sha256':hashlib.sha256(dst.read_bytes()).hexdigest(),'adaptation':'current stage, baseline, T022, predecessor pointer, commit-label and actual finite-turn receipt names only; no guard weakening or execution'})
f=A/'runtime/publication/ARCHIVE_ENTRY_ADAPTATION_C117.json'
assert not f.exists()
f.write_text(json.dumps({'observed_utc':datetime.now(timezone.utc).isoformat(),'rows':rows,'old_sources_changed':False,'runtime_entries_executed':False,'Goal_mutated':False,'no_remote_mutations':True,'no_index_or_ref_mutation':True},indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps({'adapted':len(rows),'publication_executed':False,'Goal_pause_executed':False}))


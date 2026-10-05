from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
A=Path(__file__).resolve().parents[1]; O=A.parent/'continuation_115'
rows=[]
for rel in ('runtime/check_preservation.py','runtime/pause_completed_native_stage.py','runtime/publication/publish_stage.py','runtime/publication/c115_contract.py','runtime/publication/curate_stage.py'):
 src=O/rel; raw=src.read_bytes(); text=raw.decode('utf-8')
 text=text.replace('C115','C116').replace('c115','c116').replace('T020','T021').replace('continuation_115','continuation_116')
 text=text.replace('e5fbfc54d6a66694e0f57aaeb339d237bde73918','fe4bc894003a6c3c7102ec5088993f4a6d47f71a')
 if rel.endswith('publish_stage.py'):
  text=text.replace("<!-- A01-C114-T -->\\nC114: #89; CB/SC UNRESOLVED.","<!-- A01-C115-T -->\\nC115: #89; CB/SC UNRESOLVED.")
  text=text.replace('Archive C116 complete nonlinear return and finite-step research','Archive C116 augmented family and terminal-control research')
  text=text.replace("op/'stage114.index'","op/'stage116.index'")
 dst=A/rel.replace('c115_contract.py','c116_contract.py')
 assert not dst.exists(),str(dst);dst.parent.mkdir(parents=True,exist_ok=True)
 dst.write_text(text,encoding='utf-8')
 rows.append({'source':str(src),'source_sha256':hashlib.sha256(raw).hexdigest(),'destination':dst.relative_to(A).as_posix(),'sha256':hashlib.sha256(dst.read_bytes()).hexdigest(),'adaptation':'current stage, problem, baseline, predecessor pointer and commit-label substitutions only; no execution'})
(A/'runtime/publication/ARCHIVE_ENTRY_ADAPTATION_C116.json').write_text(json.dumps({'observed_utc':datetime.now(timezone.utc).isoformat(),'rows':rows,'old_sources_changed':False,'runtime_entries_executed':False,'Goal_mutated':False,'no_remote_mutations':True,'no_index_or_ref_mutation':True},indent=2)+'\n',encoding='utf-8')
print(json.dumps({'adapted':len(rows),'publication_executed':False,'Goal_pause_executed':False}))

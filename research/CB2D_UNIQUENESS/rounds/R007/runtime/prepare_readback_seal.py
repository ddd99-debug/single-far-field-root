"""Seal completed fixed-commit readback evidence; no research or model dispatch."""
from publication import *
tag='READBACK_SEAL'
pub=json.loads((D/'FINAL_DELIVERY_PUBLICATION.json').read_text(encoding='utf-8'))
back=json.loads((D/'FINAL_DELIVERY_REMOTE_READBACK.json').read_text(encoding='utf-8'))
assert back['all_equal'] and back['commit']==pub['commit']
assert git('rev-parse','HEAD').decode().strip()==pub['commit']
assert json.loads((R/'FINAL_GOAL_TOOL_RETURN.json').read_text(encoding='utf-8'))['goal']['status']=='paused'
scope=D/'READBACK_SEAL_SCOPE.json';assert not scope.exists()
put(scope,{'at_utc':now(),'kind':'Post-pause archive of actual fixed-commit readback receipts',
 'verified_delivery_commit':pub['commit'],'verified_changed_files':back['file_count'],
 'all_remote_bytes_equal':True,'goal_already_paused':True,'new_models_or_research':False,
 'mathematical_states':'M/N2/X2/CB2D remain UNPROVED; inherited C scope unchanged.',
 'self_reference_boundary':'This seal archives FINAL_DELIVERY receipts. The seal own actual publication/readback receipts are stored locally after its hash exists; no self-containing hash claim.'})
files=list(D.glob('FINAL_DELIVERY_*'))+[scope,R/'prepare_readback_seal.py']
for suffix in ['REQUEST.json','ADD_RETURN.json','COMMIT_RETURN.json','PUSH_REQUEST.json','PUSH_RETURN.json','PATHS.txt','SELECTION.json']:
 p=R/('FINAL_DELIVERY_'+suffix);assert p.exists();files.append(p)
put(R/f'{tag}_SELECTION.json',{'paths':sorted({p.relative_to(REPO).as_posix() for p in files if p.is_file()})})
print(json.dumps({'verified_delivery_commit':pub['commit'],'verified_files':back['file_count'],'seal_selection_files':len(files)}))

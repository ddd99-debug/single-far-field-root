from pathlib import Path
import subprocess, hashlib, json, datetime
root=Path(__file__).resolve().parents[1]
repo=root.parents[3]
base='43412bc6f74a28d98507c17b6289978d88bbb53f'
source='research/CB2D_UNIQUENESS/rounds/R002/results/lanes/I/INTERFACE_CHECK.md'
b=subprocess.check_output(['git','show',base+':'+source],cwd=repo)
assert (repo/source).read_bytes()==b
dst=root/'input/references/R002_INTERFACE_CHECK.md'
with dst.open('xb') as f:f.write(b)
entries=[
 ('results/frozen/MAIN_001/PERSONAL_DERIVATION_001.md','FULL current frozen proof read; source and finite scaling terms personally checked; not independent acceptance'),
 ('results/frozen/R_001/R001/PERSONAL_DERIVATION.md','FULL current frozen proof read; weak GL2 and actual time reversal and abstract two-dimensional model; not independent acceptance'),
 ('input/references/R002_INTERFACE_CHECK.md','FULL three-part historical proof read for duplicate/scope check; only outer analyticity is being reused at confluence'),
]
out={'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'reader':'coordinator/root','readings':[],'failures':[{'action':'freeze_stage.py generation MAIN_001','outcome':'argument validation AssertionError before frozen creation','correction':'correct supported role main used; successful immutable freeze receipt exists; no approval rejection'}]}
for rel,scope in entries:
 p=root/rel;c=p.read_bytes();out['readings'].append({'path':rel,'sha256':hashlib.sha256(c).hexdigest(),'bytes':len(c),'scope':scope})
out['historical_origin']={'commit':base,'path':source,'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b),'worktree_bytes_equal':True}
out['additional_targeted_duplicate_reads']=[
 {'path':'research/CB2D_UNIQUENESS/rounds/R013/results/frozen/MAIN_001/PERSONAL_DERIVATION_001.md','scope':'lines 221-420 as printed, abstract-model and limitation sections; not full paper'},
 {'path':'research/CB2D_UNIQUENESS/rounds/R013/results/frozen/C_001/THEOREM_INSTANTIATION_AND_CHALLENGE_001.md','scope':'lines 366-455 as printed, heat sandwich proposition and beginning of next proposition; not full paper'}]
with (root/'results/COORDINATOR_READ_LEDGER_002.json').open('x',encoding='utf-8') as f:json.dump(out,f,ensure_ascii=False,indent=2);f.write('\n')
print(json.dumps({'readings':len(entries),'reference_sha256':hashlib.sha256(b).hexdigest()}))

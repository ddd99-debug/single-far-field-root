from pathlib import Path
import hashlib, json, subprocess, datetime

repo=Path('G:/RH_A01_20260908_001/publication')
r=repo/'research/SPRINT-10D-20260905/A01/independent_relay_001'
b=r/'continuation_133/CB_DEGREE2_LAST_TRIAL_01'
old=r/'continuation_132/CB_COMPACT_FEASIBILITY_01/topology_T037'
dest=r/'continuation_097/native/generation/data/c018_topology/T038.refs/supplemental_old_family_binding_001'
dest.mkdir(parents=True,exist_ok=True)
base='9d314eaa2a617f41d75278fb2b4f30fbf5445e2f'
rows=[]
for rel in ['authors/A/PROOF.md','authors/A/STATEMENT.md','authors/A/DEPENDENCY_BINDING.json']:
    src=old/rel
    data=src.read_bytes()
    gitrel=src.relative_to(repo).as_posix()
    frozen=subprocess.run(['git','show',base+':'+gitrel],cwd=repo,capture_output=True,check=True).stdout
    if data!=frozen: raise RuntimeError('local old input differs from fixed baseline: '+rel)
    out=dest/rel
    out.parent.mkdir(parents=True,exist_ok=True)
    if out.exists() and out.read_bytes()!=data: raise RuntimeError('existing supplemental bytes differ')
    out.write_bytes(data)
    rows.append({'original_repository_path':gitrel,'fixed_commit':base,'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest(),'copied_path':str(out)})
record={'observed_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'purpose':'Additional historical binding review only; current frozen family and packet001 unchanged. Old author PROOF explicitly chooses n=ceil(A0/pi)+1, a=n*pi. This must be reconciled with current task instruction to reuse any previously fixed n. No new radius or construction is authorized.','files':rows}
(b/'runtime/SUPPLEMENTAL_OLD_FAMILY_BINDING_001.json').write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
(dest/'SOURCE_BINDING.json').write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps(record,ensure_ascii=False,indent=2))

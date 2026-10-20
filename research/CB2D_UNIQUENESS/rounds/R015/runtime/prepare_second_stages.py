from pathlib import Path
import json, shutil, hashlib, datetime, sys

ROOT=Path(__file__).resolve().parents[1]
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def now(): return datetime.datetime.now(datetime.timezone.utc).isoformat()
def copy_packet(src,dst):
    assert src.is_dir() and not dst.exists(),str(dst)
    shutil.copytree(src,dst)
    return [{'path':p.relative_to(dst).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p)} for p in sorted(dst.rglob('*')) if p.is_file()]

role=sys.argv[1]
assert role in {'generation','P','C','R'}
needed={'generation':['P_001','C_001','R_001'],'P':['R_001'],'C':[],'R':['C_001']}[role]
receipt=ROOT/'runtime'/f'SECOND_STAGE_DELIVERY_{role}.json'
assert not receipt.exists()
for stage in needed:
    assert (ROOT/'results/frozen'/stage/'FROZEN_MANIFEST.json').is_file(),stage
notes=ROOT/'results/COORDINATOR_001_PACKET'
notes.mkdir(exist_ok=True)
for name in ['COORDINATOR_MIRROR_GUARD_001.md','COORDINATOR_FORWARD_ERROR_002.md','COORDINATOR_GEOMETRY_GUARD_003.md']:
    if (notes/name).exists(): assert sha(ROOT/'results'/name)==sha(notes/name)
    else: shutil.copyfile(ROOT/'results'/name,notes/name)
if not (notes/'COORDINATOR_READ_ADDENDUM_002.json').exists():
    shutil.copyfile(ROOT/'runtime/COORDINATOR_READ_ADDENDUM_002.json',notes/'COORDINATOR_READ_ADDENDUM_002.json')
entries=[]
for stage in needed:
    dest=ROOT/'native'/role/'input/inbox'/stage
    files=copy_packet(ROOT/'results/frozen'/stage,dest)
    entries.append({'role':role,'packet':stage,'files':files,'author_only':True,'at_utc':now()})
if role in ['generation','C','R']:
    dest=ROOT/'native'/role/'input/inbox/COORDINATOR_001'
    entries.append({'role':role,'packet':'COORDINATOR_001','files':copy_packet(notes,dest),'author_only':True,'at_utc':now()})
manifest={'at_utc':now(),'entries':entries,'first_stage_independence':'No P/C draft exchanged before completion and frozen first reports. P receives only R001 in second stage; C receives no P draft.','review_order':'R002 instructed to independently reconstruct frozen C001 and save FIRST_REPORT_002 before coordinator notes/repairs.'}
receipt.write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
for stage in [{'generation':'MAIN_002','P':'P_002','C':'C_002','R':'R_002'}[role]]:
    p=ROOT/'input/prompts'/f'{stage}.md';assert p.is_file()
    entries_for_stage={'at_utc':now(),'stage':stage,'prompt_path':str(p),'sha256':sha(p),'bytes':p.stat().st_size,'status':'SAVED_BEFORE_DISPATCH'}
    (ROOT/'runtime'/f'{stage}_PREPARED.json').write_text(json.dumps(entries_for_stage,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'at_utc':now(),'role':role,'packets':len(entries),'stage':stage}))

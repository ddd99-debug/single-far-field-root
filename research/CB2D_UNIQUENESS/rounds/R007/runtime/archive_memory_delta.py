"""Archive native public memory additions without duplicating frozen history."""
from pathlib import Path
import hashlib,json,datetime,sys
ROOT=Path(__file__).resolve().parents[1];REPO=ROOT.parents[3]
base=REPO/'research/CB2D_UNIQUENESS/recovery/R006_REVIEW_RECOVERY_01/native/generation/memory/cb2d/CB2D-R001-20261016'
label=sys.argv[1];assert label.replace('_','').isalnum()
dest=ROOT/'results/native_memory_delta'/label;assert not dest.exists()
initial=json.loads((ROOT/'runtime/NATIVE_MEMORY_CONTINUITY.json').read_text(encoding='utf-8'))
expected={x['path']:x['sha256'] for x in initial['files']}
records=[]
for role in ['generation','A','B','C','R1','R2']:
    current=ROOT/'native'/role/'memory/cb2d/CB2D-R001-20261016'
    if not current.exists():continue
    for p in sorted(current.glob('*')):
        if not p.is_file():continue
        q=base/p.name;old=q.read_bytes() if q.exists() else b'';new=p.read_bytes()
        if p.name in expected:assert hashlib.sha256(old).hexdigest()==expected[p.name],('Historical memory changed',p.name)
        row={'role':role,'file':p.name,'base_bytes':len(old),'base_sha256':hashlib.sha256(old).hexdigest(),'current_bytes':len(new),'current_sha256':hashlib.sha256(new).hexdigest()}
        if new==old:row['mode']='UNCHANGED_NOT_DUPLICATED'
        else:
            if p.suffix=='.jsonl':
                assert new.startswith(old),('Nonappend JSONL change requires separate investigation',role,p.name)
                payload=new[len(old):];row['mode']='EXACT_APPENDED_BYTES'
                for line in payload.splitlines():json.loads(line)
            else:
                payload=new;row['mode']='CURRENT_METADATA_WITH_BASE_HASH'
                if p.suffix=='.json':json.loads(payload)
            target=dest/role/p.name;target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(payload)
            row['archived_bytes']=len(payload);row['archived_sha256']=hashlib.sha256(payload).hexdigest()
        records.append(row)
    problem=ROOT/'native'/role/'data/cb2d/CB2D-R001-20261016.md'
    assert hashlib.sha256(problem.read_bytes()).hexdigest()=='6b867320266349f2107825a4e83cdd26d1d25988263598c7ec4fb47976f3f876'
dest.mkdir(parents=True,exist_ok=True)
(dest/'MANIFEST.json').write_text(json.dumps({'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'same_problem':'cb2d/CB2D-R001-20261016','historical_base':str(base),'native_memory_public_append_only':True,'no_hidden_model_reasoning_exported':True,'files':records},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'label':label,'files':len(records),'new_bytes':sum(x.get('archived_bytes',0) for x in records)}))

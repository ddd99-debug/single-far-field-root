from pathlib import Path
import hashlib,json
from datetime import datetime,timezone
B=Path(__file__).resolve().parent.parent
P=B.parents[1]/'continuation_097/native/generation/results/c018_topology/T033'
out=B/'runtime/ROOT_FINAL_SEAL_CHECK_001.json'
assert not out.exists()
sha=lambda b:hashlib.sha256(b).hexdigest()
ready=json.loads((P/'FINAL_READY.json').read_bytes())
checks=[]
for line in (P/'CHECKSUMS.sha256').read_text(encoding='utf-8-sig').splitlines():
    digest,name=line.split('  ',1)
    target=(P/name).resolve()
    assert target.is_relative_to(P.resolve())
    b=target.read_bytes()
    checks.append({'path':name,'bytes':len(b),'sha256':sha(b),'matches':sha(b)==digest})
assert len(checks)==ready['checksum_file_count'] and all(v['matches'] for v in checks)
for r in ready['hashes']:
    assert sha((P/r['path']).read_bytes())==r['sha256'],r['path']
old=json.loads((B/'runtime/PRIOR_FREEZE_START.json').read_bytes())
prior=[]
for r in old['files']:
    b=Path(r['path']).read_bytes()
    prior.append({'path':r['path'],'bytes':len(b),'sha256':sha(b),'matches':len(b)==r['bytes'] and sha(b)==r['sha256']})
assert all(v['matches'] for v in prior)
registry=json.loads((P/'ROLE_REGISTRY.json').read_bytes())
closings=[]
for r in registry['roles']:
    evidence=[]
    for name in r['close_receipts']:
        b=(P/name).read_bytes(); close=json.loads(b)
        assert 'completed' in close['previous_status'],name
        evidence.append({'path':name,'sha256':sha(b),'actual_previous_status':'completed'})
    assert evidence and r['completed_normal_close']
    closings.append({'role':r['role'],'id':r['agent_id'],'evidence':evidence})
assert len(closings)==20
result={'observed_utc':datetime.now(timezone.utc).isoformat(),'native_final_ready_sha256':sha((P/'FINAL_READY.json').read_bytes()),'native_file_count':len(checks),'all_native_seal_files_match':True,'native_files':checks,'protected_prior_file_count':len(prior),'all_protected_prior_files_unchanged':True,'prior_files':prior,'owned_children':closings,'all20_children_completed_then_normally_closed':True,'scope':'Exact integrity and lifecycle check, not mathematical validation; only the declared prior corpus/control was compared.'}
out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({k:v for k,v in result.items() if k not in {'native_files','prior_files','owned_children'}},ensure_ascii=False))

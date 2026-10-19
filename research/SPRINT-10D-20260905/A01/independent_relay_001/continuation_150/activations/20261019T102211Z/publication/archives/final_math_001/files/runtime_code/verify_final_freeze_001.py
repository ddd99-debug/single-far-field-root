"""Non-model byte/scope audit of the completed C150 mathematical delivery."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib,json,os
A=Path(__file__).resolve().parents[1]; O=A/'native/generation/results/c150'
sha=lambda b:hashlib.sha256(b).hexdigest()
required=['RESULT.md','PHYSICAL_ROOT_LIFT.md','SEED_ATLAS.md','HARTOGS_OR_ENDPOINT_OBSTRUCTION.md','CARRYING_CLASS_TRANSPORT.md','ACCEPTED_SCOPE_MAP.md','STATE_DELTA.json','DEPENDENCY_GRAPH.mmd','CHECKSUMS.sha256','INNER_DISK_MECHANISM_DECISION.md']
files=[]
for n in required:
    b=(O/n).read_bytes();assert b,n
    files.append({'path':n,'bytes':len(b),'sha256':sha(b)})
packets=[]
for i in range(1,8):
    p=O/f'review_{i:03d}'
    q=json.loads((p/'REQUEST.json').read_bytes())
    r=json.loads((p/'ACTUAL_RESPONSE.json').read_bytes())
    acc=json.loads((p/'ACCEPTANCE.json').read_bytes())
    binding=json.loads((p/'NATIVE_RETURN_BINDING.json').read_bytes())
    assert q['statement'].encode()==(p/'STATEMENT.md').read_bytes(),p
    assert q['proof'].encode()==(p/'PROOF.md').read_bytes(),p
    assert r==json.loads((p/'NATIVE_VERIFICATION.json').read_bytes())
    assert r['verdict']=='correct' and acc['native_return']=='correct'
    assert acc['accepted_scope']==q['claimed_scope']
    assert acc['excluded_scope']==q['excluded_scope']
    assert binding['request_sha256']==sha((p/'REQUEST.json').read_bytes())
    assert acc['actual_response_sha256']==sha((p/'ACTUAL_RESPONSE.json').read_bytes())
    assert binding['native_verification_sha256']==sha((p/'NATIVE_VERIFICATION.json').read_bytes())
    for line in (p/'CHECKSUMS.sha256').read_text().splitlines():
        h,n=line.split('  ',1);assert sha((p/n).read_bytes())==h,(p,n)
    packets.append({'review':p.name,'native_run_id':binding['native_run_id'],'statement_sha256':sha((p/'STATEMENT.md').read_bytes()),'proof_sha256':sha((p/'PROOF.md').read_bytes()),'actual_response_sha256':sha((p/'ACTUAL_RESPONSE.json').read_bytes()),'accepted_scope':acc['accepted_scope'],'excluded_scope':acc['excluded_scope']})
s=json.loads((O/'STATE_DELTA.json').read_bytes())
assert s['new_middle'] is False and s['new_carrying_interval'] is False
assert s['T_QN']=='UNRESOLVED' and s['general_CB']=='UNRESOLVED'
checked=0
for line in (O/'CHECKSUMS.sha256').read_text().splitlines():
    if not line.strip() or line.startswith('#'):continue
    h,n=line.split('  ',1);assert sha((A/'native/generation'/n).read_bytes())==h,n;checked+=1
report={'at':datetime.now(timezone.utc).isoformat(),'activation_id':'C150_20261019T102211Z','status':'PASS','audit_kind':'raw bytes, actual native return binding and declared scope consistency; no new mathematical verification','required_files':files,'accepted_packets':packets,'math_checksum_entries_checked':checked,'new_middle':False,'longer_complete_class_interval':False,'T_QN':'UNRESOLVED','general_CB':'UNRESOLVED','formalization':'NOT_RUN; no Lean claim','runtime_state':'separately recorded; not inferred from mathematical files'}
p=A/'runtime/FINAL_MATH_BINDING_AUDIT.json';assert not p.exists()
t=p.with_suffix('.json.tmp');t.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf8');os.replace(t,p)
print(json.dumps({'status':'PASS','accepted_packets':len(packets),'math_checksum_entries_checked':checked,'sha256':sha(p.read_bytes())}))

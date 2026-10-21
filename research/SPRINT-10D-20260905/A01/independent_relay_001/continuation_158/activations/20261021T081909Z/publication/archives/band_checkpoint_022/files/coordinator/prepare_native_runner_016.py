"""Prepare an owned native review wrapper. No review request is dispatched."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,ast
A=Path(__file__).resolve().parents[1]
old=A.parents[2]/'continuation_157/activations/20261021T031027Z/runtime/native_review_owned_001.py'
p=A/'runtime/native_review_owned_001.py'
assert not p.exists()
b=old.read_text(encoding='utf8')
b=b.replace('frozen C157 packet','frozen C158 packet').replace('c157_owned_guard','c158_owned_guard').replace("R/'goal_resource_guard_003.py'","R/'process_identity_016.py'").replace("K['run_id']","K['activation_id']")
needle="    binding=json.loads((P/'SUBMISSION_BINDING.json').read_bytes())"
extra="""    # Complete the check also for every numerical process, not merely model owners.
    hist=json.loads((A/'native/generation/results/c158/OWNED_COMPUTATIONS.json').read_bytes())['history']
    ended={(r['process']['pid'],r['process']['creation_time_100ns']) for r in hist if r['event']=='finished'}
    for r in hist:
        if r['event']!='started':continue
        x=r['process'];key=(x['pid'],x['creation_time_100ns'])
        assert guard.process_time(x['pid'])!=x['creation_time_100ns'],'C158 computation still alive.'
        assert key in ended,'C158 computation has no actual terminal record.'
"""
assert needle in b;b=b.replace(needle,extra+needle)
ast.parse(b);p.write_text(b,encoding='utf8')
rec=dict(at=datetime.now(timezone.utc).isoformat(),source=str(old),source_sha256=hashlib.sha256(old.read_bytes()).hexdigest(),new_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),model_requests=0,native_requests=0,changes=['C158 identity and own read-only creation-time helper','Additional complete owned numerical-process settlement gate'],status='PREPARED_NOT_DISPATCHED')
(A/'runtime/verifier_gate/RUNNER_ADAPTATION_016.json').write_text(json.dumps(rec,indent=2)+'\n',encoding='utf8')
print(json.dumps(rec))

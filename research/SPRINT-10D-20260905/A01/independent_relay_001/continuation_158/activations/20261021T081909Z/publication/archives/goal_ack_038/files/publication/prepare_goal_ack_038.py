"""Add the actual Goal completion acknowledgement after both earlier readbacks."""
from pathlib import Path
from datetime import datetime,timezone
import json,hashlib,importlib.util
def lp(p):
 s=str(Path(p).absolute());return Path(s if s.startswith('\\\\?\\') else '\\\\?\\'+s)
A=lp(Path(__file__).resolve().parents[1]);P=A/'publication';C=A/'coordinator';R=A/'runtime'
D=C/'goal_completion_001';last=json.loads((P/'LAST_PUBLICATION.json').read_bytes())
assert last['label']=='terminal_receipt_037'
state=json.loads((D/'FINAL_STATE.json').read_bytes());assert state['status']=='complete' and state['native_inflight']==0
rb=json.loads((D/'READBACK.json').read_bytes());assert rb['actual_return']['result']['goal']['status']=='complete'
client=json.loads((D/'CLIENT_EXIT.json').read_bytes());assert client['exit_code']==0
spec=importlib.util.spec_from_file_location('id038',R/'process_identity_016.py')
g=importlib.util.module_from_spec(spec);spec.loader.exec_module(g)
ci=json.loads((D/'CLIENT_IDENTITY.json').read_bytes());assert g.process_time(ci['pid'])!=ci['creation_time_100ns']
assert json.loads((R/'ROLE_REGISTRY.json').read_bytes())['native_verifications_inflight']==0
mapping=last['logical_mapping']
def url(logical):
 x=mapping[logical];return 'https://github.com/ddd99-debug/single-far-field-root/blob/'+x['commit']+'/'+x['path']
math=json.loads((P/'snapshots/mathematics_036/REMOTE_READBACK.json').read_bytes())
term=json.loads((P/'snapshots/terminal_receipt_037/REMOTE_READBACK.json').read_bytes())
assert math['all_new_paths_raw_equal'] and term['all_new_paths_raw_equal']
out=C/'FINAL_RESULT_044.md';assert not out.exists()
text=f"""# C158 final result and actual terminal state

A158 is complete at evidence grade CERTIFIED_NUMERIC under the explicit arithmetic premises. For K={{sum_j(x_j^4+x_j^2)<1}}, all0<rho<1, all0<k<=20 and all six signed coordinate unit directions, the coefficient-one original plane wave gives unequal complete complex far fields for rho K and K. All shell resonances and multiplicities remain included.

The new input is a continuous six-band physical certificate covering every previously unpaid parameter. Full spatial/frequency tails, actual source inclusion and arithmetic error are paid before the two-term Green estimate transfers the approximate field to the true response. The smallest conservative physical witness margin in the new certified region is0.3037559656. Both the original1122-cell ledger and a direct C155-plus-six-band cover close the entire target.

Actual independent native run20261021T103704Z_99a561aecdbb returned correct with no mathematical error or gap in the stated implication. The proof remains conditional on the explicit binary64/basic-sqrt/classical-dot and exact rational arithmetic premises; there is no hardware/compiler conformance proof or Lean claim. The verifier rebuilt six exact physical certificates and25 exact auxiliary/coverage objects and partially replayed28800 surface plus4608 observation nodes. The latter is not an all-node replay.

The theorem-search/memory/validator/writer connector refusals and local persistence fallback are preserved. No remote connector success is asserted. The native API actually returned the local nonauthor report, and root separately checked all575 frozen inputs and the actual stdin/saved-prompt normalization binding. Public raw-byte archive readbacks are separate from mathematical acceptance.

First unproved arrow inside A158 under its explicit premises: none identified. All-positive-frequency, arbitrary incident direction, arbitrary nested competitor/T_QN and general CB uniqueness remain unresolved. Xi is unchanged. No next research batch is launched.

## Fixed mathematical evidence

- [Exact statement]({url('math/STATEMENT_070.md')})
- [Complete proof]({url('math/PROOF_070.md')})
- [Accurate mathematical dependencies]({url('math/DEPENDENCIES_070.md')})
- [Immutable dependency-body links]({url('coordinator/DEPENDENCY_LINKS_040.md')})
- [Complete closed coverage]({url('math/COVERAGE_LEDGER_068.json')})
- [Actual independent verdict]({url('coordinator/accepted_math_001/native_actual/results/verification.json')})
- [Sequential review and limitations]({url('coordinator/accepted_math_001/native_actual/results/SEQUENTIAL_REVIEW.md')})
- [Root acceptance and byte binding]({url('coordinator/accepted_math_001/ACCEPTANCE.json')})

## Two-stage publication and actual state

Mathematics commit: {math['commit']}; all{len(math['files'])} new paths were read back as original bytes.
Independent terminal receipt commit: {term['commit']}; all{len(term['files'])} new paths were read back as original bytes.
The subsequent supported thread/goal/set call and independent get readback report C158 Goal01a15d91-84b5-7412-9695-2251e97f48f3 complete. See [actual Goal readback](goal_completion_001/READBACK.json).

All owned author/verifier/numerical identities are settled and native inflight is0. The nonmodel completion client also exited0 and its original identity is absent. Old C157 remains complete; the two protected old Goals remain paused as actually read at completion. No old Goal was mutated. Main, PR91, the original local branch/HEAD/index, C064, control/canonical and old frozen evidence were not changed.

This file and the completion acknowledgement are being appended after the two earlier readbacks; their own publication/readback will be reported from the actual later receipt. No future result is filled into an earlier frozen record.
"""
out.write_text(text,encoding='utf8')
final=dict(state,mathematics_commit=math['commit'],terminal_receipt_commit=term['commit'],
 completion_client_exit=client,completion_client_original_identity_absent=True,mathematics_raw_readback=True,terminal_receipt_raw_readback=True,
 final_ack_raw_readback='PENDING_ACTUAL_PUBLICATION',private_only=True)
(C/'FINAL_STATE_044.json').write_text(json.dumps(final,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
items={x['logical']:x for x in json.loads((P/'PUBLISH_SELECTION.json').read_bytes())['files']}
def add(p,n):items[n]=dict(source=p.relative_to(A).as_posix(),logical=n)
for p in D.iterdir():
 if p.is_file():add(p,p.relative_to(A).as_posix())
for n in ('FINAL_RESULT_044.md','FINAL_STATE_044.json'):add(C/n,'coordinator/'+n)
for n in ('PUBLISHED.json','REMOTE_READBACK.json'):
 add(P/'snapshots/terminal_receipt_037'/n,'publication/prior_terminal_receipt_037/'+n)
add(P/'prepare_goal_ack_038.py','publication/prepare_goal_ack_038.py')
sel=dict(at=datetime.now(timezone.utc).isoformat(),mathematical_status='COMPLETE A158 CERTIFIED_NUMERIC; actual nonauthor correct, mathematics and separate receipt raw readbacks complete; actual scoped Goal complete read back; owned processes settled/native0; final additive ack',verdict='COMPLETED_CERTIFIED_NUMERIC',files=list(items.values()))
(P/'PUBLISH_SELECTION.json').write_text(json.dumps(sel,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
print(json.dumps(dict(goal_status='complete',native_inflight=0,mathematics_commit=math['commit'],receipt_commit=term['commit'],logical_files=len(items))))

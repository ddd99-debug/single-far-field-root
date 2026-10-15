"""Preserve the exact reviewed packet and append final administrative evidence."""
from pathlib import Path
from datetime import datetime, timezone
import json, hashlib, shutil

A=Path(__file__).resolve().parents[1]
M=A/'native/generation/results/c139'
load=lambda p: json.loads(p.read_bytes())
sha=lambda b: hashlib.sha256(b).hexdigest()
accept=load(M/'ACCEPTANCE.json')
state=load(M/'FINAL_RUNTIME_STATE_INDEX.json')
assert accept['actual_native_verdict']=='correct'
assert state['old_goal_status']=='paused'
assert state['current_controller_process_exit']['exit_code']==0
for row in state['threads']:
    assert row['last_turns'][-1]['status']=='completed'
assert sha((M/'PROOF.md').read_bytes())=='638f8279486437a2c7a1700050591003079710d432254bb38424e93f65b8405a'
P=M/'execution_evidence'
P.mkdir(exist_ok=True)
for name in ['record_acceptance_001.py','final_readonly_state_001.py','finalize_public_evidence_001.py']:
    shutil.copyfile(A/'runtime'/name,P/name)

scope='''# C139 final accepted scope comparison

The immutable author files STATEMENT.md, SCOPE_DELTA.md and RESULT.md retain their original pre-review labels. The later actual native return is `correct`, bound in ACCEPTANCE.json and review_001/ACTUAL_RESPONSE.json. This file records that status without changing those frozen bytes.

| Item | C138 accepted T_sph | C139 independently reviewed B_all |
|---|---|---|
| Reference | Arbitrary sound-soft ball B_a(c) | Same |
| Competitor | Stated smooth CB class, c in D, closure(D) strictly inside ball | Every member of the same stated smooth CB class |
| Relative position | Strictly nested | No containment, overlap, contact or separation assumption |
| Center | In material | In material, fluid or on the wall |
| Physical data | Fixed k,d and coefficient-one plane; full complex far field | Unchanged |
| Conclusion | No strictly inner competitor with equal far field | Equal far field implies D=B_a(c) |
| New closure | Not in old acceptance | PROOF sections 3-6: punctured-domain comparison, actual normal-derivative density, meridian germ, full wall and material closure |
| Carrying predecessor | Full sphere response and positive-radius proof | Full texts supplied and independently rebuilt; no acceptance-label premise |

The proof retains all stated smooth CB admissibility conditions. The review's observation that some assumptions may be redundant is not used to expand this deliverable's scope. General two-nonspherical-obstacle N/X/CB uniqueness remains UNRESOLVED. No human peer review, world-first claim, or Lean/Horizon formalization is asserted.

The only future recommendation is the unproved nonspherical interface proposition in NEXT_DECISION.md. It has not been researched here and does not authorize C140.
'''
(M/'FINAL_SCOPE_DELTA.md').write_text(scope,encoding='utf8')
close={
 'at':datetime.now(timezone.utc).isoformat(), 'task':'C139',
 'T0_utc':'2026-10-15T09:11:30Z','hard_end_utc':'2026-10-15T10:41:30Z',
 'early_finish_reason':'B_all proof and bound native independent review completed',
 'native_author':'01a13edc-fe0c-7c92-be09-098f097ede06',
 'native_reviewer':'01a13eea-ad6e-7d93-9421-cedb80cb756a',
 'author_turn':'completed','review_turn':'completed',
 'native_controller_stopped_at':state['current_controller_process_exit']['at'],
 'native_controller_exit_code':0,'old_goal':'paused','old_goal_mutated':False,
 'provider_cancellation':'UNKNOWN; not inferred from turn completion',
 'actual_scope':'B_all only','evidence':'RETHLAS_VERIFIED; full exact packet; no formalization',
 'proof_sha256':sha((M/'PROOF.md').read_bytes()),
 'general_N':'UNRESOLVED','general_X':'UNRESOLVED','general_CB':'UNRESOLVED',
 'no_C140':True,'no_old_timer_recreation':True,'no_new_research_after_closeout':True,
 'remaining_operations':'Non-research publication and exact byte readback only'
}
(M/'FINAL_CLOSEOUT_STATE.json').write_text(json.dumps(close,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
print(json.dumps({'proof_unchanged':True,'old_goal':state['old_goal_status'],'author_and_verifier':'completed','controller_exit':0,'scope':'B_all only'}))

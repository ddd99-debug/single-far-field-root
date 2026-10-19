from publication import *
import re

tag='INTERRUPTION_CHECKPOINT_001'
files=[]
stages=['MAIN_002','A_002','R1_MU_REVIEW_001','R2_MU_REVIEW_001']
for stage in stages:
    files += [p for p in (ROOT/'results/frozen'/stage).rglob('*') if p.is_file()]
    out=R/'dispatches'/stage
    for name in ['PROMPT_MANIFEST.json','DISPATCH.json','PROCESS.json','COMPLETION.json','FINAL.md','FALLBACK_STOP.json','ACTUAL_VISIBLE_PROMPT.md','VISIBLE_DISPATCH_AUDIT.json','PUBLIC_OBSERVATION.json','PUBLIC_EXPORT_SCOPE.json','PUBLIC_EVENTS.jsonl','stderr.log']:
        p=out/name
        if p.is_file(): files.append(p)
for name in ['CROSS_THREAD_PUBLIC_EVIDENCE_001.json','CROSS_THREAD_CONTROL_CONFLICT_001.json','APP_GOAL_PAUSED_AFTER_EXTERNAL_CLOSE_001.json','EARLY_CLOSE_REQUEST.json','DEADLINE_GATE_READBACK.json','DEADLINE_GOAL_PAUSE_READBACK.json','DEADLINE_OWNED_STOP.json','WATCHDOG_FINISHED.json','R1_CAPACITY_INTERRUPTION_001.json','R1_RESUME_PREPARATION.json','prepare_r1_resume.py','prepare_interruption_archive_001.py']:
    p=R/name
    assert p.is_file(),p
    files.append(p)
files += [p for p in (R/'production_goal_rpc').glob('*') if p.is_file()]
files += [p for p in D.glob('FIRST_CHECKPOINT*') if p.is_file()]
files += [ROOT/'input/prompts/R1_MU_REVIEW_RESUME_002.md']
scope={
    'at_utc':now(), 'activation_id':'CB2D-R008-20261019T012024Z-5719b519',
    'status':'CROSS_THREAD_CONTROL_CONFLICT_AWAITING_USER_CLARIFICATION',
    'deadline_unchanged':'2026-10-19T07:20:24.343136Z',
    'goal_readback':'paused', 'dispatch_gate':'CLOSED',
    'MAIN_002':'native turn.completed and exit 0; author-only new finite-corner source-continuation propositions; no independent acceptance',
    'A_002':'external close interrupted native run; saved A003 draft and phase check only, final self-check/handoff incomplete',
    'R1_MU_REVIEW_001':'model capacity failure; no first report; prepared single same-model continuation was not dispatched',
    'R2_MU_REVIEW_001':'FIRST_REPORT_001, scope and binding genuinely frozen before external close; local run then interrupted with exit 1, no native turn.completed/final reply; report awaits original main adjudication',
    'R2_report_sha256':'464672829cf034fd94a79f8bd839808f4b84583d79036e65a0a21efa1f862029',
    'R2_scope':'exact MAIN001 v2 conditional original-mu lower bound and full-source sampling; not M/N2 or MAIN002/A003',
    'M':'UNPROVED','N2':'UNPROVED','X2':'UNPROVED','CB2D':'UNPROVED',
    'old_C':'R005 exact same-source/S/original-mu scoped finding unchanged',
    'next_round':False,'new_math_dispatch_after_close':False,
    'raw_private_cli_events_exported':False,
    'publication_is_not_acceptance':True
}
put(D/(tag+'_SCOPE.json'),scope);files.append(D/(tag+'_SCOPE.json'))
note='''# R008 interruption checkpoint

This is a preserved checkpoint, not completion of R008 or mathematical acceptance.

The original activation and 2026-10-19T07:20:24.343136Z cutoff remain unchanged. A separate C148 chat wrote the R008 early-close request; the R008 gate closed and the same Goal was actually paused. The current R008 chat has requested clarification before reopening any dispatch. All original stop receipts are retained.

- MAIN002 completed normally. Its new physical-source continuation / finite-corner sheet bounds remain AUTHOR_RESEARCH.
- A002 was interrupted. The complete saved A003 draft and phase-locking check are retained without inventing a final author handoff or self-check.
- R1 stopped on a model capacity error and returned no first report. Its prepared continuation was never dispatched.
- R2 genuinely froze its first report before interruption. That report independently reconstructs only the exact MAIN001 v2 conditional collar-to-original-mu lower bound and complete-source sampling; it awaits original-main adjudication. Its process did not complete normally, and no final native response is claimed.

M, general N2, X2, and original CB2D remain unproved. R005 C and the exact earlier audit scopes are unchanged. No whole-problem verifier request was made.
'''
p=D/(tag+'_INDEX.md');p.write_text(note,encoding='utf-8');files.append(p)
files=sorted(set(files));assert all(p.is_relative_to(ROOT) for p in files)
private=R/'dispatches'
assert all(not(p.name=='events.jsonl' and p.is_relative_to(private)) for p in files)
secret=re.compile(rb'(?:ghp_|github_pat_|sk-proj-)[A-Za-z0-9_-]{20,}')
assert not [str(p) for p in files if secret.search(p.read_bytes())]
put(R/(tag+'_SELECTION.json'),{'paths':[p.relative_to(REPO).as_posix() for p in files]})
print(json.dumps({'tag':tag,'files':len(files),'bytes':sum(p.stat().st_size for p in files)}))

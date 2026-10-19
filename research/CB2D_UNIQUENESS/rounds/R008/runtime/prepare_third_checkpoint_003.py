from publication import *
import re
tag='THIRD_CHECKPOINT_003'
files=[]
for stage in ['MAIN_003','C_CORNER_REVIEW_002','B_SINGULAR_002']:
    c=json.loads((R/'dispatches'/stage/'COMPLETION.json').read_text(encoding='utf-8'))
    assert c['exit_code']==0 and c['final_exists']
    files += [p for p in (ROOT/'results/frozen'/stage).rglob('*') if p.is_file()]
    out=R/'dispatches'/stage
    for name in ['PROMPT_MANIFEST.json','DISPATCH.json','PROCESS.json','COMPLETION.json','FINAL.md','ACTUAL_VISIBLE_PROMPT.md','VISIBLE_DISPATCH_AUDIT.json','PUBLIC_OBSERVATION.json','PUBLIC_EXPORT_SCOPE.json','PUBLIC_EVENTS.jsonl','stderr.log']:
        p=out/name
        if p.is_file():files.append(p)
    d=R/f'MAIN_INPUT_DELIVERY_{stage}.json'
    if d.is_file():files.append(d)
for stage in ['R1_FINITE_REVIEW_005','R2_PZERO_REVIEW_004','MAIN_004']:
    p=ROOT/'input/prompts'/f'{stage}.md'
    if not p.is_file():continue
    files.append(p)
    for name in ['PROMPT_MANIFEST.json','DISPATCH.json','PROCESS.json','ACTUAL_VISIBLE_PROMPT.md','VISIBLE_DISPATCH_AUDIT.json','PUBLIC_OBSERVATION.json','PUBLIC_EXPORT_SCOPE.json','PUBLIC_EVENTS.jsonl']:
        p=R/'dispatches'/stage/name
        if p.is_file():files.append(p)
files += [p for p in (ROOT/'results/coordinator').rglob('*') if p.is_file()]
for name in ['reconcile_second_readback_002.py','supplement_b_sources_002.py','SOURCE_SUPPLEMENT_B_002.json','prepare_finite_review_005.py','FINITE_REVIEW_PREPARATION_005.json','R1_FINITE_REVIEW_005_LAUNCH.json','prepare_pzero_review_004.py','PZERO_REVIEW_PREPARATION_004.json','R2_PZERO_REVIEW_004_LAUNCH.json','prepare_main_synthesis_004.py','MAIN_SYNTHESIS_PREPARATION_004.json','MAIN_004_LAUNCH.json','prepare_third_checkpoint_003.py']:
    p=R/name
    if p.is_file():files.append(p)
files += [p for p in D.glob('SECOND_CHECKPOINT_002*') if p.is_file()]
scope={'at_utc':now(),'activation_id':'CB2D-R008-20261019T012024Z-5719b519','T0_utc':'2026-10-19T01:20:24.343136Z','HARD_END_utc':'2026-10-19T07:20:24.343136Z','round_status':'ACTIVE_SAME_ORIGINAL_WINDOW','same_main':'01a142a8-a0ec-7a13-bc4a-d08725f2f8cf','same_goal':'01a142a2-c65a-7932-8fcb-cc05c5f7674b','A004':'Independent C reconstruction finds no gap for exact regular finite-corner high-sheet exclusion only; AUDIT_FINDING_ONLY','MAIN_003':'Author finite-base canonical-R bound candidate; separate R1 full-chain limited review dispatched','B002':'Author actual open-P-zero local continuation removing additional open-Delta-zero/phase premises; old derivative/Picard consequences distinguished; new limited R2 review','singular_residual':'Exact forcing and coefficient-one absorption obstruction; no general positive-original-mu exclusion','global_source_attacks':'Both full-source infinity growth and full-annulus cut calculation completed, neither pays missing original-mu tail or M','M':'UNPROVED','N2':'UNPROVED','X2':'UNPROVED','CB2D':'UNPROVED','old_C_scope':'unchanged','next_round_started':False,'whole_problem_verifier_called':False,'raw_private_cli_events_exported':False,'publication_is_not_mathematical_acceptance':True}
put(D/f'{tag}_SCOPE.json',scope);files.append(D/f'{tag}_SCOPE.json')
files=sorted(set(files));assert all(p.is_relative_to(ROOT) and p.is_file() for p in files)
assert not any(p.name=='events.jsonl' and p.is_relative_to(R/'dispatches') for p in files)
secret=re.compile(rb'(?:ghp_|github_pat_|sk-proj-)[A-Za-z0-9_-]{20,}')
assert not [str(p) for p in files if secret.search(p.read_bytes())]
put(R/f'{tag}_SELECTION.json',{'paths':[p.relative_to(REPO).as_posix() for p in files]})
print(json.dumps({'files':len(files),'bytes':sum(p.stat().st_size for p in files)}))

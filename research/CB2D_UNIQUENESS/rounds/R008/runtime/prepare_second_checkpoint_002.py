from publication import *
import re
tag='SECOND_CHECKPOINT_002'
files=[]
completed=['A_RESUME_003','R1_MU_REVIEW_RESUME_004','R2_AUDIT_CLOSE_003']
for stage in completed:
    c=json.loads((R/'dispatches'/stage/'COMPLETION.json').read_text(encoding='utf-8'))
    assert c['exit_code']==0 and c['final_exists']
    files += [p for p in (ROOT/'results/frozen'/stage).rglob('*') if p.is_file()]
    out=R/'dispatches'/stage
    for name in ['PROMPT_MANIFEST.json','DISPATCH.json','PROCESS.json','COMPLETION.json','FINAL.md','ACTUAL_VISIBLE_PROMPT.md','VISIBLE_DISPATCH_AUDIT.json','PUBLIC_OBSERVATION.json','PUBLIC_EXPORT_SCOPE.json','PUBLIC_EVENTS.jsonl','stderr.log']:
        p=out/name
        if p.is_file():files.append(p)
    files.append(R/f'MAIN_INPUT_DELIVERY_{stage}.json')
for stage in ['B_SINGULAR_002','C_CORNER_REVIEW_002']:
    files.append(ROOT/'input/prompts'/f'{stage}.md')
    for name in ['PROMPT_MANIFEST.json','DISPATCH.json','PROCESS.json','ACTUAL_VISIBLE_PROMPT.md','VISIBLE_DISPATCH_AUDIT.json','PUBLIC_OBSERVATION.json','PUBLIC_EXPORT_SCOPE.json','PUBLIC_EVENTS.jsonl']:
        p=R/'dispatches'/stage/name
        assert p.is_file(),p
        files.append(p)
files += [p for p in (ROOT/'results/coordinator').glob('*') if p.is_file()]
for name in ['prepare_corner_review_002.py','CORNER_REVIEW_PREPARATION_002.json','C_CORNER_REVIEW_LAUNCH_002.json','prepare_singular_second_002.py','SINGULAR_SECOND_PREPARATION_002.json','B_SINGULAR_LAUNCH_002.json','prepare_second_checkpoint_002.py']:
    files.append(R/name)
files += [p for p in D.glob('RESUMPTION_CONTROL_001*') if p.is_file()]
scope={'at_utc':now(),'activation_id':'CB2D-R008-20261019T012024Z-5719b519','T0_utc':'2026-10-19T01:20:24.343136Z','HARD_END_utc':'2026-10-19T07:20:24.343136Z','round_status':'ACTIVE_SAME_ORIGINAL_WINDOW','same_main':'01a142a8-a0ec-7a13-bc4a-d08725f2f8cf','same_goal':'01a142a2-c65a-7932-8fcb-cc05c5f7674b','A004':'Completed author revision, regular finite-corner high-sheet exclusion only; independent C review in progress','A004_sha256':'13d0096c735419e5056e6ef96465af4d8b8251b462ba6220c7e33a6ee70d1347','R1':'Normal completion after capacity interruption; exact MAIN001 v2 scoped AUDIT_FINDING_ONLY','R2':'Normal completion of administrative resumption; original first-report bytes preserved, correction of premature checksum delivery kept','both_reviews':'Only conditional actual-collar original-mu lower bound and complete-source pairing; not existence or M','MAIN_003':'In flight, new global source calculations and conditional finite-critical completion not independently accepted','B_SINGULAR_002':'New actual open-P=0 full-history matrix candidate under author derivation; not a zero-mass theorem','C_CORNER_REVIEW_002':'Independent exact A004 review in flight','M':'UNPROVED','N2':'UNPROVED','X2':'UNPROVED','CB2D':'UNPROVED','old_C_scope':'unchanged','next_round_started':False,'whole_problem_verifier_called':False,'raw_private_cli_events_exported':False,'publication_is_not_mathematical_acceptance':True}
put(D/f'{tag}_SCOPE.json',scope);files.append(D/f'{tag}_SCOPE.json')
files=sorted(set(files))
assert all(p.is_relative_to(ROOT) and p.is_file() for p in files)
assert not any(p.name=='events.jsonl' and p.is_relative_to(R/'dispatches') for p in files)
secret=re.compile(rb'(?:ghp_|github_pat_|sk-proj-)[A-Za-z0-9_-]{20,}')
assert not [str(p) for p in files if secret.search(p.read_bytes())]
put(R/f'{tag}_SELECTION.json',{'paths':[p.relative_to(REPO).as_posix() for p in files]})
print(json.dumps({'files':len(files),'bytes':sum(p.stat().st_size for p in files)}))

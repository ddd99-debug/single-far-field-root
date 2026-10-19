from publication import *
import re
tag='RESUMPTION_CONTROL_001';C=R/'resumption_001';files=[]
files += [ROOT/'input/RESUMPTION_AUTHORIZATION_001.md',R/'CROSS_CHAT_CORRECTION_DISPATCH_001.json']
files += list((ROOT/'input/prompts').glob('*RESUME_00*.md'))+[ROOT/'input/prompts/MAIN_003.md']+list((ROOT/'input/prompts').glob('R2_AUDIT_CLOSE_00*.md'))
files += [R/name for name in ['prepare_resumption_001.py','activate_resumed_001.py','prepare_resumed_prompts_001.py','prepare_lock_retry_001.py','production_watchdog_resumed_001.py','run_native_resumed_001.py','run_native_resumed_002.py','run_native_resumed_003.py','reconcile_interruption_readback_001.py','record_health_completion_001.py','HEALTH_COMPLETION_001.json','prepare_resumption_archive_001.py']]
files += [p for p in C.glob('*.json') if p.is_file() and p.name!='DISPATCH_GATE.json']
files += [p for p in (C/'activation_goal_rpc').glob('*') if p.is_file()]
files += [p for p in D.glob('INTERRUPTION_CHECKPOINT_001*') if p.is_file()]
for stage in ['MAIN_003','A_RESUME_003','R1_MU_REVIEW_RESUME_003','R1_MU_REVIEW_RESUME_004','R2_AUDIT_CLOSE_002','R2_AUDIT_CLOSE_003']:
    out=R/'dispatches'/stage
    for name in ['PROMPT_MANIFEST.json','DISPATCH.json','PROCESS.json']:
        p=out/name
        if p.is_file():files.append(p)
    if not (out/'DISPATCH.json').exists():
        for suffix in ['out.log','err.log']:
            p=R/f'launcher_{stage}.{suffix}'
            if p.is_file():files.append(p)
status={'at_utc':now(),'status':'ACTIVE_R008_ORIGINAL_WINDOW_AFTER_USER_AUTHORIZED_MISSTOP_CORRECTION','activation_id':'CB2D-R008-20261019T012024Z-5719b519','T0_utc':'2026-10-19T01:20:24.343136Z','HARD_END_utc':'2026-10-19T07:20:24.343136Z','clock_reset':False,'seconds_added':0,'new_main_or_goal':False,'same_goal':'01a142a2-c65a-7932-8fcb-cc05c5f7674b','same_main':'01a142a8-a0ec-7a13-bc4a-d08725f2f8cf','old_stop_receipts':'preserved verbatim','live_controller_receipts':'runtime/resumption_001','actual_resumed_stages':['MAIN_003','A_RESUME_003','R1_MU_REVIEW_RESUME_004','R2_AUDIT_CLOSE_003'],'local_pre_dispatch_failures':['R1_MU_REVIEW_RESUME_003','R2_AUDIT_CLOSE_002'],'failure_scope':'local dispatch-lock timeout before native/model dispatch; original failed preparation preserved, bounded same-lock wait used on subsequent stages','C148_acknowledgment':'runtime/resumption_001/CROSS_CHAT_ACKNOWLEDGMENT.json','M':'UNPROVED','N2':'UNPROVED','X2':'UNPROVED','CB2D':'UNPROVED'}
put(D/(tag+'_SCOPE.json'),status);files.append(D/(tag+'_SCOPE.json'))
files=sorted(set(files));assert all(p.is_relative_to(ROOT) and p.is_file() for p in files)
secret=re.compile(rb'(?:ghp_|github_pat_|sk-proj-)[A-Za-z0-9_-]{20,}')
assert not [str(p) for p in files if secret.search(p.read_bytes())]
put(R/(tag+'_SELECTION.json'),{'paths':[p.relative_to(REPO).as_posix() for p in files]})
print(json.dumps({'files':len(files),'bytes':sum(p.stat().st_size for p in files)}))

from pathlib import Path
import json,hashlib,datetime

ROOT=Path(__file__).resolve().parents[1];REPO=ROOT.parents[3]
tag='FIRST_MATH_002'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
selected=[];excluded=[];stages=['MAIN_001','P_001','C_001','R_001']
for stage in stages:
    folder=ROOT/'results/frozen'/stage
    assert (folder/'FROZEN_MANIFEST.json').is_file()
    for p in folder.rglob('*'):
        if not p.is_file():continue
        if 'sources' in p.relative_to(folder).parts:
            excluded.append({'path':p.relative_to(ROOT).as_posix(),'sha256':sha(p),'bytes':p.stat().st_size,'reason':'Third-party source response retained in full locally, not republished; URL/read scope in author ledger.'})
        else:selected.append(p)
for p in (ROOT/'results').glob('COORDINATOR_*.md'):selected.append(p)
selected.append(ROOT/'results/FIRST_CONFLUENCE_001.md')
selected.extend((ROOT/'input/prompts').glob('*.md'))
for stage in stages:
    d=ROOT/'runtime/dispatches'/stage
    for name in ['DISPATCH.json','PROMPT_MANIFEST.json','ACTUAL_VISIBLE_PROMPT.md','PUBLIC_OBSERVATION.json','COMPLETION.json','FINAL.md']:
        p=d/name;assert p.is_file(),str(p);selected.append(p)
    for name in ['PUBLIC_TOOL_CALLS_AUDIT.json','events.jsonl']:
        p=d/name;assert p.is_file()
        excluded.append({'path':p.relative_to(ROOT).as_posix(),'sha256':sha(p),'bytes':p.stat().st_size,'reason':'Complete local runtime record; public proof/dispatch/result and integrity evidence exported separately. Raw runtime stream and third-party readback not republished.'})
for name in ['ACTIVATION_BINDING.json','RUN_CLOCK.json','GOAL_ACTIVATION_READBACK.json','GOAL_TOOL_ACTIVE_READBACK.json','WATCHDOG_ARMED.json','ENTRY_BINDING_CHECK.json','HEALTH_COMPLETION_001.json','ENVIRONMENT_READONLY.json','FIXED_HISTORY_MANIFEST.json','NATIVE_PREPARATION.json','COORDINATOR_ENTRY_READ_LEDGER.json','COORDINATOR_READ_ADDENDUM_002.json','COORDINATOR_READ_ADDENDUM_003.json','COORDINATOR_READ_ADDENDUM_004.json','PRIMARY_MULTIPLIER_READ_V2.json','prepare_second_stages.py','prepare_checkpoint.py']:
    p=ROOT/'runtime'/name;assert p.is_file(),str(p);selected.append(p)
for p in (ROOT/'runtime').glob('SECOND_STAGE_DELIVERY_*.json'):selected.append(p)
for p in (ROOT/'runtime').glob('*_002_PREPARED.json'):selected.append(p)
for p in (ROOT/'input/external_local_only').glob('*'):
    if p.is_file():excluded.append({'path':p.relative_to(ROOT).as_posix(),'sha256':sha(p),'bytes':p.stat().st_size,'reason':'Primary paper or extraction retained locally; source URL/hash and precise read scope public.'})
record={'at_utc':now(),'stage':'First math checkpoint; active second-stage research, no round-end claim','public_paths':[p.relative_to(ROOT).as_posix() for p in selected],'local_retention':excluded,'review_scope':'First-stage author work only; R002 targeted reconstruction is in progress. No terminal claim or verifier acceptance.','original_main_and_goal_unchanged':True}
p=ROOT/'delivery'/f'{tag}_EVIDENCE_BOUNDARY.json';assert not p.exists();p.write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');selected.append(p)
p=ROOT/'runtime'/f'{tag}_SELECTION.json';assert not p.exists();p.write_text(json.dumps({'at_utc':now(),'paths':sorted({p.relative_to(REPO).as_posix() for p in selected})},indent=2)+'\n',encoding='utf-8')
print(json.dumps({'tag':tag,'selected':len(selected),'retained_local':len(excluded)}))

from pathlib import Path
import json
A=Path(__file__).resolve().parents[1]
rows=[]
def add(rel,logical=None):
    p=A/rel;assert p.is_file(),rel
    rows.append({'source':str(rel).replace('\\','/'),'logical':logical or str(rel).replace('\\','/')})
for d in ['input','coordinator','reading']:
    for p in sorted((A/d).rglob('*')):
        if p.is_file() and p.suffix in ['.md','.json','.txt','.mmd','.sha256']:
            add(p.relative_to(A).as_posix())
for d in ['math/frozen/packet001','review/frozen/review001']:
    assert (A/d).is_dir(),d
    for p in sorted((A/d).rglob('*')):
        if p.is_file() and '__pycache__' not in p.parts:
            add(p.relative_to(A).as_posix())
add('review/INHERITED_NATIVE_REGISTRATION_STATUS.json')
for n in ['START_GUARD.json','INITIAL_LOCAL_CONFLICT_CHECK.json','PROTECTED_GOAL_READONLY.json',
          'PROTECTED_GOAL_CLOSEOUT_READONLY.json','VERSION_HEALTH_BINDING.json','PREPUBLICATION_GUARD_READONLY.json',
          'QUOTA_START_OBSERVATION.json','QUOTA_CLOSEOUT_OBSERVATION.json',
          'LAUNCH_author_001.json','LAUNCH_author_002.json','LAUNCH_review_001.json',
          'REVIEW_CAPABILITY_PLAN.json','RUN_CONTRACT_AUTHORS_SNAPSHOT.json',
          'native_role_001.py','native_public_review.py','prepare_roles_w9.py',
          'freeze_and_stage_review_001.py','OWNED_TERMINATION_READBACK.json',
          'build_closeout_documents.py','observe_owned_closeout.ps1','check_frozen_bytes.py',
          'FROZEN_BYTES_READBACK.json']:
    if (A/'runtime'/n).exists():add('runtime/'+n)
for role in ['author_001','author_002','review_001']:
    add('native/'+role+'/input/ACTUAL_DISPATCH_STAGED_002.md','prompts/'+role+'/ACTUAL_DISPATCH.md')
    for n in ['PROCESS_START.json','CAPABILITY_GATE.json','THREAD_START.json','TURN_START.json',
              'ACTUAL_DISPATCH.json','RETURN.json','CLOSE.json','TOKEN_USAGE.json',
              'TOOL_CONSENT.jsonl','CONTROLLER_ERROR.json','ERRORS.jsonl']:
        if (A/'runtime'/role/n).exists():add('runtime/'+role+'/'+n)
    # Only public final text. No private transcript, hidden analysis or global prompts.
    finals=[]
    for l in (A/'runtime'/role/'PUBLIC_MESSAGES.jsonl').read_text(encoding='utf8').splitlines():
        v=json.loads(l)
        if v.get('phase')=='final_answer':finals.append(v)
    out=A/'runtime'/role/'PUBLIC_FINAL_RESPONSE.json'
    out.write_text(json.dumps(finals,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    add(out.relative_to(A).as_posix())
add('RUN_CONTRACT.json')
for n in ['CHANNEL_REUSE.json','REPOSITORY_VISIBILITY_READONLY.json','archive_w9_001.py','transport_safe_publication.py','select_mathematics_001.py','prepare_terminal_001.py','check_guard_readonly.py']:
    if (A/'publication'/n).exists():add('publication/'+n)
assert len({r['logical']for r in rows})==len(rows)
status=json.loads((A/'coordinator/STATUS.json').read_bytes())
selection={'mathematical_status':'W9_NO_NEW_CARRYING_ESTIMATE; public independent review '+status['public_independent_verdict']+'; native registration BLOCKED; no second half or new endpoint','files':rows}
(A/'publication/PUBLISH_SELECTION.json').write_text(json.dumps(selection,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
print(json.dumps({'selected_files':len(rows),'total_bytes':sum((A/r['source']).stat().st_size for r in rows),'outside_activation':False,'historical_source_copies':False}))

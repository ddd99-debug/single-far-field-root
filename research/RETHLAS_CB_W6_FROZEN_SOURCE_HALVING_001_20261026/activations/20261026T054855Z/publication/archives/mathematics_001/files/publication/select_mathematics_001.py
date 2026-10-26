from pathlib import Path
import json, hashlib
A=Path(__file__).resolve().parents[1]
rows=[]
def add(rel,logical=None):
    p=A/rel;assert p.is_file(),rel
    rows.append({'source':str(rel).replace('\\','/'),'logical':logical or str(rel).replace('\\','/')})
for d in ['input','coordinator','reading']:
    for p in sorted((A/d).rglob('*')):
        if p.is_file() and p.suffix in ['.md','.json','.txt','.mmd','.sha256']:
            add(p.relative_to(A).as_posix())
for p in sorted((A/'math/frozen/packet001').rglob('*')):
    if p.is_file():add(p.relative_to(A).as_posix())
for p in sorted((A/'review/frozen/review001').rglob('*')):
    if p.is_file() and p.suffix in ['.md','.json','.txt','.sha256']:
        add(p.relative_to(A).as_posix())
for n in ['NATIVE_REGISTRATION_STATUS.json','INHERITED_NATIVE_REGISTRATION_STATUS.json']:
    if (A/'review'/n).exists():add('review/'+n)
for n in ['START_GUARD.json','INITIAL_LOCAL_CONFLICT_CHECK.json','PROTECTED_GOAL_READONLY.json',
          'INPUT_FETCH_REPAIR.json','STAGING_REPAIR.json','VERSION_HEALTH_BINDING.json',
          'QUOTA_START_OBSERVATION.json','QUOTA_CLOSEOUT_OBSERVATION.json',
          'AUTHOR_LAUNCH_001.json','AUTHOR_LAUNCH_002.json','REVIEW_LAUNCH_001.json',
          'REVIEW_CAPABILITY_PLAN.json','native_role_001.py','native_public_review.py',
          'prepare_author.py','prepare_interface.py','prepare_frozen_review_001.py',
          'build_closeout_documents.py','observe_owned_closeout.ps1']:
    if (A/'runtime'/n).exists():add('runtime/'+n)
for role in ['author_001','author_002','review_001']:
    add('native/'+role+'/input/ACTUAL_DISPATCH_STAGED_002.md','prompts/'+role+'/ACTUAL_DISPATCH.md')
    for name in ['PROCESS_START.json','CAPABILITY_GATE.json','THREAD_START.json','TURN_START.json',
                 'ACTUAL_DISPATCH.json','RETURN.json','CLOSE.json','TOKEN_USAGE.json',
                 'TOOL_CONSENT.jsonl','CONTROLLER_ERROR.json','ERRORS.jsonl']:
        if (A/'runtime'/role/name).exists():add('runtime/'+role+'/'+name)
    # Preserve only the final public response, never hidden/internal analysis or a private transcript.
    messages=A/'runtime'/role/'PUBLIC_MESSAGES.jsonl'
    finals=[]
    for l in messages.read_text(encoding='utf-8').splitlines():
        v=json.loads(l)
        if v.get('phase')=='final_answer':finals.append(v)
    dest=A/'runtime'/role/'PUBLIC_FINAL_RESPONSE.json'
    dest.write_text(json.dumps(finals,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    add(dest.relative_to(A).as_posix())
add('RUN_CONTRACT.json')
for n in ['CHANNEL_REUSE.json','archive_w6_001.py','transport_safe_publication.py','select_mathematics_001.py','prepare_terminal_001.py']:
    add('publication/'+n)
assert len({r['logical'] for r in rows})==len(rows)
status=json.loads((A/'coordinator/STATUS.json').read_bytes())
selection={'mathematical_status':'W6_NO_NEW_CARRYING_ESTIMATE; public review '+status['public_independent_verdict']+'; native registration BLOCKED; no second half or new endpoint','files':rows}
(A/'publication/PUBLISH_SELECTION.json').write_text(json.dumps(selection,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'selected_files':len(rows),'total_bytes':sum((A/r['source']).stat().st_size for r in rows),'outside_activation':False,'historical_source_copies':False}))

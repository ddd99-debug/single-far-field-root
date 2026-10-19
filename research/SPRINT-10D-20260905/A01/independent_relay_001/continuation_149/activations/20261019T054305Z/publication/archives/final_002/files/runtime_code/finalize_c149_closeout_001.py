"""Audit saved C149 bytes; no model, Git or Goal mutation."""
from pathlib import Path
from datetime import datetime,timezone
import json,hashlib
R=Path('\\\\?\\'+str(Path(__file__).resolve().parents[1]));M=R/'native/generation/results/c149'
now=lambda:datetime.now(timezone.utc).isoformat()
get=lambda p:json.loads(p.read_bytes())
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
task=R/'inputs/TASK.md'
assert len(task.read_bytes())==21177 and sha(task)=='669a5f8fef21b4e05696eac6d625ea5a73b338a8ace0c52aa45eefaf19ef2ae5'
reviews=[]
for n,run in [('001','20261019T061529Z_3ab6a980d45c'),('002','20261019T063700Z_a2ad27e6d41d')]:
    d=M/('review_'+n);req=get(d/'REQUEST.json');acc=get(d/'COORDINATOR_ACCEPTANCE.json')
    assert req['statement'].encode('utf8')==(d/'STATEMENT.md').read_bytes()
    assert req['proof'].encode('utf8')==(d/'PROOF.md').read_bytes()
    assert acc['native_run_id']==run and acc['statement_sha256']==sha(d/'STATEMENT.md')
    assert acc['proof_sha256']==sha(d/'PROOF.md') and acc['request_sha256']==sha(d/'REQUEST.json')
    assert get(d/'ACTUAL_RESPONSE.json')==get(d/'NATIVE_VERIFICATION.json')
    assert get(d/'ACTUAL_RESPONSE.json')['verdict']=='correct'
    assert acc['actual_response_sha256']==sha(d/'ACTUAL_RESPONSE.json')
    assert acc['native_response_sha256']==sha(d/'NATIVE_VERIFICATION.json')
    checked=[]
    for line in (d/'CHECKSUMS.sha256').read_text(encoding='utf-8-sig').splitlines():
        if not line.strip():continue
        h,p=line.split(maxsplit=1);p=p.lstrip('* ')
        assert sha(d/p)==h.lower(),(n,p)
        checked.append(p)
    reviews.append({'packet':n,'native_run_id':run,'exact_raw_inline_bytes':True,'frozen_files':checked,'verdict':'correct','statement_sha256':sha(d/'STATEMENT.md'),'proof_sha256':sha(d/'PROOF.md'),'request_sha256':sha(d/'REQUEST.json'),'actual_response_sha256':sha(d/'ACTUAL_RESPONSE.json'),'proof_commit':acc['fixed_proof_commit'],'proof_path':acc['fixed_proof_path'],'scope':acc['accepted_scope']})
state=get(M/'STATE_DELTA.json')
assert state['verdict']=='CHECKPOINT' and not state['T_QN_closed'] and not state['general_CB_closed'] and not state['new_original_pair_exclusion']
for name in ['COORDINATOR_RESULT.md','RESULT.md','RESUME.md','PAUSE_HANDOFF.md','DEPENDENCIES.md','OBJECT_INDEX.json','DERIVATION_006_HARD_NULL_GRAPH_AND_RETAINED_CHARGE.md']:
    assert (M/name).is_file(),name
turns=[json.loads(s) for s in (R/'runtime/controller/START_RETURNS.jsonl').read_text(encoding='utf8').splitlines() if s.strip()]
assert len(turns)==2
out={'at':now(),'activation_id':'C149_20261019T054305Z','fixed_task_sha256':sha(task),'exact_frozen_reviews':reviews,'author_turns':[{k:t[k] for k in ('at','thread_id','turn','prompt_file','prompt_sha256')} for t in turns],'new_middle_arrival':False,'T_QN_closed':False,'general_CB_closed':False,'formal_status':'NO_LEAN_HORIZON_PROOF','post_freeze_derivations_003_to_006':'AUTHOR_RESEARCH_ONLY','state_scope_check':'PASS','goal_updated':False,'nonmodel_only':True}
(M/'FINAL_BYTE_AUDIT.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
print(json.dumps({'audit':'PASS','native_reviews':2,'author_turns':len(turns),'main_verdict':'CHECKPOINT','task_bytes':len(task.read_bytes())}))

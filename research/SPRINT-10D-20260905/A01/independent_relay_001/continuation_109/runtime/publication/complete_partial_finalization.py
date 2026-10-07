"""Complete only the missing publication template after PR_TITLE preexistence stopped assembly.
No finalized math/control document is overwritten; no Goal/model/Git/network calls.
"""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
H=Path(__file__).resolve().parent;A=H.parents[1]
def sha(b):return hashlib.sha256(b).hexdigest()
def load(p):return json.loads(p.read_bytes())
inp=load(H/'FINALIZATION_INPUT.json');snapshot=load(H/'SNAPSHOT.json')
assert not (H/'ALLOWLIST.json').exists()
control=load(A/'FINAL_CONTROL_STATE.json');adj=load(A/'ROOT_ADJUDICATION.json')
assert control['same_goal']['goal']['status']=='paused' and control['old_goal_byte_equal_before']
assert control['native_process_exit']['exit_code']==0 and control['owned_verifier_requests']['pending']==0
assert adj['result_grade']==inp['grade'] and adj['fresh_actual_verdict']=='correct'
G=Path(load(A/'BOUNDARY.json')['native_workspace']);P=G/'results/c018_topology/T014'
exit_time=control['native_process_exit']['at'];now=adj['observed_utc']
rows=[]
for name,value in inp['documents'].items():
    expected=(P/inp['byte_exact_documents'][name]).read_bytes() if name in inp.get('byte_exact_documents',{}) else (value.replace('{{EXIT_TIME}}',exit_time).replace('{{FINAL_OBSERVATION}}',now).rstrip()+'\n').encode('utf-8')
    actual=(A/name).read_bytes();assert actual==expected,name
    rows.append({'path':name,'sha256':sha(actual),'untouched':True})
title=(H/'PR_TITLE.txt').read_bytes()
assert title.decode('utf-8').strip()==snapshot['pr']['title']
pointer=(H/'PR_ADDITION_TEMPLATE.md').read_bytes()
assert pointer==b'<!-- A01-C109-T -->\nC109: #89; CB/SC UNRESOLVED.\n'
destination=H/'ISSUE_COMMENT_TEMPLATE.md';assert not destination.exists()
destination.write_bytes((inp['issue_comment'].rstrip()+'\n').encode('utf-8'))
receipt={'schema':'c109-partial-finalization-exact-completion-v1','observed_utc':datetime.now(timezone.utc).isoformat(),'cause':'Read-only snapshot had already saved PR_TITLE; finalizer correctly stopped its no-overwrite guard. All prior math/control writes were complete and are preserved.','documents_checked':rows,'existing_PR_title_sha256':sha(title),'existing_title_preserved':True,'new_file':'ISSUE_COMMENT_TEMPLATE.md','new_file_sha256':sha(destination.read_bytes()),'root_or_native_math_overwritten':False,'Goal_model_Git_API_mutations':0,'all_original_finalizer_safety_gates_passed_before_stop':True}
path=H/'FINALIZATION_COMPLETION_RECEIPT.json';assert not path.exists();path.write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps({'finished_missing_template':True,'documents_checked_and_preserved':len(rows),'PR_title_unchanged':True,'Goal_Git_model_mutations':0}))

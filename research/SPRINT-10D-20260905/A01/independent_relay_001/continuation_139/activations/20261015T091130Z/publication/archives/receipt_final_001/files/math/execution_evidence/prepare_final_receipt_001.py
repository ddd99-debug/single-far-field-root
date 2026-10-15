"""Append a delivery pointer only after exact final mathematical archive readback."""
from pathlib import Path
from datetime import datetime,timezone
import json,hashlib,shutil
A=Path(__file__).resolve().parents[1]
M=A/'native/generation/results/c139'
load=lambda p:json.loads(p.read_bytes())
receipt_path=A/'publication/snapshots/final_001/REMOTE_READBACK.json'
r=load(receipt_path)
assert r['remote_all_bytes_equal'] and r['exact_additions_only']
assert r['local_head_index_branch_policy_preserved'] and r['PR91_preserved'] and r['C064_absent']
head=r['head']
root=r['prefix']+'files/math/'
base='https://github.com/ddd99-debug/single-far-field-root/blob/'+head+'/'+root
accept=load(M/'ACCEPTANCE.json')
assert accept['actual_native_verdict']=='correct'
assert load(M/'FINAL_RUNTIME_STATE_INDEX.json')['old_goal_status']=='paused'
shutil.copyfile(M/'FINAL_CLOSEOUT_STATE.json',M/'PUBLIC_FINAL_CLOSEOUT.json')
shutil.copyfile(Path(__file__),M/'execution_evidence/prepare_final_receipt_001.py')
decision={
 'at':datetime.now(timezone.utc).isoformat(),'task':'C139',
 'status':'COMPLETE_B_ALL_NATIVE_CORRECT','mathematical_status':'B_ALL_RETHLAS_VERIFIED',
 'result_level':'Exact stated B_all proof and bound independent native review; not formalized',
 'N_status':'UNRESOLVED','X_status':'UNRESOLVED','CB_status':'UNRESOLVED','SC_status':'UNRESOLVED',
 'scope':'Ball reference versus every competitor in the stated smooth CB class only',
 'mathematical_archive_commit':head,'review_verdict':'correct',
 'mathematical_archive_readback_sha256':hashlib.sha256(receipt_path.read_bytes()).hexdigest(),
 'native_processes':'author completed; reviewer completed; controller exited 0',
 'old_goal':'paused','next_round_authorized':False,
 'proof_sha256':hashlib.sha256((M/'PROOF.md').read_bytes()).hexdigest(),
 'next_decision':'Only the unproved nonspherical interface assessment in NEXT_DECISION.md; no execution'
}
(M/'DECISION.json').write_text(json.dumps(decision,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
text='# C139 final delivery and exact readback\n\n'
text+='The mathematical archive is fixed at **'+head+'** and every one of its uploaded files was read back from GitHub and matched against its local byte count, SHA-256 and Git blob ID. This is publication evidence, separate from the actual native `correct` response.\n\n'
for name,label in [('FINAL_RESULT.md','Final mathematical result'),('PROOF.md','Full frozen reviewed proof'),('STATEMENT.md','Exact frozen statement'),('DEPENDENCIES.md','Complete dependency scope'),('FINAL_SCOPE_DELTA.md','Final scope comparison'),('review_001/ACTUAL_RESPONSE.json','Actual independent native response'),('ACCEPTANCE.json','Exact acceptance binding'),('RESULT_INDEX.md','Complete result index'),('RESULT_INDEX.json','Byte/hash inventory'),('FINAL_RUNTIME_STATE_INDEX.json','Actual completed/stopped runtime and paused old Goal'),('NEXT_DECISION.md','One unproved next proposition; no research started')]:
    text+='- ['+label+']('+base+name+')\n'
text+='\nThis later receipt archive includes the exact mathematical archive readback at [REMOTE_READBACK](../prior_receipts/'+head+'_REMOTE_READBACK.json). Its own readback is retained locally and reported directly in the final chat; no self-inclusion or circular receipt is claimed.\n\n'
text+='B_all removes center-location and relative-position restrictions. General N/X/CB remains UNRESOLVED. No Lean/Horizon formalization, human-review completion, worldwide novelty or C140 is claimed. The original pending author labels remain immutable historical labels; the actual later response and ACCEPTANCE.json specify current evidence.\n'
(M/'FINAL_DELIVERY.md').write_text(text,encoding='utf8')
print(json.dumps({'mathematical_commit':head,'remote_all_bytes_equal':True,'receipt_sha256':decision['mathematical_archive_readback_sha256'],'proof_sha256':decision['proof_sha256']}))

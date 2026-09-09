"""Freeze only the receipt review and its local checker history."""
from pathlib import Path
from hashlib import sha256
from datetime import datetime, timezone
import json

OUT=Path(__file__).resolve().parent
RELAY=OUT.parent.parent
data=json.loads((OUT/'RECEIPT_BINDING.json').read_text(encoding='utf-8'))
assert data['all_checks_pass'] and len(data['checks'])==323 and len(data['files'])==100
assert len(data['historical_checksum_mismatches'])==1
assert data['historical_checksum_mismatches'][0]['native_checksum_entry_pass'] is False
old=json.loads((OUT/'checker_history/RECEIPT_BINDING_v1.json').read_text(encoding='utf-8'))
assert old['all_checks_pass'] is False
assert sum(not x['passed'] for x in old['checks'])==2
author=(RELAY/'continuation_006/shape_incidence_continuation/certify_complex_dipole.py').read_bytes()
native=(RELAY/'.runtime/verification/results/20260909T000405Z_5cb243a43a91/certificate_audit/certify_complex_dipole.py').read_bytes()
assert native.replace(b'\r\n',b'\n')==author
execution={
 'kind':'Existing-file receipt comparisons; no theorem/numerical execution',
 'interpreter':r'C:\Users\dell\src\Rethlas\agents\generation\.venv-win\Scripts\python.exe',
 'arguments':['-B','-X','utf8',str(OUT/'check_receipts.py')],
 'first_execution':{'tool_chunk_id':'55daae','exit_code':1,'required_comparisons':324,
                    'failures':['M52 synthesized_report schema wrapper not unwrapped by local checker',
                                'M53 native checksum contains historical runtime-owned log hash']},
 'history_preservation':{'tool_chunk_id':'c23a0b','exit_code':0,'exact_first_script_and_full_binding_preserved':True},
 'second_execution':{'tool_chunk_id':'3493a6','exit_code':0,'required_comparisons':323,
                     'bound_files':100,'historical_log_mismatches_separately_disclosed':1},
 'native_replay_source_difference_checked':'Native CRLF bytes convert exactly to frozen author LF bytes, with no other difference.',
 'new_native_request':False,'new_numerical_replay':False,'new_reference_retrieval':False,
 'git_operation':False,'original_goal_completed':False,
}
(OUT/'EXECUTION.json').write_text(json.dumps(execution,indent=2)+'\n',encoding='utf-8')
entries=[]
for p in sorted(OUT.rglob('*')):
 if p.is_file() and p.name!='FREEZE_MANIFEST.json':
  b=p.read_bytes(); b.decode('utf-8-sig')
  entries.append({'path':p.relative_to(OUT).as_posix(),'bytes':len(b),'sha256':sha256(b).hexdigest()})
dest=OUT/'FREEZE_MANIFEST.json'
assert not dest.exists()
manifest={'frozen_at_utc':datetime.now(timezone.utc).isoformat(),
 'scope':'M52/M53 complete terminal receipt and actual input binding only; no expanded theorem acceptance.',
 'file_count':len(entries),'files':entries,'manifest_excludes_itself':True,
 'native_log_historical_checksum_mismatch_count':1,'author_mathematical_repairs_required':[],
 'original_goal_completed':False}
dest.write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'manifest_sha256':sha256(dest.read_bytes()).hexdigest(),
 'file_count':len(entries),'hashes':{x['path']:x['sha256'] for x in entries if x['path'] in
 ['RECEIPT_REVIEW.md','RECEIPT_BINDING.json','EXECUTION.json']}},indent=2))

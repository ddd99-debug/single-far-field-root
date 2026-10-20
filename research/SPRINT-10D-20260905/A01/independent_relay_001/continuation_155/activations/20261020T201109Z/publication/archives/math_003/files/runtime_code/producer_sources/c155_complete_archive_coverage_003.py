from pathlib import Path
from datetime import datetime,timezone
import json
A=Path('G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_155/activations/20261020T201109Z');R=A/'runtime'
p=A/'publication/archive_nonmodel_002.py';s=p.read_text(encoding='utf8')
needle="    s=relative.as_posix();name=relative.name\n"
extra="""    if name in ('AUTHOR_CHECKSUMS.sha256','ACTUAL_FINAL_NATIVE_CAPABILITY.json',
                'ACTUAL_NATIVE_ARGV.json','c154_acceptance.json','c154_native.json',
                'c154_response.json','READING_LEDGER_001.json','READING_LEDGER_002.json',
                'freeze_001.stdout.txt','input_audit.stdout.txt','rotation_rationals.stdout.txt'):
        return True
    if s.startswith('packet_001/native_memory/') and name in (
        'big_decisions.jsonl','branch_states.jsonl','counterexamples.jsonl','failed_paths.jsonl',
        'immediate_conclusions.jsonl','meta.json','proof_steps.jsonl','subgoals.jsonl',
        'toy_examples.jsonl','verification_reports.jsonl','events.jsonl'):
        return True
"""
assert needle in s;s=s.replace(needle,needle+extra,1)
s=s.replace("            if allowed_math(r):add(group+'/'+r.as_posix(),p)","            if allowed_math(r) or (group=='input' and p.suffix.lower() in ('.md','.json','.sha256','.py','.txt')):add(group+'/'+r.as_posix(),p)")
p.write_text(s,encoding='utf8',newline='\n')
p=R/'finish_c155_controls_001.py';s=p.read_text(encoding='utf8').replace('assert "math_002" in last["readback_file"]','assert "math_003" in last["readback_file"]');p.write_text(s,encoding='utf8',newline='\n')
(A/'publication/snapshots/math_002/ABANDONED.json').write_text(json.dumps({'at':datetime.now(timezone.utc).isoformat(),'reason':'Local-only coverage inspection found public input/audit artifacts excluded by legacy exact filename allowlist. New math_003 snapshot will include them.','remote_writes':0,'mathematical_proof_changed':False,'external_full_papers_stay_provenance_dependencies':True},indent=2)+'\n',encoding='utf8')
print('Exact public coverage completed; no remote mutation. Freeze math_003 after audit.')

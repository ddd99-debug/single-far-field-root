"""Exact final-input and separate follow-through binding for the review."""
from pathlib import Path
from hashlib import sha256
import json
import difflib
from datetime import datetime, timezone

out = Path(__file__).resolve().parent
stage = out.parent.parent
expected = {
    'SUBMITTED_STATEMENT_REQ1.md': '2f53272c5b59f6ac107c7309d543e4ef5d89b67b90bc202af818a3f6eabdddc7',
    'SUBMITTED_PROOF_REQ1.md': '0348a41c6baf7f492c320a46c686a81b6e3fa1741a3b78b4a81a3e0ca8f0baa1',
    'tasks/A1/ATTEMPT_FULL.md': '20ccf6c988bd18a18331d5732e18dffd45edf873b423d4e77feb7d14aeabd8fe',
    'tasks/A2/HALVING_FOLLOWTHROUGH.md': '7b99b4e1d6ea838e248b4425c0a707065fb7be7ae87a3feb3d3309975f615838',
}
records=[]
for name, digest in expected.items():
    raw=(stage/name).read_bytes()
    actual=sha256(raw).hexdigest()
    assert actual==digest, (name, actual)
    records.append({'path':name, 'bytes':len(raw), 'sha256':actual})
assert (stage/'SUBMITTED_PROOF_REQ1.md').read_bytes()==(stage/'DRAFT_PROOF_V1.md').read_bytes()
old=(stage/'DRAFT_STATEMENT_V1.md').read_text(encoding='utf-8').strip()
new=(stage/'SUBMITTED_STATEMENT_REQ1.md').read_text(encoding='utf-8').strip()
old_lines=old.splitlines()
new_lines=new.splitlines()
diff='\n'.join(difflib.unified_diff(old_lines,new_lines,fromfile='DRAFT_STATEMENT_V1.md',tofile='SUBMITTED_STATEMENT_REQ1.md',lineterm=''))+'\n'
(out/'FINAL_STATEMENT_DIFF.txt').write_text(diff,encoding='utf-8')
expected_new=old.replace(
    '# C091 A2 selected statement: actual near-diagonal loss of efficiency',
    '# C091 selected theorem: actual near-diagonal loss of two-wall residual efficiency').replace(
    'AUTHOR RESULT; not independently verified. RH_MODE=RETHLAS_ONLY. History visibility: HISTORY_AWARE_WITH_SCOPED_DEPENDENCIES. Requested model gpt-6-astra/ultra; effective backend UNKNOWN.',
    'Complete scoped theorem submitted for independent verification. Original full inverse-obstacle alternative remains UNRESOLVED.').replace(
    'The estimate concerns the infinitesimal objective and actual complete two-sided derivative;',
    'Here DE on L² controls is the unique bounded linear extension of the smooth real shape derivative established in proof §1; it does not assert that arbitrary L² graphs define admissible obstacles. The estimate concerns the infinitesimal objective and actual complete two-sided derivative;')
assert new==expected_new, 'Unexpected statement delta'
data={'observed_utc':datetime.now(timezone.utc).isoformat(),
      'checks':'PASS', 'proof_byte_identical_to_reviewed_v1':True,
      'statement_delta_exactly_title_status_L2_extension':True,
      'followthrough_outside_selected_service_scope':True,
      'records':records, 'service_call_by_reviewer':False}
(out/'FINAL_INPUT_BINDINGS.json').write_text(json.dumps(data,indent=2)+'\n',encoding='utf-8')
print(json.dumps(data,ensure_ascii=True))

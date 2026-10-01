"""Operational exact diff/unchanged-line check, not a mathematical review."""
from pathlib import Path
from datetime import datetime, timezone
import difflib, hashlib, json
A=Path(__file__).resolve().parents[1]; R=A.parent
S=R/'.runtime/c018_native_lead_001/generation/staged_continuation/continuation_095'
f=S/'input/frozen_candidate/SUBMITTED_PROOF_REQ1.md'
m=S/'phase089/revision/CORRECTED_PROOF_MINIMAL.md'
d=S/'phase089/revision/MINIMAL_CORRECTION.diff'
sha=lambda b:hashlib.sha256(b).hexdigest()
raw=f.read_bytes(); revised=m.read_bytes(); a=raw.decode('utf-8').splitlines(keepends=True); b=revised.decode('utf-8').splitlines(keepends=True)
assert sha(raw)=='77ed711cf3013da6a46cd129a01d5152e0e030ff84996027ce35bbcc2e7f7e1f' and len(raw)==241988
ops=difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes()
changes=[{'tag':t,'old_start':i+1,'old_end_exclusive':j+1,'new_start':x+1,'new_end_exclusive':y+1} for t,i,j,x,y in ops if t!='equal']
assert len(changes)==2 and changes[0]['old_start']==1364 and changes[0]['old_end_exclusive']==1365
assert changes[1]['tag']=='insert' and changes[1]['old_start']==1370
computed=''.join(difflib.unified_diff(a,b,fromfile='frozen/SUBMITTED_PROOF_REQ1.md',tofile='revision/CORRECTED_PROOF_MINIMAL.md'))
assert computed.encode()==d.read_bytes()
rec={'observed_utc':datetime.now(timezone.utc).isoformat(),'frozen_sha256':sha(raw),'revised_sha256':sha(revised),
 'diff_sha256':sha(d.read_bytes()),'actual_changes':changes,'all_other_original_lines_equal_and_in_order':True,
 'saved_diff_equals_independent_diff':True,'scope':'Byte/line check only; independent R1 mathematical equivalence still pending.'}
with (A/'runtime/ROOT_MINIMAL_BYTE_CHECK.json').open('x',encoding='utf-8') as h:json.dump(rec,h,indent=2)
print(json.dumps(rec,indent=2))

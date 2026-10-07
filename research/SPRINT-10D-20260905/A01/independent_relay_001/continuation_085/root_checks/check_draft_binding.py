"""Read-only mathematical packet byte audit; not a mathematical verifier."""
from pathlib import Path
import datetime, hashlib, json

D = Path(__file__).parent
R = D.parent
P = R / '.runtime/c018_native_lead_001/generation/results/c018_original/C018_NATIVE_LEAD_001/phase_079'
S = R / '.runtime/c018_native_lead_001/generation/staged_continuation/terminal_stage_20260926e'
sha = lambda b: hashlib.sha256(b).hexdigest()
binding = json.loads((P/'DRAFT_INPUT_BINDING_v1.json').read_bytes())
proof = (P/binding['proof']['file']).read_bytes()
assert len(proof) == binding['proof']['bytes'] and sha(proof) == binding['proof']['sha256']
statement = (P/binding['statement']['file']).read_bytes()
assert sha(statement) == binding['statement']['sha256']
core = (P/binding['core']['file']).read_bytes()
assert sha(core) == binding['core']['sha256']
core_start=proof.index(core)
prelude=proof[:core_start].decode('utf-8')
assert prelude.strip() == '# C085 complete selected proof A-E with full carrying dependencies'
cursor = core_start+len(core)
gaps = [prelude]
modules = []
for row in binding['modules']:
    raw = (P/row['file']).read_bytes()
    assert len(raw) == row['bytes'] and sha(raw) == row['sha256'], row['file']
    where = proof.find(raw, cursor)
    assert where >= cursor, row['file']
    gaps.append(proof[cursor:where].decode('utf-8'))
    modules.append({'file':row['file'], 'offset':where, 'bytes':len(raw), 'sha256':sha(raw)})
    cursor = where+len(raw)
gaps.append(proof[cursor:].decode('utf-8'))

extractions = json.loads((P/'dependencies/EXTRACTION_BINDING.json').read_bytes())
source = (S/'carrying_inputs/C084_PROOF.md').read_bytes()
assert sha(source) == extractions['source_sha256']
extracted = []
for row in extractions['extractions']:
    raw = (P/'dependencies'/row['file']).read_bytes()
    assert sha(raw) == row['sha256']
    start = source.index(row['start_marker'].encode())
    end = source.index(row['end_marker'].encode(),start+1) if 'end_marker' in row else len(source)
    expected = source[start:end]
    assert raw == expected, row['file']+' is not the exact complete module substring'
    extracted.append({'file':row['file'],'start':start,'end':end,'sha256':sha(raw)})

receipt = {'observed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
           'statement_sha256':sha(statement),'proof_sha256':sha(proof),
           'core_sha256':sha(core),'modules':modules,'inter_module_text':gaps,
           'historical_extraction_source_sha256':sha(source),'extractions':extracted,
           'scope':'Exact draft assembly and original complete-module byte binding only; no mathematical verdict or dispatch claim'}
out=D/'DRAFT_ASSEMBLY_AUDIT_001.json'
if out.exists():
    raise SystemExit('Receipt already exists; inspect rather than overwrite')
out.write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'receipt':str(out),'modules':len(modules),'exact_extractions':len(extracted),'inter_module_text':gaps},ensure_ascii=False,indent=2))

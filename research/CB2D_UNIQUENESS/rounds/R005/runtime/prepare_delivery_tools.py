"""Prepare, but do not execute, the existing isolated publication workflow for R005."""
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

R = Path(__file__).resolve().parent
OLD = R.parents[1] / 'R004' / 'runtime'
assert OLD.is_dir()
TASK = '3211eaaa6a287d20c820cb15e80181d4aa9da02c'
BASE = 'c66cf34a1c866971627fbbf57b34439e2fb70628'
records = []

def replace_once(text, old, new):
    assert text.count(old) == 1, (old, text.count(old))
    return text.replace(old, new)

for name in ['prepare_publication.py', 'publish_research.py', 'remote_delivery.py', 'remote_readback.py']:
    source = OLD / name
    data = source.read_bytes()
    text = data.decode('utf-8').replace('\r\n', '\n').replace('R004', 'R005').replace('r004', 'r005')
    text = text.replace('root/cb2d-r005-20261016', 'root/cb2d-r005-20261017')
    if name == 'prepare_publication.py':
        text = text.replace("'NEW_PROBE.md'", "'MATHEMATICAL_TARGETS.md'")
        text = replace_once(text, "if path.is_file():\n        copy(path, ROUND/'input/native'/path.relative_to(G/'input'))", "if path.is_file() and 'sources' not in path.relative_to(G/'input').parts:\n        copy(path, ROUND/'input/native'/path.relative_to(G/'input'))")
        text = text.replace("'papers','literature','__pycache__'", "'papers','literature','sources','__pycache__'")
        text = text.replace("name.startswith(('read_','dlmf_'))", "name.startswith(('read_','dlmf_','primary_'))")
        text = replace_once(text, "runtime_names = {", "runtime_names = {\n    'INPUT_BINDING.json','BOOTSTRAP_VERIFICATION.json','BRANCH_CREATE_REQUEST.json',\n    'BRANCH_CREATE_RETURN.json','CHECKOUT_BYTE_RESOLUTION.json','FIXED_FETCH_ACTUAL_RETURN.json',\n    'INITIAL_BINDING_AND_OWNED_PROCESS_READ.json','RUNTIME_ADAPTER_PROVENANCE.json',\n    'HORIZON_DOCTOR_ADAPTER.json','SOURCE_REQUEST_001_ACQUISITION_REQUEST.json',\n    'SUPERVISOR_READING_AND_SCOPE.json','SUPERVISOR_READING_CONTINUED.json',\n    'prepare_delivery_tools.py','record_supervisor_reading.py','recover_public_web_receipt.py',\n    'acquire_source_request_001.py','remote_readback.py',\n    'preflight.py','finish_preflight.py',")
        text = text.replace("'Exact R003 local native memory continuation snapshot, unchanged'", "'Exact R004 local native memory continuation snapshot, unchanged'")
        text = text.replace("'SOURCE_ADDITIONS.jsonl'", "'SOURCE_ADDITIONS.jsonl','ADDITIONAL_SOURCE_INDEX_001.json'")
        text = text.replace('bc186502cd5b1e35e47640b0dc34d61cc6199ba6', BASE)
        text = text.replace('d3c06eb9eb2349042485f9e02015217bec8db181', TASK)
        text = replace_once(text, "'preflight_commit': '7660904718584a70fe44cb3483a11e433e9b2e9d',", "'preflight_commit': None,\n    'preflight_note': 'R005 fixed inputs were already in the task commit; execution is published only after the research checkpoint.',")
    elif name == 'publish_research.py':
        text = text.replace('7660904718584a70fe44cb3483a11e433e9b2e9d', TASK)
        text = replace_once(text, "input_paths = (R / 'PREFLIGHT_PATHS.txt').read_text(encoding='utf-8').splitlines()\nassert len(input_paths) == 33", "input_paths = [PREFIX + name for name in ['TASK.md','MATHEMATICAL_TARGETS.md','MANIFEST.json']]\nassert len(input_paths) == 3")
        text = text.replace('preserve actual source-action proofs and unresolved branch limits', 'preserve independently audited corner exclusion and unresolved mixed-source obligation')
    dest = R / name
    out = text.encode('utf-8')
    if dest.exists():
        assert dest.read_bytes() == out, 'Existing prepared file differs: ' + str(dest)
    else:
        dest.write_bytes(out)
    records.append({'source': str(source), 'source_sha256': hashlib.sha256(data).hexdigest(),
                    'prepared_path': name, 'prepared_sha256': hashlib.sha256(out).hexdigest()})

(R / 'DELIVERY_TOOL_PREPARATION.json').write_text(json.dumps({
    'prepared_at_utc': datetime.now(timezone.utc).isoformat(),
    'status': 'PREPARED_NOT_EXECUTED', 'files': records,
    'scope': 'Only new R005 scripts. No commit, push, staging, pause, or old-file mutation.',
    'preparation_note': 'First preparation wrote prepare_publication.py then stopped at a CRLF-sensitive replacement assertion in publish_research.py. New script source decoding was corrected to LF; the existing prepared file is checked byte-identical, not silently replaced.'
}, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
print(json.dumps({'prepared': [r['prepared_path'] for r in records], 'publication_executed': False}))

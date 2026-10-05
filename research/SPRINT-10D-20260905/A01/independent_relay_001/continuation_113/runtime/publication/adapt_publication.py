"""Stage literals only in the existing private additive publication flow."""
from pathlib import Path
import hashlib, json
H = Path(__file__).resolve().parent
OLD = H.parents[2] / 'continuation_112/runtime/publication'
BASE = 'eac923c9d14d15485c5b3537ae128502d3cd7ca2'
rows = []
for name in ('c112_contract.py', 'publish_stage.py', 'inspect_and_bind_current_whitespace.py', 'curate_stage.py'):
    src = OLD / name
    raw = src.read_bytes()
    s = raw.decode('utf-8')
    if name == 'publish_stage.py':
        previous = "old_tail='<!-- A01-C111-T -->\\nC111: #89; CB/SC UNRESOLVED.'"
        assert s.count(previous) == 1
        s = s.replace(previous, "old_tail='__PREVIOUS_PR_TAIL__'")
    s = s.replace('857275ddc587476f7c5d1e0b0cca7c0084ee7902', BASE)
    s = s.replace('C112', 'C113').replace('c112', 'c113')
    s = s.replace('continuation_112', 'continuation_113').replace('T017', 'T018').replace('stage112.index', 'stage113.index')
    if name == 'publish_stage.py':
        s = s.replace("old_tail='__PREVIOUS_PR_TAIL__'", "old_tail='<!-- A01-C112-T -->\\nC112: #89; CB/SC UNRESOLVED.'")
        s = s.replace('Archive C113 actual chart renewal and protected continuation research', 'Archive C113 joint zero-control tube certification research')
    dst = H / name.replace('c112', 'c113')
    assert not dst.exists(), str(dst)
    dst.write_bytes(s.encode('utf-8'))
    rows.append({'source': str(src), 'source_sha256': hashlib.sha256(raw).hexdigest(),
                 'destination': dst.name, 'destination_sha256': hashlib.sha256(dst.read_bytes()).hexdigest()})
(H / 'HELPER_ADAPTATION.json').write_text(json.dumps({
    'schema': 'c113-stage-only-publication-adaptation-v1', 'baseline': BASE,
    'adapted': rows, 'old_sources_changed': False, 'platform_or_policy_changed': False,
    'Git_or_API_mutations': False, 'current_adjudication_required': True
}, indent=2) + '\n', encoding='utf-8', newline='\n')
print(json.dumps({'stage': 'C113', 'adapted': len(rows), 'Git_or_API_mutations': False}))

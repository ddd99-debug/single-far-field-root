"""Compare fresh replay with the submitted certificate, without prior verdicts."""
from pathlib import Path
import json
import re

base = Path(__file__).resolve().parent
prompt = (base.parent / 'prompt.md').read_text(encoding='utf-8')
comparisons = []
for supplied, replay in [('complex_dipole_certificate.json', 'complex_dipole_certificate_replay.json'), ('exact_angular_checks.json', 'exact_angular_checks.json')]:
    pattern = r'^# Complete accompanying file: ' + re.escape(supplied) + r'\s*\n\s*```text\n(.*?)\n```'
    match = re.search(pattern, prompt, re.MULTILINE | re.DOTALL)
    assert match is not None
    original = json.loads(match.group(1))
    fresh = json.loads((base / replay).read_text(encoding='utf-8'))
    assert original == fresh, supplied
    comparisons.append({'submitted': supplied, 'replay': replay, 'json_value_equal': True})
result = {'comparisons': comparisons, 'scope': 'Semantic JSON comparison against supplied artifacts; no prior verifier result was read.'}
(base / 'replay_comparison.json').write_text(json.dumps(result, indent=2) + '\n', encoding='utf-8')
print(json.dumps(result, indent=2))

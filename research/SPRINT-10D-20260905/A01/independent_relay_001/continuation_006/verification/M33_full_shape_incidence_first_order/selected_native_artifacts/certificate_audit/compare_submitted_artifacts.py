"""Compare the two submitted file artifacts; do not split/evaluate proof text."""
import hashlib
import json
from pathlib import Path
import re

root = Path(__file__).resolve().parent
prompt = root.parent / 'prompt.md'
text = prompt.read_text(encoding='utf-8')

def artifact(name, language):
    pattern = r'^# Complete accompanying file: ' + re.escape(name) + r'\s*\n\n```' + language + r'\n(.*?)\n```'
    matches = re.findall(pattern, text, flags=re.MULTILINE | re.DOTALL)
    assert len(matches) == 1, (name, len(matches))
    return matches[0]

submitted_code = artifact('certify_complex_dipole.py', 'python')
submitted_certificate_text = artifact('complex_dipole_certificate.json', 'text')
recreated_code = (root / 'certify_complex_dipole.py').read_text(encoding='utf-8')
replayed = json.loads((root / 'replayed_certificate.json').read_text(encoding='utf-8'))
submitted_certificate = json.loads(submitted_certificate_text)
assert submitted_code.rstrip('\n') == recreated_code.rstrip('\n')
assert submitted_certificate == replayed
assert all(x['inverse_row_sum_enclosures'] == y['inverse_row_sum_enclosures'] for x, y in zip(submitted_certificate['blocks'], replayed['blocks']))
report = {
    'prompt_sha256': hashlib.sha256(prompt.read_bytes()).hexdigest(),
    'recreated_script_matches_submitted_fenced_source': True,
    'script_comparison_normalization': 'Universal newlines and terminal newline only.',
    'entire_certificate_structurally_equal_to_submitted_JSON': True,
    'all_128_row_bound_strings_exactly_equal': True,
    'root_bracket_strings_exactly_equal': True,
    'replayed_certificate_sha256': hashlib.sha256((root / 'replayed_certificate.json').read_bytes()).hexdigest(),
    'critical_errors': [],
    'gaps': [],
}
(root / 'submitted_certificate.json').write_text(submitted_certificate_text + '\n', encoding='utf-8')
(root / 'artifact_comparison.json').write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
print(json.dumps(report, indent=2))

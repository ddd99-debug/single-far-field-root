"""Exact certificate/source comparison against the saved user input.

This extracts only the supplied computational artifacts for literal comparison.
It does not split the proof into mathematical items or perform proof reasoning.
"""
from pathlib import Path
import hashlib
import json

out = Path(__file__).resolve().parent
prompt = (out.parent / 'prompt.md').read_text(encoding='utf-8')

def supplied_artifact(name, fence):
    marker = '# Complete accompanying file: ' + name
    begin = prompt.index(marker)
    begin = prompt.index('```' + fence, begin) + len('```' + fence)
    end = prompt.index('\n```', begin)
    return prompt[begin:end].lstrip('\n').rstrip() + '\n'

source = supplied_artifact('certify_complex_dipole.py', 'python')
supplied = supplied_artifact('complex_dipole_certificate.json', 'text')
supplied_replay = supplied_artifact('CERTIFICATE_REPLAY.certificate.json', 'text')
(out / 'supplied_exact_certify_complex_dipole.py').write_text(source, encoding='utf-8')
(out / 'supplied_exact_complex_dipole_certificate.json').write_text(supplied, encoding='utf-8')
(out / 'supplied_exact_CERTIFICATE_REPLAY.certificate.json').write_text(supplied_replay, encoding='utf-8')
actual = json.loads((out / 'certificate_replay.json').read_text(encoding='utf-8'))
expected = json.loads(supplied)
expected_replay = json.loads(supplied_replay)
local_source = (out / 'certify_complex_dipole.py').read_text(encoding='utf-8').rstrip() + '\n'
checks = {
    'exact_transcribed_source_equal_after_newline_normalization': source == local_source,
    'full_replay_json_equals_supplied_original': actual == expected,
    'full_replay_json_equals_supplied_replay': actual == expected_replay,
    'all_128_inverse_row_strings_equal_supplied_original': all(actual['blocks'][b]['inverse_row_sum_enclosures'] == expected['blocks'][b]['inverse_row_sum_enclosures'] for b in (0, 1)),
    'all_four_rational_endpoints_equal': all(actual[r][k] == expected[r][k] for r in ('root_a','root_b') for k in ('left','right')),
}
result = {
    'status': 'MATCH' if all(checks.values()) else 'MISMATCH',
    'checks': checks,
    'source_normalized_sha256': hashlib.sha256(source.encode('utf-8')).hexdigest(),
    'comparison_scope': 'Complete JSON object equality, all 128 row strings, all four rational endpoints, and exact supplied Python source after trailing-newline normalization.',
    'verifier_transcription_note': 'The earlier hand-copied representative at even row index2 omitted digits 23. It was corrected against the original user text; the initial representative and comparison remain preserved as transcription_v1. This was not a source or certificate error.',
}
(out / 'full_replay_comparison.json').write_text(json.dumps(result, indent=2) + '\n', encoding='utf-8')
print(json.dumps(result, indent=2))

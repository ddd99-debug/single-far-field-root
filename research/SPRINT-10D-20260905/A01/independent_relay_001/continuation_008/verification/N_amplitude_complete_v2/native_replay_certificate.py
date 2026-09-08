"""Replay only the embedded executable certificate; do not segment the proof.

Uses the installed Python and its standard library. The submitted prompt is
read-only. All fresh certificate artifacts are confined to audit_replay/.
"""
from pathlib import Path
from fractions import Fraction as F
import hashlib
import json
import subprocess
import sys

base = Path(__file__).resolve().parent
prompt_path = base / 'prompt.md'
prompt = prompt_path.read_text(encoding='utf-8')
start_marker = '```python\n'
start = prompt.index(start_marker) + len(start_marker)
end = prompt.index('\n```', start)
source = prompt[start:end] + '\n'
output_marker = 'Actual preserved output:\n\n```json\n'
output_start = prompt.index(output_marker) + len(output_marker)
output_end = prompt.index('\n```', output_start)
expected = json.loads(prompt[output_start:output_end])
replay = base / 'audit_replay'
replay.mkdir(exist_ok=True)
source_path = replay / 'sphere_exact_v2.py'
source_path.write_text(source, encoding='utf-8', newline='\n')
completed = subprocess.run([sys.executable, str(source_path)], cwd=replay,
                           capture_output=True, text=True, check=False)
(replay / 'stdout.log').write_text(completed.stdout, encoding='utf-8')
(replay / 'stderr.log').write_text(completed.stderr, encoding='utf-8')
assert completed.returncode == 0, completed.stderr
actual = json.loads((replay / 'sphere_exact_v2_raw.json').read_text(encoding='utf-8'))
assert actual == expected, 'Fresh result differs from supplied certificate.'

# Independently expose the exact unrounded intervals used by the certificate.
namespace = {'__file__': str(source_path), '__name__': 'certificate_audit',
             'print': lambda *args, **kwargs: None}
exec(compile(source, str(source_path), 'exec'), namespace)
assert namespace['tail'] == F(81, 1146880)
assert namespace['ratio'] == F(81, 550)
lower, upper = namespace['derivative']
assert F(368889621, 10**9) <= lower <= upper <= F(369172127, 10**9)
assert lower > F(1, 3)
assert F(368889621, 10**9) > F(1, 3)
assert namespace['b2'][0] > 0
assert namespace['b3'][0] > namespace['b2'][1]
assert namespace['b3'][0] > F(1, 2)
evidence = {
    'interpreter': sys.executable,
    'python_version': sys.version,
    'source': 'Verbatim Python code block in the submitted prompt.md',
    'prompt_sha256': hashlib.sha256(prompt_path.read_bytes()).hexdigest(),
    'replayed_source_sha256': hashlib.sha256(source_path.read_bytes()).hexdigest(),
    'exit_code': completed.returncode,
    'fresh_output_matches_every_preserved_json_field': actual == expected,
    'unrounded_b2': [str(v) for v in namespace['b2']],
    'unrounded_b3': [str(v) for v in namespace['b3']],
    'unrounded_real_prefix': [str(v) for v in namespace['real_prefix']],
    'unrounded_derivative_enclosure': [str(lower), str(upper)],
    'tail_exact': str(namespace['tail']),
    'tail_first_ratio': str(namespace['ratio']),
    'displayed_lower_bound': '368889621/1000000000',
    'displayed_upper_bound': '369172127/1000000000',
    'exact_lower_margin_above_one_third': str(lower - F(1, 3)),
    'all_replay_checks_passed': True,
    'scope': 'Finite exact arithmetic only; analytic tail and physical identity audited separately.'
}
(replay / 'replay_comparison.json').write_text(json.dumps(evidence, indent=2) + '\n', encoding='utf-8')
print(json.dumps({k: evidence[k] for k in ['exit_code',
    'fresh_output_matches_every_preserved_json_field', 'tail_exact',
    'tail_first_ratio', 'displayed_lower_bound', 'displayed_upper_bound',
    'all_replay_checks_passed']}, indent=2))

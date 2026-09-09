"""Compare independently replayed certificate against explicitly transcribed supplied values.

This checks all four rational endpoints, both ball strings and selected inverse
row strings. The finite inverse itself was independently verified in the replay;
this script does not claim a bytewise comparison of all 128 supplied row strings.
"""
from pathlib import Path
import json
import sys
import flint

out = Path(__file__).resolve().parent
actual = json.loads((out / 'certificate_replay.json').read_text(encoding='utf-8'))
expected = json.loads((out / 'supplied_certificate_representatives.json').read_text(encoding='utf-8'))
checks = []
for root in ('root_a', 'root_b'):
    for endpoint in ('left', 'right'):
        checks.append({'location': root + '.' + endpoint, 'equal': actual[root][endpoint] == expected[root][endpoint]})
for field in ('a_ball', 'b_ball'):
    checks.append({'location': field, 'equal': actual[field] == expected[field]})
for item in expected['representative_rows']:
    block, row = item['block'], item['row']
    av = actual['blocks'][block]['inverse_row_sum_enclosures'][row]
    checks.append({'location': f'blocks[{block}].rows[{row}]', 'equal': av == item['value'], 'actual': av, 'supplied': item['value']})
for block in (0, 1):
    checks.append({'location': f'blocks[{block}].row_count', 'equal': len(actual['blocks'][block]['inverse_row_sum_enclosures']) == 64})
result = {'status': 'MATCH' if all(c['equal'] for c in checks) else 'MISMATCH', 'scope': 'Four endpoints, two root balls, ten representative inverse row strings, and both full row counts; not all-row byte comparison.', 'checks': checks, 'environment': {'executable': sys.executable, 'python': sys.version, 'optimize': sys.flags.optimize, 'flint_version': flint.__version__}}
(out / 'replay_comparison.json').write_text(json.dumps(result, indent=2) + '\n', encoding='utf-8')
print(json.dumps(result, indent=2))

"""Check the disclosed old raw-table correction against our own regenerated rows.

Run only through pharos compute DEFAULT. The old source and both earlier
computations are read-only. No author program is imported or executed.
"""
import ast
import hashlib
import json
import re
import sys
from pathlib import Path
from sympy.polys.rings import ring
from sympy.polys.domains import QQ

sys.setrecursionlimit(20000)
ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'computation/a_remainder_01_old_table_check'
OUT.mkdir(exist_ok=False)
OLD = ROOT / 'stages/20261013T170103Z/authors/A/round07/WHOLE_PERIODIC_TRANSFER.md'
OWN = ROOT / 'computation/a_remainder_01_check/GENERATED.json'
body = OLD.read_text()
generated_strings = json.loads(OWN.read_text())

def take_table(section):
    return {m.group(1): m.group(2) for m in re.finditer(
        r'^(E\d+|W\d+|B\d+) = (.+)$', section, re.M)}

old_strings = {}
for start, stop, labels, order in (
    ('## Complete third source e8 through e3', '## Complete second source g6 through g1', ('E',), 3),
    ('## Complete second source g6 through g1', '## Raw third-source wall/bulk coefficient certificate', ('E',), 2),
    ('## Raw third-source wall/bulk coefficient certificate', '## Raw second-source wall/bulk coefficient certificate', ('W', 'B'), 3),
    ('## Raw second-source wall/bulk coefficient certificate', '## Final FI, FC coefficient expressions', ('W', 'B'), 2),
):
    section = body.split(start, 1)[1].split(stop, 1)[0]
    values = take_table(section)
    for key, value in values.items():
        assert key[0] in labels
        old_strings[key[0] + str(order), int(key[1:])] = value
assert len(old_strings) == 36

strings = list(old_strings.values()) + [v for d in generated_strings.values() for v in d.values()]
names = sorted({'tauInv'} | {node.id for s in strings for node in ast.walk(ast.parse(s.replace('^', '**'), mode='eval')) if isinstance(node, ast.Name)})
R, *gens = ring(','.join(names), QQ)
env = dict(zip(names, gens))
ix = {s: j for j, s in enumerate(names)}

def canonical(p):
    dd = {}
    for mon, cf in p.items():
        mm = list(mon)
        cut = min(mm[ix['tau']], mm[ix['tauInv']])
        mm[ix['tau']] -= cut
        mm[ix['tauInv']] -= cut
        mm = tuple(mm)
        dd[mm] = dd.get(mm, QQ.zero) + cf
    return R.from_dict({m: c for m, c in dd.items() if c})

def invert(p):
    assert len(p) == 1
    mon, cf = next(iter(p.items()))
    q = R(1 / cf)
    for j, power in enumerate(mon):
        if power:
            assert names[j] in ('tau', 'tauInv')
            q *= env['tauInv' if names[j] == 'tau' else 'tau'] ** power
    return q

def parse(s):
    def visit(n):
        if isinstance(n, ast.Constant):
            assert isinstance(n.value, int)
            return R(n.value)
        if isinstance(n, ast.Name): return env[n.id]
        if isinstance(n, ast.UnaryOp):
            assert isinstance(n.op, (ast.USub, ast.UAdd))
            value = visit(n.operand)
            return -value if isinstance(n.op, ast.USub) else value
        assert isinstance(n, ast.BinOp)
        lhs = visit(n.left)
        if isinstance(n.op, ast.Pow):
            power = ast.literal_eval(n.right)
            assert isinstance(power, int)
            return lhs ** power if power >= 0 else invert(lhs) ** (-power)
        rhs = visit(n.right)
        if isinstance(n.op, ast.Add): return lhs + rhs
        if isinstance(n.op, ast.Sub): return lhs - rhs
        if isinstance(n.op, ast.Mult): return lhs * rhs
        if isinstance(n.op, ast.Div): return lhs * invert(rhs)
        raise TypeError(ast.dump(n))
    return canonical(visit(ast.parse(s.replace('^', '**'), mode='eval').body))

old = {key: parse(value) for key, value in old_strings.items()}
own = {label: {int(p): parse(value) for p, value in row.items()} for label, row in generated_strings.items()}
correction = env['a'] * env['e'] * (env['u'] ** 2 - env['tau'] ** 2) * env['K0'] / 2
differences = {}
corrected_residuals = {}
for key, old_value in old.items():
    label, p = key
    difference = canonical(own[label].get(p, R.zero) - old_value)
    expected = correction if key == ('W3', 3) else -correction if key == ('B3', 3) else R.zero
    differences[f'{label}_{p}'] = str(difference)
    corrected_residuals[f'{label}_{p}'] = str(canonical(difference - expected))

sum_residuals = {}
for order, lo, hi in ((2, 1, 6), (3, 3, 8)):
    for p in range(lo, hi + 1):
        sum_residuals[f'E{order}_{p}'] = str(canonical(old[f'W{order}', p] + old[f'B{order}', p] - own[f'E{order}'].get(p, R.zero)))

result = {
    'status': 'DISCLOSED_OLD_RAW_CORRECTION_CHECKED',
    'advice_only': True,
    'native_verified': False,
    'old_original_all_zero': all(x == '0' for x in differences.values()),
    'corrected_all_zero': all(x == '0' for x in corrected_residuals.values()),
    'combined_all_zero': all(x == '0' for x in sum_residuals.values()),
    'raw_comparisons': len(differences),
    'combined_comparisons': len(sum_residuals),
    'nonzero_original_differences': {k: v for k, v in differences.items() if v != '0'},
    'old_sha256': hashlib.sha256(OLD.read_bytes()).hexdigest(),
    'own_generated_sha256': hashlib.sha256(OWN.read_bytes()).hexdigest(),
}
(OUT / 'RESULT.json').write_text(json.dumps(result, indent=2) + '\n')
(OUT / 'RESIDUALS.json').write_text(json.dumps({'raw_differences': differences, 'corrected_residuals': corrected_residuals, 'combined_residuals': sum_residuals}, indent=2) + '\n')
print(json.dumps(result, indent=2), flush=True)
assert result['old_original_all_zero'] is False
assert result['corrected_all_zero'] and result['combined_all_zero']
assert set(result['nonzero_original_differences']) == {'W3_3', 'B3_3'}
assert result['old_sha256'] == 'bfa8ffd33af39ac437b480677329ed1ad7f2117ab23bd979355f00e6d3d78a91'

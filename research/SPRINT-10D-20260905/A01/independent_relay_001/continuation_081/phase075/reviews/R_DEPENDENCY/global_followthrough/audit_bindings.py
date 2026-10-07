"""Read-only source binding and exact rational checks; no full vortex replay."""
from pathlib import Path
from fractions import Fraction as F
import hashlib, json, re

BASE = Path('results/c018_original/C018_NATIVE_LEAD_001')
OUT = BASE/'phase_075/reviews/R_DEPENDENCY/global_followthrough'
old = BASE/'phase_013'
pv = (old/'PV.md').read_text(encoding='utf-8')
embedded_source = re.search(r'```python\n(.*?)\n```', pv, re.S).group(1)
embedded_output = json.loads(re.search(r'```json\n(.*?)\n```', pv, re.S).group(1))
actual_output = json.loads((old/'c2.json').read_text(encoding='utf-8'))
response = json.loads((old/'respv.json').read_text(encoding='utf-8'))['structuredContent']
checks = []
def check(name, condition):
    checks.append({'name':name, 'pass':bool(condition)})
    assert condition, name

check('PV embedded certificate equals cert2.py after newline normalization',
      embedded_source.strip() == (old/'cert2.py').read_text(encoding='utf-8').strip())
check('PV embedded output equals retained c2.json', embedded_output == actual_output)
check('historical response statement exactly binds SV.md',
      response['statement'].strip() == (old/'SV.md').read_text(encoding='utf-8').strip())
check('SV and earlier S2 statements are byte identical', (old/'SV.md').read_bytes() == (old/'S2.md').read_bytes())
check('PV and earlier P2 proofs are distinct bytes', (old/'PV.md').read_bytes() != (old/'P2.md').read_bytes())

a, b = map(F, actual_output['Jacobian_mid'][0])
c, d = map(F, actual_output['Jacobian_mid'][1])
det = a*d-b*c
error = F('1.949e-7')
det_error = error*(abs(a)+abs(b)+abs(c)+abs(d))+2*error*error
variation = 12*(2*error+8*440*F('1e-8')/F('0.05')**2)
check('stored determinant equals independent exact determinant', det == F(actual_output['determinant_of_exact_decimal_Jacobian']))
check('full center Jacobian determinant has positive lower bound', det-det_error > 0)
check('normalized derivative variation less than 0.17', variation < F('0.17'))
check('whole square boundary error below square radius', F(actual_output['total_boundary_error_after_inverse']) < F(actual_output['winding_square_radius']))
check('even complete infinite inverse contraction below one half', F(actual_output['even']['inverse_contraction_sum']) < F(1,2))
check('odd complete infinite inverse contraction below one half', F(actual_output['odd']['inverse_contraction_sum']) < F(1,2))

paths = [
 'phase_075/tasks/B2/global_followthrough/PROOF.md',
 'phase_075/tasks/B2/global_followthrough/RESULT.md',
 'phase_075/tasks/B2/global_followthrough/FAILED_ATTEMPTS.md',
 'phase_075/tasks/B2/global_followthrough/STATE_DELTA.json',
 'phase_075/tasks/B2/global_followthrough/DEPENDENCY_GRAPH.mmd',
 'phase_075/tasks/B2/global_followthrough/check.py',
 'phase_075/tasks/B2/global_followthrough/CHECK.json',
 'phase_075/tasks/B4/STATEMENT.md',
 'phase_075/tasks/B4/PROOF.md',
 'phase_075/tasks/B4/CARRYING_FOUNDATIONS.md',
 'phase_051/S.md', 'phase_051/P.md',
 'phase_013/S.md', 'phase_013/P.md',
 'phase_013/SV.md', 'phase_013/PV.md', 'phase_013/S2.md', 'phase_013/P2.md',
 'phase_013/cert2.py', 'phase_013/c2.json', 'phase_013/respv.json',
]
sources = [{'path':str(BASE/p).replace('\\','/'), 'sha256':hashlib.sha256((BASE/p).read_bytes()).hexdigest()} for p in paths]
result = {'scope':'Source identity and exact stored-bound checks only; not a new N=128 infinite certificate or native verification',
          'checks':checks, 'all_checks_pass':all(x['pass'] for x in checks),
          'derivative_variation_exact':str(variation),
          'determinant_lower_bound_exact':str(det-det_error), 'sources':sources}
(OUT/'DEPENDENCY_BINDINGS.json').write_text(json.dumps(result, indent=2)+'\n', encoding='utf-8')
print(json.dumps(result, indent=2))

from pathlib import Path
from fractions import Fraction as F
import ast,json,hashlib
P=Path(__file__).resolve().parent
B=json.loads((P/'ENDPOINT_BUDGET.json').read_text())
C=json.loads((P/'CUMULATIVE_COSTS.json').read_text())
T=json.loads((P/'CONTACT_TEST.json').read_text())
def val(x):return F(int(x['numerator']),int(x['denominator']))
checks={'endpoint_all_checks':all(B['checks'].values()),'contact_all_checks':all(T['checks'].values()),
 'L_lt_1726281':val(B['full_response_L'])<1726281,
 'T_gt_15_15340273367':val(B['trial_norm_lower'])>F('15.15340273367'),
 'E_lt_0_000085553':val(B['whole_wall_old_error_bound'])<F('.000085553'),
 'zero_cost_gt_8_778e_6':val(B['necessary_C1_departure_for_zero'])>F('.000008778'),
 'residual_gt_13_427':val(B['full_actual_residual_lower_at_test'])>F('13.427'),
 'C0_claim':val(C['total']['C0']['lower'])>F('2.52246961330') and val(C['total']['C0']['upper'])<F('2.52246961545'),
 'C1_claim':val(C['total']['C1']['lower'])>F('4.05495383017') and val(C['total']['C1']['upper'])<F('4.05496907049'),
 'C2_exact':val(C['total']['C2']['lower'])==val(C['total']['C2']['upper'])==F('15.3590762352150148')}
for source in P.glob('*.py'):ast.parse(source.read_text())
checks['sources_parse']=True
old=P.parents[2]/'phase_074'
deps=['SUBMITTED_STATEMENT_REQ2.md','SUBMITTED_PROOF_REQ2.md','UPDATED_FINITE_RESPONSE.json.review_fixture.json','UPDATED_WHOLE_TRACE_CERTIFICATE.json','FINITE_ALL_ANGLE_NORMS_CERTIFICATE.json','sources/Stefanov_Uhlmann_obst.txt']
output={'checks':checks,'all_pass':all(checks.values()),'dependency_sha256':{n:hashlib.sha256((old/n).read_bytes()).hexdigest() for n in deps},'scope':'Author exact arithmetic/integrity check; not independent verification.'}
(P/'FINAL_CHECKS.json').write_text(json.dumps(output,indent=2))
manifest=[]
for f in sorted(P.iterdir()):
 if f.is_file() and f.name not in ['CHECKSUMS.sha256','FINAL_CHECKS_RUN.txt']:
  manifest.append(hashlib.sha256(f.read_bytes()).hexdigest()+'  '+f.name)
(P/'CHECKSUMS.sha256').write_text('\n'.join(manifest)+'\n')
print(json.dumps(output,indent=2))
assert all(checks.values())

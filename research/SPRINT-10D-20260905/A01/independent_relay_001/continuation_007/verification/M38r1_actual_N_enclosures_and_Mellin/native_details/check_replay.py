"""Check fresh source-bound output and audit the finite-system residuals."""
from pathlib import Path
import contextlib, hashlib, json, runpy, shutil
from flint import arb, acb, ctx

BASE=Path(__file__).resolve().parent
REPLAY=BASE/'replay'
DIAG=BASE/'finite_residual_diagnostics'
DIAG.mkdir(exist_ok=True)
ctx.prec=2048
actual=json.loads((REPLAY/'actual_N_interval_evaluation_v3.json').read_text())
supplied=json.loads((REPLAY/'supplied_actual_N_interval_evaluation_v3.json').read_text())
def without_timestamp(obj): return {k:v for k,v in obj.items() if k!='timestamp_utc'}
assert without_timestamp(actual)==without_timestamp(supplied)
for name in ['complex_dipole_certificate.json','exact_angular_checks.json']:
    assert json.loads((REPLAY/name).read_text())==json.loads((REPLAY/('supplied_'+name)).read_text())
rows={r['degree']:r for r in actual['rows']}
v=lambda degree,key: arb(rows[degree][key])
ratio=-v(75,'tau_real')*v(75,'q_a_infinite')/v(75,'q_b_infinite')
assert -1<ratio<0
assert v(75,'q_a_infinite')>0 and v(75,'q_b_infinite')>0 and v(75,'tau_real')>0
assert v(77,'phase_normalized_n')>0 and v(79,'phase_normalized_n')<0
for degree,power in [(40,41),(60,70),(80,102)]:
    assert abs(v(degree,'forced_C_l_infinite'))>arb(10)**power
angular_norm=(4*arb.pi()*80*81/161).sqrt()
norm_floor=abs(v(80,'forced_C_l_infinite'))*angular_norm
assert angular_norm>10 and norm_floor>arb(10)**103
assert arb(actual['error_bounds']['eps_S'])<arb('4.087e-96')
assert arb(actual['error_bounds']['eps_linear'])<arb('2.018e-82')

# Run unchanged source in a separate diagnostics destination to retain the
# preceding fresh run verbatim and expose its full ball vectors for checking.
source=DIAG/'actual_N_interval_evaluation_v3.py'
if source.exists(): raise FileExistsError(source)
shutil.copyfile(REPLAY/source.name,source)
with (DIAG/'diagnostic_run.stdout.log').open('w',encoding='utf-8') as log:
    with contextlib.redirect_stdout(log):
        env=runpy.run_path(str(source))
S,tau,dd,delta,rr=[env[k] for k in ('S','tau','dd','delta','rr')]
residuals=[]
for j in range(2,130):
    e=tau[j]-tau[j-2].conjugate()
    rhs=(rr[j-2]-rr[j])/e
    value=(1+dd[j]*delta[j]/e+dd[j-2]*delta[j-2]/e)*S[j]
    if j>=4: value-=dd[j-2]*delta[j-2]/e*S[j-2]
    if j+2<=129: value-=(1+dd[j])*delta[j]/e*S[j+2]
    residual=value-rhs
    assert residual.contains(0)
    residuals.append({'degree':j,'residual_ball':str(residual),'contains_zero':True})
(DIAG/'finite_residuals.json').write_text(json.dumps({'scope':'Finite ball residual consistency check; existence and enclosure rest on Acb verified solve and inverse, not on small residual alone. The exact finite principal solution extended by zero has exactly zero residual on F by definition.','rows':residuals},indent=2)+'\n',encoding='utf-8')
result={'all_three_outputs_match_supplied':True,'timestamp_excluded_only_for_v3':True,
        'v3_source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),
        'finite_residual_rows':len(residuals),'degree75_contribution_ratio':str(ratio),
        'm77':str(v(77,'phase_normalized_n')),'m79':str(v(79,'phase_normalized_n')),
        'C40':str(v(40,'forced_C_l_infinite')),'C60':str(v(60,'forced_C_l_infinite')),
        'C80':str(v(80,'forced_C_l_infinite')),'angular_norm80':str(angular_norm),
        'necessary_L2_bound_ball':str(norm_floor),'strict_L2_gt_1e103':True,
        'scope':'Finite numerical certificate checks only; the infinite-tail analytic proof is audited separately.'}
(BASE/'replay_checks.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
print(json.dumps(result,indent=2))

"""Independent full-measure integral checks of the exact unbounded zero wall.
The all-point proof is spectral Green/lens analysis, not these finite values.
"""
from pathlib import Path
from flint import arb,acb,fmpq,ctx
import json,argparse
ctx.prec=256
out=Path(__file__).resolve().parent
p=argparse.ArgumentParser();p.add_argument('--output',default='PARABOLOID_INTEGRALS.json');args=p.parse_args()
if Path(args.output).name!=args.output:raise ValueError('Fresh simple filename required')
dest=out/args.output
if dest.exists():raise FileExistsError(dest)
cert=json.loads((out/'GRAPH_CHECKS.json').read_text())['eigenfunction']
lo,hi=fmpq(cert['lambda_left']),fmpq(cert['lambda_right'])
lam=arb(arb((lo+hi)/2),arb((hi-lo)/2))
normal=arb(cert['radial_derivative_at_one']);T=80
tail=4*arb(-T).exp();factor=-2*arb.pi()*normal
records=[]
for r,z,dz in [(0,0,0),(1,1,0),(2,4,0),(0,fmpq(1,4),0),(0,0,1)]:
    def fun(t,analytic):
        sec=1/t.cosh(); th=t.tanh()
        value=sec*(acb(0,1)*((arb(z)-arb(fmpq(1,4)))*th-lam*t)).exp()*(r*sec).bessel_j(0)
        if dz:value*=acb(0,1)*th
        return value
    finite=acb.integral(fun,-T,T,abs_tol=arb('1e-31'),rel_tol=arb('1e-31'),eval_limit=500000)
    whole=factor*(finite+acb(arb(0,tail),arb(0,tail)))
    assert whole.is_finite()
    if dz or z==fmpq(1,4): assert not whole.contains(0)
    else: assert whole.contains(0)
    records.append({'r':str(r),'z':str(z),'z_derivative_order':dz,'finite_integral':str(finite),
                    'whole_field_enclosure':whole.str(35),'contains_zero':whole.contains(0)})
report={'precision_bits':ctx.prec,'tau_cutoff':T,'absolute_integral_tail_bound':tail.str(35),
 'bound_proof':'For real tau, |J0(r sech tau)|<=1, |exp phase|=1 and |tanh tau|<=1; integral outside [-T,T] of sech tau is <4 exp(-T).',
 'records':records,'passed':True,'native_verifier_invoked':False,
 'scope':'Actual full-measure interval evaluations. Exact zero paraboloid at every point is proved separately. This measure has full sphere support and is not an LG counterexample.'}
dest.write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print(json.dumps(report,indent=2))


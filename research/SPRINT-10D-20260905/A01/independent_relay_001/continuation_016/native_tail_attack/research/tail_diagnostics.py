"""Rounded diagnostics of the ACTUAL-source approximation, never a tail proof.

Run with installed Python: tail_diagnostics.py N PRECISION
All output paths are lane-local; existing reports are preserved by refusing overwrite.
"""
import sys
sys.dont_write_bytecode = True
import json
import hashlib
from pathlib import Path
import quadratic_base as q

N = int(sys.argv[1])
q.getcontext().prec = int(sys.argv[2])
D, C = q.D, q.C
a, b = q.root('4.5'), q.root('7.7')
e, c, x = q.first(N, a, b)
ps = q.poly_basis(2*N+5)
sa, ga, ma = q.sources(a, e, c, ps)
sb, gb, mb = q.sources(b, e, c, ps)
ja, ya, ha, _, _ = q.bessel(a, 2*N+3)
jb, yb, hb, _, _ = q.bessel(b, 2*N+3)
alpha = a/b
beta = b*b/a
df = D(1)
asym = []
for l in range(2, N+1):
    if l > 2:
        df *= 2*l-3
    lead = q.phase(l).conj()*((b/a)*beta**(l-2)/(2*(1-alpha**2)*df))
    ratio = x[l]/lead
    asym.append({'l':l, 'ratio':ratio.out(), 'l_times_ratio_minus_one':((ratio-1)*l).out()})
scalar=[]
for l in range(2, len(ga)):
    det=ya[l]*jb[l]-yb[l]*ja[l]
    mismatch=gb[l]-yb[l]/ya[l]*ga[l]
    ss=(ya[l]*gb[l]-yb[l]*ga[l])/det
    sroot=abs(ss)**(D(1)/l) if ss else D(0)
    # This is the necessary superfactorial normalization, not a proof.
    trace=(C(ss)*ha[l]).mag()
    scalar.append({'l':l,'ga':str(ga[l]),'gb':str(gb[l]),
        'mismatch':str(mismatch),'s':str(ss),'abs_s_root':str(sroot),
        'abs_s_h_a':str(trace),
        'relative_two_wall_cancellation':str(abs(mismatch)/(abs(gb[l])+abs(yb[l]/ya[l]*ga[l])))
            if gb[l] or ga[l] else '0'})
report={'status':'ROUNDED_FINITE_DIAGNOSTIC_ONLY','N':N,'precision':q.getcontext().prec,
    'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    'roots':[str(a),str(b)],'alpha':str(alpha),'beta':str(beta),
    'predicted_first_ratio_correction':str(-(2*b*b-a*a)/4),
    'first_asymptotic':asym,'first_e':[z.out() for z in e],
    'first_c':[z.out() for z in c],'first_inner_trace':[z.out() for z in x],
    'scalar':scalar,'mismatch_max':[str(ma),str(mb)],
    'limitations':['No interval enclosure of actual nonlinear source.',
    'Truncation affects coefficients, particularly near and beyond N.',
    'Huge scalar traces and nonzero finite coefficients do not decide QTAIL.']}
dest=Path(__file__).resolve().parents[3]/f'logs/relay001/continuation_016_tail_attack/tail_N{N}_p{q.getcontext().prec}.json'
if dest.exists():
    raise FileExistsError(dest)
dest.write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print(json.dumps({k:report[k] for k in ['status','N','precision','alpha','beta','predicted_first_ratio_correction','mismatch_max']},indent=2))
print('First asymptotic selected:')
for z in asym:
    if z['l'] in (20,40,60,80,100,120,160,200): print(json.dumps(z))
print('Scalar selected:')
for z in scalar:
    if z['l'] in (10,20,30,40,50,60,80,100,120,160,200): print(json.dumps(z))
print(dest)

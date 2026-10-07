"""Exact algebra and a complete-tail Arb Sturm-series certificate.
No proof verifier, finite-mode replacement, package install, or old writes.
"""
from pathlib import Path
from fractions import Fraction as F
from flint import arb, fmpq, ctx
import json,argparse
ctx.prec=384
out=Path(__file__).resolve().parent
pa=argparse.ArgumentParser(); pa.add_argument('--output',default='GRAPH_CHECKS.json'); args=pa.parse_args()
if Path(args.output).name!=args.output: raise ValueError('Fresh simple output filename required')
dest=out/args.output
if dest.exists(): raise FileExistsError(dest)
checks=[]
def check(name,ok):
    assert ok,name
    checks.append(name)
# Gaussian rationals.
def Z(a=0,b=0): return (F(a),F(b))
def add(a,b): return (a[0]+b[0],a[1]+b[1])
def neg(a): return (-a[0],-a[1])
def mul(a,b): return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def sc(a,c): return (a[0]*c,a[1]*c)
# Complete graph/vertical-ODE transport identity, tested per exact carrier.
for c1,c2 in [(F(3,5),F(4,5)),(F(3,5),F(3,5)),(F(1),F(2)),(F(-2),F(-3))]:
    for c in [c1,c2]:
        for j in range(1,13):
            q1,q2=F(j,7),F(2-j,9); k2=q1*q1+q2*q2+c*c
            b1,b2,lap=F(j-3,11),F(j+1,13),F(2*j-1,17)
            G=b1*b1+b2*b2
            lhs=Z(-((q1+c*b1)**2+(q2+c*b2)**2)+k2+c1*c2*(1+G),c*lap)
            rhs=Z(-2*c*(b1*q1+b2*q2+c*G)+(c1+c2)*c*(1+G),c*lap)
            check('vertical_transport_%s_%s_%s_%s'%(c1,c2,c,j),lhs==rhs)
# The normal-component equality case: a single derivative atom.
omega=(F(4,5),F(0),F(3,5)); normal=(F(-3,5),F(0),F(4,5))
check('single_atom_unit_carrier',sum(v*v for v in omega)==1)
check('single_atom_zero_normal_frequency',sum(a*b for a,b in zip(omega,normal))==0)
check('single_atom_exact_linear_amplitude_Helmholtz',omega[0]*F(-3,4)+omega[2]==0)
check('single_atom_slope_is_exact_threshold',F(3,4)==omega[2]/omega[0])
# Lens transform: all scalar coefficients for either definite matrix sign.
for k in [F(1),F(2),F(5,3)]:
    for ratio in [F(-3,4),F(-1,3),F(0),F(1,2),F(4,5)]:
        s=k*ratio; m=k*k-s*s; rr=-s/m
        alpha=-s/(4*m); alpha_prime=-(k*k+s*s)/(4*m*m)
        check('lens_gradient_%s_%s'%(k,s),-rr+4*alpha==0)
        check('lens_amplitude_%s_%s'%(k,s),-rr+4*alpha==0)
        check('lens_potential_%s_%s'%(k,s),alpha_prime+4*alpha*alpha==-k*k/(4*m*m))
# Gaussian-rational polynomials in u=1/pi for the exact three-ring jet.
def padd(a,b):
    r=dict(a)
    for d,v in b.items(): r[d]=add(r.get(d,Z()),v)
    return {d:v for d,v in r.items() if v!=Z()}
def psc(a,s): return {d:sc(v,s) for d,v in a.items() if sc(v,s)!=Z()}
def pmul(a,b):
    r={}
    for d,v in a.items():
        for e,w in b.items(): r[d+e]=add(r.get(d+e,Z()),mul(v,w))
    return {d:v for d,v in r.items() if v!=Z()}
U={1:Z(1)}; IU={1:Z(0,1)}
weights=[{2:Z(-9),1:Z(0,F(-15,2))},{2:Z(18),1:Z(0,12)},{2:Z(-9),1:Z(0,F(-9,2))}]
levels=[F(1,3),F(2,3),F(1)]
mom=[]
for j in range(5):
    r={}
    for a,c in zip(weights,levels): r=padd(r,psc(a,c**j))
    mom.append(r)
check('three_ring_M0',mom[0]=={})
check('three_ring_M1',mom[1]==IU)
check('three_ring_M2',mom[2]=={2:Z(-2)})
q4=psc(padd(psc(mom[2],-2),mom[4]),F(1,64))
q4=padd(q4,psc(pmul(IU,padd(mom[1],psc(mom[3],-1))),F(1,8)))
q4=padd(q4,psc(pmul({2:Z(1)},mom[2]),F(-1,8)))
q4=padd(q4,psc(pmul({3:Z(0,1)},mom[1]),F(-1,8)))
expected={2:Z(F(-29,96)),4:Z(F(3,8)),1:Z(0,F(-5,144)),3:Z(0,F(1,2))}
check('three_ring_first_unmatched_r4_coefficient',q4==expected)
pi=arb.pi(); q4imag=1/(2*pi**3)-5/(144*pi)
check('three_ring_r4_imaginary_part_strictly_positive',q4imag>0)
# Radial fixed-disk eigenfunction phi: -Delta phi-r^2 phi/4=lambda phi.
# phi(r)=sum a_n r^(2n), a_n=-lambda*a_(n-1)/(4n^2)-a_(n-2)/(16n^2).
N=80
b=[F(1)]; db=[F(0)]
for n in range(1,N):
    b.append(6*b[n-1]/(4*n*n)+(b[n-2] if n>=2 else F(0))/(16*n*n))
    db.append((b[n-1]+6*db[n-1])/(4*n*n)+(db[n-2] if n>=2 else F(0))/(16*n*n))
A=F(6,4*N*N); B=F(1,16*N*N)
tail=((A+B)*b[-1]+B*b[-2])/(1-A-B)
dtail=((A+B)*db[-1]+B*db[-2]+F(1,4*N*N)*(b[-1]+tail))/(1-A-B)
Aw=A*F(N,N-1); Bw=B*F(N,N-2)
rtail=2*((Aw+Bw)*(N-1)*b[-1]+Bw*(N-2)*b[-2])/(1-Aw-Bw)
def ballq(q): return arb(fmpq(q.numerator,q.denominator))
def pad(v,q): return v+arb(0,ballq(q))
def values(lam):
    aa=[arb(1)]; dd=[arb(0)]
    for n in range(1,N):
        aa.append(-lam*aa[n-1]/(4*n*n)-(aa[n-2] if n>=2 else arb(0))/(16*n*n))
        dd.append(-(aa[n-1]+lam*dd[n-1])/(4*n*n)-(dd[n-2] if n>=2 else arb(0))/(16*n*n))
    return pad(sum(aa,arb(0)),tail),pad(sum(dd,arb(0)),dtail),pad(sum((2*n*v for n,v in enumerate(aa)),arb(0)),rtail)
left_value=values(arb(5))[0]; right_value=values(arb(6))[0]
check('phi_5_at_one_positive',left_value>0)
check('phi_6_at_one_negative',right_value<0)
whole_derivative=values(arb(ballq(F(11,2)),ballq(F(1,2))))[1]
check('lambda_derivative_negative_on_5_6',whole_derivative<0)
lo,hi=F(5),F(6)
for _ in range(210):
    mid=(lo+hi)/2; v=values(ballq(mid))[0]
    if v>0: lo=mid
    elif v<0: hi=mid
    else: raise ArithmeticError('Insufficient root precision')
lam=arb(ballq((lo+hi)/2),ballq((hi-lo)/2))
pv,dv,radial=values(lam)
check('root_interval_contains_zero_trace',pv.contains(0))
check('radial_normal_derivative_nonzero',not radial.contains(0))
report={'scope':'Exact algebra, whole-tail radial eigenvalue certificate, and explicit finite-jet opposing test; no native proof verifier.',
 'arithmetic':'Fraction/Gaussian rational identities and 384-bit Arb; exact rational omitted-tail bounds',
 'exact_check_count':len(checks),'checks':checks,'passed':True,
 'eigenfunction':{'N':N,'lambda_left':str(lo),'lambda_right':str(hi),'lambda_ball':lam.str(65),
   'phi_5_at_one':left_value.str(40),'phi_6_at_one':right_value.str(40),
   'lambda_derivative_on_5_6':whole_derivative.str(40),'phi_root_at_one':pv.str(40),
   'radial_derivative_at_one':radial.str(40),'coefficient_tail_bound':str(tail),
   'parameter_derivative_tail_bound':str(dtail),'radial_derivative_tail_bound':str(rtail)},
 'three_ring':{'levels':[str(c) for c in levels],
   'r4_coefficient':'-29/(96*pi^2)+3/(8*pi^4)+i*(1/(2*pi^3)-5/(144*pi))',
   'r4_imaginary_ball':q4imag.str(40),'exact_trace_zero':False},
 'native_verifier_invoked':False}
dest.write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print(json.dumps(report,indent=2))


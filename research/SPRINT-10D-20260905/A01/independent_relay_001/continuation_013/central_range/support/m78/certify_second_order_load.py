"""Certify one coefficient of the ENTIRE quadratic load, including omitted tails.
This supplies a quantitative necessary jet bound, NOT an all-degree no-go.
Uses the retained full first-order inverse proof and its replayed certificate.
"""
from pathlib import Path
import argparse, sys, runpy, json, hashlib, time
from math import prod
from flint import arb, acb, fmpq, ctx

parser=argparse.ArgumentParser()
parser.add_argument('--prefix',default='FULL_LOAD')
args=parser.parse_args()
if Path(args.prefix).name!=args.prefix: raise ValueError('Simple prefix required')
out=Path(__file__).resolve().parent
finite=out/(args.prefix+'.finite.json'); target=out/(args.prefix+'.json')
if finite.exists() or target.exists(): raise FileExistsError('Choose a fresh prefix')
started=time.time()
probe=out/'probe_second_order.py'
sys.argv=[str(probe),'--degree','448','--bits','4096','--max-mode','200','--output',str(finite)]
ns=runpy.run_path(str(probe),run_name='__main__')
N=ns['N']; a=ns['a']; b=ns['b']; S=ns['S']; Y=ns['Y']; X=ns['X']
assert N==448 and a/b>arb(1)/2
# Test every enclosure separately. Python max on ball comparisons is not
# itself a certified supremum operation when interval order is undecided.
assert all(abs(v)<10**6 for v in S)

def D(l): return prod(range(1,2*l,2))
def E(l): return D(l)*(2*l+1)
def A(j): return fmpq(16**j,D(j-1))
def H(l): return fmpq(8**(2*l+1),D(l)*E(l))
def epsrow(j): return 30*j*H(j-2)
J=N+1
# For every j>=J: |q_j|<=A(j), ||(H-I)_j||<=epsrow(j).
eta=2000*(A(J)+epsrow(J)*10**6)
assert eta<1
B=10**6+1
# Uniform weighted ratios <1/2 for A and epsrow, p=0,...,5.
for p in range(6):
    assert fmpq((J+1)**p,J**p)*fmpq(16,2*J-1)<fmpq(1,2)
    assert fmpq((J+1)**(p+1),J**(p+1))*fmpq(64,(2*J-3)*(2*J-1))<fmpq(1,2)
def M(p):
    return 2*eta*sum(j**p for j in range(2,N+1))+4*J**p*(A(J)+epsrow(J)*B)
eK=arb(M(4)); eL=arb(3*M(5))
# Full physical plane derivative tail and omitted -p(a) outgoing correction.
incident_tail=fmpq(24*J**2*8**J,D(J))
assert fmpq((J+1)**2,J**2)*fmpq(8,2*J+1)<fmpq(1,2)
eP=arb(20*M(3)+incident_tail)

errors=[]; bounds=[]
for rad,jv,hv,hd,jd in [(a,ns['ja'],ns['ha'],ns['hda'],ns['jda']),
                         (b,ns['jb'],ns['hb'],ns['hdb'],ns['jdb'])]:
    KN=sum((l**4*abs(Y[l]) for l in range(2,N+1)),arb(0))
    LN=sum((3*l**5*abs(Y[l]) for l in range(2,N+1)),arb(0))
    PN=sum((abs((2*l+1)*acb(0,1)**l*jd[l]+X[l]*hd[l]/ns['ha'][l]) for l in range(N+1)),arb(0))
    ec=2/abs(jd[1])*(eK*(PN+LN)+KN*(eP+eL)+eK*(eP+eL))
    errors.append(ec)
    Kbound=KN+eK; Lbound=LN+eL; Pbound=PN+eP
    fbound=2*Kbound/abs(jd[1])
    Fbound=4*Kbound*(Pbound+Lbound)/abs(jd[1])
    shiftbound=2*fbound+2*fbound*fbound/rad
    assert Fbound<10**100 and shiftbound<10**100
    bounds.append({'K':str(Kbound),'L':str(Lbound),'P':str(Pbound),
                   'full_quadratic_F_sup':str(Fbound),'interpolation_g_shift_sup':str(shiftbound),
                   'central_load_sup_error':str(ec)})

l=200
data=[]
for i in range(2):
    trunc=ns['loads'][i][0][l].real
    radius=(2*l+1)*errors[i]/2
    data.append(trunc+arb(0,radius))
da,db=data
ja,jb,ya,yb=ns['ja'],ns['jb'],ns['ya'],ns['yb']
det=ya[l]*jb[l]-yb[l]*ja[l]
assert not det.contains(0)
ur=(da*jb[l]-db*ja[l])/det
vi=(ya[l]*db-yb[l]*da)/det
c=acb(ur,vi)
inner=c*ns['ha'][l]
assert abs(inner)>arb(10)**320
assert abs(c)>arb(10)**18
assert abs(ns['jda'][1])<1
# Every candidate has ||Z(a·)||_normalized_L2 >= |inner| sqrt(l(l+1)/(2l+1)).
# Z=F-kappa*Psi*(g-2f-2f²/a); all remainders have norm bounded by their sup.
assert abs(inner)-10**100>arb(10)**319+10**100

# The only low resonance is l=1. l>=8 is excluded by l(l+1)>b².
nonres=[]
for m in [0,2,3,4,5,6,7]:
    val=ja[m]*yb[m]-jb[m]*ya[m]
    assert not val.contains(0)
    nonres.append({'l':m,'D_l':str(val)})
assert 8*9>b*b

result={
 'claim_scope':'One coefficient of the actual infinite quadratic central load, with full first-order tail error; conditional lower bounds on any common second derivative and real inner acceleration.',
 'NOT_CLAIMED':['No second-order solution exists','All high coefficients have a proved lower bound','Exact nonlinear equal-data pair','Original plane endpoint'],
 'first_order_dependency':'Complete staged c006 infinite inverse proof, fresh finite certificate replay; no native verifier presumed',
 'N':N,'precision_bits':ctx.prec,'mode':l,'first_order_solution_uniform_error_bound':str(arb(eta)),
 'weighted_Y_error_M3':str(arb(M(3))),'weighted_Y_error_M4':str(eK),'weighted_Y_error_M5':str(arb(M(5))),
 'bounds_at_a_b':bounds,'entire_load_d_a':str(da),'entire_load_d_b':str(db),
 'D_200':str(-det),'forced_outgoing_coefficient':str(c),'forced_inner_trace_coefficient':str(inner),
 'strict_lower_bounds':{'abs_forced_inner_coefficient':'10^320','abs_forced_outgoing_coefficient':'10^18','normalized_L2_inner_radial_acceleration_g':'10^319'},
 'nonresonant_low_degrees':nonres,'only_resonant_degree':1,
 'assertions_passed':True,'arithmetic':'Arb/Acb balls and exact fmpq; analytic estimates cover every omitted index',
 'probe_source_sha256':hashlib.sha256(probe.read_bytes()).hexdigest(),
 'elapsed_seconds':time.time()-started}
target.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'certificate':str(target),'assertions_passed':True,'mode':l,
                  'strict_lower_bounds':result['strict_lower_bounds'],
                  'tail_error_log10':float(arb(eta).log()/arb(10).log()),
                  'elapsed_seconds':result['elapsed_seconds']},indent=2))

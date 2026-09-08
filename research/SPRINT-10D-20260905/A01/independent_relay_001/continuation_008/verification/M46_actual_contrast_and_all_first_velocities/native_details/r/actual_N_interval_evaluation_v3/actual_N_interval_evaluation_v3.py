"""Actual infinite central defect: finite interval values with an analytic tail.

This is a direct mathematical calculation, not a native verifier process.
Finite values do not imply failure of rapid decrease or an asymptotic law.
"""
from pathlib import Path
from math import factorial
import json, hashlib, datetime
from flint import arb, acb, acb_mat, fmpq, ctx

ctx.prec = 2048
OUT = Path(__file__).resolve().parent
N = 129
TARGETS = (2, 12, 20) + tuple(range(40, 85))

def df(n):
    v = 1
    for j in range(n, 0, -2): v *= j
    return v

def root(left, right):
    lo, hi = fmpq(left), fmpq(right)
    box = arb(arb((lo+hi)/2), arb((hi-lo)/2))
    deriv = box*box.sin()
    assert not deriv.contains(0)
    def fun(x):
        x = arb(x)
        return x.sin()-x*x.cos()
    flo, fhi = fun(lo), fun(hi)
    assert flo*fhi < 0
    for _ in range(700):
        mid = (lo+hi)/2
        fm = fun(mid)
        assert not fm.contains(0)
        if flo*fm < 0: hi = mid
        else: lo, flo = mid, fm
    return arb(arb((lo+hi)/2), arb((hi-lo)/2)), {'left':str(lo),'right':str(hi),'bisections':700}

a,abox=root('4493/1000','4494/1000')
b,bbox=root('7725/1000','7726/1000')

def radial(r):
    # Direct special-function evaluation avoids unstable small j_l subtraction.
    jj=[(arb.pi()/(2*r)).sqrt()*r.bessel_j(arb(l)+arb(1)/2) for l in range(N+1)]
    yy=[-r.cos()/r,-r.cos()/r**2-r.sin()/r]
    for l in range(1,N): yy.append((2*l+1)*yy[-1]/r-yy[-2])
    hh=[acb(jj[l],yy[l]) for l in range(N+1)]
    lam=[-hh[1]/hh[0]]+[hh[l-1]/hh[l]-(l+1)/r for l in range(1,N+1)]
    kap=jj[0]-2*jj[1]/r
    assert abs(kap)>arb(1)/9
    return jj,hh,lam,kap

ja,ha,la,ka=radial(a)
jb,hb,lb,kb=radial(b)
tau=[hb[l]/ha[l] for l in range(N+1)]
delta=[z-z.conjugate() for z in tau]
dd=[arb(fmpq(l*(l-1),2*(2*l+1))) for l in range(N+1)]
rr=[acb(0,-1)**l*(jb[l]-tau[l].conjugate()*ja[l])/2 for l in range(N+1)]
S=[acb(0) for _ in range(N+3)]
for start in (2,3):
    ids=list(range(start,N+1,2)); size=len(ids)
    mat=acb_mat(size,size); rhs=acb_mat(size,1)
    for row,l in enumerate(ids):
        e=tau[l]-tau[l-2].conjugate()
        assert not e.contains(0)
        mat[row,row]=(e+dd[l]*delta[l]+dd[l-2]*delta[l-2])/e
        if row: mat[row,row-1]=-dd[l-2]*delta[l-2]/e
        if row+1<size: mat[row,row+1]=-(1+dd[l])*delta[l]/e
        rhs[row,0]=(rr[l-2]-rr[l])/e
    ss=mat.solve(rhs)
    for row,l in enumerate(ids): S[l]=ss[row,0]
Y=[S[l]-S[l+2] if l>=2 else acb(0) for l in range(N+1)]

# M33 proves ||H^-1||<2000 and every omitted row norm <10^-200.
# The complete new manuscript derives Q_l=16^l/(2l-3)!!, l>=128.
M = arb(10)**6
assert all(abs(z)<M for z in S)
Q130=arb(fmpq(16**130,df(257)))
H128=arb(fmpq(8**257,df(255)*df(257)))
assert 30*130*H128 < arb(10)**(-200)
epsS=2000*(Q130+arb(10)**(-200)*M)
Ms=M+epsS
finite_weight=2*128*arb(131)**5*epsS
tail_weight=arb(16)/7*arb(132)**5*(Q130+3900*H128*Ms)
g_tail=arb(8)/7*261*arb(fmpq(8**130,df(259)))
eps_linear=5*(finite_weight+tail_weight)+g_tail
assert arb(16)/259*(arb(133)/132)**5 < arb(1)/8
assert arb(131)/130*(arb(133)/132)**5*arb(64)/(257*259)<arb(1)/8
assert arb(8)/261*arb(263)/261<arb(1)/8

def plus(x,y):
    z=[acb(0) for _ in range(max(len(x),len(y)))]
    for i,v in enumerate(x): z[i]+=v
    for i,v in enumerate(y): z[i]+=v
    return z
def scale(x,c): return [v*c for v in x]
def mul(x,y):
    z=[acb(0) for _ in range(len(x)+len(y)-1)]
    for i,v in enumerate(x):
        for j,w in enumerate(y): z[i+j]+=v*w
    return z
def deriv(x): return [x[i]*i for i in range(1,len(x))] or [acb(0)]
def conj(x): return [v.conjugate() for v in x]
def integral(x): return sum((x[i]*arb(2)/(i+1) for i in range(0,len(x),2)),acb(0))
def combine(cs,ps):
    out=[acb(0)]
    for c,p in zip(cs,ps): out=plus(out,scale(p,c))
    return out
P=[[acb(1)],[acb(0),acb(1)]]
for l in range(1,N):
    P.append(scale(plus(scale([acb(0)]+P[-1],2*l+1),scale(P[-2],-l)),arb(1)/(l+1)))
P1=[deriv(p) for p in P]; P2=[deriv(p) for p in P1]
B = arb(10)**5
assert eps_linear < 1
error_q_sup=100*B*eps_linear
outrows=[]; qboth=[]
for radius,hh,lam,kap in ((a,ha,la,ka),(b,hb,lb,kb)):
    alpha=[Y[l]*hh[l]/ha[l] for l in range(N+1)]
    balpha=[-j*(j-1)*alpha[j].conjugate()+2*(2*j+1)*sum((alpha[l].conjugate() for l in range(j+2,N+1,2)),acb(0)) for j in range(N+1)]
    gg=[-acb(0,1)*(2*l+1)*acb(0,1)**l/(radius**2*hh[l]) for l in range(N+1)]
    pc=[lam[l]*balpha[l]+gg[l] for l in range(N+1)]
    # Bounds on the real interval, not sums of monomial coefficients.
    kbound=sum((abs(alpha[l])*arb((l+2)*(l+1)*l*(l-1))/8 for l in range(2,N+1)),arb(0))
    lbound=sum((abs(lam[l]*alpha[l])*arb((l+2)*(l+1)*l*(l-1))/8 for l in range(2,N+1)),arb(0))
    pbound=sum((abs(z) for z in pc),arb(0))
    assert kbound<B and lbound<B and pbound<B
    K=combine(alpha,P2); L=combine([lam[l]*alpha[l] for l in range(N+1)],P2); PP=combine(pc,P)
    T=scale(plus(mul(K,PP),mul([acb(1),acb(0),acb(-1)],mul(conj(K),L))),-1/kap)
    weighted=mul([acb(1),acb(0),acb(-1)],T)
    vals={}
    for l in TARGETS:
        norm=arb(2*l*(l+1))/(2*l+1)
        finite=integral(mul(weighted,P1[l])).imag/norm
        error=arb(2*l+1)/3*error_q_sup
        vals[l]=finite+arb(0,error)
    qboth.append(vals)
    outrows.append({'radius':str(radius),'K_bound':str(kbound),'L_bound':str(lbound),'P_bound':str(pbound)})
rows=[]
for l in TARGETS:
    qa,qb=qboth[0][l],qboth[1][l]
    nl=tau[l].real*qa-qb
    sig=tau[l].imag
    assert sig>0
    forced=nl/sig
    rows.append({'degree':l,'q_a_infinite':str(qa),'q_b_infinite':str(qb),'n_l_infinite':str(nl),'sigma_l':str(sig),'tau_real':str(tau[l].real),'forced_C_l_infinite':str(forced),'n_excludes_zero':not nl.contains(0),'phase_normalized_n':str((-1)**(l//2)*nl*df(2*l-1)/b**l)})
    print(json.dumps(rows[-1]),flush=True)
bydegree={row['degree']:row for row in rows}
assert arb(bydegree[75]['q_a_infinite'])>0 and arb(bydegree[75]['q_b_infinite'])>0 and arb(bydegree[75]['tau_real'])>0
assert arb(bydegree[77]['phase_normalized_n'])>0 and arb(bydegree[79]['phase_normalized_n'])<0
assert abs(arb(bydegree[40]['forced_C_l_infinite']))>arb(10)**41
assert abs(arb(bydegree[60]['forced_C_l_infinite']))>arb(10)**70
assert abs(arb(bydegree[80]['forced_C_l_infinite']))>arb(10)**102
result={'status':'ACTUAL_INFINITE_COEFFICIENT_ENCLOSURES_CONDITIONAL_ON_COMPLETE_M33_INVERSE_PROOF','precision_bits':ctx.prec,'finite_cutoff':N,'roots':{'a':abox,'b':bbox},'error_bounds':{'finite_S_bound':str(M),'Q130':str(Q130),'eps_S':str(epsS),'eps_linear':str(eps_linear),'error_q_sup':str(error_q_sup)},'finite_function_bounds':outrows,'rows':rows,'timestamp_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'scope':'Exact actual full q(K,L,P) and output transfer retained. Finite coefficient values do not establish nonrapid decrease, positive exponential type, second-order impossibility, or the original Goal.'}
(OUT/'actual_N_interval_evaluation_v3.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')


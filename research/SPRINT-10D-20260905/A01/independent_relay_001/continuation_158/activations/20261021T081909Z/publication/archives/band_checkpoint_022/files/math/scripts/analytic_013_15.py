"""Exact source/symmetry/tail constants for the ACTUAL C158 J9/Q12 family."""
from pathlib import Path
from fractions import Fraction as F
import json,math,hashlib
ROOT=Path(chr(92)*2+'?'+chr(92)+str(Path(__file__).resolve().parents[3]))
O=ROOT/'results/c158/certificate_013'
def rat(x):return [x.numerator,x.denominator]
def upper_exp(x):
    assert 0<=x<2
    return sum((x**j/F(math.factorial(j)) for j in range(40)),F(0))+x**40/F(math.factorial(40))/(1-x/41)
def ceil_sqrt(x):
    den=2**48;m=math.isqrt(x.numerator*den*den//x.denominator)+1
    v=F(m,den);assert v*v>x;return v
def main():
    raw=(O/'INPUT_15.json').read_bytes();d=json.loads(raw)
    src=[[F(float.fromhex(x)) for x in row] for row in d['sources_hex']]
    rows=[[tuple(F(float.fromhex(t)) for t in a) for a in row] for row in d['coefficient_components_hex']]
    assert len(src)==4496 and len(rows)==10 and all(len(row)==len(src) for row in rows)
    alpha=F(700001,1000000)
    maximum=max(sum((v/alpha)**4+(v/alpha)**2 for v in z) for z in src);assert maximum<1
    for g in range(len(src)//8):
        z=src[8*g];expected=set()
        for swap in [False,True]:
            zz=[z[0],z[2],z[1]] if swap else z
            for a in [-1,1]:
                for b in [-1,1]:expected.add((zz[0],a*zz[1],b*zz[2]))
        assert set(map(tuple,src[8*g:8*g+8]))==expected and len(expected)==8
        for row in rows:assert all(c==row[8*g] for c in row[8*g:8*g+8])
    As=[sum((ceil_sqrt(a*a+b*b) for a,b in row),F(0)) for row in rows];A=sum(As)
    k0=F(15);hh=F(1,2);Q=14;R=F(89,100);D=F(235,1000);L=F(156,100)
    assert (1+alpha)*R<L and (1-alpha)*F(785,1000)>D
    # Same quartic chart Rouche bounds, rechecked with exact rational numbers.
    tau=F(1,20);t=F(7,100);amax=F(191,500)
    da=tau+F(3,2)*tau**2+F(4,3)*tau**3+tau**4;db=tau+tau**2
    gap=F(12,5)*t-(1+5*amax)*t*t-4*amax*t**3-amax*t**4-da*(1+t)**4-db*(1+t)**2
    assert gap>0
    eps=F(105,1000);assert t*R+(1+t)*F(787,1000)*tau<eps
    assert D*D/2-eps*eps>F(128,1000)**2
    assert (D+eps)**2<F(34,10)**2*(D*D/2-eps*eps)
    assert upper_exp(k0*eps)<6
    er=upper_exp(hh*F(1665,1000));ey=upper_exp(hh*F(995,1000))
    M0=6*ey+A*6/(12*F(128,1000))*er
    M1=4*6*(k0+hh)*ey+A*6/(12*F(128,1000))*(4*(D+eps)/F(128,1000))*(k0+1/F(128,1000)+hh)*er
    M0=F(math.ceil(M0));M1=F(math.ceil(M1))
    def tail(z,q):return upper_exp(z)*z**(q+1)/math.factorial(q+1)
    V=tail(hh*R,Q)+A/(12*D)*tail(hh*L,Q)
    W=F(787,1000)*(k0*tail(hh*R,Q)+hh*tail(hh*R,Q-1)+A/(12*D)*((k0+1/D)*tail(hh*L,Q)+hh*tail(hh*L,Q-1)))
    # P=16 panels, n=40 roots per coordinate; ellipse parameter lambda=2.
    # Every ellipse lies in the union of tau-discs about its real panel.
    P=16;n=40;lam=F(2);hp=F(1,P)
    assert hp*(lam-1/lam)/2<tau and 2*n-1<9**2
    factor=10*4*lam**(1-n)/(lam-1)
    E0=factor*M0;E1=factor*M1
    rec=dict(status='EXACT_C158_ANALYTIC_CONSTANTS_NOT_NODE_CERTIFICATE',
        input_sha256=hashlib.sha256(raw).hexdigest(),source_count=len(src),source_quartic_max=rat(maximum),
        coefficient_l1=rat(A),component_l1=[rat(a) for a in As],symmetry_verified=True,
        kappa_interval=[[29,2],[31,2]],J=9,Q=Q,P=P,n=n,ellipse_parameter=rat(lam),lebesgue_upper=9,
        rouche_gap=rat(gap),M0=rat(M0),M1=rat(M1),spatial_E0=rat(E0),spatial_E1=rat(E1),
        frequency_value_tail=rat(V),frequency_derivative_tail=rat(W),
        diagnostic=dict(A=float(A),M0=float(M0),M1=float(M1),E0=float(E0),E1=float(E1),V=float(V),W=float(W)),
        scope='Family interval includes frequencies above transfer scope. Transfer only applied at kappa<=50/3.')
    out=O/'ANALYTIC_15.json';assert not out.exists();out.write_text(json.dumps(rec,indent=2)+'\n')
    print(json.dumps(rec['diagnostic']),flush=True)
if __name__=='__main__':main()

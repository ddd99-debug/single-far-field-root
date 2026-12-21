"""Compute the two-sided face product using angular Fourier modes and radial powers."""
from functools import lru_cache
from collections import defaultdict
import sympy as s
I=s.I
R=s.Rational
H=[s.S.Zero,s.S.Zero,R(1,2),-R(1,48),0,0]
def conv(p,q):
    if not isinstance(p,list) or not isinstance(q,list):raise TypeError
    return [sum(p[i]*q[m-i] for i in range(m+1)) for m in range(6)]
unit=[s.S.One]+[s.S.Zero]*5
H2=conv(H,H)
Hp=[(j+1)*x for j,x in enumerate(H)]
metric=conv(Hp,Hp)
metric[0]+=1
def trig(d,k):
    # at Q/P=H compute (1+H^2)^(d/2) exp(i k arctan H) through relative order five
    return [unit[j]+I*k*H[j]+R(d-k*k,2)*H2[j] for j in range(6)]
def axis(d,k):
    # derivative in Q at P=1, by polar differentiation
    return [(I*k*unit[j]+(d-k**2)*H[j]+I*k*(3*d-2-k*k)*H2[j]/2) for j in range(6)]
@lru_cache(None)
def radial(d0,lam):
    m=abs(d0)
    coeff=[{m:1/(2*I),-m:-1/(2*I)}]
    for n in range(1,6):
        d=d0+n
        tmp=defaultdict(lambda:s.S.Zero)
        for j in range(n-1):
            trigpoly=coeff[n-j-2]
            for r in range(j):
                new=defaultdict(lambda:s.S.Zero)
                for k,x in trigpoly.items():
                    new[k+1]+=x*(1-I)/2
                    new[k-1]+=x*(1+I)/2
                trigpoly=new
            for k,x in trigpoly.items():
                if x==0:continue
                assert d*d!=k*k
                tmp[k]+=s.expand(-2*lam*s.S.NegativeOne**j*(j+1)*x/(d*d-k*k))
        tr1=s.expand(sum(tmp.values())+sum(v*trig(d0+i,k)[n-i] for i,row in enumerate(coeff) for k,v in row.items()))
        tau=s.S.NegativeOne**(m//2+1)
        tr2=tau*tr1
        if d%2:
            a=-tr1
            b=-tr2*s.S.NegativeOne**((d-1)//2)
        else:
            a=-tr1
            b=0
            assert s.expand(a*s.S.NegativeOne**(d//2)+tr2)==0
        tmp[d]+=a/2+b/(2*I)
        tmp[-d]+=a/2-b/(2*I)
        coeff.append({k:s.expand(v) for k,v in tmp.items() if s.expand(v)!=0})
    return [s.expand(sum(v*axis(d0+i,k)[n-i] for i,row in enumerate(coeff[:n+1]) for k,v in row.items())) for n in range(6)]
x,y=s.symbols('x y')
def product(m):return [s.expand(v) for v in conv(metric,conv(radial(2,x),radial(-m,y)))]
if __name__=='__main__':
    a=product(6)[5]
    def entry(j,l):
        return a.subs({x:R(1,4)-j*j,y:R(1,4)-l*l})
    print("J6 density",a)
    print("J.15",entry(1,2)-entry(0,3),entry(1,4)-entry(0,3))
    assert (entry(1,2)-entry(0,3),entry(1,4)-entry(0,3))==(R(14,15),-R(472,15))
    print("J.15 weighted period",(entry(1,2)-entry(0,3))+R(5,4)*(entry(1,4)-entry(0,3)))

    for m in [6,8,10,12,14,16,18,20,22,24,28,36,64]:
        d=product(m)
        assert d[0]==2*m and d[1]==0
        assert d[2]==R(m,m-1)*y-R(m,3)*x
        assert not s.expand(d[3]+2*d[2]).has(x,y)
        assert d[5].coeff(y,2)==-R(m,(m-3)*(m-1))
        assert d[5].coeff(x,1).coeff(y,1)==R(2*m,3*(m-1))
    print("L.3 and L.4 coefficient samples passed.")
    m=s.symbols('m',positive=True)
    den=(m-2)*(m-1)
    P=-1/(8*den)
    Q=-(2*m-3)/(8*(m-3)*den)
    T=m/(8*(m-4)*den)
    a=-m/((m-3)*(m-1))
    b=2*m/(3*(m-1))
    assert s.simplify(2*(2*(m-2)*P+4*Q-2*(m-4)*T)-a)==0
    assert s.simplify(4*(m-4)/6+6+b/a)==R(16,3)
    print("L.4 derivative identity and L.5 symbolic check passed.")

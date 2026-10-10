"""R2: exact arithmetic for the changed old-radius application.
No floating arithmetic, scattering solve, scan, package import, or file writes.
Mathematical premises e>8/3, e<3, 3<pi<22/7 are justified in REPORT.md.
"""
from fractions import Fraction as F
import json

checks = []
def check(name, proposition, detail):
    checks.append({"name": name, "passed": bool(proposition), "detail": str(detail)})
    assert proposition, name

check("old M coefficient identity",
      (16, 64*7, 256*7, 1024*1000) == (16,448,1792,1024000),
      [16,64*7,256*7,1024*1000])
p = lambda x: x**4 + 21*x**3 + 135*x**2 + 258*x + 90
check("C36 exact polynomial", F(p(36),72)==F(157985,4), F(p(36),72))
C6upper=F(3**6*p(6),72)
check("C6 upper", C6upper<125000,C6upper)
K6upper=C6upper+2*(9+C6upper)**2
check("K6 upper",K6upper<32*10**9,K6upper)
L6upper=10*(K6upper+1000)
check("L6 upper",L6upper<4*10**11,L6upper)
lower_a=497664*F(8,3)**108
check("old radius exceeds 10^50",lower_a>10**50,"497664*(8/3)^108 > 10^50")
Rupper=110000*F(157985,4)*3**36
check("R below 10^27",Rupper<10**27,Rupper)
check("old threshold covers cubic band",497664*F(8,3)**28>80,"497664*e^108 > 80*e^80")
check("old threshold covers reciprocal disk",1000*F(157985,4)*3**36<10**50,
      "1000*C36 < 10^50 < a")
check("old threshold covers reciprocal expansion",2*(235+F(157985,4)*3**36)<10**50,
      "2*(235+C36) < 10^50 < a")
eta=F(4*10**11,10**50)+F(56,10**25)
check("rank perturbation",eta<F(1,64),eta)
newton=8*(F(132,10**50)+2*eta)
check("Newton center",newton<1,newton)
row=F(10**27+77*4*10**11,10**50)+F(5992,10**25)
check("real row error",row<1,row)
check("source error",F(20000,10**50)<1,F(20000,10**50))
check("ell norm first component",3600+225*F(22,7)**2<77**2,
      3600+225*F(22,7)**2)
check("ell norm second component",400+F(25,4)*F(22,7)**2<77**2,
      400+F(25,4)*F(22,7)**2)
CQsum=F(4816210)+F(2222279895,2)+F(374388903375,4)
check("quadratic constant domination",100*CQsum<3888*2**36,
      F(100*CQsum,3888*2**36))
quadratic=F(16,128*100)
check("old quadratic payment",quadratic==F(1,800),quadratic)
cubic=F(2560000,497664)*F(3,8)**28
check("old cubic payment",cubic<F(1,10**8),cubic)
quartic=F(7680,8*1792)
wall=F(3072000,8*1024000)
check("old quartic payment",quartic==F(15,28),quartic)
check("old current-wall payment",wall==F(3,8),wall)
nonlinear=quadratic+F(1,10**8)+quartic+wall
check("complete nonlinear cost",nonlinear<1,nonlinear)
linear=-F(15,2)*9+1+F(77,8)+4
check("old linear bound",linear==-F(423,8),linear)
check("final margin",linear+1==-F(415,8) and linear+1<-50,linear+1)
amin=100000
denupper=F(4,amin)+640+F(12800,F(amin)-F(4,amin))
check("reach denominator below 2a",denupper<amin,denupper)
check("reach numerator above a^2/2",(1-F(4,amin**2))**2>F(1,2),
      (1-F(4,amin**2))**2)
check("distinct rounding intervals",F(3,2)>F(4,300),"pi/2 > 4/sqrt(a) for a>=100000")
check("old versus replacement square threshold",2816**2<(128*56)**2,
      [2816**2,(128*56)**2])
check("rank-ledger coefficients dominated",
      (128*10>64*10) and (128*10000>64*1000),
      "128 L6 > 64 D6 coefficientwise")
print(json.dumps({"kind":"R2 independent exact old-radius arithmetic",
                  "checks":checks,"count":len(checks),"all_passed":all(c["passed"] for c in checks)},
                 indent=2))

"""Exact shared primitive comparisons used by the existing six-family graphs."""
from pathlib import Path
from fractions import Fraction as F
import json,hashlib
ROOT=Path(chr(92)*2+'?'+chr(92)+str(Path(__file__).resolve().parents[3]));O=ROOT/'results/c158/certificate_013'
def rat(x):return [x.numerator,x.denominator]
def atan(x,n):
    s=sum(((-1)**j*x**(2*j+1)/F(2*j+1) for j in range(n)),F(0));d=(-1)**n*x**(2*n+1)/F(2*n+1)
    return min(s,s+d),max(s,s+d)
def main():
    out=O/'PRIMITIVE_CHECKS_036.json';assert not out.exists();checks=[]
    def positive(name,x):assert x>0,name;checks.append(dict(name=name,strict_gap=rat(x)))
    a,b=atan(F(1,5),30);c,d=atan(F(1,239),10);pl=16*a-4*d;pu=16*b-4*c
    positive('exact pi exceeds Ball decimal lower',pl-F(3141592653589793,10**15))
    positive('exact pi below Ball decimal upper',F(3141592653589794,10**15)-pu)
    for label,r in [('785',F(785,1000)),('786',F(393,500))]:positive('r_star lower '+label,1-r*r-r**4)
    positive('r_star upper787',F(787,1000)**4+F(787,1000)**2-1)
    positive('R squared exceeds79/100',3-3*F(79,100)-F(79,100)**2)
    positive('R below89/100',F(89,100)**4+3*F(89,100)**2-3)
    positive('chart s exceeds513/1000',F(79,300)-F(513,1000)**2)
    positive('metric inverse below17/5',F(17,5)**2*F(79,100)-9)
    positive('sqrt physical area below17/5',F(17,5)**2-4*F(22,7)*F(89,100)**3/F(785,1000))
    tau=F(1,20);t=F(7,100);am=F(191,500)
    da=tau+F(3,2)*tau**2+F(4,3)*tau**3+tau**4;db=tau+tau**2
    positive('Rouche gap',F(12,5)*t-(1+5*am)*t*t-4*am*t**3-am*t**4-da*(1+t)**4-db*(1+t)**2)
    positive('complex Fs coefficient exceeds1',F(1,5)-am*((1+t)**4-1)-da*(1+t)**4)
    sy=(4*F(21,20)**3*F(843,1000)**4+2*F(21,20)*F(843,1000)**2)/(2/F(843,1000))
    positive('complex s derivative below163/100',F(163,100)-sy)
    positive('complex chart derivative below4',4-sy*F(177,100)-F(843,1000))
    positive('complex coordinate vector below177/100',F(177,100)**2-(2+F(21,20)**2))
    positive('complex displacement below105/1000',F(105,1000)-t*F(89,100)-(1+t)*F(787,1000)*tau)
    for alpha,D,Dc in [(F(750001,10**6),F(196,1000),F(9,100)),(F(700001,10**6),F(235,1000),F(128,1000))]:
        name=str(alpha)
        positive('real separation '+name,(1-alpha)*F(785,1000)-D)
        positive('real upper distance '+name,F(156,100)-(1+alpha)*F(89,100))
        positive('complex distance '+name,D*D/2-F(105,1000)**2-Dc*Dc)
    alpha=F(750001,10**6)
    positive('axis observation support separation',F(785,1000)*(F(6,5)-alpha)-F(353,1000))
    positive('axis observation upper distance',F(1717,1000)-F(787,1000)/F(3,4)-alpha*F(89,100))
    positive('complex rho displacement',F(44,1000)-F(787,1000)*F(3,100)/(F(3,4)*F(72,100)))
    positive('complex point distance',F(353,1000)**2/2-F(44,1000)**2-F(245,1000)**2)
    positive('surface ellipse tube',F(1,20)-F(3,64))
    positive('rho ellipse centre disc',F(3,100)-F(1,192)*(6+F(1,6))/2)
    positive('kappa ellipse centre disc',F(3,100)-F(1,64)*(3+F(1,3))/2)
    rec=dict(status='EXACT_SHARED_GEOMETRY_AND_PI_COMPARISONS',count=len(checks),checks=checks,pi_bracket=[rat(pl),rat(pu)],
        script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        scope='Shared bounds only; no new source candidate, nodes or physical leaf. Actual input source inclusion still required separately.')
    out.write_text(json.dumps(rec,indent=2)+'\n');print(json.dumps(dict(status=rec['status'],checks=len(checks))),flush=True)
if __name__=='__main__':main()

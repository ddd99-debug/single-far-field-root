"""Floating-point selector only, not a certificate or physical response."""
import math,json,time
from pathlib import Path
bp=list(map(float,['-0.03787222063511271','0.8769244502230195','-0.2','-0.2','-0.2','-0.2','-0.2','-0.2','-0.2']))
bm=list(map(float,['-0.2','0.6123484839476737','-0.2','-0.2','-0.2','-0.2','-0.2','-0.2','1.6397690588037537','1.8']))
def base(mu,b):
    u=(1+mu)/2
    return 6+sum(b[j]*math.comb(8,j)*u**j*(1-u)**(8-j) for j in range(9))
def H(mu,side):
    P=[1,mu,(3*mu*mu-1)/2,(5*mu**3-3*mu)/2,(35*mu**4-30*mu*mu+3)/8]
    a=[59,-42,19,1,-11] if side=='+' else [-59,39,24,-78,35]
    return (1-mu*mu)*sum(x*y for x,y in zip(a,P))/100
def rho(eta,c,b,tau,side):
    lo,hi=1.,10.
    for _ in range(45):
        r=(lo+hi)/2;q=math.sqrt(r*r+4-2*c*r*eta);mu=(r*eta-c)/q
        if q<base(mu,b)+tau*H(mu,side):lo=r
        else:hi=r
    return (lo+hi)/2
out=[]
for t in [.25,.5,.75,1.,1.25,1.5,1.75,2.]:
    best=(-100,None,None);rev=(-100,None,None)
    for s in [-1.,0.,1.]:
        for j in range(401):
            eta=-1+j/200
            p=rho(eta,2,bp,t*s,'+');m=rho(eta,-2,bm,t*s,'-');delta=p-m
            if delta>best[0]:best=(delta,eta,s)
            if -delta>rev[0]:rev=(-delta,eta,s)
    row={'t':t,'sampled_positive':best,'sampled_reverse':rev};out.append(row);print(json.dumps(row),flush=True)
Path(__file__).with_name('quadrupole_diagnostic_output.json').write_text(json.dumps({'scope':'Uncertified selector; origin starshape not established by this sampling','rows':out},indent=2))

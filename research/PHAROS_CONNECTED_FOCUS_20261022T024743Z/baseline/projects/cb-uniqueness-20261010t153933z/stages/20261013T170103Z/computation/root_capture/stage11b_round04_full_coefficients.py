"""Finite exact audit of the B03 full-source Green reflection.

Framed question: with variable kappa, nonzero x,y, all actual wall
coefficients 2..9 present, do the complete three passes give C(2)=C(-10)?
The latter is solely a formal Laurent test column, not a physical origin.
No roots, radii, donors, obstacles or physical counterpairs are searched.
Only pharos compute DEFAULT may run this script. Written proof is separate.
"""
from stage11b_round04_series_ring import F, MOD, ELOW, EHIGH
from functools import lru_cache
from pathlib import Path
import json, math, hashlib

LOW=-16; HIGH=16; GEOM=40
def add(*ps):
    out={}
    for p in ps:
        for r,c in p.items(): out[r]=out.get(r,F(0))+c
    return {r:c for r,c in out.items() if c}
def scale(p,c): return {r:c*v for r,v in p.items() if c*v}
def mul(p,q,hi=HIGH,lo=LOW):
    out={}
    for r,c in p.items():
        for s,d in q.items():
            if lo<=r+s<=hi: out[r+s]=out.get(r+s,F(0))+c*d
    return {r:c for r,c in out.items() if c}
def deriv(p): return {r-1:r*c for r,c in p.items() if r and LOW<=r-1<=GEOM}
def shift(p,a): return {r+a:c for r,c in p.items() if LOW<=r+a<=GEOM}
def recip(p):
    out={0:1/p[0]}
    for r in range(1,GEOM+1):
        out[r]=-sum(p.get(a,F(0))*out.get(r-a,F(0)) for a in range(1,r+1))/p[0]
    return {r:c for r,c in out.items() if c}
def expseries(p):
    assert not p.get(0,0)
    out={0:F(1)}
    for r in range(1,GEOM+1):
        out[r]=sum(a*p.get(a,F(0))*out.get(r-a,F(0)) for a in range(1,r+1))/r
    return {r:c for r,c in out.items() if c}

x={0:F(1,3),1:F(1,5)}; y={0:F(-1,4),1:F(2,7)}
kappa={0:F(1),1:F(1,3),2:F(1,5)}; tau=shift(kappa,1)
walls={1:{2:{0:F(1,7),1:F(1,17)},3:{0:F(-1,12),1:F(1,11)}},
       2:{2:{0:F(-1,5),1:F(1,19)},3:{0:F(-1,12),1:F(-1,13)}}}
for i in (1,2):
    for a in range(4,10):
        walls[i][a]={0:F((-1)**(a+i),a+2*i+1),1:F(1,a+11*i)}
delta=add(walls[1][3],walls[2][3])
ki=recip(kappa)
u=shift(mul(delta,ki,GEOM),-1)
mu=add(u,{-1:F(1,6)})
assert not mu.get(-1,0)
M={r+1:c/F(r+1) for r,c in mu.items() if r+1<=GEOM}
weight=mul(expseries(scale(M,6)),ki,GEOM,0) # full density t^-2 * weight
ellbar=add(scale(mul(deriv(tau),shift(ki,-1),GEOM),F(-1,2)),scale(u,-1))
xi1=add(deriv(x),scale(mul(tau,y,GEOM),-1))
xi2=add(deriv(y),mul(tau,x,GEOM))
eta1=add(deriv(xi1),scale(mul(tau,xi2,GEOM),-1))
eta2=add(deriv(xi2),mul(tau,xi1,GEOM))
K=add(mul(x,x,GEOM),mul(y,y,GEOM)); k2=F(2)

def aadd(*ps):
    out={}
    for p in ps:
        for key,c in p.items(): out[key]=out.get(key,F(0))+c
    return {key:c for key,c in out.items() if c}
def ascale(p,c): return {key:c*v for key,v in p.items() if c*v}
def amul(p,g):
    out={}
    for (q,cs,r),c in p.items():
        for s,d in g.items():
            if LOW<=r+s<=HIGH:
                key=(q,cs,r+s);out[key]=out.get(key,F(0))+c*d
    return {key:c for key,c in out.items() if c}
def inject(p,q,cs): return {(q,cs,r):c for r,c in p.items()}
def linear(p,b,c):
    out={}
    for (q,cs,r),v in p.items():
        # Multiplication by b X+c Y in signed real angular tags.
        choices=((q+1,0,b,1),(q-1,0,b,1),(q+1,1,c,1),(q-1,1,c,-1)) if cs==0 else (
                 (q+1,1,b,1),(q-1,1,b,1),(q+1,0,c,-1),(q-1,0,c,1))
        for qq,cc,g,sgn in choices:
            for s,d in g.items():
                if LOW<=r+s<=HIGH:
                    key=(qq,cc,r+s);out[key]=out.get(key,F(0))+F(sgn,2)*v*d
    return {key:c for key,c in out.items() if c}
def rho(p,a):
    for _ in range(a): p=linear(p,x,y)
    return p
def cos4(j):return (1,0,-1,0)[j%4]
def sin4(j):return (0,1,0,-1)[j%4]

@lru_cache(None)
def wallpower(i,m,h):
    if h==0:return {0:F(1)} if m==0 else {}
    return add(*(mul(wallpower(i,m-(a-1),h-1),g)
                 for a,g in walls[i].items() if m>=a-1))
def binpoly(z,r):return F(math.prod(z-i for i in range(r)),math.factorial(r))

def run(n):
    ell=add(ellbar,scale(u,-n))
    def D(p):
        out={}
        for (q,cs,r),c in p.items():
            if r and LOW<=r-1<=HIGH:
                key=(q,cs,r-1);out[key]=out.get(key,F(0))+r*c
        out=aadd(out,amul(p,ell))
        rot={}
        for (q,cs,r),c in p.items():
            for s,d in tau.items():
                if LOW<=r+s<=HIGH:
                    key=(q,1-cs,r+s)
                    rot[key]=rot.get(key,F(0))+(1 if cs==0 else -1)*(n+q)*c*d
        return aadd(out,rot)
    def Q(p,a):
        terms=[ascale(rho(D(D(p)),a),a+1),ascale(rho(amul(p,K),a),F(a+1,4))]
        if a:
            terms.extend([ascale(rho(linear(D(p),xi1,xi2),a-1),a*(a+1)),
                          ascale(rho(linear(p,eta1,eta2),a-1),F(a*(a+1),4))])
        if a>=2:terms.append(ascale(rho(linear(linear(p,xi1,xi2),xi1,xi2),a-2),F(5*a*(a-1)*(a+1),24)))
        if a==0:terms.append(ascale(p,k2))
        return aadd(*terms)
    @lru_cache(None)
    def coeff(j,q,h):
        a=n+(j+q)//2;b=(j-q)//2
        return sum((-1)**(h-v)*binpoly(a,v)*binpoly(b,h-v) for v in range(h+1))
    def wall(states,target,i):
        out={}
        for j,state in states.items():
            if j>=target:continue
            for (q,cs,r),c in state.items():
                for h in range(1,target-j+1):
                    angle=h if i==1 else q+h
                    trig=cos4(angle) if cs==0 else sin4(angle)
                    if trig:
                        factor=c*trig*coeff(j,q,h)
                        if factor:out=add(out,mul({r:factor},wallpower(i,target-j,h)))
        return out
    def build(free,terminal):
        states={0:{(0,1,0):F(1)}};rows={}
        for j in range(1,terminal+1):
            source=ascale(aadd(*(Q(states[j-2-a],a) for a in range(j-1))),-1) if j>=2 else {}
            part={key:c/F((j-key[0])*(2*n+j+key[0])) for key,c in source.items()}
            u1=wall(states,j,1);u2=wall(states,j,2)
            first={};second={}
            for (q,cs,r),c in part.items():
                if cs==0:first[r]=first.get(r,F(0))+c
                if j%2 and cs==1:second[r]=second.get(r,F(0))+sin4(q)*c
                if j%2==0 and cs==0:second[r]=second.get(r,F(0))+(1-cos4(j)*cos4(q))*c
            section=aadd(part,inject(scale(add(u1,first),-1),j,0))
            if j%2:section=aadd(section,inject(scale(add(u2,second),-sin4(j)),j,1))
            else:
                rows[j]=add(u1,scale(u2,-cos4(j)),second)
                section=aadd(section,inject(free.get(j,{}),j,1))
            states[j]=section
        return rows
    def inv(g,l):
        out={}
        for r in range(LOW,HIGH+1):
            rest=sum((a*(r-j)+2*l*delta.get(j,F(0)))*out.get(r-j,F(0))
                     for j,a in kappa.items() if j>=1)
            # delta may have a degree absent from kappa, keep its term too.
            rest+=sum(2*l*d*out.get(r-j,F(0)) for j,d in delta.items() if j>=1 and j not in kappa)
            out[r]=(g.get(r,F(0))-rest)/(kappa[0]*(r-F(l,3)))
        return {r:c for r,c in out.items() if c}
    r1=build({},4);z1=scale(inv(r1[4],1),F(-(n+3),n+2))
    r2=build({2:z1},6);z2=scale(inv(r2[6],2),F(-(n+5),n+4))
    r3=build({2:z1,4:z2},8)
    # Zero rows checked only below the positive truncation guard band.
    for j in (2,4,6):
        assert all(not c.visible(0) for r,c in r3[j].items() if r<=4),(str(n),j)
    global LAST_DENSITY, LAST_INVERSES, LAST_ROWS
    LAST_DENSITY = {str(r): (c/n).visible(0) for r,c in sorted(r3[8].items())
                    if (c/n).visible(0)}
    LAST_INVERSES = {str(l): {str(r): c.visible(0) for r,c in sorted(z.items()) if c.visible(0)}
                     for l,z in [(1,z1),(2,z2)]}
    LAST_ROWS = {str(j): {str(r):c.visible(0) for r,c in sorted(row.items()) if c.visible(0)}
                 for j,row in [(4,r1[4]),(6,r2[6])]}
    C=sum(c*weight.get(1-r,F(0)) for r,c in r3[8].items())/n
    print(json.dumps({'parameter':str(n),'coefficients_through_constant':C.visible(0)}),flush=True)
    return C

if __name__=='__main__':
    import sys, time
    location=sys.argv[1] if len(sys.argv)>1 else 'infinity'
    n=F({-1:1}) if location=='infinity' else F(int(location))+F({1:1})
    started=time.time()
    c=run(n)
    data={'purpose':'Exact complete Q3 Laurent coefficient audit, not physical origins or root search',
          'location':location,'prime':MOD,'epsilon_range':[ELOW,EHIGH],
          'P':1,'laurent_guard':{'low':LOW,'high':HIGH,'geometry_high':GEOM},
          'coefficients_through_constant':c.visible(0),'elapsed_seconds':time.time()-started,
          'complete_unweighted_density_t_coefficients':LAST_DENSITY,
          'both_complete_inverse_t_coefficients':LAST_INVERSES,
          'both_complete_forcing_t_coefficients':LAST_ROWS,
          'geometry':{'x':str(x),'y':str(y),'kappa':str(kappa),'walls':str(walls),'k_squared':str(k2)},
          'scope':'Formal-source algebra diagnostic only. No realization or universal cancellation claim.'}
    dest=Path(__file__).with_name(Path(__file__).stem+'_'+location+'.json')
    dest.write_text(json.dumps(data,indent=2)+'\n')
    print(json.dumps({'output':str(dest),'elapsed_seconds':data['elapsed_seconds']}),flush=True)

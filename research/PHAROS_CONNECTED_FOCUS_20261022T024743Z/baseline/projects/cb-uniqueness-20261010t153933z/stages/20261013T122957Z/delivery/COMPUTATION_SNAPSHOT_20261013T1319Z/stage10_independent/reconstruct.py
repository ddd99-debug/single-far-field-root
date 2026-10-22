#!/usr/bin/env python3
"""Fresh Stage10 complex-monomial reconstruction.

Run ONLY through pharos compute, default tier.  Exact rational functions of
indeterminate n and finite s-Taylor jets. This is a check of the formulas in
PROOF.md, not a claim that a sampled geometry is an actual physical field.
No author sources or previous reconstruction programs are read.
"""
import argparse
from datetime import datetime, timezone
import hashlib
import json
import math
import time
from pathlib import Path
import sympy as sp
from sympy.polys.fields import field
from sympy.polys.domains import QQ_I

K, NVAR = field('n', QQ_I)
II = K.from_expr(sp.I)
ORDER = 7


def cv(v):
    return v if hasattr(v, 'field') else K(v)


class Jet:
    """Taylor coefficients (factorials included); last entries may be unused."""
    def __init__(self, coeff):
        if isinstance(coeff, Jet):
            self.c = coeff.c
        elif isinstance(coeff, (list, tuple)):
            self.c = tuple(cv(x) for x in coeff) + (K.zero,) * (ORDER+1-len(coeff))
        else:
            self.c = (cv(coeff),) + (K.zero,) * ORDER

    def __add__(self, other):
        other = Jet(other)
        return Jet([a+b for a,b in zip(self.c,other.c)])

    __radd__ = __add__

    def __neg__(self):
        return Jet([-a for a in self.c])

    def __sub__(self, other):
        return self + (-Jet(other))

    def __rsub__(self, other):
        return Jet(other) + (-self)

    def __mul__(self, other):
        other = Jet(other)
        return Jet([sum((self.c[k]*other.c[j-k] for k in range(j+1)
                         if self.c[k] and other.c[j-k]), K.zero)
                    for j in range(ORDER+1)])

    __rmul__ = __mul__

    def inv(self):
        assert self.c[0]
        out = [1/self.c[0]]
        for j in range(1,ORDER+1):
            out.append(-sum((self.c[k]*out[j-k] for k in range(1,j+1)),K.zero)/self.c[0])
        return Jet(out)

    def __truediv__(self, other):
        if not isinstance(other, Jet):
            return Jet([a/cv(other) for a in self.c])
        return self*other.inv()

    def __pow__(self, k):
        if k < 0:
            return self.inv()**(-k)
        out = Jet(1)
        for _ in range(k):
            out = out*self
        return out

    def ds(self):
        return Jet([(j+1)*self.c[j+1] for j in range(ORDER)] + [0])


def add(*polys):
    out = {}
    for p in polys:
        for key,val in p.items():
            out[key] = out.get(key,Jet(0))+val
    return out


def scale(p,c):
    return {key:val*c for key,val in p.items()}


def mul_low(p,q):
    out = {}
    for (branch,a,b),v in p.items():
        for (c,d),w in q.items():
            key = (branch,a+c,b+d)
            out[key] = out.get(key,Jet(0))+v*w
    return out


def low_mul(p,q):
    out = {}
    for (a,b),v in p.items():
        for (c,d),w in q.items():
            key=(a+c,b+d)
            out[key]=out.get(key,Jet(0))+v*w
    return out


def low_power(p,j):
    out = {(0,0):Jet(1)}
    for _ in range(j):
        out=low_mul(out,p)
    return out


def binom(v,j):
    out=K.one
    for d in range(j):
        out=out*(v-d)/(d+1)
    return out


class Reconstruction:
    def __init__(self,n,geometry):
        self.n=n
        self.g=geometry
        x,y,tau=geometry['x'],geometry['y'],geometry['tau']
        self.tau=tau
        self.delta=geometry['a'][3]+geometry['b'][3]
        self.ell=-tau.ds()/(2*tau)-(n+1)*self.delta/tau
        self.Kc=x*x+y*y
        xi1,xi2=x.ds()-tau*y,y.ds()+tau*x
        eta1,eta2=xi1.ds()-tau*xi2,xi2.ds()+tau*xi1
        self.rho={(1,0):(x-II*y)/2,(0,1):(x+II*y)/2}
        self.beta={(1,0):(xi1-II*xi2)/2,(0,1):(xi1+II*xi2)/2}
        self.dbeta={(1,0):(eta1-II*eta2)/2,(0,1):(eta1+II*eta2)/2}
        self.rhopow=[low_power(self.rho,j) for j in range(5)]
        self.wallpow={}
        for side in ('a','b'):
            table={(0,0):Jet(1)}
            for l in range(1,7):
                for d in range(l,7):
                    table[l,d]=sum((table.get((l-1,d-k),Jet(0))*geometry[side][k+1]
                                    for k in range(1,d+1)),Jet(0))
            self.wallpow[side]=table

    def pq(self,key):
        branch,a,b=key
        return (self.n+a,K(b)) if branch==0 else (K(a),self.n+b)

    def H(self,j,c=1):
        return {(0,j,0):Jet(c)/(2*II),(1,0,j):-Jet(c)/(2*II)}

    def C(self,j,c=1):
        return {(0,j,0):Jet(c)/2,(1,0,j):Jet(c)/2}

    def D(self,p):
        out={}
        for key,c in p.items():
            a,b=self.pq(key)
            out[key]=c.ds()+(self.ell-II*(a-b)*self.tau)*c
        return out

    def Q(self,j,p):
        first=mul_low(add(self.D(self.D(p)),scale(p,self.Kc/4)),self.rhopow[j])
        out=scale(first,j+1)
        if j==0:
            out=add(out,scale(p,self.g['k2']))
        if j>=1:
            out=add(out,scale(mul_low(self.D(p),low_mul(self.rhopow[j-1],self.beta)),j*(j+1)),
                    scale(mul_low(p,low_mul(self.rhopow[j-1],self.dbeta)),K(j*(j+1))/4))
        if j>=2:
            out=add(out,scale(mul_low(p,low_mul(self.rhopow[j-2],low_mul(self.beta,self.beta))),
                              K(5*(j+1)*j*(j-1))/24))
        return out

    def inverse(self,p):
        out={}
        for (branch,a,b),v in p.items():
            pexp,qexp=self.pq((branch,a,b))
            out[branch,a+1,b+1]=v/(4*(pexp+1)*(qexp+1))
        return out

    def source(self,rows,j):
        return scale(add(*(self.Q(q,rows[j-2-q]) for q in range(j-1))),-1)

    def wall(self,p,d,side):
        """Coefficient d above the homogeneous degree, wall2 divided by sigma_n."""
        out=Jet(0)
        for key,c in p.items():
            branch,a,b=key
            pexp,qexp=self.pq(key)
            total=Jet(0)
            for l in range(d+1):
                bv=sum(((-1)**v*binom(pexp,l-v)*binom(qexp,v) for v in range(l+1)),K.zero)
                total=total+(II**l*bv)*self.wallpow[side].get((l,d),Jet(0))
            phase=II**(a-b) if side=='b' else K.one
            out=out+c*total*phase
        return out

    def ray(self,p,side):
        return self.wall(p,0,side)

    def section(self,rows,j,resonance=0):
        particular={} if j==1 else self.inverse(self.source(rows,j))
        t1=-sum((self.wall(rows[i],j-i,'a') for i in range(j)),Jet(0))
        t2=-sum((self.wall(rows[i],j-i,'b') for i in range(j)),Jet(0))
        u=t1-self.ray(particular,'a')
        v=t2-self.ray(particular,'b')
        if j%2==0:
            return add(particular,self.C(j,u),self.H(j,resonance))
        ep,em=II**j,(-II)**j
        cp=(v-em*u)/(ep-em)
        cm=(ep*u-v)/(ep-em)
        return add(particular,{(0,j,0):cp,(1,0,j):cm})

    def projection_div_r(self,p):
        out=Jet(0)
        for key,c in p.items():
            branch,a,b=key
            if a%2==0 and b%2==0:
                pexp,qexp=self.pq(key)
                out=out+c/(2*(pexp+1)*(qexp+1))
        return out

    def residual_div_Ar(self,rows,j):
        src=self.source(rows,j)
        boundary=sum((self.wall(rows[i],j-i,'a')-(-1)**(j//2)*self.wall(rows[i],j-i,'b')
                      for i in range(j)),Jet(0))
        return self.projection_div_r(src)+boundary

    def first(self):
        rows=[self.H(0)]
        for j in range(1,4):
            rows.append(self.section(rows,j))
        return rows,self.residual_div_Ar(rows,4)/self.n

    def forced_Z(self,Fn,C):
        lam=-2*self.delta/self.tau
        forcing=-(self.n*(self.n+3)/(self.n+2))*Fn/self.tau
        out=[cv(C)]
        for j in range(ORDER):
            rhs=forcing.c[j]+sum((lam.c[k]*out[j-k] for k in range(j+1)),K.zero)
            out.append(rhs/(j+1))
        return Jet(out)

    def full(self,C):
        initial,Fn=self.first()
        Z=self.forced_Z(Fn,C)
        rows=initial[:2]
        rows.append(self.section(rows,2,Z))
        for j in range(3,6):
            rows.append(self.section(rows,j))
        return rows,Fn,Z,self.residual_div_Ar(rows,6)/self.n

    def terminal_kernel(self,source):
        a,e=self.g['a'][2],self.g['b'][2]
        out=Jet(0)
        for key,c in source.items():
            branch,ash,bsh=key
            p,q=self.pq(key)
            out=out+c*((e+II*a)/(2*(q+1)) if bsh%2==0 else (e-II*a)/(2*(p+1)))
        return out

    def eliminated_final(self,rows):
        t1=-sum((self.wall(rows[i],5-i,'a') for i in range(5)),Jet(0))
        t2=-sum((self.wall(rows[i],5-i,'b') for i in range(5)),Jet(0))
        lower=sum((self.wall(rows[i],6-i,'a')+self.wall(rows[i],6-i,'b') for i in range(5)),Jet(0))
        terminal=(self.n+5)*(self.g['a'][2]*t2-self.g['b'][2]*t1)+self.terminal_kernel(self.source(rows,5))
        return (self.projection_div_r(self.source(rows,6))+lower+terminal)/self.n


def geometry(kind):
    if kind=='constant':
        # Local algebra probe. These numbers do not assert a global D0 geometry.
        g={name:Jet(val) for name,val in [('x',1),('y',2),('tau',1),('k2',3)]}
        g['a']={j:Jet(v) for j,v in zip(range(2,8),[1,2,-1,3,2,0])}
        g['b']={j:Jet(v) for j,v in zip(range(2,8),[-1,1,2,-2,1,0])}
    else:
        g={'x':Jet([1,1,-1]),'y':Jet([2,-1,1]),'tau':Jet([1,1,1]),'k2':Jet(3)}
        g['a']={j:Jet([v,(-1)**j,j-2]) for j,v in zip(range(2,8),[1,2,-1,3,2,0])}
        g['b']={j:Jet([v,(-1)**(j+1),3-j]) for j,v in zip(range(2,8),[-1,1,2,-2,1,0])}
        g['a'][7]=Jet(0);g['b'][7]=Jet(0)
    return g


def factored(v):
    return str(sp.factor(v.as_expr()))


def accepted_first(rec):
    """Allowed baseline's explicit first load, for a cross-check only."""
    g=rec.g;n=rec.n
    x,y,t=g['x'],g['y'],g['tau']
    a,b,c,d1=[g['a'][j] for j in range(2,6)]
    e,f,gg,d2=[g['b'][j] for j in range(2,6)]
    delta=b+f;v=(f-b)/2;kc=x*x+y*y;v0=g['k2']+kc/4
    l0=-t.ds()/(2*t)
    xi1,xi2=x.ds()-t*y,y.ds()+t*x
    eta1,eta2=xi1.ds()-t*xi2,xi2.ds()+t*xi1
    S=x*xi2+y*xi1;E=x*xi1-y*xi2;T2=x*eta2+y*eta1
    vs=v0-t*t-t.ds().ds()/(2*t)+3*t.ds()**2/(4*t*t)
    def JJ(z):
        return z.ds().ds()-2*t.ds()/t*z.ds()+(kc-9*t*t-2*t.ds().ds()/t+3*(t.ds()/t)**2)*z
    gm=x*y*(l0.ds()+l0*l0-t*t)+S*l0+t*E+kc*x*y/4+T2/4+5*xi1*xi2/12
    R=(v/2-a*e)*vs+(-a*JJ(x)+e*JJ(y))/8+3*t*(a*y.ds()+e*x.ds())/4-t.ds()*(a*y+e*x)/8+gm/4
    B=2*(a*gg+e*c)+(-2*a*e+3*v)*(a*a+e*e)-delta*(a*a-e*e)/2
    B=B+t*(a*a.ds()-e*e.ds())-a*e*t*t-a.ds()*e.ds()-t*(a.ds()*y+e.ds()*x)
    B=B-3*delta*(a*y+e*x)-delta*(x*x-y*y)-t*t*x*y/2
    B=B+(delta/t)**2*(-2*a*e-a*x+e*y+v+x*y/2)
    B=B+delta/t*(-2*(a*e).ds()-a.ds()*x+e.ds()*y+v.ds())+v*t*t
    LL=delta*(a*a-e*e)+t*(a*a.ds()-e*e.ds())
    V=(a*e).ds()/t+(a.ds()*x-e.ds()*y)/(2*t)+(b.ds()-f.ds())/(4*t)
    V=V+delta/(t*t)*(2*a*e+a*x-e*y+(b-f)/2-x*y/2)+3*(a*y+e*x)/2+(x*x-y*y)/2
    SD=t*V.ds()+2*delta*V
    return d1-d2+B+n*LL+R/(n+1)+(SD-R)/(n+3)


def cartesian_audit(rec,rows,G,n):
    """Independent Cartesian differentiation, wall substitution and projection."""
    def padd(*polys):
        out={}
        for poly in polys:
            for key,val in poly.items():
                out[key]=out.get(key,Jet(0))+val
        return out
    def pscale(poly,c):
        return {key:val*c for key,val in poly.items()}
    def pmul(p,q):
        out={}
        for (a,b),v in p.items():
            for (c,d),w in q.items():
                key=(a+c,b+d)
                out[key]=out.get(key,Jet(0))+v*w
        return out
    def ppow(p,j):
        out={(0,0):Jet(1)}
        for _ in range(j):out=pmul(out,p)
        return out
    def convert(poly):
        out={}
        for (branch,a,b),val in poly.items():
            p,q=(n+a,b) if branch==0 else (a,n+b)
            for k in range(p+1):
                for l in range(q+1):
                    key=(p+q-k-l,k+l)
                    coeff=math.comb(p,k)*math.comb(q,l)*II**k*(-II)**l
                    out[key]=out.get(key,Jet(0))+val*coeff
        return out
    def jrot(poly):
        out={}
        for (a,b),c in poly.items():
            if a:out[a-1,b+1]=out.get((a-1,b+1),Jet(0))-a*c
            if b:out[a+1,b-1]=out.get((a+1,b-1),Jet(0))+b*c
        return out
    def D(poly):
        return padd({key:c.ds()+rec.ell*c for key,c in poly.items()},pscale(jrot(poly),-rec.tau))
    def lap(poly):
        out={}
        for (a,b),c in poly.items():
            if a>=2:out[a-2,b]=out.get((a-2,b),Jet(0))+a*(a-1)*c
            if b>=2:out[a,b-2]=out.get((a,b-2),Jet(0))+b*(b-1)*c
        return out
    g=rec.g;x,y,tau=g['x'],g['y'],g['tau']
    xi1,xi2=x.ds()-tau*y,y.ds()+tau*x
    eta1,eta2=xi1.ds()-tau*xi2,xi2.ds()+tau*xi1
    rho={(1,0):x,(0,1):y};beta={(1,0):xi1,(0,1):xi2};dbeta={(1,0):eta1,(0,1):eta2}
    kc=x*x+y*y
    rpow=[ppow(rho,j) for j in range(5)]
    def Q(j,p):
        # Explicit Q0--Q4, independent of the general binomial operator code.
        cD2=[1,2,3,4,5][j]
        cBD=[0,2,6,12,20][j]
        cDB=[K(0),K(1)/2,K(3)/2,K(3),K(5)][j]
        cBB=[K(0),K(0),K(5)/4,K(5),K(25)/2][j]
        out=padd(pscale(pmul(rpow[j],D(D(p))),cD2),pscale(pmul(rpow[j],p),cD2*kc/4))
        if j==0:out=padd(out,pscale(p,g['k2']))
        if j>=1:out=padd(out,pscale(pmul(pmul(rpow[j-1],beta),D(p)),cBD),
                            pscale(pmul(pmul(rpow[j-1],dbeta),p),cDB))
        if j>=2:out=padd(out,pscale(pmul(pmul(rpow[j-2],pmul(beta,beta)),p),cBB))
        return out
    cart=[convert(p) for p in rows]
    def zero(poly,label):
        for key,c in poly.items():
            assert not c.c[0],(label,key,factored(c.c[0]))
    for j in range(1,6):
        source={} if j==1 else pscale(padd(*(Q(q,cart[j-2-q]) for q in range(j-1))),-1)
        zero(padd(lap(cart[j]),pscale(source,-1)),('PDE',j))
    def wall(poly,d,side):
        out=Jet(0)
        for (a,b),c in poly.items():
            power=b if side=='a' else a
            sign=1 if side=='a' else (-1)**a
            out=out+c*sign*rec.wallpow[side].get((power,d),Jet(0))
        return out
    for j in range(1,6):
        for side in ('a','b'):
            trace=sum((wall(cart[i],j-i,side) for i in range(j+1)),Jet(0))
            assert not trace.c[0],('Cartesian wall',j,side,factored(trace.c[0]))
    F=pscale(padd(*(Q(q,cart[4-q]) for q in range(5))),-1)
    r=n+6
    # Green identity applied to the finite Cartesian X-antiderivative inverse.
    proj=sum((c*((-1)**(b//2)*K(math.factorial(a)*math.factorial(b))/math.factorial(r))
              for (a,b),c in F.items() if b%2==0),Jet(0))
    sigma_r=(-1)**(r//2)
    boundary=sum((wall(cart[i],6-i,'a')-sigma_r*wall(cart[i],6-i,'b') for i in range(6)),Jet(0))
    Gcart=(proj+boundary)/n
    assert not Gcart.c[0]-G.c[0],('Cartesian terminal residual',factored(Gcart.c[0]-G.c[0]))
    def merged(poly):
        out={}
        for (branch,a,b),c in poly.items():
            key=(n+a,b) if branch==0 else (a,n+b)
            out[key]=out.get(key,Jet(0))+c
        return out
    source2=merged(rec.source(rows,4))
    source4=merged(rec.source(rows,6))
    return {
        'PDE_rows_checked':list(range(n+1,n+6)),
        'both_cartesian_walls_through':n+5,
        'independent_cartesian_residual':factored(Gcart.c[0]),
        'row_complex_tag_counts':[len(p) for p in rows],
        'row_merged_monomial_counts':[len(merged(p)) for p in rows],
        'first_row_constant_angular_coefficient':factored(source2.get(((n+2)//2,(n+2)//2),Jet(0)).c[0]),
        'second_row_constant_angular_coefficient':factored(source4.get(((n+4)//2,(n+4)//2),Jet(0)).c[0]),
        'constant_modes_retained':True,
    }


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--geometry',choices=['constant','varying'],default='constant')
    parser.add_argument('--numeric-n',type=int)
    parser.add_argument('--cartesian-audit',action='store_true')
    args=parser.parse_args()
    n=NVAR if args.numeric_n is None else K(args.numeric_n)
    start=time.time()
    print('START',args.geometry,'n=',n,'Taylor order=',ORDER,flush=True)
    g=geometry(args.geometry)
    r=Reconstruction(n,g)
    rows,Fn,Z,G=r.full(0)
    print('C0 ROWS DONE',round(time.time()-start,3),flush=True)
    Ge=r.eliminated_final(rows)
    assert G.c[0]==Ge.c[0], 'terminal elimination mismatch'
    checks={'terminal_elimination':True}
    Fknown=accepted_first(r)
    assert not Fn.c[0]-Fknown.c[0],'accepted first load mismatch'
    checks['accepted_first_load']=True
    for j in range(1,6):
        for side in ('a','b'):
            defect=r.ray(rows[j],side)+sum((r.wall(rows[i],j-i,side) for i in range(j)),Jet(0))
            assert not defect.c[0], ('wall',j,side,factored(defect.c[0]))
    checks['walls_through_n_plus_5']=True
    _,_,_,G1=r.full(1)
    rm=Reconstruction(n+2,g)
    _,Fm=rm.first()
    expected=(n+2)/n*Fm.c[0]  # w(0)=1, eta=1
    assert G1.c[0]-G.c[0]==expected,'C-shift mismatch'
    checks['C_shift_all_n_at_probe_jet']=True
    # Restore a genuinely nonconstant new amplitude Y=y_n/A and its odd response.
    Y=Jet([1,2,3])
    rowsY=rows[:4]
    rowsY.append(r.section(rowsY,4,Y))
    rowsY.append(r.section(rowsY,5))
    GY=r.residual_div_Ar(rowsY,6)/n
    deltaY=(n+4)/(n*(n+5))*(r.tau*Y.ds()+4*r.delta*Y)
    assert not GY.c[0]-G.c[0]-deltaY.c[0],'new y-amplitude normalization mismatch'
    checks['new_y_full_transport_normalization']=True
    print('C-SHIFT DONE',round(time.time()-start,3),flush=True)
    # Highest wall terms enter only the terminal boundary substitution.
    gp=geometry(args.geometry)
    gp['a'][7]=Jet(3);gp['b'][7]=Jet(-2)
    rp=Reconstruction(n,gp)
    Gp=rp.residual_div_Ar(rows,6)/n
    top_difference=Gp.c[0]-G.c[0]
    print('TOP-WALL DIFFERENCE',factored(top_difference),flush=True)
    assert not top_difference-K.one,'seventh wall sign/scale mismatch'
    checks['top_wall_plus_sign_and_unit_normalized_coefficient']=True
    result={
        'completed_utc':datetime.now(timezone.utc).isoformat(),
        'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'geometry':args.geometry,'n':'indeterminate even n' if args.numeric_n is None else args.numeric_n,
        'scope':'exact local algebra checks; no physical realization asserted',
        'seconds':round(time.time()-start,3),'checks':checks,
        'first_load_at_s0':factored(Fn.c[0]),'second_lower_load_C0_at_s0':factored(G.c[0]),
        'C_shift_at_s0':factored(G1.c[0]-G.c[0]),
        'row_tag_counts':[len(p) for p in rows],
        'denominator_at_probe':str(sp.factor(G.c[0].denom.as_expr())),
        'numerator_degree_at_probe':G.c[0].numer.degree(),
        'denominator_degree_at_probe':G.c[0].denom.degree(),
    }
    if args.cartesian_audit:
        assert args.numeric_n is not None,'Cartesian audit requires a positive even numeric n'
        result['cartesian_audit']=cartesian_audit(r,rows,G,args.numeric_n)
        result['seconds']=round(time.time()-start,3)
    outfile=Path(__file__).with_name('result_'+args.geometry+('_n'+str(args.numeric_n) if args.numeric_n else '_all_n')+'.json')
    outfile.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2),flush=True)


if __name__=='__main__':
    main()

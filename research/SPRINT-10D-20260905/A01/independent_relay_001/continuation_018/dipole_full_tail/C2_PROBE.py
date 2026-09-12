"""Heuristic second-order physical self-phase test; NOT a proof.

Repeats finite first-order parity solve at increasing cutoffs, projects the
actual quadratic current, and examines uniquely forced outgoing coefficients.
All calculations use Decimal and the standard library; no external models.
"""
from pathlib import Path
from decimal import Decimal as D, getcontext
import json, time
import PROBE as p

C,I=p.C,p.I
getcontext().prec=200

def first(n):
    a,b=p.A,p.B; ja,ya=p.base.jy(a,n+4); jb,yb=p.base.jy(b,n+4)
    ha=[C(x,y) for x,y in zip(ja,ya)]; hb=[C(x,y) for x,y in zip(jb,yb)]
    t=[hb[l]/ha[l] for l in range(n+5)]; t[1]=C(yb[1]/ya[1])
    c=lambda j:D(j*(j-1))/D(2*j+1)
    ff=[(I/2)*[C(1),-I,C(-1),I][j%4]*t[j].im*ha[j] for j in range(n+5)]
    H={j:C() for j in range(n+6)}
    for parity in (0,1):
        rows=list(range(parity,n,2)); cp=[]; yp=[]
        for ii,j in enumerate(rows):
            lo=-I*c(j)*t[j].im
            diag=t[j+2]-t[j].conj()+I*c(j)*t[j].im+I*c(j+2)*t[j+2].im
            up=-I*(2+c(j+2))*t[j+2].im
            rhs=ff[j]-ff[j+2]
            piv=diag if not ii else diag-lo*cp[-1]
            val=rhs if not ii else rhs-lo*yp[-1]
            cp.append(up/piv); yp.append(val/piv)
        x=C()
        for ii in range(len(rows)-1,-1,-1):
            x=yp[ii]-cp[ii]*x; H[rows[ii]+2]=x
    G=[C(),C()]+[H[j]-H[j+2] for j in range(2,n+2)]
    # Inner m=0 trace from the exact angular K relation, before a finite tail.
    f=[(-j*(j-1)*G[j]+2*(2*j+1)*H[j+2]).conj() for j in range(n+2)]
    inc=[C(1),I,C(-1),-I]
    z0=[(f[j]-(2*j+1)*inc[j%4]*ja[j])/ha[j] for j in range(n+2)]
    return G,z0,ja,ya,jb,yb,ha,hb

def kmul(a):
    n=len(a); out=[C() for _ in range(n)]
    for l,v in enumerate(a):
        out[l]+=-l*(l-1)*v
        for j in range(l-2,-1,-2): out[j]+=2*(2*j+1)*v
    return out

def legendre_polys(n):
    ans=[[D(1)],[D(0),D(1)]]
    for l in range(1,n):
        v=[D(0)]*(l+2)
        for j,c in enumerate(ans[-1]): v[j+1]+=D(2*l+1)*c/D(l+1)
        for j,c in enumerate(ans[-2]): v[j]-=D(l)*c/D(l+1)
        ans.append(v)
    return ans[:n+1]

def monomial(coeff,polys):
    out=[C() for _ in coeff]
    for l,v in enumerate(coeff):
        for j,c in enumerate(polys[l]): out[j]+=v*c
    return out

def multiply(a,b):
    out=[C() for _ in range(len(a)+len(b)-1)]
    for j,x in enumerate(a):
        for l,y in enumerate(b): out[j+l]+=x*y
    return out

def to_legendre_real(poly,polys):
    rem=poly[:]; ans=[D(0)]*len(poly)
    for l in range(len(poly)-1,-1,-1):
        ans[l]=rem[l]/polys[l][l]
        for j,c in enumerate(polys[l]): rem[j]-=ans[l]*c
    return ans

def compute(n):
    G,z0,ja,ya,jb,yb,ha,hb=first(n); degree=n+1
    polys=legendre_polys(2*degree)
    dat=[]
    for r,jy,hy in ((p.A,ja,ha),(p.B,jb,hb)):
        jp=[-jy[1]]+[jy[l-1]-D(l+1)*jy[l]/r for l in range(1,n+2)]
        hp=[-hy[1]]+[hy[l-1]-hy[l]*D(l+1)/r for l in range(1,n+2)]
        inc=[C(1),I,C(-1),-I]
        # For the finite model p is truncated at this cutoff as well; this
        # limitation must disappear under the independent increasing-N check.
        f0=[(2*l+1)*inc[l%4]*jy[l]+z0[l]*hy[l] for l in range(n+2)]
        g0=[(2*l+1)*inc[l%4]*jp[l]+z0[l]*hp[l] for l in range(n+2)]
        f2=kmul([G[l]*hy[l]/ha[l] for l in range(n+2)])
        g2=kmul([G[l]*hp[l]/ha[l] for l in range(n+2)])
        fmon=monomial(f0,polys); g0mon=monomial(g0,polys); g2mon=monomial(g2,polys)
        terms1=multiply(fmon,g2mon); terms2=multiply([x.conj() for x in fmon],g0mon)
        pp=to_legendre_real([(x+y).im for x,y in zip(terms1,terms2)],polys)
        cj=jp[1]
        rl=[D(0)]
        for l in range(1,2*degree+1):
            rl.append(D(2*(2*l+1))/D(l*(l+1))/cj*sum(pp[q] for q in range(l-1,-1,-2)))
        trace_defect=max((f2[l]-f0[l].conj()).abs() for l in range(n+2))
        dat.append((rl,trace_defect))
    ra,rb=dat[0][0],dat[1][0]
    fmt=lambda x:format(x,'.14E')
    rows=[]
    for l in (2,3,4,5,8,10,12,16,20,24,28,32,40,48):
        if l>n: continue
        phi=ya[l]*jb[l]-ja[l]*yb[l]
        zr=(ra[l]*jb[l]-ja[l]*rb[l])/phi
        zi=(ya[l]*rb[l]-ra[l]*yb[l])/phi
        z=C(zr,zi)
        rows.append({'l':l,'z_abs':fmt(z.abs()),'inner_outgoing_trace_abs':fmt((z*ha[l]).abs()),
                     'Ra_l':fmt(ra[l]),'Rb_l':fmt(rb[l])})
    return {'first_order_N':n,'first_trace_defects':[fmt(x[1]) for x in dat],
            'l1_current_compatibility_defect':fmt(rb[1]*ya[1]-ra[1]*yb[1]),
            'forced_second_order_coefficients':rows,'status':'DIAGNOSTIC ONLY; NO INFINITE-TAIL CLAIM'}

if __name__=='__main__':
    start=time.time(); results=[]
    for n in (32,48,64,80):
        item=compute(n); results.append(item); print(json.dumps(item),flush=True)
    out={'decimal_precision':getcontext().prec,'elapsed_seconds':time.time()-start,
         'first_order_cutoff_varied':True,'original_gap_closed':False,'sections':results}
    Path(__file__).with_name('C2_OUTPUT.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')

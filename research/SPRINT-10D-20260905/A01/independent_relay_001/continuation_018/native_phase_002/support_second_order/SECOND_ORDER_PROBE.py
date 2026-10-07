"""Heuristic finite-section second-order self-phase rows; never a certificate.

Uses owned byte copies of the two explicitly authorized source scripts, imports
them without running __main__, and creates no bytecode. All angular products and
integrals are polynomial operations at Decimal precision, not quadrature.
"""
import sys
sys.dont_write_bytecode = True
from pathlib import Path
from decimal import Decimal as D, getcontext
from fractions import Fraction as F
import importlib.util, json, time

HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('owned_first_order',HERE/'sources/dipole_full_tail/PROBE.py')
fo=importlib.util.module_from_spec(spec); spec.loader.exec_module(fo)
C=fo.C; I=fo.I
getcontext().prec=180

def padd(a,b):
    out=[C() for _ in range(max(len(a),len(b)))]
    for j,v in enumerate(a): out[j]=out[j]+v
    for j,v in enumerate(b): out[j]=out[j]+v
    return out
def pscale(a,c): return [v*c for v in a]
def pmul(a,b):
    out=[C() for _ in range(len(a)+len(b)-1)]
    for j,x in enumerate(a):
        for k,y in enumerate(b): out[j+k]=out[j+k]+x*y
    return out
def diff(a): return [a[j]*j for j in range(1,len(a))] or [C()]
def conj(a): return [x.conj() for x in a]
def integ(a): return sum((x*C(2)/C(j+1) for j,x in enumerate(a) if j%2==0),C())
def legendre(n):
    p=[[C(1)],[C(),C(1)]]
    for ell in range(1,n):
        p.append(pscale(padd(pscale([C()]+p[-1],2*ell+1),pscale(p[-2],-ell)),C(1)/C(ell+1)))
    return p[:n+1]
def combine(coeff, polys):
    out=[C()]
    for c,p in zip(coeff,polys): out=padd(out,pscale(p,c))
    return out
S2=[C(1),C(),C(-1)]

def first_order(n):
    ja,ya=fo.base.jy(fo.A,n+5); jb,yb=fo.base.jy(fo.B,n+5)
    ha=[C(j,y) for j,y in zip(ja,ya)]; hb=[C(j,y) for j,y in zip(jb,yb)]
    t=[hb[j]/ha[j] for j in range(n+6)]; t[1]=C(yb[1]/ya[1])
    cj=lambda j:D(j*(j-1))/D(2*j+1)
    fj=[(I/2)*[C(1),-I,C(-1),I][j%4]*t[j].im*ha[j] for j in range(n+6)]
    tails={j:C() for j in range(n+7)}
    for parity in (0,1):
        rows=list(range(parity,n,2)); cp=[]; yp=[]
        for ii,j in enumerate(rows):
            lo=-I*cj(j)*t[j].im
            diag=t[j+2]-t[j].conj()+I*cj(j)*t[j].im+I*cj(j+2)*t[j+2].im
            up=-I*(2+cj(j+2))*t[j+2].im
            rhs=fj[j]-fj[j+2]
            pivot=diag if ii==0 else diag-lo*cp[-1]
            val=rhs if ii==0 else rhs-lo*yp[-1]
            cp.append(up/pivot); yp.append(val/pivot)
        xx=C()
        for ii in range(len(rows)-1,-1,-1):
            xx=yp[ii]-cp[ii]*xx; tails[rows[ii]+2]=xx
    G=[C(),C()]+[tails[j]-tails[j+2] for j in range(2,n+2)]
    f=[(-j*(j-1)*G[j]+2*(2*j+1)*tails[j+2]).conj() for j in range(n+2)]
    return ja,ya,jb,yb,ha,hb,t,G,f

def section(n):
    ja,ya,jb,yb,ha,hb,t,G,f=first_order(n)
    L=n+1; P=legendre(2*L+5); Pdd=[diff(diff(p)) for p in P]
    Ai=[C(2*j+1)*[C(1),I,C(-1),-I][j%4] for j in range(L+1)]
    scat=[(f[j]-Ai[j]*ja[j])/ha[j] for j in range(L+1)]
    wall=[]
    for R,jr,yr,hr in [(fo.A,ja,ya,ha),(fo.B,jb,yb,hb)]:
        hp=[hr[j]*D(j)/R-hr[j+1] for j in range(L+1)]
        jp=[jr[j]*D(j)/R-jr[j+1] for j in range(L+1)]
        aval=[Ai[j]*jr[j]+scat[j]*hr[j] for j in range(L+1)]
        ader=[Ai[j]*jp[j]+scat[j]*hp[j] for j in range(L+1)]
        bval=[G[j]*hr[j]/ha[j] for j in range(L+1)]
        bder=[G[j]*hp[j]/ha[j] for j in range(L+1)]
        ap=combine(ader,P); bp=pmul(S2,combine(bder,Pdd))
        g=conj(combine(bval,Pdd))  # imposes full pole divisibility in finite section
        Fwall=pmul(S2,g)
        mismatch=padd(combine(aval,P),pscale(Fwall,-1))
        eta=pscale(padd(pmul(conj(g),ap),pmul(g,bp)),C(2)/C(jr[0]))
        eta=[C(x.im) for x in eta]
        hcoeff=[]
        for ell in range(1,L+1):
            val=integ(pmul(pmul(S2,diff(P[ell])),eta))
            hcoeff.append(-val.re*D(2*ell+1)/D(2*ell*(ell+1)))
        actual_flux=integ(padd(pmul(conj(combine(aval,P)),ap),pmul(conj(pmul(S2,combine(bval,Pdd))),bp))).im
        wall.append({'h':hcoeff,'trace_defect_bound':sum((z.abs() for z in mismatch),D(0)),
                     'r2_actual_flux':R*R*actual_flux})
    rows=[]
    for ell in range(1,L+1):
        rhs=wall[1]['h'][ell-1]-t[ell].re*wall[0]['h'][ell-1]
        x=None if t[ell].im==0 else rhs/t[ell].im
        if ell in [1,2,3,4,5,6,8,10,12,16,20,24,28,32,40,48]:
            rows.append({'ell':ell,'I_l':format(t[ell].im,'.12E'),'R_l':format(rhs,'.12E'),
                         'required_real_inner_coefficient':None if x is None else format(x,'.12E')})
    return {'N':n,'scope':'HEURISTIC ZERO-TAIL FIRST ORDER; SECOND ORDER HOMOGENEOUS VELOCITIES NOT EXHAUSTED',
            'a':str(fo.A),'b':str(fo.B),
            'first_order_trace_defect_polynomial_bound':[format(x['trace_defect_bound'],'.12E') for x in wall],
            'actual_flux_conservation_defect':format(wall[1]['r2_actual_flux']-wall[0]['r2_actual_flux'],'.12E'),
            'self_phase_rows':rows,'original_gap_closed':False}

if __name__=='__main__':
    started=time.time(); out=[]
    for n in (20,32,48):
        row=section(n); out.append(row); print(json.dumps(row),flush=True)
    result={'decimal_precision':getcontext().prec,'sections':out,'elapsed_seconds':time.time()-started,
            'status':'HEURISTIC ONLY; neither smooth second-order existence nor nonexistence certified'}
    (HERE/'OUTPUT.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')

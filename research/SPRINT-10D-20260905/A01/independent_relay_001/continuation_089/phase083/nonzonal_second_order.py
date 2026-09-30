"""C089 lead hostile continuation test. Binary64 discovery, NOT A CERTIFICATE.
Uses full outgoing trial modes on each own current axisymmetric wall.
No actual field is evaluated inside its solid. No packages installed.
"""
import sys, json, math, cmath
from pathlib import Path
OUT=Path(__file__).resolve().parent
sys.path.insert(0,str(OUT/'tasks'/'A2'))
from solver_core import leg,gauss,hankels,factor,rhs_solve
from current_response import radius

def complex_list(a): return [complex(*z) for z in a]
def encode(a): return [[z.real,z.imag] for z in a]

def solve_side(record,L,Q):
    beta=record['control'];co=complex_list(record['coeffs'])[:L+1]
    xs,ws=gauss(Q);h6=hankels(6,L)
    Ps=[leg(x,L) for x in xs]
    # Associated Ferrers P_n^1 = -sqrt(1-x^2) P_n'.
    P1=[[-math.sqrt(1-x*x)*n*(x*p[n]-p[n-1])/(x*x-1) for n in range(1,L+1)] for x,p in zip(xs,Ps)]
    rr=[radius(x,beta) for x in xs];hh=[hankels(r,L) for r in rr]
    dh=[[(1j-1/r)*h[0]]+[h[n-1]-(n+1)*h[n]/r for n in range(1,L+1)] for r,h in zip(rr,hh)]
    d2h=[[(-2/r)*hp[n]-(1-n*(n+1)/(r*r))*h[n] for n in range(L+1)] for r,h,hp in zip(rr,hh,dh)]
    ur=[1j*x*cmath.exp(1j*r*x)+sum(c*p[n]*hp[n]/h6[n] for n,c in enumerate(co)) for x,r,p,hp in zip(xs,rr,Ps,dh)]
    urr=[-x*x*cmath.exp(1j*r*x)+sum(c*p[n]*hpp[n]/h6[n] for n,c in enumerate(co)) for x,r,p,hpp in zip(xs,rr,Ps,d2h)]
    A0=[[math.sqrt(w)*p[n]*h[n]/h6[n] for n in range(L+1)] for w,p,h in zip(ws,Ps,hh)]
    A1=[[math.sqrt(w)*p[n-1]*h[n]/h6[n] for n in range(1,L+1)] for w,p,h in zip(ws,P1,hh)]
    qr0=factor(A0);qr1=factor(A1)
    ea=[[math.sqrt(1-x*x)*p[l] for x,p in zip(xs,Ps)] for l in range(4)]
    wc=[rhs_solve(qr1,[-math.sqrt(w)*e*u for w,e,u in zip(ws,a,ur)]) for a in ea]
    wr=[[sum(c*hp[n]*p[n-1]/h6[n] for n,c in enumerate(col,1)) for hp,p in zip(dh,P1)] for col in wc]
    wf=[[4*math.pi*sum(c*(-1j)**(n+1)*p[n-1]/h6[n] for n,c in enumerate(col,1)) for p in P1] for col in wc]
    zc={};zf={}
    for a in range(4):
        for b in range(a,4):
            # Polarized radial second derivative, m=0 component only.
            trace=[-.5*(ea[a][i]*wr[b][i]+ea[b][i]*wr[a][i]+ea[a][i]*ea[b][i]*urr[i]) for i in range(Q)]
            cc=rhs_solve(qr0,[math.sqrt(w)*g for w,g in zip(ws,trace)])
            zc[f'{a},{b}']=cc
            zf[a,b]=[4*math.pi*sum(c*(-1j)**(n+1)*p[n]/h6[n] for n,c in enumerate(cc)) for p in Ps]
    return xs,ws,wf,zf,{'w_mode1_coeffs':[encode(c) for c in wc],'z_mode0_coeffs':{k:encode(c) for k,c in zc.items()}}

def main():
    import argparse
    pa=argparse.ArgumentParser();pa.add_argument('--L',type=int,default=56);pa.add_argument('--Q',type=int,default=200);args=pa.parse_args()
    rec=json.loads((OUT/'tasks/A2/UPDATE_02.json').read_text())['new_response']
    x,w,wp,zp,cp=solve_side(rec['plus'],args.L,args.Q)
    _,_,wm,zm,cm=solve_side(rec['minus'],args.L,args.Q)
    # Regenerate far field from exact saved trial coefficients at these nodes.
    h6=hankels(6,len(rec['plus']['coeffs'])-1)
    def ff(side):
        co=complex_list(rec[side]['coeffs'])
        return [4*math.pi*sum(c*(-1j)**(n+1)*p/h6[n] for n,(c,p) in enumerate(zip(co,leg(t,len(co)-1)))) for t in x]
    fp=ff('plus');fm=ff('minus');ph=[cmath.exp(2j*(1-t)) for t in x]
    R=[p*a-b/p for p,a,b in zip(ph,fp,fm)]
    W=[[p*a for p,a in zip(ph,col)] for col in wp]+[[-a/p for p,a in zip(ph,col)] for col in wm]
    H=[[0.]*8 for _ in range(8)]
    for a in range(8):
        for b in range(a,8):
            term1=math.pi*sum(ww*(u*v.conjugate()).real for ww,u,v in zip(w,W[a],W[b]))
            zz=[0j]*len(x)
            if a<4 and b<4: zz=[p*z for p,z in zip(ph,zp[a,b])]
            if a>=4 and b>=4: zz=[-z/p for p,z in zip(ph,zm[a-4,b-4])]
            term2=2*math.pi*sum(ww*(z*r.conjugate()).real for ww,z,r in zip(w,zz,R))
            H[a][b]=H[b][a]=2*(term1+term2)
    # Deterministic coordinate-plus-pair hostile directions, no SVD claim.
    candidates=[]
    for a in range(8):
        e=[0.]*8;e[a]=1.;candidates.append(e)
        for b in range(a+1,8):
            for s in [-1.,1.]:
                e=[0.]*8;e[a]=1.;e[b]=s;candidates.append(e)
    wt=[1+l*(l+1)/2 for l in range(4)]*2
    def budget(e): return max(sum(wt[i]*abs(e[i]) for i in range(4)),sum(wt[i]*abs(e[i]) for i in range(4,8)))
    tests=[]
    for e in candidates:
        scale=.01/budget(e);v=[scale*z for z in e]
        q=sum(v[i]*H[i][j]*v[j] for i in range(8) for j in range(8))
        tests.append({'zeta':v,'objective_second_derivative':q})
    tests.sort(key=lambda z:z['objective_second_derivative'])
    out={'scope':'UNVALIDATED binary64 full-PDE trial derivative diagnostic; actual operator/source errors and angular/numerical enclosures absent',
         'geometry':'A2 UPDATE_02 current actual proposed geometry','L':args.L,'Q':args.Q,'beta':rec['beta'],
         'Rnorm_trial':math.sqrt(2*math.pi*sum(ww*abs(r)**2 for ww,r in zip(w,R))),
         'Hessian_normsquare':H,'tested_directions':len(tests),'best':tests[:5],'worst':tests[-1],
         'mode0_only_caveat':'Enough for objective Hessian against axisymmetric R; not complete second-order field or finite nonlinear response.'}
    dest=OUT/f'NONZONAL_SECOND_ORDER_L{args.L}.json';dest.write_text(json.dumps(out,indent=2))
    print(json.dumps({k:v for k,v in out.items() if k!='Hessian_normsquare'},indent=2))
if __name__=='__main__':main()

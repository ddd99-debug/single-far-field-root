"""Complete fixed-new-wall outgoing trial solve; all outputs UNVALIDATED.
Fourier preconditioner is numerical discovery, never an exact inverse claim.
"""
import sys,json,math,cmath,time
from pathlib import Path
OUT=Path(__file__).resolve().parent
sys.path.insert(0,str(OUT/'tasks/A2'))
from solver_core import gauss,hankels,factor,rhs_solve,leg
from current_response import radius

def assoc(x,L,M):
    ans=[];prev=1.
    for m in range(M+1):
        if m:prev*=-(2*m-1)*math.sqrt(1-x*x)
        a=[0.]*m+[prev]
        if m<L:a.append(x*(2*m+1)*prev)
        for n in range(m+1,L):a.append(((2*n+1)*x*a[n]-(n+m)*a[n-1])/(n-m+1))
        # Normalize in mu to prevent gratuitous mode scaling.
        ans.append([a[n]*math.sqrt((2*n+1)/2*math.exp(math.lgamma(n-m+1)-math.lgamma(n+m+1))) for n in range(m,L+1)])
    return ans

def solve(beta,zeta,L,Q,M,Nphi):
    x,w=gauss(Q);pp=[assoc(t,L,M) for t in x];h6=hankels(6,L)
    ph=[2*math.pi*(j+.5)/Nphi for j in range(Nphi)]
    cs=[[math.cos(m*t) for t in ph] for m in range(M+1)]
    base=[radius(t,beta) for t in x]
    bh=[hankels(r,L) for r in base]
    qr=[]
    for m in range(M+1):
        qr.append(factor([[math.sqrt(ww)*p[m][n-m]*hh[n]/h6[n] for n in range(m,L+1)] for ww,p,hh in zip(w,pp,bh)]))
    co=[[0j]*(L-m+1) for m in range(M+1)]
    # Full perturbed wall, not a first-order trace surface.
    mats=[];inc=[]
    for i,t in enumerate(x):
        amplitude=math.sqrt(1-t*t)*sum(z*p for z,p in zip(zeta,leg(t,3)))
        mi=[];ii=[]
        for j in range(Nphi):
            r=base[i]+amplitude*cs[1][j];hh=hankels(r,L)
            mi.append([[cs[m][j]*pp[i][m][n-m]*hh[n]/h6[n] for n in range(m,L+1)] for m in range(M+1)])
            ii.append(cmath.exp(1j*r*t))
        mats.append(mi);inc.append(ii)
    history=[]
    for it in range(8):
        res=[[inc[i][j]+sum(sum(c*a for c,a in zip(co[m],mats[i][j][m])) for m in range(M+1)) for j in range(Nphi)] for i in range(Q)]
        history.append(max(abs(z) for row in res for z in row))
        if it==7:break
        for m in range(M+1):
            mode=[sum(row[j]*cs[m][j] for j in range(Nphi))*(1 if m==0 else 2)/Nphi for row in res]
            dc=rhs_solve(qr[m],[-math.sqrt(ww)*z for ww,z in zip(w,mode)])
            co[m]=[c+d for c,d in zip(co[m],dc)]
    ff=[[4*math.pi*sum(c*(-1j)**(n+1)*p[m][n-m]/h6[n] for n,c in enumerate(co[m],m)) for p in pp] for m in range(M+1)]
    # Independent shifted angular holdout: diagnostic only, no tail certificate.
    hold=0.
    for i in range(101):
        t=-1+2*i/100;p=assoc(t,L,M)
        amp=math.sqrt(max(0,1-t*t))*sum(z*b for z,b in zip(zeta,leg(t,3)))
        for j in range(37):
            phi=2*math.pi*j/37;r=radius(t,beta)+amp*math.cos(phi);hh=hankels(r,L)
            v=cmath.exp(1j*r*t)+sum(math.cos(m*phi)*sum(c*p[m][n-m]*hh[n]/h6[n] for n,c in enumerate(co[m],m)) for m in range(M+1))
            hold=max(hold,abs(v))
    return ff,{'coefficients':[[[z.real,z.imag] for z in a] for a in co],'sampled_iteration_residuals':history,'shifted_holdout_max':hold}

def main():
    import argparse
    ap=argparse.ArgumentParser();ap.add_argument('--L',type=int,default=48);ap.add_argument('--Q',type=int,default=180);ap.add_argument('--M',type=int,default=4);ap.add_argument('--phi',type=int,default=32);args=ap.parse_args()
    rec=json.loads((OUT/'tasks/A2/UPDATE_02.json').read_text())['new_response'];x,w=gauss(args.Q)
    controls=[1/700,0.,0.,0.,0.,0.,0.,-1/700]
    fp,rp=solve(rec['beta'][:9],controls[:4],args.L,args.Q,args.M,args.phi)
    fm,rm=solve(rec['beta'][9:],controls[4:],args.L,args.Q,args.M,args.phi)
    phase=[cmath.exp(2j*(1-t)) for t in x]
    contributions=[]
    for m in range(args.M+1):
        R=[p*a-b/p for p,a,b in zip(phase,fp[m],fm[m])]
        contributions.append((2 if m==0 else 1)*math.pi*sum(ww*abs(z)**2 for ww,z in zip(w,R)))
    out={'scope':'UNVALIDATED complete finite outgoing trial re-solve on BOTH actual finite nonzonal walls; no continuous wall certificate/no omitted Fourier or angular tail certificate',
         'beta':rec['beta'],'zeta_exact':['1/700','0','0','0','0','0','0','-1/700'],'L':args.L,'Q':args.Q,'M':args.M,'phi':args.phi,
         'trial_full_residual_norm':math.sqrt(sum(contributions)),'trial_mode_norm_squares':contributions,
         'plus':rp,'minus':rm,'physical_return_missing':'Full continuous wall-error to physical response enclosure and exact full-angle integration; iteration/holdout does not prove them.'}
    (OUT/f'NONZONAL_RESOLVE_L{args.L}.json').write_text(json.dumps(out,indent=2))
    print(json.dumps({k:v for k,v in out.items() if k not in ['plus','minus']},indent=2))
    print(json.dumps({'plus_iteration':rp['sampled_iteration_residuals'],'minus_iteration':rm['sampled_iteration_residuals'],'holdout':[rp['shifted_holdout_max'],rm['shifted_holdout_max']]}))
if __name__=='__main__':main()

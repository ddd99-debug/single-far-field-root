"""Bounded same-family physical departure test. Discovery UNVALIDATED.
Full current original-plane trials, all18 real beta directions, two re-solves.
Enforce BOTH axial directed radial widths >=16/5 at proposed endpoint.
"""
import sys,json,math
from pathlib import Path
OUT=Path(__file__).resolve().parent
sys.path.insert(0,str(OUT/'tasks/A2'))
from current_response import bundle,pair,norm

def project(y,lo,hi,constraints):
    x=[max(a,min(b,t)) for t,a,b in zip(y,lo,hi)]
    for i,j,delta in constraints:
        if x[i]-x[j]>=delta:continue
        left=0.;right=20.
        for _ in range(60):
            lam=(left+right)/2
            aa=max(lo[i],min(hi[i],y[i]+lam));bb=max(lo[j],min(hi[j],y[j]-lam))
            if aa-bb<delta:left=lam
            else:right=lam
        x[i]=max(lo[i],min(hi[i],y[i]+right));x[j]=max(lo[j],min(hi[j],y[j]-right))
    return x

def main():
    src=json.loads((OUT/'tasks/A2/UPDATE_03.json').read_text())['new_response'];beta=src['beta']
    rec,R,M,J,w=bundle(beta,72,240,True)
    H=[[pair(a,b,w) for b in J] for a in J];g=[pair(R,a,w) for a in J]
    lo=[-.2-b for b in beta];hi=[1.8-b for b in beta]
    constraints=[(8,17,3.2-(4+beta[8]-beta[17])),(9,0,3.2-(4+beta[9]-beta[0]))]
    lam=.001;lip=sum(H[i][i] for i in range(18))+lam
    eta=project([0.]*18,lo,hi,constraints);y=eta[:];tt=1
    for _ in range(24000):
        grad=[g[i]+sum(H[i][j]*y[j] for j in range(18))+lam*y[i] for i in range(18)]
        en=project([y[i]-grad[i]/lip for i in range(18)],lo,hi,constraints)
        tn=(1+math.sqrt(1+4*tt*tt))/2;y=[en[i]+(tt-1)/tn*(en[i]-eta[i]) for i in range(18)];eta=en;tt=tn
    bn=[b+e for b,e in zip(beta,eta)]
    # Round-off is made explicit by freezing final endpoint strings; compare eta separately.
    new,RR,MM,_,ww=bundle(bn,72,240,False)
    JJ=[sum(e*a[i] for e,a in zip(eta,J)) for i in range(len(R))]
    linear=[r+j for r,j in zip(R,JJ)]
    aa=[sum(eta[j]*J[j][i] for j in range(9)) for i in range(len(R))]
    bb=[-sum(eta[j]*J[j][i] for j in range(9,18)) for i in range(len(R))]
    CC=[(a+b)/2 for a,b in zip(aa,bb)]
    grad=[g[i]+sum(H[i][j]*eta[j] for j in range(18))+lam*eta[i] for i in range(18)]
    fixed=project([eta[i]-grad[i]/lip for i in range(18)],lo,hi,constraints)
    out={'scope':'UNVALIDATED finite constrained discovery; no all-control minimum/certificate inferred from projected convergence',
         'base':'A2 UPDATE_03 new_response; SAME primary full Bernstein family','beta_before':beta,'beta_after':bn,'eta_discovery':eta,
         'width_axis_plus':4+bn[8]-bn[17],'width_axis_minus':4+bn[9]-bn[0],
         'before_norm':norm(R,w),'predicted_norm':norm(linear,w),'after_norm':norm(RR,w),
         'Jnorm':norm(JJ,w),'Cnorm':norm(CC,w),'remainder_norm':norm([a-b for a,b in zip(RR,linear)],w),
         'directional_slope':2*pair(R,JJ,w),'max_coefficient_cost':max(map(abs,eta)),
         'projected_fixedpoint_defect':max(abs(a-b) for a,b in zip(eta,fixed)),
         'current_response':rec,'new_response':new}
    (OUT/'ESCAPE_CORRECTION.json').write_text(json.dumps(out,indent=2))
    print(json.dumps({k:v for k,v in out.items() if k not in ['current_response','new_response']},indent=2))
if __name__=='__main__':main()

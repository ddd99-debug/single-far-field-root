"""Executed fallback using ONLY installed Python standard library.
Uncertified finite-volume staircase geometry and Lanczos Ritz estimates.
Neither an eigenvalue enclosure nor a physical response computation.
"""
import json,math,time,random
from pathlib import Path
bp_s=['-0.03787222063511271','0.8769244502230195','-0.2','-0.2','-0.2','-0.2','-0.2','-0.2','-0.2']
bm_s=['-0.2','0.6123484839476737','-0.2','-0.2','-0.2','-0.2','-0.2','1.6397690588037537','1.8']
bp=list(map(float,bp_s));bm=list(map(float,bm_s))
def inside(r,z,c,b):
    rr=math.hypot(r,z-c); mu=(z-c)/rr if rr else 0.; t=(mu+1)/2
    return rr<6+sum(b[j]*math.comb(8,j)*t**j*(1-t)**(8-j) for j in range(9))
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def tri_eigs(a,b,k):
    lo=min(a[i]-(abs(b[i-1]) if i else 0)-(abs(b[i]) if i<len(b) else 0) for i in range(len(a)))-1
    hi=max(a[i]+(abs(b[i-1]) if i else 0)+(abs(b[i]) if i<len(b) else 0) for i in range(len(a)))+1
    def count(x):
        p=a[0]-x;n=int(p<0)
        for j in range(1,len(a)):
            if abs(p)<1e-100:p=-1e-100
            p=a[j]-x-b[j-1]**2/p;n+=p<0
        return n
    ans=[]
    for j in range(k):
        l,u=lo,hi
        for _ in range(65):
            t=(l+u)/2
            if count(t)<=j:l=t
            else:u=t
        ans.append((l+u)/2)
    return ans
out={'scope':'UNCERTIFIED staircase finite-volume axisymmetric Ritz diagnostic; no physical equality; no spectral enclosure','beta_plus_exact_strings':bp_s,'beta_minus_exact_strings':bm_s,'rows':[]}
for h,steps in [(.2,160),(.125,230),(.1,300)]:
    start=time.time();nr=round(10/h);nz=round(20/h);cells=[];index={}
    for i in range(nr):
        for j in range(nz):
            r=(i+.5)*h;z=-10+(j+.5)*h
            if inside(r,z,2,bp) and not inside(r,z,-2,bm):index[(i,j)]=len(cells);cells.append((i,j))
    n=len(cells);adj=[[] for _ in cells]
    for p,(i,j) in enumerate(cells):
        r=(i+.5)*h
        for di,dj in [(1,0),(-1,0),(0,1),(0,-1)]:
            q=index.get((i+di,j+dj))
            if q is not None:
                w=-1/h**2 if not di else -(r+di*h/2)/(h**2*math.sqrt(r*(r+di*h)))
                adj[p].append((q,w))
    def mv(v):return [4*v[p]/h**2+sum(w*v[q] for q,w in adj[p]) for p in range(n)]
    rng=random.Random(814);q=[rng.random()-.5 for _ in cells];norm=math.sqrt(dot(q,q));q=[x/norm for x in q]
    qs=[];a=[];b=[];old=[0.]*n;beta=0.;snap=[]
    for it in range(min(steps,n)):
        qs.append(q);v=mv(q);alpha=dot(q,v);a.append(alpha)
        v=[x-alpha*y-beta*z for x,y,z in zip(v,q,old)]
        # Full reorthogonalization: slow but independent of external packages.
        for basis in qs:
            proj=dot(basis,v)
            v=[x-proj*y for x,y in zip(v,basis)]
        beta=math.sqrt(dot(v,v))
        if (it+1)%50==0 or it+1==min(steps,n):snap.append({'steps':it+1,'ritz':tri_eigs(a,b,6)})
        if beta<1e-12:break
        b.append(beta);old=q;q=[x/beta for x in v]
    row={'h':h,'nodes':n,'steps':len(a),'last_ritz':tri_eigs(a,b[:len(a)-1],6),'convergence':snap,'last_lanczos_beta':beta,'seconds':time.time()-start}
    out['rows'].append(row);print(json.dumps(row),flush=True)
    Path(__file__).with_name('spectral_diagnostic_stdlib_output.json').write_text(json.dumps(out,indent=2))

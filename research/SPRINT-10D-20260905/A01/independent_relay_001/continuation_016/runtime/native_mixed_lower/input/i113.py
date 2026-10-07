"""Actual finite M02 source; complete polynomial transform at both radii.

Rounded diagnostics only. N is the first-field degree; B=N+40 retains more
incident commutator terms. No infinite-tail or error-enclosure claim.
"""
import sys
sys.dont_write_bytecode=True
from pathlib import Path
import hashlib,json
from decimal import Decimal as D
import quadratic_base as q

def wall(r,e,nb):
    j,y,h,dj,dh=q.bessel(r,nb)
    Z=[q.phase(n)*(e[n]*h[n] if n<len(e) else q.C()) for n in range(nb+1)]
    U=[z.r for z in Z];V=[z.i for z in Z]
    sig=[1/(r*r*(j[n]*j[n]+y[n]*y[n])) for n in range(nb+1)]
    zet=[(dh[n]*h[n].conj()).r/(j[n]*j[n]+y[n]*y[n]) for n in range(nb+1)]
    DD=[];TT=[]
    for n in range(nb+1):
        dd=2*n*(n-1)*sig[n]*V[n]+(2*n+1)*y[n]*sig[n]
        tt=-2*n*(n-1)*sig[n]*U[n]-(2*n+1)*j[n]*sig[n]
        for m in range(n+2,len(e),2):
            sign=(-1)**((m-n)//2);dz=zet[m]-zet[n];ss=sig[m]+sig[n]
            dd+=2*(2*n+1)*sign*(dz*U[m]-ss*V[m])
            tt+=2*(2*n+1)*sign*(dz*V[m]+ss*U[m])
        DD.append(dd);TT.append(tt)
    return {'A':j[0],'U':U[:len(e)],'V':V[:len(e)],'D':DD,'T':TT,'y':y,'j':j}
def angular(v,ss,order=0):
    ans=[D(0)]*max(1,len(v)-order)
    for l,c in enumerate(v):
        for k in range(order,l+1):
            w=ss[l][k]
            for z in range(order):w*=k-z
            ans[k-order]+=c*w
    return ans
def conv(a,b):
    z=[D(0)]*(len(a)+len(b)-1)
    for i,v in enumerate(a):
        for j,w in enumerate(b):z[i+j]+=v*w
    return z
def source(w,ss):
    u2=angular(w['U'],ss,2);v2=angular(w['V'],ss,2)
    dd=angular(w['D'],ss);tt=angular(w['T'],ss)
    # Even part combines both reflected cross products exactly.
    x=conv([(-1)**k*v for k,v in enumerate(v2)],dd)
    y=conv([(-1)**k*v for k,v in enumerate(u2)],tt)
    return [2*(a-b)/w['A'] if k%2==0 else D(0) for k,(a,b) in enumerate(zip(x,y))]
def project(p,ss):
    rem=list(p);out=[D(0)]*(len(p)+1)
    for n in range(len(p)-1,-1,-1):
        if n%2:continue
        l=n+1;v=rem[n]/(l*ss[l][l]);out[l]=v
        for k in range(1,l+1):rem[k-1]-=v*k*ss[l][k]
    return out
def evaluate(p,w):
    z=D(0)
    for v in reversed(p):z=z*w+v
    return z
def fmt(v):return format(v,'.90E')
def main():
    N=int(sys.argv[1]);prec=int(sys.argv[2]);q.getcontext().prec=prec
    nb=N+40; nout=N+nb+2
    a,b=q.root('4.5'),q.root('7.7');alpha=a/b
    print('constructing actual forced first field',N,prec,flush=True)
    e,cc,x=q.first(N,a,b)
    wa,wb=wall(a,e,nb),wall(b,e,nb)
    print('constructing full transformed polynomials',flush=True)
    ps=q.poly_basis(nout)
    ss=[[abs(q.fd(v)) for v in p] for p in ps]
    ca,cb=source(wa,ss),source(wb,ss)
    ga,gb=project(ca,ss),project(cb,ss)
    ja,ya,_,_,_=q.bessel(a,len(ga));jb,yb,_,_,_=q.bessel(b,len(ga))
    Q=[yb[l]/ya[l] for l in range(len(ga))]
    mismatch=[gb[l]-Q[l]*ga[l] for l in range(len(ga))]
    transported=angular([Q[l]*ga[l] for l in range(len(ga))],ss,1)
    allphi=angular(mismatch,ss,1)
    # Difference between output and high-degree output is recorded, not dropped.
    hiphi=angular([v if l>=129 else D(0) for l,v in enumerate(mismatch)],ss,1)
    rows=[]
    for val in ('1','2','4','6','8','10','12','16','20'):
        w=D(val);vv=evaluate(allphi,w);hi=evaluate(hiphi,w)
        bval=evaluate(cb,w);aval=evaluate(transported,w)
        naive=alpha*alpha*evaluate(ca,alpha*w)
        rows.append({'w':val,'full_mismatch':fmt(vv),'high_odd_mismatch':fmt(hi),
                     'outer':fmt(bval),'transported_inner':fmt(aval),
                     'log_abs_full_over_w':fmt(abs(vv).ln()/w) if vv else None,
                     'full_over_exp_bw':fmt(vv/((b*w).exp())),
                     'naive_dilation_error_over_full':fmt((aval-naive)/vv) if vv else None,
                     'identity_roundoff_abs':fmt(abs(vv-bval+aval)),
                     'scope':'Finite diagnostic only; larger w can exceed the degree cutoff window.'})
    out={'kind':'ROUNDED_ACTUAL_SOURCE_FULL_TRANSFORM','N':N,'B':nb,'precision':prec,
         'elementary_stop':'1e-225','root_stop':'1e-210','roots':[str(a),str(b)],
         'all_lower_shells_of_finite_input':True,'rows':rows,
         'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
         'base_sha256':hashlib.sha256(Path(q.__file__).read_bytes()).hexdigest(),
         'raw':{'first_inner_trace':[[str(z.r),str(z.i)] for z in x],
                'wall_a':{k:[str(v) for v in wa[k]] for k in ('U','V','D','T')},
                'wall_b':{k:[str(v) for v in wb[k]] for k in ('U','V','D','T')},
                'rotated_g_a':[str(v) for v in ga],'rotated_g_b':[str(v) for v in gb],
                'rotated_mismatch':[str(v) for v in mismatch]},
         'scope':'No tail enclosure. No actual infinite mismatch lower bound or original endpoint claim.'}
    dest=Path(__file__).resolve().parents[3]/f'logs/relay001/continuation_016_signed_transform/transform_N{N}_P{prec}.json'
    if dest.exists():raise FileExistsError(dest)
    dest.write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({k:v for k,v in out.items() if k!='raw'},indent=2),flush=True)
if __name__=='__main__':main()

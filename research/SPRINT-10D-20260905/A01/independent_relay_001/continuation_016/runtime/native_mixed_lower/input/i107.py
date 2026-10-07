"""Actual M02 source, stable phase split, exact angular checks; no tail certificate.
Only existing standard library. No helper, verifier, or runtime changes.
"""
import sys
sys.dont_write_bytecode = True
from pathlib import Path
from fractions import Fraction as F
from math import factorial
import json, hashlib
import quadratic_base as q
D, C = q.D, q.C

def moment(p):
    return sum((2*v/F(i+1) for i,v in enumerate(p) if i%2==0), F(0))

def product(p,t):
    ans=[F(0)]*(len(p)+len(t)-1)
    for i,v in enumerate(p):
        for j,w in enumerate(t): ans[i+j]+=v*w
    return ans

def deriv(p): return [i*p[i] for i in range(1,len(p))]

def kernel_integral(l,m,n,ps):
    p=product(product(deriv(ps[l]),deriv(deriv(ps[m]))),ps[n])
    return F(2*l+1,2*l*(l+1))*moment(product(p,[F(1),F(0),F(-1)]))

def kernel_gaunt(l,m,n,ps):
    # Gaunt defined by exact integral, so no external 3j library is used.
    L=l*(l+1)
    return F(2*l+1,2*L)*sum((F(2*j+1)*(L+j*(j+1)-n*(n+1))*moment(product(product(ps[l],ps[j]),ps[n]))/2 for j in range(m-1,0,-2)),F(0))

def lc(l): return F(factorial(2*l),2**l*factorial(l)**2)

def top(l,m,n):
    assert l==m+n-1 and m>=2
    return F(m*(m-1),l)*lc(m)*lc(n)/lc(l)

def exact_checks():
    ps=q.poly_basis(24); count=0; lower=[]
    for m in range(2,10):
        for n in range(0,10):
            for l in range(1,m+n+2):
                k=kernel_integral(l,m,n,ps)
                assert k==kernel_gaunt(l,m,n,ps)
                if (m+n-l)%2==0 or l>m+n-1: assert k==0
                if l==m+n-1: assert k==top(l,m,n)
                count+=1
    for n in (2,5,9):
        lower.append({'m':2,'n':n,'upper':str(kernel_integral(n+1,2,n,ps)),'lower':str(kernel_integral(n-1,2,n,ps))})
    return {'exact_rational_identity_cases':count,'signed_lower_shell_examples':lower}

def wall(r,e):
    N=len(e)-1
    j,y,h,dj,dh=q.bessel(r,N)
    X=[e[n]*h[n] for n in range(N+1)]
    Z=[q.phase(n)*X[n] for n in range(N+1)]
    U=[z.r for z in Z]; V=[z.i for z in Z]
    sigma=[1/(r*r*(j[n]*j[n]+y[n]*y[n])) for n in range(N+1)]
    zeta=[(dh[n]*h[n].conj()).r/(j[n]*j[n]+y[n]*y[n]) for n in range(N+1)]
    DD=[]; TT=[]
    for n in range(N+1):
        dd=2*n*(n-1)*sigma[n]*V[n]+(2*n+1)*y[n]*sigma[n]
        tt=-2*n*(n-1)*sigma[n]*U[n]-(2*n+1)*j[n]*sigma[n]
        for m in range(n+2,N+1,2):
            sign=(-1)**((m-n)//2); dz=zeta[m]-zeta[n]; ss=sigma[m]+sigma[n]
            dd+=2*(2*n+1)*sign*(dz*U[m]-ss*V[m])
            tt+=2*(2*n+1)*sign*(dz*V[m]+ss*U[m])
        DD.append(dd); TT.append(tt)
    B=[q.phase(n).conj()*C(DD[n],TT[n]) for n in range(N+1)]
    return {'r':r,'A':j[0],'j':j,'y':y,'h':h,'X':X,'U':U,'V':V,'D':DD,'T':TT,'B':B}

def top_odd(w,l):
    U,V,DD,TT=(w[k] for k in ('U','V','D','T'))
    N=len(U)-1; p=0; z=0; mags=[]
    for m in range(max(2,l+1-N),min(N,l+1)+1):
        n=l+1-m
        fac=q.fd(top(l,m,n))*(-1)**m
        aa=fac*U[m]*TT[n]; bb=-fac*V[m]*DD[n]
        p+=aa; z+=bb
        mags.append((abs(aa)+abs(bb),m,n))
    scale=D(2)*(-1)**((l+1)//2)/w['A']
    return {'UT':scale*p,'VD':scale*z,'total':scale*(p+z),'absolute_sum':abs(scale)*sum(v[0] for v in mags),'max_m_n':list(max(mags)[1:])}

def full_odd(w,ps):
    E=q.angular(w['X'],ps,2); B=q.angular(w['B'],ps)
    prod=q.mul([v.conj() for v in E],B)
    return [v.r for v in q.R_projection([C(2*v.i/w['A']) for v in prod],ps)]

def paired_amplitude(w,l,m,n):
    # Exact shift of the U*T term by two, before alternating summation.
    return (q.fd(top(l,n+2,m-2))*w['U'][n+2]*w['T'][m-2]
            -q.fd(top(l,m,n))*w['V'][m]*w['D'][n])

def run(N,prec,full):
    q.getcontext().prec=prec
    a,b=q.root('4.5'),q.root('7.7'); alpha=a/b; c=alpha*alpha; beta=b*b/a
    e,cc,x=q.first(N,a,b)
    wa,wb=wall(a,e),wall(b,e)
    sharp=[]
    for n in (20,40,60,80,100,160,240,400):
        if n+10>N: continue
        ra=beta*beta*b**4/(8*a*D(n)**5)
        rb=-(1-c)*b**7/(8*a*a*D(n)**4)
        sharp.append({'degree':n,'T_a_over_new_lead':str(wa['T'][n]/(ra*wa['V'][n])),
                      'T_b_over_new_lead':str(wb['T'][n]/(rb*wb['V'][n]))})
    rows=[]; paired=[]
    ps=q.poly_basis(2*N+2) if full else None
    ga,gb=(full_odd(wa,ps),full_odd(wb,ps)) if full else (None,None)
    selected=(21,41,61,81) if full else (101,201,401,801)
    for l in selected:
        if l+4>N: continue
        ta,tb=top_odd(wa,l),top_odd(wb,l); Ql=wb['y'][l]/wa['y'][l]
        denom=wb['j'][l]-Ql*wa['j'][l]
        row={'degree':l,'top_inner':{k:str(v) for k,v in ta.items()},'top_outer':{k:str(v) for k,v in tb.items()},
             'top_mismatch':str(tb['total']-Ql*ta['total']),
             'top_required_s':str((tb['total']-Ql*ta['total'])/denom),
             'model_saddle':str((b*b*D(l)/4)**(D(1)/3))}
        if full:
            dg=gb[l]-Ql*ga[l]
            row.update({'full_mismatch':str(dg),'full_required_s':str(dg/denom),
                        'lower_shell_over_full':str((dg-tb['total']+Ql*ta['total'])/dg)})
        rows.append(row)
        if not full:
            Lambda=2*(b/wb['A']-b**4/(a**3*wa['A']))
            for m in (12,18,24,36,48):
                n=l+1-m
                if n<2 or n+2>N: continue
                aa=paired_amplitude(wa,l,m,n)
                bb=paired_amplitude(wb,l,m,n)
                W=q.fd(top(l,m,n))*wa['V'][m]*wa['U'][n]
                lead=Ql*W*Lambda/m
                paired.append({'degree':l,'radiation_index':m,'large_index':n,
                               'actual_reindexed_amplitude_over_lead':str((bb/wb['A']-Ql*aa/wa['A'])/lead)})
    return {'kind':'ROUNDED_ACTUAL_FINITE_DIAGNOSTIC_NOT_INFINITE_CERTIFICATE','N':N,'precision':prec,
            'elementary_series_relative_stop':'1e-225','root_iteration_stop':'1e-210',
            'roots':[str(a),str(b)],'sharp_imaginary_commutator_ratios':sharp,'source_rows':rows,
            'reindexed_matched_amplitudes':paired,
            'scope':'Full means the full polynomial product of the finite first field; top means only m+n=l+1. Neither decides actual infinite QTAIL.',
            'code_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            'base_sha256':hashlib.sha256(Path(q.__file__).read_bytes()).hexdigest()}

if __name__=='__main__':
    N=int(sys.argv[1]) if len(sys.argv)>1 else 100
    prec=int(sys.argv[2]) if len(sys.argv)>2 else 400
    full='full' in sys.argv
    ans={'angular':exact_checks(),'actual':run(N,prec,full)}
    dest=Path(__file__).resolve().parents[3]/f'logs/relay001/continuation_016_signed_transform/matched_N{N}_P{prec}_{"full" if full else "top"}.json'
    if dest.exists(): raise FileExistsError(dest)
    dest.write_text(json.dumps(ans,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(ans,indent=2),flush=True)

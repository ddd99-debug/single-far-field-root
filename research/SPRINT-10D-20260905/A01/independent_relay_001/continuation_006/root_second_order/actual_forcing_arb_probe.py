"""Ball arithmetic on finite first-order solutions and actual quadratic forcing.

This is NOT an enclosure for the infinite first-order solution or its
second-order derivative. Input root boxes are rigorous, angular algebra is
performed with Arb/Acb, but the tail is deliberately not certified here.
"""
from pathlib import Path
from math import factorial
import json
from flint import arb, acb, acb_mat, fmpq, ctx

ctx.prec = 768
out = Path(__file__).resolve().parent
root_input = json.loads((out.parent/'shape_incidence_continuation/complex_dipole_certificate.json').read_text())

def rootbox(which):
    box = root_input[which]
    left,right = fmpq(box['left']), fmpq(box['right'])
    return arb(arb((left+right)/2), arb((right-left)/2))

a,b = rootbox('root_a'),rootbox('root_b')

def js(l,r):
    lead = arb(1)
    for n in range(1,l+1):
        lead *= r/(2*n+1)
    term=arb(1)
    total=arb(1)
    # Finite summation plus explicit absolute geometric bound for its tail.
    for n in range(1,300):
        term *= -r*r/(2*n*(2*l+2*n+1))
        total += term
    ratio = r*r/(2*301*(2*l+603))
    assert ratio < arb(1)/2
    error = abs(term)*ratio/(1-ratio)
    return lead*(total+arb(0,error))

def radial(r,n):
    yy=[-r.cos()/r,-r.cos()/r**2-r.sin()/r]
    for l in range(1,n):
        yy.append((2*l+1)*yy[-1]/r-yy[-2])
    jj=[js(l,r) for l in range(n+1)]
    hh=[acb(jj[l],yy[l]) for l in range(n+1)]
    jp=[-jj[1]]+[jj[l-1]-(l+1)*jj[l]/r for l in range(1,n+1)]
    hp=[-hh[1]]+[hh[l-1]-(l+1)*hh[l]/r for l in range(1,n+1)]
    return jj,hh,jp,hp

def plus(x,y):
    z=[acb(0) for _ in range(max(len(x),len(y)))]
    for i,v in enumerate(x): z[i]+=v
    for i,v in enumerate(y): z[i]+=v
    return z

def scale(x,c): return [v*c for v in x]
def mul(x,y):
    z=[acb(0) for _ in range(len(x)+len(y)-1)]
    for i,v in enumerate(x):
        for j,w in enumerate(y): z[i+j]+=v*w
    return z
def deriv(x): return [x[i]*i for i in range(1,len(x))] or [acb(0)]
def conj(x): return [v.conjugate() for v in x]
def integral(x): return sum((x[i]*arb(2)/arb(i+1) for i in range(0,len(x),2)),acb(0))

def legendre(n):
    p=[[acb(1)],[acb(0),acb(1)]]
    for l in range(1,n):
        p.append(scale(plus(scale([acb(0)]+p[-1],2*l+1),scale(p[-2],-l)),arb(1)/(l+1)))
    return p

def combine(coeffs,polys):
    s=[acb(0)]
    for c,p in zip(coeffs,polys): s=plus(s,scale(p,c))
    return s

def finite_solution(n):
    ja,ha,jpa,hpa=radial(a,n)
    jb,hb,jpb,hpb=radial(b,n)
    tau=[hb[l]/ha[l] for l in range(n+1)]
    delta=[t-t.conjugate() for t in tau]
    dd=[arb(fmpq(l*(l-1),2*(2*l+1))) for l in range(n+1)]
    R=[acb(0,-1)**l*(jb[l]-tau[l].conjugate()*ja[l])/2 for l in range(n+1)]
    S=[acb(0) for _ in range(n+3)]
    for start in (2,3):
        ids=list(range(start,n+1,2)); size=len(ids)
        mat=acb_mat(size,size); rhs=acb_mat(size,1)
        for row,l in enumerate(ids):
            e=tau[l]-tau[l-2].conjugate()
            mat[row,row]=(e+dd[l]*delta[l]+dd[l-2]*delta[l-2])/e
            if row: mat[row,row-1]=-dd[l-2]*delta[l-2]/e
            if row+1<size: mat[row,row+1]=-(1+dd[l])*delta[l]/e
            rhs[row,0]=(R[l-2]-R[l])/e
        ss=mat.solve(rhs)
        for row,l in enumerate(ids): S[l]=ss[row,0]
    Y=[S[l]-S[l+2] if l>=2 else acb(0) for l in range(n+1)]
    BY=[]
    for j in range(n+1):
        BY.append(-j*(j-1)*Y[j]+2*(2*j+1)*sum(Y[j+2:n+1:2],acb(0)))
    X=[BY[l].conjugate()-(2*l+1)*acb(0,1)**l*ja[l] for l in range(n+1)]
    return (ja,ha,jpa,hpa,jb,hb,jpb,hpb,tau), X,Y

def run(n,max_degree):
    rad,X,Y=finite_solution(n)
    ja,ha,jpa,hpa,jb,hb,jpb,hpb,tau=rad
    pp=legendre(n)
    pp1=[deriv(p) for p in pp]
    pp2=[deriv(p) for p in pp1]
    qrows=[]
    for radius,jj,hh,jp,hp in ((a,ja,ha,jpa,hpa),(b,jb,hb,jpb,hpb)):
        K=combine([Y[l]*hh[l]/ha[l] for l in range(n+1)],pp2)
        D0=combine([(2*l+1)*acb(0,1)**l*jp[l]+X[l]*hp[l]/ha[l] for l in range(n+1)],pp)
        D2=mul([acb(1),acb(0),acb(-1)],combine([Y[l]*hp[l]/ha[l] for l in range(n+1)],pp2))
        T=scale(plus(mul(K,D0),mul(conj(K),D2)),1/jp[1])
        weighted=mul([acb(1),acb(0),acb(-1)],T)
        q=[]
        for l in range(1,max_degree+1):
            norm=arb(2*l*(l+1))/(2*l+1)
            q.append(integral(mul(weighted,pp1[l])).imag/norm)
        qrows.append(q)
    rows=[]
    for l in range(2,max_degree+1):
        qa,qb=qrows[0][l-1],qrows[1][l-1]
        t=tau[l]
        denom=t.imag
        resolved=not denom.contains(0)
        forced=(t.real*qa-qb)/denom if resolved else None
        rows.append({'degree':l,'q_a':str(qa),'q_b':str(qb),'tau_imag':str(denom),'forced_inner_coefficient_real':str(forced) if forced is not None else None,'denominator_excludes_zero':resolved})
    return {'cutoff':n,'projection_max_degree':max_degree,'rows':rows}

result={'status':'FINITE_BALL_EXPLORATION_NOT_INFINITE_CERTIFICATE','precision_bits':ctx.prec,'root_input':'../shape_incidence_continuation/complex_dipole_certificate.json','runs':[run(n,40) for n in (48,64,80)],'scope':'Finite first-order matrix plus exact polynomial integration in ball arithmetic. Tail error of first-order solve is NOT enclosed; no second-order theorem or asymptotic growth conclusion.'}
(out/'actual_forcing_arb_probe.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
for run_result in result['runs']:
    print(json.dumps({'cutoff':run_result['cutoff'],'selected_rows':[row for row in run_result['rows'] if row['degree'] in (2,3,4,8,12,16,20,24,28,32,36,40)]},indent=2),flush=True)

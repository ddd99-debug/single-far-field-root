"""Full infinite-residual endpoint and radial-resonance checks.
Uses independent one-column midpoint approximants, not the supplied output.
"""
from reproduce import *

answers=[]
for param in ['0','.08','.09']:
    u=I(param)
    rr=[row(n,u) for n in range(N+1)]
    rows=[x[0] for x in rr]
    hs=[appsolve(rows,[x[1][ph] for x in rr]) for ph in [0,1]]
    qq,pp=precondition(D(param),D(param))
    assert qq<1
    tail=I(F(20000*70**(N+4),df(2*(N+4)-1)))
    compat=[];errors=[]
    for ph,h in enumerate(hs):
        residual=tail.hi
        for n in range(N+4):
            r,g=row(n,u)
            val=sum((z*I(h[c]) for c,z in r.items() if c<=N),I(0))-g[ph]
            residual=max(residual,val.mag())
        err=(I(pp)*I(residual)/(1-I(qq))).hi
        col=[]
        for r in [1,2]:
            val=sum((A(r,c,u)*I(h[c]) for c in range(r+7)),I(0))-rhs(r,u,ph)
            rowsum=sum((I(A(r,c,u).mag()) for c in range(r+7)),I(0))
            e=(rowsum*I(err)).hi
            col.append(val+I(-e,e))
        errors.append(str(err));compat.append(col)
    det=compat[0][0]*compat[1][1]-compat[1][0]*compat[0][1]
    ans={'u':param,'error_bounds':errors,'compatibility_matrix':[[compat[0][j].out(),compat[1][j].out()] for j in [0,1]],'determinant':det.out()}
    answers.append(ans)
    print(json.dumps(ans),flush=True)
assert D(answers[0]['determinant'][0])>111320 and D(answers[0]['determinant'][1])<111322
assert D(answers[1]['determinant'][0])>53365 and D(answers[1]['determinant'][1])<53367
assert D(answers[2]['determinant'][0])>-41184 and D(answers[2]['determinant'][1])<-41181
rad={}
for ell in [1,2,4,5,6]:
    val=jb[ell]*ya[ell]-yb[ell]*ja[ell]
    assert not val.lo<=0<=val.hi
    rad[str(ell)]=val.out()
out={'endpoints':answers,'nonresonance':rad,'b_squared_upper':str(UP.multiply(b.hi,b.hi))}
Path(__file__).resolve().parent.joinpath('endpoint_certificate.json').write_text(json.dumps(out,indent=2),encoding='utf-8')

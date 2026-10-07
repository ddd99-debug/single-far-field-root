"""Small exact Taylor-compatibility calculation; no scattering/numeric model.

Only the actual cap's exposed-seam Taylor geometry is used. K=(L*c)^2
remains symbolic. This check is diagnostic, not an all-orders proof.
"""
import sympy as S

t, z, K = S.symbols('t z K', real=True)

def homogeneous(poly, degree):
    poly = S.Poly(S.expand(poly), t, z)
    return S.Add(*(co*t**i*z**j for (i,j),co in poly.terms() if i+j==degree))

def operator(p):
    return S.expand((1+t)**2*S.diff(p,t,2) + 2*(1+t)*S.diff(p,t)
                    + (1-z*z)*S.diff(p,z,2)-2*z*S.diff(p,z)
                    + K*(1+t)**2*p)

def run(m, odd=True, steps=4):
    parity=1 if odd else 0
    P=S.expand(S.im((t+S.I*z)**m) if odd else S.re((t+S.I*z)**m))
    print('LEADING',m,'ODD',odd,'P_m=',P)
    assert S.expand(P.subs(t,z))==0
    assert S.expand(P.subs(t,-z))==0
    free=[]
    for n in range(m+1,m+steps+1):
        exponents=list(range(parity,n+1,2))
        cs=S.symbols('c'+str(n)+'_0:'+str(len(exponents)))
        q=sum(c*t**(n-j)*z**j for c,j in zip(cs,exponents))
        residual=homogeneous(operator(P+q),n-2)
        eqs=S.Poly(residual,t,z).coeffs()+[S.expand(q.subs(t,z)).coeff(z,n)]
        mat,rhs=S.linear_eq_to_matrix(eqs,cs)
        constraints=[S.factor((v.T*rhs)[0]) for v in mat.T.nullspace()]
        nonzero=[v for v in constraints if v!=0]
        print('degree',n,'compatibility',nonzero)
        if nonzero:
            print('STOP at first necessary constraint; not asserted impossible for every m.')
            return
        sol=S.linsolve((mat,rhs),cs)
        tup=next(iter(sol))
        # For this short calculation a new resonant coefficient is displayed,
        # then set to zero only after the compatibility at this order is recorded.
        newfree=set().union(*(v.free_symbols for v in tup)).intersection(set(cs))
        sub={v:S.Integer(0) for v in newfree}
        print('degree',n,'new free terms',sorted(map(str,newfree)))
        q=S.expand(q.subs(dict(zip(cs,tup))).subs(sub))
        print('P_'+str(n)+'=',S.factor(q))
        P+=q
    print('DIAGNOSTIC no obstruction through',m+steps)

if __name__=='__main__':
    run(4,True,4)
    run(8,True,4)
    run(2,False,4)

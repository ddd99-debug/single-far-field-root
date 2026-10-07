"""Exact auxiliary V2 checks; no physical scattering and no new theorem repair.
Run the preserved stdlib helper, then check both real and imaginary polynomial
latitude basis coefficients. Formal keys are powers of K and C=cos(2K), S=sin(2K).
"""
import runpy
ctx=runpy.run_path('staged_continuation/continuation_092/reviews/PHYSICS/CHECK_ALGEBRA_STDLIB.py')
F=ctx['F']; at=ctx['at']; deriv=ctx['deriv']; mulp=ctx['mulp']
expr=ctx['expr']; shift=ctx['shift']; term=ctx['term']; integral=ctx['integral']; check=ctx['check']
lower_endpoint_omission_detected=[False,False]
for imaginary in (False,True):
    for n in range(6):
        if n<4:
            W=[F(0)]*n+[F(1)]; M=[x/2 for x in W]
        else:
            W=[F(0)]; M=mulp([0,2,-1],[F(0)]*(n-4)+[F(1)])
        A=mulp([0,1],W); V=mulp([0,2,-1],M)
        Ar,Ai=([F(0)],A) if imaginary else (A,[F(0)])
        Vr,Vi=([F(0)],V) if imaginary else (V,[F(0)])
        W0r=0 if imaginary else at(W,0)
        W2r=0 if imaginary else at(W,2)
        W2i=at(W,2) if imaginary else 0
        I=expr(integral(Ar,'sin'),shift(integral(Ai,'cos'),scale=-1))
        H=expr(integral(Vr,'cos'),integral(Vi,'sin'))
        r1=shift(expr(term(0,'S',at(deriv(Ar),2)),term(0,'C',-at(deriv(Ai),2)),term(0,'1',at(deriv(Ai),0)),shift(integral(deriv(Ar,2),'sin'),scale=-1),integral(deriv(Ai,2),'cos')),-2)
        r2=shift(expr(term(0,'C',at(deriv(Vi,2),2)),term(0,'S',-at(deriv(Vr,2),2)),term(0,'1',-at(deriv(Vi,2),0)),shift(integral(deriv(Vi,3),'cos'),scale=-1),integral(deriv(Vr,3),'sin')),-3)
        name=('imaginary' if imaginary else 'real')+'_basis_'+str(n)
        check(name+'_axial',expr(I,term(-1,'C',2*W2r),term(-1,'S',2*W2i),shift(r1,scale=-1)))
        check(name+'_transverse',expr(H,term(-2,'C',W2r),term(-2,'S',W2i),term(-2,'1',W0r),shift(r2,scale=-1)))
        check(name+'_elimination',expr(H,shift(I,-1,F(-1,2)),term(-2,'1',W0r),shift(r1,-1,F(1,2)),shift(r2,scale=-1)))
        if imaginary and n==0:
            omitted_r1=expr(r1,term(-2,'1',-at(deriv(Ai),0)))
            omitted_r2=expr(r2,term(-3,'1',at(deriv(Vi,2),0)))
            lower_endpoint_omission_detected[0]=bool(expr(I,term(-1,'C',2*W2r),term(-1,'S',2*W2i),shift(omitted_r1,scale=-1)))
            lower_endpoint_omission_detected[1]=bool(expr(H,term(-2,'C',W2r),term(-2,'S',W2i),term(-2,'1',W0r),shift(omitted_r2,scale=-1)))
assert all(lower_endpoint_omission_detected)
print('36 new V2 exact identities passed; both incorrect lower-endpoint omissions were detected.')
print('Finite polynomial checks are auxiliary. They are not a physical counterexample, realization, or proof of the full smooth theorem.')

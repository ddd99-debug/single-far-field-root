#!/usr/bin/env python3
"""R023 exact factorization checks; not a PDE or Fredholm certification.
Run: python verify_bilateral_transfer.py --out NEW_DIRECTORY
Only the Python standard library is required. Existing outputs are refused.
"""
from __future__ import annotations
import argparse
import hashlib
import json
from fractions import Fraction as Q
from pathlib import Path

M = list[list[Q]]

def mat(rows) -> M:
    return [[Q(x) for x in row] for row in rows]

def plus(*xs: M) -> M:
    return [[sum((x[i][j] for x in xs), Q(0))
             for j in range(len(xs[0][0]))] for i in range(len(xs[0]))]

def neg(a: M) -> M:
    return [[-x for x in row] for row in a]

def prod(a: M, b: M) -> M:
    assert len(a[0]) == len(b)
    return [[sum((a[i][k]*b[k][j] for k in range(len(b))), Q(0))
             for j in range(len(b[0]))] for i in range(len(a))]

def det(a: M) -> Q:
    return a[0][0]*a[1][1]-a[0][1]*a[1][0]

def inverse(a: M) -> M:
    d=det(a)
    if not d:
        raise ValueError('singular rational test matrix')
    return [[a[1][1]/d,-a[0][1]/d],[-a[1][0]/d,a[0][0]/d]]

def jetmul(a: list[M], b: list[M]) -> list[M]:
    return [plus(*(prod(a[k],b[n-k]) for k in range(n+1))) for n in range(3)]

def jetinv(a: list[M]) -> list[M]:
    b0=inverse(a[0]); b1=neg(prod(prod(b0,a[1]),b0))
    b2=neg(prod(b0,plus(prod(a[1],b1),prod(a[2],b0))))
    return [b0,b1,b2]

def evaluate(a: list[M], t: Q) -> M:
    return [[sum((t**n*a[n][i][j] for n in range(3)),Q(0))
             for j in range(len(a[0][0]))] for i in range(len(a[0]))]

def pack(a):
    if isinstance(a, Q): return str(a)
    if isinstance(a, list): return [pack(x) for x in a]
    if isinstance(a, dict): return {k:pack(v) for k,v in a.items()}
    return a

def iszero(a: M) -> bool:
    return all(x==0 for row in a for x in row)

def main() -> None:
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--out',type=Path,required=True)
    args=ap.parse_args(); base=Path(__file__).resolve().parent
    target=args.out/'bilateral_transfer_checks.json'
    if target.exists(): raise FileExistsError(target)
    inputs=json.loads((base/'INPUT.json').read_text(encoding='utf-8'))
    frozen=[]
    for item in inputs['byte_dependencies']:
        b=(base/item['path']).read_bytes()
        sha=hashlib.sha256(b).hexdigest()
        blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
        assert (len(b),sha,blob)==(item['bytes'],item['sha256'],item['git_blob'])
        frozen.append({**item,'verified':True,'executed':False})
    cases=[]
    for j in (1,2,3):
        A=[mat([[j+2,1],[1,j+3]]),mat([[1,j],[-1,2]]),mat([[0,1],[2,-1]])]
        B=[mat([[j+4,-1],[2,j+2]]),mat([[2,-1],[j,1]]),mat([[1,0],[-1,2]])]
        P=[mat([[2,1],[0,3]]),mat([[j,1],[2,-1]]),mat([[1,-1],[0,1]])]
        qm=[mat([[1],[j+1]]),mat([[2],[-1]]),mat([[-1],[3]])]
        qp=[mat([[j+5],[2]]),mat([[1],[3]]),mat([[2],[-2]])]
        Ai=jetinv(A); Pi=jetinv(P)
        G=[neg(x) for x in jetmul(Ai,qm)]
        F=[plus(qp[n],jetmul(B,G)[n]) for n in range(3)]
        for n in range(3): assert iszero(plus(jetmul(A,G)[n],qm[n]))
        g1=neg(prod(Ai[0],plus(qm[1],prod(A[1],G[0]))))
        g2=neg(prod(Ai[0],plus(qm[2],prod(A[1],G[1]),prod(A[2],G[0]))))
        assert g1==G[1] and g2==G[2]
        assert F[1]==plus(qp[1],prod(B[1],G[0]),prod(B[0],g1))
        assert F[2]==plus(qp[2],prod(B[2],G[0]),prod(B[1],g1),prod(B[0],g2))
        E=jetmul(B,Ai)
        Anew=jetmul(A,Pi); Bnew=jetmul(B,Pi)
        Enew=jetmul(Bnew,jetinv(Anew))
        assert Enew==E
        evaluations=[]
        for t in (Q(-1,10),Q(0),Q(1,10)):
            At,Bt,Pt=evaluate(A,t),evaluate(B,t),evaluate(P,t)
            old=prod(Bt,inverse(At))
            new=prod(prod(Bt,inverse(Pt)),inverse(prod(At,inverse(Pt))))
            assert old==new
            evaluations.append({'t':str(t),'det_A':str(det(At)),'det_P':str(det(Pt)),
                                'transfer':pack(old),'reference_change_exact':True})
        # A genuinely moving output identification, at nonzero residual.
        J=[mat([[1,0],[0,1]]),mat([[1,2],[-1,1]]),mat([[0,1],[1,0]])]
        transported=jetmul(J,F)
        extra=prod(J[1],F[0]); assert not iszero(extra)
        assert transported[1]==plus(prod(J[0],F[1]),extra)
        cases.append(pack({'A_coefficients':A,'B_coefficients':B,'reference_change_P':P,
          'qminus':qm,'qplus':qp,'outgoing_reference_G_coefficients':G,
          'full_residual_coefficients':F,'transfer_coefficients':E,
          'all_orders_here_are_Taylor_coefficients_not_derivatives':True,
          'nonzero_transport_term_Jprime_F':extra,'exact_point_evaluations':evaluations,
          'role':'Noncommuting factorization/sign check, NOT discretized PDE data'}))
    # Formal commutative polynomial proof of the entire 2x2 symbol determinant.
    # Variables are t, aR, aI, bR, bI; values may be complex analytic evaluations.
    def pmul(a,b):
        out={}
        for i,x in a.items():
            for k,y in b.items():
                m=tuple(u+v for u,v in zip(i,k));out[m]=out.get(m,0)+x*y
        return {m:c for m,c in out.items() if c}
    def padd(*ps):
        out={}
        for p in ps:
            for m,c in p.items():out[m]=out.get(m,0)+c
        return {m:c for m,c in out.items() if c}
    def pn(p):return {m:-c for m,c in p.items()}
    vv=[]
    for k in range(5):
        m=[0]*5;m[k]=1;vv.append({tuple(m):1})
    t,ar,ai,br,bi=vv
    determinant=padd(pmul(pn(pmul(t,ar)),bi),pn(pmul(br,pn(pmul(t,ai)))))
    expected=pn(pmul(t,padd(pmul(ar,bi),pn(pmul(ai,br)))))
    assert determinant==expected
    budgets=[]
    for rv,c,es in [(Q(2),Q(3,2),Q(4)),(Q(3),Q(2),Q(5)),(Q(5),Q(4),Q(3))]:
        esc=es*c/rv;assert esc>1
        for rj in (rv+1,rv+3):
            before=es*rj/rv;after=esc*rj/c;assert before==after
            budgets.append({'reference_radius':str(rv),'retreat_radius':str(c),
              'exp_s':str(es),'exp_s_retreat':str(esc),'nominal_wall_radius':str(rj),
              'exp_H_before':str(before),'exp_H_after':str(after),
              'all_modes_symbolic_radial_ratio_product':'(H(c)/H(rv))*(H(R)/H(c))=H(R)/H(rv)',
              'role':'exact paired exponent budget; no Hankel or old root computation'})
    result={'research_id':'WEB-B01-R023/v001','frozen_sources':frozen,
      'noncommuting_exact_cases':cases,'symbol_determinant':{
      'variables':['t','aR','aI','bR','bI'],
      'monomials':[{'exponents':list(m),'coefficient':c} for m,c in sorted(determinant.items())],
      'identity':'det M=-t*(aR*bI-aI*bR)','verified_formally':True},
      'paired_reference_budgets':budgets,
      'PDE_solution_computed':False,'symbol_nonzero_on_actual_pair_certified':False,
      'new_physical_double_zero_point':None,'old_solver_execution':'NOT_RUN',
      'independent_audit':'NOT_RUN','local_rh_action':'NONE',
      'scope':'Only new factorization and full off-zero transport algebra; general analysis in RESULT.'}
    raw=(json.dumps(result,ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode('utf-8')
    args.out.mkdir(parents=True,exist_ok=True);target.write_bytes(raw)
    print('R023 exact bilateral transfer/transport checks: PASS')
    print('Noncommuting 2-jet cases: 3; exact finite-t reference checks: 9')
    print('Full formal complex symbol identity: PASS; paired exponent budgets: 6')
    print('Actual PDE solve / physical symbol certification / old solver / independent audit: NOT_RUN')
    print('raw_sha256 = '+hashlib.sha256(raw).hexdigest())

if __name__=='__main__': main()

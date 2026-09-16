#!/usr/bin/env python3
"""Exact rational checks for the SAVED FINITE mixed arrays, not the PDE operator.

No numerical solver is used in acceptance. All matrix products use Python ints.
The full physical Schur error remains explicitly uncertified.
"""
from __future__ import annotations
from dataclasses import dataclass
from decimal import Decimal, localcontext
from fractions import Fraction as F
from pathlib import Path
import argparse, hashlib, json, math

@dataclass
class Mat:
    a: list[list[int]]
    d: int
    @property
    def m(self): return len(self.a)
    @property
    def n(self): return len(self.a[0]) if self.a else 0

def read(path: Path) -> Mat:
    with path.open() as fp:
        m,n=map(int,fp.readline().split()); vals=fp.read().split()
    if len(vals)!=m*n: raise ValueError(f'{path}: wrong size')
    ds=[Decimal(x) for x in vals]
    k=max([0]+[-x.as_tuple().exponent for x in ds if x])
    out=[]
    for v in ds:
        t=v.as_tuple(); digits=int(''.join(map(str,t.digits)))
        out.append((-1 if t.sign else 1)*digits*10**(t.exponent+k) if v else 0)
    return Mat([out[i*n:(i+1)*n] for i in range(m)],10**k)

def trans(A: Mat)->Mat: return Mat([list(x) for x in zip(*A.a)],A.d)
def mul(A:Mat,B:Mat)->Mat:
    if A.n!=B.m: raise ValueError('multiply dimensions')
    cols=list(zip(*B.a)); return Mat([[sum(x*y for x,y in zip(row,col)) for col in cols] for row in A.a],A.d*B.d)
def sub(A:Mat,B:Mat)->Mat:
    if (A.m,A.n)!=(B.m,B.n): raise ValueError('subtract dimensions')
    d=math.lcm(A.d,B.d); x,y=d//A.d,d//B.d
    return Mat([[x*a-y*b for a,b in zip(ar,br)] for ar,br in zip(A.a,B.a)],d)
def ident(n:int)->Mat:return Mat([[int(i==j) for j in range(n)] for i in range(n)],1)
def norm(A:Mat)->F:return F(max([0]+[sum(abs(v) for v in row) for row in A.a]),A.d)
def val(v:F)->dict:
    with localcontext() as ctx:
        ctx.prec=50; s=str(Decimal(v.numerator)/Decimal(v.denominator))
    return {'numerator':str(v.numerator),'denominator':str(v.denominator),'decimal_display':s}
def interval(c:F,r:F)->dict:return {'lower':val(c-r),'upper':val(c+r)}
def sha(p:Path)->str:return hashlib.sha256(p.read_bytes()).hexdigest()

def run(folder:Path,out:Path)->None:
    names=['A','A_inverse','B','C','L','fL','fH','X','xf','Y','S','rhs','inverse','step','feedback']
    paths={n:folder/f'schur_{n}.txt' for n in names}; M={n:read(p) for n,p in paths.items()}
    A,R,B,C,L=M['A'],M['A_inverse'],M['B'],M['C'],M['L']; X,Y,xf=M['X'],M['Y'],M['xf']; S,Q=M['S'],M['inverse']
    print('exact high inverse defect',flush=True)
    qA=norm(sub(ident(A.n),mul(R,A))); assert qA<1
    kA=norm(R)/(1-qA)
    print('exact primal and adjoint residuals',flush=True)
    r=sub(C,mul(A,X)); rf=sub(M['fH'],mul(A,xf)); s=sub(B,mul(trans(Y),A))
    rn,sn,rfn=norm(r),norm(s),norm(rf)
    print('stationary Schur and RHS',flush=True)
    center=sub(sub(L,mul(B,X)),mul(trans(Y),r))
    rhscenter=sub(sub(M['fL'],mul(B,xf)),mul(trans(Y),rf))
    ec=norm(sub(center,S)); erc=norm(sub(rhscenter,M['rhs']))
    es=ec+sn*kA*rn; ef=erc+sn*kA*rfn
    print('exact inverse and stationary error composition',flush=True)
    qS=norm(sub(ident(S.n),mul(Q,S))); assert qS<1
    qtrue=qS+norm(Q)*es; assert qtrue<1
    kS=norm(Q)/(1-qtrue)
    point=norm(sub(M['rhs'],mul(S,M['step'])))
    step_error=kS*(point+ef+es*norm(M['step']))
    feedback_test=norm(mul(Q,sub(L,S)))
    feedback_lower=max(F(0),feedback_test-norm(Q)*es)
    source=[]
    for i in range(S.n-3,S.n):
        scale=F(1) if i==S.n-3 else F(1,10**17)
        source.append(interval(F(M['step'].a[i][0],M['step'].d)*scale,step_error*scale))
    result={
      'scope':'Exact Schur complement of the SAVED FINITE rational block array ONLY; not the physical infinite operator',
      'campaign_round':18,'finite_low_dimension':S.n,'finite_high_dimension':A.n,
      'input_sha256':{p.name:sha(p) for p in paths.values()},
      'high_inverse_left_defect':val(qA),'finite_high_inverse_inf_upper':val(kA),
      'primal_inf_residual':val(rn),'dual_row_inf_residual':val(sn),'rhs_high_inf_residual':val(rfn),
      'stationary_center_to_saved_S_inf':val(ec),'stationary_rhs_to_saved_inf':val(erc),
      'two_defect_S_remainder_inf_upper':val(sn*kA*rn),'two_defect_rhs_remainder_inf_upper':val(sn*kA*rfn),
      'exact_finite_S_to_saved_inf_upper':val(es),'exact_finite_rhs_to_saved_inf_upper':val(ef),
      'saved_S_inverse_left_defect':val(qS),'exact_finite_S_preconditioned_defect_upper':val(qtrue),
      'exact_finite_S_inverse_inf_upper':val(kS),'finite_step_total_inf_error_upper':val(step_error),
      'finite_feedback_preconditioned_inf_lower':val(feedback_lower),
      'source_step_intervals_du_dx_dy':source,
      'full_physical_Schur_inverse':False,'continuous_projection_error_included':False,
      'true_endpoint_transfer_error_included':False,'infinite_output_and_field_tail_included':False,
      'actual_PDE_newton_step':False,'new_F_equals_zero':False,'independent_audit':'NOT_RUN',
      'all_finite_rational_acceptance_gates_pass':True,
    }
    out.mkdir(parents=True,exist_ok=True);(out/'finite_feedback_certificate.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    for key in ['high_inverse_left_defect','finite_high_inverse_inf_upper','primal_inf_residual','dual_row_inf_residual','exact_finite_S_to_saved_inf_upper','exact_finite_S_preconditioned_defect_upper','exact_finite_S_inverse_inf_upper','finite_step_total_inf_error_upper','finite_feedback_preconditioned_inf_lower']:
        print(key,result[key]['decimal_display'])
    print('du interval',source[0]['lower']['decimal_display'],source[0]['upper']['decimal_display'])
    print('CERTIFIED_FOR_SAVED_FINITE_RATIONAL_ARRAY_ONLY')

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--input',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();run(a.input,a.out)

#!/usr/bin/env python3
"""Exact rational validation of SAVED FINITE ARRAYS ONLY.
Does not validate Fourier quadrature, input-coordinate leakage, Galerkin projection,
or the complete PDE/compact remainder. Those physical gates remain OPEN.
"""
import argparse,json,hashlib
from pathlib import Path
from fractions import Fraction as F
from decimal import Decimal,localcontext

def read_mat(p):
 t=p.read_text().split();nr,nc=map(int,t[:2]);x=t[2:];assert len(x)==nr*nc*2
 mat=[]
 for i in range(nr):
  row=[]
  for j in range(nc):
   re,im=x[2*(i*nc+j):2*(i*nc+j)+2];assert F(im)==0
   row.append(F(re))
  mat.append(row)
 return mat

def denominator_power(mats):
 E=0
 for mat in mats:
  for row in mat:
   for x in row:
    d=x.denominator;i=j=0
    while d%2==0:d//=2;i+=1
    while d%5==0:d//=5;j+=1
    assert d==1;E=max(E,i,j)
 return E

def exact_defect(A,B,S):
 n=len(A);BT=list(zip(*B));worst=0;rows=[]
 for i in range(n):
  val=0
  for j in range(n):
   e=(S*S if i==j else 0)-sum(x*y for x,y in zip(A[i],BT[j]))
   val+=abs(e)
  rows.append(val);worst=max(worst,val)
 return F(worst,S*S),rows

def dec(x):
 with localcontext() as ctx:
  ctx.prec=28;return str(Decimal(x.numerator)/Decimal(x.denominator))
def rec(x):return {'numerator':str(x.numerator),'denominator':str(x.denominator),'decimal_preview':dec(x)}
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--prefix',type=Path,required=True);ap.add_argument('--out',type=Path,required=True);a=ap.parse_args();a.out.mkdir(exist_ok=False,parents=True)
 paths={x:Path(str(a.prefix)+'_'+x+'.txt') for x in ['matrix','inverse','rhs','step']}
 D={x:read_mat(p) for x,p in paths.items()};A,B,b,x=[D[k] for k in ['matrix','inverse','rhs','step']];n=len(A);E=denominator_power([A,B,b,x]);S=10**E
 toint=lambda M:[[int(c*S) for c in row] for row in M]
 AI,BI,bI,xI=[toint(D[k]) for k in ['matrix','inverse','rhs','step']]
 ql,rl=exact_defect(BI,AI,S);qr,rr=exact_defect(AI,BI,S);qbest=min(ql,qr);accepted=qbest<1
 bn=max(sum(abs(c) for c in row) for row in B);inverse=bn/(1-qbest) if accepted else None
 rs=[F(bI[i][0]*S-sum(AI[i][j]*xI[j][0] for j in range(n)),S*S) for i in range(n)]
 res=max(map(abs,rs));err=inverse*res if accepted else None
 out={'scope':'EXACT_RATIONAL_FINITE_ARRAY_INVERSE_ONLY','dimension':n,'finite_array_inverse_accepted':accepted,'left_neumann_gate_passed':ql<1,'right_neumann_gate_passed':qr<1,'used_defect_side':'left' if ql<=qr else 'right','all_input_files_sha256':{k:hashlib.sha256(p.read_bytes()).hexdigest() for k,p in paths.items()},'common_decimal_scale_power':E,'left_defect_inf':rec(ql),'right_defect_inf':rec(qr),'approximate_inverse_inf':rec(bn),'exact_finite_inverse_inf_upper':rec(inverse) if accepted else None,'unstructured_matrix_error_budget':rec((1-qbest)/bn) if accepted else None,'finite_step_residual_inf':rec(res),'exact_finite_step_error_inf_upper':rec(err) if accepted else None,'finite_source_step_interval':{},'left_defect_row_numerators':[str(t) for t in rl],'right_defect_row_numerators':[str(t) for t in rr],'full_current_physical_DF_inverse_certified':False,'Fourier_aliasing_certified':False,'full_input_Hardy_identification_error_certified':False,'full_outgoing_trace_error_certified':False,'compact_complement_Schur_feedback_certified':False,'physical_F_zero':False,'independent_audit':'NOT_RUN'}
 for nm,i,scale in [('du',n-3,1),('dx',n-2,10**17),('dy',n-1,10**17)]:
  out['finite_source_step_interval'][nm]={'lower':rec((x[i][0]-err)/scale),'upper':rec((x[i][0]+err)/scale)} if accepted else None
 (a.out/'finite_array_certificate.json').write_text(json.dumps(out,indent=2));print(n,'finite q_left',dec(ql),'q_right',dec(qr),'inverse',dec(inverse) if accepted else 'NOT_CERTIFIED','step_error',dec(err) if accepted else 'NOT_CERTIFIED');print('FINITE_ARRAY_ACCEPTANCE='+str(accepted));print('PHYSICAL_ACCEPTANCE=NOT_CERTIFIED')
if __name__=='__main__':main()

#!/usr/bin/env python3
"""Exact inherited amplitude unit and exact saved-array omitted-shell witnesses.
The amplitude unit is a physical conclusion conditional on inherited PDE data.
All matrix/shell statements are exclusively about the saved rational arrays.
"""
from pathlib import Path
from fractions import Fraction as F
import argparse,json,hashlib,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from certify_finite_feedback import read,mul,sub,norm,val

def rawfrac(x):return F(int(x['numerator']),int(x['denominator']))
def interval_raw(x):return F(int(x['lo_integer']),2**x['binary_scale']),F(int(x['hi_integer']),2**x['binary_scale'])
def readstr(path):
 with path.open() as fp:m,n=map(int,fp.readline().split());v=fp.read().split()
 return [v[i*n:(i+1)*n] for i in range(m)]
def main(root,out,cert_root=None):
 cert_root=cert_root or root/'run1'
 manifest=json.loads((root/'INPUT_FILES.json').read_text())['files']
 for name,expected in manifest.items():
  assert hashlib.sha256((root/name).read_bytes()).hexdigest()==expected,name
 parent=json.loads((root/'inputs/same_phase_parent.json').read_text());src=parent['source']
 al=interval_raw(src['alpha']); s0=interval_raw(src['s0']);u=interval_raw(src['u']);v=F(1,10)
 assert u[0]>0 and al[1]<0 and s0[1]<0
 E=interval_raw(parent['field_errors']['inner_total'])[1]
 alo,ahi=-al[1],-al[0];slo,shi=-s0[1],-s0[0]
 dref=slo/ahi; derr=(1+u[1]/v)*E/alo; dmin=dref-derr
 assert dmin>F('9.62')
 result={'input_sha256':manifest,'actual_filled_inner_projection_derivative_lower':val(dmin),'actual_projection_error_upper':val(derr),
 'physical_scope':'Inherited same_phase parent controls b_- minus s0(1+cP3) on filled E_1.0006; no new field fit',
 'full_physical_Schur_certified':False,'new_F_equals_zero':False,'independent_audit':'NOT_RUN'}
 M=readstr(root/'run1/mixed384/mixed_matrix.txt');T=(len(M)-3)//2;N=128
 witnesses={}
 block_checks={}
 for R in [192,256]:
  b=root/f'run1/feedback{R}'; X=readstr(b/'schur_X.txt');Y=readstr(b/'schur_Y.txt')
  lr=list(range(N))+list(range(T,T+N+2))+[2*T+2];lc=list(range(N))+list(range(T,T+N))+list(range(2*T,2*T+3))
  hr=list(range(N,R))+list(range(T+N+2,T+R+2));hc=list(range(N,R))+list(range(T+N,T+R))
  sr=list(range(R,T))+list(range(T+R+2,2*T+2));sc=list(range(R,T))+list(range(T+R,2*T))
  # All Schur blocks must be the same exact decimals as the indexed full array.
  full_rhs=readstr(root/'run1/mixed384/mixed_rhs.txt')
  for name,rows,cols,orig in [('A',hr,hc,M),('B',lr,hc,M),('C',hr,lc,M),('L',lr,lc,M),('fL',lr,[0],full_rhs),('fH',hr,[0],full_rhs)]:
   data=readstr(b/f'schur_{name}.txt')
   assert all(data[ii][jj]==orig[i][j] for ii,i in enumerate(rows) for jj,j in enumerate(cols)),(R,name)
  block_checks[str(R)]='All six block arrays exactly match the indexed decimal strings of mixed_matrix/rhs'

  # The saved binary128 residual only chooses a witness; exact arithmetic proves its value.
  p=readstr(b/'schur_primal_shell.txt');i,j=max(((i,j) for i in range(len(p)) for j in range(len(p[0]))),key=lambda ij:abs(float(p[ij[0]][ij[1]])))
  r=F(M[sr[i]][lc[j]])-sum((F(M[sr[i]][hc[k]])*F(X[k][j]) for k in range(len(hc))),F())
  q=readstr(b/'schur_dual_shell.txt');i2,j2=max(((i,j) for i in range(len(q)) for j in range(len(q[0]))),key=lambda ij:abs(float(q[ij[0]][ij[1]])))
  s=F(M[lr[j2]][sc[i2]])-sum((F(Y[k][j2])*F(M[hr[k]][sc[i2]]) for k in range(len(hr))),F())
  assert r!=0 and s!=0
  witnesses[str(R)]={'scope':'EXACT OMITTED-SHELL ENTRIES OF SAVED FINITE ARRAY, not continuous PDE residuals',
   'primal':{'row_full':sr[i],'column_low':j,'value':val(r)},
   'dual':{'row_low':j2,'column_full':sc[i2],'value':val(s)}}
 result['omitted_shell_witnesses']=witnesses
 result['full_array_block_identity']=block_checks
 c1=json.loads((cert_root/'check192/finite_feedback_certificate.json').read_text());c2=json.loads((cert_root/'check256/finite_feedback_certificate.json').read_text())
 gap=rawfrac(c2['source_step_intervals_du_dx_dy'][0]['lower'])-rawfrac(c1['source_step_intervals_du_dx_dy'][0]['upper'])
 assert gap>0;result['finite_source_u_intervals_disjoint_gap_lower']=val(gap)
 print('computing exact preconditioned finite-Schur difference',flush=True)
 q2=read(root/'run1/feedback256/schur_inverse.txt');sd=sub(read(root/'run1/feedback256/schur_S.txt'),read(root/'run1/feedback192/schur_S.txt'))
 e=rawfrac(c1['exact_finite_S_to_saved_inf_upper'])+rawfrac(c2['exact_finite_S_to_saved_inf_upper'])
 product=mul(q2,sd); lower=norm(product)-norm(q2)*e;assert lower>1
 result['finite_preconditioned_Schur_truncation_change_lower']=val(lower)
 # This is a finite diagonal norm change, not a change of angular width or of the PDE residual.
 weights=[8]*128+[1]*128+[10**6,100,10]
 def weighted_norm(A):
  return max(sum(F(abs(a),A.d)*weights[j]/weights[i] for j,a in enumerate(row)) for i,row in enumerate(A.a))
 left_norm=max(sum(F(abs(a),q2.d) for a in row)/weights[i] for i,row in enumerate(q2.a))
 weighted_error=left_norm*e*max(weights)
 weighted_upper=weighted_norm(product)+weighted_error
 assert weighted_upper<F('0.017')
 result['finite_coordinate_weights']={'y_0_to_127':'8','x_0_to_127':'1','du':'1000000','1e17_dx':'100','1e17_dy':'10'}
 result['finite_weighted_Schur_truncation_change_upper']=val(weighted_upper)
 result['left_scaled_saved_inverse_inf_upper']=val(left_norm)

 result['all_scope_checks_pass']=True
 out.mkdir(parents=True,exist_ok=True);(out/'feedback_scope_certificate.json').write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n')
 print('actual d_minus lower',val(dmin)['decimal_display'])
 print('finite weighted truncation-change upper',val(weighted_upper)['decimal_display']);print('finite du gap',val(gap)['decimal_display']);print('finite preconditioned Schur difference lower',val(lower)['decimal_display'])
 for R,w in witnesses.items():print('finite omitted shell',R,w['primal']['value']['decimal_display'],w['dual']['value']['decimal_display'])
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--root',type=Path,required=True);p.add_argument('--out',type=Path,required=True);p.add_argument('--cert-root',type=Path);a=p.parse_args();main(a.root,a.out,a.cert_root)

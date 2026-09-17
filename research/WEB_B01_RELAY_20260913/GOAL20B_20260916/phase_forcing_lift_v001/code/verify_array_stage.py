"""Verify only the explicitly selected original finite arrays.
All entries are enclosed with integer, outward dyadic products.
This is NOT a continuous PDE discretization certificate.
"""
from pathlib import Path
import argparse,json
from integer_matrices import *

def main():
 p=argparse.ArgumentParser();p.add_argument('--blocks',type=Path,required=True);p.add_argument('--out',type=Path,required=True);p.add_argument('--kind',choices=['phase_rows','inverse','response'],required=True);p.add_argument('--start',type=int,default=0);p.add_argument('--count',type=int,default=64);a=p.parse_args();refuse(a.out)
 v=Path(__file__).resolve().parents[1];D=load_interval(a.blocks/'D384.interval.txt'); hashes={'D384':sha(a.blocks/'D384.interval.txt')}
 if a.kind=='phase_rows':
  B=load_interval(a.blocks/'B_phase.interval.txt');Y=load_interval(a.blocks/'Y_extended.interval.txt')
  h=sub(B,mul(Y,D));save_interval(a.out/'B_minus_YD.interval.txt',h)
  report={'kind':a.kind,'array_only':True,'physical_equality':False,'input_hashes':{**hashes,'B_phase':sha(a.blocks/'B_phase.interval.txt'),'Y_extended':sha(a.blocks/'Y_extended.interval.txt')},'output_sha256':sha(a.out/'B_minus_YD.interval.txt')}
 else:
  rows=512 if a.kind=='inverse' else 259
  if a.start<0 or a.count<1 or a.start+a.count>rows:raise ValueError('row range')
  s=slice(a.start,a.start+a.count)
  if a.kind=='inverse':
   K=read_exact_dyadic(v/'inputs/finite_high_inverse_K384.dyadic.txt');KD=mul((K[0][s,:],K[1]),D)
   target=eye(512)[0][s,:],0
   residual=sub(target,KD)
  else:
   R=load_interval(a.blocks/'R_phase.interval.txt');Bminus=load_interval(a.blocks.parent/'phase_rows/B_minus_YD.interval.txt');T=read_exact_dyadic(v/'inputs/phase_response_T384.dyadic.txt')
   H=mul((R[0][s,:],R[1]),Bminus);TD=mul((T[0][s,:],T[1]),D);residual=sub(H,TD)
   hashes.update({'R_phase':sha(a.blocks/'R_phase.interval.txt'),'B_minus_YD':sha(a.blocks.parent/'phase_rows/B_minus_YD.interval.txt')})
  dest=a.out/'residual.interval.txt';save_interval(dest,residual)
  rowsums=[Fraction(sum(abs(int(x))for x in row)+residual[0].shape[1]*residual[1],UNIT)for row in residual[0]]
  bound=max(rowsums)
  limit=Fraction(1,10**10) if a.kind=='inverse' else Fraction(1,10**5)
  report={'kind':a.kind,'start':a.start,'count':a.count,'array_only':True,'physical_equality':False,'input_hashes':hashes,'outward_scale':P,'common_entry_radius_units':residual[1],'complete_residual_sha256':sha(dest),'absolute_row_sum_bounds':[pack(x)for x in rowsums],'block_max_row_sum':pack(bound),'strict_array_allocation':pack(limit),'allocation_pass':bound<limit}
  if not bound<limit:raise ArithmeticError(f'finite {a.kind} allocation not met: {pack(bound)}')
 (a.out/'stage.json').write_text(json.dumps(report,indent=2)+'\n')
 print(a.kind,a.start,a.count, report.get('block_max_row_sum',{}).get('decimal_display','COMPLETE_INTEGER_PRODUCT'))
if __name__=='__main__':main()

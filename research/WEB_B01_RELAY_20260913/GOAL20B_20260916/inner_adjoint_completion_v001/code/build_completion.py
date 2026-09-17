"""Construct a frozen dyadic U-polynomial from the inherited inner test. No PDE is sampled."""
import argparse
from completion_common import *
def main():
 p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True);a=p.parse_args();refuse(a.out)
 v=Path(__file__).resolve().parents[1];validate_inputs(v)
 inner=load_interval(v/'inputs/inner_tests_parent.interval.txt')
 # Proposal is defined from exact inherited matrix centers. Final verification pays matching error to the full inherited intervals.
 pc=(inner[0],0);g0,ga=legendre_matrices();
 h=mul(pc,(ga[0].T,ga[1]));save_interval(a.out/'proposal_legendre_moments.interval.txt',h)
 coeff=(h[0]*np.array([2*n+1 for n in range(N)],dtype=object)[None,:],h[1]*(2*N-1))
 ql=mul(coeff,g0);d=ql[0].copy();d[:,:-2]-=ql[0][:,2:]
 path=a.out/'completion_U_coefficients.dyadic.txt'
 with path.open('w') as f:
  f.write(f'DYADIC_MATRIX_V1 259 {N} {P}\n')
  for row in d:f.write(' '.join(str(int(t))for t in row)+'\n')
 jsonout(a.out/'construction.json',{'method':'Finite Legendre moment matching, Laurent expansion, exact dyadic proposal in U basis','proposal_only':True,'acceptance_is_separate':True,'coefficients_sha256':sha(path),'dimension':[259,N],'input_sha256':sha(v/'inputs/inner_tests_parent.interval.txt')})
 print('CONSTRUCTED exact dyadic polynomial rows 259x384; no field/density/root evaluation')
if __name__=='__main__':main()

#!/usr/bin/env python3
"""Correct coordinate factors structurally, without multiplying by the PDE head condition number.
Only the INPUT COORDINATE CHANNEL is certified. All physical operator corrections remain required.
"""
from pathlib import Path
import argparse, importlib.util, json
from fractions import Fraction as F
s=importlib.util.spec_from_file_location('pl',Path(__file__).with_name('certify_phase_lift.py'))
p=importlib.util.module_from_spec(s);s.loader.exec_module(p)
I,iv,ub=p.I,p.iv,p.ub

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--lift',type=Path,required=True);ap.add_argument('--out',type=Path,required=True);args=ap.parse_args();args.out.mkdir(exist_ok=False,parents=True)
    hashes=p.check_inputs();d=json.loads((args.lift/'continuous_prefix_matrices.json').read_text());cert=json.loads((args.lift/'phase_lift_certificate.json').read_text());N=cert['N']
    C=[[iv(x) for x in row] for row in d['sphere_legendre_to_chebyshev']]
    H=[[iv(x) for x in row] for row in d['true_endpoint']]
    old,_=p.load_matrix(p.BASE/'inputs/head128_Hmap.txt')
    Ci=[[I(0) for _ in range(N)] for _ in range(N)]
    for j in range(N):
        for i in range(j,-1,-1):
            Ci[i][j]=((1 if i==j else 0)-sum((C[i][k]*Ci[k][j] for k in range(i+1,j+1)),I(0)))/C[i][i]
    E=[]
    for i in range(N):
        E.append([sum((old[i][k]*Ci[k][j] for k in range(j+1)),I(0))-H[i][j] for j in range(N)])
    wt=[I(max(1,n)).sqrt() for n in range(N)];rows=[];cols=[I(0)]*N
    for i in range(N):
        r=I(0)
        for j in range(N):
            val=E[i][j].ab()*wt[i]/wt[j];r+=val;cols[j]+=val
        rows.append(r)
    en=ub((p.ar.maximum(*rows)*p.ar.maximum(*cols)).sqrt())
    inv=iv(cert['actual_prefix_inverse_operator_upper']);serr=ub(en*inv)
    finite=json.loads((p.BASE/'inputs/finite_array_certificate_original.json').read_text())
    for label in ['matrix','inverse','rhs','step']:
        assert p.hashlib.sha256((p.BASE/('inputs/head128_'+label+'.txt')).read_bytes()).hexdigest()==finite['all_input_files_sha256'][label]
    ql=I(F(int(finite['left_defect_inf']['numerator']),int(finite['left_defect_inf']['denominator'])))
    # Extend the energy weights by one for all three scaled source coordinates.
    old_scaled_error=ub(I((N+3)*(N-1)).sqrt()*ql)
    newgate=ub(old_scaled_error*(1+serr)+serr)
    assert serr.hi<I('1e-12').lo and newgate.hi<I('1e-12').lo
    out={'scope':'STRUCTURED_INPUT_COORDINATE_CHANNEL_ONLY_NOT_FULL_PHYSICAL_HEAD',
         'N':N,'input_sha256':hashes,
         'right_factor':'S=(Hhat_Legendre C_reference^-1) H_true_Chebyshev^-1',
         'right_factor_minus_identity_energy_upper':serr.dump(),
         'old_approximate_inverse_defect_in_energy_upper':old_scaled_error.dump(),
         'coordinate_only_corrected_candidate_preconditioned_defect_upper':newgate.dump(),
         'sources_unchanged_under_invertible_geometry_coordinate_change':True,
         'full_tail_graph_is_not_set_zero':True,
         'full_Schur_invariant_under_triangular_coordinate_shear':True,
         'physical_D_HH_inverse':False,'full_physical_Schur_error':False,'new_F_zero':False}
    (args.out/'structured_coordinate_transfer.json').write_text(json.dumps(out,indent=2))
    (args.out/'reference_inverse_and_coordinate_error.json').write_text(json.dumps({'reference_inverse':[[x.dump() for x in row] for row in Ci],'Hhat_Cinv_minus_Htrue':[[x.dump() for x in row] for row in E]},indent=2))
    print('RIGHT_COORDINATE_ERROR',serr.approx());print('COORDINATE_CHANNEL_GATE',newgate.approx());print('FULL_PHYSICAL_HEAD_CERTIFIED=false')
if __name__=='__main__':main()

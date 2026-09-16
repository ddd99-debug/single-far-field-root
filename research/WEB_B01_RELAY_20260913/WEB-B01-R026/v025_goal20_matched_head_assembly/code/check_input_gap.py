#!/usr/bin/env python3
"""Outward enclosure of true endpoint minus rational numerical center.
This is NOT an error enclosure for the assembled Jacobian matrix.
"""
import argparse, importlib.util, json
from fractions import Fraction as F
from pathlib import Path
from input_common import BASE, verify_inputs, read

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--out',type=Path,required=True);args=ap.parse_args()
    hashes=verify_inputs();args.out.mkdir(exist_ok=False,parents=True)
    spec=importlib.util.spec_from_file_location('old_interval',BASE/'inputs/interval_helpers_original.py')
    ar=importlib.util.module_from_spec(spec);spec.loader.exec_module(ar);I=ar.I
    iv=lambda x:I(int(x['lo_integer']),int(x['hi_integer']),raw=True)
    r=read('reconstruction_refined_original.json');j=read('joint_fields_original.json')
    s=I('1.001');rho=I('1.0033');t=s/rho;E=iv(r['geometry_entire_error_Xrho'])
    vals=[I(0),I(0),I(0)]
    for n,(x,y) in enumerate(zip(r['geometry_coefficient_intervals'],j['geometry_center_rational'])):
        err=(iv(x)-I(F(y))).ab()*s**n
        for der in range(3): vals[der]+=n**der*err
    sums=[1/(1-t),t/(1-t)**2,t*(1+t)/(1-t)**3]
    vals=[(x+E*y).upper() for x,y in zip(vals,sums)]
    sources=[(iv(x)-I(F(y))).ab() for x,y in zip(r['source_step_du_dx_dy'],j['source_center_du_dx_dy'])]
    total=sum(vals,I(0)).upper()
    assert total.hi<I('3.769e-15').lo
    out={'scope':'INPUT_DISCREPANCY_ONLY_NOT_JACOBIAN_ERROR','input_sha256':hashes,
         's':s.dump(),'rho':rho.dump(),'value_first_second_weighted_sum_upper':[x.dump() for x in vals],
         'G_s_discrepancy_upper':total.dump(),'source_du_dx_dy_discrepancy_upper':[x.dump() for x in sources],
         'matrix_error_bound_certified':False,'full_DF_inverse_certified':False,'new_F_zero':False,
         'independent_audit':'NOT_RUN','local_RH_action':'NONE'}
    (args.out/'input_gap_certificate.json').write_text(json.dumps(out,indent=2))
    print('INPUT_GAP_G_s_UPPER',total.approx());print('MATRIX_ERROR_CERTIFIED=false')
if __name__=='__main__': main()

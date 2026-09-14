#!/usr/bin/env python3
"""Check new orientation algebra; do not rerun or certify the old PDE proofs."""
from __future__ import annotations
import argparse
import hashlib
import json
from fractions import Fraction as F
from pathlib import Path


def det2(a):
    return a[0][0]*a[1][1]-a[0][1]*a[1][0]


def det3(a):
    return sum((-1)**j*a[0][j]*det2([r[:j]+r[j+1:] for r in a[1:]]) for j in range(3))


def mul(a,b):
    return [[sum(a[i][k]*b[k][j] for k in range(len(b))) for j in range(len(b[0]))] for i in range(len(a))]


def sign(x):
    return (x>0)-(x<0)


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--out',type=Path,required=True)
    ap.add_argument('--check-local-inputs',action='store_true',help='Hash previous input bytes only; never execute their code.')
    args=ap.parse_args()
    if args.out.exists() and (not args.out.is_dir() or any(args.out.iterdir())):
        raise SystemExit('Refusing to overwrite a nonempty output path.')
    here=Path(__file__).resolve().parent
    inp_bytes=(here/'INPUT.json').read_bytes()
    inp=json.loads(inp_bytes)
    checks=[]
    def ck(name,condition):
        if not condition:
            raise AssertionError(name)
        checks.append(name)
    p=inp['imported_premises']
    a,b=map(F,p['J']);lo,hi=map(F,p['unique_root_bracket'])
    dl,du=map(F,p['det_C_derivative_open_bounds'])
    ck('imported_root_bracket_is_inside_J',a<lo<hi<b)
    ck('imported_derivative_bounds_are_strictly_negative',dl<du<0)
    S=[[F(1),F(0)],[F(0),F(-1)]]
    ck('cartesian_second_column_orientation',p['source_column_transform']==[[1,0],[0,-1]])
    for i,A in enumerate([[[1,0],[0,1]],[[2,3],[5,7]],[[0,2],[-3,4]],[[1,2],[2,4]]]):
        A=[[F(x) for x in r] for r in A]
        ck(f'det_C_times_diag_minus_identity_{i}',det2(mul(A,S))==-det2(A))
    nu_left,nu_right=-1,1
    cap_indices=[-nu_left,nu_right]
    charge=nu_right-nu_left
    ck('lower_cap_outward_orientation',cap_indices[0]==1)
    ck('upper_cap_outward_orientation',cap_indices[1]==1)
    ck('nonzero_auxiliary_crossing_charge',sum(cap_indices)==charge==2)
    ck('radial_degree_and_cap_charge_cancel',charge+(-2)==0)
    for i,(c,s) in enumerate([(F(1),F(0)),(F(0),F(1)),(F(3,5),F(4,5)),(F(5,13),F(-12,13))]):
        rho=F(7,11)
        ck(f'rational_unit_direction_{i}',c*c+s*s==1)
        jac=[[0,1,0],[c,0,-rho*s],[-s,0,-rho*c]]
        ck(f'polar_orientation_rho_u_chi_{i}',det3(jac)==rho)
    for i,P in enumerate([[[1,2],[0,1]],[[-1,0],[0,1]],[[0,-1],[1,0]],[[2,1],[1,1]]]):
        ds=sign(det2(P))
        ck(f'global_target_frame_keeps_charge_nonzero_{i}',ds*charge!=0)
        ck(f'global_target_frame_keeps_boundary_balance_{i}',ds*charge+ds*(-2)==0)
    verified=[]
    if args.check_local_inputs:
        root=here.parents[1]
        for rel,meta in inp['inputs'].items():
            data=(root/rel).read_bytes()
            ck('input_bytes:'+rel,len(data)==meta['bytes'])
            ck('input_sha256:'+rel,hashlib.sha256(data).hexdigest()==meta['sha256'])
            verified.append(rel)
    result={
        'research_id':inp['research_id'],
        'SOURCE_HEAD':inp['SOURCE_HEAD'],
        'input_sha256':hashlib.sha256(inp_bytes).hexdigest(),
        'scope':'Exact new orientation checks only; topology is proved in RESULT.md and old PDE/interval premises are NOT recertified here.',
        'imported_premises_status':'FROZEN_AUTHOR_CANDIDATES_NOT_REEXECUTED',
        'checked_local_input_files':verified,
        'fiber_indices':{'below_u0':nu_left,'above_u0':nu_right},
        'oriented_cap_indices':cap_indices,
        'crossing_charge':charge,
        'old_radial_slice_degree':-2,
        'boundary_total':0,
        'checks_passed':len(checks),
        'checks':checks,
        'old_solvers_executed':False,
        'new_physical_parameter_box':None,
        'actual_eta':None,
        'actual_q':None,
        'accepted_as_nonzero_double_zero_step':False,
        'independent_audit':'NOT_RUN',
        'local_rh_action':'NONE'
    }
    args.out.mkdir(parents=True,exist_ok=True)
    (args.out/'algebra_checks.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print('CHECKPOINT: new orientation algebra checks passed:',len(checks))
    print('Fiber indices = (-1,+1); oriented caps = (+1,+1); charge = +2.')
    print('Charge + old radial degree = 0. No old PDE solver was executed.')
    print('Topology: see RESULT.md. Explicit nonlinear step remains NOT_CERTIFIED.')

if __name__=='__main__':
    main()

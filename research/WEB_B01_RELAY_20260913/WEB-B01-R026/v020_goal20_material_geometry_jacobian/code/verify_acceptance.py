#!/usr/bin/env python3
"""Final strict rational gates on full computed interval files, not PDE recomputation."""
from pathlib import Path
from fractions import Fraction as F
import argparse,json,hashlib
ap=argparse.ArgumentParser();ap.add_argument('--run',type=Path,required=True);ap.add_argument('--out',type=Path,required=True);a=ap.parse_args()
def ij(d):return F(int(d['lo_integer']),2**d['binary_scale']),F(int(d['hi_integer']),2**d['binary_scale'])
def lt(d,b):assert ij(d)[1]<F(b)
def inside(d,l,h):x,y=ij(d);assert F(l)<x<=y<F(h)
files={k:a.run/p for k,p in {'trace':'trace/geometry_trace_certificate.json','material':'material/material_layer_certificate.json','action':'action_final/geometry_border_action_certificate.json','rank':'rank_one_final/rank_one_geometry_certificate.json'}.items()};d={k:json.loads(p.read_text()) for k,p in files.items()}
lt(d['trace']['bounds']['real']['entire_inner_error_bound'],'9.553e-53');lt(d['trace']['bounds']['rotated']['entire_inner_error_bound'],'8.677e-49')
lt(d['material']['complex_family']['complete_boundary_contraction'],'.968328');lt(d['material']['real_output_family']['complete_boundary_contraction'],'.876517')
lt(d['material']['whole_geometry_Euler_field_error_C0'],'2.274e-44');lt(d['material']['whole_geometry_Euler_field_error_A_H_radial_disk'],'4.289e-34')
assert ij(d['action']['directions']['difference']['necessary_relative_norm_lower_interval'])[0]>F(5983)
inside(d['rank']['rank_one_denominator'],'1.591168245095','1.591168245098')
steps=d['rank']['rank_one_corrected_source_step_scaled_z_and_u'];inside(steps[0],'-9.5541465e-12','-9.5541458e-12');inside(steps[1],'4.2419694e-12','4.2419700e-12');inside(steps[2],'3.1835508e-7','3.1835511e-7')
out={'accepted_numeric_gates':True,'input_files_sha256':{k:hashlib.sha256(p.read_bytes()).hexdigest() for k,p in files.items()},'meaning':'only the stated full directional geometry derivative and rank-one inverse; not current full DF or nonlinear zero','new_F_zero':False,'independent_audit':'NOT_RUN'}
a.out.parent.mkdir(parents=True,exist_ok=True);a.out.write_text(json.dumps(out,indent=2));print('ALL_EXACT_RATIONAL_DIRECTIONAL_AND_RANK_ONE_GATES_PASSED; FULL_NONLINEAR_ZERO_NOT_CERTIFIED')

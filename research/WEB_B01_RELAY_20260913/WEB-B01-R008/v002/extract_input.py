#!/usr/bin/env python3
"""Copy frozen input bounds and bind source bytes; never execute old solvers."""
from pathlib import Path
import hashlib,json
p=Path(__file__).resolve().parent
r=p.parents[1]
paths={'geometry':'WEB-B01-R007/v002/run3/matched_geometry.json',
 'trace11':'WEB-B01-R007/v002/run3/ladder_11.json',
 'trace10':'WEB-B01-R007/v002/run3/ladder_10.json',
 'outgoing_inverse':'WEB-B01-R008/v001/run2/certificate.json'}
vals={k:json.loads((r/v).read_text()) for k,v in paths.items()}
g=vals['geometry']; n=vals['outgoing_inverse']
e4=next(x for x in g['annulus_bounds'] if x['annulus_weight']==['11','11'] and x['derivative_order']==4)['rho_Xi_bound']
kdiff=next(x for x in n['predictor_whole_box'] if x['weight']=='10')['normalized_K_difference_upper']
out={'origin_files':{k:{'path':v,'sha256':hashlib.sha256((r/v).read_bytes()).hexdigest()} for k,v in paths.items()},
 'status':'Imported bounds retain their original author-candidate dependency status; no old solver executed',
 'epsilon4_parent_11':e4,'Q':g['Q'],'Q_Taylor_segment':g['Q_Taylor_segment'],'rho':g['rho'],
 'F_parent_11':vals['trace11']['full_actual_outer_trace_Y_bound'],
 'F_target_10':vals['trace10']['full_actual_outer_trace_Y_bound'],
 'K_difference_target_10':kdiff,
 'frozen_dependencies':{'normalized_high_inverse_linf':'8','tail_offdiagonal_row_sum':'0.04','tail_starts':32,
 'band_offsets':[-3,9],'q_power_normalization_CD':'0.208','radial_normalized_E':'3.469'}}
b=(json.dumps(out,indent=2)+'\n').encode()
target=p/'INPUT_BOUNDS.json'
if target.exists() and target.read_bytes()!=b:
    raise SystemExit('Existing frozen input differs; refusing overwrite')
target.write_bytes(b)
print(hashlib.sha256(b).hexdigest())

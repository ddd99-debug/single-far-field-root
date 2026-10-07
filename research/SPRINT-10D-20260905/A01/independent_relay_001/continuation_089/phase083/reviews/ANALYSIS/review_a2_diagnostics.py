"""Independent diagnostic consistency check; no PDE certification.
Read only A2 source/data; all outputs confined to this review directory.
"""
from pathlib import Path
import json, math, hashlib

HERE=Path(__file__).resolve().parent
A2=HERE.parent.parent/'tasks'/'A2'
FILES=['GEOMETRY.md','solver_core.py','current_response.py','CURRENT_00.json','UPDATE_00.json','UPDATE_01.json','UPDATE_02.json']
snaps=HERE/'early_snapshot'
snaps.mkdir(exist_ok=True)
bind=[]
for name in FILES:
    src=A2/name
    raw=src.read_bytes()
    (snaps/name).write_bytes(raw)
    bind.append({'path':str(src.relative_to(HERE.parent.parent)),'sha256':hashlib.sha256(raw).hexdigest(),'size':len(raw),'stable_read':raw==src.read_bytes()})

def zseq(v): return [complex(*z) for z in v]
def norm(v,w): return math.sqrt(2*math.pi*sum(t*abs(z)**2 for t,z in zip(w,v)))
out={'scope':'UNVALIDATED independent binary64 internal-consistency diagnostic; no continuous-wall or all-mode certification','input_binding':bind,'steps':[]}
base=json.loads((snaps/'CURRENT_00.json').read_text())
prev=base
for step in range(3):
    row=json.loads((snaps/f'UPDATE_{step:02d}.json').read_text())
    new=row['new_response']; w=prev['weights']; rr=zseq(prev['R']); rn=zseq(new['R']); cols=[zseq(j) for j in prev['Jcolumns']] if 'Jcolumns' in prev and prev['Jcolumns'] else []
    if not cols:
        currpath=A2/f'CURRENT_{step:02d}.json'
        curraw=currpath.read_bytes(); (snaps/currpath.name).write_bytes(curraw)
        curr=json.loads(curraw)
        cols=[zseq(j) for j in curr['Jcolumns']]
        out.setdefault('extra_inputs',[]).append({'path':str(currpath.relative_to(HERE.parent.parent)),'sha256':hashlib.sha256(curraw).hexdigest()})
    eta=row['eta']; jh=[sum(h*col[i] for h,col in zip(eta,cols)) for i in range(len(rr))]
    pred=[r+j for r,j in zip(rr,jh)]
    sums=[sum(b*math.comb(8,j)*t**j*(1-t)**(8-j) for j,b in enumerate(new['beta'][side:side+9])) for side in [0,9] for t in [0,.25,.5,.75,1]]
    out['steps'].append({'step':step,'before_norm_recomputed':norm(rr,w),'after_norm_recomputed':norm(rn,w),'pred_norm_recomputed':norm(pred,w),'remainder_recomputed':norm([a-b for a,b in zip(rn,pred)],w),'reported_after_difference':norm(rn,w)-row['after_f_norm'],'f_FF1_ratio':new['Rnorm_f']/new['Rnorm_FF1'],'beta_in_exact_claimed_box':all(-.2<=b<=1.8 for b in new['beta']),'update_identity_max_abs':max(abs(b+h-n) for b,h,n in zip(prev['beta'],eta,new['beta'])),'sampled_wall_values':[new[s]['sampled_boundary_max'] for s in ['plus','minus']],'optical_defects':new['optical_defect'],'shape_increment_linf':max(map(abs,eta)),'radial_sample_range':[6+min(sums),6+max(sums)]})
    prev=new
out['geometry_exact_decimal_arithmetic_checks']={'origin_star_numerator_lower_decimal':'5.79*3.79-2*8.01 = 5.9241 > 0','own_exclusive_clearance':'5.79-(5.5+0.25)=0.04','opposite_exclusive_clearance':'9.5-0.25-7.81=1.44','hausdorff_distinctness':'9.5-7.81=1.69','union_ball_check':'5.79^2-2^2=29.5241 > 5.4^2=29.16'}
(HERE/'A2_EARLY_DIAGNOSTIC.json').write_text(json.dumps(out,indent=2))
print(json.dumps(out,indent=2))

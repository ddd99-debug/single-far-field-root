"""Nonlinear hostile test of the particular fitted phase-cancelling direction."""
import math,json,time,hashlib
from pathlib import Path
from coupled_peak import Coupled,cheb
from kernel_reference import qrsolve
P=Path(__file__).resolve().parent
def run():
    start=time.time();cpraw=(P/'COUPLED_PEAK.json').read_bytes();phraw=(P/'PHASE_FEEDBACK.json').read_bytes();cp=json.loads(cpraw);ph=json.loads(phraw)
    C=Coupled();y=cp['y'];mus=C.mu;kept=ph['kept'];A=[cheb(mus[j],C.L) for j in kept]
    coeff,qd,_=qrsolve(A,ph['pointwise_target_steps'],1e-15);coeff=[z.real for z in coeff]
    err=max(abs(sum(a*b for a,b in zip(row,coeff))-v) for row,v in zip(A,ph['pointwise_target_steps']))
    dy=ph['unconstrained_old_step']+coeff;rows=[]
    for frac in [.001,.01,.03,.1,1.]:
        yy=[a+frac*b for a,b in zip(y,dy)];geo=C.geometry(yy)
        row={'fraction':frac,'geometry_float':geo,'y':yy}
        if geo['inner_gap_bound_float']<.35 or geo['axial_separation_bound_float']<.35 or geo['target_radius_upper_float']>18:
            row['status']='NOT_EVALUATED_SUFFICIENT_GEOMETRY_GUARD_FAILED';row['not_contact_proof']=True
        else:
            vals,old,meta=C.evaluate(yy,True);row.update(status='ACTUAL_FINITE_NONLINEAR_RESOLVE',meta=meta,mass_ratio_to_base=meta['mass']/cp['final']['mass'])
        rows.append(row);print(json.dumps({k:v for k,v in row.items() if k!='y'}),flush=True)
    out={'status':'FINITE_HOSTILE_TEST_NOT_PHYSICAL_EXCLUSION','input_sha256':{'COUPLED_PEAK.json':hashlib.sha256(cpraw).hexdigest(),'PHASE_FEEDBACK.json':hashlib.sha256(phraw).hexdigest()},'target_polynomial_degree':C.L,'pointwise_to_polynomial_max_sample_error':err,'polynomial_QR_min':qd,'rows':rows,'elapsed':time.time()-start,'interpretation':'Small linear residual is not a nonlinear endpoint. Large controls/failed sufficient bounds do not exclude other fields or geometry.'}
    (P/'LINEAR_HOSTILE.json').write_text(json.dumps(out,indent=2))
if __name__=='__main__':run()

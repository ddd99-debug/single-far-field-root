"""Diagnostic of the ACTUAL finite residual, not an arbitrary load or range theorem."""
import json,math
from pathlib import Path
from kernel_reference import qrsolve
P=Path(__file__).resolve().parent
def run():
    j=json.loads((P/'MASS_JACOBIAN.json').read_text());cp=json.loads((P/'COUPLED_PEAK.json').read_text());N=len(cp['target_values'])
    R=[complex(a[1],a[2]) for a in cp['target_values']];mx=max(map(abs,R));weights=[max(.08,(abs(a)/mx)**3) for a in R]
    def unweight(col):return [complex(col[i],col[N+i])*math.sqrt(N)/weights[i] for i in range(N)]
    b=unweight(j['columns'][10]);W=[unweight(c) for c in j['columns'][:10]]
    q=[];A=[];kept=[]
    for i in range(N):
        if abs(b[i])<1e-10:continue
        q.append((R[i]*b[i].conjugate()).imag/abs(b[i]));A.append([(col[i]*b[i].conjugate()).imag/abs(b[i]) for col in W]);kept.append(i)
    coef,qd,cs=qrsolve(A,[-z for z in q],1e-12);coef=[c.real for c in coef]
    after=[a+sum(c*d for c,d in zip(row,coef)) for a,row in zip(q,A)]
    shifts=[]
    for i in kept:
        rr=R[i]+sum(W[l][i]*coef[l] for l in range(10));shifts.append(-(rr*b[i].conjugate()).real/abs(b[i])**2)
    out={'status':'FINITE_FULL_FEEDBACK_LINEAR_DIAGNOSTIC_ONLY','sample_count':N,'kept':kept,'phase_residual_before_rms':math.sqrt(sum(a*a for a in q)/len(q)),'phase_residual_after_unconstrained_rms':math.sqrt(sum(a*a for a in after)/len(after)),'unconstrained_old_step':coef,'unconstrained_old_step_max':max(map(abs,coef)),'pointwise_target_steps':shifts,'pointwise_target_step_max':max(map(abs,shifts)),'scaled_QR_min':qd,'linear_phase_before':q,'linear_phase_after':after,'scope':'Field derivatives are from refitting both old components. Target freedom is counterfactual independent real shifts at every node. No nonlinear step, smooth target, all-mode range or physical impossibility follows.'}
    (P/'PHASE_FEEDBACK.json').write_text(json.dumps(out,indent=2));print(json.dumps({k:v for k,v in out.items() if not isinstance(v,list)}))
if __name__=='__main__':run()

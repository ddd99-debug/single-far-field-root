import json,math,cmath
from pathlib import Path
from joint_response import Joint
from coupled_peak import Coupled,OLD
P=Path(__file__).resolve().parent
def run():
    initial=json.loads((P/'NODAL_GRID.json').read_text());host=json.loads((P/'HOSTILE_REFIT.json').read_text());rep=host['reports'][-1];C=Coupled();y=host['y'];x,c=C.split(y)
    m0=Joint(**initial['config']);cfg={k:v for k,v in rep['config'].items() if k not in ['source_factor_inner','source_factor_common']};m1=Joint(**cfg)
    resp0=(initial['source'],[complex(*z) for z in initial['coefficients']]);resp1=(rep['source'],[complex(*z) for z in rep['coefficients']]);pts=[]
    for j in range(24):
        u=-1+2*(j+.5)/24;lo=max(m0.radii(initial['x'],u)[0],m1.radii(x,u)[0])+.05;hi=min(m0.radii(initial['x'],u)[1],C.radius(u,c))-.05
        if hi<=lo:continue
        sn=math.sqrt(1-u*u)
        for l in range(6):
            r=lo+(hi-lo)*(l+.5)/6;w=4*math.pi/24*(hi-lo)/6*r*r
            a=m0.value(r*sn,r*u,resp0);b=m1.value(r*sn,r*u,resp1);pts.append((w,a,b))
    na=sum(w*abs(a)**2 for w,a,b in pts);nb=sum(w*abs(b)**2 for w,a,b in pts);lam=sum(w*a.conjugate()*b for w,a,b in pts)/na
    non_scaling=math.sqrt(sum(w*abs(b-lam*a)**2 for w,a,b in pts)/nb)
    cp=json.loads((P/'COUPLED_PEAK.json').read_text());fine=json.loads((P/'INDEPENDENT.json').read_text())
    out={'status':'FINITE_COMPARISON_NOT_ENDPOINT_CRITERION','points':len(pts),'complex_scale':[lam.real,lam.imag],'scale_modulus':abs(lam),'overlap_mass_ratio':nb/na,'relative_non_scaling_defect':non_scaling,'peak_over_sqrt_computed_mass':{'initial_20x6':cp['initial']['independent_target_max']/math.sqrt(cp['initial']['mass']),'coupled_peak_40x10':fine['reports']['coupled_peak']['target_max']/math.sqrt(fine['reports']['coupled_peak']['mass_quadrature_40_10']),'mass_retracted_40x10':fine['reports']['mass_retracted']['target_max']/math.sqrt(fine['reports']['mass_retracted']['mass_quadrature_40_10']),'hostile_40x10':rep['target_independent_max']/math.sqrt(rep['mass_40_10'])},'limits':'Different stated quadratures; no physical norm certificate, no global field scaling, no exact quotient endpoint. Both same-unit-plane responses have nonzero old traces.'}
    (P/'HOSTILE_COMPARISON.json').write_text(json.dumps(out,indent=2));print(json.dumps(out))
if __name__=='__main__':run()

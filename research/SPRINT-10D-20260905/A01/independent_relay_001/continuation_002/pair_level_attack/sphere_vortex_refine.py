"""Targeted float follow-up. A sampled winding is not a zero certificate."""
import cmath
import json
import math
from pathlib import Path
from sphere_vortex_scan import Sphere


def boundary_winding(sphere,s0,s1,m0,m1,subdivisions=100):
    vertices=[]
    for j in range(subdivisions): vertices.append((s0+(s1-s0)*j/subdivisions,m0))
    for j in range(subdivisions): vertices.append((s1,m0+(m1-m0)*j/subdivisions))
    for j in range(subdivisions): vertices.append((s1-(s1-s0)*j/subdivisions,m1))
    for j in range(subdivisions): vertices.append((s0,m1-(m1-m0)*j/subdivisions))
    values=[sphere.field(s,m) for s,m in vertices]
    increments=[cmath.phase(values[(j+1)%len(values)]/values[j]) for j in range(len(values))]
    return {'sampled_winding':math.fsum(increments)/(2*math.pi),'sampled_min_abs':min(map(abs,values)),
            'sampled_max_phase_increment':max(map(abs,increments)), 'boundary_samples':len(values)}


def main():
    result={'status':'FLOAT_DIAGNOSTIC_ONLY','coarse_candidate_refinement':boundary_winding(Sphere(30),89.25125,90,.9735,.99),'scans':[],'candidates':[]}
    print(json.dumps(result['coarse_candidate_refinement']),flush=True)
    for a in [20,30,50,100]:
        sphere=Sphere(a)
        nr,nt=180,600
        ss=[a+.03+(3*a-.03)*j/nr for j in range(nr+1)]
        # Resolve forward shadow in polar angle; omit the axis where a ring degenerates.
        mus=[math.cos(.001+(.7-.001)*j/nt) for j in range(nt+1)]
        grid=[]
        for s in ss:
            coeff=sphere.radial_coeff(s)
            grid.append([sphere.evaluate(s,mu,coeff) for mu in mus])
        cells=[]
        for ir in range(nr):
            for it in range(nt):
                vals=[grid[ir][it],grid[ir+1][it],grid[ir+1][it+1],grid[ir][it+1]]
                if min(map(abs,vals))<1e-12: continue
                wind=sum(cmath.phase(vals[(j+1)%4]/vals[j]) for j in range(4))/(2*math.pi)
                if abs(wind)>.5:
                    winding=boundary_winding(sphere,ss[ir],ss[ir+1],mus[it],mus[it+1],50)
                    root=sphere.newton((ss[ir]+ss[ir+1])/2,(mus[it]+mus[it+1])/2)
                    cells.append({'s_interval':[ss[ir],ss[ir+1]],'mu_interval':[mus[it],mus[it+1]],'refined_boundary':winding,'newton':root})
        result['scans'].append({'a':a,'nmax':sphere.nmax,'points':(nr+1)*(nt+1),'candidate_cells':len(cells)})
        if cells:result['candidates'].append({'a':a,'cells':cells})
        print(json.dumps(result['scans'][-1]),flush=True)
        Path(__file__).with_name('sphere_vortex_refine.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')


if __name__=='__main__':main()

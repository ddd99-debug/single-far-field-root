"""Finite whole-meridian exploration, NOT a physical/norm certificate.
No target harmonic coefficients are fitted: roots of one real field component
are enumerated, then their complementary component is retained explicitly.
"""
import math,cmath,json,time,sys
from pathlib import Path
from joint_response import Joint
P=Path(__file__).resolve().parent
def value_derivative(model,r,mu,resp):
    sn=math.sqrt(max(0,1-mu*mu));rho=r*sn;z=r*mu
    u=cmath.exp(1j*z);du=1j*mu*u
    for (a,b),c in zip(resp[0],resp[1]):
        v=dv=0j
        for cp in model.cos:
            R=math.sqrt(max(1e-30,rho*rho+a*a+(z-b)**2-2*rho*a*cp))
            e=cmath.exp(1j*R);v+=e/R
            dv+=e*(1j*R-1)/R**3*(r-a*sn*cp-b*mu)
        u+=c*v/model.nphi;du+=c*dv/model.nphi
    return u,du

def all_roots(row,phase):
    rot=cmath.exp(-1j*phase);res=[]
    for left,right in zip(row,row[1:]):
        r0,u0=left[0],complex(left[1],left[2]);r1,u1=right[0],complex(right[1],right[2])
        f0=(rot*u0).real;f1=(rot*u1).real
        if f0*f1<0:
            t=-f0/(f1-f0);r=r0+t*(r1-r0);u=(1-t)*u0+t*u1
            res.append({'r':r,'imag':(rot*u).imag,'bracket':[r0,r1]})
    return res

def choose_path(roots,oldr,maxjump=.65):
    if any(not rr for rr in roots):return None
    costs=[abs(z['imag'])**2+.01*(z['r']-oldr[0])**2 for z in roots[0]];parents=[]
    for j in range(1,len(roots)):
        nc=[];pa=[]
        for z in roots[j]:
            vals=[costs[i]+.15*(z['r']-w['r'])**2 if abs(z['r']-w['r'])<=maxjump else float('inf') for i,w in enumerate(roots[j-1])]
            idx=min(range(len(vals)),key=vals.__getitem__);pa.append(idx)
            nc.append(vals[idx]+abs(z['imag'])**2+.01*(z['r']-oldr[j])**2)
        parents.append(pa);costs=nc
    idx=min(range(len(costs)),key=costs.__getitem__)
    if not math.isfinite(costs[idx]):return None
    path=[idx]
    for pa in reversed(parents):idx=pa[idx];path.append(idx)
    path=path[::-1];out=[dict(roots[j][i]) for j,i in enumerate(path)]
    return {'cost':min(costs),'nodes':out,'imag_max':max(abs(v['imag']) for v in out),'imag_rms':math.sqrt(sum(v['imag']**2 for v in out)/len(out)),'max_radial_step':max(abs(a['r']-b['r']) for a,b in zip(out,out[1:]))}

def refine(model,x,resp,mus,phase,path):
    out=[]
    for j,(mu,node) in enumerate(zip(mus,path['nodes'])):
        ph=phase[j] if isinstance(phase,list) else phase;rot=cmath.exp(-1j*ph);lo,hi=node['bracket']
        ulo=model.value(lo*math.sqrt(max(0,1-mu*mu)),lo*mu,resp);fl=(rot*ulo).real
        r=node['r'];ok=False
        for it in range(22):
            u,du=value_derivative(model,r,mu,resp);f=(rot*u).real;df=(rot*du).real
            if abs(f)<2e-10:ok=True;break
            if fl*f<=0:hi=r
            else:lo=r;fl=f
            rn=r-f/df if abs(df)>1e-12 else (lo+hi)/2
            r=rn if lo<rn<hi else (lo+hi)/2
        a=model.radii(x,mu)[0]
        out.append({'mu':mu,'r':r,'phase':ph,'real':f,'imag':(rot*u).imag,'radial_real_derivative':df,'radial_complex_derivative':[du.real,du.imag],'inner_gap':r-a,'iterations':it+1,'converged':ok})
    return {'nodes':out,'all_numerical_converged':all(v['converged'] for v in out),'real_max':max(abs(v['real']) for v in out),'imag_max':max(abs(v['imag']) for v in out),'imag_rms':math.sqrt(sum(v['imag']**2 for v in out)/len(out)),'min_abs_radial_real_derivative':min(abs(v['radial_real_derivative']) for v in out),'min_inner_gap':min(v['inner_gap'] for v in out),'max_radial_step':max(abs(a['r']-b['r']) for a,b in zip(out,out[1:]))}

def run():
    start=time.time();x=json.loads((P/'seed.json').read_text())['x'];model=Joint(48,32,129,101,65,128,1e-17);resp=model.response(x)
    mus=[-1+2*j/64 for j in range(65)];nr=129;grid=[];oldr=[];phases=[]
    cmus=[-1+2*j/2048 for j in range(2049)];czmax=max(x[14]+model.cr(x,u)*u for u in cmus)
    for j,mu in enumerate(mus):
        a,b=model.radii(x,mu);lo=a+.35;hi=a+8
        if mu<0:hi=min(hi,(czmax+.6)/mu)
        if hi<=lo:raise ValueError('empty radial search segment')
        row=[]
        for q in range(nr):
            r=lo+(hi-lo)*q/(nr-1);u=model.value(r*math.sqrt(max(0,1-mu*mu)),r*mu,resp);row.append([r,u.real,u.imag])
        grid.append(row);oldr.append(b);_,du=value_derivative(model,b,mu,resp);phases.append(cmath.phase(du))
        if j%8==0:print(json.dumps({'grid_row':j,'elapsed':time.time()-start}),flush=True)
    raw={'status':'FINITE_GRID_ONLY','x':x,'config':model.config(),'mus':mus,'grid':grid,'old_target_radii':oldr,'normal_phases':phases,'common_zmax_sample':czmax,'source':resp[0],'coefficients':[[z.real,z.imag] for z in resp[1]],'old_fit_inner_max':max(map(abs,resp[2][:model.nfi])),'old_fit_common_max':max(map(abs,resp[2][model.nfi:])), 'elapsed_grid':time.time()-start}
    (P/'NODAL_GRID.json').write_text(json.dumps(raw,indent=2))
    tests=[]
    for j in range(36):
        ph=math.pi*j/36;rr=[all_roots(row,ph) for row in grid];path=choose_path(rr,oldr)
        tests.append({'phase':ph,'root_counts':[len(z) for z in rr],'missing_mu':[u for u,z in zip(mus,rr) if not z],'path':path})
    rr=[all_roots(row,ph) for row,ph in zip(grid,phases)];path=choose_path(rr,oldr)
    variable={'chart':'phase of radial derivative at old target; does not change physical field','root_counts':[len(z) for z in rr],'missing_mu':[u for u,z in zip(mus,rr) if not z],'path':path}
    found=[v for v in tests if v['path']];refined=[]
    for v in sorted(found,key=lambda v:v['path']['imag_rms'])[:3]:
        r=refine(model,x,resp,mus,v['phase'],v['path']);refined.append({'kind':'constant_phase','phase':v['phase'],'result':r});print(json.dumps({'refined_phase':v['phase'],**{k:w for k,w in r.items() if k!='nodes'}}),flush=True)
    if path:
        r=refine(model,x,resp,mus,phases,path);refined.append({'kind':'variable_phase','result':r});print(json.dumps({'variable_phase':{k:w for k,w in r.items() if k!='nodes'}}),flush=True)
    out={'status':'FINITE_DIAGNOSTIC_NOT_WHOLE_WALL','constant_phase_tests':tests,'variable_phase_test':variable,'refined':refined,'elapsed':time.time()-start,'config':model.config()}
    (P/'NODAL_TEST.json').write_text(json.dumps(out,indent=2));print(json.dumps({'constant_phase_paths':len(found),'variable_phase_path':path is not None,'elapsed':out['elapsed']}),flush=True)
if __name__=='__main__':run()

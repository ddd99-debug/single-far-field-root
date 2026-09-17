#!/usr/bin/env python3
"""Whole boundary certificate for a CURRENT material geometry derivative.
The outgoing approximation is not trusted. All coefficient, radial, and plane
tails are retained; old solver/root main functions are never called.
"""
from pathlib import Path
import importlib.util,argparse,json,math,hashlib,time
from exact_cheb_convolution import install
ap=argparse.ArgumentParser();ap.add_argument('--input',type=Path,required=True);ap.add_argument('--approx',type=Path,required=True);ap.add_argument('--out',type=Path,required=True);ap.add_argument('--J',type=int,default=20);args=ap.parse_args()
D=args.input;R=D/'dependencies/WEB-B01-R026';base=R/'v018_goal20_flux_bordered_step';args.out.mkdir(parents=True,exist_ok=False)
sp=importlib.util.spec_from_file_location('trace',R/'v016_goal20_full_dirichlet_correction/certify_full_trace.py');f=importlib.util.module_from_spec(sp);sp.loader.exec_module(f)
I,C,P,CP,S,ar=f.I,f.C,f.P,f.CP,f.S,f.ar;iv,ub,cm=f.iv,f.ub,f.cnorm
install(P,I,S,ar.ceildiv)
start=time.monotonic()
cand=json.loads((base/'inputs/candidate_M256_original.json').read_text());co=json.loads((base/'inputs/auxiliary_constants_certificate_original.json').read_text())['constants']
apx=json.loads(args.approx.read_text());bs=json.loads((D/'data/current_sources.json').read_text());aa=json.loads((D/'data/current_a_source.json').read_text())
paths={'candidate':base/'inputs/candidate_M256_original.json','constants':base/'inputs/auxiliary_constants_certificate_original.json','columns':base/'data/border_approximants.json','sources':D/'data/current_sources.json','source_a':D/'data/current_a_source.json'}
for key,p in paths.items():assert hashlib.sha256(p.read_bytes()).hexdigest()==apx['input_sha256'][key]
a,b=iv(co['a']),iv(co['b']);u=I(cand['unknowns'][64]);c=C(u,I('.1'));z=C(I(cand['unknowns'][65])/I('1e17'),I(cand['unknowns'][66])/I('1e17'))
weights=[C(*x)+c*C(*y)+z*C(*zz) for x,y,zz in zip(aa['source_a_corrections'],bs['source_b_corrections'],bs['source_p_corrections'])]
vv=[C(*x) for x in apx['outgoing_geometry_coefficients']];J=args.J;L=220;M=max(len(vv),len(weights),L+J+2)
pa=[ar.pol(n,a) for n in range(M)];legs=[f.legendre(n) for n in range(M)]
U=[CP() for _ in range(J+2)];V=[CP() for _ in range(J+1)]
for n in range(M):
 h1=C(-1/a,1) if n==0 else (pa[n-1]/pa[n])*(a/(2*n-1))-C((n+1)/a)
 rr=f.radial(n,a,C(1),h1,J+1)
 if n<len(weights):
  for j in range(J+2):
   val=weights[n]*rr[j];U[j]=U[j]+CP(legs[n].scale(val.r),legs[n].scale(val.i))
 if n<len(vv):
  for j in range(J+1):
   val=vv[n]*rr[j];V[j]=V[j]+CP(legs[n].scale(val.r),legs[n].scale(val.i))
 if n%128==0:print('RADIAL_MODE',n,'SECONDS',round(time.monotonic()-start,3),flush=True)
s0=-1/(a*a);r0=f.radial(0,a,C(),C(s0),J+1);r3=f.radial(3,a,C(),C(s0),J+1)
plane=f.plane_poly(a,L);mu=P([0,S]);pm=P.scalar(1)
for j in range(J+2):
 v3=c*r3[j];U[j]=U[j]+CP(P.scalar(r0[j].r)+legs[3].scale(v3.r),P.scalar(r0[j].i)+legs[3].scale(v3.i))+plane.mulreal(pm).scale(z*ar.ipow(j)/math.factorial(j));pm=pm*mu
Ur=[U[j+1].scale(j+1) for j in range(J+1)]
kap=sum((legs[n].scale(I(x)) for n,x in enumerate(cand['unknowns'][:64])),P())
xi=sum((legs[n].scale(I(x)) for n,x in enumerate(apx['direction_legendre_coefficients'])),P())
assert apx['direction_legendre_coefficients'][36]=='0'
print('COMPOSE',flush=True)
e=f.compose(V,kap)+f.compose(Ur,kap).mulreal(xi)
Deg=J*63+max(len(vv)-1,len(weights)-1+len(apx['direction_legendre_coefficients'])-1,L+J+1+len(apx['direction_legendre_coefficients'])-1)
disk=I('.01')
def maj(s,which):
 lo=a-disk;hi=a+disk;mo=(s+1/s)/2;ans=I(0);ws=vv if which=='V' else weights
 if which=='U':
  aux0=disk*ar.expi(disk)/(a*lo)
  y3r=(6*hi*hi+15+hi**3+15*hi)*ar.expi(disk)/(lo**4)
  j3r=hi**3/105*ar.expi(hi*hi/18)
  aux3=j3r*f.y3(a).ab()+y3r*f.regular(3,a).ab()
  ans=aux0+cm(c)*s**3*aux3+cm(z)*ar.expi(hi*mo)
 hn=ar.expi(hi+disk)
 for n,x in enumerate(ws):ans+=cm(x)*hn*(a/lo)**(n+1)*s**n
 return ub(ans)
def weighted_norm(poly,s):
 return ub(sum((I(abs(x),raw=True)*s**n for n,x in enumerate(poly.a)),I(0))+I(poly.e,raw=True)*s**Deg)
res={'scope':'CURRENT fixed non-spherical geometry: whole residual e=Vhat|Gamma+Uhat_r|Gamma*xi; xi finite amplitude-preserving approximation, not the full hybrid step','arithmetic':'512-bit outward dyadic plus exact integer convolution','input_sha256':{k:hashlib.sha256(p.read_bytes()).hexdigest() for k,p in paths.items()},'approximant_sha256':hashlib.sha256(args.approx.read_bytes()).hexdigest(),'direction_legendre_coefficients':apx['direction_legendre_coefficients'],'radial_order':J,'finite_degree_bound':Deg,'boundary_error_real':e.r.dump(),'boundary_error_imag':e.i.dump(),'bounds':{},'new_physical_zero':False,'independent_audit':'NOT_RUN','local_RH_action':'NONE'}
for label,sv in [('real','1'),('rotated','1.02')]:
 s=I(sv);kbound=ub(sum((I(x).ab()*s**n for n,x in enumerate(cand['unknowns'][:64])),I(0)));xb=ub(sum((I(x).ab()*s**n for n,x in enumerate(apx['direction_legendre_coefficients'])),I(0)));x=kbound/disk;assert x.hi<I(1).lo
 MV,MU=maj(s,'V'),maj(s,'U')
 tailV=MV*x**(J+1)/(1-x)
 tailUr=MU/disk*x**(J+1)*((J+2)-(J+1)*x)/(1-x)**2
 mo=(s+1/s)/2
 planeTail=cm(z)*mo*ar.expi(a*mo)*(a*mo)**(L+1)/math.factorial(L+1)*ar.expi(mo*kbound)*xb
 val=ub(weighted_norm(e.r,s)+weighted_norm(e.i,s)+tailV+tailUr*xb+planeTail)
 res['bounds'][label]={'rotation_radius':s.dump(),'direction_l1_bound':xb.dump(),'geometry_l1_bound':kbound.dump(),'V_radial_majorant':MV.dump(),'U_radial_majorant':MU.dump(),'V_complete_radial_tail':ub(tailV).dump(),'Ur_complete_radial_tail_times_direction':ub(tailUr*xb).dump(),'plane_complete_rotated_tail':ub(planeTail).dump(),'entire_inner_error_bound':val.dump()}
 print('WHOLE_CURRENT_GEOMETRY_LOAD',label,val.approx(),'RADIAL_TAIL',(tailV+tailUr*xb).approx(),flush=True)
(args.out/'geometry_trace_certificate.json').write_text(json.dumps(res,indent=2))
print('DONE_SECONDS',round(time.monotonic()-start,3),flush=True)

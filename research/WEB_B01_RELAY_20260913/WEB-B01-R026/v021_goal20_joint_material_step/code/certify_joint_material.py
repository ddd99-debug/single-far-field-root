#!/usr/bin/env python3
"""Complete joint material step: full geometry tail, all sources, quadratic defect.
Accepts only outward dyadic enclosures; approximation fields remain untrusted.
The result is a Taylor-remainder enclosure, never a claimed F=0 certificate.
"""
from pathlib import Path
import argparse,json,importlib.util,math,hashlib
from fractions import Fraction
from exact_cheb_convolution_original import install_weighted
ap=argparse.ArgumentParser();ap.add_argument('--r6',type=Path,required=True);ap.add_argument('--r7',type=Path,required=True);ap.add_argument('--step',type=Path,required=True);ap.add_argument('--fields',type=Path,required=True);ap.add_argument('--out',type=Path,required=True);ap.add_argument('--stage',choices=['arrays','evaluate','all'],default='all');args=ap.parse_args()
D,V=args.r6,args.r7;old=D/'dependencies/WEB-B01-R026/v018_goal20_flux_bordered_step';R=D/'dependencies/WEB-B01-R026'
def module(name,path):
 sp=importlib.util.spec_from_file_location(name,path);o=importlib.util.module_from_spec(sp);sp.loader.exec_module(o);return o
ar=module('arith',old/'inputs/interval_helpers_original.py');w=module('weights',R/'v017_goal20_paired_complex_correction/weighted_trace.py');w.setup(ar,'1.003');install_weighted(w)
I,C,P,CP,S=ar.I,ar.C,w.P,w.CP,ar.SCALE;iv=lambda x:I(int(x['lo_integer']),int(x['hi_integer']),raw=True);ub=lambda x:I(x).upper();cm=lambda c:ub(c.r.ab()+c.i.ab());Z=I(0)
s=I('1.003');rho=I('1.0033');H=I('9.92');outdisk=I('.0001');disk=I('.01');T=I(1024);L=14;cap=2400
step=json.loads(args.step.read_text());dat=json.loads(args.fields.read_text());cand=json.loads((old/'inputs/candidate_M256_original.json').read_text());co=json.loads((old/'inputs/auxiliary_constants_certificate_original.json').read_text())['constants'];src=json.loads((D/'data/current_sources.json').read_text());srca=json.loads((D/'data/current_a_source.json').read_text());fc=json.loads((D/'run1/source_fields/source_fields_certificate.json').read_text());ac=json.loads((D/'run1/source_a/source_a_certificate.json').read_text())
a,b,q,alpha=[iv(co[x]) for x in ['a','b','q','alpha']];u=I(cand['unknowns'][64]);c=C(u,I('.1'));z=C(I(cand['unknowns'][65])/I('1e17'),I(cand['unknowns'][66])/I('1e17'));du,dx,dy=[iv(x) for x in step['source_step_du_dx_dy']];dz=C(dx,dy);ks=[iv(x) for x in step['geometry_coefficient_intervals']];ktail=iv(step['geometry_entire_error_Xrho']);kap=list(map(I,cand['unknowns'][:64]));pi=I(Fraction(355,113));lam=1/(2*a)
M=len(dat['outgoing_first_geometry']);assert M==len(dat['outgoing_second_joint'])
pa=[ar.pol(n,a) for n in range(M)] if args.stage!='evaluate' else [];basis=[w.normalized_legendre(n) for n in range(M)];pp=[I(1)]
for n in range(M+1):pp.append(pp[-1]*s)
def cp_scale(p,z):return CP(p.r.scale(z.r)-p.i.scale(z.i),p.r.scale(z.i)+p.i.scale(z.r))
def cp_product(p,z):return CP(p.r*z.r-p.i*z.i,p.r*z.i+p.i*z.r)
def read_array(path):
 d=json.loads(path.read_text());return [CP(P(list(map(int,x['r']['a'])),int(x['r']['e'])),P(list(map(int,x['i']['a'])),int(x['i']['e']))) for x in d['arrays']]
def dump_array(arr):return [{'r':{'a':list(map(str,x.r.a)),'e':str(x.r.e)},'i':{'a':list(map(str,x.i.a)),'e':str(x.i.e)}} for x in arr]
args.out.mkdir(parents=True,exist_ok=True)
wc=[C(*x)+c*C(*y)+z*C(*zz) for x,y,zz in zip(srca['source_a_corrections'],src['source_b_corrections'],src['source_p_corrections'])];bc=[C(*x) for x in src['source_b_corrections']];pc=[C(*x) for x in src['source_p_corrections']];vg=[C(*x) for x in dat['outgoing_first_geometry']];v2=[C(*x) for x in dat['outgoing_second_joint']]
weights={'U':wc,'B':bc,'P':pc,'V':vg,'V2':v2}
identity={str(p.name):hashlib.sha256(p.read_bytes()).hexdigest() for p in [args.step,args.fields]}
if args.stage!='evaluate':
 arr={n:[CP() for _ in range(L+1)] for n in weights}
 for n in range(M):
  hp=C(-1/a,1) if n==0 else pa[n-1]/pa[n]*(a/(2*n-1))-C((n+1)/a)
  rr=w.radial(n,a,C(1),hp,L)
  for name,cs in weights.items():
   if n>=len(cs):continue
   for j in range(L+1):
    cc=cs[n]*rr[j]*pp[n];arr[name][j]=arr[name][j]+CP(basis[n].scale(cc.r),basis[n].scale(cc.i))
  if n%128==0:print('INNER_RADIAL_ARRAY',n,flush=True)
 r0=w.radial(0,a,C(),C(-1/(a*a)),L);r3=w.radial(3,a,C(),C(-1/(a*a)),L);p3=basis[3].scale(s**3)
 for j in range(L+1):
  arr['U'][j]=arr['U'][j]+CP(P.scalar(r0[j].r),P.scalar(r0[j].i))+CP(p3.scale((c*r3[j]).r),p3.scale((c*r3[j]).i));arr['B'][j]=arr['B'][j]+CP(p3.scale(r3[j].r),p3.scale(r3[j].i))
 msi=(s.lo+s.hi)//2;mu=P([0,msi],max(msi-s.lo,s.hi-msi));term=P.scalar(1);plane=CP();Lt=160
 for n in range(Lt+1):
  cc=ar.ipow(n)*a**n/math.factorial(n);plane=plane+CP(term.scale(cc.r),term.scale(cc.i));term=term*mu
 planeTail=ub(ar.expi(a*s)*(a*s)**(Lt+1)/math.factorial(Lt+1));plane=plane.add_error(planeTail)
 term=P.scalar(1)
 for j in range(L+1):
  pj=cp_scale(plane.mul(term),ar.ipow(j)/math.factorial(j));arr['P'][j]=arr['P'][j]+pj;arr['U'][j]=arr['U'][j]+cp_scale(pj,z);term=term*mu
 for name,xs in arr.items():(args.out/(name+'_inner_arrays.json')).write_text(json.dumps({'identity':identity,'weight':'1.003','arrays':dump_array(xs)},indent=2))
 if args.stage=='arrays':raise SystemExit(0)
else:
 arr={n:read_array(args.out/(n+'_inner_arrays.json')) for n in weights}
 for n in weights:
  d=json.loads((args.out/(n+'_inner_arrays.json')).read_text());assert d['identity']==identity and d['weight']=='1.003'
print('BEGIN_COMPOSITION_SETUP',flush=True)
kold=sum((basis[n].scale(kap[n]*pp[n]) for n in range(len(kap))),P());knew=sum((basis[n].scale(ks[n]*pp[n]) for n in range(len(ks))),P()).add_error(ktail/(1-s/rho))
def deriv(xs,m):return [cp_scale(xs[j],C(math.factorial(j)//math.factorial(j-m))) for j in range(m,len(xs))]
def maj_outgoing(cs):return ub(sum((cm(x)*ar.expi(a+2*disk)*(a/(a-disk))**(n+1)*s**n for n,x in enumerate(cs)),Z))
# Genuine Banach-algebra radial majorants, not a pointwise complex-angle bound.
lo=a-disk;hi=a+disk
aux0=disk*ar.expi(disk)/(a*lo)
y3a=(6*a*a+15+a**3+15*a)/(a**4)
y3r=(6*hi*hi+15+hi**3+15*hi)*ar.expi(disk)/(lo**4)
j3r=hi**3/105*ar.expi(hi*hi/18);j3a=a**3/105*ar.jnorm(3,a)
aux3=ub((j3r*y3a+y3r*j3a.ab())*s**3)
MB=ub(aux3+maj_outgoing(bc));MP=ub(ar.expi(hi*s)+maj_outgoing(pc))
MU=ub(aux0+cm(c)*aux3+cm(z)*ar.expi(hi*s)+maj_outgoing(wc))
MV=maj_outgoing(vg);MV2=maj_outgoing(v2);MA1=ub(MV+du.ab()*MB+cm(dz)*MP)

def tail(M,m,rr):
 x=rr/disk
 if m==0:return M*x**(L+1)/(1-x)
 if m==1:return M/disk*x**L*((L+1)-L*x)/(1-x)**2
 if m==2:return M/disk**2*x**(L-1)*(L*(L+1)/(1-x)+2*(L+1)*x/(1-x)**2+2*x*x/(1-x)**3)
 return M/disk**3*x**(L-2)*((L+1)*L*(L-1)/(1-x)+3*(L+1)*L*x/(1-x)**2+6*(L+1)*x*x/(1-x)**3+6*x**3/(1-x)**4)
def comp(name,m=0):return w.compose(deriv(arr[name],m),kold,cap).add_error(tail({'U':MU,'B':MB,'P':MP,'V':MV,'V2':MV2}[name],m,kold.norm()))
def cc(name,m=0):
 p=args.out/('composed_'+name+'_'+str(m)+'.json')
 if p.exists():
  da=json.loads(p.read_text());assert da['identity']==identity
  return CP(P(list(map(int,da['r']['a'])),int(da['r']['e'])),P(list(map(int,da['i']['a'])),int(da['i']['e'])))
 print('COMPOSING',name,m,flush=True);f=comp(name,m)
 da={'identity':identity,'r':{'a':list(map(str,f.r.a)),'e':str(f.r.e)},'i':{'a':list(map(str,f.i.a)),'e':str(f.i.e)}};p.write_text(json.dumps(da));print('COMPOSED',name,m,flush=True);return f
Ur=cc('U',1);Urr=cc('U',2);V0=cc('V');Vr=cc('V',1);Brr=cc('B',1);Prr=cc('P',1);V20=cc('V2')
print('BEGIN_FULL_E1_E2',flush=True)
e1=V0+Ur.mul(knew);rB=iv(fc['b_inc']['inner_rotated_full_trace_upper']);rP=iv(fc['plane']['inner_rotated_full_trace_upper']);rotation_to_algebra=(1+s/I('1.02'))/(1-s/I('1.02'));e1=e1.add_error(rotation_to_algebra*(du.ab()*rB+cm(dz)*rP))
A1r=Vr+cp_scale(Brr,C(du))+cp_scale(Prr,dz);e2=V20+A1r.mul(knew)+cp_scale(Urr.mul(knew*knew),C(I(Fraction(1,2))))
r00=ub(iv(ac['a_inc']['inner_rotated_full_trace_upper'])+cm(c)*rB+cm(z)*rP)
# Material domain for the ENTIRE k, not its polynomial center.
stepds=[iv(x) for x in step['rotation_bounds']['1.003']];baseds=[ub(sum((x.ab()*s**n*n**j for n,x in enumerate(kap)),Z)) for j in range(3)]
# Complete path is complex for estimates only.
def family(T):
 d0,d1,d2=[ub(x+T*y) for x,y in zip(baseds,stepds)];zl=2*d0/a+(d0/a)**2+(pi*d1/(2*a))**2;zd=2*d0/a+(d0/a)**2+(d1/a)**2;assert zl.hi<I('.01').lo and zd.hi<I('.01').lo
 dm=a*(1-zd).sqrt();dp=a*(1+zd).sqrt();area=(a+d0)*dp;el=zl/(1+(1-zl).sqrt());dd=a*zd/(1+(1-zd).sqrt());es=(pi*d1*d1/4+(a+d0)*pi*pi*(d2+d1)/8)/(dm*a*a*(1-zl))+dd/(2*a*dm);eta=ub(2*ar.expi(2*a*el)*area*(lam+es+es/(a*(1-zl).sqrt())));assert eta.hi<I(1).lo
 inv=ub(2/(1-eta));Rb=a+d0;Rp=(d1+d2)/(2*s);rlo=b-outdisk;ms=(s+1/s)/2;tt=H*Rb/(rlo*s);assert tt.hi<I(1).lo;cf=2/(1-1/s);N=192;terms=[]
 for n in range(N):
  hn=ar.expi(outdisk)*(cm(ar.pol(n,b))+outdisk*ar.expi(b+outdisk));jn=ar.expi(Rb*Rb/(2*(2*n+3)));aa=Rb*(n+Rb*Rb/(2*n+3))+lam*Rb*dp+n*ms*Rp;bb=Z if n==0 else I(2*n+1)/I(2*n-1)*s*n*Rp*(I(2*n-1)/I(2*n+1)).sqrt();terms.append(ub(hn*jn*cf/(rlo*(2*n+1))*I(2*n+1).sqrt()*tt**n*(aa+bb)))
 hn=ar.expi(outdisk)*(ar.expi(b*b/(N+1))+outdisk*ar.expi(b+outdisk));br=Rb/2+Rb**3/((2*N+1)*(2*N+3))+lam*Rb*dp/(2*N+1)+ms*Rp/2+s*Rp*N/(2*N-1);sq=tt**N*((2*N+1)/(1-tt)**2+2*tt/(1-tt)**3).sqrt();ta=ub(hn*ar.expi(Rb*Rb/(2*(2*N+3)))*cf/rlo*br*sq);ev=ub(sum(terms,Z)+ta)
 return {'parameter_radius':T.dump(),'family_d0_d1_d2':[x.dump() for x in (d0,d1,d2)],'distance_zeta':ub(zl).dump(),'normal_zeta':ub(zd).dump(),'boundary_contraction':eta.dump(),'boundary_inverse':inv.dump(),'mode_ratio':ub(tt).dump(),'mode_terms':[x.dump() for x in terms],'whole_mode_tail':ta.dump(),'complete_Dirichlet_map':ub(ev*inv).dump()}
print('BEGIN_FAMILY',flush=True)
fam=family(T);E=iv(fam['complete_Dirichlet_map']);fam1=family(I(1));E1=iv(fam1['complete_Dirichlet_map']);kb=knew.norm();x=(kold.norm()+kb)/disk;assert x.hi<I(1).lo
def field_derivative_bound(name,m,rr):
 MM={'U':MU,'B':MB,'P':MP,'V':MV,'V2':MV2}[name]
 return ub(sum((arr[name][j].norm()*(math.factorial(j)//math.factorial(j-m))*rr**(j-m) for j in range(m,L+1)),Z)+2*tail(MM,m,rr))
rr=kold.norm()+kb
bU3=field_derivative_bound('U',3,rr);bA12=ub(field_derivative_bound('V',2,rr)+du.ab()*field_derivative_bound('B',2,rr)+cm(dz)*field_derivative_bound('P',2,rr));bV21=field_derivative_bound('V2',1,rr)
r3=ub(bU3*kb**3/6+bA12*kb*kb/2+bV21*kb)
def external(cs):return ub(sum((cm(z)*ar.expi(outdisk)*(a/(b-outdisk))*(a*H/(b-outdisk))**n*(cm(ar.pol(n,b))+outdisk*ar.expi(b+outdisk)) for n,z in enumerate(cs)),Z))
print('BEGIN_EXTERNAL_SECOND',flush=True)
V2ext=external(v2);V1ext=external(vg);rem=ub(V2ext+E*r00/(T*T*(1-1/T))+E*e1.norm()/(T*(1-1/T))+E1*(e2.norm()+r3))
report={'arithmetic':'512-bit outward dyadic','scope':'ENTIRE rank-one step: material geometry and original sources jointly; Euler-field Taylor remainder only','identity':identity,'s':s.dump(),'H':H.dump(),'output_radial_disk':outdisk.dump(),'rho':rho.dump(),'positive_paired_inner_weight':(q*H).dump(),'joint_source_du_dx_dy':[du.dump(),dx.dump(),dy.dump()],'geometry_in_A_s':knew.dump(),'current_geometry_in_A_s':kold.dump(),'e1_real':e1.r.dump(),'e1_imag':e1.i.dump(),'e2_real':e2.r.dump(),'e2_imag':e2.i.dump(),'old_r0_bound':r00.dump(),'e1_bound':e1.norm().dump(),'e2_bound':e2.norm().dump(),'third_material_trace_remainder_r3':r3.dump(),'low_order_derivative_majorants_U3_A12_V21':[x.dump() for x in (bU3,bA12,bV21)],'radial_majorants':{k:x.dump() for k,x in {'U':MU,'B':MB,'P':MP,'Vfirst':MV,'Vsecond':MV2,'A1':MA1}.items()},'full_parameter_family':fam,'unit_parameter_family':fam1,'V2_external_bound':V2ext.dump(),'Vfirst_external_bound':V1ext.dump(),'complete_joint_Euler_Taylor_remainder':rem.dump(),'exact_identity':'U1-U0-Udot0 = V2 -(E1-E0-E0prime)r0 -(E1-E0)e1 -E1*(e2+r3(1))','outer_root_Taylor_remainder_certified':False,'all_c_fin_zero':False,'new_F_zero':False,'independent_audit':'NOT_RUN','local_RH_action':'NONE'}
(args.out/'joint_material_certificate.json').write_text(json.dumps(report,indent=2));print('JOINT_MATERIAL', 'ETA',iv(fam['boundary_contraction']).approx(),'PROPAGATION',E.approx(),'PROPAGATION_UNIT',E1.approx(),flush=True);print('LOAD_ERRORS',e1.norm().approx(),e2.norm().approx(),'THIRD',r3.approx(),flush=True);print('EULER_REMAINDER',rem.approx(),'V2',V2ext.approx(),'POSITIVE_INNER',(q*H).approx(),flush=True)

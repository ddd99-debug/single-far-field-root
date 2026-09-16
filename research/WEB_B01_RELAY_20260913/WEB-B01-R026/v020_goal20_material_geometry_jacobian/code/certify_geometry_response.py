#!/usr/bin/env python3
"""CURRENT complete reduced geometric column in the specified finite xi direction.
Uses the entire material correction, the exact current outer root and all modes.
Two distinct output bounds: analytic A_H, and a polynomial plus a C0 error.
"""
from pathlib import Path
import importlib.util,argparse,json,time,hashlib
ap=argparse.ArgumentParser();ap.add_argument('--input',type=Path,required=True);ap.add_argument('--approx',type=Path,required=True);ap.add_argument('--material',type=Path,required=True);ap.add_argument('--weight',choices=['1','9.95'],default='9.95');ap.add_argument('--out',type=Path,required=True);ap.add_argument('--phase',choices=['all','assemble','evaluate'],default='all');args=ap.parse_args()
D=args.input;R=D/'dependencies/WEB-B01-R026';base=R/'v018_goal20_flux_bordered_step/inputs'
sp=importlib.util.spec_from_file_location('cs',D/'code/certify_current_source_jacobian.py');cs=importlib.util.module_from_spec(sp);sp.loader.exec_module(cs)
cs.w.setup(cs.ar,args.weight);cs.H=cs.w.RHO
from exact_cheb_convolution import install_weighted
install_weighted(cs.w)
I,C,S,P,CP,H,ar=cs.I,cs.C,cs.S,cs.P,cs.CP,cs.H,cs.ar;iv,ub,cm=cs.iv,cs.ub,cs.cm
args.out.mkdir(parents=True,exist_ok=True);start=time.monotonic()
co=json.loads((base/'auxiliary_constants_certificate_original.json').read_text())['constants'];can=json.loads((base/'candidate_M256_original.json').read_text());apx=json.loads(args.approx.read_text());mat=json.loads(args.material.read_text())
a,b,al,be,q,s0=[iv(co[n]) for n in ('a','b','alpha','beta','q','s0')];uc=I('1.545345');u=I(can['unknowns'][64]);v=I('.1');disk=I('.01')
rawdir=D/('run1/jac_H' if args.weight!='1' else 'run1/jac_real');jc=json.loads((rawdir/'current_source_jacobian_certificate.json').read_text())
raw=json.loads((rawdir/'current_assembled.json').read_text());U=[CP(P(list(map(int,x['r']['a'])),int(x['r']['e'])),P(list(map(int,x['i']['a'])),int(x['i']['e']))) for x in raw['arrays']];MU=iv(raw['major'])
hr=jc['true_root_ball'];h=P(list(map(int,hr['midpoint_integers'])),int(hr['global_weighted_l1_error_integer']))
print('ASSEMBLING_TRUE_GEOMETRY_APPROXIMATION',args.weight,flush=True)
weights=[C(*x) for x in apx['outgoing_geometry_coefficients']]
cache=args.out/'geometry_outgoing_radial_arrays.json'
cache_identity={'approximant_sha256':hashlib.sha256(args.approx.read_bytes()).hexdigest(),'constants_sha256':hashlib.sha256((base/'auxiliary_constants_certificate_original.json').read_bytes()).hexdigest(),'weight':args.weight,'radial_order':6}
if args.phase=='evaluate':assert cache.exists(), 'assemble must first create the same-input radial cache'
if cache.exists():
 rawv=json.loads(cache.read_text());assert rawv['input_identity']==cache_identity;assert iv(rawv['H']).lo==H.lo and iv(rawv['H']).hi==H.hi
 V=[CP(P(list(map(int,x['r']['a'])),int(x['r']['e'])),P(list(map(int,x['i']['a'])),int(x['i']['e']))) for x in rawv['arrays']];MV=iv(rawv['major']);P3=cs.w.normalized_legendre(3).scale(H**3)
 print('RESTORED_SAME_INPUT_RADIAL_ARRAYS',flush=True)
else:
 V,MV,_,P3=cs.assemble(a,b,al,be,C(),C(),C(),weights,J=6,L=len(weights))
(args.out/'geometry_outgoing_radial_arrays.json').write_text(json.dumps({'input_identity':cache_identity,'H':H.dump(),'arrays':[{'r':{'a':list(map(str,x.r.a)),'e':str(x.r.e)},'i':{'a':list(map(str,x.i.a)),'e':str(x.i.e)}} for x in V],'major':MV.dump()},indent=2))
if args.phase=='assemble':
 print('ASSEMBLED_AND_SAVED_SAME_INPUT_CACHE',flush=True)
 raise SystemExit(0)
ur,_=cs.eval_series(U,h,MU,1);ur=ur.add_error(iv(jc['complete_base_radial_correction_upper']))
d=cs.clip((ur.r-ur.i.scale(u/v)).scale(1/al));di,dnu=cs.inverse1(d)
Hc=P.scalar(al*v)+P3.scale(be*v*(uc-u));factor=cs.clip(Hc.scale(1/(al*v))*di)
val,_=cs.eval_series(V,h,MV,0)
err=iv(mat['whole_geometry_Euler_field_error_A_H_radial_disk'])/(1-h.norm()/disk) if args.weight!='1' else iv(mat['whole_geometry_Euler_field_error_C0'])
trueval=val.add_error(ub(err))
dg=cs.clip(factor*cs.clip(ur.r*trueval.i-ur.i*trueval.r))
# Complete frozen reference geometry action, from the exact finite xi input.
xx=list(map(I,apx['direction_legendre_coefficients']));N=len(xx)+3;c=C(uc,v)
fa=CP()
for l in range(N):
 mul=sum((ar.M(l,j)*xx[j] for j in range(max(0,l-3),min(len(xx),l+4))),I(0))
 inp=(C(xx[l]) if l<len(xx) else C())+c*mul
 ep=(ar.pol(l,b)/ar.pol(l,a))*q*(q*H)**l
 if l==0:ep=C(q)
 if l==3:ep=C(-H**3/(b*b*be))
 vv=ep*inp*s0;basis=cs.w.normalized_legendre(l)
 fa=fa+CP(basis.scale(vv.r),basis.scale(vv.i))
gamR=P.scalar(al)+P3.scale(be*uc);gamI=P3.scale(be*v)
Kxi=cs.clip(gamR*fa.i-gamI*fa.r)
# Model shape column is -Kxi.
diff=cs.clip(dg+Kxi)
newr={'scope':'one actual amplitude-preserving finite direction xi; all three actual source columns remain those of v019','arithmetic':'512-bit outward dyadic','norm':'A_9.95 weighted Chebyshev l1' if args.weight!='1' else 'polynomial plus GLOBAL C0 error (not a Chebyshev-l1 regularity assertion)','H':H.dump(),'true_outer_root_ball':h.dump(),'radial_projection_error':dnu.dump(),'entire_Euler_field_approx_error':ub(err).dump(),'actual_geometry_phase_column':dg.dump(),'frozen_K_xi':Kxi.dump(),'actual_minus_frozen_geometry_column':diff.dump(),'actual_column_norm_upper':dg.norm().dump(),'frozen_column_norm_upper':Kxi.norm().dump(),'geometry_difference_norm_upper':diff.norm().dump(),'all_geometric_directions_certified':False,'full_current_DF_inverse_certified':False,'new_F_zero':False,'independent_audit':'NOT_RUN','local_RH_action':'NONE'}
if args.weight=='1':
 for key in ('actual_geometry_phase_column','frozen_K_xi','actual_minus_frozen_geometry_column'):
  p=newr[key];p['global_C0_error_integer']=p.pop('global_weighted_l1_error_integer');p['polynomial_plus_global_C0_upper']=p.pop('weighted_l1_upper');p['coefficient_convention']='2^512 times ordinary Chebyshev midpoint coefficients; error bounds the complete function on [-1,1]'
print('GEOMETRY_COLUMN_NORMS',args.weight,dg.norm().approx(),Kxi.norm().approx(),diff.norm().approx(),flush=True)
print('GEOMETRY_POLYNOMIAL_ERROR',I(dg.e,raw=True).approx(),I(diff.e,raw=True).approx(),flush=True)
(args.out/'geometry_response_certificate.json').write_text(json.dumps(newr,indent=2));print('DONE_SECONDS',round(time.monotonic()-start,3),flush=True)

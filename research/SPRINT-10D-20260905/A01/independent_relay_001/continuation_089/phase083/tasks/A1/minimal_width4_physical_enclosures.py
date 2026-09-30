"""Exact arithmetic binding of A1 reciprocal proof to A1/A2 whole-wall data."""
from pathlib import Path
import json,hashlib
OUT=Path(__file__).resolve().parent;A2=OUT.parent/'A2'
src=OUT/'minimal_width4_angular_arithmetic.py'
code=src.read_text().split("source=json.loads((out/'CERT_INPUTS.json')")[0]
code=code.replace('P=256','P=512')
exec(compile(code,str(src),'exec'),globals());out=OUT
def load(p):return json.loads(p.read_text())
def interval(d):
 bits=d['denominator_power_two'];assert bits<=P
 return I(int(d['lo_num'])<<(P-bits),int(d['hi_num'])<<(P-bits),True)
def upper(d):
 v=interval(d);return I(v.h,v.h,True)
trace0=load(A2/'TRACE_REFINED_P512_00.json');trace1=load(A2/'TRACE_LARGER_P512_01.json')
dsrc=load(OUT/'MINIMAL_WIDTH4_DERIVATIVE_SOURCE_CERTIFICATE.json');norms=load(OUT/'MINIMAL_WIDTH4_DIRECTIONAL_NORMS.json');an=load(OUT/'MINIMAL_WIDTH4_ENDPOINT_NORMS.json')
factor_point=8192*pi;factor_l2=factor_point*(4*pi).sqrt()
error0=I();error1=I();jerror=I();jpoint=I();rows=[]
for t0,t1,ds in zip(trace0['records'],trace1['records'],dsrc['records']):
 assert t0['side']==t1['side']==ds['side']
 b0=upper(t0['sup_value_upper']);b1=upper(t0['sup_dmu_upper']);d0=upper(ds['source_defect_sup_upper']);eta=upper(ds['eta_linf_upper'])
 B=d0+eta*(I.rat(45,29)*b1+7*b0)
 q0=upper(t0['whole_wall_L2_upper']);G0=upper(t0['whole_wall_gradient_L2_upper']);q1=upper(t1['whole_wall_L2_upper'])
 sqrtA=(512*pi).sqrt();srcL2=sqrtA*d0+eta*(9*G0+7*q0)
 e0=16*(4*pi).sqrt()*sqrtA*q0;e1=16*(4*pi).sqrt()*sqrtA*q1
 ej=16*(4*pi).sqrt()*sqrtA*srcL2;ep=16*sqrtA*srcL2
 error0=error0+e0;error1=error1+e1;jerror=jerror+ej;jpoint=jpoint+ep
 rows.append({'side':t0['side'],'B_source_over_sqrtA_upper':B.record(),'current_far_error_upper':e0.record(),'new_far_error_upper':e1.record(),'jacobian_far_error_upper':ej.record(),'jacobian_point_error_upper':ep.record()})
E0=I(error0.h,error0.h,True);E1=I(error1.h,error1.h,True);EJ=I(jerror.h,jerror.h,True);EP=I(jpoint.h,jpoint.h,True)
nr=interval(norms['Rnorm']);nj=interval(norms['Jnorm']);nc=interval(norms['Cnorm'])
before=nr.enlarge(E0);after=interval(an['records'][1]['trial_f_norm']).enlarge(E1)
linear=interval(norms['linear_residual_norm']).enlarge(E0+EJ)
nonlin=interval(norms['nonlinear_remainder_norm']).enlarge(E0+E1+EJ)
slope=interval(norms['slope_Re_RJ']).enlarge(E0*nj+EJ*nr+E0*EJ)
cr=interval(norms['C_R_pairing']).enlarge(E0*nc+(EJ/2)*nr+E0*(EJ/2))
record={'scope':'AUTHOR exact complete-PDE selected width-4 departure enclosures from PROOF.md §§3–4; independent review required','normalization':'f=4pi FF1 at normalized k1; norms and point errors divide by original k','side_errors':rows,'R_current':before.record(),'R_updated':after.record(),'strict_actual_decrease':after.h<before.l,'actual_ratio_upper':(after/before).record(),'Jnorm':nj.enlarge(EJ).record(),'Cnorm':nc.enlarge(EJ/2).record(),'linear_residual_norm':linear.record(),'finite_nonlinear_remainder_norm':nonlin.record(),'slope_Re_RJ':slope.record(),'strict_first_order_descent':slope.h<0,'C_R_pairing':cr.record(),'total_J_point_error':EP.record(),'total_C_point_error':(EP/2).record(),'J_forward_real':interval(norms['J_forward_real']).enlarge(EP).record(),'J_forward_imag':interval(norms['J_forward_imag']).enlarge(EP).record(),'C_forward_real':interval(norms['C_forward_real']).enlarge(EP/2).record(),'C_forward_imag':interval(norms['C_forward_imag']).enlarge(EP/2).record(),'uniform_remainder_K':'NOT_ESTABLISHED; finite selected full-step remainder only','input_hashes':{str(p.relative_to(OUT.parent)):hashlib.sha256(p.read_bytes()).hexdigest() for p in [A2/'TRACE_REFINED_P512_00.json',A2/'TRACE_LARGER_P512_01.json',OUT/'MINIMAL_WIDTH4_ENDPOINT_NORMS.json',OUT/'MINIMAL_WIDTH4_DIRECTIONAL_NORMS.json',OUT/'MINIMAL_WIDTH4_DERIVATIVE_SOURCE_CERTIFICATE.json']}}
(OUT/'MINIMAL_WIDTH4_PHYSICAL_ENCLOSURES.json').write_text(json.dumps(record,indent=2))
print(json.dumps({k:v for k,v in record.items() if k not in ['side_errors','input_hashes']},indent=2))

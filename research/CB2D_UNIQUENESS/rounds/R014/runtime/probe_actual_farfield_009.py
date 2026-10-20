"""Fixed actual a=1,b=4 TWO-ACTUAL-FIELD linear diagnostic, NOT an existence/certification search.
No package installation, model call, shared configuration or physical extra input.
"""
from pathlib import Path
import math,cmath,json,hashlib,datetime,time
from decimal import Decimal,localcontext
import numpy as np
ROOT=Path(__file__).resolve().parents[1]
DEST=ROOT/'results/coordinator_probe_009';DEST.mkdir(exist_ok=False)
clock=json.loads((ROOT/'runtime/RUN_CLOCK.json').read_text())
assert time.time()<clock['hard_end_epoch']-1800
START=datetime.datetime.now(datetime.timezone.utc).isoformat()
PI='3.141592653589793238462643383279502884197169399375105820974944592307816406'
GAMMA='0.577215664901532860606512090082402431042159335939923598805767234884867727'
MAXORDER=100
def bessel_table(z,precision):
 # Full convergent integer-order series, truncated at a deliberately excessive
 # 150 series terms. This is high-precision evaluation, not interval enclosure.
 with localcontext() as ctx:
  ctx.prec=precision
  x=Decimal(str(z))/2; pi=Decimal(PI);gamma=Decimal(GAMMA)
  harmonics=[Decimal(0)]
  for j in range(1,MAXORDER+152):harmonics.append(harmonics[-1]+Decimal(1)/j)
  js=[];ys=[]
  for n in range(MAXORDER+1):
   if time.time()>=clock['hard_end_epoch']:raise RuntimeError('Deadline reached')
   lead=x**n/Decimal(math.factorial(n));term=lead
   regular=term; digamma=term*(harmonics[0]+harmonics[n]-2*gamma)
   for j in range(1,151):
    term*=-(x*x)/(Decimal(j)*Decimal(n+j))
    regular+=term
    digamma+=term*(harmonics[j]+harmonics[n+j]-2*gamma)
   finite=sum((Decimal(math.factorial(n-j-1))/Decimal(math.factorial(j))*x**(2*j-n) for j in range(n)),Decimal(0))
   irregular=(2*x.ln()*regular-finite-digamma)/pi
   js.append(float(regular));ys.append(float(irregular))
  return np.array(js),np.array(ys)
def signed(arr,n):return arr[abs(n)]*((-1)**abs(n) if n<0 else 1)
def fields(precision):
 ja,ya=bessel_table(1,precision);jb,yb=bessel_table(4,precision)
 ha=ja+1j*ya;hb=jb+1j*yb
 def at(n):
  i=complex(0,1)**n; h_a=signed(ha,n);h_b=signed(hb,n)
  rho=h_b/h_a
  j_a=signed(ja,n);j_b=signed(jb,n)
  jpb=(signed(jb,n-1)-signed(jb,n+1))/2
  hpb=(signed(hb,n-1)-signed(hb,n+1))/2
  return {'q':-2j*i/(math.pi*h_a),
          't':i*(j_b-j_a*rho),
          'b':i*(jpb-j_a*rho*(hpb/h_b)),
          'qplus':-2j*i/(4*math.pi*h_b),
          'ff_multiplier':-4j*((-1j)**n)/h_b,
          'rho':rho}
 return {n:at(n) for n in range(-98,99)}
def system(data,N,M):
 ns=np.arange(-M,M+1)
 basis=[[(0,1.)]]
 for l in range(1,N+1):
  basis.append([(l,.5),(-l,.5)])
  basis.append([(l,-.5j),(-l,.5j)])
 cols=[]
 for kind in ['h','g']:
  for row in basis:
   cols.append(np.array([
    (-data[int(n)]['rho']*sum(c*data[int(n-l)]['q'] for l,c in row)
      if kind=='h' else sum(c*data[int(n-l)]['qplus'] for l,c in row))
    for n in ns]))
 mat=np.array(cols).T;rhs=-np.array([data[int(n)]['t'] for n in ns])
 return mat,rhs
def poly(coeff,theta,derivative=0):
 ret=np.zeros_like(theta)+ (coeff[0] if derivative==0 else 0)
 for l in range(1,(len(coeff)+1)//2):
  ret+=coeff[2*l-1]*l**derivative*np.cos(l*theta+derivative*math.pi/2)
  ret+=coeff[2*l]*l**derivative*np.sin(l*theta+derivative*math.pi/2)
 return ret
data50=fields(50);data70=fields(70)
diff=max(abs(data50[n][key]-data70[n][key]) for n in data50 for key in ['q','qplus','t','b','rho','ff_multiplier'])
rows=[]
for N in [4,8,12,16]:
 fits=[]
 for M in [48,72]:
  mat,rhs=system(data50,N,M); real=np.vstack([mat.real,mat.imag]);rr=np.r_[rhs.real,rhs.imag]
  x,_,rank,sv=np.linalg.lstsq(real,rr,rcond=1e-14)
  check,crhs=system(data70,N,80)
  residual=check@x-crhs
  theta=2*math.pi*np.arange(16384)/16384
  h=x[:2*N+1];g=x[2*N+1:]
  hv=poly(h,theta);gv=poly(g,theta)
  fits.append({
   'fit_output_max_mode':M,'check_output_max_mode':80,'check_angle_samples':16384,
   'rank_at_rcond_1e14':int(rank),'unknown_real_coefficients':len(x),
   'largest_singular_value':float(sv[0]),'smallest_singular_value':float(sv[-1]),
   'condition_from_untruncated_singular_values':float(sv[0]/sv[-1]),
   'fit_l2_trace_norm':float(math.sqrt(8*math.pi)*np.linalg.norm(mat@x-rhs)),
   'check_l2_trace_norm_finite_modes':float(math.sqrt(8*math.pi)*np.linalg.norm(residual)),
   'check_l2_full_farfield_finite_modes':float(math.sqrt(2*math.pi)*np.linalg.norm(np.array([data70[n]['ff_multiplier'] for n in range(-80,81)])*residual)),
   'check_tail_49_to_80_l2':float(math.sqrt(8*math.pi)*np.linalg.norm(residual[np.abs(np.arange(-80,81))>=49])),
   'h_min_sampled':float(hv.min()),'h_max_sampled':float(hv.max()),
   'g_min_sampled':float(gv.min()),'g_max_sampled':float(gv.max()),
   'inner_radius_min_after_unit_Euler_step_sampled':float((1+hv).min()),
   'outer_radius_min_after_unit_Euler_step_sampled':float((4+gv).min()),
   'radial_gap_min_after_unit_Euler_step_sampled':float((3+gv-hv).min()),
   'h_C2_coefficient_sum_upper_estimate':float(abs(h[0])+sum(l*l*(abs(h[2*l-1])+abs(h[2*l])) for l in range(1,N+1))),
   'g_C2_coefficient_sum_upper_estimate':float(abs(g[0])+sum(l*l*(abs(g[2*l-1])+abs(g[2*l])) for l in range(1,N+1))),
   'h_real_coefficients_1_cos_sin':h.tolist(),'g_real_coefficients_1_cos_sin':g.tolist(),
  })
 rows.append({'control_max_mode':N,'fits':fits,
              'coefficients_change_48_to_72':float(np.linalg.norm(
               np.array(fits[0]['h_real_coefficients_1_cos_sin']+fits[0]['g_real_coefficients_1_cos_sin'])-
               np.array(fits[1]['h_real_coefficients_1_cos_sin']+fits[1]['g_real_coefficients_1_cos_sin'])))})
result={'started_at_utc':START,'completed_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
 'activation_id':clock['activation_id'],'geometry':{'k':1,'d':[1,0],'amplitude':1,'inner_disk_radius':1,'outer_trial_radius':4},
 'basis':'Real constant/cos/sin whole-wall controls; BOTH original-plane actual q_minus,q_plus,T; all convolutions in the tested output range',
 'equation':'W_h + g q_plus = -T; W_n = -H_n(4)/H_n(1) (h q_minus)_n. This is the trace-equivalent exact far-field Newton equation, not moving-trace Newton.',
 'series':'150 terms of exact integer J/Y convergent series with Decimal 50 and 70 digits, cast to float64 for SVD; no interval certification',
 'coefficient_max_abs_change_50_to_70_digits_after_float_cast':float(diff),
 'fit_norm_note':'Least squares in full outer trace modes; exact zero is equivalent to far-field Newton, finite least squares minima need not agree with a far-field-weighted fit.',
 'initial_l2_trace_finite_modes':float(math.sqrt(8*math.pi)*np.linalg.norm([data70[n]['t'] for n in range(-80,81)])),
 'rows':rows,'new_near_root':False,'new_counterpair':False,
 'limitations':['Linear equation only; not a physical nonlinear update or parameter optimization.',
 'Every computed matrix includes two phases and paired real Fourier controls, but infinite control solvability is not inferred.',
 'Independent precision and output resolution checks are numerical diagnostics, not rigorous full-tail or rounding enclosures.',
 'No source, incident field, geometry class or original data was changed.',
 'No claim that a large finite least-squares step excludes other methods or geometries.'],
 'code_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
 'numpy_version':np.__version__}
(DEST/'ACTUAL_TWO_FIELD_LINEAR_PROBE.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'N':[(r['control_max_mode'],r['fits'][1]['check_l2_trace_norm_finite_modes'],r['fits'][1]['h_min_sampled'],r['fits'][1]['h_max_sampled'],r['fits'][1]['g_min_sampled'],r['fits'][1]['g_max_sampled']) for r in rows],'initial':result['initial_l2_trace_finite_modes'],'coefficient_precision_change':float(diff),'certified':False}))

"""One fixed full-source symbol diagnostic at a=2,b=6. Not a root search.
No model, network, package installation, or physical extra incident field.
"""
from pathlib import Path
import math,json,hashlib,datetime,time
from decimal import Decimal,localcontext
import numpy as np
ROOT=Path(__file__).resolve().parents[1]
DEST=ROOT/'results/coordinator_probe_010';DEST.mkdir(exist_ok=False)
clock=json.loads((ROOT/'runtime/RUN_CLOCK.json').read_text())
assert time.time()<clock['hard_end_epoch']-1800
started=datetime.datetime.now(datetime.timezone.utc).isoformat()
PI='3.141592653589793238462643383279502884197169399375105820974944592307816406'
# Same supplied decimal digits as the earlier coefficient diagnostic.
GAMMA='0.577215664901532860606512090082402431042159335939923598805767234884867727'
ORDER=100
def coefficients(radius,precision):
 with localcontext() as context:
  context.prec=precision
  x=Decimal(radius)/2; pi=Decimal(PI);gamma=Decimal(GAMMA)
  harmonic=[Decimal(0)]
  for j in range(1,ORDER+152):harmonic.append(harmonic[-1]+Decimal(1)/j)
  qs=[]
  for n in range(ORDER+1):
   if time.time()>=clock['hard_end_epoch']:raise RuntimeError('Deadline')
   term=x**n/Decimal(math.factorial(n));jv=term
   digamma=term*(harmonic[n]-2*gamma)
   for j in range(1,151):
    term*=-(x*x)/(Decimal(j)*Decimal(n+j));jv+=term
    digamma+=term*(harmonic[j]+harmonic[n+j]-2*gamma)
   finite=sum((Decimal(math.factorial(n-j-1))/Decimal(math.factorial(j))*x**(2*j-n) for j in range(n)),Decimal(0))
   yv=(2*x.ln()*jv-finite-digamma)/pi
   hn=complex(float(jv),float(yv))
   qs.append(-2j*(1j**n)/(math.pi*radius*hn))
 return np.array(qs)
def circle_sum(q,theta,shift=0,order=ORDER):
 out=np.zeros(theta.shape,dtype=complex)+q[0]
 derivative=np.zeros(theta.shape,dtype=complex)
 for n in range(1,order+1):
  z=n*(theta-1j*shift)
  out+=2*q[n]*np.cos(z)
  derivative-=2*n*q[n]*np.sin(z)
 return out,derivative
q2=coefficients(2,70);q6=coefficients(6,70)
q2lo=coefficients(2,50);q6lo=coefficients(6,50)
L=math.log(3)
samples=[]
for count in [4096,8192]:
 theta=2*math.pi*np.arange(count)/count
 qa,qa_d=circle_sum(q2,theta)
 qac,qac_d=circle_sum(np.conjugate(q2),theta)
 qb,qb_d=circle_sum(q6,theta,L)
 qbc,qbc_d=circle_sum(np.conjugate(q6),theta,L)
 symbol=(qbc*qa-qb*qac)/(2j)
 deriv=(qbc_d*qa+qbc*qa_d-qb_d*qac-qb*qac_d)/(2j)
 increments=np.angle(np.roll(symbol,-1)/symbol)
 # Coefficient l1 bound on the derivative of the finite evaluated symbol.
 n=np.arange(ORDER+1)
 norm_a=abs(q2[0])+2*np.sum(abs(q2[1:]))
 norm_ad=2*np.sum(n[1:]*abs(q2[1:]))
 norm_b=abs(q6[0])+2*np.sum(np.cosh(L*n[1:])*abs(q6[1:]))
 norm_bd=2*np.sum(n[1:]*np.cosh(L*n[1:])*abs(q6[1:]))
 deriv_bound=norm_bd*norm_a+norm_b*norm_ad
 samples.append({'angle_count':count,'min_sampled_modulus':float(min(abs(symbol))),
 'max_sampled_modulus':float(max(abs(symbol))),'min_modulus_angle':float(theta[np.argmin(abs(symbol))]),
 'winding_float':float(np.sum(increments)/(2*math.pi)),
 'max_angle_increment':float(max(abs(increments))),
 'sampled_max_derivative':float(max(abs(deriv))),
 'finite_coefficient_derivative_bound':float(deriv_bound),
 'finite_grid_to_circle_lower_estimate':float(min(abs(symbol))-deriv_bound*math.pi/count),
 'a_plus_at_0':[float(symbol[0].real),float(symbol[0].imag)],
 'a_plus_at_pi':[float(symbol[count//2].real),float(symbol[count//2].imag)]})
probe={'started_at_utc':started,'completed_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
 'activation_id':clock['activation_id'],'fixed_radii':[2,6],'fixed_original_incidence':'k=1,d=e1,amplitude1',
 'equation':'E(h q2)-g q6=T, real h,g; necessary no-division phase equation Im[conj(q6) E(h q2)]=Im[conj(q6) T]',
 'positive_symbol':'(q6_sharp(theta-i log3) q2(theta)-q6(theta-i log3) q2_sharp(theta))/(2i)',
 'sharp':'coefficientwise analytic extension of pointwise real-circle conjugation; q_n=q_-n for these actual disk data',
 'max_source_order':ORDER,'series_terms':150,'samples':samples,
 'coefficient_change_50_to_70_digits_after_cast':float(max(max(abs(q2-q2lo)),max(abs(q6-q6lo)))),
 'certified':False,'terminal_candidate':False,
 'limitations':['No interval rounding or infinite-source tail enclosure claimed.',
 'A measured symbol winding alone does not determine pairing of the actual rhs with a true cokernel.',
 'No outer q zero division, full real solve, nonlinear correction or physical second zero wall claimed.',
 'This is one actual fixed-trial principal-symbol diagnostic, not a geometry scan.'],
 'code_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
(DEST/'ACTUAL_SOURCE_SYMBOL.json').write_text(json.dumps(probe,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'samples':samples,'precision_change':probe['coefficient_change_50_to_70_digits_after_cast'],'certified':False}))

"""Exact finite premises for the proposed all-m homogeneous inversion theorem.

The unchanged original interval code is included alongside, imported without
executing its old main. This driver recomputes heads m=0,...,4 and the uniform
m=5 four-term bound for n=7,...,129. The analytic monotonicity and infinite-tail
argument are separate proof obligations. This is not an inverse-obstacle proof.
"""
from pathlib import Path
from datetime import datetime,timezone
from fractions import Fraction
import importlib.util,hashlib,json,sys
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parent
SOURCE=ROOT/'original_interval_source.py'
expected='91fa5744c9d1d424e0ee4d472bf404b7c7b9ee7a4184765fec15617d393fcc82'
source=SOURCE.read_bytes();assert hashlib.sha256(source).hexdigest()==expected
spec=importlib.util.spec_from_file_location('exact_arithmetic_original',SOURCE)
ar=importlib.util.module_from_spec(spec);spec.loader.exec_module(ar)
I,Z,Q=ar.I,ar.Z,ar.Q
start=datetime.now(timezone.utc).isoformat()
a,sa=ar.root_interval('4.4934094579090641753078809272803220822155838722900408028958239619269503')
b,sb=ar.root_interval('7.7252518369377071641950689330629866263781593046107911866493282167296450')
assert a.lo>4*Q and a.hi<Fraction(9,2)*Q and b.lo>Fraction(77,10)*Q and b.hi<8*Q
ja,ya,ha=ar.bessel(a,133);jb,yb,hb=ar.bessel(b,133)
q=[hb[j]/ha[j] for j in range(134)]
delta=[Z(0,I(2)*(yb[j]*ja[j]-jb[j]*ya[j])/(ja[j]*ja[j]+ya[j]*ya[j])) for j in range(134)]
ds=[q[j+2].conj()-q[j].conj() for j in range(132)]
for d in ds: _=Z(1)/d
def coefficients(m):
 k=[I(Fraction((j-m)*(j-m-1),2*(m+1)*(2*j+1))) for j in range(134)]
 return ([delta[j]*k[j]/ds[j] for j in range(132)],
         [-delta[j+2]*(k[j+2]+I(1))/ds[j] for j in range(132)])
def write(name,data):
 raw=(json.dumps(data,indent=2)+'\n').encode()
 with (ROOT/name).open('xb') as f:f.write(raw)
 return {'path':name,'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest()}
head_bounds=[];artifacts=[]
for m in range(5):
 p,t=coefficients(m);blocks=[];maximum=0
 for parity in (0,1):
  degrees=list(range(m+2+parity,130,2));piv=[];mult=[];upper=[]
  for i,n in enumerate(degrees):
   diagonal=Z(1)-t[n-2]+p[n]
   up=t[n] if i+1<len(degrees) else Z(0)
   multiplier=(-p[n-2])/piv[-1] if i else Z(0)
   pivot=diagonal-multiplier*upper[-1] if i else diagonal
   _=Z(1)/pivot
   piv.append(pivot);mult.append(multiplier);upper.append(up)
  ybound=[]
  for i,mul in enumerate(mult):ybound.append(I(1)+(mul.norm1()*ybound[-1] if i else I(0)))
  xbound=[I(0) for _ in degrees]
  for i in range(len(degrees)-1,-1,-1):
   nxt=upper[i].norm1()*xbound[i+1] if i+1<len(degrees) else I(0)
   xbound[i]=(Z(1)/piv[i]).norm1()*(ybound[i]+nxt)
  maximum=max(maximum,max(v.hi for v in xbound))
  blocks.append({'parity_relative_to_start':parity,'degrees':degrees,
                 'pivots':[v.out() for v in piv],'multipliers':[v.out() for v in mult],
                 'inverse_row_upper_numerators':[str(v.hi) for v in xbound]})
 assert maximum<13*Q,(m,maximum)
 item={'m':m,'finite_head_degrees':[m+2,129],'arithmetic_scale':str(Q),
       'computed_inverse_upper_numerator':str(maximum),'strict_bound':13,
       'meaning':'Each inverse row upper numerator divided by arithmetic_scale bounds the complex coefficient l1 operator row norm; it is not a value of an inverse entry.',
       'blocks':blocks}
 artifacts.append(write(f'HEAD_M{m}.json',item))
 head_bounds.append({'m':m,'computed_inverse_upper_numerator':str(maximum),'strict_bound':13})
p,t=coefficients(5);rows=[]
for n in range(7,130):
 vals=[p[n-2].norm1(),t[n-2].norm1(),p[n].norm1(),t[n].norm1()]
 upper=sum(vals,I(0)).hi
 assert upper*250<151*Q,(n,upper)
 rows.append({'n':n,'component_upper_numerators':[str(v.hi) for v in vals],'sum_upper_numerator':str(upper)})
maxrow=max(rows,key=lambda r:int(r['sum_upper_numerator']))
artifacts.append(write('M5_ALL_FINITE_ROWS.json',{'m':5,'arithmetic_scale':str(Q),'degrees':[7,129],
 'strict_bound_rational':'151/250','maximum_row':maxrow,'rows':rows,
 'meaning':'Four nonnegative upper bounds for p_(n-2),t_(n-2),p_n,t_n in complex coefficient l1 norm, not an enclosure of their exact norm values.'}))
E128=Fraction(2*8**257,ar.doublefact(255)*ar.doublefact(257))
assert 10**5*E128<Fraction(1,10**100)
assert 13*10**5*E128<1
assert 2**350>10**105
assert ar.doublefact(255)>=ar.factorial(128) and ar.doublefact(257)>=ar.factorial(128)
assert ar.factorial(128)>=2**642
assert E128<=Fraction(1,2**512)
assert SOURCE.read_bytes()==source
summary={'kind':'EXACT_INTEGER_FINITE_PREMISES_FOR_ALL_M_CANDIDATE','started_utc':start,
 'finished_utc':datetime.now(timezone.utc).isoformat(),'python':sys.version,
 'driver_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
 'arithmetic_source_sha256':expected,'arithmetic_scale':str(Q),
 'root_intervals':[a.out(),b.out()],'root_endpoint_function_intervals':[sa,sb],
 'all_d_0_through_131_certified_nonzero':True,'head_bounds':head_bounds,
 'm5_strict_uniform_finite_bound':'151/250','m5_maximum_row':maxrow,
 'tail_exact_rational':[str(E128.numerator),str(E128.denominator)],'tail_comparison':'E128<=2^-512; 1e5 E128<1e-100',
 'artifacts':artifacts,'source_unchanged':True,
 'scope':'Exact finite inequalities only. The all-m monotonicity, infinite analytic joining, Fourier kernel classification, differentiability and QTAIL implications require their complete separate proofs and fresh verification.'}
write('CERTIFICATE.json',summary)
print(json.dumps({'head_bounds':head_bounds,'m5_maximum_row':maxrow,
 'm5_strict_bound':'151/250','finite_pivots_checked':sum(128-m for m in range(5)),
 'm5_rows_checked':len(rows),'artifacts':artifacts},indent=2))

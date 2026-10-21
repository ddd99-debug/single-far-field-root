"""Exact-error mesh proof of Lambda24<16/5; no generic trig contract."""
from fractions import Fraction as F
from pathlib import Path
import numpy as np,json,hashlib
from certify_surface_002 import sincos,PI
O=Path(__file__).resolve().parent
n=24
# Integer phase reduction BEFORE multiplying by pi. This avoids arguments
# above64 without assuming a larger domain for the frozen Taylor routine.
j=np.arange(n,dtype=np.int64)
kk=np.arange(n,dtype=np.int64)
residues=((2*j[:,None]+1)*kk[None,:])%(4*n)
residues=np.where(residues>2*n,residues-4*n,residues)
c=sincos(residues*PI/(2*n))[1]
x=np.arange(65537,dtype=np.float64)/32768-1
T=np.empty((len(x),n));T[:,0]=1;T[:,1]=x
for k in range(2,n):T[:,k]=2*x*T[:,k-1]-T[:,k-2]
ll=(1+2*T[:,1:]@c[:,1:].T)/n
m=F(float(np.max(np.sum(abs(ll),axis=1))))
u=F(1,2**53);eta=F(1,2**1074)
errs=[F(0),F(0)]
for k in range(2,n):errs.append(2*errs[-1]+errs[-2]+10*u*(1+errs[-1]+errs[-2])+10*eta)
ec=F(1,2**39)
err=2*sum(errs[k]+ec+errs[k]*ec for k in range(1,n))+10000*(u+eta)
assert err<F(1,10000)
lip=2*sum(k*k for k in range(1,n));assert lip==8648
upper=m+F(1,10000)+F(lip,65536)
assert upper<F(16,5)
rec=dict(status='EXACT_ERROR_MESH_LEBESGUE_BOUND',n=n,mesh_nodes=65537,
         nearest_mesh_distance=[1,65536],derivative_l1_bound=lip,
         mesh_max_hex=float(m).hex(),arithmetic_error_hex=[hex(err.numerator),hex(err.denominator)],
         adopted_arithmetic_error=[1,10000],uniform_upper=[upper.numerator,upper.denominator],
         bound=[16,5],modular_phase_reduction='integer residue modulo96 before multiplication by frozen pi',
         assumptions='IEEE binary64 real products/additions/sqrt; arbitrary addition order; absolute underflow2^-1074 included',
         script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
         trig_script_sha256=hashlib.sha256((O/'certify_surface_002.py').read_bytes()).hexdigest())
(O/'LEBESGUE24_001.json').write_text(json.dumps(rec,indent=2),encoding='utf8')
print(json.dumps(dict(status=rec['status'],mesh_max=float(m),arithmetic_error=float(err),upper=float(upper))))

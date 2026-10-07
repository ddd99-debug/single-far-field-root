"""Standard-library diagnostics. Exact rational checks and floating samples are separate."""
from dataclasses import dataclass
from fractions import Fraction as F
from pathlib import Path
import cmath, json, math

@dataclass(frozen=True)
class C:
    r: F = F(0)
    i: F = F(0)
    @staticmethod
    def of(x):
        return x if isinstance(x, C) else C(F(x), F(0))
    def __add__(self, x):
        x=C.of(x); return C(self.r+x.r, self.i+x.i)
    __radd__=__add__
    def __neg__(self): return C(-self.r,-self.i)
    def __sub__(self,x): return self+-C.of(x)
    def __rsub__(self,x): return C.of(x)+-self
    def __mul__(self,x):
        x=C.of(x); return C(self.r*x.r-self.i*x.i,self.r*x.i+self.i*x.r)
    __rmul__=__mul__
    def __truediv__(self,x):
        x=C.of(x); s=x.r*x.r+x.i*x.i
        return C((self.r*x.r+self.i*x.i)/s,(self.i*x.r-self.r*x.i)/s)
    def __rtruediv__(self,x): return C.of(x)/self

@dataclass(frozen=True)
class D:
    z: C
    du: C=C()
    dv: C=C()
    @staticmethod
    def of(x): return x if isinstance(x,D) else D(C.of(x))
    def __add__(self,x):
        x=D.of(x); return D(self.z+x.z,self.du+x.du,self.dv+x.dv)
    __radd__=__add__
    def __neg__(self): return D(-self.z,-self.du,-self.dv)
    def __sub__(self,x): return self+-D.of(x)
    def __rsub__(self,x): return D.of(x)+-self
    def __mul__(self,x):
        x=D.of(x)
        return D(self.z*x.z,self.du*x.z+self.z*x.du,self.dv*x.z+self.z*x.dv)
    __rmul__=__mul__
    def inv(self): return D(1/self.z,-self.du/(self.z*self.z),-self.dv/(self.z*self.z))
    def __truediv__(self,x): return self*D.of(x).inv()
    def __rtruediv__(self,x): return D.of(x)*self.inv()
    def __pow__(self,n):
        if n<0: return self.inv()**(-n)
        out=D.of(1)
        for _ in range(n): out=out*self
        return out

ii=C(F(0),F(1))
a=F(1); uv=F(2); vv=F(1,3)
u=D(C(uv),C(F(1)),C()); v=D(C(vv),C(),C(F(1)))
R=u+v*ii
Z=-(u*v)/a-ii*a
A0=1/R
A1=(R*ii-1)*Z/(R**3)
A2=((-R**2-R*(3*ii)+3)*Z**2+(R*ii-1)*R**2)/(R**5)

def jacobian(A):
    gu=A.du/A.z; gv=A.dv/A.z
    Lu=gu.r; Lv=gv.r-1
    Pu=gu.i+1+vv/a; Pv=gv.i+uv/a
    return Lu*Pv-Lv*Pu

s=uv**2+vv**2
J0_closed=((a+vv-1)*s+2*vv**2+2*a*vv+a)/(a*s)
assert jacobian(A0)==J0_closed
samples={name:str(jacobian(A)) for name,A in [('monopole',A0),('axial_dipole',A1),('axial_quadrupole',A2),('mixed',A0+A1*C(F(2),F(1))-3*A2)]}
assert all(F(value)!=0 for value in samples.values())

# Exact series bounds for e and the elementary pi integral upper bound.
e_partial=sum((F(1,math.factorial(j)) for j in range(5)), F(0))
e_upper=e_partial+F(1,120)/(1-F(1,6))
assert F(8,3)<e_partial<e_upper<F(11,4)
alpha_sq_lower=4*(F(8,3)**2-F(3,8)**2)
assert alpha_sq_lower==F(4015,144)
assert alpha_sq_lower-11>16>13
pi_upper=4*(1-F(1,3)+F(1,5))
assert pi_upper==F(52,15)<F(27,7)

phase=[]
for j in range(2001):
    t=-1+2*j/2000
    r=math.sqrt(16*math.exp(-2*t)-t*t)
    theta=r*(1+t)-math.atan(t/r)
    phase.append((t,theta))
gamma=math.pi-4
alpha=math.sqrt(8*math.sinh(2))
h=8*math.sinh(2)-4*math.e
root=2*h/(math.sqrt((2*alpha+1)**2+4*h)+(2*alpha+1))
two_L=F(58,55); two_H=F(13,28)
two_bound=(two_L-two_H)/(two_L+two_H)
assert two_bound==F(909,2339)>F(1,3)
two_den=math.sinh(2)+math.sin(2*math.sqrt(3))/math.sqrt(3)
two_t=2*math.e/two_den
two_C=1j*two_t
cross=cmath.sqrt(F(69,4)-3j)
g=lambda z: cmath.exp(1j*z)/z
SN=g(1.5-1j)+g(cross)
SS=g(1.5+1j)+g(cross.conjugate())
two_poles=[abs(cmath.exp(1.5j)+two_C*SN),abs(cmath.exp(-1.5j)+two_C*SS)]
out={
 'status':'exact rational diagnostics passed; analytic claims rest on FULL_ARGUMENT_R1.md and TWO_SOURCE_FOLLOWTHROUGH.md',
 'exact':{
  'coordinates':{'a':str(a),'u':str(uv),'v':str(vv)},
  'monopole_jacobian_formula_agrees':True,
  'jacobians':samples,
  'e_upper_from_series':str(e_upper),
  'alpha_squared_lower':str(alpha_sq_lower),
  'optical_defect_lower':str(alpha_sq_lower-11),
  'pi_upper_from_integral':str(pi_upper),
  'phase_interval_lower':'27/7',
  'proved_boundary_residual_lower':'sqrt(2)',
  'proved_dimensionless_farfield_distance_lower_strict':'1',
  'two_source_north_lower':str(two_L),
  'two_source_south_upper':str(two_H),
  'two_source_strict_whole_wall_residual_lower':str(two_bound)
 },
 'floating_diagnostics_not_certificates':{
  'phase_min_sample':min(phase,key=lambda x:x[1]),
  'phase_max_sample':max(phase,key=lambda x:x[1]),
  'sampled_sup_residual_for_gamma_pi_minus_4':max(abs(1+complex(math.cos(gamma+t),math.sin(gamma+t))) for _,t in phase),
  'positive_optical_distance_root_approx':root,
  'sample_count':len(phase),
  'two_source_energy_matched_C':[two_C.real,two_C.imag],
  'two_source_S_N_modulus':abs(SN),
  'two_source_S_S_modulus':abs(SS),
  'two_source_north_south_pole_residuals':two_poles,
  'two_source_optical_theorem_floating_defect':2*math.e*two_t-two_t**2*two_den
 }
}
base=Path(__file__).resolve().parent
(base/'check_output.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
print(json.dumps(out,indent=2))

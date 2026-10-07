"""Exact auxiliary checks. No PDE discretization or numerical certificate."""
from fractions import Fraction as Q
import json

t=Q(1,3)
A0,A1=Q(2),Q(1)
b0,b1=Q(1),Q(3)
C0,C1=Q(1),Q(-2)
At=A0+t+t*t
bt=b0+3*t+5*t*t
Ct=C0-2*t+4*t*t
phi0=b0/A0
phi1=(b1-A1*phi0)/A0
DA,DC=At-A0,Ct-C0
RA,Rb,RC=At-A0-t*A1,bt-b0-t*b1,Ct-C0-t*C1
actual=Ct*bt/At-C0*phi0-t*(C1*phi0+C0*phi1)
identity=RC*phi0+t*DC*phi1+Ct/At*(Rb-RA*phi0-t*DA*phi1)
assert actual==identity

theta_upper=Q(13,5)
M=(1+theta_upper*(4*theta_upper+13))/2
assert M==Q(773,25)
assert 3121<56*56
assert Q(39*56,841)<theta_upper
assert M<31

result={
 "arithmetic":"fractions.Fraction, exact rational arithmetic",
 "scope":"Algebra checks only; no physical far-field simulation",
 "resolvent_remainder":{"t":str(t),"actual":str(actual),"identity":str(identity),"equal":actual==identity},
 "geometry_bound":{"theta_strict_upper":str(theta_upper),"M_strict_upper":str(M),"M_below_31":M<31},
 "printed_BMLL_definition_polynomial_test":{
   "f":"t1^2","quotient":"2*t1/t2",
   "limit_t2_equals_t1":"2","limit_t2_equals_2t1":"1",
   "joint_limit_exists":False},
 "printed_BMLL_definition_translation_test":{
   "F":"exp(i*alpha*(t1+t2))*F0",
   "normalized_limit_t2_equals_t1":"-4",
   "normalized_limit_t2_equals_2t1":"-9/2",
   "normalization":"divide by alpha^2 F0; alpha F0 nonzero"}
}
print(json.dumps(result,indent=2))


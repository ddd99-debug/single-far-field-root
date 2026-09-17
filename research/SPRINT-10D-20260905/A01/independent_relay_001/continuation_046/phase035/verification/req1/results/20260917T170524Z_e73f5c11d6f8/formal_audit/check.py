import sys
sys.dont_write_bytecode=True
from alg import *
trace,stages=run()
den=R([40,78,49,12,1]); fac=R([0,1])/(16*den)
expected={(1,0):fac*R([-168,-144,-24]),(1,1):3*fac,(2,0):4*fac}
assert set(trace)==set(expected)
for key in trace:assert not (trace[key]-expected[key])
factors=R([1,1])*R([2,1])*R([4,1])*R([5,1])
assert not (den-factors)
out={'status':'EXACT_RATIONAL_FUNCTION_IDENTITIES_VERIFIED','formal_variables':['n','K','M'],'all_n_not_interpolation':True,'trace':'n*K*(4*K+3*M-24*n^2-144*n-168)/(16*(n+1)*(n+2)*(n+4)*(n+5))','n_domain':'positive multiples of3','K_domain':'K>0','mode_M':'1-4*m^2, m integer','necessary_relation':'K=3*m^2+6*n^2+36*n+165/4','equivalence':'nonzero leading coefficient times trace is zero','coefficient_identities':{str(k):v.out() for k,v in sorted(trace.items())},'finite_stages':'increments1 through6, with arbitrary symbolic n; no discarded same-parity free coefficient before n+6'}
(p/'check.json').write_bytes(json.dumps(out,indent=2).encode());print(json.dumps(out,indent=2))


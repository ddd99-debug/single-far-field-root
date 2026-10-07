"""Freeze final carrying rational constants from completed exact integer output."""
import json,math,hashlib
from fractions import Fraction as F
from pathlib import Path
O=Path(__file__).resolve().parent
c=json.loads((O/'ADJOINT_CERTIFICATE.json').read_text())
S=1<<c['bits']
lo=lambda r:F(int(r['lo_num']),1<<r['denominator_power_two'])
hi=lambda r:F(int(r['hi_num']),1<<r['denominator_power_two'])
A=lo(c['actual_pairing']);N=hi(c['w_norm'])
B=sum((hi(r['trial_density_L1'])+hi(r['density_product_error']) for r in c['records']),F(0))
B_lo=max(F(0),sum((lo(r['trial_density_L1'])-hi(r['density_product_error']) for r in c['records']),F(0)))
assert B==hi(c['density_L1_sum'])
assert A>190 and 0<N<F(1001,1000),(A,N)
B_round=10*(B.numerator//(10*B.denominator)+1)
assert 0<B_round<=300,B_round
out={'status':'EXACT_RATIONAL_CONSTANTS_FROZEN_PENDING_INDEPENDENT_ACCEPTANCE','actual_pairing_lower':str(A),'actual_w_norm_upper':str(N),'actual_density_L1_lower':str(B_lo),'actual_density_L1_upper':str(B),'simple_constants':{'A':190,'B':B_round,'N':'1001/1000'},'normal_budget_exact_cancellation_strict_lower':str(F(190,B_round)),'budget_lower_expressions':[{'H':str(H),'strict_lower':str((190-B_round*H)*F(1000,1001)),'display':float((190-B_round*H)*F(1000,1001))} for H in [F(1,20),F(1,10),F(1,4),F(1,2),F(1)] if 190-B_round*H>0],'binding':{p:hashlib.sha256((O/p).read_bytes()).hexdigest() for p in ['ADJOINT_PROBE.json','ADJOINT_CERTIFICATE.json','adjoint_certificate.py','interval_primitives.py','TAIL_INEQUALITIES.json','DECIMAL_BINDING.json']},'semantics':'Only designated one-sided upper/lower endpoints carry. The normal-budget lower expressions are lower bounds, not two-sided residual enclosures.'}
(O/'FINAL_BOUNDS.json').write_text(json.dumps(out,indent=2))
statement=f'''# C089 A3 exact selected statement

Scope: one actual nonspherical physical pair; all real smooth complete-wall linear controls. AUTHOR_RESEARCH pending independent acceptance. This is not either alternative of the original unrestricted problem.

Fix the ORIGINAL k>0,d and coefficient-one p=exp(ik x.d). Choose Oe3=d and y=k O^T x. Let D+ and D- be the two radial solids with normalized centers ±2e3 and degree8 Bernstein radii given EXACTLY in PROOF.md §1 and ADJOINT_PROBE.json. They are bounded smooth distinct obstacles with connected exteriors; their complete walls and both physical solutions are retained.

Use s(rtheta)=exp(ikr)f(theta)/(4pi r)+O(r^-2), R=f+−f-, and q_j=partial_nu(p+s_j) on each entire physical wall. For EVERY pair of real C-infinity normal velocities h+,h- on these complete walls, without zonal, bandwidth, Bernstein or finite-parameter restrictions, let J h=F+(−h+q+)−F-(−h-q-), using each full exterior Dirichlet-to-far-field map. Set H=max_j||h_j||_infinity in physical length units.

Then, whenever 190/k−{B_round}H≥0,

    ||R+Jh||_L2(S2) > (1000/1001)(190/k−{B_round}H).

In particular exact complete-data linear cancellation Jh=−R requires

    H > {F(190,B_round)}/k.

At H≤1/(2k), the full L2 residual is strictly larger than {F(1000,1001)*(190-F(B_round,2))}/k.

The proof uses the explicit nonzero global degree24 observation polynomial w whose exact rational coefficients are in ADJOINT_PROBE.json. It establishes Re<R,w>>190/k, ||w||_2<1001/1000, and the sum of the L1 norms of the COMPLETE real physical adjoint wall densities <{B_round}. No finite input-control matrix or sampled boundary residual is a premise.

This statement neither prohibits smaller inexact corrections nor supplies a nonlinear remainder bound, an iteration, a same-data pair or original-class uniqueness. It does not assert that the full normal budget is feasible inside the finite discovery box. It concerns the actual Euler derivative at this fixed non-diagonal pair. Approximate, higher-order, non-Lipschitz and isolated-root possibilities remain open.
'''
(O/'STATEMENT.md').write_text(statement,encoding='utf-8')
print(json.dumps(out,indent=2))

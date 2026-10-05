# Complete off-zero update and budget

AUTHOR_RESEARCH; no new instantiated iteration. Same U002 and original t. The synthesis adopts the FULL transport-inclusive derivative in JOINT_ZERO_CONTROL_OPERATOR.md/A007. This choice is important for the exact remainder.

## Exact source and response split

At fixed t, phase-normalize the actual incident:
J=(1-t)(m+zeta h)+t e^-i chi p+zeta sum c_j r_j.
For dc=-c, the actual new control is zero. With real du,dchi,
Rsrc=J1-J0-DJ0
=t e^-i chi0(e^-i dchi-1+i dchi)p-du sum c0,j r_j.
This is an exact finite difference. In particular there is no pure-u source curvature in this raw trace coordinate. The diagnostic F/zeta has different derivatives; its mixed costs cannot be substituted indiscriminately.

Write M_i for the COMPLETE actual inner-soft response and B evaluation on the old/new geometry. With the full conformal derivative D_G,
Rgeo=(M1-M0-D_G M0[dG])J0.
Then exactly
F1-F0-D_G F0[dG]-D_(lambda,c)F0[dlambda,dc]
=Rgeo+(M1-M0)(J1-J0)+M0 Rsrc.

If the FULL A007 solve leaves zeta_old c_*, the right side is the entire update remainder. Do NOT add T_B.grad F again: it was included in D_G and the solve. For the DISTINCT normal/source-only solve used in C005(R3), that transport term is not solved and must be added once. Both schemes and the earlier draft remain preserved. A conservative upper bound may retain an extra positive transport budget, but it is not an extra term in the full-scheme identity.

## Actual conditional analytic costs

C005 derives an explicit remainder majorant from the complete response differences for h,p,r1,r2 and a complex geometry Taylor bound. If a separately proved complete joint solve gives
||dPhi||_(12,H-3delta)<=K_G delta^-15 e,
|dQ|<=K_Q e, |dlambda|<=K_lambda e/t,
and the critical response/complex domain/flux inputs in C005(R4)-(R6),(R9) are all paid, then
e_new<=C delta^-40 e^2/t.
For the full derivative scheme the exact transport term is absent from the remainder; keeping its nonnegative estimate only enlarges C. Every input remains uninstantiated on full U002. Neither a coefficient inverse nor an ordinary real forward bound proves these hypotheses.

For fixed t put E_n=e_n/t, delta_n=Delta 2^(-n-1), b_n=2^40 C delta_n^-40 E_n. The displayed recurrence implies b_(n+1)<=b_n^2. Thus b0<=theta<1 gives the actual conditional sums
sum ||dPhi_n|| <= K_G t(Delta/2)^25 theta/[2^40 C(1-2^-25)],
sum |dlambda_n| <= K_lambda(Delta/2)^40 theta/[2^40 C(1-2^-40)].
The initial smallness is e0<=t theta Delta^40/(2^80 C), in addition to all real and complex domain margins. An O(e^2/t) cost can be summable at fixed positive t; it is not an unreachability theorem.

## Weighted physical constant and the single center

After the actual re-solve the correct scalar is
beta_test=integral_Bnew Im(conjugate(zeta_old)b_new)dS.
The physical flux identity gives
|c_*|<=||b_new||_L1 ||Remainder||_C0/|beta_test|.
The actual area, changed normal, source phase and old constant direction must all be retained. C001 supplies explicit real forward/flux constants, but C004 shows its absolute variation estimate cannot pass the strict half-beta test on the full stated t interval. This failure concerns that sufficient majorant, not the sign or nonvanishing of actual beta.

Center once by the actual inner volume moment, retaining its quotient derivatives and tangential/phase transforms. No independent center load is added. Real source/field cost may still be O(e/t), even if geometry O(e) could be proved.

## Cumulative geometry and analytic ledger

Already spent: Hinf to Hg=Hinf-eta, then to Hc=Hinf-4eta. Further retained width would be Hinf-4eta-8 sum delta_n, with sigma=H-D(Q)>sigma_* throughout. The normal reconstruction still costs delta^-15 and the nonlinear estimate delta^-40. Bounds only on H-3delta do not prove return to the stronger fixed Hg candidate norm; a legitimate state scale must be supplied.

Subtract both wall displacements from the actual gap. Preserve full C2 normal-tube/injectivity/reach bounds, embedding and both poles, support, both Laurent means and modulus, material volumes, source-center clearance, and distinctness. Parameter integrability does not imply these conditions. At t=1 all auxiliary illumination must vanish; the loss of parameter columns there is a coordinate issue, not a nonexistence proof. Current U ends at t1<1 and no new endpoint is attained.

First open arrow: the actual constrained source/geometry data must pay the FULL signed joint solve and its compatible analytic domain, before any of these conditional nonlinear sums yields a new protected state.

## Final exact-scheme binding

The returned C/SCHEME_QUALIFICATION_007.md is the final conditional majorant. Its S6 gives C_raw,full and C_full with NO C_T term for the adopted full derivative. The older positive transport budget is not needed in that exact scheme. C/RAW_TRACE_REMAINDER_005.md retains original SHA256 d32076cd1e8d4bd13c88063dd1975b14f722cc9627b7dc6dd0b27922f237dd1c. Nothing here promotes these unpaid conditional inputs to an actual new iteration.

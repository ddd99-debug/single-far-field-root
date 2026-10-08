# C003 — response to M002: two full-source density steps established

This append records the actual steering received after C002: M authorized reading A/INTERFACE_001 and lead/M001_COMPLETE_RADIAL_PHASE_SCREEN plus M002_FOCAL_TYPE_HYPOTHESIS_TO_TEST. All three were then read FULL. No other current peer work read. M002 is treated as an unproved hypothesis, not a theorem. C002 was already written independently before this exposure.

The exact C002 proof establishes the requested A_j focal density for the SAME g=conj(F1-F2), with exact type2/order1 rather than only a one-eigenfunction surrogate. With C002 notation,

  A_j(z)=int_-1^1 exp(if z v)b_j(v)dv,
  (b_j)_n=16pi^2 f conj(d_1n-d_2n)/(P_j H_jn).

A second exact step is the outgoing correction E_j=Q_j^*-Q_j,-. Since Q_jn=2 epsilon_n s_n/(P_j H_jn), I_n=(-i s_n/f)(H_n-epsilon_n conj H_n), and B_n kappa_n=-epsilon_n, its inverse finite-Fourier coefficient is

  (e_j)_n= -2if d_jn/(P_j conj(H_jn)),
  E_j(z)=int_-1^1 exp(if z v)e_j(v)dv.

Both coefficient sequences have arbitrary-exponential decay by the already read T025 bounds and |kappa_n|<=2. Neither density is zero: the actual residual has nonzero nth coefficient for EVERY n>=6, and d_jn!=0 for sufficiently large n because the regular radial solution is positive on [1,a_j]. Thus b_j and e_j have exact focal support, not arbitrary chosen loads. The correction has the same type2 as the actual adjoint; a smaller ORDER gap does not reappear.

The normal itself has inverse coefficients

  (Q_j)_n/kappa_n = -2 s_n B_n/[P_j H_jn].

It remains essential to prove real-axis growth before calling Q_j a real compact-support Fourier transform. A later file will give a direct obstruction to representing Q_j by a distribution supported on the focal interval and distinguish that obstruction from a proof of larger compact support. Common-zero elimination must stay undivided; no q or A zero is deleted.

These results concern nonzero residual at the exact pair. At R=0, A=0 and every proposed residual-gradient condition is automatic; this chain cannot settle global uniqueness.

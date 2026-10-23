# N50 self-audit

AUTHOR SELF-AUDIT ONLY. No independent or native correctness verdict.

## What was checked

- The source remains the original coefficient-one plane at fixed k,d.
  Mathematical test planes appear only in the complete FF4 kernel.
- The full L uses E_D(q_D f_D)-E_B(q_B f_B) and the signed, balanced
  compensated phase column. No Q from U_D substitutes for q_B.
- All complete wall, observation-annulus and angular contributions
  are kept. Spherical approximations only establish membership in X;
  coordinate Fourier estimates only prove the dual inequality.
  Neither truncates the physical data.
- The profile radius rho is fixed before approximation. The direct
  square test is used only when rho<=tau. The Fourier estimate covers
  every prescribed rho>0 and records its exponent penalty.
- The exact profile constraint is integral mu rhat=0. Both the
  square test and each Fourier test preserve it exactly.
- The adjoint construction factors the FULL X functional through
  the sphere48/k and keeps the incoming jump. It propagates only
  INSIDE that source sphere. The field paired with the target is
  evaluated at47/k, in its already paid46–54/k domain.
- The full physical inverse K_D and original-plane field norm enter
  the starting bound. No complement inverse replaces them.
- Only the auxiliary small correction ball is chosen coercive.
  The physical shell/cavity may be resonant and every mode survives.
- The scalar projection is rebuilt inside P from accepted A36.
  Its O(e²) error remains in the original residual ledger.
- The exact flux sign in P27 is plus4c ell_D; ell_D(R)=+radiation.
  Cancellation uses compatibility, not a small or zero c.
- Gevrey-ball compactness gives ONE smooth selected control.
  The ordinary local Gevrey composition uses the scalar amplitude
  factor and summed two-coordinate norm correctly: pair
  (2B_f,D_comp) yields at most8B_f at radius1/(2D_comp).
  No component maximum is confused with a component sum.
- The full-wall space remains available. A local witness for one
  approximation is not a fixed-housing exact-endpoint scheme.
- Z=0 and e=0 are handled without ratios, logs or normalization.
  A zero phase component omits the carrier entirely.
- No old AUTHOR theorem is adopted as a predecessor. No favorable
  h-uniform estimate is claimed. Complete new sibling statements
  are advice/interface material only.

## Stress tests

1. The wider-radius self-test would be false without the Fourier
   repair. Fix 0<tau<rho and choose
   s tau^(1/s)<c<s rho^(1/s). On a coordinate interval put
     b_N(w)=exp(-c N^(1/s))cos(N w_1).
   Its summed norm at tau is at most
     exp((s tau^(1/s)-c)N^(1/s))<=1.
   At radius rho the term m=floor((rho N)^(1/s)) has logarithm
     (s rho^(1/s)-c)N^(1/s)+O(log N),
   by log(m!)=m log m-m+O(log m), which follows from integral
   bounds for log. Thus that norm diverges. Multiplying by the
   fixed lower-order Gevrey cutoff from P§2 keeps the tau norm
   bounded; on its plateau the same lower derivative bound holds.
   This refutes a free rho>tau norm conversion. It does not refute
   P§4, which explicitly pays that conversion by its exponent.

2. A fixed-state bound C_* e L_R^(nu+1) is not a uniform near-linear
   law along newly selected seeds. Even abstract positive sequences
   e_m=exp(-m), L_m=1, C_m=exp(m²) make this upper certificate grow.
   This is a logical anti-inference, not a physical CB lower bound
   or a proof that the actual selected control is expensive.

3. The original near-ball endpoint exclusions do not conflict with
   the statement. N50 supplies neither a geometry-small full response
   nor an invariant sequence and exact endpoint. No exact matching
   pair is inferred from the local linear price.

## Remaining material risks and limits

The proof is new and unverified. The important review points are:
the full-X-to-surface adjoint factorization, the R18 kernel constants
in the stated summed norms, the exact balanced Fourier coefficients,
the four-dimensional radius/chain ledger, the Green flux sign, and
the closed image argument for the supported fixed-radius ball.

The theorem does not estimate its constants for a particular finite
design, compare them to the same design's physical reserves, or
implement the half-step. It does not prove first reentry or an
iteration with positive limiting widths. Those are substantive
remaining obligations, not implicit premises.

No fact_submit, Goal mutation, worker/helper launch, mathematical
computation, external publication, shared-parameter edit, or protected
draft modification was performed. N49 S/P checksums remain unchanged.


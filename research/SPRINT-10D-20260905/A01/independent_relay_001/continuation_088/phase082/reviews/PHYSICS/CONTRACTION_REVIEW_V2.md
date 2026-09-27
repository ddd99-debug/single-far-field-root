# Independent PHYSICS review of E_V2

**CHECKPOINT**

Bound complete input: `tasks/R1/ACTUAL_ONE_STEP_CONTRACTION_PROOF_V2.md`, SHA256 `6389487ffdfca2551a904e10e81d0d64083a0a88c4cd69c1f76186e116be42c3`. The exact dependency D_V2 is SHA256 `39ac33a6b4ca4ae8b407d7ccf260a464db2d6711564cbf0871e5913b8a593cff`. Both copies are preserved under RATE_FROZEN_INPUT. This E review was performed independently after reading its whole proof; it is not inherited from the D review.

The main finite-step theorem passes the physical audit. It constructs explicit real finite-harmonic graph displacements for the common full incidence I_epsilon, controls their true fixed C^(m,alpha) norm, and bounds the complete nonlinear far-field residual of the actual deformed obstacles. No finite angular incidence, arbitrary complex loading, exact root or numerical residual is substituted.

## Exact correction and all retained degrees

The chosen common outgoing coefficient t_l=-i exp(-iA)Im C_l makes exp(iA)(alpha_l j_l+t_l H_l)=Re C_l j_l+Im C_l y_l real. Dividing its negative by the phase-normalized actual q_j gives precisely the two graph directions in (2.1). The altered degree-zero coefficient 1-M correctly includes the subtraction of the radial incident seed. This construction works at every low resonant degree without inversion: it selects the zero free resonance parameter, retaining the full available eigenspace. Reference sphere exterior uniqueness identifies the prescribed derivative with the actual physical derivative for the real graph direction.

Above N the graph direction is zero, but the actual full plane derivative is present. Each outgoing coefficient is -(2l+1)i^l j_l(kr_j)/H_l(kr_j). The cancellation of (2l+1) against (2l+1)!! gives the source's bound [A^(2l+1)+B^(2l+1)]/D_l². With the normalized far-field multiplier 4pi/k and Legendre norm 4pi/(2l+1), Parseval gives the complete squared tail in (4.2). Its exact consecutive ratio is bounded by K0²/(2l+1)^4, and a geometric sum yields (4.3). Every degree above N is included.

## Graph norm and actual nonlinear estimate

The Legendre coefficient-sum estimate S_l<=3^l follows from S_(l+1)<=2S_l+S_(l-1); ordinary derivatives add at most powers of l. The finite smooth sphere atlas and compact Holder estimate therefore supply a true C^(m,alpha) bound. Combined with the Hankel upper bound, both real controls have norm at most C K^N(1+N)^p D_N. This estimate is in the same chart as D_V2's uniform Taylor theorem; an L²-only modal norm is not being used in its place.

Choose the largest N with D_N<=|epsilon|^(-1/4). The next-index ratio 2N+1 controls overshoot, and N=o(log(1/|epsilon|)) absorbs fixed K^N and polynomial factors. Thus the actual displacement f=epsilon h^N has delta<=|epsilon|^(3/4-o(1)) and tends to zero in C². The explicit radius and gap inequalities ensure positive nested distinct complete smooth radial graphs and connected exteriors for both signs of small epsilon. Each individual graph is finite harmonic and C-infinity; no limiting geometry is used in the theorem.

D_V2's repaired material-to-Eulerian bridge identifies the analytic outer-trace derivative with the same -h_j q_j boundary response matched in (2.1). The uniform actual Taylor remainder is C(delta²+|epsilon|delta), independent of N. Consequently the true complete far-field residual is bounded by the sum |epsilon|K1^N/D_N² +Cdelta²+C|epsilon|delta. These have exponents 3/2-o(1), 3/2-o(1), and 7/4-o(1), respectively. The stated bound for every positive tau follows.

The undeformed residual is exactly epsilon times the original plane response difference P. The quantitative high-degree determinant shows P is nonzero. Hence the residual ratio tends to zero. Choosing tau=1/24 in the graph bound gives exponent17/24>2/3; D_V2 then forbids exact equality for these same actual smooth graphs. The constructed residual is strictly nonzero even though it contracts relative to the undeformed pair.

## Scope qualification pending after cross-review

After this independent main-theorem check, the root relayed ANALYSIS's observation that the hypothetical iteration discussion in Section7 needs an explicit admissible C-infinity limiting-pair condition. Mere convergence in the fixed C^(m,alpha) norm need not produce a C-infinity limit, whereas D_V2's theorem is stated for smooth graphs. I agree with this precise logical qualification. It does not change the finite-step theorem or any estimate above, but V2's iteration sentence should not inherit a clean final scope assessment until amended. The requested V3 delta is pending.

First unproved original arrow: obtain controlled subsequent actual nonspherical corrections that converge to an admissible full-data match outside the excluded size region and ultimately address the original plane endpoint. The present one-step construction does not establish this.

No verifier, author edit or formalization was performed. This V2 report is preserved even when V3 is reviewed, so the scope repair remains auditable.

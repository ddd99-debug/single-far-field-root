# Independent bound PHYSICS review: nonlinear local rate barrier

**CHECKPOINT**

RH_MODE=RETHLAS_ONLY. Independent NONAUTHOR review. The original problem remains unresolved. This is an audit of a complete scoped nonlinear result; no fresh-service or formal proof verdict is claimed.

## Exact statement and binding

Original reviewed draft D_V1: `tasks/R1/NONLINEAR_RATE_BARRIER_PROOF.md`, SHA256 `7e21de84175a94f136bbcbb5adcc0d73ea0bf247ff56678b11f3ecaf4758a3ec`.

Repaired complete proof D_V2: `tasks/R1/NONLINEAR_RATE_BARRIER_PROOF_V2.md`, SHA256 `39ac33a6b4ca4ae8b407d7ccf260a464db2d6711564cbf0871e5913b8a593cff`. Both exact copies are preserved under RATE_FROZEN_INPUT. The actual byte delta is RATE_V2_DELTA.patch; it changes only the version notice and the material/Eulerian identification in Section3. This review concerns those bound bytes and does not inherit any early interface review.

The scoped theorem is: at the explicit radial matched pair a=A/k,b=(A+2pi)/k, under the common auxiliary incidence I_epsilon=(1-epsilon)sqrt(4pi)j0(kr)+epsilon exp(ik x·d), no exact full-complex same-data graph pair can satisfy delta<=C0|epsilon|^gamma for any gamma>2/3 and all sufficiently small nonzero epsilon. The graph norm is the fixed real C^(m,alpha) norm, m>=5, alpha in (0,1); all graph obstacles in the theorem are complete smooth positive nested spheres. No continuous family is assumed.

Outcome for D_V2: no critical physical error or remaining scoped gap found. The actual physical Taylor estimate, real modal inverse, full outgoing tail, and integer-degree comparison support the stated gamma>2/3 barrier. D_V1 required an explicit identification described next; V2 repairs it correctly.

## Required repair identified and checked

The derivative dot u of the pulled-back total field u_t=U_t composed with Phi_t belongs to the fixed space V_j of functions with zero inner trace. Therefore dot u itself does not have boundary value -f_j q_j. The physical Eulerian derivative is

    w=dot u-(E_j f_j)·grad U0.

It has the required trace -f_j q_j and solves the homogeneous reference Helmholtz equation. This is not a cosmetic sign convention: without this distinction, the analytic remainder and modal columns would refer to different derivatives.

V2 proves the bridge by differentiating U_t=u_t composed with Phi_t inverse in H¹ on compact subsets of the true reference exterior. The smooth U0 term supplies the transport derivative; composition of the H¹ dot u term converges strongly. Each fixed compact stays in the actual fluid for sufficiently small t, so differentiating the physical equation is valid there. The resulting w is globally H¹ on the truncated reference exterior and has trace -f_j q_j because the reference total field and its tangential derivative vanish at the complete inner wall.

The extension E_j f_j is zero in a neighborhood of the fixed outer sphere, hence w=dot u there. Their value and weak normal traces agree. Differentiating the exact transparent condition at fixed incidence makes w outgoing outside that sphere. Reference exterior uniqueness identifies it with the same physical solution that provides the modal derivative columns. Thus the V2 bridge closes the requested identification while leaving the quantitative estimate unchanged.

## Actual fixed-chart field map

I independently checked the pullback of the total-field variational problem. With J=det DPhi and C=J(DPhi)^(-1)(DPhi)^(-T), its gradient and mass terms have the correct signs. The outgoing DtN term on the fixed containing sphere is subtracted. Its right-hand side is partial_r I_epsilon-Lambda_k I_epsilon. Because the chart is the identity near that sphere, this right side is affine in epsilon and independent of the graph. This avoids introducing an unaccounted material transport of the incident plane.

The real graph extension has a uniform C¹ bound in the fixed C^(m,alpha) norm. A small norm gives a genuine positive-Jacobian diffeomorphism and the stated graph boundary. The fixed reference variational operator is invertible by coercivity plus compact perturbation and outgoing uniqueness. Its kernel has zero trace on the complete physical sphere; the radiation argument is applied to an outgoing homogeneous field, not to the incident total field. The shell's Dirichlet eigenspace is irrelevant to this exterior invertibility.

The determinant and matrix inverse depend analytically on the graph in L-infinity, hence the variational operator depends analytically in V_j to V_j* operator norm. A uniformly convergent inverse Neumann series on a fixed smaller graph ball supplies bounded second graph derivatives. The source is affine in epsilon. Taylor's formula therefore gives C(delta²+|epsilon|delta) in the fixed H¹ domain and on its fixed outer trace. No uncontrolled higher angular norm occurs in that constant. Kirsch's first-derivative theorem alone would not have supplied this quadratic estimate; V2 proves it directly.

Subtracting the reference and first physical variations from the actual scattered solutions creates a true homogeneous outgoing remainder outside the same fixed sphere. The pullback/eulerian agreement there is what makes this remainder physical. No approximation through either material or free complex loading is introduced.

## Physical seed, normals and real inverse

The common radial total field has its only explicit point singularity inside both solids, and its scattered part is outgoing. Its zeros at a and b have equal material-outward phase because kb-ka=2pi. Accordingly q_a=M exp(-iA)/a and q_b=M exp(-iA)/b. These are both material-outward normals; the shell's reversed inner normal must not enter the shape derivative.

A real shape coefficient f_(j,l) produces outgoing derivative coefficient -q_j f_(j,l)/H_l(kr_j). The actual full plane coefficient in the real zonal harmonic is sqrt(4pi(2l+1))i^l. The phase-normalized two-column system in Section4 follows with its displayed signs. All coefficients f_(j,l) remain real. The full nonlinear remainder is allowed to be complex, but it is only bounded, never chosen as a control.

For u=-Q_a/H_A and v=Q_b/H_B, direct complex arithmetic gives

    Im(conjugate(u)v)=Q_a Q_b Delta_l/(|H_A|²|H_B|²),
    first inverse-row norm=|H_A|²|H_B|/(Q_a|Delta_l|).

The data-specific exact target coordinate is -(a/M)sqrt(4pi(2l+1))[cos(A+lpi/2)j_l(A)+sin(A+lpi/2)y_l(A)]. It is not a lower bound for an arbitrary incident or residual direction. On a fixed parity its Neumann contribution dominates the possible regular cancellation, yielding the displayed factorial lower bound. Arbitrary nonsymmetric shape components and resonant low degrees are allowed; their nonlinear influence remains in the actual remainder.

The source's high-multiplicity seed calculation uses an exact outgoing degree-three polynomial, not a numerical spectrum. All seven degree-three modes and the radial mode are retained. The high-degree inverse uses only modes past a fixed threshold, with a separate explicit determinant lower bound. It never assumes the whole shell eigenspace is one-dimensional or removes a resonant mode.

## Quantitative determinant and physical outgoing gain

The signed y_l(A) recurrence is positive after normalization for 0<A<1, and the telescoping sum yields -y_l(A)>=D_l/(4A^(l+1)). Rodrigues gives the uniform upper j bound and the lower j_l(B) bound through the exact second moment 1/(2l+3). The error-to-main-term ratio in Delta_l is at most 8K_B(A/B)^(2l+1), so the displayed positive determinant lower bound holds for every sufficiently large degree. This resolves the distinction between mere nonresonance and quantitative invertibility.

The upper Hankel bound gives an inverse sensitivity at most C C1^l(1+l)^p D_l³. The exact modulus polynomial has positive coefficients and top coefficient D_l²; independently expanding the polynomial recurrence confirms its signs. Its resulting lower bound |H_l(z)|>=D_l/z^(l+1) is valid for every positive real z, including z=kR.

For the actual remainder E, its lth outgoing radial coefficient is eta'_l H_l(kr). Its fixed outer value coefficient is eta'_l H_l(kR), and that coefficient is bounded by the complete H^(1/2) trace norm. Therefore

    |eta_l|<=C(delta²+|epsilon|delta)(kR)^(l+1)/D_l.

This yields the reduction from cubic to squared factorial sensitivity in the final error. It is a consequence of the PDE and the fixed trace, not an assumption on arbitrary far-field noise. Every omitted or generated nonlinear angular mode is included in the trace bound before selecting the test degree.

The parity selection D_l approximately |epsilon|^(-1/3) is rigorous up to the factor (2l+1)(2l+3). From D_l>=l! one obtains l=o(log(1/|epsilon|)), so all fixed exponential/polynomial factors are |epsilon|^(-o(1)). Dividing by |epsilon|D_l gives precisely the three exponents gamma-2/3, 2gamma-4/3 and gamma-1/3, with subpower losses. All are positive for every gamma>2/3, including gamma>=1; the earlier >3/4 pre-audit restriction is superseded, not inherited.

## Exact tests, sources and remaining scope

`rate_exact_checks.py` independently checks the real determinant, first inverse-row norm, data-specific target coordinate, residual Cauchy bound, positive Hankel modulus through degree12, parity factorial spacing, and rational exponent cases including gamma=67/100. Actual output and stdout are preserved. These finite checks support the all-degree derivations; they are not a numerical certificate for the obstacle theorem.

I read the full staged Kirsch1993 Section2 proof and Frechet remarks. Its first physical derivative agrees with V2; the stronger uniform analytic remainder is proved locally and is not falsely attributed to that theorem. Native searches and their actual outputs are saved in COST_SEARCH_TAYLOR.json and RATE_SEARCH_HANKEL.json. No unrelated search theorem was imported. The all-mode Hankel estimate is reconstructed directly from the radial ODE and finite polynomial.

First unproved original arrow: control an exact continuation outside this excluded local rate region, or obtain an original-plane obstruction that does not require connection to this auxiliary radial seed. This audit supplies neither arrow. It proves no result for epsilon=1, no arbitrary-pair uniqueness, and no exact counterpair. The scoped main proof has no remaining physical gap found after the V2 repair.

Reproduction: verify both bound hashes, inspect RATE_V2_DELTA.patch, reconstruct the fixed-chart operator and real modal inverse, then run rate_exact_checks.py with the permitted installed interpreter. A legacy fc command failed to open the long workspace path; the Python byte binding/diff succeeded. An initial console print of the Unicode diff raised a GBK encoding error after successfully writing the files; its script is preserved and the repaired binding log is genuine. Neither tooling issue affected source bytes or mathematical conclusions.

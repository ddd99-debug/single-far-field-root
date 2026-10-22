# C093 candidate 001 — independent nonauthor analysis reconstruction

Terminal verdict: **CHECKPOINT**.

Review finding: **NO_ERROR_FOUND_IN_BOUND_TERMINAL_CANDIDATE**. I did not identify a false carrying statement or an unsupported carrying implication in the exact candidate reviewed below. This is the finding of this independent reconstruction, not native proof-service acceptance, formal verification, publication authorization, or a promotion of the original problem's status.

## 1. Exact object, role, and exposure

The selected statement asserts alternative B of the original problem: two distinct finite, smooth, one-sided obstacles at the original fixed k,d and coefficient-one plane, with connected exteriors and exactly equal full complex far fields. Its proposed construction is a pair of separated nested central analytic components together with the same finite collection of remote positive-thickness coaxial tori.

Reviewed statement SHA256:

`1f75d9a389b32b2184de16ba1e7c84cca938ca51f04b5e5db164cf5f6e589a7d`

Reviewed proof SHA256:

`77ed711cf3013da6a46cd129a01d5152e0e030ff84996027ce35bbcc2e7f7e1f`

The proof is 241,988 UTF-8 bytes and 2,034 lines. Both hashes were checked against BINDING.json and rechecked after the mathematical examination and executable checks. REVIEW_BINDING.json records the final binding.

Role: independent nonauthor ANALYSIS, reused after its completed and separately archived A1 diagnostic review. RH_MODE=RETHLAS_ONLY. Requested model and effort: gpt-6-astra/ultra, inherited as instructed. Effective backend identity UNKNOWN. This context is not claimed pristine blind. The original input, USER_ATTACHMENT.md, and BOUNDARY.json had already been read completely in this same review context. For this new review I read STATEMENT.md, BINDING.json, and the entire PROOF.md, including all embedded historical proof text, code, interval output, and the new modules. No other review, new author repair, or historical acceptance was read or used as a premise.

No child, model session, verifier, Git, Goal, installation, or service operation was launched. Only this assigned review directory was written. The installed authorized interpreter was executed for the embedded directed interval certificates; its installation was not inspected. I have not originated a repair or changed candidate bytes.

## 2. Reading coverage and executable evidence

The proof was read in bounded, line-numbered chunks covering 1–219, 220–426, 427–626, 627–790, 791–1010, 1011–1238, 1239–1464, 1464–1650, 1651–1778, 1778–1898, and 1899–2034. One display of the R/J block was truncated; its affected portion, lines 1351–1377, was immediately reread separately in full. No proof portion was treated as read from a truncated display alone.

The complete first embedded Python certificate was extracted unchanged and executed in this directory. It exited zero. Its parsed CERT.json is identical to the complete embedded certificate output. In particular:

- The all-parameter core contraction bound is below 0.289; the separately proved all-degree tail bound is below 0.036.
- The exact directed determinant enclosures at u=0.08 and u=0.09 have opposite signs, respectively approximately +53366 and -41183; the full recorded interval endpoints, rather than these rounded summaries, are in CERT.json.
- The residual-based infinite-solution enclosures reproduced the claimed output.

The second certificate's embedded radial definitions were extracted and the five specified nonresonance evaluations rerun using those same directed operations, without reading its obsolete historical source path. All five resulting intervals and the b-squared upper bound are identical to the embedded output. The all-degree exclusion for l>=7 remains an analytic energy argument and was checked as such.

These computations validate the certificate execution and its stated finite interval operations. They do not by themselves establish the infinite operator bounds, analytic iteration, torus estimates, compact return, or original counterpair. Those are examined separately below. No numerical scattering solve, optimizer, guessed residual, or finite-mode equality was used.

## 3. Embedded C: exact base, infinite inverse, and compatibility

**Lines 45–118.** The l=0 and l=3 common zeros follow from b-a=2 pi and the displayed quadratic in ab. The Wronskian gives phi_l'(a)=-1/a^2 and the two stated outer derivatives. The auxiliary field is correctly decomposed into a globally regular part q0 and a genuinely outgoing part s0. The nonzero imaginary mixing prevents either actual real-sphere normal from vanishing. This is an auxiliary incident field, not the original plane.

The complete plane mismatch uses every Legendre coefficient. The real outer-wall compatibility equation is correctly obtained from Im(conjugate(B)F)=0. Expanding Im[(alpha+beta conjugate(zeta)M) E (1+zeta M)] gives exactly the displayed operator A, including the two-M intermediate modes. The finite multiplication coefficients, their parity, and the degree-three downward/upward shifts agree with the Legendre recurrence. Row zero is exactly redundant for the stated base, rather than numerically small.

**Lines 119–212.** The recurrence for the normalized irregular radial functions propagates the certified seeds to all degrees. Its product estimate and the complete regular Bessel series yield the claimed upper/lower Hankel bounds and exponentially small imaginary tail. The shifted row denominator has a nonvanishing dominant term of one sign. The one-M forward shifts and superfactorially small backward shifts are retained; the norm proof is not a triangular truncation.

The finite rational preconditioner is used only inside an interval bound for the complete infinite operator. The code's approximate elimination supplies exact-decimal candidate coefficients; all conclusions then use directed residual and norm bounds. The global forcing tail is bounded separately. Thus the compatibility determinant signs concern the actual infinite solutions, not the N=200 finite section. The smoothness argument uses the complete tail equation to obtain superfactorial decay. The cancellation of individual complex zeros of B in the outer velocity uses the full identity B#F=BF# and the absence of common zeros of B,B#, so no unverified complex division is hidden.

**Lines 627–1008.** The combined-field construction around a complex radial graph is a perturbation of a true exterior inverse. Its weakly singular kernel estimates, complete spherical multipliers, and rotation covariance provide estimates for the actual source, not a freely assigned density. The finite-degree covariance identity can be continued holomorphically before inferring exponential decay of the actual outgoing coefficients. The proof retains the distinction between bilinear complex radius and Hermitian vector norm.

The annular-to-radial reparametrization removes both pole branches by the inversion symmetry. All incidence evaluations in this part are on specified compact complex neighborhoods. The prescribed first-field and projected residual conclusions follow in their stated scopes. The two controls have exact scalar forcings P1,P2; their radial denominators are nonzero. The shell-flux elimination is conditional on the other projected equations and is not used prematurely to assert zero walls. The finite correction in lines 962–1008 concerns compatibility coordinates only; the candidate does not treat that isolated step as the nonlinear endpoint.

## 4. Embedded N: exact-width actual outgoing propagation

This was a priority audit point. The proof establishes an infinite-dimensional operator statement with exact exponential weights; it cannot be replaced by a finite matrix calculation.

**Radial and variational foundations, lines 1015–1068.** The complete regular and irregular Bessel series give the displayed uniform high-degree asymptotics, including derivatives. The bound m|2l-2m+1|>=l controls all terms of the irregular series at large l, not just fixed-order asymptotics. The fixed-sphere outgoing DtN has the correct sign and imaginary part. The reference annular variational problem is a compact perturbation of a positive isomorphism and has zero kernel by its full outgoing spherical trace. Small complex embeddings then have a genuine bounded inverse by operator-norm perturbation. The inner conormal sign and the physical surface Jacobian are retained.

**Rotation weights, lines 1070–1090.** Covariance is first an identity for actual real rotations and then for each finite harmonic vector after holomorphic continuation. The rotation norm is exactly P_l(cosh(2 tau)); its asymptotic factor (l+1)^(-1/2) produces the quarter powers used in A_tau. Parseval consequently gives the asserted same-width order-one operator estimate. This reasoning does not assume the analyticity of the output it is proving.

**Gauge equation, lines 1092–1128.** I independently recomputed the conformal reduction. Starting from u_ZZ+u_YY+Y^(-1)u_Y+k^2u=0, the intermediate substitution v=sqrt(Y)u gives the potential k^2+1/(4Y^2). In the conformal meridian variable, v=sqrt(sin(theta)) y produces the spherical angular operator and the term -1/4. This gives precisely

`y_ss-(N+1/2)^2 y+[k^2 exp(2s)J+K]y=0`.

Thus no flat angular Laplacian has replaced the regular spherical operator. The divided differences and J/M^2-1 remove the apparent singularities at both poles. The outgoing boundary operator contains the stated gauge and actual conormal factors. Its low Helmholtz modes are not replaced by an asymptotic Robin condition.

**Critical weighted inverse, lines 1130–1178.** The Wronskian signs agree: W_s(A_l,C_l)=H_l(ka)/(kb), the Green derivative jump is +1, and the outer boundary lift is -G_l(s,0). Estimating the two terms of phi separately gives the stated full Green bounds without dividing by a cancelling shell eigenfunction. At the exact increasing weight, exp((w(s)-w(s'))l) exp(-l|s-s'|)<=1. The proof only claims the gains actually supplied by that inequality; it does not claim an unavailable two-derivative gain at this critical weight.

The volume multiplication and true outer DtN perturbation therefore give a small operator on the fixed X space. The physical identification glues matching normal and value traces to the true outgoing exterior solution. The normalized transfer K is close to an invertible diagonal operator on the same A_sigma space, and its inverse concerns the full output space. This is not merely an estimate for one chosen incident field.

The residual-domain statement in lines 1179–1236 is correctly separated from the real-wall problem: the complex outgoing correction cancels the outer trace but generally changes the inner trace. R, rather than that observation alone, must supply real shape corrections.

## 5. Embedded R: real inverse and physical derivative

**Lines 1245–1301.** The real-linear decomposition f=Rf+zeta Sf and the projection J_b use the nonvanishing combination R c_b, whose base value is alpha. They do not divide by an individual complex normal factor. The actual normal estimates use the true propagated field and available higher angular regularity.

The conversion from unnormalized Legendre coefficients to the Hilbert norm includes the required half power. The l-infinity inverse is not simply declared to be an l2 inverse: the banded tail is conjugated by its exponential/polynomial weights, its row and column sums give a Schur contraction, and uniqueness identifies the weighted tail solution with the already controlled bounded solution. This establishes the high-row Hilbert inverse with all backward entries retained.

For varying Q, the denominator D_n(Q) explicitly transports the exponential target norm. The normalized spherical multiplier has bounded Q derivative because the l/Q terms cancel. Output multiplication is controlled at the larger width before conjugation by Q^(-N); that conjugation transports the width exactly. The full deformed real operator is therefore a genuine small same-space perturbation of the base augmented isomorphism.

**Lines 1303–1338.** The solution of R9 gives real h_a,h_b and real incidence coefficients. Algebraically, RV=0 and the nonconstant S component vanishes, leaving precisely a scalar zeta c. The inner Eulerian derivative has trace -partial_nu U h_a because the current whole inner trace is zero. The outer evaluation contributes h_b partial_nu U. The text treats actual normal graphs here, so there is no omitted tangential derivative at this stage.

The nonlinear remainder in real C^m follows from the actual variational inverse and fixed-neighborhood elliptic estimates. The shell-flux coefficient for the remaining scalar is -4 pi b^2 v alpha at the base and remains nonzero nearby. This converts the remaining scalar into a quadratic error. R expressly stops at a one-step result and does not use real C^m convergence as a substitute for a new analytic inverse domain.

## 6. Embedded J: finite terminal regularity and infinite analytic iteration

This was the second priority audit point. The following details are essential; the conclusion would fail without them.

**Lines 1353–1376.** The geometry norm controls twelve derivatives on a closed annulus with a positive remaining real-shell margin. The endpoint rotation estimates require finitely many derivatives, not an unrecorded width margin at every iteration. Near either pole the symmetric divided differences are controlled on fixed map disks; K's later clarification at line 1493 makes this explicit. Away from those disks finite differentiation applies. Differentiating covariance gives higher polynomial-weight DtN bounds. The rotation-generator norm has the required l^(2r) factor, with the zeroth derivative covering finitely many low degrees. The cases r=0 and r=4 provide actual normal multipliers in the stated higher-weight spaces. H^(7/2)(S2) controls two derivatives, sufficient for the multiplication estimates. Constants can therefore be chosen uniformly on the shrinking sequence of widths bounded below by the fixed positive terminal width.

**Lines 1378–1394.** I checked the conformal normal realization independently. If g_b=h_b/sqrt(J_1) and g_a=h_a/(Q sqrt(J_Q)), the complete Laurent equations at the two circles give the displayed f_n,f_-n and dQ=Q(A_0-B_0). The normal part of w Phi'(w)f is r sqrt(J_r) Re f; changing Q contributes the additional inner normal term dQ sqrt(J_Q). Both prescribed normal velocities are therefore realized exactly.

The factors Q^n convert the inner analytic width sigma=H-log(1/Q) to the outer map width H. Cauchy losses are explicitly charged. The initial H-2delta twelve-derivative label is corrected in the same paragraph to H-3delta; that corrected domain is used downstream. Bounding Xi first in sup norm and then taking twelve Cauchy derivatives avoids requiring an unassumed thirteenth map derivative. At the outer wall the conformal update has tangential speed Im f, so the additional derivative is Im f times partial_theta F. The candidate retains it, and its quadratic size follows from the current small full residual, not an assumed outer zero trace. Its parity removes the pole coordinate singularities.

**Lines 1396–1418.** For complex Q the radial segment, exact Wronskians, and small complex embedding inverse give an analytic continuation in parameters. Conjugating by Q^(-xN) fixes the spaces; its absolute exponential factors use Re log Q and satisfy the same ordered Green estimates. The varying widths are accommodated by choosing a fixed input width on the small complex parameter disk with the explicitly reserved delta margin. Uniform operator bounds and coefficientwise Cauchy formulas then give operator-norm holomorphy, rather than a mere formal coefficient series.

The update direction has norm B<=C delta^(-15)e. A complex eta disk of radius proportional to delta/B supplies the Cauchy quadratic remainder C delta^(-32)e^2. The retained tangential term and actual shell flux give J7 on the smaller domain. The flux uses the genuine updated inner-zero field and keeps all normal sources.

**Lines 1420–1461.** The scalar recurrence closes the infinite iteration and its neighborhood hypotheses. With w_n=A 2^(40n)e_n, w_(n+1)<=w_n^2, so every subsequent correction and every step smallness condition is summable/valid after the initial smallness choice. The fixed initial geometry is not repeatedly multiplied by diverging Cauchy constants. The maps converge on a positive limiting annulus, giving actual analytic surfaces; the outgoing fields converge through the actual exterior inverse. Both complete boundary traces vanish in the limit. The old theorem remains auxiliary-incidence only, as the text states.

## 7. Embedded K and the new local analytic section

**Lines 1464–1581.** The old iteration extends uniformly over the compact (u,chi) cylinder using the same bounded inverse, fixed nonzero phase combination, uniform flux coefficient, and fixed finite control span. Starting with the round walls and the uncorrected affine incident field gives initial residual O(t), which is sufficient for the same nonlinear iteration. The first real control increment has sign and value t C(u)(cos chi,sin chi), and the subsequent increments total O(t^2). The exact coefficient map, not a chosen linear root, therefore has the claimed opposite boundary windings. The argument does not require a continuous choice of zeros of that coefficient map.

**Lines 1590–1648.** The X_L space is a real Banach space of complex regular axisymmetric Helmholtz coefficients. Its solid-harmonic and radial-series estimates control values and derivatives on a fixed sufficiently smaller complex ball. The converse coefficient bound on a larger complex ball gives explicit X_(2L) control and compact inclusion into X_L. The proof uses no division by an uncontrolled real Bessel zero; the imaginary-sphere version in Module II avoids such zeros altogether, while the real-sphere version in Module IV separately chooses a fixed nonzero radius for all low modes and uses a uniform large-degree estimate.

I checked the claimed replacement of the finite-incidence restriction against N/R/J/K. The carrying iteration needs incidence values and finite derivatives on fixed complex embeddings, its outgoing correction from the whole inner trace, local Helmholtz validity for the shell flux, and two real regular-mode increments. It does not evaluate the general input at infinity. X_L supplies these bounds with a fixed spatial margin. The exterior correction w is obtained from its true Dirichlet trace and remains globally outgoing outside its own central obstacle. The original local g is allowed to have remote singularities outside that controlled neighborhood.

Consequently the general-input version uses the same actual projected inverse and the same convergence estimates with e0<=C||g-q0||_X. The controls remain real, are fixed during each iteration, and vary continuously and periodically with lambda in one fixed finite mode span. The section is selected by the explicit iteration, rather than by an assumed unspecified implicit-function theorem. Its uniform limit supplies the continuity and fixed-sphere outgoing bounds needed for compact feedback. On the affine subfamily its first coefficient and boundary winding are the same exact ones already computed.

## 8. New torus operator, actual synthesis, and feedback

**Lines 1657–1753.** The construction is confined to the invariant axisymmetric sector of the genuine three-dimensional combined-field operator. Solving there supplies an actual entire-wall Dirichlet solution; full exterior uniqueness then identifies the physical solution. No uniform inverse in the unused nonaxisymmetric sectors is needed.

The same-torus single-layer azimuthal integral and its source-area coefficient are correctly normalized. Its infinite-line limit is the two-dimensional outgoing fundamental solution. The near-diagonal difference estimate is proved at kernel norm level, retaining the logarithm. The derivative in b is taken before the singular endpoint limit, and its concentrating 1/b contribution at delta=0 is explicitly retained. The double-layer derivative subtracts the derivative of the source-area factor. With quadratic curve contact, the remaining logarithm is integrable and gives the stated C-to-C operator convergence.

**Lines 1755–1776.** The fixed disk's two-dimensional combined-field operator is a compact perturbation of one-half identity. Its kernel is zero by exterior uniqueness, the potential jumps, and the interior impedance identity; the sign produces partial_n w=i eta w. For separate tori the meridian-center separation is of order R, and both stationary azimuths have second derivative comparable to R. The source-area factors leave bounded amplitudes for both layers, so the split and integration-by-parts estimate gives O(R^(-1/2)) for every cross block. The finite block Neumann inverse includes all repeated scattering. The number and radii of tori are fixed before taking R large.

**Lines 1778–1853.** The plane load is exactly exp(-ik R cos beta) exp(ik v). The local phase expansion has the correct plus sign for omega_phi dot x and the source-normal derivative inserts ik v_phi dot n. I independently checked the resulting two-dimensional Fourier coefficient: integrating the true normal density against the local far-direction exponential produces

`C_(beta,a)=2i sin(beta) sum_n [J_n(ka)/H_n^(1)(ka)] exp(in beta)`.

The small fixed disk argument controls the entire n!=0 sum uniformly, so the reciprocal-log monopole cannot be cancelled by the tail. A positive tube radius can then be fixed once. The four-phasor representation produces arbitrary bounded continuous complex coefficients using real, continuous, periodic radial offsets. It does not prescribe complex densities or require an argument lift of a winding target coefficient. Separations survive because those offsets are bounded after the finite angular choices are fixed.

**Lines 1855–1895.** A central axisymmetric outgoing field with bounded fixed-sphere Cauchy data has O(1/R) trace on every remote torus by its full Green representation. The actual torus inverse and separated evaluation return an O(1/R) local analytic field. The finite regular controls have the same real-infinity decay, whereas no such decay is claimed for arbitrary local g. This is sufficient for the feedback actually used. Herglotz quadrature of finitely many regular modes and a fixed near-axis B_beta approximation to p provide a full compact-complex approximation of q_target-p. The original direct plane remains in the physical illumination. The angular quadrature, positive tube radii, and finite count are chosen before the final large but finite torus radius. Parameter continuity follows in the genuine C-to-C inverse norm after separating the integrable diagonal.

## 9. Joint compact degree and the actual finite endpoint

**Lines 1904–1972.** SECTION's five hypotheses are supplied by the general-input result and its exact affine-family coefficient expansion. Continuity near the compact v=0 boundary loops gives a common positive perturbation radius; no compactness of the infinite-dimensional input ball is assumed. Choosing a larger complex ball for torus estimates gives a bounded X_(2L) image. The explicit coefficient-tail bound makes the feedback compact in X_L and justifies the stated finite-rank projections. The section's outgoing w, not an unextended local input v, is evaluated at the remote tori.

**Lines 1974–2000 and 2019–2029.** The coupled equation is solved jointly. For each finite coefficient space, the map is (v-P_N T,c(v,lambda)). On the v boundary its first component is nonzero throughout the homotopy; on the annular boundary the second component stays nonzero through the prescribed straight homotopy. Its degree reduces to that of (v,c(0,lambda)), the identity factor having degree one. The outer-minus-inner winding difference is nonzero. Compactness and the explicit uniform projection tail produce a limit solving both the full fixedpoint and the two exact coefficient equations. This avoids an unsupported continuous selection of separate fixedpoints and does not equate finite angular projections with final physical data.

**Lines 2002–2034.** At the simultaneous root c=0, the local identity is

`g=U_C[p]+S_C[w]=p+S_C[p+w]`.

The globally defined field p+w+S_C[p+w] consequently vanishes on both central walls and every torus wall. Its scattered part is outgoing on the entire true exterior of A union C. Restriction of that same scattered field to the exterior of B union C gives the second physical solution and exactly the same full complex far field. No continuation through own material, removal of a wall source, auxiliary incident field, or finite-mode equality is used at this endpoint.

The central components are distinct and separated; the common finite tori are disjoint and remote. Their actual exteriors are connected by the meridian path argument. All final distances and tube radii are positive and finite. The normalized-to-original similarity y=k O^T x restores exactly exp(ik d.x), with coefficient one, and changes the far field by f(theta)=k^(-1)f0(O^T theta), preserving equality.

## 10. First unsupported line, scope, and remaining gates

**First false or unsupported carrying line found: NONE.** This means none was found in this reconstruction; it is not an assertion that independent proof verification has already accepted the object.

Unlike the earlier A1 diagnostic, this candidate's claimed scope is **TERMINAL — ORIGINAL ALTERNATIVE B**. Its new content is a complete proposed return from local auxiliary two-wall structure to a finite common physical background under the original plane. The endpoint argument genuinely requires every earlier module; neither the old auxiliary verdict, the interval signs alone, small torus approximation error, nor the finite-dimensional degree alone is a terminal proof.

The most consequential audited obligations are the exact-width infinite outgoing inverse, the finite-derivative terminal neighborhood in J, the real nonlinear section for locally analytic input, and the uniform same/cross-torus operator estimates. The text supplies arguments for each, and the reconstruction above found no specific failure. The directed interval reruns concern only their explicitly bounded certificate roles.

Evidence axis: **INDEPENDENT_NONAUTHOR_RECONSTRUCTION_ONLY**. Native proof-service request/response, the separate nonauthor review, any subsequent expert or formal audit, and final root adjudication are outside this report. The original project status therefore remains **UNRESOLVED pending the required remaining verification and adjudication**, and no canonical file is changed.

## 11. Reproduction

Run embedded_full_certificate.py and rerun_radial_certificate.py in this review directory with the already installed authorized interpreter. The latter uses the copied embedded definitions and does not follow the old source-provenance path. FULL_CERTIFICATE_RERUN.log, CERT.json, CERTIFICATE_COMPARISON.json, RADIAL_RERUN.log, RADIAL_RERUN.json, and RADIAL_COMPARISON.json record the actual results. The mathematical reconstruction is bound to the source hashes above; a changed candidate requires a new binding and review of the changed dependencies.

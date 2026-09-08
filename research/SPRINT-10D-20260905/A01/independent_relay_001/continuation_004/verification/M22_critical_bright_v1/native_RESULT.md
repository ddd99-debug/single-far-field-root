# Verification result

Terminal verdict: PROVED

Run_id: 20260908T161119Z_ef4855ebad17
RH_MODE: AUDIT_RH
Model policy: gpt-6-astra / ultra for every mathematical role.
History visibility: the exact user-submitted statement and complete appended proof, verifier instructions, and primary sources queried during this audit. Historical labels are not premises.

PROVED for the exact scoped statement. Sequential verification of the complete bridge and appended dependencies found no critical errors or gaps. The outgoing radiation identity gives the epsilon^-3 amplitude ceiling; the parity lemma and two-stage moment normalization produce a nonzero imaginary finite jet; exact compatibility bounds its resonant coefficient. The finite-jet classification handles rank-two limits, while eventual nonvanishing of the transfer multipliers handles phase-aligned limits. Compactness then supplies one fixed annulus for all sufficiently small epsilon, including q=0. The appended fixed-screen convergence proof justifies smooth thickening with thickness chosen last. External references were checked by arXiv theorem search followed by primary-source verification: [DLMF](https://dlmf.nist.gov/10.47), [Hunter's notes](https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf), and [Stefanov–Uhlmann](https://www.math.purdue.edu/~stefanov/publications/obst.pdf). No unsupported implication remains within this scope; unrestricted obstacle uniqueness and an equal-far-field pair are not established.

## Theorem and hypotheses audited

For the exact two equal physical geodesic disk windows, fixed k>0 and fixed coefficient-one incident plane wave with direction d, let alpha and beta be the first and second positive j_1 zeros, r_*=alpha/k and R_*=beta/k. The fixed window directions are nonparallel, q lies in (-1,1), and Im(conjugate(g_1)g_2) is nonzero. The real radius family satisfies (R_epsilon-R_*)/epsilon^3 -> -kappa C_*(1+q) or -kappa C_*(1-q).

The verified conclusion is the existence of one h>0 and epsilon_0>0 with 0<r_*-h<r_*+h<R_* such that every 0<epsilon<epsilon_0 has a direction theta_epsilon on which the original physical field is nonzero throughout the closed radial interval. It excludes the stated whole-zero-boundary domains between those concentric balls. For each fixed epsilon, sufficiently small smooth-thickening thickness preserves the exclusion.

## Findings and dependency boundary

Critical errors: none. Gaps: none. First unproved or false line within the submitted scoped theorem and its supplied dependencies: none.

The pole removal, aperture moments, outgoing radiation, arbitrary-order finite-jet classification, denominator isolation, and complete fixed-screen thickening argument were checked as mathematical inputs. Two independent component reviews supplemented the root's sequential reconstruction; their conclusions were not used as substitutes for the displayed reasoning. The supplied nondegenerate companion and physical-vortex constructions were also checked on their own stated scopes.

This result is an audit of the submitted scoped theorem. No canonical project claim, control file, branch, or global goal status was changed. It supplies no unrestricted obstacle uniqueness theorem or equal-far-field obstacle pair. The thickening parameter is selected after each fixed epsilon, and no uniform thickness rate is claimed.

## Sequential deduction record

### Statement and main Section 1

- k>0; d fixed unit direction; physical incident exp(ik d dot x) coefficient one
- alpha,beta first and second positive j1 zeros; r*=alpha/k, R*=beta/k
- two equal physical geodesic disks at fixed nonparallel omega1,omega2, q in (-1,1)
- Im(conj(g1)g2)!=0
- real R_epsilon with (R_epsilon-R*)/epsilon^3 -> -kappa C*(1+q) or -kappa C*(1-q)
- all sufficiently small epsilon; h independent of epsilon; chosen ray may vary
- fixed epsilon then smooth-thickening thickness chosen last

### Main Section 2, equations (2.1)–(2.6)

1. The two reflections have distinct parity characters for p+, p-, n, so equivariance of the restricted inverse gives exact diagonality.
2. Equal-disk moments give the two stated matrix and forcing limits. Each bright forcing limit is nonzero because g1=±g2 would violate Im(conj(g1)g2)!=0.
3. The conjugate-linear variational pairing gives positive Im M; weak measure convergence and bounded variation permit passage through the smooth quadratic radiation kernel.
4. Its two-point positive definiteness follows from positive multipliers and completeness of spherical harmonics for atomic distributions.
5. Critical denominators are o(epsilon^3), their numerators have nonzero epsilon^3 limits, and Im denominators have positive epsilon^6 limits: divergence and the epsilon^-3 ceiling both follow.
6. The normal load is O(epsilon); L1 inverse control gives M_nn=O(epsilon^5), b_n=O(epsilon^4), hence t_n=O(epsilon) because s*<0.

### Main Section 3, equations (3.1)–(3.4)

1. Taking real part preserves the small-support coercivity; real spherical multipliers make S_C real.
2. Cauchy-Schwarz, support area O(epsilon^2), and ||h||2^2<=C epsilon q0(h) yield q0(Sf)<=C epsilon^3||f||infinity^2 and ||Sf||1<=C epsilon^3||f||infinity.
3. Together with |t|<=C epsilon^-3 this bounds ||h||1, and each derivative of J_R h is bounded by its smooth kernel.
4. Choosing the largest planar component yields T->infinity, a_p=1, and a in P after subsequences. The signs in both real equations are correct.
5. The bounded smooth real forcing divided by T vanishes; real disk moments yield the real atomic limit -kappa sum E_*a(omega_i)delta_omega_i. Injectivity of V^T on P ensures a nonzero atom at a point where E_*a is nonzero.

### Main Lemma 4.1 and Section 4

1. The Wronskian gives the coefficient -i k/(beta^2 h_l) with the displayed incident i^l factor.
2. Dividing a putative equality by the positive radiation multiplier prescribes (up to sign/scalar) (2l+1) Im[-i eta i^l conjugate(h_l)].
3. On one parity subsequence Re(-i eta i^l) has modulus at least 1/sqrt(2); the j_l contribution is negligible relative to y_l.
4. The resulting harmonic-block L2 norms grow like sqrt(l)|y_l|, faster than polynomial, contradicting the necessary polynomial bound for a distribution on compact S^2.
5. A degree-one correction changes no large degree; the nonzero physical-area factor does not affect the contradiction. Analyticity holds for g and radiation acting on finite measures.

### Main Section 5, equations (5.1)–(5.3)

1. D=max(1,|tI|) bounds the normalized smooth load and all derivatives, using the hR total-variation bound.
2. Weak limits of hR dS are finite real measures at the two fixed centers. Smooth-kernel convergence yields the exact d0[Im(eta0 g*)+J*nu]-E*b0 limit.
3. For d0=0, |b0|=1 and E*b0 is a nonzero degree-one function. For d0>0, identical vanishing contradicts Lemma 4.1.
4. The parameter limits form a compact family of nonzero analytic functions; an infinite-order zero at either point would force a zero analytic function. The contradiction argument therefore supplies a common finite J and positive jet bound.
5. The weighted Taylor normalization has L>=c epsilon^J. The Taylor remainder divided by L is O(epsilon), including each fixed rescaled derivative. A subsequential polynomial pair is nonzero because its coefficient maximum is one.

### Main Section 6, equations (6.1)–(6.2)

1. After normalizing by epsilon D L, the local loads remain bounded; the small-support estimates control the supported H^(1/2) profiles independently of D and L.
2. The regular real operator has principal form 2|D|; its L2-bounded remainder contributes one relative power of epsilon. Weak disk limits solve 2|D| H_i=P_i.
3. At least one moment of degree <=J is nonzero: otherwise pairing H with P gives zero, contradicting its strictly positive energy. Compactness makes the unweighted moment bound uniform.
4. The exact area Jacobian and Taylor expansion yield the displayed finite evaluation-jet expansion. Its remainder is <=C epsilon^(J+1)/N<=C epsilon.
5. N>=c' epsilon^J>0; the finite coefficient vector has maximum one. Independence of point-jet evaluations at distinct points and continuity of frames prove a nonzero real finite-jet limit and the asserted uniform dual bound. No variation bound for normalized imaginary distributions is assumed.

### Main Section 7, equations (7.1)–(7.2)

1. Taking imaginary parts of the exact matching identity commutes with real E_R and real sigma_R.
2. epsilon^3/sigma_R is bounded with nonzero finite limit, and normalized imaginary distributions act boundedly on the smooth degree-one functions; hence z_epsilon is bounded.
3. The selected component t_p^I is exactly zero, so z_p=0. Since a_p=1, any nonzero z is independent of a, even if z has a normal component.

### Main Section 8, equations (8.1)–(8.3)

1. The two scaling factors 1/T and epsilon^3/zeta are strictly positive for each epsilon, so the real-linear field transformation is invertible and preserves zeros.
2. The regular interior kernel is real. Substituting the two trace normalizations into the exact interior representation gives exactly j1(kr)Y_epsilon+epsilon^3 W_epsilon.
3. Uniform measure and finite-jet dual bounds allow all interior derivatives to pass through the mixed smooth source kernel on compact inner balls.
4. At r*, the regular transfer has a1=0 and a_l=j_l(alpha)/j_l(beta); the R*^-2 factor is required because physical-area distributions were pulled back to unit-sphere coordinates.

### Main Section 9, rank-two and phase-aligned alternatives

1. For z!=0, a and z are independent, so the full supplied finite-jet classification applies with the common real nonzero scaling in Y0.
2. If the residual vanished, the source would be supported at the two zeros of Y0. Its real part has a nonzero atom where E*a!=0, therefore where Y0!=0; an imaginary real distribution cannot cancel it.
3. For z=0, Y0 is nonzero real and residual is Y0 T muI. Vanishing implies T muI=0 on a dense open set and everywhere by continuity.
4. Nonvanishing of all sufficiently high multipliers makes a distribution in ker T a finite harmonic sum, hence smooth. A smooth finitely supported distribution is zero, contradicting normalized muI!=0.

### Main Section 10, equations (10.1) and the fixed annulus

1. The bounded vectors and normalized finite coefficient vectors have compact subsequential limits satisfying a_p=1 and z_p=0. Nonzero residual for every limit yields a positive uniform sphere-supremum lower bound by contradiction.
2. Mixed kernel bounds give a uniform radial derivative bound; selecting a maximizing direction and then one common sufficiently small h preserves the residual on the whole radial segment.
3. The real j1(kr) term cancels exactly in Im(conjugate(Y_epsilon)F_epsilon); consequently the original field has no zero on the segment.
4. A domain containing the inner ball and compactly contained in the outer ball has a first boundary exit on this ray, incompatible with the asserted entire zero boundary.
5. For fixed epsilon, compactness gives a positive minimum of the original field on the segment. The fixed-screen C0 convergence then preserves it with thickness chosen last. Since s*<0, R_epsilon!=R* eventually, so the appended nonresonant fixed-screen construction is applicable after denominator isolation.

### Main Section 11, scope

1. The claim is confined to the stated critical bright families and the concentric annular exclusion. It makes no global obstacle-uniqueness or equal-far-field conclusion.
2. The discussion explicitly retains dependence on all appended analytical inputs and allows q=0 and phase-aligned limits. The phase-independence hypothesis on g is used to keep both bright numerators nonzero; equality of disks supplies the exact parity diagonality.

### Finite-jet appendix Section 1

1. Eventual adjacent ratios give a geometric bound with ratio below one, hence a real smooth zonal kernel and convergence of all fixed derivatives.
2. Real independence of a,b gives exactly the two polar zeros of Y. The source-position derivative convention is positive evaluation and is followed consistently.

### Finite-jet appendix Section 2

1. The homogeneous harmonic decomposition yields the two projections in (2.5), including the denominator 2l+1.
2. Self-adjoint pairing gives A_l Pi_l F+B_l Pi_l W with the stated divergence sign. Degree zero is separately correct.
3. The adjacent-ratio hypotheses give positive limiting c and d; smooth corrections have rapidly decreasing normalized blocks because multiplication only couples adjacent degrees.

### Finite-jet appendix Section 3.1

1. The Legendre derivative formula at one and geodesic-coordinate Taylor expansion give the finite Taylor limit J0(|x-y|).
2. The norm limit of an exact top jet is the circle integral of its squared homogeneous symbol, strictly positive by homogeneity.
3. Top symbols of consecutive orders have zero mixed limit by odd parity; lower derivatives do not affect the leading normalization.

### Finite-jet appendix Section 3.2

1. The integral representation of P_l(cos theta) holds for interior angles.
2. Coordinate derivatives of total order D cost O(l^D); endpoint Gaussian integration costs l^-1/2 uniformly away from parallel or antipodal points.
3. The reproducing-kernel factor C_l gives precisely O(l^(D+1/2)).

### Finite-jet appendix Section 3.3

1. n=max(ord F,ord W-1) balances the two contributions because B_l/a_l is asymptotic to d/l.
2. The normalized diagonal squared norm has strictly positive limit with zero mixed leading term. Distinct nonantipodal terms are lower by l^-1/2.
3. The n=-1 case still has polynomial, rather than rapid, decay and contradicts the hypothesis.

### Finite-jet appendix Section 3.4

1. Antipodal pushforward acts as (-1)^l on all harmonic coefficients including derivatives.
2. On each parity, move each antipodal pair to one representative and apply the preceding nonantipodal proof.
3. The resulting plus and minus distributions both vanish; adding and subtracting proves F=W=0.

### Finite-jet appendix Section 4

1. Off the poles, division by the locally nonzero u or v gives mu=Y lambda with lambda real.
2. W becomes div(X lambda), where X=(a cross b) cross theta does not vanish off the poles.
3. The top jet symbol is multiplied by the nonzero linear polynomial X(q) dot xi. Since the polynomial ring has no zero divisors, no nonzero off-pole jet remains.

### Finite-jet appendix Section 5

1. The invertible real coordinate matrix changes each equation by its determinant.
2. Positive evaluation jets turn x nuI-y nuR=0 into Q_xi-P_eta=0. The exact metric-gradient identities remove quadratic-coordinate terms, leaving xi Q-eta P=0.
3. Coprimality gives P=xi H,Q=eta H; rotation invariance makes H a real polynomial in xi²+eta².
4. The orthographic Laplacian acts on an order-N homogeneous jet with lower correction -N(N+1), giving Delta J_m=J_(m+1)-(2m+1)(2m+2)J_m.
5. The monic triangular recurrence identifies all such jets with real polynomial Laplacians of the polar dipole.

### Finite-jet appendix Section 6

1. The smooth-correction implication uses the proved rapid normalized decay and separation lemma.
2. Polar solutions give F=W=0, hence zero residual also in the low exceptional degrees.
3. The direct dipole kernel has positive sign under the declared convention; its nonzero source and transferred field follow from a direct test and eventual nonzero multipliers.
4. The function-level Laplacian identity and the absence of nonzero atomic or genuine quadrupole exceptions agree with the full classification.

### Finite-jet appendix Sections 7–8

1. The exact spherical Bessel series gives the first correction -x²/[2(2l+3)] and O(l^-2) remainder, hence ratios with rho=alpha/beta.
2. Denominator isolation is supplied separately and checked. The transfer is exactly the stated regular operator, including a1=0.
3. In the matched-load example, independent complex center values imply real independence of Y's defining vectors and exclude support at its poles.
4. The appendix correctly limits its application to proved finite-jet and field hypotheses and claims no physical global uniqueness result.

### Complete denominator-isolation appendix

1. At either simple j1 zero, j0=cos z is nonzero and j1'=j0.
2. At beta the displayed j2,j3,j4 recurrences and cos beta>0, beta²>35 give the claimed signs.
3. The common H1_0 radial form domain follows from Hardy. Increasing the centrifugal coefficient strictly increases each indexed eigenvalue.
4. The second j4 zero exceeds beta. Its positivity near zero and at beta and simplicity of zeros preclude just one zero before beta, so its first zero also exceeds beta.
5. Higher first zeros exceed beta; explicit l=0,2,3 evaluations remove the remaining possibilities. The corresponding alpha assertion and a common nearby nonresonant interval follow.

### Synchronous pole appendix Sections 1–2

1. The companion theorem explicitly excludes the critical detunings and is used only for its analytic foundations, not as the target conclusion.
2. Its duplicated denominator isolation agrees with the independently checked complete isolation appendix; nonparallel equal-window geometry and physical normalization are unchanged.

### Synchronous pole appendix Section 3, equations (3.1)–(3.3)

1. The real degree-one basis is orthonormal for physical area, giving exactly Pi1=E E*.
2. Subtracting gamma_R Pi1 leaves multipliers -tau1 in degree one and b_l in other degrees. The adjacent-order recurrences give a uniform L2-bounded remainder relative to B0.
3. The PV coefficient for the interior Laplace DtN is 1/(2pi); after symmetrization and B0=2 Lambda_int+1/R, the double-integral coefficient is again 1/(2pi).
4. The exterior-aperture annulus gives ||h||2²<=C epsilon q0. Absorbing the bounded remainder yields uniform coercivity of A_R on the stated closed support space.

### Synchronous pole appendix Section 4, equations (4.1)–(4.6)

1. Finite-rank elimination away from R* gives (sigma I+M)t=b and E*h=sigma t.
2. At the pole, the interior formula has trace sigma E t+(I-Pi1)h=h and resonant normal derivative E t, so it provides the compatibility and exact matching directly.
3. For v=S E c, a(v,v)=conjugate(c* M c); Im A=-J and the nonvanishing of E c on open windows give Im(c* M c)>0 for c!=0.
4. Thus the effective matrix is invertible for real sigma. Matched traces/normal derivatives reconstruct the exact finite-energy screen field with the prescribed incident wave.
5. The simple Bessel zero gives sigma=(R-R*)+O((R-R*)²).

### Synchronous pole appendix Section 5

1. The coercive variational estimate gives epsilon³ energy, epsilon² L2 norm and epsilon³ L1 norm for bounded smooth loads.
2. Physical rescaling h=epsilon H gives principal energy epsilon³ and an L2-remainder of size epsilon⁴. Uniform fractional-kernel comparison, tail cutoff, weak testing and separated windows justify the flat limit.
3. Contraction followed by mollification identifies the supported H^(1/2) disk space without imposing an additional edge trace.
4. Uniqueness of the disk problem gives integral moments and bounded total variation; physical-area limits produce M/epsilon³->kappa V V^T and b/epsilon³->kappa Vg.

### Synchronous pole appendix Section 6

1. On its explicitly nondegenerate detuning set the limiting matrix is invertible.
2. The effective-load transformation is real invertible, so the imaginary cross product is multiplied by its nonzero determinant and remains nonzero.
3. The stated t0, A0 and W0 constants follow from the exact physical-area formula; compact inner-kernel convergence is uniform in each fixed derivative.

### Synchronous pole appendix Section 7

1. The phase residual is exactly the displayed scalar multiple of mu1 tau(mu2)-mu2 tau(mu1).
2. The two angular projections have image containing a neighborhood of zero; if the bracket vanished, analyticity would force tau to be linear, contradicting its nonzero constant harmonic.
3. The resonant term cancels exactly. Uniform convergence yields the ray and the first-exit contradiction; the fixed-screen convergence then preserves it with thickness chosen last.

### Synchronous pole appendix Section 8

1. Reflection in P gives exact normal-planar separation.
2. A center-vanishing smooth load has local scale epsilon, so h=epsilon² H and bilinear moments scale epsilon⁵.
3. Disk rotational invariance gives the common positive kappa1 and zero mixed coordinate moment. The physical gradient of e_n has factor sqrt(C*)/R*.
4. Complex bilinear symmetry and oddness remove the even incident part in b_n, yielding the stated c5,b5 and the bounded noncritical normal-mode limit.
5. The text correctly does not extend its epsilon³ residual into the dark scale.

### Synchronous pole appendix Sections 9–10

1. The smooth positive outgoing imaginary DtN kernel acts continuously on the normalized trace measures in its quadratic form, giving epsilon⁶ radiative scaling.
2. Positive harmonic weights imply strict positivity on a nonzero two-point atomic distribution, hence on every nonzero planar load.
3. The real leading shift and imaginary width are correctly distinguished; references to other routes in the scope discussion are not used to close an omitted arrow.

### Physical screen/thickening appendix Section 1

1. At a fixed nonresonant radius, spherical Poisson maps have the displayed normal multipliers with normals consistently increasing in radius.
2. The Hankel Wronskian excludes positive-real outgoing-denominator zeros. Recurrences give B_k=B0+bounded L2 remainder.
3. The exact Laplace interface form, including both factors from Kelvin transform and symmetrization, is consistent with 2|D| in the subsequent flat limit.

### Physical screen/thickening appendix Section 2

1. The aperture variational equation imposes exact normal matching on open windows and matching zero Dirichlet traces on the screen.
2. Joining the two fields with common trace gives H1 locally; weak matching yields Helmholtz off the screen, the original incident plane wave and an outgoing remainder.
3. The support-annulus estimate permits Lax–Milgram and gives q0(h)<=C epsilon³, ||h||2²<=C epsilon⁴.
4. Uniqueness uses outgoing flux, Rellich and continuation on the connected screen complement, rather than an interior nonresonant uniqueness assumption alone.

### Physical screen/thickening appendix Section 3

1. Rescaled fractional energy and L2 estimates bound H_epsilon in H^(1/2)(R²); zero-extension tails outside radius M cost O(1/M).
2. Local kernel errors are controlled relative to the fractional seminorm. Weak testing and tails give the flat form with coefficient 1/(2pi), i.e. 2|D|.
3. Separated-window terms, far-sphere terms and the L2-bounded operator remainder vanish after division by epsilon³.
4. The real disk solution has positive kappa because its energy equals its nonzero load pairing.
5. Weak moments plus L1 control and smooth compact interior kernels give every C^m epsilon^-3 transmission limit at fixed R.

### Physical screen/thickening appendix Section 4

1. The first j1 pole is isolated by the radial eigenvalue comparison. Exterior g_R remains smooth there and has the correct Wronskian sign.
2. If g_R had constant phase, its rotated imaginary field would have zero Cauchy data. Zero extension and harmonic lift imply continuation to zero, contradicted by a fixed-plane-wave sequence at infinity.
3. Complex-independent values persist after making the directions nonparallel.
4. Removing the degree-one Poisson pole leaves a uniformly smooth inner remainder. The resulting degree-one field has an invertible real derivative on the chosen transverse plane near zero.

### Physical screen/thickening appendix Section 5

1. A small transverse disk has a positive derivative singular-value bound and nonzero boundary winding.
2. Sequentially fixing nonresonant R and then small epsilon transfers the C1 tolerance to the exact screen field.
3. The comparison scalar is spatially constant and nonzero, so it preserves zeros and winding without changing the underlying physical incident specification.

### Physical screen/thickening appendix Section 6, geometry

1. Disjoint disk closures give the stated sign of F=f1 f2 and nonzero gradient on F=0.
2. The flat function q is smooth; the defining solid has nonzero radial or angular gradient at every boundary point, so its compact boundary is smooth and one-sided.
3. The solid contains the screen and lies in its shrinking neighborhood. Its radial-interval structure and surviving window cones prove connectedness of the full exterior.
4. Fixed inner compact sets remain in that exterior for sufficiently small thickness.

### Physical screen/thickening appendix Section 6, energy-space convergence

1. Weak H1 limits retain zero trace on the fixed screen.
2. Logarithmic transverse cutoffs around smooth edge curves have vanishing gradient-square integral. Bounded H1 truncation controls the product error, so edge neighborhoods can be removed.
3. On remaining smooth screen pieces the zero trace permits the normal Hardy inequality. A strip cutoff has vanishing H1 error by absolute continuity.
4. A finite cover, partition of unity and diagonal choice yield recovery functions vanishing near the whole screen, hence belonging to V_eta for all sufficiently small eta.

### Physical screen/thickening appendix Section 7, outgoing form and solvability

1. The finite Hankel polynomial and its ODE recurrence yield positive A_lj, Re t_l in [-(l+1)/L,-1/L], and Im t_l=k/Q_l in (0,k].
2. These imply DtN boundedness H^(1/2)->H^(-1/2) and the displayed obstacle-independent Garding inequality.
3. The common variational form describes the exact solid and screen problems on their closed H1 subspaces; the density construction prevents an extra edge condition.
4. A shifted coercive operator and compact L2 embedding give Fredholm solvability; outgoing flux and connected-complement continuation give uniqueness.

### Physical screen/thickening appendix Section 7, convergence

1. If solution norms were unbounded, normalized solutions would have a weak H1/strong L2 limit in V0. Recovery tests give the zero homogeneous screen solution; Garding then contradicts unit norm.
2. For bounded solutions, recovery tests identify every limit with the unique screen field.
3. For a recovery approximation v_eta to that field, the difference equation for e_eta and strong L2 convergence make Garding imply strong H1 convergence.
4. Nested cutoffs in fixed balls away from the screen permit elliptic regularity and Sobolev embedding to yield all C^m limits. No boundary regularity at a screen edge is used.

### Physical screen/thickening appendix Section 8 and source/scope audit

1. Thickness selected after R and epsilon transfers the field and transverse-derivative tolerances to a smooth physical obstacle.
2. The resulting local vortex and phase period are consequences of winding and the real implicit function theorem; no additional whole-zero surface is constructed.
3. For the current target, only the proved fixed-screen convergence is imported, and it preserves the positive minimum on each chosen compact ray segment.
4. The source audit treats screen/resonator papers as background where stated, does not import their unrelated uniqueness or width theorems, and does not use historical status labels as premises.

## Reference checks

### Primary-source audit: Spherical functions; main Lemma 4.1 and pole/transfer appendices

DLMF uses integer spherical order n, ordinary order n+1/2, and outgoing h^(1). Its fixed nonzero argument, positive-real large-order regime matches the proof. The spherical definitions and derivative/order recurrences give the displayed signs and adjacent ratios. Uniformity on compact positive kR intervals is supplied by the proof's explicit series bounds, not by an unproved high-frequency substitution.

- [Primary source 1](https://dlmf.nist.gov/10.47)
- [Primary source 2](https://dlmf.nist.gov/10.51)
- [Primary source 3](https://dlmf.nist.gov/10.19)

### Primary-source audit: Sobolev spaces, energy and regularity; physical appendix Sections 4, 6–7

Thm 2.10 and Cor 2.11 give harmonic analyticity and continuation; the Helmholtz lift e^(kt)u is harmonic. Ch.3 supplies trace and compactness; Thm3.49 applies to the smooth bounded outer ball. Thms4.30–4.31 require smooth domains and zero Sobolev boundary trace. For interior estimates, chi u lies in H1_0 of a fixed smooth inner ball and -Delta(chi u)=k²chi u-2 grad chi dot grad u-u Delta chi. Nested cutoffs and these estimates give the required bootstrap; Thm4.28 is the direct interior locator. Thus the citation wording is imprecise about the direct locator but creates no invalid application or missing mathematical arrow.

- [Primary source 1](https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf)

### Primary-source audit: Scattering and topological conventions; homogeneous uniqueness in both screen formulations

The proof of Proposition1, printed page3, invokes equality outside an enclosing ball from equal far fields by Rellich and then analytic continuation. Here the homogeneous outgoing field has zero flux, hence zero far field, and solves Helmholtz off the screen or solid. Continuation applies on the explicitly connected complement. The paper's separate small-volume uniqueness assertion is not imported.

- [Primary source 1](https://www.math.purdue.edu/~stefanov/publications/obst.pdf)

### Primary-source audit: Screen literature checked without substituting a different problem

The primary paper studies planar sound-soft/sound-hard screens and boundary integral operators in fractional Sobolev spaces. The submission expressly treats it as background and proves the curved shrinking-window and smooth-thickening limits internally. Its planar assumptions are not silently transferred to the spherical screen.

- [Primary source 1](https://arxiv.org/pdf/1407.6863)

### Primary-source audit: Gadyl'shin list and Duyckaerts–Martinez resonator manuscript

The publication list and linked nine-page primary manuscript were opened successfully. The proof itself excludes these works from its dependency chain. Therefore there is no external theorem assertion requiring an arXiv theorem match here.

- [Primary source 1](https://gadylshin.narod.ru/publications.html)
- [Primary source 2](https://cris.unibo.it/retrieve/e1dcb338-9216-7715-e053-1705fe0a6cc9/DuMa2016-165.pdf)

## Reproducibility and artifacts

Read the exact submitted markdown in displayed order alongside the sequential record above and the two independent component reports. Reproduce the named source checks from reference_checks.json and the raw arXiv query log; the unrelated search hits are explicitly not imported. The DLMF TeX content endpoints were unsupported by the web fetcher, so the successfully opened official HTML equations were used instead.

The verification is symbolic. There are no numerical computational claims, executable mathematical experiments, or Lean proof claims. No runtime, package, browser, or library was installed or replaced.

The machine-readable verdict is verification.json. The same result is persisted in the run's verification_reports memory channel. statement_checks and reference_checks contain all sequential and source findings; failed_checks records that none were detected. STATE_DELTA.json records an audit-only result with no canonical mutations. DEPENDENCY_GRAPH.mmd describes the proof dependencies. CHECKSUMS.sha256 covers the generated files, excluding itself.

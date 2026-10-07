# Sequential verification audit

Run: 20260918T061502Z_7fb02906fd88

RH_MODE = AUDIT_RH. All mathematical roles use the configured gpt-6-astra / ultra. Allowed mathematical evidence is the user-supplied statement and proof. No historical verdict is a premise.

The proof was read and checked in its written order. Forward references to Appendix F were tracked and resolved when its text was reached. The following is a record of the deductions checked, not a replacement candidate proof.

## Statement: hypothesis and scope extraction

- Spatial dimension is three (sphere S^2, 4pi fundamental solution and three-dimensional divergence). k>0; the same unit coefficient incident plane is used in U_D and V.
- D is bounded, smooth, radial, contains the origin, and G is connected; nu points into G; x dot nu>=a0>0; R=max_Gamma |x|.
- e solves homogeneous Helmholtz in all of G, is outgoing and smooth up to Gamma. q and G1 are whole L2 boundary norms, not samples.
- K is compact in G and separated from Gamma by delta>0; A is the full boundary area.
- In B, V=p_d+s with s outgoing, homogeneous in all G, smooth up to the whole Gamma; U_D is the actual total Dirichlet solution for the same plane.
- In C, k=1,d=e3 and all coefficient intervals are exactly those in the supplied statement; Gamma_a is the old wall, Sigma_b the target.

Scope: Supporting all-mode field bound only. No physical pair, zero wall, coupled right inverse, general uniqueness, or numerical certificate is asserted.

Critical errors: 0. Gaps: 0.

## Dependencies and domain discipline

- The use of Appendix F is a forward dependency, not a premise accepted from a historical verdict. Its fixed-domain assertions remain subject to the later sequential audit.
- Only the outgoing/existence/smoothness components are required for A--C; frequency analyticity is nevertheless audited because it is part of the submitted proof.

Critical errors: 0. Gaps: 0.

## Section 1: definition of Q and divergence identity (3)

- The x-gradient term and -x energy term give -|grad e|^2+3k^2|e|^2 in dimension 3.
- The 2 Re(conjugate(e) grad e) term gives 2|grad e|^2-2k^2|e|^2.
- The 2 Re(ikr conjugate(e) grad e) term equals -2kr Im(conjugate(e) grad e); its divergence is -2k Im(conjugate(e)e_r) because the other imaginary terms vanish by real k and homogeneous Helmholtz.
- Adding these terms gives |e_r-ike|^2+|grad_tan^r e|^2. The origin lies inside D, so r has no singularity in the integration region.

Critical errors: 0. Gaps: 0.

## Section 1: outer sphere flux and boundary sign

- On S_L, x dot grad(conjugate(e))=L conjugate(e_r), giving exactly the displayed Q dot radial-normal expression.
- Conditional on the Appendix F outgoing expansion, e_r-ike and the physical tangential gradient are O(L^-2); Re(conjugate(e)e_r)=O(L^-3), since the leading ik|F|^2/L^2 is purely imaginary.
- Multiplication by surface area O(L^2) makes the total sphere flux O(L^-1).
- The inner outward normal of the truncated exterior is -nu. Thus nonnegative volume divergence implies integral_Gamma Q dot nu <= integral_S_L Q dot radial-normal; passing to infinity yields <=0. This does not apply outgoing radiation to the incident plane.

Critical errors: 0. Gaps: 0.

## Section 2: boundary decomposition and weighted quadratic inequality

- Writing grad e=h nu+grad_Gamma g gives a|h|^2-a|grad_Gamma g|^2+ak^2|g|^2 and the stated complex cross term exactly.
- The boundary inequality yields H^2 <= integral a|grad_Gamma g|^2 - integral ak^2|g|^2 -2 Re integral cross*h; discarding the nonpositive mass term and applying weighted Cauchy--Schwarz gives H^2 <= R G1^2+2 B0 H.
- a>=a0>0, |x_T|<=R and |1+ikr|<=1+kR imply B0 <= [R G1+(1+kR)q]/sqrt(a0).
- H<=B0+sqrt(B0^2+R G1^2)<=2B0+sqrt(R)G1, and sqrt(a0)||h||<=H; substituting gives the exact stated C1 and C0.

Critical errors: 0. Gaps: 0.

## Section 3: Green representation (4) and estimate (2)

- For (Delta+k^2)Phi=-delta and inner normal -nu, Green's identity gives e=integral_Gamma(g partial_nu Phi-Phi h).
- The outer Green term vanishes for the two outgoing fields: their leading radial ik terms cancel and the remaining integral tends to zero.
- |Phi|<=1/(4pi delta) and |partial_nu_y Phi|<=(k/delta+1/delta^2)/(4pi) follow by differentiating exp(ik distance)/distance and using unit normal.
- Boundary L1 norms are at most sqrt(A) times L2 norms. Applying (1) and taking the supremum over K gives (2) for the full field.

Critical errors: 0. Gaps: 0.

## Section 3: trial field feedback and target consequences

- U_D-p_d and s are outgoing; therefore e=U_D-(p_d+s) is outgoing and homogeneous on all G, and e|Gamma=-V|Gamma on the whole boundary.
- The fixed-obstacle existence and boundary smoothness needed for U_D are delegated to Appendix F and later checked.
- For any target covered by (2), U_D=V+e yields |U_D(x)|>=|V(x)|-B and sup|U_D|<=sup|V|+B. Smallness cannot imply a zero wall.

Critical errors: 0. Gaps: 0.

## Section 3: distributional zero-extension source identities

- Against a compactly supported test phi, Green's identity with n_G=-nu gives integral_Gamma(partial_nu V*phi - V partial_nu phi).
- The divergence of V nu delta_Gamma pairs as -integral_Gamma V partial_nu phi, so the displayed V source sign is correct.
- Replacing V by e with trace -V reverses only the double-layer term. Adding gives partial_nu U_D delta_Gamma, since the total Dirichlet trace is zero.
- No volume singularity from interior sources survives multiplication by the exterior indicator.

Critical errors: 0. Gaps: 0.

## Section 4: Legendre bounds and radius/log-gradient constants

- The Laplace integral identity expands to the Legendre generating function; the integrand modulus is <=1 for mu in [-1,1], hence |P_l|<=1.
- P'_(j+1)-P'_(j-1)=(2j+1)P_j telescopes, with P'_1=1, to |P'_l|<=l(l+1)/2.
- The sum of four absolute a_l bounds is 28/25, giving rmin and Rmax.
- The sum (7/25)(1+3+6+10)=28/5=M bounds |partial_theta log r_a| and hence the spherical log-gradient for the axisymmetric graph.

Critical errors: 0. Gaps: 0.

## Section 4: radial normals, area, analyticity and admissibility

- For x=rho omega, nu=(omega-grad_S2 log rho)/sqrt(1+|grad_S2 log rho|^2); therefore x dot nu=rho/sqrt(1+|grad_S2 log rho|^2).
- The surface element is rho^2 sqrt(1+|grad_S2 log rho|^2) domega; rmin, Rmax and M give astar and Astar exactly.
- The exponential of a polynomial in omega dot e3 is analytic on the entire sphere, including the poles. Positive radial graphs are embedded spheres; their open radial interiors contain the origin.
- Radial outward paths connect every exterior point to a larger obstacle-free sphere, so both exteriors are connected.
- The b-coefficient bounds give r_b-r_a >=1+(1/4)exp(-8/5)=gamma>0. Compactness and continuity imply compact containment.

Critical errors: 0. Gaps: 0.

## Section 4: actual Euclidean separation and monotone substitution

- For x=r_b(theta)theta, y=r_a(omega)omega and s=|x-y|, both radii are >=rmin. Normalizing vectors and using the reverse triangle inequality gives |theta-omega|<=2s/rmin.
- The spherical geodesic distance is 2arcsin(|theta-omega|/2)<=pi|theta-omega|/2, hence <=pi s/rmin.
- The bound |grad_S2 rho|<=Rmax M gives |r_a(theta)-r_a(omega)|<=pi Rmax M s/rmin.
- gamma<=r_b(theta)-r_a(theta)<=s+|r_a(omega)-r_a(theta)| gives s>=deltastar. Taking the infimum is valid on the full compact surfaces.
- Each factor in the right sides of (1)--(2) increases when R,A increase or a0,delta decrease, so the claimed uniform constants follow.

Critical errors: 0. Gaps: 0.

## Section 5: downstream use and stopping boundary

- The estimates apply only when full trace norms are rigorously bounded for an exact outgoing trial field.
- Search performance, sampled norms and floating-point experiments are expressly not mathematical premises or certificates in this theorem; the proof supplies no coupled inverse or attained residual zero.
- The statement that numerical searches found particular defects is contextual and not used as evidence for A--C. It is not independently certified here.
- The original physical problem remains unresolved; no conclusion outside the supporting estimate is accepted.

Critical errors: 0. Gaps: 0.

## Appendix F: fixed domain, trace and compactness

- For a smooth fixed obstacle and enclosing sphere, a finite chart extension and partition of unity give a bounded H1 extension to a fixed cube.
- Fourier truncation on that cube gives a compact L2 embedding, since the high-frequency squared L2 norm is at most M^-2 times the H1 norm squared.
- The trace to H^(1/2) and spherical harmonic trace norms are the usual local trace/Fourier construction on a fixed smooth surface. No estimate for a moving chart family is used.

Critical errors: 0. Gaps: 0.

## Appendix F: coercivity of the reference form and connectedness

- The weights (l+1)/R are equivalent to the outer H^(1/2) trace weights, so the upper form bound follows from the trace bound.
- For a normalized sequence with reference energy tending to zero, compactness supplies an L2 limit. Its weak gradient is zero; connectedness makes it constant. The traces converge weakly to the trace of that constant and tend strongly to zero in the controlled norm, forcing the constant to be zero. Strong L2 convergence together with the vanishing gradients contradicts H1 normalization.
- X is connected because exterior paths can be rerouted inside the obstacle-free spherical collar. The empty-obstacle case is the connected ball.

Critical errors: 0. Gaps: 0.

## Appendix F: radial outgoing h_l formula and B_l factorization

- Substitution of exp(iz) times a finite inverse-power polynomial into the spherical radial ODE gives the displayed coefficients i^(j-l-1)(l+j)!/[2^j j!(l-j)!]; l=0 gives -i exp(iz)/z.
- Factoring the highest inverse power, whose coefficient is -i(2l-1)!!, and setting m=l-j gives exactly (-iz)^m/m! times product 2(l-h)/(2l-h). The l=0 convention is consistent.

Critical errors: 0. Gaps: 0.

## Appendix F: large-order B_l estimates and derivatives

- Each product factor is 1-h/(2l-h), lies in [0,1], and its deficit is at most h/l; summing deficits proves the stated m(m-1)/(2l) bound for m<=l.
- For m>l, the omitted exponential coefficient has deficit 1<=m^2/l (l>=1). Summing the convergent majorant sum m^2 M^m/m! gives B_l-exp(-iz)=O_M(1/l).
- Applying this bound on the larger disk and Cauchy's formula proves any fixed derivative bound. exp(-iz) has modulus bounded away from zero on compact complex disks, so B'_l/B_l=-i+O_M(1/l) for all sufficiently large l.

Critical errors: 0. Gaps: 0.

## Appendix F: real-axis nonvanishing and analytic DtN

- Writing h_l=j_l+i y_l, the Wronskian j_l y'_l-j'_l y_l=1/z^2 follows from the radial ODE and the normalization fixed by the explicit outgoing formula; hence h_l has no positive real zero.
- For the finitely many remaining l, nonzero denominators persist in a common small neighborhood of k. The B_l estimate treats every higher l uniformly.
- Logarithmic differentiation gives T_lambda,l=-(l+1)/R+lambda[i+B'_l(lambda R)/B_l(lambda R)].
- Uniform analytic diagonal bounds give operator-norm analyticity from H^(1/2) to H^(-1/2). The O(1/l) difference entries have operator tail O((l+1)^-2), because the two Sobolev exponents differ by one. Thus the difference from the Laplace reference DtN is compact.
- The alternate pointer to an amplitude identity in section5 is not needed: the displayed Wronskian argument independently supplies nonvanishing.

Critical errors: 0. Gaps: 0.

## Appendix F: compact perturbation and Fredholm alternative

- After using the coercive reference form for the Riesz identification, the -lambda^2 volume term is compact through the compact H1-to-L2 embedding.
- The boundary difference is compact through the bounded trace, compact DtN difference, and trace dual.
- For I plus compact, the kernel is finite-dimensional; otherwise an orthonormal kernel sequence would contradict compactness. The same compactness argument on the orthogonal complement proves a lower bound and a closed range. Applying it to the adjoint identifies the cokernel.
- Finite-rank approximation yields index zero, so injectivity at real k suffices for invertibility. This is a fixed-domain argument, with no uniform moving inverse.

Critical errors: 0. Gaps: 0.

## Appendix F: real-frequency kernel uniqueness

- Taking the imaginary part of the kernel's variational equation gives Im<T_k phi,phi>=0.
- The Wronskian and logarithmic derivative yield Im T_k,l=k Im(h'_l/h_l)=1/[k R^2 |h_l(kR)|^2]>0. The convergent nonnegative sum therefore forces every spherical trace coefficient to vanish.
- The variational equation also supplies the weak outer normal derivative T_k phi. Matching it to the outgoing extension makes a weak Helmholtz solution across the artificial sphere; phi=0 gives a zero outgoing exterior and hence a zero collar by local analyticity.
- For a Helmholtz solution v, exp(kt)v is harmonic in one additional real variable; harmonic regularity and derivative estimates give real analyticity. Unique continuation on the connected exterior then forces v=0.

Critical errors: 0. Gaps: 0.

## Appendix F: total-field existence and analytic inverse

- The local Neumann series around the bounded inverse a_k gives analytic a_lambda^-1; no global nonresonance condition is imposed.
- The right side <partial_r p_lambda-T_lambda p_lambda,gamma w> implements partial_r(U_lambda-p_lambda)=T_lambda(U_lambda-p_lambda) at S_R, while membership in V imposes the whole inner zero trace.
- Combining the variational solution with its outgoing series constructs the physical solution; the preceding uniqueness identifies it with U_D at lambda=k.
- The incident plane is used in its standard Helmholtz meaning, with d the prescribed unit propagation direction; its coefficient is exactly one.

Critical errors: 0. Gaps: 0.

## Appendix F: fixed-boundary regularity and parameter dependence

- In flattened smooth boundary charts with homogeneous Dirichlet trace, tangential difference quotients give the tangential derivatives, and ellipticity expresses the second normal derivative through controlled terms.
- Cutoffs and successively smaller charts support iteration to every finite Sobolev order; interior charts use the corresponding interior estimate.
- The smooth fixed chart coefficients and parameter bounded near k allow local uniform constants. Cauchy integration of the analytic H1 family, together with those estimates, gives analytic dependence in each required higher local Sobolev space.
- These facts provide the smooth Cauchy data needed by the multiplier and representation. They assert nothing about a moving obstacle inverse.

Critical errors: 0. Gaps: 0.

## Appendix F: genuine outgoing series, far field and differentiated remainder

- For real k, angular harmonic projections solve the displayed radial ODE; the outgoing condition removes the incoming radial solution. Thus the full series represents the actual outgoing field, not a truncation.
- The large-l B_l formula bounds 1/h_l(lambda R) by a fixed constant times |lambda R|^(l+1)/(2l-1)!!, uniformly in a sufficiently small complex neighborhood of k. This factorial decay dominates every fixed angular derivative weight.
- To check interchange with the far-field limit, choose r0>R. After removal of exp(i lambda r), the absolute radial polynomial coefficient sum at r0, divided by |h_l(lambda R)|, is bounded by C(R/r0)^(l+1). Angular/radial derivatives add at most fixed powers of l.
- For r>=r0, all terms with j>=1 acquire a factor r0/r compared with their bound at r0. Summation against the trace coefficients proves e=exp(ikr)[F/r+O(r^-2)] with angular derivatives and a phase-removed radial remainder derivative O(r^-3).
- The far-field coefficients are nonzero scalar multiples of the outgoing expansion coefficients. Zero full far field forces all of them to vanish, and unique continuation gives the claimed Rellich implication.
- This resolves the forward outgoing and smoothness dependencies of Sections 1 and 3 without relying on an external theorem or an interior Dirichlet inverse.

Critical errors: 0. Gaps: 0.

## External-reference inventory

The proof imports no external-paper theorem. Morawetz literature is contextual, and Appendix F is supplied proof text. Therefore the conditional arXiv theorem-search requirement has no cited-paper target. The reference to an alternative amplitude identity in an absent section is unused because the Wronskian proof is present.

Optional independent corroboration: the outgoing finite-sum formula agrees with [NIST DLMF 10.49.1 and 10.49.6](https://dlmf.nist.gov/10.49#E6), and the Wronskian normalization agrees with [NIST DLMF 10.50.1](https://dlmf.nist.gov/10.50#E1). These references do not replace the direct derivations checked above. Direct .tex downloads were unsupported by the web tool; the HTML formulas were read successfully.

## Dependency and scope adjudication

Two independent reviewers reconstructed the core calculation and Appendix F separately. The verifier also reconstructed those arguments; agreement itself is not evidence. No open dependency remains within the stated supporting theorem.

The physical incident plane is the prescribed Helmholtz plane, whose propagation direction has the usual unit-direction meaning. The target-correction wording expresses U_D = V + e; it does not assert e is nonzero for every allowed V. For V = U_D, e vanishes, consistently with all bounds.

Whole boundary norms remain essential. Sampled residuals, ring quadrature, floating arithmetic, search history and the original full problem have not been certified. The first open arrow outside this theorem is the production of a useful rigorously controlled near-root of the exact full trace map.


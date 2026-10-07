# Independent audit of the physical second-order realization

Run: `20260908T223900Z_982211459ab4`  
Role: physical-proof auditor; `RH_MODE=AUDIT_RH`  
History visibility: the supplied root task packet and the isolated verification workspace only.  
Terminal verdict for this bounded implication: `PROVED`.

## Audited statement and dependency boundary

Assume the canonical first-order construction and the curved proof's Sections 2–4 supply the following exact objects: the entire Helmholtz field U0, real analytic real functions f_R and h_R, the common field W_p=p+V_p with V_p smooth and outgoing on r>=a, and Z=v2+Zs with v2 entire and Zs smooth and outgoing on r>=a. Their traces satisfy

    W_p(R) = -kappa_R Psi f_R,
    Z(R) + f_R partial_r W_p(R) + kappa_R Psi h_R = 0,

at both R=a,b. The base radii are positive simple zeros of j1, with a<b. This bounded audit verifies the physical implication from those hypotheses, including the genuine moving obstacles and both polynomial incident paths. It does not independently certify the canonical infinite inverse, radial construction, or externally cited paper; those are assigned to the root auditor. No prior status or collaborator verdict is used as mathematical evidence.

The conclusion verified here is that g_R=h_R+f_R+f_R^2/R gives smooth strictly nested radial obstacles for sufficiently small real epsilon and gives full complex scattered far-field difference O(|epsilon|^3) in each fixed C^m norm for both

    (1-epsilon)U0 + epsilon p + epsilon^2 v2,
    (1-epsilon)U0 + epsilon p + epsilon^2(1-epsilon)v2.

## Sequential check: main proof Section 5

1. The displayed g_R is real analytic and real, because its summands have those properties and R is fixed and nonzero.
2. The base total field is U0 for either sphere, since its Dirichlet trace is zero and the zero scattered field is outgoing. Exterior Dirichlet uniqueness excludes any additional scattered field.
3. The first incident coefficient is p-U0. The candidate W=W_p-U0 has this incident coefficient and the required trace -kappa_R Psi f_R, since U0(R)=0.
4. For a radial graph with coefficients f and g, the second boundary coefficient is Z+f partial_r W+g partial_r U0+(f^2/2)partial_r^2 U0. There is no angular Taylor term for evaluation at a fixed direction theta.
5. The spherical Bessel equation at a j1 zero gives partial_r^2 U0(R)=-2 kappa_R Psi/R. Thus the preceding equation becomes Z+f partial_r W+kappa_R Psi(g-f^2/R)=0, exactly the stated equation.
6. Since partial_r W=partial_r W_p-kappa_R Psi, substituting g=h+f+f^2/R reduces it to the constructed trace equation Z+Q+kappa_R Psi h=0. Every sign and the factor 1/2 agree with the convention that Z and g are epsilon^2 coefficients, rather than unscaled second derivatives.
7. For each obstacle, subtracting the constructed and actual first coefficients leaves an outgoing homogeneous Helmholtz field with zero Dirichlet trace. The same holds for second coefficients once the first coefficients have been identified. Outgoing Dirichlet uniqueness therefore identifies the common V_p and common Zs as the genuine scattered Taylor coefficients.
8. This use of uniqueness requires the actual coefficients to exist and be smooth up to the base boundary. The fixed-domain and collar arguments checked below supply that fact, without evaluating a formal outgoing field inside its original base sphere.
9. The quadratic and endpoint-preserving cubic incidences have the same coefficients through degree two. The cubic coefficient is -v2 and is accounted for explicitly below; it is not set to zero.

## Sequential check: PHYSICAL_TWO_JET_EQUIVALENCE_FROZEN, Sections 2–4

1. With h_l=j_l+i y_l and radius S>0, the positive finite formula for |h_l(S)|^2 has nonzero positive value. Its logarithmic derivative is a weighted mean of -(m+1)/S, giving -(l+1)/S <= Re lambda_l <= -1/S. The Wronskian gives Im lambda_l=1/(S^2|h_l(S)|^2)>0; the m=0 term yields Im lambda_l<=1. Consequently lambda_l=O(l+1), which gives the stated H^(1/2) to H^(-1/2) bound.
2. The total-field form has the correct signs: integrating the physical Helmholtz equation by parts gives the outer term partial_r u-Tu, and matching to v plus an outgoing field gives partial_r v-Tv on the right.
3. On the closed subspace X with zero inner trace, adding twice the mass form gives real part at least ||u||_H1^2. Complex Lax–Milgram therefore applies. The removed mass form is compact by the compact H1 to L2 embedding on the bounded smooth annulus, so the original form is Fredholm of index zero.
4. A kernel element has zero outer Dirichlet trace: its form's imaginary part is minus a sum of strictly positive multipliers times squared trace coefficients. This sum is well defined; the imaginary multipliers are bounded and the trace is in L2. The variational equation then gives zero outer Neumann data. Radial uniqueness in a collar and unique continuation on the connected annulus imply that the element is zero. The base form is therefore invertible.
5. Arbitrary entire Helmholtz incidence has smooth fixed-sphere Cauchy data and hence defines the required bounded functional. No Herglotz norm and no bound on the illumination throughout real space are used.
6. The radial cutoff map is a diffeomorphism for one sufficiently small real parameter interval. If its output radius is rho, its determinant is (rho/r)^2 partial_r rho. Positivity of rho and partial_r rho follows from C1 closeness to the identity. Angular derivatives do not compromise this argument.
7. The pullback matrix is J DF^(-1) DF^(-T), with positive Jacobian J. It is real symmetric positive definite for real epsilon and is uniformly elliptic on a small fixed interval. The coefficients are smooth in epsilon in every fixed spatial norm.
8. The form varies smoothly in the X to X* operator norm. The convergent inverse Neumann series about epsilon=0 gives a smooth inverse on one interval, so smooth polynomial incident right sides give an H1 Taylor remainder O(|epsilon|^3).
9. Parameter Taylor coefficients have zero inner trace and solve the recursively differentiated elliptic equations. Their volume coefficients are smooth and vanish in a fixed outer collar. Smooth inner Dirichlet regularity and the independently checked gluing construction below give smooth coefficients up to both boundaries.
10. The material-to-Eulerian second coefficient is U2+f partial_r U1+g partial_r U0+(f^2/2)partial_r^2 U0. This is the coefficient of composing with the stated straight radial graph map; it is not the coefficient formula for a vector-field flow. The candidate fields are identified by actual Eulerian differentiation on compact subsets of the open base exterior and extend to the base boundary by this identity.
11. The outward-normal far-field formula has the correct sign. Green's representation for an outgoing exterior field with normal pointing out of the inner ball is the integral of w partial_n Phi-(partial_n w)Phi. Its far-field kernel is exp(-i xhat.y)/(4pi), yielding precisely the displayed formula.
12. Every fixed observation derivative of both far-field kernels is smooth on a compact product of spheres. Sobolev duality together with the DtN bound gives a bounded map H^(1/2)(S) to C^m(S^2), for every fixed m. Thus the H1 material Taylor remainder already suffices for the far-field remainder.

## Sequential check: FAR_FIELD_TOPOLOGY_ADDENDUM

1. The deformation vanishes on a fixed collar of the observation sphere, so there material and Eulerian difference quotients coincide.
2. The response to the additional linear incident coefficient is legitimately added using linearity and continuity of the deformed-domain inverse. The direct fixed-domain proof above supplies that continuity independently of the external attribution.
3. H1 convergence on that fixed collar gives H^(1/2) convergence of Dirichlet traces. For each nonzero parameter the remainder is outgoing, so its Neumann trace is exactly T applied to its Dirichlet trace.
4. The same smooth-kernel bound gives convergence in every fixed C^m norm. No estimate of moving-boundary normal derivatives is being inferred from H1 convergence, and no uniformity over all m is needed.

## Sequential check: COLLAR_AND_STRONG_TAYLOR_SUPPLEMENT

1. The harmonic ratio bound on S<=r<=S+eta is bounded by a constant times (S/r)^(l+1). Combining it with |h_l'/h_l|<=C(l+1) bounds the radial derivative. The integral of (S/r)^(2l+2) is at most S/(2l+1).
2. Harmonic orthogonality controls the function, radial-gradient, and angular-gradient contributions separately. The angular energy is l(l+1) times the squared radial factor; after integration all three contributions are at most C(l+1)|phi_lm|^2. This proves the stated H1 extension estimate from H^(1/2) traces by completion of finite sums.
3. The trace of the extension is the original trace. Its weak normal derivative equals Tphi by finite-sum integration by parts and the established Sobolev bounds.
4. On the artificial sphere, the variational problem gives partial_r u=T gamma u+partial_r v-T gamma v. The exterior field v+P_S(gamma u-gamma v) has matching Dirichlet and increasing-r normal derivatives. Interface terms therefore cancel in the distributional Helmholtz equation, and ordinary interior elliptic regularity gives smoothness across S. No nonlocal-boundary regularity theorem is required.
5. The coefficient equations A0u0=F0, A0u1=F1-A1u0, A0u2=-A1u1-A2u0 are correct for the linear incident source considered in that supplement. The curved addendum changes the last equation by adding L2, as required; the old zero quadratic source is not used for the new construction.
6. For the degree-two material polynomial p_epsilon, all interior coefficients through degree two in L_epsilon p_epsilon vanish. The residual forcing is O(|epsilon|^3) in every fixed spatial Sobolev norm because the fixed coefficients are smooth and the operator coefficients have Taylor remainders of that order in the requisite C^q norms.
7. The inner remainder has zero Dirichlet trace. Local elliptic estimates have constants uniform for small real epsilon by uniform ellipticity and bounded finite-order coefficient norms. In an outer collar, the outgoing extension retains the H1 remainder bound and solves the homogeneous equation across the artificial sphere. A finite patch cover and Sobolev embedding then give O(|epsilon|^3) in each fixed high spatial norm.
8. The proof's C2/o(epsilon^2) variant uses exactly two parameter derivatives and the same spatial regularity argument; a third derivative is not smuggled into that variant. This variant is not required by the two polynomial paths, but its stated local justification is consistent.
9. The supplement's Eulerian identity and g=h+f+f^2/R conversion agree with the main proof. Near S the coordinate map is the identity, so the incident coefficients of those Eulerian fields are exactly the coefficients of the prescribed incident path.

## Sequential check: CURVED_RIGHT_HAND_SIDE_ADDENDUM

1. For the quadratic path, (v0,v1,v2,v3)=(U0,p-U0,v2,0); for the cubic path the last entry is -v2. Each incident coefficient has smooth fixed-sphere Cauchy traces. The right-side functionals Lj are bounded in X*.
2. Multiplying the operator and material expansions gives A0u0=L0, A0u1=L1-A1u0, and A0u2=L2-A1u1-A2u0. The cubic L3 cannot contribute to these equations.
3. The actual remainder satisfies partial_r e-T gamma e=epsilon^3(partial_r v3-T gamma v3). This is zero for the quadratic path and generally nonzero for the cubic path; the supplied supplement states the correct distinction explicitly.
4. For the cubic path, the exterior extension epsilon^3 v3+P_S(gamma e-epsilon^3 gamma v3) has both the correct trace and normal derivative. Its H1 collar norm is O(|epsilon|^3) by the bounded Poisson extension and fixed smoothness of v3. Consequently the same gluing and elliptic estimates supply the strong remainder. The quadratic path is its v3=0 special case.
5. The scattered trace remainder is gamma e-epsilon^3 gamma v3, still O(|epsilon|^3) in H^(1/2). Applying the fixed bounded far-field map gives the claimed remainder in every fixed C^m norm for both paths.
6. The zero, first, and second scattered coefficients for the two obstacle families are respectively 0, V_p, and Zs. Subtracting the two expansions proves the asserted full complex far-field difference.
7. Positivity and strict ordering of both radii persist on a common sufficiently small interval because their coefficient functions are bounded and the base gap b-a is positive. Positive smooth radial graphs bound smooth star-shaped balls and have connected exteriors. No control at epsilon=1 is inferred. The cubic incident formula alone is exactly p at epsilon=1.

## Findings and first unsupported implication

Critical errors: none in the audited physical argument.  
Gaps: none in the audited physical argument.  
First unsupported implication: none within this bounded implication, once its explicitly listed formal-field hypotheses hold. The first-order and radial construction and external-source checks remain separate root-audit obligations; they are not treated as proved by this scoped result.

## Reproducibility and scope

This is an analytic reconstruction; no numerical computation or software-dependent mathematical claim is made. Reproduce it by following the supplied main Section 5, physical Sections 2–4, far-field addendum, collar supplement, and curved-right-hand-side addendum in their displayed order, with coefficients defined as coefficients of epsilon and epsilon^2. No package, runtime, Git branch, external state, or frozen source was changed. This audit proves no exact far-field equality at nonzero epsilon, no all-order construction, no endpoint graph admissibility, and no original coefficient-one plane counterexample.

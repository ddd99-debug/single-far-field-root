# Independent audit of Extension E and its closed spectral reduction

RH_MODE = AUDIT_RH.

Allowed history: only the supplied AGENTS.md, the three verification skills, and this run's prompt.md. No prior verdict or project history was used. This is a bounded mathematical audit for the root verifier; it does not write or replace verification.json.

## Scope and conclusion

I independently reconstructed Extension E in textual order, with the explicit A/F carrying text as dependencies. I also checked the closed spectral reduction in A section 9 and the particular ball-spectrum, shape-derivative, unique-continuation, and outgoing-expansion facts used by E. No critical error or logical gap was found in this bounded scope. No first unsupported implication was identified within Extension E.

This acceptance is scoped to the near-ball affine target theorem. It does not certify unrelated parts of A-C, global obstacle uniqueness, nonaffine target repair, or the original research problem. No computation or external-paper theorem is needed for the new E argument. The external spectral paper discussed in A section 10 is expressly not a carrying premise; the relevant derivative and reduction are proved in the supplied text.

## Hypotheses retained

Fix k > 0 and R = x_1/k, where x_1 is the first positive zero of j_1. The target is the actual Euclidean ellipsoid K_B = (I+B)B_R, with B real symmetric and sufficiently small in operator norm. The arbitrary bounded smooth obstacle D has connected exterior and closure disjoint from closure(K_B). The actual total field is U = exp(ik x dot d) + s for a coefficient-one plane and an outgoing scattered field. No symmetry, spectrum, size, or topology condition on D is used beyond the stated admissibility and connected exterior. The far-field comparison additionally assumes the union obstacle is admissible, as stated.

## Dependency checks before E

### A section 2: the entire ball eigenspace

At x_1, j_0 is nonzero and the recurrence gives j_2 = -j_0, j_3 = -5j_0/x_1, and j_4 = (1-35/x_1^2)j_0. Since x_1^2 < 30, none vanishes. The radial energy inequality excludes every angular degree at least 5. Regularity excludes the singular radial solution, and completeness of angular harmonics then leaves exactly the three degree-one coordinate harmonics. The ensuing positive spectral gap is a full Dirichlet gap, rather than a radial truncation assertion. These deductions supply precisely the three-dimensional base cluster needed by E.

### A section 5: the full first variation used by E

For the closed form c_B - k^2 m_B at B=0, the metric derivative at the normalized ball modes is the boundary bilinear form -integral (Hx dot nu) partial_n phi_i partial_n phi_j. This follows from the displayed divergence identity and the zero Dirichlet traces. Contracting the fourth spherical moment gives L(H) = -(2k^2/5)(2H + tr(H)I). Its coefficient is also checked by scalar scaling. The mass derivative is included because the differentiated expression is c_B-k^2m_B; it is not a derivative of the gradient form alone. Thus the derivative used for the actual generalized eigenvalues at a=1 has the claimed normalization.

### A section 9: exact closed complement and spectral count

At B_0=(s-1)I, c_B0=s times the reference gradient form and m_B0=s^3 times reference L2. Consequently the full eigenspace at lambda_s=k^2/s^2 is E=span(phi_1,phi_2,phi_3), and its fixed L2 complement is also the relevant mass-orthogonal complement. The supplied full gap gives an invertible restricted form Eperp -> (Eperp)*; its bound is uniform for s near 1. Small changes of B and lambda preserve this inverse by its norm-small Neumann perturbation.

The solved lifts phi_i+eta_i therefore give an exact Schur matrix. At any nearby eigenvalue the full eigenspace is isomorphic to its kernel: a zero moment vector would put an eigenfunction in the invertible complement, forcing it to vanish. Conversely a vector in the Schur kernel produces a solution against both E and its complement. This establishes the claimed equivalence without dropping any mode.

The expansion Q = L_s^c(Delta)-s^3 t I+O((|Delta|+|t|)^2) is valid. The derivatives of the lifts vanish from its linear term because their values lie in the solved complement. For the same reason partial_t Q is exactly the negative mass Gram of the lifts. In the stated O(g) range it is uniformly negative definite.

The min-max comparison with the scalar reference shape controls all eigenvalues by relative coefficient/mass bounds. Comparing the finite cluster and its immediate neighbors fixes its count at three; the same relative lower bound prevents arbitrarily high eigenvalues entering the bounded interval. It also gives t=O(g) when Delta=O(g).

The outgoing control equation supplies L_epsilon Delta=g H_epsilon+O(g^2), and both L_epsilon and L_s^c converge to the same L. Thus Q/g = H_epsilon-s^3(t/g)I+o(1), uniformly for bounded t/g. Since the eigenvalues of H_epsilon are exactly -1,0,1 and s tends to 1, the roots lie near those three distinct values of t/g. Strict monotonicity gives one root for each branch and the remaining two Schur eigenvalues do not vanish at that root. This correctly establishes simplicity and the claimed shifts. It does not require differentiable labels for an ordered multiple spectrum.

### A section 9 and F: simple eigenspace and exterior tools

If U has zero whole target trace, its target restriction lies in H0^1 and solves the eigenproblem. It cannot be zero throughout the target: analyticity-based unique continuation in the connected actual exterior would force U=0 everywhere, contradicting its coefficient-one plane plus O(1/r) behavior at infinity.

For a one-dimensional eigenspace, real coefficients give a real generator psi and U=c psi on the target. Then U-(c/conjugate(c))conjugate(U) vanishes first on the target interior and then throughout the exterior. No outgoing property of conjugate(U) is used. Evaluating the resulting plane identity along x=td at phases 0 and pi/2 forces the same constant to equal 1 and -1. This contradiction is valid.

F's unique continuation applies to every smooth Helmholtz solution on a connected open fluid domain, regardless of a boundary condition or radiation condition. Its full outgoing expansion with angular derivatives supplies L_n^j s=O(1/r) for the fixed finite derivative orders used below. These are exactly the versions required by E.

## Extension E, sequential reconstruction

### E: diagonalization and the fixed interval

For small enough norm(B), I+B is positive definite. An orthogonal eigenbasis (which can be chosen with positive orientation) gives positive axes a_i close to 1. Rotation changes d to another unit direction, and the later contradictions cover every unit direction. Thus diagonalization preserves the fixed-plane physical problem. The displayed forms det(a) sum a_i^-2 partial_i u partial_i v and det(a) uv are the exact Euclidean pullbacks. Reflection invariance and min-max continuity are applicable on the one fixed reference ball. The full gap fixes an interval I containing exactly the three continued cluster eigenvalues and no other possible k^2 eigenvalue.

### E: one branch in each parity sector

The three degree-one parity sectors contain one base eigenvector apiece. Removing that vector within its sector leaves the same kind of gap-controlled complement used in section 9. The fixed-space coefficient formulas are analytic in a and lambda, so the inverse and the normalized lift are at least C2 there. For real parameters the lift is real. Differentiating its scalar Schur value gives partial_lambda q_i=-m_a(psi_i,psi_i). The fixed nonzero phi_i moment and uniform positive mass coefficient bound keep this below a negative constant.

At a=1 the lift equals phi_i even when lambda varies in the small interval, so q_i=k^2-lambda and its endpoint signs are opposite. Continuity retains those signs for all axes sufficiently close to 1. Strict monotonicity gives a unique root, and the scalar implicit-function argument is justified by the nonzero derivative. The full cluster count is three, so these three sectors exhaust it; none of the other reflection sectors can contribute a hidden eigenvalue.

### E: exact multiplicity classification

Coordinate permutation sends a normalized parity-sector problem to its corresponding permuted problem. Uniqueness of its root therefore gives the asserted permutation covariance. With a_i=a_j, exchanging those axes forces lambda_i=lambda_j.

For general nearby axes put h=a_i-a_j and m=(a_i+a_j)/2. The identity f(h)=h integral_0^1 f'(th)dt is the fundamental theorem of calculus with the remaining parameters fixed. It produces a continuous factor c_ij. At the base point the derivative formula from section 5 yields

    D(lambda_i-lambda_j)[H]=-(4k^2/5)(H_ii-H_jj).

Along the h-path H_ii=1/2 and H_jj=-1/2, hence c_ij(1)=-4k^2/5, exactly as asserted. There are only three pairs, so one common smaller neighborhood keeps every c_ij nonzero. Consequently equal branch values are equivalent to equal corresponding axes. This is a local exact classification and does not invoke genericity or an approximate eigenvalue comparison.

### E: zero target trace and the simple/absent cases

Disjoint compact closures give a fluid neighborhood of the entire target. Thus the actual U is smooth through its boundary, and zero whole trace places its restriction in H0^1(K_B). Its nonzero restriction makes k^2 a genuine eigenvalue in I. A missing eigenvalue is impossible, and a simple eigenvalue is excluded by the already valid constant-phase contradiction. This covers all distinct-axis shapes and also the simple branch of a two-equal-axis shape.

### E: representation of the double branch

Assume a_1=a_2 differs from a_3 and k^2 equals the double branch. The multiplicity classification ensures the third branch differs. Reflection decomposition therefore shows every vector in the double eigenspace has zero third phi moment. Its first two moments determine it injectively by the invertible full complement; dimension two makes this map an isomorphism onto C2.

Rotations about e_3 preserve the ball, the equal-axis forms, the full span of the three phi_i, and its reference L2 complement. The moment map is equivariant because the first two phi_i rotate by the ordinary two-dimensional rotation matrices. Uniqueness of the complement solution extends this moment action to the entire eigenfunction, not just to its leading spherical component. The physical diagonal map commutes with these rotations. Differentiating the action twice therefore gives (L_n^2+1)u=0 on the physical target. Either convention for precomposition changes the sign of the infinitesimal generator but leaves this squared identity unchanged.

### E: extension of the annihilator on an arbitrary exterior

The rotation vector field has skew-symmetric linear coefficients, hence commutes with the Euclidean Laplacian. Therefore (L_n^2+1)U solves Helmholtz at every point of the original fluid domain. It vanishes in the target interior and is zero throughout the connected exterior by unique continuation. The reasoning is local in derivatives and imposes no invariance of D or of any fluid rotation orbit. No obstacle-boundary condition on derivatives is needed.

Since L_n is purely angular about the target center, the complete angular far-field expansion gives (L_n^2+1)s=O(1/r). Direct differentiation of p_d gives exactly

    (L_n^2+1)p_d = [1+ik(n cross(n cross x)) dot d
                       -k^2((n cross x) dot d)^2]p_d.

If d is parallel to n the bracket is identically 1. Otherwise n cross d is nonzero, so there is a unit v with (n cross v) dot d nonzero. On x=tv the bracket has a nonzero real quadratic coefficient and its magnitude grows quadratically. Every sufficiently remote point of that ray lies in the exterior because D is bounded, and the plane factor has magnitude 1. Both cases contradict the required O(1/t) behavior. This covers all directions without a direction-dependent restriction on delta.

### E: triple branch / spherical target

If all axes agree, the exact multiplicity classification and the full fixed cluster leave only the degree-one triple as a possible k^2 eigenspace. On a ball each such eigenfunction is a combination of j_1(kr)omega_j. The quotient j_1(kr)/r has an entire power series in r^2, so each coordinate expression extends to a smooth entire Helmholtz solution. Its real-space magnitude is O(1/r) at infinity by the displayed sine/cosine formula.

Let V be that entire combination matching U in the target. U-V solves Helmholtz on the actual connected exterior and vanishes on its open target subset. Unique continuation gives U=V everywhere there. This contradicts U=p_d+O(1/r) and V=O(1/r). V need not be outgoing; only its decay and the homogeneous differential equation are used. No finite approximation to the exterior scattering field appears.

### E: exhaustive quantifiers and far-field comparison

The cases absent, simple, double, and triple exhaust every possible k^2 eigenspace in the common neighborhood. All neighborhood choices concern only the closed ball/ellipsoid spectral problem; none involves D. Thus one delta depending on the fixed k and R works for every stated obstacle and every direction.

If the union obstacle is admissible and the complete far fields agree, their scattered-field difference vanishes in the connected union exterior by Rellich and unique continuation. Every exterior side of the target boundary lies in that domain; smoothness of the original field across the target transfers the union field's zero Dirichlet trace to U. This is the already excluded whole target trace. The final far-field consequence follows.

## Findings and limits

Critical errors: none in the audited scope.

Gaps: none in the audited scope.

Repair hints: none required for Extension E or the checked section-9 reduction. The representation argument, absence of rotational symmetry of D, and angular decay were checked explicitly and are not missing assumptions.

First unsupported implication within Extension E: none found. The separate original open problem remains exact attainment of a second admissible whole zero boundary by an actual coefficient-one same-plane outgoing field, or a full-class exclusion; this scoped affine obstruction does not resolve that problem.

Reproducibility: read this run's prompt.md, A sections 1, 2, 5 and 9, the carrying F text, and then E in its written order. Reconstruct the fixed-space scalar Schur root, apply the fundamental-theorem-of-calculus factorization, intertwine the two surviving moments under rotations, and evaluate the resulting annihilator on the incident plane. No executable numerical claim or runtime modification is used.

Terminal verdict for this scoped Extension-E audit: PROVED.

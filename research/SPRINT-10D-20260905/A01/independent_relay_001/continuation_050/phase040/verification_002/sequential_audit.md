# Sequential verification record

Run: 20260917T210113Z_2ea35fab932a

RH_MODE = AUDIT_RH. Allowed history: the submitted statement/proof and explicitly allowed current-run evidence. Mathematical helper configuration: gpt-6-astra / ultra. No earlier verdict supplies a proof premise.

## Statement: hypotheses and scope

- k>0; d is fixed unit direction; plane amplitude is exactly one.
- R=x_1/k uses the first positive j_1 zero; R<L<T; epsilon is positive and sufficiently small; B is real symmetric and small.
- chi is fixed smooth radial, affine near the target and zero near the enclosing sphere; outgoing operator is the full Euclidean operator.
- E quantifies over every such B and every bounded smooth connected-exterior Dirichlet obstacle D whose closure is disjoint from target closure; the admissible-union condition is used only for the far-field comparison.
- Claims are scoped A-E; no global original uniqueness/counterpair or exact second wall is asserted.

Critical errors: none. Gaps: none.

## Section 1. Dependencies, norms and full radial foundations

- The complex linear/conjugate-linear convention and associated symmetric bilinear convention are consistent.
- Zero extension to a cube gives Poincare and compact H0^1-to-L2 inclusion; the inverse is positive injective compact self-adjoint, giving a complete eigenbasis and finite multiplicities.
- The fixed-domain uniformly positive coefficient and mass forms preserve this construction; no radial truncation is used.
- Appended F is an explicit local proof dependency, to be audited at its written location rather than accepted from an earlier verdict.

Critical errors: none. Gaps: none.

## Section 2. The full triple eigenvalue and exact normal Gram

- sin z-z cos z has derivative z sin z; signs on (0,pi] and (pi,3pi/2) locate a unique simple first root.
- At the root sin x=x cos x, j0=cos x is nonzero; recurrence gives the stated nonzero j2,j3,j4.
- Machin upper bound implies x^2<(24/5)^2<30<35. The radial energy identity excludes all l>=5, and regularity plus the explicit low-degree values excludes l=0,2,3,4.
- Complete spherical harmonics yield exactly the degree-one three-dimensional eigenspace. Real normalization, zero extension, and beta=c k j1'(x_1) nonzero are valid.
- Compact spectral discreteness supplies separation from all other eigenvalues.

Critical errors: none. Gaps: none.

## Section 3. Actual six-passage geometry and its topology

- a has precisely six zeros; a=|s|^2+O(|s|^4) and nonvanishing transverse gradient near each puncture exclude sufficiently small positive angular critical values.
- At a positive critical level h requires r=(R+L)/2 and a small positive angular critical value; hence the small positive level is regular and compactly inside the shell.
- For b=max(alpha,1-alpha) in [1/2,1], maximal-coordinate condition gives u<=1/(1+b)<=2/3. The derivative 1-2u+3b(1-b)u^2 is decreasing and its endpoint equals (1-b)(2b-1)/(1+b)^2>=0.
- Reducing u follows a continuous angular path with nonincreasing h, entirely in open fluid; the axis passage and outer free collar connect both unfilled and filled target exteriors.
- Small DT_B-I gives a global injective and surjective smooth diffeomorphism; target affine scaling, disjoint closures, one-sided smooth boundaries and positive-volume difference follow.

Critical errors: none. Gaps: none.

## Section 4. Actual ambient spaces and uniform complemented inverse: limiting spaces and Fredholm structure

- V_epsilon is closed in H1(B_T); global H1 zero values in the shell imply zero traces on its bounding spheres. V0 is the direct sum asserted.
- Every compact subset away from the six axes is eventually solid; bounded sequences have weak limits in V0. V0 is a subspace of every V_epsilon.
- A_B and J_B are real smooth-in-B uniformly elliptic coefficients, identical to undeformed coefficients near S_T.
- The gradient plus Laplace-DtN reference is coercive on the whole ambient H; mass and full-DtN correction are compact. Restrictions are Fredholm of index zero.
- The bilinear form is symmetric, using the real harmonic basis for the full sphere multiplier.

Critical errors: none. Gaps: none.

## Section 4. Actual ambient spaces and uniform complemented inverse: kernel and uniform inverse

- The cavity restricted kernel extends to a full k^2 eigenfunction by testing the removed eigenfunctions; moment orthogonality to the full triple space makes it zero.
- The exterior component vanishes by the outgoing uniqueness proved in F.
- A hypothetical normalized approximate-kernel sequence has weak limit zero, because W0 tests are allowed for every epsilon. Testing with the sequence and compactness of the remainder contradict coercivity.
- The contradiction gives a common inverse bound for sufficiently small epsilon, and the small B Neumann perturbation is uniform.
- Conjugation preserves W_epsilon, so the sesquilinear and bilinear inverse assertions agree.

Critical errors: none. Gaps: none.

## Section 4. Actual ambient spaces and uniform complemented inverse: lifts, forcing and convergence

- Each w_j=phi_j+v_j exists uniquely with prescribed moments and annihilates complement tests; fixed-space differentiation gives uniform first and second B derivatives.
- Every test decomposes into a complement plus phi moments. This proves (1) exactly, and yields a symmetric Schur matrix.
- The physical outgoing lifts have the explicitly retained cavity volume source; they are not declared homogeneous total solutions.
- For epsilon,B tending to zero, weak limits are phi_j and the complement equation, compact remainder and coercivity upgrade to strong H1 convergence.
- For B=sigma I, the exact cavity identity (2) annihilates W0 for each fixed small sigma; compact parameter subsequences give uniform scalar-interval convergence.

Critical errors: none. Gaps: none.

## Section 5. Exact six-dimensional derivative and scalar cubic tuning

- Differentiating the Schur entries removes both lift terms because their moments vanish; (3) is exact.
- The differentiated metric integrand is the displayed divergence for Helmholtz eigenfunctions; zero traces reduce the boundary flux to -(V dot nu)partial_n u partial_n v.
- The fourth sphere moment contracts to 2H+tr(H)I. Scalar scaling (2) sets kappa=2k^2/5, and (4) is its correct inverse.
- Strong lift convergence and bounded coefficient derivatives give operator-norm convergence of D_B Re Z to L.
- Signed coordinate permutations force Z=zI for scalar B. The uniform scalar limit has opposite endpoint signs and unique zero at zero on a small interval, giving roots sigma_epsilon->0.

Critical errors: none. Gaps: none.

## Section 6. Full radiative loss and actual plane load

- Substituting conjugated lifts in (1) yields a_B(w_i,w_j)=Z_ij; Hermitian polarization of the outgoing flux yields (5) with negative sign and factor k.
- Symmetry of Z makes its entrywise imaginary part real symmetric, so the Gram is real symmetric too.
- At a scalar root g>=0. Equality g=0 would make nonzero lifts homogeneous outgoing Dirichlet solutions, violating connected-exterior uniqueness; strong outer-trace convergence makes g->0.
- The complement response to the actual coefficient-one plane is uniformly bounded. Moment decomposition and exact bilinear reciprocity give Z alpha=b.
- Exterior Green representation has the stated sign. Substituting hat x=-e produces b_j=4pi f_j(-e), with no cavity term since the representation is outside S_T.
- Integrating all three squared load components gives 48pi^2 g/k; maximum-versus-average gives |b^0(e_epsilon)|>=sqrt(12pi g/k).

Critical errors: none. Gaps: none.

## Section 7. Real tuning producing two independent phases

- A scalar complex phase diagonalizes the real two-column Gram; a>=c and perpendicular unit v,q,t can always be chosen, including c=0.
- H=v t^t+t v^t has eigenvalues -1,0,1. The inverse identity (9) yields orthogonal phase columns and the stated lower norm and singular-value bounds.
- The uniformly invertible derivative and uniformly bounded second derivative give a genuine six-real-parameter contraction with Delta=O(g).
- Uniform B derivatives of complete far fields give O(g) changes in both C0 and L2. Combining with base L2 norms O(sqrt(g)) makes the radiative Gram error O(g^(3/2)).
- The actual load changes by O(g). Inverting H-iI+E gives (10); division by |b^0|/g makes both sqrt(g) and g/|b^0| tend to zero.
- The actual modal norm diverges at least as a constant times g^(-1/2); the normalized real phase columns retain least singular value at least 1/8.

Critical errors: none. Gaps: none.

## Section 8. Fixed original direction, full normalized field and sources

- O e=d implies p_d(O x)=p_e(x), preserving coefficient one and the original physical direction after rotating geometry and solution.
- Lift convergence and bounded complement response prove the normalized full H1 convergence after zero extension and pullback.
- Unit coefficients have convergent subsequences; continuity of the two-column least singular value retains independent real and imaginary parts.
- At r=R the limiting dipole vanishes everywhere and its complete normal gradient vanishes exactly in the two antipodal directions orthogonal to the real phase span.
- The affine volume Jacobian tends to one, so M/A^2->1 and M->infinity. Fixed internal-sphere H1 trace continuity and convergent surface Jacobians give J/A^2->0 and J/M->0 without a claim on unnormalized J.
- The physical obstacle surface source has the stated positive nu_D sign; zero extension from the interior ball has negative radial-normal surface source. Strong H1 convergence justifies the local H^-1 distributional limit.

Critical errors: none. Gaps: none.

## Section 9. Executed closed-target spectral test: exact closed complement reduction

- At scalar scale s the actual closed triple eigenvalue is k^2/s^2 with mass Gram s^3 I; all other eigenvalues remain separated.
- On the fixed L2-orthogonal complement, the closed form is uniformly invertible by the full spectral gap. Fixed-space perturbation in Delta and t yields the exact lifts and real symmetric Q.
- Differentiating Q at the base point kills lift derivatives and gives L_s^c(Delta)-s^3 t I plus uniform quadratic remainder.
- L_s^c and the outgoing real derivative both approach the same L. With the SAME actual Delta=O(g), (12) follows.
- Min-max coefficient bounds keep exactly the full three-eigenvalue cluster in the interval and give t=O(g); high eigenvalues cannot enter.
- The derivative in t is minus the positive mass Gram. Matrix min-max gives strict monotonicity; separated eigenvalues of H yield exactly one simple root near each of -g,0,g.

Critical errors: none. Gaps: none.

## Section 9. Executed closed-target spectral test: physical whole-target contradiction

- If the target trace vanished, the smooth actual field restricted to the fluid target would be a nonzero k^2 Dirichlet eigenfunction, by connected-exterior unique continuation and the incident plane.
- Dimension at most one implies a real eigenfunction times a complex scalar; U-zeta conjugate(U) then vanishes on an open set and hence throughout the connected exterior.
- At infinity the two stated ray sequences force incompatible values zeta=1 and zeta=-1; no outgoing assumption on the conjugate is needed.
- Thus the smooth target trace has positive squared integral. Equal complete far fields for the admissible union would force this trace to vanish by Rellich and regularity, a contradiction.
- The O(g) splitting does not establish an epsilon-independent spectral gap for general nonround targets; the stated scope limitation is maintained.

Critical errors: none. Gaps: none.

## Section 10. Reproducibility, primary-source comparison and unproved line

- The arithmetic certificate is explicitly limited to finite identities and inequalities; no infinite-dimensional conclusion is inferred from it.
- The supplied Hadamard source is used as historical/contextual comparison, not as a carrying analytic-branch or Kato dependency; its exact statement will be checked in the reference stage.
- The first open implication for the ORIGINAL problem is separated from the proved scoped construction and target tests.

Critical errors: none. Gaps: none.

## Full carrying outgoing proof F. Fixed-domain trace, compactness and coercivity

- Finite smooth boundary charts, reflection and a partition of unity give a bounded H1 extension to a cube; Fourier tails yield compact inclusion. Trace continuity follows from the standard flattened Fourier/one-dimensional estimate.
- Truncated exterior X is connected since excursions outside the enclosing sphere can be replaced by arcs in the obstacle-free collar.
- Vanishing gradients and vanishing outer traces force a compact limit to be the zero constant; this proves equivalence of the reference gradient-plus-outer-trace norm and H1 norm.

Critical errors: none. Gaps: none.

## Full carrying outgoing proof F. Complete radial outgoing DtN

- The finite inverse-power Hankel ansatz has correct leading coefficient and exact factorial coefficients; the alternative B_l expression agrees after reversing the sum.
- For |z|<=M, coefficient-product deficits are bounded by m(m-1)/(2l); missing exponential-series terms have m^2/l bound. Summation gives uniform O(1/l) convergence to exp(-iz).
- Cauchy estimates on a slightly larger disk give all fixed derivative estimates; a positive lower bound for exp(-iz) gives the stated logarithmic-derivative estimate.
- The Wronskian j_l y_l'-j_l' y_l=1/z^2 excludes real positive zeros of outgoing h_l, including low degrees.
- The exact multiplier is -(l+1)/R+lambda[i+B_l'/B_l]. Its correction is O(1/l), hence its H^(1/2)-to-H^(-1/2) tail has norm O((l+1)^(-2)). Analyticity follows uniformly on a common complex neighborhood.

Critical errors: none. Gaps: none.

## Full carrying outgoing proof F. Fredholm alternative and outgoing uniqueness

- The full variational operator is a compact perturbation of a coercive isomorphism, so has Fredholm index zero. The stated compactness and finite-rank argument supports this assertion.
- The exact flux multiplier has Im T_k,l=1/(k R^2 |h_l(kR)|^2)>0. A homogeneous Dirichlet solution has zero imaginary Green flux, forcing every outer trace coefficient to vanish.
- Its outgoing continuation is zero outside the sphere and, by constant-coefficient unique continuation, throughout the connected fluid.
- For Helmholtz v, exp(kt)v is harmonic in one added variable; harmonic interior regularity and derivative estimates give the analyticity used for unique continuation.
- The inverse near real k is obtained from its actual invertibility by a local Neumann series, without assuming a uniform family resolvent.

Critical errors: none. Gaps: none.

## Full carrying outgoing proof F. Total fields, boundary regularity, far fields and Rellich

- The boundary load partial_r p-T_lambda p gives precisely outgoing U-p and coefficient-one incident p.
- Fixed smooth charts and tangential difference quotients plus recovery of second normal derivatives supply the stated local elliptic estimates and parameter dependence.
- Factorial decay of reciprocal h_l at a fixed sphere yields full smooth far fields; a larger-sphere Green representation also supplies the asymptotics and angular derivatives.
- Zero full far field forces every outgoing harmonic coefficient to vanish, giving the stated Rellich implication on each connected domain.

Critical errors: none. Gaps: none.

## Complete exact arithmetic source and Actual arithmetic output

- Read all supplied Fraction computations: root exclusion, the angular endpoint polynomial, monotonicity bound, six-dimensional inverse, fourth-moment contraction, phase inverse and H eigenvectors are finite exact identities.
- Independent execution of the supplied source is scheduled solely to reproduce these finite identities; the mathematical PDE verdict does not rest on numerical or finite-mode output.

Critical errors: none. Gaps: none.

## Extension E. Exact statement and local parity branches

- A sufficiently small real symmetric B has positive axis factors after a rigid orthogonal change of coordinates, and the proof handles every transformed incident direction.
- The pulled-back closed gradient and mass forms are exactly det(a) times the displayed diagonal energy and L2 mass; coordinate reflections commute with them.
- At the ball the isolated full triple eigenvalue has exactly the three specified parity sectors. Min-max continuity prevents any other eigenvalue or parity sector from entering the fixed interval.
- In each parity sector the fixed complement has an invertible base form and retains a uniform inverse. The scalar Schur derivative is minus a strictly positive mass, giving a unique C2 root lambda_i(a) and a simple one-dimensional sector eigenspace.
- The three branches exhaust the complete cluster; they are not a finite-mode replacement of the operator.

Critical errors: none. Gaps: none.

## Extension E. Exact local multiplicity classification

- Coordinate permutations interchange the uniquely defined branches. Equality of the two relevant axes therefore implies equality of the corresponding branches.
- Writing their difference in variables m,h and integrating its h derivative factors it exactly by a_i-a_j.
- At a=1 the variation of lambda_i is L(H)_ii; subtracting two entries gives the coefficient c_ij(1)=-4k^2/5.
- Continuity makes all three coefficients nonzero in one fixed neighborhood, proving equality of branches if and only if equality of their axes. This covers retained exact multiplicity, not merely generic splitting.

Critical errors: none. Gaps: none.

## Extension E. Physical reduction and simple-eigenvalue cases

- Disjoint closures put the target in the open fluid; an identically zero target trace makes the smooth restriction a Dirichlet k^2 eigenfunction.
- The restriction cannot vanish identically by connected-exterior unique continuation and coefficient-one plane asymptotics.
- No eigenvalue is impossible; a simple eigenvalue is ruled out by the real-generator constant-phase argument already verified in section 9. Distinct axes and the simple axial branch of a spheroid are thereby covered.

Critical errors: none. Gaps: none.

## Extension E. Double branch and exact rotational differential identity

- For equal first two axes and a distinct third axis, the complete double eigenspace is exactly the two transverse branches by the local classification.
- The moment map is injective by the solved full complement. The third moment is zero and the first two moments give an isomorphism onto C2.
- Rotations about the unequal axis commute with the full closed operator, preserve the complement and intertwine the moment map with ordinary two-dimensional rotations. The physical affine map commutes with the same rotations.
- Differentiating the exact intertwined group action twice gives (L_n^2+1)u=0 on the target, for every vector of the full double eigenspace.
- L_n commutes with the Euclidean Laplacian. Thus the same differential expression applied locally to the actual U is a Helmholtz solution on the connected exterior and vanishes there by unique continuation.
- No rotational invariance of D, global rotational orbit in the fluid, derivative boundary condition at D, or outgoing conjugate field is needed.

Critical errors: none. Gaps: none.

## Extension E. Double-branch infinity contradiction

- L_n is a purely angular derivative about the target center; the full outgoing expansion with angular derivatives gives (L_n^2+1)s=O(1/r).
- Direct differentiation of the plane gives precisely the displayed quadratic polynomial times p_d.
- For d parallel to n that polynomial is one. Otherwise choose a ray v with (n cross v) dot d nonzero; its quadratic leading coefficient is nonzero. Neither can be O(1/t).
- All sufficiently distant points of the chosen ray lie outside any bounded D, so the infinity contradiction covers all D in the quantified class.

Critical errors: none. Gaps: none.

## Extension E. Triple branch, complete coverage and far-field consequence

- Three equal axes give a ball. Within the fixed spectral neighborhood only the full degree-one triple can occur at k^2.
- The entire extension of each j1(kr)omega_i is smooth at the origin by its coordinate-times-power-series expression, solves Helmholtz everywhere and is O(1/r) along real infinity.
- The exact combination agreeing with U in the target agrees throughout the connected exterior by unique continuation, contradicting U=p_d+O(1/r).
- Absent, simple, double and triple cases exhaust all possibilities in a neighborhood depending only on the fixed spectral data.
- For an admissible union, equal complete far fields would force a forbidden whole target trace by Rellich. Rotation of the affine targets in A-C stays within the symmetric-affine ellipsoid class.
- No nonaffine-target exclusion or original full-class uniqueness follows or is claimed.

Critical errors: none. Gaps: none.

## Complete exact arithmetic source: independent execution


Reproduction: {"interpreter":"C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe","source":"results/20260917T210113Z_2ea35fab932a/cert.py","raw_log":"results/20260917T210113Z_2ea35fab932a/cert_run.log","output":"results/20260917T210113Z_2ea35fab932a/cert.json","exit_code":0,"checks_passed":10,"scope":"Exact Fraction algebra only; no numerical PDE evidence or finite-mode substitution"}

Critical errors: none. Gaps: none.

## External references

The contextual comparison with [El Soufi and Ilias](https://arxiv.org/pdf/0705.1263) was checked against the primary text, after theorem-search queries. Proposition 2.1 and Corollary 2.1 supply metric/boundary variation context; Lemmas 3.1 and 3.2 concern analytic full-multiplicity branches. Their parameter regularity, mass normalization, Laplacian convention and normal velocity agree with the submitted description. The submitted construction proves its needed derivative and complement reduction directly; it does not import analytic eigenbranches or an outgoing result from this source.

Raw searches are in reference_search_raw.json. Full structured findings are in the memory JSONL channels and the exported evidence records.

## Scope and first open arrow

No unsupported implication was found within the submitted A-E theorem. The first open arrow for the separate original problem remains: an actual coefficient-one same-plane outgoing field attaining a second admissible whole zero boundary, or a full-class argument excluding every original ambiguity. This audit does not change the original Goal or canonical claim state.


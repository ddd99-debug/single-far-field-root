# Sequential verification record

Run: 20260908T134633Z_94460227c53b

The sections below follow the supplied markdown order. Pending-dependency statuses in the chronological memory were resolved by the primary-source checks reproduced afterward.

## Statement: extracted hypotheses and scope

- k>0, d is a unit vector, and the common incident plane has coefficient one.
- Each D_i is bounded open with smooth one-sided boundary; each G_i=R3\closure(D_i) is connected. No connectedness is assumed for D_i, its boundary, or G_1 intersection G_2.
- U_i is the physical sound-soft total Helmholtz field, with outgoing scattered part and equal full complex far fields.
- Claims 1 and 2 are conditional on distinct obstacles and use a constructed discrepancy component. Claim 3 is an auxiliary punctured-space field, expressly not a physical counterexample.
- The original full uniqueness assertion is outside the submitted theorem.

Critical errors: none. Gaps: none.

## 1. A bounded discrepancy domain without connected common exterior: equality and nonempty O_i

- The difference of scattered fields solves the exterior Helmholtz equation, is outgoing, and has zero far field; Rellich applies outside a common ball. Unique continuation propagates equality only on the connected G_infinity.
- O_i=G_i\closure(G_infinity) is open; all points outside a sufficiently large ball are already in G_infinity, so O_i is bounded.
- A smooth one-sided open set is regular open. If both D_2\closure(D_1) and D_1\closure(D_2) were empty, mutual closure inclusions and regular openness would force equality.
- A point in D_j\closure(D_i) lies in G_i and outside closure(G_infinity), since an open neighborhood within D_j cannot meet G_infinity. Thus some O_i is nonempty.

Critical errors: none. Gaps: none.

## 1. A bounded discrepancy domain without connected common exterior: boundary and nonzero finite-energy solution

- Components of an open Euclidean set are open. A boundary point of a component cannot belong to that open set, by a connected-ball argument; hence boundary(Omega) is contained in boundary(G_i) union boundary(G_infinity).
- The zero extension of the physical sound-soft field is continuous across the original smooth boundary.
- If x lies in boundary(Omega) but not boundary(G_i), then x is in G_i and boundary(G_infinity). It is not in the interior of D_j because it is a limit of G_infinity. If it were in G_j, a connected ball in G_i intersection G_j meeting G_infinity would lie in that component, a contradiction. Thus x lies on boundary(D_j).
- Equality on G_infinity and continuity of both original fields give U_i(x)=0.
- Original-boundary regularity gives bounded first derivatives on closure(G_i) intersect a fixed ball; bounded Omega therefore has finite energy. The new boundary requires no smoothness.
- If U vanished identically on Omega, unique continuation in connected G_i would make U_i identically zero, contradicting plane-wave plus O(1/r) asymptotics.

Critical errors: none. Gaps: none.

## 1. A bounded discrepancy domain without connected common exterior: H1_0 approximation

- chi(|U|/epsilon)U is smooth even at zeros because it vanishes on a neighborhood of each zero.
- Its support is compact in Omega: on bounded closure(Omega), any accumulation point with |U|>=epsilon cannot lie on the zero boundary.
- L2 convergence follows from boundedness and pointwise convergence; the gradient error on 0<|U|<2epsilon is bounded by (1+2C)|grad U|.
- A nonzero analytic real or imaginary component gives a measure-zero zero set, as justified later in the submission; dominated convergence gives H1 convergence.
- For each individual nonzero component Y, a nonzero limit point has a connected neighborhood inside {U!=0} and hence in Y. Thus boundary(Y) consists only of zero points, and the same compact-support argument and energy estimate apply separately to Y.

Critical errors: none. Gaps: none.

## 2. The physical field cannot have constant phase on any open subset

- For every real alpha, Im(exp(-i alpha)U_i) solves the real Helmholtz equation.
- Vanishing on any nonempty open subset propagates throughout connected G_i.
- For t_l=(alpha+pi/2+2pi l)/k tending to positive infinity, exp(-i alpha)p(t_l d)=i because |d|=1.
- The outgoing term is O(1/t_l); therefore the imaginary part equals 1+O(1/t_l), contradicting global vanishing. No assumption about the sign of the current is needed.

Critical errors: none. Gaps: none.

## 3. A weighted phase-lift lemma: current identity and support

- For real k, Im(grad(conj U) dot grad U + conj U Delta U)=0, so div J=0.
- A continuous real lift differs from any local smooth argument by a continuous 2pi-integer-valued function; it is locally constant and the lift is smooth.
- Differentiating U=A exp(i phi) yields J=A^2 grad phi and |grad U|^2=|grad A|^2+A^2|grad phi|^2.
- Any boundary point of a nonzero component Y lies either on boundary(Omega) or at an interior zero. A nonzero interior limit point would admit a connected nonzero ball in Y.
- Boundedness and continuity therefore make {A>=epsilon} intersect Y a compact subset of Y, proving compact support of chi_epsilon for each component, irrespective of how many components exist.

Critical errors: none. Gaps: none.

## 3. A weighted phase-lift lemma: testing, estimate, and limiting argument

- For fixed epsilon and M, chi_epsilon T_M(phi) is a compactly supported Lipschitz weak test. Smooth approximation on its compact support justifies integration against smooth J.
- The Lipschitz chain rule gives grad T_M(phi)=1_{|phi|<M}grad phi almost everywhere. On level sets phi=+/-M the gradient of phi vanishes almost everywhere, so the endpoint convention is harmless.
- Expanding the test gradient gives equation (1) with the displayed sign.
- On epsilon<A<2epsilon, A|grad chi_epsilon| <=2C|grad A|. Cauchy-Schwarz and the energy identity bound the absolute right side by 2CM times integral_{0<A<2epsilon}|grad U|^2.
- For fixed M the bound tends to zero by dominated convergence, because A>0 at every point in Y and energy is finite.
- Fatou yields zero weighted phase energy on {|phi|<M}. Taking positive integers M covers Y; positivity of A and smoothness of phi turn almost-everywhere zero gradient into everywhere zero gradient. Connectedness of Y then gives constant phase.
- Neither bounded phase, smooth discrepancy boundary, nor a global amplitude lower bound is used.

Critical errors: none. Gaps: none.

## 4. Integral periods forced by a nonunique physical pair

- beta=Im(conj(U)dU)/|U|^2 is locally d arg U; it is smooth and closed on Y.
- A finite subdivision of a closed piecewise smooth curve into local argument charts gives a telescoping sum of endpoint jumps in 2pi Z; hence every period is an integer multiple of 2pi.
- Open connected Y is piecewise smoothly path connected. If all closed periods vanish, path integration from a base point is independent of path.
- Local primitives show the integrated phase is smooth, and the base-point argument ensures exp(i phi)=U/|U|.
- The weighted lemma would force constant phase, which section 2 excludes on the nonempty open subset Y of G_i. The negation of all periods being zero supplies a closed curve with period 2pi n, n!=0, in every Y.
- If Omega is simply connected and zero-free, local closedness gives zero periods (equivalently, the circle-valued map lifts), so this particular type of discrepancy domain is impossible.

Critical errors: none. Gaps: none.

## 5. Exact attack and dependency/scope audit

- Section 5 refers forward to the complete auxiliary proof included in this same submitted markdown; there is no missing-file dependency for the mathematical argument.
- The claimed shortcut involves only the coefficient-one incident plane, outgoing scattered part, and local PDE. A punctured-space outgoing field with nonzero period is a counterexample to that shortcut.
- The proof expressly leaves unresolved the stronger physical exclusion involving a complete sound-soft boundary and second equal-data obstacle. That missing original-target arrow is outside the scoped statement, not an omitted premise of parts 1-3.

Critical errors: none. Gaps: none.

## Complete auxiliary proof: field, zero set, and nonrealizability

- The plane wave solves Helmholtz since |d|=1; in dimension three exp(ikr)/r solves it for r>0. The scattered term is exactly -a exp(-ika) exp(ikr)/r and satisfies the outgoing condition with the stated far field.
- Multiplication by exp(-ikz) preserves zeros. Equality to zero forces modulus a/r=1, then exp(-ikz)=1 with |kz|<=ka=1; only z=0 is possible. Conversely r=a,z=0 gives zero.
- The entire zero set in R3\{0} is therefore one circle.
- A nonempty smooth one-sided obstacle has two-dimensional boundary patches, which cannot lie within the one-dimensional zero circle. If the origin remains in the exterior, V has a nonremovable 1/r singularity; if it is on the boundary, the same singularity prevents continuous zero boundary data. If it is removed in the obstacle interior, the boundary-dimension contradiction remains.

Critical errors: none. Gaps: none.

## Complete auxiliary proof: exact period +2 pi

- r>=3a/4 and |z|<=a/4 imply r^2-z^2>0, so the loop is smooth and its Euclidean radius is exactly r(t).
- Meeting the zero circle would require epsilon cos t=epsilon sin t=0, which is impossible for positive epsilon.
- For R=kr, Z=kz, f=1-R^-1 exp(i(R-1-Z)); in R>|Z| its only zero is (1,0), by the same modulus and phase argument.
- At (1,0), partial_R f=1-i and partial_Z f=i, giving the stated Jacobian with determinant +1.
- The circle's parameterization is counterclockwise in (R,Z). Uniform Taylor expansion gives eta times the invertible positive-determinant linear image of the unit circle plus O(eta^2). Its norm has a positive minimum times eta, so a sufficiently small-eta straight-line homotopy avoids zero and gives degree +1.
- The family of loops for 0<eta<=1/4 stays within R>|Z| and avoids (1,0), so homotopy invariance keeps the degree +1 for the whole specified range.
- Multiplication by exp(iZ(t)) contributes integral dZ=0 since Z is periodic. Pulling back beta along the loop therefore gives exactly +2pi. No sampled diagnostic is needed for this certificate.

Critical errors: none. Gaps: none.

## Exact external-dependency audit: stated specializations and analytic zero-set argument

- The source claims are limited to scattering/Rellich, harmonic analyticity and continuation, and original-boundary elliptic regularity; the source's local-volume uniqueness theorem is explicitly not imported.
- For each real or imaginary Helmholtz component u, H(x,t)=exp(kt)u(x) is harmonic because Delta_x u=-k^2u and partial_tt H=k^2H. Harmonic analyticity and continuation thus imply the used Helmholtz results.
- A cutoff of the original exterior field is a homogeneous-Dirichlet weak solution on a smooth bounded truncated exterior. The commutator forcing is supported in an interior annulus where the field is smooth; bootstrapping the k^2 times cutoff-field term gives arbitrary Sobolev regularity and then bounded first derivatives up to the original boundary.
- For a nonzero real-analytic scalar function on a connected domain, each zero has a finite first nonzero derivative by analyticity and continuation. For minimal order m>=1, an order m-1 derivative g vanishes there with nonzero gradient. Countably many such regular zero sets cover the original zero set; each has a countable hypersurface atlas and measure zero.
- Applying this to one nonzero real or imaginary component establishes the negligible zero-set fact used earlier. The whole complex zero set is a subset of that scalar zero set.
- The separate optical search is expressly non-imported and supplies no mathematical premise.

Critical errors: none. Gaps: none.

## Hypothesis-use audit after full sequential reading

- Real positive k, unit d, and coefficient-one common incidence enter Helmholtz, the current identity, the infinity contradiction, and a=1/k normalization.
- Boundedness produces a common exterior ball and compact cutoff supports.
- Smooth one-sided original boundaries provide regular openness and physical boundary regularity; sound-soft data provide full zero boundary values on Omega.
- Connected individual exteriors are used for unique continuation from an open subset throughout each G_i. Only G_infinity needs common-field continuation; connectedness of the full intersection is never assumed.
- Equality of full complex far fields is used for the outgoing-difference Rellich step. There are no silently imposed obstacle/boundary connectedness, topology, sign, or zero-free assumptions.

Critical errors: none. Gaps: none.

## External reference checks

### 1 and 2; External-dependency audit: Rellich, outgoing asymptotics, discrepancy construction

Source: [Local Uniqueness for the Fixed Energy Fixed Angle Inverse Problem in Obstacle Scattering](https://www.math.purdue.edu/~stefanov/publications/obst.pdf)

p.1 scattering setup; p.3 proof of Proposition 1, especially equality outside a ball, bounded component with zero boundary, H1_0 caveat, and analytic nontriviality

The source uses compact C2 obstacles with connected complement, fixed k>0 and incident unit direction, and sound-soft total solutions. Our closure(D_i) is such an obstacle with stronger C-infinity regularity. Equality of the entire complex pattern, not intensity, is required. The local-volume inequality in Proposition 1 is NOT imported. The preliminary Rellich and discrepancy steps precede its use. The candidate proves its own regular-open topology and H1_0 approximation.

The scattered difference is outgoing and has zero pattern because the incident planes agree; apply Rellich outside a common ball, then analyticity on G_infinity. The original individual exteriors are connected for the nontriviality argument. No global common-exterior connectedness is assumed.

Critical errors: none. Gaps: none.

### 1 and 2; External-dependency audit: analyticity and unique continuation

Source: [Hunter, Notes on Partial Differential Equations](https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf)

Theorem 2.10, printed p.24 (PDF index 29); Corollary 2.11, printed p.25 (PDF index 30)

Theorem 2.10 concerns C2 harmonic functions on an open subset of R^n. Corollary 2.11 requires a connected open set and equality of all derivatives at one point. A function zero on an open set has all derivatives zero at a point there.

For each real or imaginary Helmholtz component u, H(x,t)=exp(kt)u(x) is harmonic on the product with R. The connectedness hypothesis persists under this product. Applying the harmonic theorem then restricting t=0 proves analytic regularity and the required continuation. No harmonic theorem is directly misapplied to Helmholtz.

Critical errors: none. Gaps: none.

### 1; External-dependency audit: original-boundary regularity

Source: [Hunter, Notes on Partial Differential Equations](https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf)

Equations (4.34)-(4.35), printed p.110; Theorem 4.30, p.115 (PDF index 120); Theorem 4.31 and Corollary 4.32, p.116 (PDF index 121)

The source's operator is L=-sum partial_i(a_ij partial_j), uniformly elliptic. Boundary estimates require a bounded C^(m+2) open set, sufficiently smooth coefficients, f in H^m, and an existing H1_0 weak solution. They do not establish solvability at an eigenfrequency and are not invoked for that purpose.

Choose the bounded smooth truncated original exterior B_R\closure(D_i), with radial cutoff eta vanishing near the outer sphere and equal to one near D_i. The physical H1 field and zero original trace give eta U_i in H1_0 of this smooth domain. Taking a_ij=delta_ij yields -Delta(eta U_i)=k^2 eta U_i-2 grad eta dot grad U_i-(Delta eta)U_i. The commutator is smooth and compactly supported in the exterior annulus. Start with its L2 forcing and bootstrap the eta U_i term by Theorems 4.30-4.31; Sobolev embedding yields bounded first derivatives on the original closed exterior in a ball. None of these boundary estimates is applied to Omega.

Critical errors: none. Gaps: none.

### Separate sphere-source search, no imported theorem

Source: [Coherence modification and phase singularities on scattering by a sphere: Mie formulation](https://opg.optica.org/josaa/abstract.cfm?uri=josaa-36-12-2005)

Publisher abstract and author list

The abstract studies spatially partially coherent incident light, coherence of the scattered field, and correlation singularities. These are different objects from scalar acoustic sound-soft total-field zeros.

Correctly excluded from the dependency graph; no theorem, lemma, or definition from this paper is used as a premise.

Critical errors: none. Gaps: none.

### 1 and 2: supplemental exact scattering-asymptotic and Rellich check

Source: [Colton, Coyle and Monk, Recent Developments in Inverse Acoustic Scattering Theory](https://udspace.udel.edu/bitstreams/aba7c14c-5cb1-4fdc-afb2-2fb2fa5ba136/download)

Equation (4.2) and Theorem 4.1 (Rellich's Lemma), printed p.21

Scalar Helmholtz in R3 outside a smooth bounded obstacle, coefficient-one incident plane, and the Sommerfeld radiation condition. The far-field coefficient uses exp(ikr)/r. The theorem applies in particular to the connected exterior of a ball.

This independently substantiates both the O(1/r) term used along t_l d and the zero-pattern implication for the scattered difference. It also explicitly records C1 regularity of direct sound-soft solutions for C2 original boundaries. The source is supplementary verification evidence for the submitted standard dependencies, not a new hypothesis.

Critical errors: none. Gaps: none.

## Independent helper review and editorial note

The two independent helpers were explicitly configured as gpt-6-astra with ultra reasoning and received only bounded task packets. One reconstructed the phase-energy and period argument; the other reconstructed the exact auxiliary field and its nonrealizability. The root verified their reasoning independently. Their agreement was not used as proof evidence in place of the displayed deductions.

The phrase “half-plane R>|Z|” informally names an open wedge. The explicit inequality, zero-set calculation, and homotopies are unambiguous; this wording does not create a mathematical error or gap.

## Scope boundary

There is no first unsupported implication within the scoped theorem. Exactly one original-target arrow remains open: a physical sound-soft total field together with a second admissible equal-data obstacle implies that the resulting bounded Dirichlet discrepancy domain cannot support the nonzero period forced by this theorem.


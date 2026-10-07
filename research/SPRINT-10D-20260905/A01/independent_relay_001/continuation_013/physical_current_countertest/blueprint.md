# Complete author proof of the two scoped claims

This proves the normalized claims in STATEMENT.md, subject to inspection of the included exact-arithmetic certificate. It does not prove original alternative A or B. The current input reserves fresh native verification for the separate controller. The original question is preserved verbatim, last, in blueprint.md.

## Definitions and standard dependencies

For a complex scalar U=f+ig, define its current J=f∇g−g∇f. A phase period along a closed zero-free curve is (2π)^−1∮Im(dU/U); it is the degree of U/|U| on that curve. The physical normalization is u^s(rθ)=e^(ikr)f∞(θ)/r+O(r^−2), with the same convention for every obstacle.

We use the following standard facts with precisely these scopes. They are mathematical foundations, not imported single-incidence uniqueness results.

1. The smooth exterior sound-soft Dirichlet problem has a unique outgoing solution for smooth boundary data at each real k>0, including a finite union of disjoint components. Interior Dirichlet eigenvalues do not invalidate this exterior statement. The field is smooth up to the original smooth boundary on bounded exterior sets and analytic at interior exterior points.
2. An outgoing solution with zero full far field vanishes outside a ball (Rellich); a Helmholtz solution zero on an open subset of a connected domain vanishes throughout that domain (unique continuation). The outgoing scattered field and its gradient are O(1/r).
3. A globally Lipschitz vector field has a unique complete flow when bounded. A compactly supported divergence-free Lipschitz field preserves Lebesgue measure. For clarity, the last assertion follows by convolution with smooth mollifiers, the determinant-one smooth-flow formula, uniform convergence of the flows on compact time intervals by Grönwall's inequality, and passage to limits against compactly supported continuous test functions.
4. Poincaré recurrence: for an invertible measure-preserving map of a finite-measure space, almost every point returns infinitely often to every member of a countable neighborhood basis containing it. This follows by the disjoint-iterates argument for nonreturning sets, then a countable union of null sets. We apply it to the time-one flow on a finite invariant ball.
5. The Banach fixed point theorem applies to a self-map of a closed Euclidean square with Lipschitz constant less than one. A smooth real function with a nondegenerate definite Hessian at a critical point has, sufficiently nearby, smooth closed regular level curves surrounding that point (the two-dimensional Morse lemma).

The spherical identities used later are stated in full, with their primary source and a direct way to check them. The nodal-topology proposition found in arXiv:2108.13874 is not used as a black box.

# Lemma 1. The physical discrepancy region

## statement

Under the hypotheses of Claim 1, E is nonempty, bounded and open; U=U_D2 is continuous with zero value on ∂E, has bounded derivatives through order two on its side of E, and neither U nor J is identically zero on any nonempty open subset of E.

## proof

This reconstructs the relevant full-class region argument in the staged M70 proof, read only after the saved preliminary judgment. Smooth one-sided domains are regular open. Thus if distinct D1,D2 each lay in the closure of the other, regular openness would give equality. Relabel so that D1\closure(D2) contains an open subset. That subset lies in E. All sufficiently distant points belong to G∞, so E is bounded; its definition makes it open.

Rellich and unique continuation give U_D1=U_D2 on G∞. For a∈∂E∩∂D2 the trace of U_D2 is zero. Otherwise a∈G_D2∩∂G∞. It cannot be in G_D1: a small ball there lies in the common exterior and meets G∞, so belongs to that component. Nor can it be interior to D1. Hence a∈∂D1. Approach through G∞, using the equality of fields and the zero smooth trace on ∂D1, to conclude U_D2(a)=0. No equality on bounded hidden components of the common exterior was presumed.

Smooth regularity up to the original boundary ∂D2, and interior regularity elsewhere, bound U and its first two derivatives on the relevant bounded part of closure(G_D2). If U vanished on an exterior open subset, continuation in connected G_D2 would contradict U=e^(ik x·d)+O(1/|x|) at infinity.

If J vanished on an open subset, choose a smaller ball where U≠0. There U has a local smooth phase and ∇arg U=J/|U|²=0. Thus Im(e^(−iα)U)=0 on that ball for some real α. This real Helmholtz solution vanishes throughout G_D2 by continuation. But along x=t d the imaginary part is sin(kt−α)+O(1/t), which does not vanish on the sequence kt−α=π/2+2πn. This contradiction uses the exact coefficient-one plane wave and outgoing decay. It also proves that Re U and Im U are linearly independent on every nonempty open exterior set.

# Lemma 2. A compact current and its phase period

## statement

The current in Claim 1 has all the claimed regularity, recurrence and winding properties.

## proof

Inside E,

    div J = f Δg − g Δf = 0.

U=0 on ∂E gives J=0 there. The original C² bounds give a uniform bound on ∇J inside E. Extending J by zero is globally Lipschitz without any boundary regularity of E: for a segment staying inside E use the derivative bound; if the segment exits E, bound the value at each interior endpoint by the derivative bound times its distance along the segment to the first exit or last entry. These two lengths sum to at most the full segment length. This reasoning also covers infinitely many exits. The extension is compactly supported.

Its weak divergence is zero. Indeed Lipschitz weak derivatives agree with classical derivatives almost everywhere in E; all first derivatives vanish almost everywhere on the set where a Lipschitz component equals the constant zero. Consequently the divergence is zero almost everywhere also on the complement, including any positive-measure boundary. There is no distributional jump for a globally Lipschitz field.

Let Φ_t be its flow. Every point of ∂E and every point of {U=0}∩E is stationary. Uniqueness of the flow prevents any other trajectory from hitting these sets at a finite positive or negative time. E and E\{U=0} are invariant. The field vanishes outside a large ball B and in a collar of ∂B. The flow preserves finite volume on B; recurrence applies. Lemma 1 makes {J≠0}∩E a nonempty open set, hence a set of positive measure. Almost all its points are recurrent.

Take a recurrent x with J(x)≠0. In a small ball V⊂E where U and J do not vanish, the phase-speed function

    a(y) = |J(y)|² / |U(y)|²

has a positive lower bound. The trajectory has

    d(arg U(Φ_t(x)))/dt = a(Φ_t(x)) ≥ 0

for the continuous lifted phase along the trajectory. Recurrence gives arbitrarily many visits to a smaller concentric ball. Bounded speed gives a uniform positive residence time in V after each such visit; choose a subsequence with disjoint residence intervals. The accumulated lifted phase is therefore unbounded.

Choose return times t_j with Φ_(t_j)(x)→x and with accumulated phase tending to infinity. Close each trajectory segment by a short segment in V. A local phase branch on V shows that the closing integral tends to zero. The resulting closed curve has integral an integer multiple of 2π, eventually strictly positive. It is piecewise smooth and stays in E\{U=0}. This proves Claim 1.

The same argument rules out a globally single-valued real phase in a discrepancy region. It does not rule out a globally single-valued complex field: U itself is such a field.

# Lemma 3. Exact single-sphere extension bounds

## statement

At k=1, let S_a f be the outgoing extension outside B_a with boundary value f and use mean-L² norm on its sphere. Define

    C_a(r)² = Σ_(l≥0) (2l+1)|h_l(r)|²/|h_l(a)|²,
    G_a(r)² = Σ_(l≥0) (2l+1)[|h'_l(r)|²+l(l+1)|h_l(r)|²/r²]/|h_l(a)|².

Then |S_a f(x)|≤C_a(r)||f|| and |∇S_a f(x)|≤G_a(r)||f|| at |x|=r>a. Both constants decrease with r. In particular

    C_3(13)<4/5<5/6,  C_3(18/5)<5<7,  G_3(18/5)<11.       (1)

## proof

Use complex spherical harmonics orthonormal for dΩ/(4π). Their degree-l squared sums are 2l+1 and their squared tangential-gradient sums are (2l+1)l(l+1), by rotational invariance, trace and the spherical eigen-equation. The extension multiplies degree-l coefficients by h_l(r)/h_l(a). Cauchy–Schwarz, including the orthogonal radial and tangential components for the gradient, gives the stated estimates.

Here h_l=h_l^(1) is the outgoing unmodified spherical Hankel function, defined by the radial Helmholtz ODE and outgoing asymptotic. For all integers l≥0 and complex z≠0 its exact finite expression is

    h_l(z)=(-i)^(l+1) e^(iz)/z
           Σ_(m=0)^l [(l+m)!/(m!(l−m)!)] (i/(2z))^m.     (2)

For real r>0,

    |h_l(r)|² = Σ_(m=0)^l c_lm r^(−2m−2),
    c_lm = (2m)!(l+m)!/[2^(2m)(m!)²(l−m)!] > 0.          (3)

Complete primary source: paper_id=NIST_DLMF_Chapter10; theorem_id=10.49.1 and 10.49.6 for (2), 10.49.17–18 for (3); arXiv id not applicable; https://dlmf.nist.gov/10.49. These are unmodified spherical functions, not cylindrical or modified ones. Their surrounding definitions and exact-termination notes were read and the HTML saved locally. Formula (2) can alternatively be checked directly from the radial ODE and leading outgoing coefficient. Multiplication by its conjugate and collecting powers gives (3); it also shows h_l(a)≠0 for real a>0.

Writing S_l=|h_l|², the radial ODE gives

    |h'_l|²+l(l+1)S_l/r²
      = S_l + S_l''/2 + S_l'/r
      = Σ_m c_lm r^(−2m−2)[1+(m+1)(2m+1)/r²].           (4)

All coefficients are positive; this proves monotonicity. Every finite sum at rational r is rational.

For completeness the infinite tails are bounded without numerical asymptotics. In (2), the coefficient of r^s after division by the highest inverse-power term has magnitude

    2^s l!(2l−s)!/[(l−s)!s!(2l)!] ≤ 1/s!.

Hence |h_l(r)|≤e^r(2l−1)!!r^(−l−1), while (3) gives |h_l(a)|≥(2l−1)!!a^(−l−1). With q=(a/r)²,

    |h_l(r)|²/|h_l(a)|² ≤ e^(2r) q^(l+1).              (5)

Multiplying by 1+(l+1)(2l+1)/r² also bounds the gradient quotient in (4). The C tail from l=N is at most

    e^(2r) q^(N+1)[(2N+1)/(1−q)+2q/(1−q)²].

For the G tail, expand the polynomial
(2l+1)[1+(l+1)(2l+1)/r²]
and use the exact geometric moments through degree three. Full formulas are also in phase_countertest/SPHERE_EXTENSION_BOUNDS.md. The included sphere_extension_bounds.py uses 30 terms at r=13 and 80 at r=18/5, bounds e^26<3^26 and e^(36/5)<3^8, and compares exact Fraction values with 5/8,25,121 respectively. The positive rational margins and entire raw output are stored, not just printed decimal approximations. They establish (1).

# Lemma 4. A rigorous error bound for the exact physical two-sphere field

## statement

Let D*=B_3(−8e3)∪B_3(8e3), and let U* be its physical total field for exp(i z). Let W be the exact finite field specified below. On the square X in Claim 2,

    |U*−W| < 1.4×10^(−10),
    |∇(U*−W)| < 2.2×10^(−10).                          (6)

## proof: exact candidate and its full boundary residual

The file multipoles_v1.json is part of the exact definition of W. Its 102 complex coefficients are exact terminating-decimal rationals; they are not intervals centered on unknown coefficients. Let N=50, z_1=−8,z_2=8, r_j=|x−z_j e3| and μ_j=(z−z_j)/r_j. Define

    W(x)=e^(iz)+Σ_(j=1)^2 Σ_(l=0)^N
                    b_jl h_l(r_j)P_l(μ_j)/h_l(3).      (7)

Each summand is outgoing and solves Helmholtz away from its center. Thus W is an exact plane-plus-outgoing Helmholtz field outside D*, but its trace is initially only an approximate zero trace. The collocation code was used to discover the rational b_jl; its residual is not an accuracy premise.

On either sphere put μ=cos θ. The self-center contribution in (7) is a degree-N polynomial. Let H_j(μ) be the incident plus other-center contribution. At the N+1 Chebyshev nodes μ_s=cos((2s+1)π/(2N+2)), outward interval evaluation in certify_vortex_v1.py gives for the actual complex boundary residual

    max_(j,s) |W_j(μ_s)| ≤ ε < 3.228×10^(−15).           (8)

The proof must control points between nodes. H_j is analytic in the Bernstein ellipse of parameter 2. There |Re μ|≤5/4, |Im μ|≤3/4 and |μ|≤5/4. The squared distance to the other center is 265±96μ, whose real part is at least 145. Choose the analytic square root with positive real part. Then |r|>12, Re r>12, |Im r|≤3 and |μ_other|≤79/48. In (2), therefore,

    |h_l(r)| ≤ (21/12) Σ_(m=0)^l (l+m)!/[m!(l−m)!24^m].

The inequalities e³<21 and e^(9/4)<10 are proved by rational series estimates in the postprocessor. Bound |P_l(μ_other)| by A_l, where A_0=1,A_1=79/48 and

    A_(l+1)=((2l+1)(79/48)A_l+l A_(l−1))/(l+1).

Applying these finite bounds to the exact coefficients in (7), with a certified lower bound for |h_l(3)|, gives max|H_j|≤M<374 on the ellipse; the actual outward upper value is below 373.348.

Here is the needed interpolation estimate in full. If H is analytic on and inside the Bernstein ellipse with parameter ρ>1 and |H|≤M, its Chebyshev coefficients satisfy |a_n|≤2Mρ^(−n), by the contour representation after μ=(w+w^−1)/2. Chebyshev interpolation at the N+1 roots maps every T_n to either zero or a signed T_m with m≤N, by elementary cosine aliasing. Thus

    ||H−I_N H||∞ ≤ 2 Σ_(n>N)|a_n|
                 ≤ 4Mρ^(−N)/(ρ−1).

The cardinal polynomial for a root node is
(N+1)^−1[1+2Σ_(l=1)^N cos(lθ_s)T_l(μ)], so its sup norm is less than 2. Interpolating the node residuals (8) costs at most 2(N+1)ε. Since the self-center polynomial is reproduced exactly, the full continuous boundary residual R=W|∂D* satisfies

    ||R||∞ ≤ η := 102ε+4M2^(−50)
                < 1.656×10^(−12).                     (9)

This is a uniform analytic estimate on both complete spheres, including the poles. It does not infer a supremum from a finite sample.

## proof: transfer to the exact infinite-dimensional problem

Write S_j for the outgoing single-sphere extension. The distance from any point of one sphere to the other center is at least 13. By Lemma 3, each cross-trace map has norm less than 5/6 in mean-L². On the product use the maximum of the two norms. The off-diagonal operator K therefore has norm less than 5/6, so I+K has a Neumann-series inverse of norm at most 6.

For boundary residual R, solve (I+K)v=−R. Then each ||v_j||≤6η, and e=S_1v_1+S_2v_2 is the exact outgoing correction with boundary trace −R. Although the equation was solved in L², v_j=−R_j−K_j v_other is smooth because the cross-kernel is smooth on disjoint spheres. Hence W+e has exactly zero smooth trace. By exterior uniqueness it is U*. No hidden interior nonresonance assumption is needed.

Every point of X is at radius greater than 18/5 from both centers; the certificate checks this using interval squares. Lemma 3 gives

    |e| ≤ 2·7·6η =84η,
    |∇e| ≤ 2·11·6η =132η.

The exact rational postprocessor bounds these by (6). This proves the comparison with the actual physical field, including the entire infinite mode tail and boundary-value solve.

# Lemma 5. Certified simple zero and periodic physical current

## statement

Claim 2 holds at k=1,d=e3.

## proof

Use meridional coordinates x=(ρ,z). Define F=(Re U*,Im U*) and F_N=(Re W,Im W). Let x0 and δ=10^−5 be the exact center and half side length in STATEMENT.md. The exact rational preconditioner in multipoles_v1.json is

    A = [[−17.39720796354482, 17.203522862552877],
         [−26.82641590930524, 15.499122848407973]].

Outward interval differentiation of (7) throughout X gives

    ||A DF_N−I||∞ < 0.025156,
    ||A F_N(x0)||∞ < 1.383×10^(−14),
    ||A||∞ =42.325538757713213.                         (10)

The code differentiates the exact Hankel/Legendre recurrences; no finite differences are used in this validation. The entries of A were discovered by floating arithmetic but are fixed rational numbers in this proof.

Let E0=84η and E1=132η be the rigorous complex field and full-gradient error bounds. Entrywise comparison of the two real Jacobian columns gives

    ||A DF−I||∞ ≤ ||A DF_N−I||∞+2||A||∞E1 =κ <0.026.    (11)

For T(x)=x−AF(x), throughout X,

    ||T(x)−x0||∞
      ≤ ||AF_N(x0)||∞+||A DF_N−I||∞δ+||A||∞E0
      < 2.6×10^(−7) < δ.                              (12)

All strict inequalities (11)–(12), det A>0 and (6) are checked by exact Fraction arithmetic in complete_certificate_v2.py using the outward endpoints and the exact infinite-bound outputs. Thus T maps the complete square strictly into itself and is a contraction. Its unique fixed point x* is the unique zero of F in X and is interior.

Since ||A DF−I||∞<1 everywhere, A DF is nonsingular and has positive determinant (connect it to I through I+t(A DF−I)). The certified det A>0 gives det DF(x*)=Δ>0. The zero is simple. Boundary homotopy to x−x0 also gives winding +1 on ∂X, consistently with this sign.

The obstacle and incident field are invariant under rotations about e3. Exterior uniqueness makes U* axisymmetric, so rotating the zero with ρ*>0 gives a nodal ring. Locally the meridional zero is unique, so no zero hypersurface passes through this ring.

Write U*=f+ig. At x*, the meridional current has linearization

    D(J_ρ,J_z) = [[0,−Δ],[Δ,0]].

Axisymmetric current conservation is ∂_ρ(ρJ_ρ)+∂_z(ρJ_z)=0. In a small meridional disk not meeting the axis, define a stream function Ψ by

    Ψ_ρ=−ρJ_z,  Ψ_z=ρJ_ρ.

Its Hessian at x* is −ρ*Δ times the identity. Thus Ψ has a nondegenerate strict local maximum. Sufficiently close regular levels are closed smooth ovals on which J is nonzero and tangent. Flow on each compact oval is periodic. Rotation gives a bounded neighborhood of the nodal ring, with positive three-dimensional volume, foliated by such periodic current trajectories apart from its central stationary ring. Small positively oriented meridional loops have phase degree +1.

The periodic stream tori have U*≠0. They are not additional sound-soft zero boundaries. This observation is essential to the original-target scope.

# Lemma 6. Exact return to the prescribed k,d

## statement

The construction holds for the original fixed k,d and coefficient-one incident wave.

## proof

Choose an orthogonal Q with Qe3=d and put y=kQᵀx. Define U_(k,d)(x)=U*(y). Its obstacle is exactly B_(3/k)(−8d/k)∪B_(3/k)(8d/k). The balls are disjoint, bounded, open, real analytic, and their exterior is connected. No cavity or hidden connectedness restriction is imposed.

The chain rule gives (Δ_x+k²)U_(k,d)=0, with zero trace. The incident part is e^(iy3)=e^(ik x·d), with coefficient one. If u*^s(rθ)=e^(ir)f*(θ)/r+O(r^−2), the new scattered part is

    u^s_(k,d)(rθ)=e^(ikr)f*(Qᵀθ)/(kr)+O(r^−2).

It is outgoing and has far field k^−1 f*(Qᵀθ) in the fixed normalization. Exterior uniqueness identifies it with the original physical solution for that obstacle. The current transforms as J_(k,d)(x)=kQJ*(y); current-flow time is rescaled by k², preserving periodicity, boundedness and positive volume. The mapped zero-free loops retain their nonzero phase winding. This proves Claim 2 at the exact target parameters.

## Arithmetic audit, reproduction and limits

interval_core_v1.py uses Decimal contexts of precision 55 with downward/upward endpoints for arithmetic. Each square root is enlarged by one adjacent Decimal value. Sine and cosine are evaluated at an interval midpoint with outward Taylor arithmetic through degrees 239 and 238; Taylor remainders use |x|^240/240! and |x|^239/239!, and the input radius is added using the real Lipschitz bound one. Thus rounding and truncation are enclosed explicitly. The fixed rational enclosure of π is independently checked by Machin's formula 16 atan(1/5)−4 atan(1/239) and alternating rational series in the postprocessor. The same postprocessor proves the exponential bounds used on the ellipse.

Run the allowed installed Python interpreter, from this workspace, on phase_countertest/sphere_extension_bounds.py, certify_vortex_v1.py and complete_certificate_v2.py, in that dependency order. The latter two use exclusive creation for their JSON evidence to prevent silently overwriting a run; to rerun, use new source/output names inside the permitted current directories. The discovery scripts and all original raw logs are retained. The failed complete_certificate_v1.py run hit Python's integer-string length guard before a mathematical comparison; it and its real failure log are preserved. v2 changes that guard only.

No scientific package, runtime, environment, model or Git state was installed, replaced or changed. This is an author-side computer-assisted proof candidate with complete finite and infinite error bounds, not an assertion that a small residual alone is a theorem. A separate fresh native verifier and final nonauthor audit remain outside this lane's authority.

## First open original implication

The attempted implication “physical plane-plus-outgoing sound-soft scattering excludes bounded recurrent current” is false by Claim 2. Conversely, Claim 2 supplies no additional complete complex-Dirichlet boundary: all nearby periodic tori have nonzero trace. Claim 1 and Claim 2 therefore do not resolve the original problem.

The one first open arrow is: for arbitrary original admissible obstacles, physical coefficient-one incidence plus outgoing scattering and the discrepancy geometry must either exclude, or exactly realize, a nonempty bounded region E=G_D2\closure(G∞) on whose full boundary the common complex field vanishes. The current and phase-period conditions now proved are necessary and physically realizable, but do not decide that full zero-boundary condition. No multiplicity, topology, size or geometry assumption has been added to hide it.


# Original target theorem — unresolved

## statement

Fix the already specified real number k > 0 and direction d in S^2. Work in R^3.

An admissible obstacle is a bounded open set D with C-infinity boundary and connected exterior G_D = R^3 \ closure(D). Do not assume that D itself or its boundary is connected. There is no convexity, analyticity, star-shapedness, symmetry, nesting, diameter, spectral-multiplicity or finite-parameter restriction.

The incident field is exactly p_d(x) = exp(i k x dot d), with coefficient one. For each admissible D, let U_D = p_d + u_D^s be the physical sound-soft solution: (Delta + k^2)u_D^s = 0 in G_D, U_D = 0 on boundary(D), and u_D^s satisfies the outgoing Sommerfeld radiation condition. Use the same far-field normalization for every obstacle. The measured data are the full complex function U_D^infinity(hat_x; d, k) for every observation direction hat_x in S^2.

Resolve either of these exact alternatives:

A. For every admissible D1,D2 at these fixed k,d, equality of their full complex far-field functions implies D1 = D2.

B. Construct two distinct admissible D1,D2 for these same fixed k,d and this same coefficient-one plane wave with exactly identical full complex far fields.

A real-analytic counterexample is acceptable because it belongs to the stated smooth class. A theorem restricted to a special class is only a scoped result, not alternative A. Coordinate rotations or scaling may be auxiliary normalizations only if their exact transformation back to the fixed target, including incident amplitude and far-field equality, is proved.

No replacement by a different incident field, several incidences, several frequencies, arbitrary boundary data, near-field measurements, intensity-only data, approximate equality, finite-mode matching or floating-point residual is a terminal solution. Auxiliary models may be used to test a mechanism but must be labeled as auxiliary and not substituted for the physical problem.

## proof

No proof of alternative A or counterpair for alternative B is available in this candidate. The current recurrence argument reaches the explicitly recorded full complex-Dirichlet discrepancy-wall arrow. The physical two-sphere vortex disproves a proposed bridge and is not an equal-data pair. The exact original endpoint therefore remains CHECKPOINT.

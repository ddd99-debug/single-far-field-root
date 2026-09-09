Run_id: 20260909T073609Z_59aa1c59ee3a. Statement: # Physical current recurrence: a necessary condition and a physical opposing example

RH_MODE=RETHLAS_ONLY. DEVICE=A. Required visible model/effort: gpt-6-astra / ultra; effective backend identity UNVERIFIED. History visibility: staged current input, preliminary judgment saved before selected M70/M73 proofs, public sources and fresh work. Author candidate for the controller's separate fresh verifier. Neither original alternative is claimed.

Fix exactly the original k>0 and d in S². All physical fields below have incident field exp(ik x·d) with coefficient one, sound-soft boundary conditions, and outgoing scattered part.

## Claim 1: a full-class necessary condition

Suppose two distinct original admissible obstacles D1,D2 have exactly equal full complex far fields. Let G∞ be the unbounded component of their common exterior. After interchanging labels, the bounded open set

    E = G_D2 \ closure(G∞)

is nonempty. For U=U_D2, the extension by zero of

    J = Im(conj(U) ∇U) on E

is a compactly supported, globally Lipschitz, divergence-free vector field on R³, not identically zero. Its complete flow leaves E invariant and preserves its finite Lebesgue measure. A positive-measure subset of E consists of recurrent points at which J≠0. Moreover there is a piecewise smooth closed curve γ in E\{U=0} such that

    (1/(2π)) ∮γ Im(dU/U)

is a nonzero integer. No regularity, connectivity, simple-connectivity or spectral simplicity of E is assumed. In particular, a single-valued complex field need not have a single-valued real phase on that region.

## Claim 2: the proposed physical no-recurrence bridge fails

The original admissible obstacle

    D*_(k,d) = B_(3/k)(-(8/k)d) ∪ B_(3/k)((8/k)d)

has a physical total field with a simple nodal ring and a bounded open set of positive volume foliated by periodic current trajectories, apart from the central ring of stationary points. On small loops around the ring the phase winding is nonzero.

More precisely, in dimensionless cylindrical coordinates (ρ,z) for k=1,d=e3, the function (Re U*, Im U*) has a unique zero in the closed square with center

    (1.75466366726817, -4.81897640609269)

and half side length 1/100000. This zero is interior and has positive real Jacobian determinant. The coordinates in this statement are exact terminating decimals specifying an enclosure, not an assertion that the zero equals the center. Rotation and scaling back to the prescribed k,d retain incident amplitude one.

The proof uses an exact rational-decimal finite multipole candidate, outward interval checks, a uniform analytic boundary-interpolation bound, and exact infinite-series estimates for the exterior extension operators. Finite-mode matching alone is not a premise. Every executable source and raw output is retained.

## Scope and evidence boundary

Claim 1 is an unrestricted implication for a hypothetical original equal-data pair. Claim 2 is about ONE physical obstacle, which itself has two connected components. These two components are NOT two equal-data obstacles. No second obstacle with the same data is constructed.

The periodic stream surfaces in Claim 2 have nonzero total-field trace; they cannot simply be added as sound-soft boundaries. The original unresolved implication is the exclusion or exact realization of a nonempty bounded **full complex-Dirichlet discrepancy region** for a physical fixed-plane field. Current recurrence alone cannot settle that implication.

The native proof service has not been called on these scoped claims: the current input assigns fresh verification of full new claims to the separate controller. The real computational records are vortex_certificate_v1.json, complete_certificate_v2.json and phase_countertest/sphere_extension_bounds.json. They are not a proof-verifier response or a Lean audit.
. Proof:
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


# Complete accompanying file: PUBLIC_SOURCES.md

```text
# Sources and access order

The complete current input was read first; new native memory was initialized; the root's preliminary judgment was appended before any selected old proof. That original record includes a falsifiable physical-current test. Full staged M70 and M73 statements/proofs were then read. An output truncation was repaired by explicitly reading the missing beginning/end sections. No paths to earlier private histories mentioned inside those proofs were followed. M72 was not selected.

## Primary public material actually accessed

1. Mukherjee and Saha, *On the effects of small perturbation on low energy Laplace eigenfunctions*, arXiv:2108.13874v3. [Primary PDF](https://arxiv.org/pdf/2108.13874). The original PDF and extracted text are in the current refs/public directory. Definitions and the complete presented arguments around Propositions 5.1–5.3 were read. The Dirichlet proof is omitted and its unqualified wording does not specify the independence needed to exclude a duplicated positive ground state. No proposition from it is imported. The recurrence idea in the Neumann discussion helped comparison with the independently developed zero-extended-current proof.
2. Ikehata, *On uniqueness in the inverse obstacle problem via the positive supersolutions of the Helmholtz equation*, arXiv:1912.05139. [Primary PDF](https://arxiv.org/pdf/1912.05139). Original PDF downloaded and full text/proofs read. Theorem 1.2 requires a known containing open set with a positive supersolution at a sufficient wavenumber. Its proof uses the quotient u/v and positivity through the discrepancy closure. These conditions are absent in the original unrestricted problem; for bounded containing sets, Proposition 1.1 identifies the spectral restriction. No restricted uniqueness result is promoted. The physical amplitude instead obeys (Δ+k²)|U|=|U||∇arg U|² away from zeros, with the opposite sign for the proposed supersolution substitution.
3. NIST DLMF Chapter 10, [§10.49](https://dlmf.nist.gov/10.49). The exact unmodified spherical Hankel formulas 10.49.1, 10.49.6 and positive square formulas 10.49.17–18, with surrounding notes, were read; HTML is saved as refs/public/DLMF_10_49.html. Complete formulas and applicability checks appear in PROOF.md and the helper extension-bounds note. These formulas, not any scattering-uniqueness claim, are the only load-bearing external special-function material.

## Actual retrieval

The native search_arxiv_theorems tool was called for (i) physical single-plane nodal chambers/current and multiplicity, (ii) complex eigenfunctions, phase lifting and nodal topology, and (iii) two-sphere reflection convergence and Hankel bounds. The first and third calls mostly returned elastic/media or unrelated results; no such hit was imported. The second found arXiv:2108.13874, which was downloaded and checked as above. Public web fallback searched the corresponding topics and located Ikehata and DLMF.

A search result advertising a general single-plane uniqueness claim was not imported or used as evidence. Newly indexed multiple-scattering papers were likewise not relied on without reading. No retrieval failure is classified as a false theorem. Proof and computation in this lane, rather than search ranking or a prior impasse, determine the claims.

All literature downloads remained inside data/relay001/continuation_013.refs/public. This follows the current input's specific output boundary, which supersedes the local search skill's generic downloads/ directory.

```


# Complete accompanying file: interval_core_v1.py

```python
"""Decimal interval primitives, standard library only, for a scoped certificate.

Every arithmetic endpoint is rounded outward. Transcendentals use either
correctly-rounded Decimal sqrt expanded by one ulp, or Taylor bounds.
This is proof source to audit, not an external interval package assertion.
"""
from decimal import Decimal, Context, ROUND_FLOOR, ROUND_CEILING
import math

LO=Context(prec=55,rounding=ROUND_FLOOR)
HI=Context(prec=55,rounding=ROUND_CEILING)


class I:
    def __init__(self,a=0,b=None):
        if isinstance(a,I):
            self.a,self.b=a.a,a.b; return
        self.a=Decimal(str(a)); self.b=Decimal(str(a if b is None else b))
        assert self.a<=self.b
    def __add__(self,y):
        y=I(y); return I(LO.add(self.a,y.a),HI.add(self.b,y.b))
    __radd__=__add__
    def __neg__(self): return I(self.b.copy_negate(),self.a.copy_negate())
    def __sub__(self,y): return self+-I(y)
    def __rsub__(self,y): return I(y)+-self
    def __mul__(self,y):
        y=I(y); ps=[(x,z) for x in (self.a,self.b) for z in (y.a,y.b)]
        return I(min(LO.multiply(x,z) for x,z in ps),max(HI.multiply(x,z) for x,z in ps))
    __rmul__=__mul__
    def __truediv__(self,y):
        y=I(y); assert not y.a<=0<=y.b
        return self*I(LO.divide(Decimal(1),y.b),HI.divide(Decimal(1),y.a))
    def __rtruediv__(self,y): return I(y)/self
    def __pow__(self,n):
        assert isinstance(n,int) and n>=0
        z=I(1)
        for _ in range(n):z=z*self
        return z
    def mag(self):return max(self.a.copy_abs(),self.b.copy_abs())
    def sq(self):
        hi=HI.multiply(self.mag(),self.mag())
        lo=Decimal(0) if self.a<=0<=self.b else min(LO.multiply(self.a,self.a),LO.multiply(self.b,self.b))
        return I(lo,hi)
    def sqrt(self):
        assert self.a>=0
        aa=LO.sqrt(self.a);bb=HI.sqrt(self.b)
        return I(max(Decimal(0),LO.next_minus(aa)),HI.next_plus(bb))
    def aslist(self):return [str(self.a),str(self.b)]


def sincos(x):
    x=I(x)
    # Midpoint rounded arbitrarily; enclosure radius computed outward.
    mid=LO.divide(LO.add(x.a,x.b),Decimal(2))
    rad=max(HI.subtract(mid,x.a).copy_abs(),HI.subtract(x.b,mid).copy_abs())
    v=I(mid);v2=v*v
    ss=I(0);cc=I(0);ts=v;tc=I(1)
    for j in range(120):
        ss=ss+ts;cc=cc+tc
        ts=-ts*v2/((2*j+2)*(2*j+3))
        tc=-tc*v2/((2*j+1)*(2*j+2))
    # Taylor orders 239 and 238, real-axis derivatives bounded by one.
    ms=I(v.mag())**240/math.factorial(240)
    mc=I(v.mag())**239/math.factorial(239)
    es=HI.add(ms.b,rad);ec=HI.add(mc.b,rad)
    return ss+I(es.copy_negate(),es),cc+I(ec.copy_negate(),ec)


class C:
    def __init__(self,re=0,im=0):
        if isinstance(re,C):self.re,self.im=re.re,re.im
        else:self.re,self.im=I(re),I(im)
    def __add__(self,z):z=C(z);return C(self.re+z.re,self.im+z.im)
    __radd__=__add__
    def __neg__(self):return C(-self.re,-self.im)
    def __sub__(self,z):return self+-C(z)
    def __rsub__(self,z):return C(z)+-self
    def __mul__(self,z):
        z=C(z);return C(self.re*z.re-self.im*z.im,self.re*z.im+self.im*z.re)
    __rmul__=__mul__
    def __truediv__(self,z):
        z=C(z);den=z.re.sq()+z.im.sq()
        return C((self.re*z.re+self.im*z.im)/den,(self.im*z.re-self.re*z.im)/den)
    def __rtruediv__(self,z):return C(z)/self
    def l1mag(self):return HI.add(self.re.mag(),self.im.mag())
    def aslist(self):return [self.re.aslist(),self.im.aslist()]


def expi(x):
    s,c=sincos(x);return C(c,s)


def hankel(x,n):
    x=I(x);ee=expi(x)
    h=[C(0,-1)*ee/C(x),-ee*(1+C(0,1)/C(x))/C(x)]
    for l in range(1,n):h.append((2*l+1)*h[-1]/C(x)-h[-2])
    return h[:n+1]


def legendre(x,n,deriv=False):
    x=I(x);p=[I(1),x];dp=[I(0),I(1)]
    for l in range(1,n):
        p.append(((2*l+1)*x*p[-1]-l*p[-2])/(l+1))
        dp.append(((2*l+1)*(p[-2]+x*dp[-1])-l*dp[-2])/(l+1))
    return (p[:n+1],dp[:n+1]) if deriv else p[:n+1]


if __name__=='__main__':
    for x in ('0','1','3','13','19'):
        print(x,[v.aslist() for v in sincos(I(x))])

```


# Complete accompanying file: certify_vortex_v1.py

```python
"""Outward interval checks for an exact physical two-sphere phase loop.

Analytic boundary interpolation and infinite-dimensional operator bounds
are proved separately in PROOF.md; this checks their finite inequalities.
The input multipoles_v1.json consists of exact decimal-rational constants.
"""
import json
import math
from interval_core_v1 import I,C,HI,expi,hankel,legendre,sincos

BASE='results/relay001/continuation_013/'
data=json.load(open(BASE+'multipoles_v1.json',encoding='utf-8'))
N=data['n'];a=I(data['a']);c=I(data['c'])
cs=[C(re,im) for re,im in data['coefficients']]
ha=hankel(a,N)


def field(rho,z,deriv=False):
    rho,z=I(rho),I(z)
    u=expi(z);ur=C(0);uz=C(0,1)*u
    for j,cen in enumerate((-c,c)):
        zz=z-cen;r=(rho.sq()+zz.sq()).sqrt();mu=zz/r
        hh=hankel(r,N);pp,dp=legendre(mu,N,True)
        hp=[expi(r)*(1/C(r)+C(0,1)/C(r*r))]
        hp.extend(hh[l-1]-(l+1)*hh[l]/C(r) for l in range(1,N+1))
        for l in range(N+1):
            coef=cs[j*(N+1)+l]/ha[l]
            u=u+coef*hh[l]*C(pp[l])
            if deriv:
                ur=ur+coef*(hp[l]*C(pp[l]*rho/r)-hh[l]*C(dp[l]*mu*rho/(r*r)))
                uz=uz+coef*(hp[l]*C(pp[l]*mu)+hh[l]*C(dp[l]*(1-mu*mu)/r))
    return (u,ur,uz) if deriv else u


def node_residual(j,mu):
    cen=(-c,c)[j];other=(c,-c)[j]
    z=cen+a*mu;zz=z-other
    # r^2 = a^2+16^2 +/- 2*16*a*mu, no trigonometric identity loss.
    rr=(a*a+(cen-other)*(cen-other)+2*(cen-other)*a*mu).sqrt()
    mh=zz/rr;hh=hankel(rr,N);pp=legendre(mu,N);ph=legendre(mh,N)
    v=expi(z)
    for l in range(N+1):
        v=v+cs[j*(N+1)+l]*C(pp[l])+cs[(1-j)*(N+1)+l]*hh[l]/ha[l]*C(ph[l])
    return v


def main():
    # pi enclosure checked by classical decimal bounds; width 1e-55.
    pi=I('3.1415926535897932384626433832795028841971693993751058209',
         '3.1415926535897932384626433832795028841971693993751058210')
    eps=I(0)
    for j in range(2):
        for s in range(N+1):
            _,mu=sincos(pi*(2*s+1)/(2*(N+1)))
            rr=node_residual(j,mu)
            eps=I(max(eps.b,rr.l1mag()))
    print('node_error_l1',eps.aslist(),flush=True)

    # Bernstein ellipse parameter 2: |mu|<=5/4; cross-center |r|>12,
    # |Im r|<=3; |mu_other|<=79/48. exp(3)<21, exp(9/4)<10.
    pm=[I(1),I(79)/48]
    for l in range(1,N):pm.append(((2*l+1)*(I(79)/48)*pm[-1]+l*pm[-2])/(l+1))
    bounds=[]
    for j in range(2):
        M=I(10)
        for l in range(N+1):
            poly=I(0)
            for m in range(l+1):
                poly=poly+I(math.factorial(l+m))/(math.factorial(m)*math.factorial(l-m)*24**m)
            den=(ha[l].re.sq()+ha[l].im.sq()).sqrt()
            M=M+I(cs[j*(N+1)+l].l1mag())*(I(21)/12)*poly*pm[l]/den
        bounds.append(M)
    M=I(max(v.b for v in bounds))
    eta=2*(N+1)*eps+4*M/(2**N)
    print('ellipse_M',M.aslist(),'boundary_eta',eta.aslist(),flush=True)

    x0,y0=map(I,data['center']);dd=I(data['box_radius'])
    xx=I((x0-dd).a,(x0+dd).b);yy=I((y0-dd).a,(y0+dd).b)
    u0=field(x0,y0);_,dr,dz=field(xx,yy,True)
    A=[[I(z) for z in row] for row in data['preconditioner']]
    J=[[dr.re,dz.re],[dr.im,dz.im]]
    B=[[sum((A[i][t]*J[t][j] for t in range(2)),I(0))-(1 if i==j else 0)
        for j in range(2)] for i in range(2)]
    bn=max(HI.add(row[0].mag(),row[1].mag()) for row in B)
    fn=max((A[i][0]*u0.re+A[i][1]*u0.im).mag() for i in range(2))
    an=max(HI.add(row[0].mag(),row[1].mag()) for row in A)
    # Proven infinite-series bound C(18/5)<7, contraction q<5/6.
    # Both source-center radii exceed 18/5 throughout this box.
    for cen in (-c,c):assert (xx.sq()+(yy-cen).sq()).a>(I(18)/5).sq().b
    physical_error=2*7*6*eta
    total=I(fn)+I(bn)*dd+I(an)*physical_error
    report={'status':'FINITE_CHECKS_PASS' if total.b<dd.a else 'FINITE_CHECKS_FAIL',
            'node_error':eps.aslist(),'ellipse_M':M.aslist(),'boundary_eta':eta.aslist(),
            'preconditioned_center_error':str(fn),'jacobian_remainder_norm':str(bn),
            'preconditioner_norm':str(an),'physical_field_error':physical_error.aslist(),
            'box_radius':dd.aslist(),'total_homotopy_error':total.aslist(),
            'B':[[v.aslist() for v in row] for row in B],
            'infinite_bounds_required':['C(13)<5/6','C(18/5)<7'],
            'scope':'physical winding loop for ONE two-sphere obstacle; not an equal-far-field pair'}
    with open(BASE+'vortex_certificate_v1.json','x',encoding='utf-8') as f:json.dump(report,f,indent=2)
    print(json.dumps(report),flush=True)


if __name__=='__main__':main()

```


# Complete accompanying file: complete_certificate_v2.py

```python
"""Exact postprocessing of finite intervals and proved infinite-tail bounds.

No new solution is generated. All comparisons below are Fraction arithmetic.
The old finite certificate remains unchanged.
"""
from fractions import Fraction as Q
from math import factorial
import json
import sys
sys.set_int_max_str_digits(0)

BASE='results/relay001/continuation_013/'
r=json.load(open(BASE+'vortex_certificate_v1.json',encoding='utf-8'))
d=json.load(open(BASE+'multipoles_v1.json',encoding='utf-8'))
b=json.load(open(BASE+'phase_countertest/sphere_extension_bounds.json',encoding='utf-8'))


def atan_bounds(inv,n):
    s=sum((Q((-1)**j,(2*j+1)*inv**(2*j+1)) for j in range(n)),Q(0))
    nxt=Q((-1)**n,(2*n+1)*inv**(2*n+1))
    return min(s,s+nxt),max(s,s+nxt)


a0,a1=atan_bounds(5,60); b0,b1=atan_bounds(239,20)
plo,phi=16*a0-4*b1,16*a1-4*b0
pi_lower=Q('3.1415926535897932384626433832795028841971693993751058209')
pi_upper=Q('3.1415926535897932384626433832795028841971693993751058210')
assert pi_lower<plo<phi<pi_upper
# e=sum 1/j!: through j=5; tail ratio at most 1/7 after first j=6.
e_upper=sum((Q(1,factorial(j)) for j in range(6)),Q(0))+Q(1,factorial(6))*Q(7,6)
assert e_upper<Q(11,4)
assert Q(11,4)**3<21 and Q(11,4)**9<10000
expected={'C13_squared':Q(5,8),'C18over5_squared':Q(25),'G18over5_squared':Q(121)}
for rec in b['results']:
    q=rec['total_upper'];val=Q(int(q['numerator']),int(q['denominator']))
    assert val<expected[rec['name']]
assert Q(5,8)<Q(5,6)**2
assert Q(25)<Q(7)**2

eta=Q(r['boundary_eta'][1]);an=Q(r['preconditioner_norm']);bn=Q(r['jacobian_remainder_norm'])
delta=Q(d['box_radius']);fn=Q(r['preconditioned_center_error'])
field_error=84*eta
gradient_error=132*eta
kappa=bn+2*an*gradient_error
mapping_error=fn+bn*delta+an*field_error
A=[[Q(x) for x in row] for row in d['preconditioner']]
detA=A[0][0]*A[1][1]-A[0][1]*A[1][0]
assert detA>0 and kappa<Q(26,1000) and mapping_error<Q(26,10**8)<delta
assert field_error<Q(14,10**11) and gradient_error<Q(22,10**11)

def obj(x):return {'numerator':str(x.numerator),'denominator':str(x.denominator)}
report={'status':'EXACT_POSTPROCESSING_PASS','arithmetic':'fractions.Fraction; no floating threshold comparisons',
        'pi_enclosure_verified_by':'Machin formula and alternating-series rational enclosures',
        'exponential_bounds_verified':True,'helper_infinite_bounds_checked':True,
        'physical_field_error':obj(field_error),'physical_gradient_error':obj(gradient_error),
        'contraction_kappa':obj(kappa),'mapping_error':obj(mapping_error),
        'positive_preconditioner_determinant':obj(detA),
        'rational_thresholds':{'kappa':'< 0.026','mapping_error':'< 0.00000026 < 0.00001'},
        'claim_scope':'one exact physical two-sphere obstacle has a unique simple zero in the stated meridional box, a nodal ring, and local periodic current; neither original alternative resolved',
        'analytic_premises':'See PROOF.md for boundary interpolation, operator contraction, field/gradient error transfer, and Banach/Morse arguments.'}
with open(BASE+'complete_certificate_v2.json','x',encoding='utf-8') as f:json.dump(report,f,indent=2)
print(json.dumps({k:v for k,v in report.items() if not isinstance(v,dict)},indent=2))


```


# Complete accompanying file: multipoles_v1.json

```text
{
  "a": "3",
  "c": "8",
  "n": 50,
  "coefficient_semantics": "each written decimal is an exact rational",
  "coefficients": [
    [
      "0.01040900891638813",
      "0.04565675564861238"
    ],
    [
      "-1.0400504592645459",
      "0.07093791139021062"
    ],
    [
      "-0.3347002484678744",
      "-1.4730413771316864"
    ],
    [
      "1.038637114295912",
      "-0.07163033654424689"
    ],
    [
      "0.11006758299229985",
      "0.5176006749896915"
    ],
    [
      "-0.1679057489746989",
      "0.01600249851430717"
    ],
    [
      "-0.008973471089988201",
      "-0.05515593428172995"
    ],
    [
      "0.011200313876617341",
      "-0.0019633610985681617"
    ],
    [
      "0.00022033985234139587",
      "0.002685626192894338"
    ],
    [
      "-0.0004481664252275123",
      "0.0001083297984051389"
    ],
    [
      "-4.863224576760184e-06",
      "-6.932203061513057e-05"
    ],
    [
      "1.172547369907605e-05",
      "-1.708319256605849e-06"
    ],
    [
      "3.236350966222209e-07",
      "1.2979347450296854e-06"
    ],
    [
      "-1.6377543229324204e-07",
      "4.295431689337768e-09"
    ],
    [
      "-3.0084188607361127e-09",
      "-2.2112902517633057e-08"
    ],
    [
      "1.86600020910928e-09",
      "-6.74605602120094e-10"
    ],
    [
      "1.992765782209492e-13",
      "1.453654353033075e-10"
    ],
    [
      "-2.3013418095889063e-11",
      "-4.263367061331257e-12"
    ],
    [
      "-1.1379291741641662e-12",
      "-2.5529325038663827e-12"
    ],
    [
      "-3.717347251231274e-14",
      "-1.737708790140235e-13"
    ],
    [
      "-2.774690436659387e-14",
      "-1.4785282133190988e-14"
    ],
    [
      "-6.182359201270742e-15",
      "-3.47668502719046e-15"
    ],
    [
      "-1.0979302012317048e-15",
      "-4.695952537095727e-16"
    ],
    [
      "-7.502765877824121e-17",
      "-3.6018232310007717e-16"
    ],
    [
      "-4.57879312767898e-16",
      "-1.0853088745558718e-17"
    ],
    [
      "6.90369500094496e-16",
      "1.584727026937327e-16"
    ],
    [
      "-4.909580045291748e-16",
      "8.88467180971576e-17"
    ],
    [
      "5.793403745975416e-16",
      "5.16297251853191e-16"
    ],
    [
      "-2.944962960034796e-16",
      "1.633200659838656e-17"
    ],
    [
      "6.18961131628486e-17",
      "-2.3423025244911287e-16"
    ],
    [
      "2.077090283673051e-16",
      "1.4268161307351597e-16"
    ],
    [
      "1.2514527095697e-16",
      "-1.6369970390689534e-16"
    ],
    [
      "8.290190948185376e-17",
      "1.5484583375629647e-16"
    ],
    [
      "1.199741750867906e-16",
      "1.4946570771268112e-16"
    ],
    [
      "-8.499843257929515e-18",
      "1.6455564425173444e-16"
    ],
    [
      "-6.202108632219891e-16",
      "1.487694462055149e-16"
    ],
    [
      "5.345406396482567e-16",
      "2.364880857532947e-16"
    ],
    [
      "-6.538200386552632e-16",
      "-6.141069273042519e-16"
    ],
    [
      "1.7304161519447152e-16",
      "5.013489168196159e-17"
    ],
    [
      "-2.9685186779853183e-16",
      "-2.0186894916240017e-16"
    ],
    [
      "1.959802558283591e-16",
      "-8.750895721498259e-17"
    ],
    [
      "2.2439484635016236e-16",
      "3.537418046981328e-16"
    ],
    [
      "-5.40250997723369e-16",
      "-7.1516823884054e-16"
    ],
    [
      "3.814835735423444e-16",
      "8.017732713787019e-17"
    ],
    [
      "-6.696477257633623e-16",
      "-8.760302845891312e-18"
    ],
    [
      "6.219323139438318e-17",
      "6.629382102811003e-17"
    ],
    [
      "-3.5614374746972946e-16",
      "-4.31398099377298e-16"
    ],
    [
      "3.9933799842084805e-16",
      "6.467148823858908e-16"
    ],
    [
      "1.5497273688664406e-16",
      "2.189032990313435e-16"
    ],
    [
      "5.657555522378508e-16",
      "-3.282086369274866e-16"
    ],
    [
      "-2.9702702543235707e-16",
      "-2.8826043071305226e-16"
    ],
    [
      "0.018734079671740345",
      "-0.02968168421733236"
    ],
    [
      "0.6446701075501382",
      "0.3891623884580406"
    ],
    [
      "-0.490799902890827",
      "0.906662936148784"
    ],
    [
      "-0.6342950548895542",
      "-0.27525034260447434"
    ],
    [
      "0.08489397680179839",
      "-0.30292358016765264"
    ],
    [
      "0.11369032046457658",
      "0.011799015934773172"
    ],
    [
      "0.0017194141149523441",
      "0.036063916125392614"
    ],
    [
      "-0.009935769851882149",
      "0.0013144082375546135"
    ],
    [
      "-0.0003350493397627223",
      "-0.0023741644345911545"
    ],
    [
      "0.0004867908834945247",
      "-4.4716183983196296e-05"
    ],
    [
      "7.507735174142364e-07",
      "8.506497904887859e-05"
    ],
    [
      "-1.2700790809114502e-05",
      "-1.114739629265563e-06"
    ],
    [
      "3.0060340921243084e-07",
      "-1.6385406705334702e-06"
    ],
    [
      "1.8517640415607302e-07",
      "4.937487891090213e-08"
    ],
    [
      "-5.836571633093795e-09",
      "1.856477859996166e-08"
    ],
    [
      "-1.7221001987656579e-09",
      "-4.542447742228929e-10"
    ],
    [
      "1.4519711070645443e-11",
      "-1.6778843327996444e-10"
    ],
    [
      "1.8075131947365304e-11",
      "1.53692005483179e-13"
    ],
    [
      "-2.327486961328025e-13",
      "1.6592657316264328e-12"
    ],
    [
      "-1.1127765099136647e-13",
      "-8.695937520776493e-15"
    ],
    [
      "-3.658673723608768e-15",
      "-1.504202202025363e-14"
    ],
    [
      "2.1427918772317304e-15",
      "1.5571065472287366e-15"
    ],
    [
      "-4.53067685444785e-16",
      "6.230609561318465e-16"
    ],
    [
      "-1.386447540181116e-16",
      "-1.2488653251977376e-16"
    ],
    [
      "-2.2263134339386843e-17",
      "-2.520930995528669e-16"
    ],
    [
      "-7.444905821286622e-17",
      "-4.746527876036111e-16"
    ],
    [
      "1.2665749900821264e-16",
      "1.5148188801347972e-16"
    ],
    [
      "-2.6095550020703854e-16",
      "3.347009478725137e-16"
    ],
    [
      "2.5296035599880525e-16",
      "-1.6929078868041543e-16"
    ],
    [
      "-2.3412621718839877e-16",
      "-3.353243052208696e-17"
    ],
    [
      "-1.678853142986624e-16",
      "3.9289559961006737e-16"
    ],
    [
      "-1.1395748497773513e-16",
      "-2.588952454053242e-16"
    ],
    [
      "5.3576135564090275e-16",
      "-6.039949822968757e-16"
    ],
    [
      "8.28711467484171e-17",
      "1.1971533859722523e-16"
    ],
    [
      "-5.858343685403181e-16",
      "-4.530902080252902e-16"
    ],
    [
      "2.061763081819254e-16",
      "8.615679322897225e-16"
    ],
    [
      "2.025943239539848e-16",
      "2.1851785614841112e-16"
    ],
    [
      "-2.5968428833604063e-17",
      "-1.624518744977816e-16"
    ],
    [
      "-2.7930111649511823e-16",
      "-3.4337521891988607e-16"
    ],
    [
      "3.568510898060999e-16",
      "-2.1927562755375514e-16"
    ],
    [
      "1.403711483629996e-16",
      "-2.005173913770233e-16"
    ],
    [
      "-1.2954839893161091e-16",
      "-1.2781169265758906e-16"
    ],
    [
      "-6.012745619410357e-16",
      "9.008542382064997e-16"
    ],
    [
      "5.762665797287107e-16",
      "4.0662444187388576e-16"
    ],
    [
      "8.898579067260415e-17",
      "6.016686680564893e-16"
    ],
    [
      "1.5534425185460432e-16",
      "1.5025489320045645e-16"
    ],
    [
      "-2.3429133346654715e-16",
      "-3.997104062997575e-16"
    ],
    [
      "1.1372274235934245e-16",
      "-7.912989484463028e-16"
    ],
    [
      "-1.7588643391081954e-16",
      "-2.4629731369638045e-16"
    ],
    [
      "-2.6744792753631823e-16",
      "3.0595238575694047e-16"
    ],
    [
      "-4.533741218616712e-18",
      "3.729221792966753e-16"
    ]
  ],
  "center": [
    "1.75466366726817",
    "-4.81897640609269"
  ],
  "box_radius": "0.00001",
  "preconditioner": [
    [
      "-17.39720796354482",
      "17.203522862552877"
    ],
    [
      "-26.82641590930524",
      "15.499122848407973"
    ]
  ]
}
```


# Complete accompanying file: vortex_certificate_v1.json

```text
{
  "status": "FINITE_CHECKS_PASS",
  "node_error": [
    "3.227629421058044626360835510117915182020420424431046591E-15",
    "3.227629421058044626360835510117915182020420424431046591E-15"
  ],
  "ellipse_M": [
    "373.3476645805196784115608692690988497840449273449203125",
    "373.3476645805196784115608692690988497840449273449203125"
  ],
  "boundary_eta": [
    "1.655615555851354098199175629461625131076442474253396328E-12",
    "1.655615555851354098199175629461625131076442474253396330E-12"
  ],
  "preconditioned_center_error": "1.382383960259762343239259050433737467422327764047420941E-14",
  "jacobian_remainder_norm": "0.025155173601190814920247978915446923940145825090379699",
  "preconditioner_norm": "42.325538757713213",
  "physical_field_error": [
    "1.390717066915137442487307528747765110104211678372852915E-10",
    "1.390717066915137442487307528747765110104211678372852918E-10"
  ],
  "box_radius": [
    "0.00001",
    "0.00001"
  ],
  "total_homotopy_error": [
    "2.574380347474207407744456354679957561297678214770121263E-7",
    "2.574380347474207407744456354679957561297678214770121266E-7"
  ],
  "B": [
    [
      [
        "-0.009188191461593719740918625097483200674114554098862595",
        "0.009188498242948804983295648240958144156098369579615790"
      ],
      [
        "-0.011349752938203614112250395393199478890286559784046436",
        "0.011350344683774713061025084213517724169443492778298317"
      ]
    ],
    [
      [
        "-0.011246758123577593044884854768626061119110460028687072",
        "0.011247198739692481030461107036663695229625763090629836"
      ],
      [
        "-0.013907141476317610091112754205201937506621021221302620",
        "0.013907974861498333889786871878783228710520061999749863"
      ]
    ]
  ],
  "infinite_bounds_required": [
    "C(13)<5/6",
    "C(18/5)<7"
  ],
  "scope": "physical winding loop for ONE two-sphere obstacle; not an equal-far-field pair"
}
```


# Complete accompanying file: complete_certificate_v2.json

```text
{
  "status": "EXACT_POSTPROCESSING_PASS",
  "arithmetic": "fractions.Fraction; no floating threshold comparisons",
  "pi_enclosure_verified_by": "Machin formula and alternating-series rational enclosures",
  "exponential_bounds_verified": true,
  "helper_infinite_bounds_checked": true,
  "physical_field_error": {
    "numerator": "3476792667287843606218268821869412775260529195932132293",
    "denominator": "25000000000000000000000000000000000000000000000000000000000000000"
  },
  "physical_gradient_error": {
    "numerator": "5463531334309468524057279577223362932552260165036207889",
    "denominator": "25000000000000000000000000000000000000000000000000000000000000000"
  },
  "contraction_kappa": {
    "numerator": "314439901261792430799095157037919157452309600357817127901628443264622910137357",
    "denominator": "12500000000000000000000000000000000000000000000000000000000000000000000000000000"
  },
  "mapping_error": {
    "numerator": "6435950868685518519361140886699893903244195536925303161773676373670087409",
    "denominator": "25000000000000000000000000000000000000000000000000000000000000000000000000000000"
  },
  "positive_preconditioner_determinant": {
    "numerator": "9593369798490113068326360116281",
    "denominator": "50000000000000000000000000000"
  },
  "rational_thresholds": {
    "kappa": "< 0.026",
    "mapping_error": "< 0.00000026 < 0.00001"
  },
  "claim_scope": "one exact physical two-sphere obstacle has a unique simple zero in the stated meridional box, a nodal ring, and local periodic current; neither original alternative resolved",
  "analytic_premises": "See PROOF.md for boundary interpolation, operator contraction, field/gradient error transfer, and Banach/Morse arguments."
}
```


# Complete accompanying file: SPHERE_EXTENSION_BOUNDS.md

```text
# Exact exterior extension bounds for the root's physical opposing test

These estimates were requested by the root after its fresh two-sphere numerical vortex search. They do not certify that vortex and do not construct an equal-far-field counterpair. All radii in this note use the root's auxiliary coordinates k=1. Scaling back is the root's responsibility. No numerical observation about that vortex is used as a premise.

## Statement

Let S_a f be the outgoing Helmholtz extension outside the sphere of radius a, with boundary value f. Normalize

\[
\|f\|_{\mathrm{mean}\,L^2}^2=(4\pi a^2)^{-1}
 \int_{|x|=a}|f|^2\,dS.
\]

For r>a put

\[
C_a(r)^2=\sum_{l\ge0}(2l+1)
 \frac{|h_l^{(1)}(r)|^2}{|h_l^{(1)}(a)|^2},
\]

\[
G_a(r)^2=\sum_{l\ge0}\frac{2l+1}{|h_l^{(1)}(a)|^2}
 \left(|(h_l^{(1)})'(r)|^2+
 \frac{l(l+1)}{r^2}|h_l^{(1)}(r)|^2\right).
\]

Then for |x|=r,

\[
|S_af(x)|\le C_a(r)\|f\|_{\mathrm{mean}\,L^2},\qquad
|\nabla S_af(x)|\le G_a(r)\|f\|_{\mathrm{mean}\,L^2}.
\]

Both squared constants are decreasing in r. Exact rational computations plus the proved infinite tails below give

\[
C_3(13)^2<\frac58<\left(\frac45\right)^2,
\quad C_3(18/5)^2<25,
\quad G_3(18/5)^2<121.
\]

Thus C_3(r)<4/5 for every r≥13; C_3(r)<5 and G_3(r)<11 for every r≥18/5.

## Dependencies and derivation

Take complex spherical harmonics orthonormal for dΩ/(4π). Their addition formulas are Σ_m|Y_lm(ω)|²=2l+1 and Σ_m|∇_{S²}Y_lm(ω)|²=(2l+1)l(l+1). The first is the rotation-invariant projector diagonal with its integral trace 2l+1. For the second, apply Δ_{S²} to the constant first sum and use ΔY_lm=-l(l+1)Y_lm. Expand f in this basis, multiply its coefficients by h_l(r)/h_l(a), and apply Cauchy–Schwarz. For the full vector gradient, bound its operator norm by the squared sum of the norms of the basis gradients; the radial and tangential parts are orthogonal. This yields the two bounds above.

For real r>0 the exact positive polynomial identity is

\[
S_l(r):=|h_l(r)|^2=\sum_{m=0}^l c_{lm}r^{-2m-2},
\quad
c_{lm}=\frac{(2m)!(l+m)!}{2^{2m}(m!)^2(l-m)!}>0.
\tag{7}
\]

Complete external formula source: NIST DLMF, paper_id=NIST_DLMF_Chapter10, theorem_id=equations 10.49.17–18, arXiv_id=not applicable; https://dlmf.nist.gov/10.49#iv. The spherical j_l,y_l and h_l=j_l+i y_l are as defined in PROOF.md. This identity concerns real unmodified spherical radial functions. The formula and its surrounding derivation notes were read. It may also be checked by multiplying the finite polynomial (1) of PROOF.md by its conjugate and collecting powers; the coefficients are precisely (7).

The radial ODE gives h_l''=-(2/r)h_l'-(1-l(l+1)/r²)h_l. Differentiating S_l twice therefore gives

\[
|h_l'|^2+\frac{l(l+1)}{r^2}S_l
=\frac12 S_l''+\frac1r S_l'+S_l
=\sum_{m=0}^l c_{lm}r^{-2m-2}
 \left(1+\frac{(m+1)(2m+1)}{r^2}\right).
\tag{8}
\]

All coefficients in (7) and (8) are positive. This proves monotonicity and makes every finite sum in the certificate exactly rational at the rational radii used here.

## Infinite tail bounds

The finite outgoing polynomial in PROOF.md and its factorial-ratio estimate give, for every real r>0,

\[
|h_l(r)|\le e^r(2l-1)!!\,r^{-l-1}.
\]

The leading positive term of (7) gives |h_l(a)|≥(2l-1)!!a^{-l-1}. Hence, with q=(a/r)²<1,

\[
\frac{S_l(r)}{S_l(a)}\le e^{2r}q^{l+1}.
\tag{9}
\]

For the gradient, (8) and m≤l give the upper bound

\[
\frac{|h_l'|^2+l(l+1)S_l/r^2}{S_l(a)}
\le e^{2r}q^{l+1}\left(1+\frac{(l+1)(2l+1)}{r^2}\right).
\tag{10}
\]

The C tail from l=N is bounded by

\[
e^{2r}q^{N+1}\left(\frac{2N+1}{1-q}+
 \frac{2q}{(1-q)^2}\right).
\]

For the G tail, set M_j=Σ_{n≥0}(N+n)^j q^n, for j=0,1,2,3. Each is rational, obtained by expanding (N+n)^j and using

\[
\sum q^n=\frac1{1-q},\quad \sum n q^n=\frac q{(1-q)^2},\quad
\sum n^2q^n=\frac{q(1+q)}{(1-q)^3},\quad
\sum n^3q^n=\frac{q(1+4q+q^2)}{(1-q)^4}.
\]

The tail is bounded by

\[
e^{2r}q^{N+1}\left[2M_1+M_0+
 \frac{4M_3+8M_2+5M_1+M_0}{r^2}\right].
\]

Use e^{26}<3^{26} at r=13 and e^{36/5}<e^8<3^8 at r=18/5, where e<3 follows from its power series. The script uses N=30 for r=13 and N=80 for r=18/5. All comparisons thereafter use fractions.Fraction and are exact. The separately printed decimals are diagnostics only.

## Reproducibility and output

Run the existing installed interpreter on sphere_extension_bounds.py. It produces sphere_extension_bounds.json, containing the exact rational finite sums, tail upper bounds, total bounds and positive threshold margins. The raw run output is sphere_extension_bounds.log. No installed package beyond the standard library is used.

## Application boundary and first missing evidence

The two radius-3 spheres centered at ±8e3 have every point of one boundary at radius at least 13 from the other center. Thus each cross-sphere outgoing trace map has mean-L2 operator norm less than 4/5 (pointwise bound followed by mean-L2 averaging). The off-diagonal two-sphere operator has norm less than 4/5 in either the maximum of the two mean-L2 norms or their Hilbert product norm. I+K is invertible by its Neumann series, with norm at most 5. This is an exact estimate.

It does not by itself certify a computed approximate solution: the actual boundary residual must still be bounded in this norm. Nor does it certify a vortex: a subsequent winding/degree argument must compare the exact field with an approximation on a closed zero-free test loop. Those tasks belong to the root; this helper reports no completed vortex certificate.

```


# Complete accompanying file: sphere_extension_bounds.py

```python
"""Exact rational finite sums plus rigorous analytic infinite tails.

Uses only installed Python standard-library modules. Floating outputs are
diagnostic; every threshold assertion is a fractions.Fraction comparison.
The mathematical tail derivation is in SPHERE_EXTENSION_BOUNDS.md.
"""
from fractions import Fraction as Q
from math import factorial
from pathlib import Path
import json
import sys

if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(0)

BASE = Path(__file__).resolve().parent


def coefficient(ell, m):
    return Q(factorial(2*m) * factorial(ell+m),
             2**(2*m) * factorial(m)**2 * factorial(ell-m))


def square(ell, radius):
    return sum((coefficient(ell, m) / radius**(2*m+2)
                for m in range(ell+1)), Q(0))


def gradient_square(ell, radius):
    return sum((coefficient(ell, m) / radius**(2*m+2)
                * (1 + Q((m+1)*(2*m+1))/radius**2)
                for m in range(ell+1)), Q(0))


def moments(q, n):
    den = 1-q
    j0 = 1/den
    j1 = q/den**2
    j2 = q*(1+q)/den**3
    j3 = q*(1+4*q+q*q)/den**4
    return (j0, n*j0+j1,
            n*n*j0+2*n*j1+j2,
            n**3*j0+3*n*n*j1+3*n*j2+j3)


def rational_record(value):
    return {"numerator": str(value.numerator),
            "denominator": str(value.denominator)}


def calculate(name, a, radius, n, exp_upper, threshold, gradient=False):
    terms = []
    for ell in range(n):
        numerator = (gradient_square if gradient else square)(ell, radius)
        terms.append(Q(2*ell+1) * numerator / square(ell, a))
    finite = sum(terms, Q(0))
    q = (a/radius)**2
    m0, m1, m2, m3 = moments(q, n)
    tail = exp_upper * q**(n+1) * (2*m1 + m0)
    if gradient:
        tail += exp_upper * q**(n+1) * (
            4*m3 + 8*m2 + 5*m1 + m0) / radius**2
    total = finite+tail
    margin = threshold-total
    assert margin > 0, name
    record = {
        "name": name, "a": str(a), "radius": str(radius),
        "finite_terms": n, "exponential_upper": str(exp_upper),
        "gradient": gradient, "exact_threshold": str(threshold),
        "strict_inequality_verified": True,
        "finite_sum": rational_record(finite),
        "tail_upper": rational_record(tail),
        "total_upper": rational_record(total),
        "positive_margin": rational_record(margin),
        "diagnostic_float_total_upper": float(total),
        "diagnostic_float_tail_upper": float(tail),
    }
    print(name, "EXACT inequality:", "total_upper <", threshold)
    print("  diagnostic float total_upper =", float(total))
    print("  diagnostic float tail_upper =", float(tail))
    return record


results = [
    calculate("C13_squared", Q(3), Q(13), 30, Q(3**26), Q(5, 8)),
    calculate("C18over5_squared", Q(3), Q(18, 5), 80,
              Q(3**8), Q(25)),
    calculate("G18over5_squared", Q(3), Q(18, 5), 80,
              Q(3**8), Q(121), gradient=True),
]

(BASE / "sphere_extension_bounds.json").write_text(
    json.dumps({"arithmetic": "exact fractions plus proved analytic tails",
                "results": results}, indent=2) + "\n", encoding="utf-8")
print("All three exact rational inequalities passed.")

```


# Complete accompanying file: sphere_extension_bounds.json

```text
{
  "arithmetic": "exact fractions plus proved analytic tails",
  "results": [
    {
      "name": "C13_squared",
      "a": "3",
      "radius": "13",
      "finite_terms": 30,
      "exponential_upper": "2541865828329",
      "gradient": false,
      "exact_threshold": "5/8",
      "strict_inequality_verified": true,
      "finite_sum": {
        "numerator": "85168235502984215849380195816673420795383724693940281114539689214502167375790528760319308558264949689037231436575919478466821813734548876151297774910469928980312710505804970939275379241915796115868410743643106142182048898058290412750623789856977540112343368842219170722334672350841479551974287816246946266660053276217711828302654092318079147712808816981472736434617748807748118007207814842466177703441412280853274678685217180584809126134457781121921597913722887178200677657144307055794078567444058300719471857892847081070785107327764318513148769698031586511551460839516120062800544516019421795778844259075778217225680674508607627779432491963407332837718647048623998176695653112769554476824645878519590481194040595122042553424625746346054932221075212224679546722297669272645575138179394529674243046571788965000779516977348",
        "denominator": "137090168601733909840890834548856726544834415439867102383997218231860426307980177041655936168652970770095521835225033977611704027513911846517608769911346401459143511148642094440680486266125069421319323531649918994020194339434574758220782214255090406603571847829765849552416130752418694662927814668850342346374908495841796345379795404520304805817310410197679761032753894630956200059461280358801357405344063445741777053387526352209654306654986711878506138263838376706854253585082981168493609265739606375682062907016336768125304765947611977199635458143468901044509651638584849482295721463394873051476487650350789084564970774565948271108924281570150227820362952144169475492535546615063055982792015359729091789340472071789046399237279970604170752878874246434857827494559242603634417486722190720883205466668891965946236019642225"
      },
      "tail_upper": {
        "numerator": "4741223764931202894464782475240191107273627129",
        "denominator": "87864027811132024040910505004084065594074506636766292536912724945932800"
      },
      "total_upper": {
        "numerator": "1245434866790774880703563767808173309496971221919036008655994535502757963659792564267032706796419441859179568274459949817039391270875196823721077615900022585922678628215439890776777231064396947948756913577128543454997891422923993255785758051404288383572048585950194657653774795061570779274872802335153069758255851964771308312392102255523325418373695172443602818525350463899028352603643937965428007515019337786206738695024629706255760886445085336627562724165736883399747574387504755050285199208035225981214595946398510822680373170383629782481753878958536471070454541950510295903223624661067514790450969114202608085593938265082483726175938780193205827306018672296205681633803443773599110624868781090151594038564937092072259855092043067408162802005735871829980660074932510115957672705597834643648064716972992742847185113238989214577",
        "denominator": "2004701340382270565870429760281547247025672058561558687328944409559124805520497580281208418771403519060325477957561444062498753909670316159175385127648237860902194084821179831971980988542360631164058214086376108230763914510638535510806405540525894196738363159483362523682077240534953133193155233155601729410464645913465623255240876312834265886181479744335837007286519800092026895307916097703795491253264279589801417943962183754475487566015014644716551073256185793087725740361500172878513138810259915620277964127894320350426536663157629788568979619858235024758906962150206405664690227566602736242288621456214470166661186709697560868424697039833631056270021773409087687445661566398881762265355648352881966384820850095291880554811368059097969086962446004442098898468918542337230130093195514459722358442767474400967908841984813171200"
      },
      "positive_margin": {
        "numerator": "7503470948144222965454832367793719894073814681938170924595720471695039790518423408722554935707757553523855449015952722022329922668750775763538088880126077141192674797797504205710886774578446528779470226856524189229555146225091438468245411424395489389428388726906919647523480272774928970849218387098011123284551731144706222133445439998090760489729667766295311028724411158488456963803623099444174518270836957419147519951735140291418842314298816320281696619379237280081013338432852998785512548377221281459131633535439396336212244089888835373858383452860419403862309393368707637207767568059195360979419295931435768569303428478491816589496869702813582862744936084474123019735035225701990790978499130399634951948094217485165491665061969528067877345792880946331151468141578844811158602649361893678409309756678757757757913001519017423",
        "denominator": "2004701340382270565870429760281547247025672058561558687328944409559124805520497580281208418771403519060325477957561444062498753909670316159175385127648237860902194084821179831971980988542360631164058214086376108230763914510638535510806405540525894196738363159483362523682077240534953133193155233155601729410464645913465623255240876312834265886181479744335837007286519800092026895307916097703795491253264279589801417943962183754475487566015014644716551073256185793087725740361500172878513138810259915620277964127894320350426536663157629788568979619858235024758906962150206405664690227566602736242288621456214470166661186709697560868424697039833631056270021773409087687445661566398881762265355648352881966384820850095291880554811368059097969086962446004442098898468918542337230130093195514459722358442767474400967908841984813171200"
      },
      "diagnostic_float_total_upper": 0.6212570629365103,
      "diagnostic_float_tail_upper": 5.396091987864126e-26
    },
    {
      "name": "C18over5_squared",
      "a": "3",
      "radius": "18/5",
      "finite_terms": 80,
      "exponential_upper": "6561",
      "gradient": false,
      "exact_threshold": "25",
      "strict_inequality_verified": true,
      "finite_sum": {
        "numerator": "330248776360606545098521126145649226089155051415304836729640748947889228158579976464232644388912792797723158575357800234056376240161367293648952528827165677486462599368570216208088192200700494937453567453204945357028098512685254343052408847585363007215288994163618298480072306654940889011724107071385175798881125698958689446601920493849593919422726666739009366692341832045786074940456683265637258112072941135784222958895825557614763956876742992807951105211167451388000738423980431123512571115483535406356585499561049732164241884057908003415582682295396945283134298066491507308480362136769226811314705441952097384018478431274501330127549796451338544223214765892860417281368747541708938822475614835363305940241122716174001092685829870990500349514621496271118778339939648712242006825870642070095295629797442975034518652207543862643899995735733022513127723992427888362275476551531893011734075580691736350410975157957061982514811406581386789705112804213849347374006900806547431263029558172189294871963319854350810967831463912027379025077049365870514857613331111728383237367444079456995994364467333729001937630046532759873885147302209191556016020792153833808439054825385707214351508503627303887559022632721961447164007728099054820466906833275625749182056382054920585209384388764454041189686561579777863800016254930604325694918307697561820389505506109272837058161433691024838889833459705616666771399336755571650882876275204830999338699313828406951357980367579101316744868308054834860929187461753444446730282056026838604783851717168785786804226962286088352434658525231301390074621532692469748080237107450659816423874449088594091820436722374899127991240979930115949985741758314785987313502665022775005269071452246175736078801349122262158052231736012372820349141612872230210025881719252025436792296468923451281239845198579362289187635582275424767228944928764953047686264353688281851240072675921595026413637328216591209674341995404439511445351224671853247299788341053796792593603043969362803424106116332190117538077759162979036428315749402309275676381466707224103365005491911542011258973145768837384988350157176864116611111707329964280923483764100367629825727411384397776190604798048683104468085066664044533972244042941678439096958888149172940147056382461316039319007701485052338849896586383567766471522568004827583406144804370289785108650249012276957881228390592644081877506488603270106636000150881436883583156514917169825638584405399104705490938199647469723411710895688630664123269173205662858603391585580417173006931300458003370729064275500062466990811087970949634490540616877243091318666457939054067900850633604547863512736885308083384707433810673977313552356257420604056392796615841443797192453225284550393234846402638906723751484409344454128980156166800374172808373610270090756165778158911598053876542842105276909259005612948573053576428783509980941532480203945801272576081846631431437254653856860182619294624494113340444071000892362358467411667690837148108262290811511838157885382683879900441008779436158104483910383735117231140076673744778490996432426259414651055060109596516249645586829286702228539092671066678681761955884621187267987703275859345391777897822510433588870527874256617742945955515561430761188139809287691799927589860471459585147803706285541633767702543825933069933483943406009988676642484207534239230374972215048024949497237707533041226695722065444852707365241113732500698023707065891734995113098936302715110691395400649853070638701454194158956651523074367884901559327902227092445451893772216489668971253073988642374652893300480368707882733243969532560538190048142714250590874406864305537933849048665469395640378085633184727991046139029773325491474319296636929055822696012965659364397285386811161454537346544008224016433567548897840986397580996384112508017889407673784488322027545493631734312555244238811644956745166972375974765436903293152198463345842408663696482784986090749815507201886474200990395546670329517926221813949650572265856122745525056872932159092134763759719194557929963347509915669005051793280737567664961743811863161751270056803661701824312896346718665294974803619976851523647934355392315298654486056993782815353024557665495497771597696391757749691290765291611444451302445421017670370630585596610317935070223242304457560489787255018218509452066189160442251240047670375031054180277848602150637295877055436143800582051216043353105325086699429702277096878558894862791257807814911688904137055991710035296829232579227712329781200073224881847442639061428486469827043128890339282283097396971060987329706787087744158223572562464830664444807024784454630261199427705276192882136270350003958172606952084024386775608997114873191468145538632408245996113366355675919830258625913166450641947008105420045665983453971176351704860110058322673084382182477957803282975065880706383887418940740688813007470005473549026632813401698067359895376366203855132370891155613095989572504236312924231803549477210261013408271033823500681545440658255248712105986879913426518447890628892606552787222945158138092368972987950967943777509661482857200216973406330959220252660784173312039137010737446209485126918097203523551790868678674834659051216835022764635166935926623246422830828592616616062817813355417956315909017377982890932364384876550489108210115876452849344836056386899184948539687914892831420313127003112158862559145407261167451913976667374015043690094779777812076968359054708428482961110635758328486622847528826425777665463586340543686133006468207615928261636944475946764536507728948857462235000503851152871144702239545027342739450171210315986088210589680261788511149027862641340044404910720447353618082650333305660376393869907878732021785656407469941097476101280274528654195994925628562843811109219452208301016715607472535578405220426251086075734407043570241204051138391143971237404784774144384024999473140722095373329132702312959166499164561688455737911750863043405889983165539399062155864492549428332034476448707090488091112844406874428357953269440009807924103738399294806100518334242315367942478526704836249786116122837641603743476651604611622659926386018880201958682916614999102643100227153777004812376074386244989336886588736851437574095450930344927568770560544951331016474707571227808578919332630746505072937798657119924275918874721070878973976959646440675640302813728900703532663161501381343922328911658579655294287887754390540807274889962883629886556120304285111542142645350825883658805923781888634683995535006826982078975073956436391921244387238906509429392018302435898881353038354494312777286618913117739254334564043923147066364680694111566469194753138773627526824339106592800216349609791925604823944166846256939190940465699414101498480081013325323726504166659420173932825856314409235487796182747917525030157464513564654440994270523774439576449765932055003208822688030970907605400128398363501645588494636802623762721988595081701150904619381132555552366911784995186358251789356056050561376264318256542342313191886785447384480507040626763144388719084842160627404205057258319299229798576131030836641359748607387862950386787440501050413638209378023176779052635340476611403452908378692875970901429207301846917362676660753302995736770530114089686409006701822988302900262214170533344545399089606784279560700923370913248747354179421685488896958924955776985548213122004480543930118260971813087881544270611749113640265395630594422193128064214481587108999971345469340664757202148021980256960680688960719639210259197250641254478590083982556368045315094200086919141674951840846221792161171371987036397573102327126650293725216622417902264803622821278812127337788976342545855752562856201974707422391256627831817123960084101620481870941682061673493045006871498802276712648226221205876405451074715915800488098279521090703916151817853052518807639120389336454239957564466973381469472015787172977703233363973271683949910092547874229159106428006423382179666812843515333510454070464612620881170054968135424489009015378916926054692039144584512746047421918102610072321347447115668240168601108103801220361259871151478818271610802152884862731879802169688134944148249309941788168229685169577959996463740665301154955192289242513108761922881652708235714074096988529185744236230640991293074479749750098743510924684473278447084358078707664970763610161668996499628350766263421747559155757495704832203065809537929111841784967927908863134967058743214876184445445639881984901",
        "denominator": "16129821305911893471573628331299467032569070941623768246098457380972655583904979657802738294116154590691266790059497436865514530771560659444151264852859419048644685252638039546853451228846646220460877452480450187716763461122270047804065337990115073948548547848693795528904125638699116401187302662020426361573415654110429836500943616799794964919863671556058651230424576220409221687945034513890194845392260370378479272425654897610480085099386849342922164157208817251413991478787608629237429278635903851110382086727894841988049860140747778454388378946902552787011909380148214553213126654773539084071742275685401425222553450040755822311442993003270383792833841267490439295645242366527246943523603637899601051618757434838052108014564603590839318636314029310537640520565958743409456808878526552508520283293095851324261585124144714656405632444437094365476704319852971687519524355690025040424622637334061992034294886021294881038349034100198388903681275272964693459461850991356215437245862116332117226181909144421921661625866075509411128587224419279661688288842362627169148673428280749348082178181880932465713118715230159133840406419395359350186030362104685983451160332618922021840109933223831273738677830425004142323517444952131459714362074988609934466708426832291565386638993325515694068126796993127884684726004246712621641319200943142532087548282709287252101374475340221661691284785091879395475765314192441011751332465866703742065002725810081415343606340236748989545393848761169869082433921119093637894130786728318119309480536483198667240343272928352568239968131198443026807452696173935451124143094450369381608210977528634348164348729860663472219316092844246944499995819284022324181604618374292780671274461541571163650728451917746022968269714241917121586858185706121592597776723008475302892975049091272913395927310405467774241799429395543195972682300064097752096467520694535934976016528737940971568336119481716145806042604650132558342182988954566221157294925442898870577371675272975888862619744656553600086825057854276431799450727308485647393181224222858268200997529183307975285940939017464623222795891894403649706654956987283638632739747980256495676691989592874814327397591999264698946535308289115048944618306276513821706529621972400399195169239953901877652608161915193435905079009609252106801201554163663072109263955956994321714593280538347382394835130589793900755876262521552061825263677491834412284382955301455621591056623582226943709114259556929607900761294331632372365740388182281697659760768449923102047696870863607929491449041734458452248922063748973668478470718095546410425805262268907525509655245785002325194944996116963081500307475022856153662737506666317154031829140725809755844377910617518388202863269570938706950886822248747154939548875667992220986859688554278109395716002412225480430464861020427555643469855891353361237192607198616390101354503880729080589615041183919704686211839803700853466692261845498636519520306939878810625547650306136264733265195459399403026428507564762013633701718124688487238928799998542801765461604546726796369649627616232977441024616296044878541997776157141240617160735648654569800356155548295631562358465579644537516892402484416746340217095050144804450969249341041389039553805563980298039129226278113917034809021480400224116202823742156988774278322044625225549152469215317073165952835449778952918505542531224808321934238514356030907800547591563763469079544729650460838345639626456059274999058235945761125481063070371801540065103038645871271689250361488250302240579119855471815241260910164645007588400082339545880632198633001129519132943194954176456581041530884577400149915290587965764330829970434420515214396059596231572260898669472794097564665193819517568052218817347149822137556566089062074455941829357851468989442464596860106978673706710235343399957809180722578695586990660935879381980703065140332514792376799051407851393425200700884485028389066621496014345612791083086274320219952939450756616371404537471697830400681447894057136323606903605116108933434504919247096992546870464826353780260248249454003676615396836035380966273945427308692414376819932258736134407746028869514695513478202763903123323660969784091448076752826628506212775769075187134053362121197311889644807311589035620383058499448368857218614569570086417789559344712497494255235255533665476251431974593777385010931808727939072703715592839805165586377354122250253559500394557817102438001557228857299230497817931279692148515759612124219804025546149219686924918075004590827826857907619589692584659313329723900653369773761762270486725797871829405026967225289899077939576212326256904727729756072617695770616331428354473066313515515552570516059998674253242918356339259237808237465753545187200509262687528201383178228697511654672937429003556525642074541550426247373157059764348919331353127531704210480933004202894653298101499611669600894103734774444925874776727987555846352003635893667700661814946599317374750059144805247432268002584914889031864990714790428592741471072744022978464303860692330356966014941885162165308912055810134678052709590009680365928677855874205666544810643123368897935575556650060092763883020684693467510473793267512194576521409183076228543513295115725355423994829443662150238280297819234470394759015945245239008783840602698820944847447517126153121976490754147152612136945368950115255646500767027048115136661360268137172646468222345993820791193137741185368389053004096308882210407766399180091160302305102750207332123877522063143969122534237605252260979942069259350562583293070519543450739643918507295202005040517081612412382388129756494708743300287799587415742067950732467719931742465118682666634981194990907568907467490446027832010955692406007842305643049382802716807533138019342024730735202231115754818648480653147179150585141512777216050584395575195224511509551777025351266335507352085123271135730933854882714471752378406972926624726195828014789804558039116107768565854658549302281674584272404250422423288736182691140749215937172089606443609739782446394119205585541581711488616303792707538676324183771295474120359115471627314138625797405584544572052939624862267219261606601459783586358217272982095832667866834361150294186875735658329999920863178016545421006945690604173264759709898472421442673347190063018273389984035961756689020489568508910399588504427690580483638972046362058862701799934045816886198601827375083854706232583425056649331543027306213697165659964305440913822729437240084503575876181675335269153364415609468366660693914536430024236159691343710922832490850657271409846327482619238157512839488611296063500964563724620941278123010408233816593918288874102459660003578874286655446914827889713420958942237766126572622282601836056268242893210203354217836173119682542926541249637801547437541067917232484921746857578353638629797278309479633092611836885585844971719535586090461672590693478113587662417869079574356706712931078598064147249959005104914913795573506446317714880766923854931933676483679339240599365351087557942195397614782219776630190918832696167730058290570303871425380085128331594487973596750915861199340676182974829950618509820291263617424216724154824467318535848087304646537105558593249709296956728449808079085931682913281804653855797629656307727564794068269006652692662492768728056840369766230527058377489909416333852180522205174198754514676574631125957108680356590038492740717686022811406651084368826361184988123505787027756025440336764885020637735437244943551389378822600472123141893701515330918466207770270507610909364177697985267091004431297165991557512254075478985748516137453749676792560640079876079790286124254765238033129912342839086892293811421952521075237898540257225053378698391276793918436711773580310449767576400578906309494688808666298518598588362778565909769300068063176272801703558126146853889799283976111967916593653129579495858894142023256926578000808125540767717664784793049656517103780966185552689117517201930049479447203642397816243230725725698600745444175851166327635808122618393125679034783579990945895749536125875795769440100578810748923966852563874883021609884795944318113614025722701478033594459686208264815752431598673456671961570254847145327678426934378882858714778827810946044999137748511488732282503543109418607632762432493106972642993966801659562342880277089891902574216070587797872051542624431310689703515799584966402938447943520990662585296034469996655327608465361758614108241920"
      },
      "tail_upper": {
        "numerator": "103831563457661616461267560675900768028212768398320931818425347695447166405068040173631516154273413121700286865234375",
        "denominator": "196288175932087858448084520537377326739492074470694639443192865580962994802719477239659223624953705790260491120400465395712"
      },
      "total_upper": {
        "numerator": "39960102972038585700543986320040567248210766022738636211839253165499781219078099128305483591101801768898417719994275221024361687683557003459775127862149017046902425040212934221584755971718391566107603964091849770433415351425223306003374034003444390102025834855804986528488725486485427873144743008171519102873840464564524791787725969623369230408803013572705022401890976742695263968074957018094281450722682887616668294688666890997102519571153162739102958870930416624084880280301570671729220033043706675617863333556865020369508577636736164409653519547566306041354506972533256750852551351577562113313290653935436148115751979673618521316847414754292999835591970538249618962896803381144875395155828496625629124354668829332709787490062683554348306401589682539479908528947100490744237223445475422444980552459156817102284567784811326581334275687946042740042147332432189242075892641901435674867808457249792494397496871669497967606169073505701181426893155045378152008277155408473091970524357292656944353113111629541371993671717189610156019154701217744169498113472926132573672605114105103573684542548375065554196475929128107681464898694334353626378678181478730220098687652526396836439024777721050091828479743370538467898797033007416178483048964528141711916824172478133406068959435199389743435172496220731203073639707820951226810630248499792998111096833081699567328059059190527604901841900127555191319600865092508917758924618465387288487293297146459164941551327215031569727186824235523156594351360805054709251501760780660820571249421068389791015783073448394986966766729916521236538136761569827953281303980818955287789635159975969990593014599688308768101461049180807490614217973697575835254972326993421132982349693817459701693936198937387629632722761352806048261793984361158381784864619219438128037127472853465335838384359185160084574716443781507641530656271237148637353997122136005708953909778869445283973072939477003844696962415370494215897212665102856334041998056308954874326132319645935017543477316462950412292264490073390322568008282063057186670290515815131325867328185872450513629331213567714764775861831754388555848913834031121990779117159879717874428808277976068551186113700099291062870673676058074747909911604802704113213797945358367536959836489146879382441367333648941741030775132979681489382128613998497098570391767324385106599050731956509725824666079931862358502309619126471614768014933798487269551005875943531291510643071301453417469718657399010405756090403359777748943925987968616532550139076249925257243993560300612787855025274121342242409093465645111843820320734412846392930599648039271863005644814237159290040818447256964094251546349345697078947510936733550651758045987997888757889480946405700713723975170386447559604612925940184592291942366115474968506697617976702201413296727394536725911991060588429164740815391020135120660668224360017435339636911170601927276815514755224351935527494436455361315189123219375686673417801726390752875274603832943335137834957963386910114111950478401570179395407008751051033348457787879783132763004447791193063588477830346131424012676975294753586940729748463391836551722210131103228032877979307316048818718922055365132605739720541427089793434151956992825444656812224502152865366775099422852357933838007198123784600408779009203365597640658106115672508899753984020650121413173870254299365244151893087263944245046217901590497907817881517681234545455186244430615659281117718998588407179729040391612279123133573801487354446762905873080864795761977355198467296372869356245310471236976267026383194893280102635449836264896150139113634231965364153973177015694231932761153553060917956615452004640328004876489109634523958096328941620338348724137178563238183702921955984478838266649012672050028034455926378152068330063948509675506753820504526315798186194059336094058365975618200820337016231993038683057923562102134919622103380086177703200002868879059433993307708943447408003206663807544656322565878715328578302540057044486080170741971929771480483164484041647716581524395197416781054845473601195654102769180413840978545808644471339807984233012363763314994409952512637034503405715079041396747049366222142706354769711714369336310489015698792173601236679900600690496232079512195717941542416453628705796139233077485917269516221957467653433928962726990656961029157363083206179116377296261530373573060891728603789237498947458755579039724294100103074650183847313599689147005056930439792408215957050599912752094696791154151455135365042571528687406082961688635643613703485911468958310936658274246251716325737787853581355803961716123787771729827641504763290980426375617443793428290447917824517461685623101529435583079051934693970227000403732253059146262737909998161451055807066843457791600354246565838879326495847962049284954244403899657683726899376406093459957913059971196124312091668488500495123469007967066737681626635412042936537590540027162900426444711851801433542267690048204155876159981636202599557058808939209212595038539301951834218208550269121704286953223753953668416146454956557787973496585508457243164695350718659742767376424227126514615062348107861895436507381650406412282540198982878820556385309657371311290391125340342658396547528958027385084661256517189561001041347010253826745719354097327583819110572212589286589837005393437692185645985347531869142954055870481119155674509933867294381355395993351154553007431714758483308226924601558006504543974475932481087062148475218280866084096991992882582557781891545660536304995121122217690907115081081335795749898759510101044712653986339784691079675611935335537951116624087789330903425634360070194469938128483591351986516877854851476513049905775566007125416919248473871211519750134104376220379810786111303329006731510438657656029574053946790778336357794238040837585315262634674130839557935342886771308014316490623776144129298493565326429314552475432978582956385457776825540750216055567901925897503917251884159264836257165065198812095467922878723792360590673062701881150012887207833521604285738600856387162459910557543977658679987842638810662749667409611501160748544172339123183156547635451914813183432281248141693002259099729161780559854535115675999269374637783392602995791239427297049975972296986663464408624726037002691258243822999867753026893706904780409851375234037771896866735170625824637601200487887246997525407962567020504478187129455766100157589299974522347920589115517827122460790563100473948332274213204610305524743290050926077742819775730733386180867060076430709677751907971712848013653223275125770575173599754323741639898208626264307752248355196540759735406733868326177480199434671741489241743901473753804148338249839752361900940696274521752856431400254807835432065764238915498776860745054420177460686449095699968155842446857035358587322301906405095583695902251331403817522584518388358285000219901377873505390910509155026368493389277283355969462642809055990451030796985270374755240492481921117541176814700435014298409607587315104198393537641601309858380049501236140240215319507151803838397613189004578451486084810667290056890336357398008724520468527515353876573618414410667512613735811011405703405344937145686148577848500749855602655196211845534408570188972340894160381529016629292430007891784975531130854376295186281994036960722779880757239102270414672432668803634098371849522856653402484963222803103677800034597665394043405894973732707971959428731777120033246767900852280173355307348563298486545980231402240816472848572086485245569997393799054697054865465386404172270454033557969872098248118012519654955085040802025199557053032974664938855862256737756934837944460929750782282345927859785312241378899365271356154519984765657372690015102169640455581684023844378278278371905810737396049329210846787113203866846227481108072618551133625945047238560731242726039868522648915425493499069493800000321583683790252133013271106503626750754438909016147654266369999331497695694866605327710185279411708395668963699706670657652243596845443597437877900246299134042340177369569623985693213740136936614477548754119916966908306003105609629267244887715898487508645308331612054304036240299388097547076110201780615469845566836713366048510472358186673137476187180531303195974134218573379098677507656571124099353016959276612114852566086532443958700532313067674297151327356763711893286798201976365609910108620269848487336958817693442943355176088530049676999757075196761243055660430988483888122516771",
        "denominator": "1951708378015339110060409028087235510940857583936475957777913343097691325652502538594131333588054705473643281597199189860727258223358839792742303047195989704886006915569202785169267598690444192675766171750134472713728378795794675784291905896803923947774374289691949258997399202282593084543663622104471589750383294147362010216614177632775190755303504258283096798881373722669515824241349176180713576292463504815795991963504242610868090297025808770493581863022266887421092968933300644137728942714944365984356232494075275880554033077030481192980993852575208887228441034997933960938788325227598229172680815357933572451928967454931454499684602153395716438932894793366343154773074326349796880166356040185851727245869649615404305069762317034491557554993997546575054502988481007952544273874301712853530954278464598010235651800021510473425081525776888418222681222702209574189862447038493029891379339117421501036149681208576680605640233126124005057345434308028727908594883969954102067906749316076186184368011006475052521056729795136638746559054154732839064282949925877887466989484821970671117943560007592828351287364542849255194689176746838481372509673814667003997590400246889564642653301920083584122380017481425501221145610839207906625437811073621802070471719646707279411783318192387398982243342436168474046851846513852227218599623314120246382593342207823757504266311516166821064645458996117406852567603017285362421911228369871152789865329823019851256576367168646627734992655700101554158974504455410330185189825194126492436447144914467038736081536024330660757036143875011606243701776237046189586021314428494695174593528280964756127886196313140280138537247234153880284499494133366701225974158823289426461224209846530110801738142682047268779160635423271971712009840470440712704330983484025511650049980940044022520907204559061600683257730956860726712694558307755828003672570004038848132097999977290857559768670457287653642531155162666039559404141663502512760032685978590763339861972708030082552376989103442985610505832000367448247733538004326763334574928130965850452320701031180265009598853621113219409958302919222841614505249795461320274561509505611035976879730740737852533615108631911028572530772302982920922298815059458172426490084258660448302615478034422127195965587591738405744514560162719504922945388053803231725220938670796312927465786945140033269775050801365061991461027765107799480856904976511963886410337591476130212517851453449460188802825406388482555992116614127517056254586970056085416831052982440695347771321374496559468465334049869472722119569713625813885894956889561115661522436734537810586668284739985281348588344530152532861537204477765594593191238306624375637851326027822980457169727184719724972546455618083583541057305492098405747685413955827058739410022315067651236881636291879283132086248183471734232859852562853756709700305471032583202263894969568218751343419983254284267031632616247803269469763683305335018861957139725336085691265687042488032725088650587327766197849415336203649677907893087306955910384799823679013620854150153942360727604941564190270363978571821430303581730915014090114676449013487202945843094821343771419045374335136989039543980700614426307166268501067521338567279170266008073786010473241616062734636379651783961211891599128427118060541672800995641687676967399652291447448775053365853080293089423253303139170646278201806954042860237079739843866258579215379758624912287705761439822394801183172274886046549437096183208631514987986347877467676150423874399293740078286571110073502512089644192570129922045918196409963085051556496034593136671815086126589455351246306025237033865418139750161143857484030426422564882340941923211144020243568739006208085805324488452161625734318476899005128478644344496776511009168961352300027747722538216220072944419518511938476551394894910867432022166025869973241405219665070881980234289877592685220350018604449284807022688435077061201017735819147721053439192746614305673541550580939949034075437478482455195180913495156435336219049180945575095228898736098171326243988807411490038183934444870463017160281096919147396704351782139595211803307072263337269493211278157130862534432277922162977343875065217287092022049251745868058097643220456816664874738647021684702273310066350078433252631723452362917980456552536680710212196804883465919573522626423268925847063586322748856080627797149586733616425035951659848792280680699547741495869394998188424691733206890235969684842749970406913067030596287091084055582117915087075555490167049806821970352802743776912896591979057742625173234728893821542491358008263034260077788430688721691477085472055300484786741188244576102830891241023935377381861032443259839584642393121117050367774796733356178967651261620785190912367364565672398910215425428909430339602691019527601575932152004231486219239093728431336209468192893508550253049070281453012021708186551907707836030847984086494257408592439943133791780079608538517402344757156521434939304428312774701572855663876489641859721717999802026780394180767143771973192887807968104622002378358753026296044377860391171324277370020560778885651922087817927636650204642354657271224429845502847909568767328985368975543759090511152223653765108709002768006303374362683120178831916036127370917765840929374673920062844712926557334326541149572264527759155381251805466068570389642963945933226592810272821931536024592444597890222654903865252315734369666683429575075413495653374747459339734300791030396578917432775087186989180169640420263826642750235523578572990380381418072578461532864757539496914139382719442609902566875101898268963700535859757939334823750077304790222038628594111740838279360602662832724593899815837803566343969367673325638781126948918982808975319128733711509700340384992418959469965006333056466159030808677220802123046043142120711864598622165892655765020067503226596389602299915807423442996440808451082037787243724121591869695189789566351522733049039996468413684465576082624696960914301113217937078105628030655128397822842379676778513676013688423875850531387090122572758917612179835226236326752368563452972066905010773721486075729893218405694608334333530654398776633813949344290030833595752811886957699185596611964014657929990424444540001995941840428563104965035924897715162994563475009997625211080188068351372559371479237789578158350209035750560238520315617609809122386917792019543843230030821112385146419454142594431854569116706304051857357044855680958350572550261906050224932681017982715567567557094288745672365943963658908032932575322652589021662731392929529840591405625396927817059053578121966823683616712210679133894652884259396291807864112953766397618860433043788685309076694174655323936032010769701315287296194822162808457390078434605860358176947481587694111491206173987239942469217985130675531369766980790274205470675447035604206032263155887241578063805916945862383473910851744107152562158628497161512264660510365761817245039617694704569264394280004443500572797786446763974854525200048112523207481594511005643111388648592972253101178756236295337053159006768442470990300528122933044805206860819205120221818139954424024839688255242897708330223622733760545542837618563862230989772589783214824931764142426777569397733632507098363116551513188413235035340082260549804975812161625016094877684741713893774063676279039376396113843186826078049296275865530366240810150323147394657621626840008760180204781208627989703383562944200230358479078280748551087497165987906638169718114837534657126900169137883355041134411140202731420920033065501456217318011536186957084978458982743132957275570452631903710891899837449665005654624621034826593802008719393483529513967551182056255050103785723371124231458822505344492064130842124603217564421876744470047663448857345848622120750429191896206475082085308235644329009006130533263769320665713361109548117907832028679118998926191184814088115938097783190432893837438959959008438569557496908451875383219581433535987013111640730135765430917812809530690198745277991125643932782836825568207163208813178904453385693871230971288102252170036100619799989160228860845614796060309262491747297112446878842064929622031200042706044223439488257307350000836504584649089659059844825904488238165124471444895667569890136606182928716239651523564254331665943689802269983000807043488513527876920211480144541123542518236657556188593454125411749780934755552201166039870172820820170869595294640624308772792307097272320"
      },
      "positive_margin": {
        "numerator": "8832606478344892050966239382140320525310673575673262732608580411942501922234464336547799748599565867942664319935704525493819767900413991358782448317750725575247747849017135407646933995542713250786550329661512047409794118469643588603923613416653708592333522386493744946446254570579399240446847544440270640885741889119525463627628471196010538473784592884372397570143366324042631637958772386423557956588904732778231504398939174274599737854492056523236587704626255561442443943030945431714003534829902473991042478795016876644342249289025865414871326766813916139356518902415092272617156779112393616003729730012903163182472206699667841175267639080599911137730399295908959906430054777600046609003072508020664056792072411052397839253995242307940632473260256124896454045764924708069369623412067398893293304502458133153606727215726435254292762456476167715524883235123050112670668534060890072416675020685745031506245158544919047534836754647398945006742702655340045706594943840379459727144375609247710256087163532334941032746527688805812644821652650576807108960275220814613002132006444163204264046451814755154585708184443123698402330724336608407934063663887944879841072353645842279627307770281039511231020693665099062629843237972781487152896312312403339844968818689548579225623519610295231120911064683480648097656455025354453654360334353213161453736722113894370278598728713642921714294574775379979994589210339625142788856090781391531259339948429037116472857852001134123647629568267015697380011250580203545378243869072501490339929201793286177386255327159871531959136866958768919554407644356326786369228879893412091575203047048148912604140308140198235361970131673039516498269379636591695394381643588814528548255552345793068349517368113794089846293124228993244538452027399859435823409967881199663214122050647635227184295754791379932506726830140010526286707686456747062737817127964965494348540220562826155021143821955187496366316463696156773087890876484706484958819093155814209170416998054817046265947411123124227970381309935795883625330168045111896694082687459014935440689339907056111610640126960115720473095741226182484513717410855411016084920577760558024993184990542377762154264015698484651442595631516498275147558771683750197448454161108143670605550461713673797457772356144518402582088871088306133691506087346583694560131699445522716587593941671991105919710190102264191284216075001223372253407690614311827609252563843371963802303215034783087250351977760701658143712511993410177462438686282785602870637248311092126450289474061801198856608077125394575643895777195533503327053187826181498607461270324173401661062304262472743673890165996849227286883762598442785882270020932058739188237162697685753539762233212292410589686220065642028921819711362275551400192982780201499978552939899989079508744179902445352390165143998364191080680923051208797081839412415797144716960463068603541506769984826132754740263320969739720421554968863257688798131126766742649267007038343118865680292258301296284040834284905003521062552290318431622864411162207712192207758349306057365954601645708758625335086787320241004002602543126888861030359503127048970418044492554286969427315639456369360855993777794819230589363278374731040638737322444425699691784895055940978716007975653287400906512689569431668748147944179366784926519415285237323265536097963160276072707961991429439491215321911908827272260573598109111978415421919025198249535007147911526316996971462849850266480538884612793830778728433427936752823855827107998619504783876205584294921506527091565264837787870053157867852274799240861392762261751194184830012999191559368086925717869772293574535537138576591796772755784075012423999589983949658885750869751018023581894928508382084658879123655826115539916080577963486397077155703743552184017556701584997297294689776604402577690814006796067599733813630517337996447433703209947370937624836437044331047265108363241116133217569217586578035392272029218791323496099478926509960461983441681365805766220089450108042354214426841757759647999244179963941413556980681960445617416106837113619815313117104089199043189966321154293800143537367658048173400868352695933534904562049420654452178342360064260566141416478508377630056966800851750584279340904426150524633125663928126955519518883345398523570087115481857979884454290764647959092929284906131886544204426884646216085007829673411905691240720881655046859067202119703942367304846223797045727949653686853537764039942191521155997165476035521613452041912058818024260471093927198618532631467063347351110283486164140553224727239891543014640989734600567826418804126674303206003927061860551519357589083829220611881596940885149179496162801355494591117111268989212327574968779996456459920172453418384214697061838172454937548302930646259537673673450804245663375830506312498927394012327197567917372014659093145036333837218632857218789969587618916069251754756158310231172439261929990502959197144802526811942009307058898637292710436316423801768610154944282852294960406828284492680873346382556630765224925883183367238641414642053473950511582492705758727850036515730510023387504857078949944333552754408873465652454149240411763258750641353909525853322933997468636920120409043815169690339984538901067169506076963123787647076438553590048695650547737429358528536574096352770091047120967208631352662152182595843778621918424138396797525875465152295049460258107515540807889288404383291801235162541764900952856304272220211265212491435678767921590353261595288129068967936015385473448377848773008382988963759636692304360493608964952147638162404892374129912026220760923368934761609970859588413176123813804136164198979197974938669480470965160795252107722078476696615287387714441699036593307793912188458921053971486832349084852480050756527195970788800532173613138184901667885378945311520617674909843657539830825770349357558282171344413628183342710153096328063825819274119140342886984228840453847235241536184166961163654545276912827306597694545299065167239775364250759550753491002112049455206180861985513179750686338719307018573076476334129641746213246296667648465542151962549442112795401699978434147027861117066665336007260240254064788879072135094840624445659390549876644124059673069398273788314126836585489921284677074932867654299443011321837193168345160220425629467671012417117551810318914816357554738006517008437599927873224723581485815344722495923161470553287280739897238047033673903437354557127348101651908187413653239570466496725177880497249718834503008321867280787932131396691119759852809661159791188954966394685068914504374886932008658887674227984256508410856683683936940800867166887434743418053452701350090355792133260986342355231786221079844630241969400014434697450116640631638571434574006906444969048267974591339724196944833297314322411239428543223171304588341923188353037614182367787531820150586677519307534060684638768620191093458494010246709351411156656438586775819527488769290190633508521250073054795156565096789104712357346064900977825488399892954700137538626634900862465209063020467929916279901328931940244164501921004884421155805064601599661644005126251431927039088193088007256395369666739302910653422657865060722439714240953119548102899045962053105131219775278853414324183385029070022002854179200021507206870231751087434581260744645132839848128174911682788272877612560379989426268166988009603792960459121422588364035278971466807963028259575773342410182452974683736793431650451613413658532167796956026908881193105670866385692796430778705173750029010562973874332797831489442856765438157314937768749718842083659449369021270898914596376941730515559739001403680680435864743588318917190432672595709338483917423396886391486937270394263003616830107051928277758892774836708533299809522562421980739434320442348706791279621724786610743426187658652547493982427223463071584101217340528669209147695479133294184721021766349245699271701690140851806198281707628975879466543242556105969174395210124130004006364091311582736483529348474794669817090731703479007055979393551069581193387006589335674720164798026654365235647998247796905865732484118005622652861256199399950239378391570872582954076164440578220452181260019150493066635239548554427943089765289315589344416231819909538407023714181590682291055220200946714675974253792205116148286356217261952501790061510840159293393716815326112197346006330284444987865798334926829925945449853062466704643520747196543121122959947288331323789309291229",
        "denominator": "1951708378015339110060409028087235510940857583936475957777913343097691325652502538594131333588054705473643281597199189860727258223358839792742303047195989704886006915569202785169267598690444192675766171750134472713728378795794675784291905896803923947774374289691949258997399202282593084543663622104471589750383294147362010216614177632775190755303504258283096798881373722669515824241349176180713576292463504815795991963504242610868090297025808770493581863022266887421092968933300644137728942714944365984356232494075275880554033077030481192980993852575208887228441034997933960938788325227598229172680815357933572451928967454931454499684602153395716438932894793366343154773074326349796880166356040185851727245869649615404305069762317034491557554993997546575054502988481007952544273874301712853530954278464598010235651800021510473425081525776888418222681222702209574189862447038493029891379339117421501036149681208576680605640233126124005057345434308028727908594883969954102067906749316076186184368011006475052521056729795136638746559054154732839064282949925877887466989484821970671117943560007592828351287364542849255194689176746838481372509673814667003997590400246889564642653301920083584122380017481425501221145610839207906625437811073621802070471719646707279411783318192387398982243342436168474046851846513852227218599623314120246382593342207823757504266311516166821064645458996117406852567603017285362421911228369871152789865329823019851256576367168646627734992655700101554158974504455410330185189825194126492436447144914467038736081536024330660757036143875011606243701776237046189586021314428494695174593528280964756127886196313140280138537247234153880284499494133366701225974158823289426461224209846530110801738142682047268779160635423271971712009840470440712704330983484025511650049980940044022520907204559061600683257730956860726712694558307755828003672570004038848132097999977290857559768670457287653642531155162666039559404141663502512760032685978590763339861972708030082552376989103442985610505832000367448247733538004326763334574928130965850452320701031180265009598853621113219409958302919222841614505249795461320274561509505611035976879730740737852533615108631911028572530772302982920922298815059458172426490084258660448302615478034422127195965587591738405744514560162719504922945388053803231725220938670796312927465786945140033269775050801365061991461027765107799480856904976511963886410337591476130212517851453449460188802825406388482555992116614127517056254586970056085416831052982440695347771321374496559468465334049869472722119569713625813885894956889561115661522436734537810586668284739985281348588344530152532861537204477765594593191238306624375637851326027822980457169727184719724972546455618083583541057305492098405747685413955827058739410022315067651236881636291879283132086248183471734232859852562853756709700305471032583202263894969568218751343419983254284267031632616247803269469763683305335018861957139725336085691265687042488032725088650587327766197849415336203649677907893087306955910384799823679013620854150153942360727604941564190270363978571821430303581730915014090114676449013487202945843094821343771419045374335136989039543980700614426307166268501067521338567279170266008073786010473241616062734636379651783961211891599128427118060541672800995641687676967399652291447448775053365853080293089423253303139170646278201806954042860237079739843866258579215379758624912287705761439822394801183172274886046549437096183208631514987986347877467676150423874399293740078286571110073502512089644192570129922045918196409963085051556496034593136671815086126589455351246306025237033865418139750161143857484030426422564882340941923211144020243568739006208085805324488452161625734318476899005128478644344496776511009168961352300027747722538216220072944419518511938476551394894910867432022166025869973241405219665070881980234289877592685220350018604449284807022688435077061201017735819147721053439192746614305673541550580939949034075437478482455195180913495156435336219049180945575095228898736098171326243988807411490038183934444870463017160281096919147396704351782139595211803307072263337269493211278157130862534432277922162977343875065217287092022049251745868058097643220456816664874738647021684702273310066350078433252631723452362917980456552536680710212196804883465919573522626423268925847063586322748856080627797149586733616425035951659848792280680699547741495869394998188424691733206890235969684842749970406913067030596287091084055582117915087075555490167049806821970352802743776912896591979057742625173234728893821542491358008263034260077788430688721691477085472055300484786741188244576102830891241023935377381861032443259839584642393121117050367774796733356178967651261620785190912367364565672398910215425428909430339602691019527601575932152004231486219239093728431336209468192893508550253049070281453012021708186551907707836030847984086494257408592439943133791780079608538517402344757156521434939304428312774701572855663876489641859721717999802026780394180767143771973192887807968104622002378358753026296044377860391171324277370020560778885651922087817927636650204642354657271224429845502847909568767328985368975543759090511152223653765108709002768006303374362683120178831916036127370917765840929374673920062844712926557334326541149572264527759155381251805466068570389642963945933226592810272821931536024592444597890222654903865252315734369666683429575075413495653374747459339734300791030396578917432775087186989180169640420263826642750235523578572990380381418072578461532864757539496914139382719442609902566875101898268963700535859757939334823750077304790222038628594111740838279360602662832724593899815837803566343969367673325638781126948918982808975319128733711509700340384992418959469965006333056466159030808677220802123046043142120711864598622165892655765020067503226596389602299915807423442996440808451082037787243724121591869695189789566351522733049039996468413684465576082624696960914301113217937078105628030655128397822842379676778513676013688423875850531387090122572758917612179835226236326752368563452972066905010773721486075729893218405694608334333530654398776633813949344290030833595752811886957699185596611964014657929990424444540001995941840428563104965035924897715162994563475009997625211080188068351372559371479237789578158350209035750560238520315617609809122386917792019543843230030821112385146419454142594431854569116706304051857357044855680958350572550261906050224932681017982715567567557094288745672365943963658908032932575322652589021662731392929529840591405625396927817059053578121966823683616712210679133894652884259396291807864112953766397618860433043788685309076694174655323936032010769701315287296194822162808457390078434605860358176947481587694111491206173987239942469217985130675531369766980790274205470675447035604206032263155887241578063805916945862383473910851744107152562158628497161512264660510365761817245039617694704569264394280004443500572797786446763974854525200048112523207481594511005643111388648592972253101178756236295337053159006768442470990300528122933044805206860819205120221818139954424024839688255242897708330223622733760545542837618563862230989772589783214824931764142426777569397733632507098363116551513188413235035340082260549804975812161625016094877684741713893774063676279039376396113843186826078049296275865530366240810150323147394657621626840008760180204781208627989703383562944200230358479078280748551087497165987906638169718114837534657126900169137883355041134411140202731420920033065501456217318011536186957084978458982743132957275570452631903710891899837449665005654624621034826593802008719393483529513967551182056255050103785723371124231458822505344492064130842124603217564421876744470047663448857345848622120750429191896206475082085308235644329009006130533263769320665713361109548117907832028679118998926191184814088115938097783190432893837438959959008438569557496908451875383219581433535987013111640730135765430917812809530690198745277991125643932782836825568207163208813178904453385693871230971288102252170036100619799989160228860845614796060309262491747297112446878842064929622031200042706044223439488257307350000836504584649089659059844825904488238165124471444895667569890136606182928716239651523564254331665943689802269983000807043488513527876920211480144541123542518236657556188593454125411749780934755552201166039870172820820170869595294640624308772792307097272320"
      },
      "diagnostic_float_total_upper": 20.474423034794455,
      "diagnostic_float_tail_upper": 5.289751303898481e-07
    },
    {
      "name": "G18over5_squared",
      "a": "3",
      "radius": "18/5",
      "finite_terms": 80,
      "exponential_upper": "6561",
      "gradient": true,
      "exact_threshold": "121",
      "strict_inequality_verified": true,
      "finite_sum": {
        "numerator": "46025204214191675295684679025696910491382234190193293354579564799369959643811675846791700052083805465679614085632518005148489926997650731839899312640527742337159930498068760309053893291969144795324526875087172789694902201217304947181732933658193356935764372838638153789924681304239308848564124020242873905541514043909433718814852215326171576445062802989196721843396185973632783939758744265417974187617565493365828733452676255965460582723202477152117049647737935484956865217899106979893434605849816866807086521434390847289115402503500887073215864126348501995476475164961957063449324851547605416011667039653585250902956281080910087096488152987946837039772486689851814791820521235472826490225244695895028049836462363252897873374706461862757775953205986640045192981602229108066627227866965378479547017615015383574855702055924477863794703282183791360477360033031045615511027179867546733992194675239492084676178589870593716848471168636394627413015521808186488117426442645225837995144136041012991697105183980875179343385780546913741798565767655308611033257997769398870731535965620671839512257696284755223623659094937853107872303349459675393870498831800797823560731948540812277783909518130155628401375597914430333619960973755351396536386933195685738724604869249528634607047486110074968556589883338895562249070121120814095588502881105118206553116496246259724124177478391903150345815131589951834569937576744399472255282172943724029735404890796339672377582381854168943247267965372896977904456449235054565315853674883522006299998706956213937812837466080395166639725005842232271154904963628564703935169171038284922596974421483454403958259464484977432837601752039899169578589501070454546763456900784849599819853603898077413481810136402871194974131070388067665122145972903544811756025806561975332679008823100914863634931435159391550106942104352831463308068728635799489222119012668382706104574595492168635025160600230824370100898831067654935387580363832434561944619651603828664207661734360979754032379054855078276840629956511264892099216232533563394181760832598977834700327226205226579658929768480206157491196544333564926651310552290559053291531632950203115911700731776068103386643103642331860876353860194189245583726057204118757041460793912733288116093138647021398625662952965374296830708239302617237432379339069615010769659672284426871318927479350538264933036070519182057293217920070859874014906849079189492887724954076784364799343280512898438305308720124202469147337339113571871520227034251595337572668968452417483862992551316786678884053197855762128951392440967152529653520172004842141420765052098707400365279258739738061961836497635131886044474182444195229408119927889097947029378859433373710665631351875498614741154685681081764887311564125826348464739348481811006869318018315181562358221785442539294923782698217259203342583655790797939101567172722831041154902918633647267102074780668850217898232045901703419163477905286453690428037304657113479843578109000033698619182777260645901456598732718393521358558536806101594006183642777085337396461223417223843613704332950303268408166404074347032110283703030924787240268821949944639978570836439803522932539174752694936423320013014538203106305585608757037831253233260737779304936683151171810669347911548223555193113798525658434797431187861566511262949177807969291662057480385024744017893489866843707017779865736064760284759857749925470190822427118790296502245817684129116823657165747559189395438964983252017632288080030524476526255682733307614637959165151287652925658557616598932476013442677627367948397749689359694571891535924196267197861991872153848554190741002578533372858050679588380083656944562149428133022433215435998646150163034624632462079744814884718498878978055039839359166161458237513907222301666098279262464322596634418838875723985268641099860255353402394726659439217003423638220788898150961831298206476263103749610890001907950446950646093390969168691278955638142957134707477297212298273243041715474734113446430419807986077563070613104255053954540301971677443309808017444342993529709784600774525842801560351325143592998227040054177919801150141775848394096819858093832847385186748113234930988198208335499910849896319010312868912231211931260502712326770433571934412560838879943781429862563977268602410382752762614596418373323934113133903328799597098034811509612235394935350452642847921932439050989479965788619008807459936411823145236180029761170492425080633421990123862951722799286392418545004275985577762244664519138402462884033077431134265458358616712712072110088509338343251378143089915314063386746258414186593549597698396353071706628013171364642286532330981683246666499030670057135760672549285571955256507077281158714907424693256968243554293937154822203925858206250637226889312210818980267607683350501240746098291033091708275211562910981897582535843767559086497074737802387580864686197405068802682687997351162879437719302205605262046626710085289656595464119023423760344647603885915368482209380456055079282332343811263807134797926902156510055352133522417973976718522930403671111070211413079681759888270712405162467404378616843305816952601414986137948953810076592625851542596254372008461669523180212685622890881073829367664283720332714358462277065262569801248304832495236980917781374914807562396199787403203732067823949537763301778727223528305736540018818332507183990778971736231993068695478137640510781894559335716401338993005465051330255517796534852382779451264538004967350256615995774111923610930545802507707084989378923587864702912971594569432917305036924280408165849988006171681795813273180125927305909747226792936874753495873579204796899715598543799647681034254531057371950050314820340854199541313549005036208594241655414159424013196770174866564506731274155277965732977152656666005758961240999551888005687530406364382025436461695905530711544861207597859867545703011999858278684230373135094356478348417289557589518792431408152292257370800832754146694557732142585449294470535169076709264931442345819795815107955980007567893102361216087492117203554467226836401786449923511477852811224641360936413196295190821486012619328805726491526116880267172532978444244329336894764343169673359192208532469808592050749499164636451280682321560148166610541390128204300050688817754352206600302184631906517915681866441671929783551264300942650291707301020650428383098925284172119872287216372566980859742744275875061562640459426514480894263682663837307581168485178670756677457626262832034533181988060971754293643144808330808518334571612796027151571720509907203259941859647367503680312694207157415690412137075761344379561608922489246366095798034685044439253916658989814455191060737953093755539537157568327467840221061747442532888290062420745226079015354682486834528571780842088123169426562302235052455595810777127604977934076548926518575561141980907181378826575584510642653746230174045834564439356248561979225611421739394716413751398700259075649098902269002905354472335945600937372377843692552387796872398681785013957924750271856655859426132756700963838361540778851986364090970177255220308644237527772790871229147350837931023571997670176510950909573836157058314624467291665827105886132284445212862372001318832032299043187710681316202397178887420986241490686064387238306190540809617053904375484189802074093426714444192497631543077793408305885056240488185602355125554117000767802909476598809759746987012128824233160250494707648516891902316485579435218641743902347525080824358871193547715697508235099632168338026855724465822313492617425206044135651336709420691234138311929514872642350014156228097981653682416790212707351499803240927675865375160275850123500693206844359101011509831135844051505024872341622338944758005451417951293701947113966199695620729774506777919225354765116981016264116740568792342645988924661010393456344935279990253951220444080310806092131799924473764077116381677391688274976493430549363739006952094272422817473028492857251128948955342763764426378393253056730154736233429041883744833234748517116278782064592697864628404900247550636808954035280822663637873120998275430901005152088691154101953227705893760812405226072834733083577110481009589580727180266449614370432808754016469239057889279601856159512212973417601096933697588513350326844872852503807433998660560158111989152800772962220129238911186230117048475899665803711671999595192088564368035707553976082129920302134151047368098599389453182721680840749485336493",
        "denominator": "408529439627320198443821724459981328807654572642160612991700584356014328495800260643314181966493639546990877837886236806128290443162458771094107035669835975559638666140091036109098618192684884445810844442996229754412509041183012072830551405301362821214100289478123890206209664883603482643864613974275971123299096480831403962411830570325841439091029888204313080301615559789330114820538891394908555653124663518723897434367018010168883534672401408357804468050685388660812991074810294419823855350278323401399160093159957291042159388737215285336147046086204311105525773783409089287415225101074636456920506947963011959516052036377074189232926840031106789511601945205921643539704500628078030345451271449560585255654390892708595632299920735774878604771470845813444722839851610242560207797285439752327867175130306993023108078402906652245859897601346407291125493894207162223554849629459427316961563004202363212041020475263485866298874674020541953439789540965260942964645846660384146160589162911928969056228009192341429671179263188333188756804011584859017587867403977574335851745968007255040219306020398099864354679184019030476061328105030739403849631067789374304995767734779249139364163653548416226243409187833294570228398735080708867593067037211517133303356534769591544016770365434181975622039047981118320721767245490014503294791485956489304079455643102465057533088004737683121112023263792600550929297354287859418322541247554962018853258693362234467926857134616970097279026962588940304863714312481871621835829753515505470097015656789980037518349447099136599043330771215738041037034666888123753471831133579183130732102172233859611266004899401976563623712765313771749491273422900496452116848006755794738036244551802897231084829239089119098972210521058211234674046117280907233209207001714658964651385295087584651355469292855726902779368306587119911790867220588958583270875653452987732409797943379918745411823439976569279122010107431805658701151909900996187587349059924455877209637775448303116192903532766848940130103620481587557127467558899403724492814110058255103228713282246196822328400679597509164039433882635844162397864341626201123301632582465461933604491943309191418050811424946893840559661515115689774131798136555151794601586459956141145132820922280721694339334307817571678354501122689505946395949708041742291870840539669390665495474639841936288586427704075986900179003959382068600367454176474219855961354505824798415814865173142954832908428401536717138038247265054619913884010866202962307968768428498914429449425918942069800395493832895163212994250200814522741290922153144097877853585004707330258166957863071869236403003436134806322826753117389236029837265470565860332288913926314043643713640529260939866724243844822568284669874860058785700106849971660009872925808318728181770729427716268262599178497945500139297245814108696518752714412758185646156187754589668810679071456818951345623862848149510975064527085045707543052537505705080723669119474108615761601606320209135477983548680648493713759101859033192541168172179434445851306783846501364511445983022464969762825187330367911895285830943675428284180458777942549544190288330905180108323536285964422376303660602400855313799547912286701081340318514263482582767225940351267018238266910920733609381450594009563929814253481863400493388093359570406111316063878918574151387599736470271125548918700723764986955602093040992913955233775938138054629932376744963043568474650769159723294396096837044902122298822097420278904523373040754668705139853599672866201620541564259787725803265728914342474416333788292358498252563789515149297648384371610132503702026724290852486221038371756443477720723952182209719600861169164601106545711381818198871195215399477946057025322576597982122219311561992841934265099630126322134619749844491254956847442615088919581369905827960111749450065815332429565634691890565563640490762586233065629622994774855514303436353563854118396166294374227415535409258213846739104364852921544711474929726083768983568213274711368595541308889034883022202178861818656057805393619201779350080662895368981862378485103011025110790219249468219302560008415230714568602007057191167401715170002994623490654562290178228012929350297855630475944335343102144637173083640791176240357315402178322636822235411228519737977559602547118322023838945156223113627223354907126785701349292734156186672781767203478589756580582555972212641475614180670794475955746956576280820158471940855194733466377030451200877072594463657129780917305518839735382443860794442314936089263075980422953126972587237934442345323712844830984029610275596807826738995611952369929435713673190258821908196467017851566694012429903699211937012518760209276766862307708025213307247246566158482032413750829429103084962618772723390424495078363503555595451175991405820278575709788289548768318926857661104715262008458330587107684395019016026597305404110110063096484655982989891716177432643812548238832279416492317193508755808339981180655201651676551241169132264828054131081676224238982237161449351230293677489363378441884538290323996723880824863093627374555525130159099487572553864729773012900498466678629184809280625347313058376115582291137970861645066084654311895499650524500526293112881342213869874822391379892370628542017412086110751125105239714859402837378758291386252729636830749395135209779090158150810133091561115683220047132433375095486791267355476927907349395219694184816237953554543428672715133585639465669661992308870415279240345768463620277239840663631741427500726130541026463788654930628187198630917402226492015798055459512851802061946355754995313148487771157653588323751619202156858959068880699650511745850773056668747852442124460777064542503704917656791588696991730120511026609261913625278961214024729818103656508776617734389966887469071934647808314995351350146156895892841507026406214659327762876901727811139401696357617807288061362142135859366020891772097781960796946478611406246759021387817395259513447660278652480526548468162971953202768934684582752273545908754145064706226086295872129899599609487439437488198624585517811232462198976341733180511056834289718896143892557050390871467160346509386587730348640931218944451536144477181547968284835442794599480754276008729400404469021025819491826414031738896329298054259003492652476032526703927940968467227174820506499922638004783840180442240277687318436361105226091465617685277317482727285576821811231176170138563915738412433385422199391253489751543850098002340568312256570129489418833216039810872837230352655443200050320458343299062774638958888477604556121930476911265282089806379205470395119726059795909268322453270611665111482178552698504147332023557363738819273830517051989460105987559309227278157622364942380151898720495299068988591600235440673949926171215054926686702938181385345622996251749916330555204079751396776668765257338039025103409930463589604064288264635522001583615136116034520022340594147521246727409974122758764925818637407598675169769157636120871909560774988697249443116338320984224812001984152618443973444228115006818200497375454950411781811267570901772986441846472415548818160565345262025148119413928728517175420134197192111912571738625009064879449406439376257883266105047725313400580037924327086836451150309743380203322111832537427117336572446159681301698330803321452564767804774699903945744605506912033972104480829881448810218128341909768031657142771853619937421429962171113461164714310364547820713307839786484402014368229531415120534439489656785325783480129758984814256193353920270352169930638592075126839405337509255889620439676497907414906382860682039227728820349609275193309143388452588528804617952269493424909993258256004369991801257855825234541608757530786383899716027506715104322561547111214023597374101033289526272781488015891608990536237930772516288719009084263960833864054278636353118439242697368142748564060252278696985225572192007230823745682221741205955579749211022872015522648840855780046298412795701420552781136829156055939569956798713160953396588484938267269353484432396667233118208078774336965263922547418499830505298386488486261357671047676589712222396617011180538471556228948964500247246931352608756053647356971904422178613951148320326197448449966453098967305747457989257719362029393581654045043586436765071427802726503993756846236053914569848360026265649887501276615795091199920744387322579143373205458276362626470402375859907524570459935462683041782829741506560"
      },
      "tail_upper": {
        "numerator": "20131012855881316470665695827897133592905424699746547490237158940564858608407460861811077990068952203728258609771728515625",
        "denominator": "35626303931673946308327340477533984803217811516431077058939505102944783556693585118998149087929097600932279138352684469321728"
      },
      "total_upper": {
        "numerator": "673858394684064995167426340733003806363827718348874324862349964985655494992142298429650465252765638388211910269785691784197306893247550257043240227624900233656947094206243768944825443157282690412375384644066269712616909290079670661489261995423045219047944721027757479250581646005452448330386073954438270577881293311069391931468320293939981862589847605499021153998994397505819077018335175178024559254266538010021135516683686515319870654819480942689788881095006750561503781764421856913262113306017017421809231822478199272231494039050026114301942379471177369036535777844791117138738145079198165232250224387958004264680022338851946710091819984341089765333821260713799514538518415957551770805072825641619081564753634799293625821522523875852485261958058297786725804494526982047453708586179405522129264844667799018691512189663319843094071228670343526594067846009134710003973609753600328266368985705852413509943606891752815478014701233664078884821371189202111890512768158544963404068898821825915949664989464686118446888113288589662435316840204196770680466035348015576778590644215951796250253936312856208426666753522192878011921940202752098218742540728859505951054933723914808497858029762334514593960980073345219121546121118376954799428268944840408335954205733242617756771595171126309349700775017650258606393808283208354219053280003969686920755321745499345130957131207613899614580989780877120726591559645569452070756320590916226010029127160094485392097598359491828191992755434131059103864840021795103127300106207648287836147538304032735266473092810765122318732294215165678690942643643274269170351060829912326442792668102490951925818889150210031771189994031755691939137240771743349134267354437390144247935120588753229467178778056687509164961258340966571489555010599911035703196875850313374664908426578864617518032720132260374418648368991219823033840901807969582379590664380093690863595048653952093664641452182013712483582007952087447467642755340709006255726843036242510302133250761606684180997666245993464006026759496838831675719870884775292435063858196381733813176794694301250320217494512267909751303286838369112051364717139517390539407552924373598279566975415935549074714103911664421874770015695444076702435244011300617745130071948742286631715922583016271902917383484963192118606655248497041435069632460320838716531418114018390971748367901813976757786126795618314351897907664550008102648056713871959477960470154366364113711955120625070235781960536306445867338058933582374145993726473437851535293073589710971892200309676748120721763462428541270663994132002124848467139050968662998073284175701507404770962866251785690117921224835292890134027145941786799317329764614259046642046403071295358543663885435166400193850392237227877171578136816194392254818613652858525942770897819382504039279626193454357402874561554172794713126490739492950485754929136812213110557876630765022884909435757973459638208721104378101851480967693294164523900636244994708685658695071731121214474303695412653985076523221737341366169978386450362331630892762894020078249420021064951831047321729146566587308106940329201994130840994360468247597821945734570617471790116287726670024287763928702305846562656653089857285866482710575280518168210583416658667658464634699589071361976413890392164906822388109569317054012954131192533571653479497314348438065171674701683736081067002853977197157033444978200067328646495319698745303457529954747940121262533743772967798609188673676384838574173158498879241159925460987838129365551706694411260575340313590217968714758844773355354882427783430735299782393445991223356984350225025258585985592926485039394681893776483505004969925658847974276473936181574163059545517172408824492757944806575848069882455602674389578137744388981411044811776694592385598782586949753092373404204786665695430963119314264084487582608172650582611844124907179368948545868428823764772844731918553783465026492330222983385190164164336591387472731435861369947359513905618893029432193359055639537908896475238253493635965562731570427405344767839645929842573075807261143068618633969822894992379920405506065651033021437100989293964981327147338522582181726021065629008463520719091404204897698087442517482078078928732477919916232138274554839969154365105207642923134655480653908734013161984930192204931775228293953547914738886478639585718262077936559364437242183838474375079059719069545262919447384642866766886070197143973305710707561653141422148479036509868474101355590606578880696476112525969059183975169690800262787873715589586010857231199046317840663263629760436555906014149848516914654809536052260327289093877776737557355033803290714468813630143088898347678423075569346055930639035647261922515580790228176100962998268695626571808350046834822316979629814184212279806142276593161461143129310811750348551596404295372581773186890947651495410764961945190907269922955419424176497174726236163493285097867600866615898368424684222831939344792583455109836587966855483903422092839782589769083777249662992438207699452284134318089003600938094594460894998032288607690295124931726778896073812679619624515722041731320408696535864544125603122790683740043998979511249226361693795294927119646327268707318305355575541843162034489445846379657113711913956923369711763802053237744047920623042633272820185272761707963364936061826229861936069644364240442322490949675606409419235747377177050447011320951307492468983679768464349954307896912075190420932731538865034499129105311183562895865636569674071334365077322313208273929362755658470574080321082520482695762650777808065326836123050178884017205815987426117967252294087908292942265752987958241225953583899022672442720993839473721294794650461181926199597334520563343812454907920766239293147280033883100511081476425634207714865088326676772984966306942882277680627054370684658591051359712964100563094512421802067987601176015925974441276508690364426889001455929436070594472169090388688358027914196302823597566750806818166468702707182661801181105566913224646587251967491842084754472890490942286395539902012401286169725634284147721069370391716574349596022108515915179114929352527185669098740271437850132437553259403006893776830219425270191586147601093690641718485738964351803391425127411980361292771067687062136701011968548100697996923777440424834169535320683131130857248627406610125365578941473116403163263306267460743494677797041372757052789719371945444201661137638363783317199505360198653332692018507326117579989749259341339499752321525442373196470291919301863141733232917072516784100641227770401409214516244104836882163646499647064345805309638424305823184512157777703595631715489059038405366733733241990062245803291779896596902770535061546406620066477182700539577803972838311147989936942795029435948432202037547067606519919039115335219860113524153609757970744836481928013311873614215244850357660301780650525939248232386600991977214526748893977588767265736123840083655800124847140541444423851350799539766955460351919174794637401580659926078240059216459354941207022691209702067557352858415463827952445371365427242557296802658342784492742033223980432931276506084923878449039747161606318015117052659069815243726195967957530768549352234647039525517505599758881333592746611471296018765094178038601073631782786782407426703121731941680541711508066266679830971539919839514002550188748474464030907524263933121687595955449493466751527297441628918459175368539113273561282576443416762029920369762004401393976423191401209388000971013177911059204719609389043694366973532867756802902060666531367406869163120446949253651589610680104024557339103293077337866426549292741193724141326983070394153196090254138516051503225663812433608436702185734891880964390492341813915393930848773860058000715229065645633923731737290565894908008495276102611341246797169932196076764480998202214463429115266943900328100497612518161474600605161533763603862688335139872089331426796172555100459328944257821787009142413122200992352217727853353123321907373017487169564865819998059470995377327154132772258904983960586992089034813750531741768938352854370442203738902618243618244426385433861230985774075924531008359111625237771777126683848577714976124564373513282558238332495718070898990546414181358920754352578834928398623831644259466375270323541167956494825261922679570335058472796765887069228701850589383772378506579178842537739486891624592982709255808412384947128901990413645281327014744202216925136575782089870374823698312763",
        "denominator": "5981279525583595025415993867818586635072870598053873534811488255556405783507011616078762938171433376607493442424492393078524300378341558867588821109242068518168669710957072859673312868959099393171116573489907799834353544871960479758312103125017253065395642338249211876509115703560838589388821813197374493216222071575852585413671611380140644509731768593199347808695953410875582211087509908912856163317398198577636582336567510686882623831138629019766615216730084775382963002326297520600641066183424932919885102923954934698148255610501568992606528901748117318896002853962892476257046310704833752365773142225126458099274517864596743204559281864895434505239364079759898783064813593695690442287752065293016528728035937060146548652503139492479997652459104653554644187098267425561324002360056123413832303311082824684851325375896956295531634760781312749149368356105087062115066553424915475347634243944526799787492580778332696568481824102334754740311958669272385465945379840954684283937185934193552035952234282585070871815735592340386216588367533613920876503966661635665851205412717594221043850859444648580114016857933222625200013904785755055611762448463504229199443035404902986649430720051602361968429753919067265802713985880316658530430094491813822348694443025561589795949534920321858305082273701491553333687394241219302342739042145888959901027310070663190907341941477364418576201132605187464666155842564128549743660326405452198918030560529516474844917115307927059194262233759264675003509641249047082415298383421220515587690406231062097729306154254978458946593405821369620658823224557909019874581079626732820217048707903675938568545577732144338868014778596958932184301734184686168555442771666911590759588656482946218360312984889503792728052134238813270686862709203109762801415999712104321901460932105377326880495425916700697583592731376742022628530086976642942617668890442205193390211851689025390351574506984696950815625349982909066649043565112860485182466377586353958498226306670338605924180300623239435332444847107470923423903252529846169930299291385362912966371591165366567675710114349987131670701351475671394381667131825749210646259202639876828169903366541989871551681930072647472719634004242808813983063656517303977424761827360217862505889631123112046326822193600757066942788250937297056561183099675439148895280976341299548733519244201925789201193888015376524205520796969312866377979896597759052911130191319780873605945440999986001708612300226899075618017978207664690159175803092077571150970738561652606161569044879230843947590425207418084601448817190125427455240391244182737029654338053920022309822430073235237490176373308449699372506492391695804712847403754554761125041988795163912987611410988909420588709654132047222255851637826120681435264390435074204549506759594499309305249551193883632714572388420067539450975964365425731058491717192596045372744914947341057152285199286266651278975959756990185919741052154204137832201621028086875239578220424243365609118134181952533157136233374596463147010318104971995243208879099721708982622296626477812080637431909622297523567703916598058879850846351945508686096967856867876490011452782741965964894762805108011461894879750922649339180983789590531903603367331648494294954992682900414026465842790460774953818146894025496410485227962046623695074877470315875778491251246844150465847741661239549161718697296643174016970244213177253218577713510279257836839927923003920886037361911267508753253253791174411972577054328330303441126704689689104511952596552810434057926349042327552093485613537034888167929542994388420772915786442291300866869995584743949986701373270342371250762222800886088957309119383899732504676208377738924800935760341200249673169148663756608220907747843971056251412940579137198759575323684679482372967757473196463823203407327516871590836791227163996123698413602282101270457523969770417260425255025038313883310266498659584916611652528388147438270715933063590853926949508930107227005811624336120704446119592461688422210555049147607320303444359722328062100715886943342328767978733251464530985451097263447083400393184418647079600031464198808781083207392891998901985324335881928511804013844282526673446490499436337298617710904285798301013758358499632851117584823611335071454803292821725714348655796757483729450140892359352751025996032262606616177139195243269453454994920780729076197853626130032626096309201989165283844467219201101922468091191233327487940187686060906092681226102836032041219855542404037122410270101332565734360565891429932979282900695429372456732005649750598170377884479761170437177524045012863391285634754594648136868283889178579411557904473608364787967035986220060161969800287168224021143631047153197148031406936975126335436569725893671498266937701451443159205032442320055557473000667690172614698626967010347283516957408123016234136151065838418125843607227473413645411148421576121433795631848246955004616553791338059518764743402936864016030161693789905664465972807382196386721957265489347540533166821599082938934280779951362729732121769223767631525108633636034339156820553798390867443430659375597549761133508606681876198050641809894792677635710010487684708240324551031385345412545423780462010383329212205457465695731353268837274632193004198372483676930352747507222665814665256516942062400144186126214612839001894174606375659005486011158593546294718024710065957044773022110945351537701491502495411542559894539877992070339197222270827347416869521229394171750103357902396075864479068507156232326240038131277251168456329696839327288775155261685998069603299329982727663233988956594608886379807009457519206186648047456738778572019727482323583142471001168322687137307605144230237001966796743699413085650112655920694401940586203677387709271134536069266855634944998460249203505199434682195178561539846939117489883112767092504373613388827217776280718196882891980236371882316504506403123011116977911876435283625688028093393349598858798832139034483994536387194139750967389196122374072366841739972716976076036985650069437892363856129457863853860037882505600804264716062556566274254479055212619315495862383110835774358442730927774772749150694633243929030960034451873976565714940691290415043803658275717955730997723355043807151321830936839023179830527838689181157252812406070135924901592223472208983719328673066547035665367343028040204081854839905620029226762941615205148108530145205264610188130248138235650306998714290326096437195966421287342343452353509284852268260659748443265854581137116038870989209889593228343891936741830604241578083488997086200608306181184112457834995076855197947292054947909241471907597509038335025388897210576190058799221088156903362500052988152600158177685411763855846396579505749045121387803949166771673669061969619047086907300869072759619181620017717913662845266288121870524995658742931640200207207392132686229366539024791917415393105244482528677625185709207874861407647088638913858573336009431131311077278910670284652203160590236950445685627879306609516429096666309357530035472521049978486638215196943831814825273482074035928978897498768505572858294495074202636050246688837219981310193616339330514219965326184781089710511962825208757718900018759678907791668899044003746313497892335250072878372481291684952829556839039340180470424924757184223893938165261291429387000765429706381293669646769226699089385581703830294292030403617053900913751492227322708849503787156076147272184912582218047344643063540082313918129892365248569448779744728568064993954795932579801296665524926894746678226119954479626571932055733546473015479932857303605862461644351463245736333177658738629398105239168350334348650228411439177653234107211294126159981049962216267137258923693819008243446675742358725815842386623611255284519489154213228391954159793766040669047230441059544440410983135012002708650568603618693514846007068952332166977981726406153612402560687602463177866490460533408512996395643108198585869179267101678969475657855061741864498313268624315673815011243737489959389518679452007981171090604365574719604960083684481335067508429090016754256018428073676577927352537661809032949976648108869660694263762054748041789248119942321933544797381450953425652645117086858762557895856842755958839821980323448532420722269179472351428996873483149020677410774459718744972593985742065363217149839144555380002906190931855930258039618574789881238127101114624225214153161184964906067236103915109142414742410245397544960"
      },
      "positive_margin": {
        "numerator": "49876427911550002907908917273045176479989624015644372849840113936669604812206107115879850265977800181294796263577887778304133452531778365935007126593390057041461940819562047075645413986768336161329720748212574067339869639427547389266502482704042401864928001900397157807021354125409020985661365442444043101281577349608770903585944683057036123087696394278099930853215965210126370523253523800431036507138644017872890946040982277792926828748293168701971560129333507259834741517060143079415455702177399461496865631320347826244444889820663733803447617640344826549880567484718872488364458516086718804008325821282297165332194322764259217659853121311257809800141792937148238212324028879626772711745174258835918411338713584984106565430356002737594453989493365293386142144363376445466495699387385410944443855973222768175498180820211868665256577384195316053005725079580824511949443210814444250694757811435329264342995382425440806771599482718426438756375809779846750866622802210553394287500676211503846685230883506675128601590718083524296890352267370513745590944618042338789405210722877104496052017679946269767129286287727059637279742276324263510280715535224505782077673560078452886723087363909371204219020150861920040582271173141360882753772488669064168237821872850334608538298554232635505214180100230219346982366419979181364418144095682877227268982773050900968831243711147195033139347264350562498013297304690102448226578904143490059052570663977008064137372592767345970512974850739966571559826569339593844950998186319394549963000849925778558772951854087271213805507889220045408774966528232722234473249804922344803470225553853836640975125755379433231839794178476338855163269064603677260941220934306158233975106845683262954419093114942449755133049901929834263555377213665245595774460114851248285168346205886039034507226403660409988966351505365961704211238716204213677147271363413137536620585400419978567899063163134618565108659395844549596891516037947112451351588651706318676152132345504287135828150129418507669199067003165150058572422671336094126502356061247178655754167836708104368543429324080533180851576690187126668817005811398263948789810595051497928991331935645225383039409627125922324305698817935789789515458427293163523266109161844074731496722782880285702628101940728412981470723114915902408833522600407298299797580023278854425007460646619043735558333654242245076970108768736848729087510774456885924286282995327121592607443240373235970960127791148342282442116429545053363266545700703534573974385776248993453349544753638811395894979021556317572781174877880328254945036371883113107303999203016917928525647787075773618390116335029523490046139637608393052924771240042079454083677572919474927837095294491639697383475912749836721379911360766210198848377589785452807719420091551912386655569501005562155588697444655377560441600948723562972322568643491908379544258077863245030517073355664805166547370026217710644807699617364536153795759899403803218330269599602326024228990540603602526936961016588830674618270104251249092797381608172306708647877870738863430709807531917731413043585233579163130331111414224938303419911164946442437819595670424051211727978535489367081042717793208550712755032555829879079817839236546051151021895649996250508131005001231863377247088951788975496351658570453510274570488520428723654849003335696467504683840659942982594590765215860379077853332221147952319749158031286260243509691157420940683437552992654179885467258870157930690182944332568041255388493138086829939251852922314722207418870265406874958538403883098793684888739402538605467531586802532897179866010879768425021905826771029533144858723953937291104986429168977931451491658154160892728504402508527285403877618918432093992055447910982753417439554765263824355316228567063630417376006280852567335941916855666422148227167250904235358316925434032009346545991451796352059687691085184904061326758781311317444687026570744801675694165240427963057463790943221029068848810177112477246182340932778967823849223667310894923025146340121056927674540692477571345973664283654808574279416687776497176685941509663623275194502817874090881183920756017349685414203179012704886407566583753980829788937907914314735053814286940661678190526486823615605830862658449328620511375717777520077423025366477463326331691819681528134959406633425135814839171764687876239430812201575993843140880569692188684838206028797822232459110336379360026907931472486091203892283673503501163113072767836580996291126408104919432627667512570440191069754757273435879635999785100636226601309053859385822709709872202584708243670873394296143056467927529214867206028547299893639984876298217713791665588278763281223667706799100093184042798566477360753948801970678363714779474889998311934310669647691412342457666648927565261311103769978760537826937458712879439532364955435233468919709317021257685957153519104858874597574232774547200204173586037014939660234584067682369831189159171905436103061598093094681978289869910655993709579579461218614196813733129354717522044373436020295836691736043787275724243019738233376141901474329985670444933068053126894824561289997282903897173443918953270934482671684907316054402152151028470358087599690921860361413220800187414506969526380033615353307125641744201017287164524761825331309290754310765788281587052510459445738291583159550763131012417172857674583409682425133612740930355406214724116895067078200703337594842341850327250046619578311325029735609908335900885193798916125936632118590814524644976157630182112288955413973311062133372834862839291015978598678930298949040043892841435325237629980422957868739851417558195596455501039438623315364352918432566399517420072250493153038296252261342717419062175174075442897392073256742600927830133882436396173071149516201205151571828723846681246853915918562235261662888581856562892544255098516785417980105749753950975848388653099910633333408043818848448274559855167958280630350223485104292477864347907882005006094636195667829108685948525817582616169135883044856669350727584772716115589436124579263115356591430299635456627945638926994994923162683449765547822245646821170742029957100132592128309949387831043728738582526738898485165016850414133004421734561278299558481218323312545599007894242254481220820792790945767783393996250149876300316911592409527909280038402632159315686612374036332103229601387636974885085345739396943178387033201760202125635356695125396241409314181786645775796765650393385819395778674298393435123714802934097456365164876485015727898970156777324123996528969696575360093898714703997331765266627105400858931802088395979993655767110180870993422586385330239555233171338323320489656751311413971770388404091971350020057999073022752122886979610013281884486469750981482819743424081754460776837090995864366042468694060862497990257795233532384380818320212601093679483613867411792667404507814102989613221015285351207833491992403880205078029018146669497600461436345929233289816089100583792730752523741787794017090344001882733336883292132979489600741051432224617694188981419396086384832284166615534034155689063662104608955950335420702627472434038201400309556456132215412460006333150800560742162543897441178952498025036947376752415548083910603191577841832637226207471080779681996604511092509968950820638429895240874184111224824486687025076343116313090066805723662069996351552166656693967790208016115868927310366080381645471384137508657516396963308770403172344502078621724300416711926768582884328975224063725391289907437126475224835940868623089139725614093597816697953645328914368254525092169512554769047318394633016280521100100503441355120772566047174100339786174300202048161586280914832228893364129887079622815164463777831266515851558169148683187706824690594651283147533230152136292292751792140150350723704444123784782687291440396291526744873023212479774900709761417683848693868631587042802025291281898765569971110566617725672790624083101128306051029082886477048490326950937578701247339148858231278418333977330711618301021240907758977627441434060737741376136145506258449638384053303190314149477688288362359986178670439543775795826093118911022643412814117318768143431497829207921307536896389585407200597327032008251988268519363855324039757219118440783531220513440778647928195445830981740665196635769579287133374567495344917985205561207098685746764112694401172806565015080669598200864840319821400994287740629260498887222053738889933351648591630450093961264869404627397",
        "denominator": "5981279525583595025415993867818586635072870598053873534811488255556405783507011616078762938171433376607493442424492393078524300378341558867588821109242068518168669710957072859673312868959099393171116573489907799834353544871960479758312103125017253065395642338249211876509115703560838589388821813197374493216222071575852585413671611380140644509731768593199347808695953410875582211087509908912856163317398198577636582336567510686882623831138629019766615216730084775382963002326297520600641066183424932919885102923954934698148255610501568992606528901748117318896002853962892476257046310704833752365773142225126458099274517864596743204559281864895434505239364079759898783064813593695690442287752065293016528728035937060146548652503139492479997652459104653554644187098267425561324002360056123413832303311082824684851325375896956295531634760781312749149368356105087062115066553424915475347634243944526799787492580778332696568481824102334754740311958669272385465945379840954684283937185934193552035952234282585070871815735592340386216588367533613920876503966661635665851205412717594221043850859444648580114016857933222625200013904785755055611762448463504229199443035404902986649430720051602361968429753919067265802713985880316658530430094491813822348694443025561589795949534920321858305082273701491553333687394241219302342739042145888959901027310070663190907341941477364418576201132605187464666155842564128549743660326405452198918030560529516474844917115307927059194262233759264675003509641249047082415298383421220515587690406231062097729306154254978458946593405821369620658823224557909019874581079626732820217048707903675938568545577732144338868014778596958932184301734184686168555442771666911590759588656482946218360312984889503792728052134238813270686862709203109762801415999712104321901460932105377326880495425916700697583592731376742022628530086976642942617668890442205193390211851689025390351574506984696950815625349982909066649043565112860485182466377586353958498226306670338605924180300623239435332444847107470923423903252529846169930299291385362912966371591165366567675710114349987131670701351475671394381667131825749210646259202639876828169903366541989871551681930072647472719634004242808813983063656517303977424761827360217862505889631123112046326822193600757066942788250937297056561183099675439148895280976341299548733519244201925789201193888015376524205520796969312866377979896597759052911130191319780873605945440999986001708612300226899075618017978207664690159175803092077571150970738561652606161569044879230843947590425207418084601448817190125427455240391244182737029654338053920022309822430073235237490176373308449699372506492391695804712847403754554761125041988795163912987611410988909420588709654132047222255851637826120681435264390435074204549506759594499309305249551193883632714572388420067539450975964365425731058491717192596045372744914947341057152285199286266651278975959756990185919741052154204137832201621028086875239578220424243365609118134181952533157136233374596463147010318104971995243208879099721708982622296626477812080637431909622297523567703916598058879850846351945508686096967856867876490011452782741965964894762805108011461894879750922649339180983789590531903603367331648494294954992682900414026465842790460774953818146894025496410485227962046623695074877470315875778491251246844150465847741661239549161718697296643174016970244213177253218577713510279257836839927923003920886037361911267508753253253791174411972577054328330303441126704689689104511952596552810434057926349042327552093485613537034888167929542994388420772915786442291300866869995584743949986701373270342371250762222800886088957309119383899732504676208377738924800935760341200249673169148663756608220907747843971056251412940579137198759575323684679482372967757473196463823203407327516871590836791227163996123698413602282101270457523969770417260425255025038313883310266498659584916611652528388147438270715933063590853926949508930107227005811624336120704446119592461688422210555049147607320303444359722328062100715886943342328767978733251464530985451097263447083400393184418647079600031464198808781083207392891998901985324335881928511804013844282526673446490499436337298617710904285798301013758358499632851117584823611335071454803292821725714348655796757483729450140892359352751025996032262606616177139195243269453454994920780729076197853626130032626096309201989165283844467219201101922468091191233327487940187686060906092681226102836032041219855542404037122410270101332565734360565891429932979282900695429372456732005649750598170377884479761170437177524045012863391285634754594648136868283889178579411557904473608364787967035986220060161969800287168224021143631047153197148031406936975126335436569725893671498266937701451443159205032442320055557473000667690172614698626967010347283516957408123016234136151065838418125843607227473413645411148421576121433795631848246955004616553791338059518764743402936864016030161693789905664465972807382196386721957265489347540533166821599082938934280779951362729732121769223767631525108633636034339156820553798390867443430659375597549761133508606681876198050641809894792677635710010487684708240324551031385345412545423780462010383329212205457465695731353268837274632193004198372483676930352747507222665814665256516942062400144186126214612839001894174606375659005486011158593546294718024710065957044773022110945351537701491502495411542559894539877992070339197222270827347416869521229394171750103357902396075864479068507156232326240038131277251168456329696839327288775155261685998069603299329982727663233988956594608886379807009457519206186648047456738778572019727482323583142471001168322687137307605144230237001966796743699413085650112655920694401940586203677387709271134536069266855634944998460249203505199434682195178561539846939117489883112767092504373613388827217776280718196882891980236371882316504506403123011116977911876435283625688028093393349598858798832139034483994536387194139750967389196122374072366841739972716976076036985650069437892363856129457863853860037882505600804264716062556566274254479055212619315495862383110835774358442730927774772749150694633243929030960034451873976565714940691290415043803658275717955730997723355043807151321830936839023179830527838689181157252812406070135924901592223472208983719328673066547035665367343028040204081854839905620029226762941615205148108530145205264610188130248138235650306998714290326096437195966421287342343452353509284852268260659748443265854581137116038870989209889593228343891936741830604241578083488997086200608306181184112457834995076855197947292054947909241471907597509038335025388897210576190058799221088156903362500052988152600158177685411763855846396579505749045121387803949166771673669061969619047086907300869072759619181620017717913662845266288121870524995658742931640200207207392132686229366539024791917415393105244482528677625185709207874861407647088638913858573336009431131311077278910670284652203160590236950445685627879306609516429096666309357530035472521049978486638215196943831814825273482074035928978897498768505572858294495074202636050246688837219981310193616339330514219965326184781089710511962825208757718900018759678907791668899044003746313497892335250072878372481291684952829556839039340180470424924757184223893938165261291429387000765429706381293669646769226699089385581703830294292030403617053900913751492227322708849503787156076147272184912582218047344643063540082313918129892365248569448779744728568064993954795932579801296665524926894746678226119954479626571932055733546473015479932857303605862461644351463245736333177658738629398105239168350334348650228411439177653234107211294126159981049962216267137258923693819008243446675742358725815842386623611255284519489154213228391954159793766040669047230441059544440410983135012002708650568603618693514846007068952332166977981726406153612402560687602463177866490460533408512996395643108198585869179267101678969475657855061741864498313268624315673815011243737489959389518679452007981171090604365574719604960083684481335067508429090016754256018428073676577927352537661809032949976648108869660694263762054748041789248119942321933544797381450953425652645117086858762557895856842755958839821980323448532420722269179472351428996873483149020677410774459718744972593985742065363217149839144555380002906190931855930258039618574789881238127101114624225214153161184964906067236103915109142414742410245397544960"
      },
      "diagnostic_float_total_upper": 112.66124443804797,
      "diagnostic_float_tail_upper": 0.0005650603805123783
    }
  ]
}

```


# Fresh complete verification boundary

Verify the ENTIRE two-claim statement and full proof, including the exact finite rational data, every interval implementation and the analytic/infinite-dimensional physical error transfer. All computational code and all three exact JSON outputs are appended in full. Reconstruct and actually check the arithmetic as necessary, preserving genuine failure and rerun records. Do not accept EXАCT_POSTPROCESSING_PASS, author/helper review, a small boundary collocation residual, source filenames, previous verifier verdicts or process exit as mathematical premises. For Claim1 check the full unrestricted smooth-obstacle discrepancy construction without hidden-common-component gluing, zero extension on a possibly irregular region, global Lipschitz/divergence/measure-preserving flow, recurrence and the actual nonzero phase period. For Claim2 check outgoing spherical identities, mean-L2 normalization, infinite degree tails, positive radius estimates, Chebyshev complex ellipse and full continuous boundary remainder, exact two-sphere boundary inverse without interior nonresonance, physical field/gradient errors, interval Banach mapping and contraction, simple zero sign, axisymmetry, Morse streamfunction, positive-volume periodic trajectories and exact coefficient-one return to the originally fixed k,d. Every source theorem relied on must be read with its definitions and complete relevant proof or independently reconstructed. The two balls are components of ONE physical obstacle, not an equal-far-field counterpair. Nearby periodic tori have nonzero trace; no complete extra sound-soft boundary or unrestricted uniqueness is claimed. M8 previously proved a phase-period obstruction and M11 previously constructed local physical vortices; this packet's explicit closed-ring/periodic-region certificate and recurrence theorem must be checked on their own, without any global novelty assertion. Existing installed tools only; all model roles native Astra/ultra; no installation/upgrade/purchase/redemption/paid API/downgrade/B/Goal/Git/publication/merge. No Lean claim. Explicitly exclude live runtime-owned logs from immutable noncyclic manifests, and save complete prompts/reports/checks for controller inspection.


Use AGENTS.md to verify the above proof for the statement.
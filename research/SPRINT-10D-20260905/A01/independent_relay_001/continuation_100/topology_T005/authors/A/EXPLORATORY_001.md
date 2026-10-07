# AUTHOR A — first complete-equation countertest

Written 2026-10-02, C100 / c018_topology/T005. AUTHOR_RESEARCH, not independently reviewed. RH_MODE=RETHLAS_ONLY; history-aware bounded author; no descendants. Requested gpt-6-astra / ultra; backend UNKNOWN.

## Actual geometry and source

Use k=1,d=e3 temporarily, with the exact C095 radii a,b=a+2π and full outgoing multiplier E_l=H_l(b)/H_l(a). Both materials are balls B_a strictly inside B_b, with their complete connected exteriors. The complete physical field for any resonant incidence a0 j0+a3 j3 P3 is

    U=z0 φ0+z3 φ3 P3,
    z0=i a0/H0(a), z3=i a3/H3(a).

Its outgoing part is obtained by the exact decomposition of each φ_l. Both complete walls are zero. This is AUXILIARY_INCIDENT unless the entire incident function equals p; a two-mode projection of p never does.

## Countertest 1: transporting the old inverse through resonant retuning

Let p03=j0−7i j3P3 and p_perp=p−p03, with ALL its remaining modes. Consider the explicit complete-equation input path

    g_s=(1−s)q0+s p03,                    0≤s≤1,
    g_s=p03+(s−1)p_perp,                  1≤s≤2.

The first leg has the exact fixed round geometries and c=0. It is a useful test of the claim that bounded finite-mode input and perfect geometry suffice to carry the old real inverse to a new basepoint.

Put Δ=Im(conj(z0)z3). Initially Δ=v=1/10>0. At p03,

    H3(a)/H0(a)=A+iB,
    A=15/a^3−6/a>0, B=1−15/a^2,
    z3/z0=−7i/(A+iB),
    Im(z3/z0)=−7A/(A²+B²)<0.

Thus Δ crosses zero on every continuous resonant-only retuning between these endpoints, even if λ is moved. At a nonzero crossing U=e^{iθ}(r0 φ0+r3 φ3P3), r0,r3 real. If both coefficients vanish, the shape derivative is even more degenerate.

At a constant-phase nonzero crossing the complete imaginary part of the real shape map is

    −Im(E)(a h_A),

where a=e^{−iθ}∂rU(a) is a real polynomial and h_A is real. The outer motion contributes no imaginary part. Since

    Im E_l=−φ_l(b)/|H_l(a)|²,

its multiplier divided by (a/b)^l tends to zero superfactorially. The scalar phase map is compact from the old inner analytic width σ to the outer width σ+log(b/a). Any finite number of bounded control columns remains compact and cannot make this an onto map between these infinite-dimensional Hilbert spaces. The old two-control inverse therefore cannot be carried across this path as a uniformly bounded isomorphism.

**Essential limitation:** the first leg itself DOES pass the crossing with round walls. Inverse failure does not obstruct every exact path. It obstructs this proposed uniform inverse transport; a new method could cross in the resonant tangent direction. Neither the original straight q_t branch nor CB/SC uniqueness is settled.

## Countertest 2: turn on the whole plane at a common-phase mixed seed

Define a second explicit path by reducing v to zero at fixed u,χ in q0, then use g_r=(1−r)q_cp+r p from that exact common-phase seed q_cp. At the start of the second leg suppose a C1 exact double-wall family had real smooth normal velocities and any finite regular control derivatives. Average over axial rotations if needed. In all sufficiently high degrees the imaginary wall equation forces

    (a h_A)_l=−(2l+1) Im[e^{−iθ} i^{l+1} conj(H_l(a))].

For even l the coefficient of y_l(a) is a signed sin θ; for odd l it is a signed cos θ. At least one parity has a nonzero coefficient. Since −y_l(a)~(2l−1)!!a^{−l−1}, these coefficients are unbounded superfactorially along that parity. No smooth a h_A has them. Finite regular controls, λ derivatives and nonaxisymmetric real controls cannot remove this high-degree contradiction. No division by a zero of a or of the outer normal is used.

This rules out the specified C1 launch with nonzero plane speed at q_cp, not flat/nondifferentiable launches or the original nonconstant-phase C095 seed. C088 already contains factorial-control and constant-phase radial obstructions. This mixed-seed derivation must be credited as a route-specific extension/application, not claimed as a new general obstruction.

## Original affine path: finite source recentering cannot hide its tail

In X_L the plane coefficient in the regular basis ψ_l=(2l+1)!!j_lP_l is i^l/(2l−1)!!. q0(λ) occupies only degrees 0,3; the exact Q controls occupy only 1,2. Hence, for arbitrary λ,λ′ and real controls c,

    ||(1−t)q0(λ)+tp+c·Q(λ)−q0(λ′)||_L
       ≥ t Σ_{l≥4} L^l/(2l−1)!!.

No parameter relabeling can reset this exact high-mode distance. This only refutes coverage by sufficiently small old seed input balls. It is not a lower bound on the residual for deformed actual walls.

## First open arrow

For the actual deformed straight-homotopy solution set, establish a quantitative full real inverse and a positive analytic-width/geometry budget beyond the original seed neighborhood, or derive an obstruction on that actual branch. These countertests do not supply that arrow.

## Reproducibility and dependencies

Read complete central.tex, infinite_inverse.tex and analytic_foundations.tex in inputs/c100/continuation_095/phase089/manuscript, including the corrected r=0,4 Leibniz estimate. The calculations above use the displayed Hankel polynomial, seed decomposition and outgoing shape equation. The sign and coefficient identities will be separately checked by small exact algebra only. No floating scattering, optimization, scans, large intervals, verifier or Lean calls. This draft is preserved even if subsequent scope or signs need correction.

# Hidden-fluid annihilators without full-obstacle resonance

RH_MODE=RETHLAS_ONLY. C088 R2 author derivation, using the concrete geometry independently supplied and checked by GEOMETRY. Requested gpt-6-astra / ultra; hidden backend UNVERIFIED. No independent verifier acceptance is claimed.

## Statement and scope

For every fixed k>0 there exist two admissible bounded C∞ obstacles D1,D2 with connected exteriors and a bounded common-fluid component H such that:

1. k² is a Dirichlet eigenvalue of H, while k² is not a Dirichlet eigenvalue of the complete D2.
2. For the actual complete first-obstacle trace map T h=(q1^h, W1^h|Γ2), its signed annihilator contains a nonzero pair (0,g), where g∈L²(Γ2) is supported only on the Γ2 face of ∂H.
3. No member of this hidden-fluid source subspace can be the complete actual normal trace q2^d for the prescribed coefficient-one plane wave. The source vanishes on a nonempty exposed open patch of Γ2; actual zero Cauchy data there would be impossible.

This refutes the proposed arbitrary-geometry arrow “nonresonance of the complete D2 removes every (0,g) trace defect.” It does not refute original obstacle uniqueness, produce a same-data pair, or prove that the entire annihilator has no actual pair. The annihilator is a space of free dual sources; the final physical return is tested separately.

## 1. Explicit geometry and its regularity

Write x=(x1,x2,z), r=|x| and

    F±(x)=(r²−1)²±2z,
    A±={F±<1/2}.

These are the analytic obstacles proposed by GEOMETRY. Their boundaries are regular, their material and exterior are connected, and their union covers the unit sphere. The checks below retain the entire sets.

The sets are bounded because the quartic radial term dominates 2|z|. To check regular level sets, ∇F±=4(r²−1)x±2e3. If this is zero, either x1=x2=0 or r²=1; the latter cannot make the z derivative zero. For F− on the axis, the simultaneous critical/level equations become

    2z(z²−1)=1,
    (z²−1)²−2z=1/2.

Putting s=z²−1 yields 4s³+4s²−1=0 and 2s³−s−2=0. Their difference reduces to 4s²+2s+3=0, which has negative discriminant. Thus there is no real critical point at level 1/2. Reflection handles F+.

For material connectivity of A−, rotate any point at fixed r along a meridian increasing z to r. This decreases F− and stays inside A−. On the positive axis the function a(r)=(r²−1)²−2r decreases until its unique positive critical radius and then increases; a'(r)=4r³−4r−2 has exactly one positive zero (it is negative on 0≤r≤1 and then strictly increases). Therefore {r≥0:a(r)<1/2} is an interval containing r=1. The axis paths connect to e3. Reflect for A+.

For exterior connectivity of A−, rotate at fixed r to z=−r, which increases F− and stays in the complement. On that axis b(r)=(r²−1)²+2r is strictly increasing for r≥0: b'(r)=4r³−4r+2 has minimum 2−8/(3√3)>0. Hence one can continue along the negative axis to infinity. Again reflection handles A+. Boundary collars give the same conclusion for the open exteriors G_{A±}; paths starting in the strict complement stay strict.

On r=1, min(F+,F−)=−2|z|<1/2. Thus A+∪A− contains the whole unit sphere, whereas the origin belongs to neither closure because F±(0)=1. Hence the common-fluid component containing the origin is hidden from infinity.

Put ρ0²=1−1/√2. That component is exactly

    H0={r²<ρ0², F+>1/2, F−>1/2}.                 (1.1)

Indeed the two inequalities imply (r²−1)²>1/2+2|z|, so either r²<ρ0² or r²>1+1/√2. No path can cross the intervening radial gap. The central intersection is connected because it is convex: on B_{1/√3},

    Hess F±=8xxᵀ+4(r²−1)I,
    λmax(Hess F±)=12r²−4<0.

Both F± are strictly concave there, so their superlevel sets intersected with that convex ball are convex. Since ρ0²<1/3, the central component lies compactly inside it. This proves (1.1), nonempty bounded convexity, and its identification as a whole common-fluid component.

The boundary has two analytic faces meeting transversely along

    z=0, x1²+x2²=ρ0².

At this circle ∇F+ and ∇F− have the same nonzero radial component and opposite nonzero z components, hence are not parallel. Therefore H0 is Lipschitz with one transverse edge. The upper face belongs to Γ− (F−=1/2), the lower face to Γ+; their edge has surface measure zero. No smoothness of a union boundary is assumed.

## 2. Exact frequency matching and removal of complete-obstacle resonance

Let λ=λ1(H0)>0, the first Dirichlet eigenvalue, and put a=√λ/k. Set initially

    D1=aA+, D2(0)=aA−, H=aH0.

Then λ1(H)=k² exactly by the change of variables x=ay. This is a mathematical definition of a, not a guessed numerical eigenvalue. It constructs the diagnostic geometry at the original fixed k; it does not alter the original inverse problem or its incident amplitude.

Choose a small open patch on the outer positive z-axis side of Γ_{A−}. The positive axis has a unique outer root z*>1 of (z²−1)²−2z=1/2. At that point F+−F−=4z*>0, so a sufficiently small patch is disjoint from closure(A+), from closure(H0), and exposed to the unbounded common exterior. Apply a smooth nonnegative outward normal bump supported inside that patch, strictly positive on a smaller patch. For sufficiently small t>0 this is an ambient smooth diffeomorphism of D2(0), giving nested strictly enlarged smooth domains D2(t). The diffeomorphism is supported away from H and D1. It preserves boundedness, material connectivity and connected exterior; H and its two boundary faces remain unchanged. A smaller exposed open patch also remains.

Each ordered Dirichlet eigenvalue λ_j(D2(t)) strictly decreases under this enlargement. Here is the minmax proof, retaining multiplicity. If λ_j of a connected larger domain equalled that of a strictly smaller domain, take the j-dimensional span of the first j smaller-domain eigenfunctions, extended by zero. A nonzero vector u in that span can be chosen orthogonal to the first j−1 larger-domain eigenfunctions. Its Rayleigh quotient is at most the smaller λ_j and at least the larger λ_j, so equality holds. Its larger-domain expansion then makes it an actual larger-domain eigenfunction. It vanishes on the nonempty open added set, contradicting unique continuation on the connected larger domain.

The eigenvalues depend continuously on t. This follows by pulling the Dirichlet Rayleigh quotient back by the smooth near-identity diffeomorphism: metric and volume coefficients converge uniformly, so minmax sandwiches each fixed eigenvalue between factors tending to one. If k² was not an eigenvalue at t=0, a sufficiently small t preserves its spectral gap. If it was an eigenvalue, the finite cluster at k² strictly decreases for every t>0, while the immediately higher and lower eigenvalues stay separated for sufficiently small t. In either case there is ε>0 such that

    E(D2(t),k²)={0} for 0<t<ε.                    (2.1)

Choose any one such t and write D2=D2(t). No eigenvalue multiplicity or nonresonance assumption is imposed on the original problem. This particular constructed diagnostic pair has been arranged nonresonant on D2 while retaining the hidden H resonance.

## 3. Sobolev wall source with no omitted edge term

Let φ be the positive first Dirichlet eigenfunction on H, so φ∈H1_0(H), φ>0 inside H, and (Δ+k²)φ=0. Positivity follows by taking an absolute-value minimizer and applying the strong maximum principle to the first eigenfunction; normalization is arbitrary and nonzero.

Because H is bounded and convex, φ∈H²(H). Here is the complete approximation argument, adapted from the independently derived GEOMETRY packet §§3–4, read in full. On any smooth convex domain and for a smooth zero-boundary function u, the divergence identity

    div(Δu ∇u−D²u ∇u)=(Δu)²−|D²u|²

and the boundary relations ∇u=ν∂νu and Δu=∂ννu+H_boundary∂νu imply

    ∫|D²u|² ≤ ∫|Δu|².

The omitted boundary term is the sum of principal curvatures times (∂νu)², nonnegative for a convex boundary. Approximation of L² forcing by smooth forcing and smooth-domain Dirichlet estimates extend the inequality to each weak Poisson solution on such a domain. Apply separately to real and imaginary parts when needed.

To construct explicit smooth outer approximants, let η_ε be a nonnegative mollifier supported in B_ε, choose R with closure(H)⊂B_R, and set

    G_ε(x)=(dist(x,closure(H))²*η_ε)(x)+ε|x|²,
    Ω_ε={G_ε<2ε(R²+1)}.

Squared distance to a closed convex set is convex. Hence G_ε is smooth strictly convex, and the indicated positive sublevel has regular boundary, since its level is strictly above its unique minimum. It contains closure(H) for small ε because G_ε≤ε²+εR² there. If dist(x,H)≥δ>ε, then G_ε≥(δ−ε)², so Ω_ε converges in Hausdorff distance to closure(H); all small Ω_ε lie in a fixed ball.

Extend F=k²φ by zero and solve −Δu_ε=F in Ω_ε with zero boundary. Energy and Poincaré in the fixed containing ball bound the global zero extensions in H1. The Hessian inequality bounds u_ε restricted to H in H²(H). Extract a subsequence weakly convergent in H²(H) and with global zero extensions weakly convergent in H1(R³). Hausdorff convergence makes the limit zero off closure(H). The zero-extension trace characterization on Lipschitz H puts its restriction in H1_0(H). Tests compactly supported in H pass the equation to the limit. Dirichlet weak uniqueness identifies this restriction with φ. This proves H²(H), without pretending that the edge is smooth.

The Lipschitz boundary trace of ∇φ is consequently L², and its face normal derivatives are L².

Let Φ denote φ extended by zero to all of R³. Then Φ∈H1(R³) and

    (Δ+k²)Φ=−(∂n_H φ) δ∂H.                      (3.1)

This follows from the weak divergence theorem for H and the zero value trace. There is no derivative-of-delta term because the value is zero. There is no edge delta because the distribution is obtained from one divergence of the zero-extended L² gradient and the Lipschitz face-normal trace; the edge has surface measure zero.

Write Σ2 for the upper Γ2 face of ∂H and set on the COMPLETE original Γ2

    g(y)=−∂n_Hφ(y) for y∈Σ2,
    g(y)=0 elsewhere.                             (3.2)

This is a genuine L²(Γ2) function, hence H^{-1/2}(Γ2). The zero extension across its edge is legitimate in L²; no multiplication of an arbitrary H^{-1/2} density by a discontinuous characteristic function has been used. On Σ2, n_H=−ν2, so equivalently g=∂ν2φ from the true H-fluid side. The lower face lies on Γ1 and is outside the open PDE domain G1. Consequently V=Φ|G1 obeys

    γ1V=0,  (Δ+k²)V=gδΓ2 in G1,  V compactly supported.   (3.3)

The source on Γ1 has not been asserted zero or erased globally; it is explicitly present in (3.1), and becomes a boundary source when the equation is restricted to G1. The compact support and all wall conventions match (2.1)–(2.7) of R2 PROOF.md.

The density g is nonzero. On any interior point of the smooth upper face, the Hopf boundary lemma for the positive first eigenfunction gives ∂n_Hφ<0. Alternatively zero conormal trace on that whole face plus zero value would imply local Cauchy continuation φ=0, contradicting φ>0.

Thus (0,g) is a nonzero annihilator for the actual test map T, despite (2.1). One can also verify the pairing directly: Green's identity on H for φ and U1^h gives

    0=∫∂H ∂n_Hφ conjugate(U1^h).

The lower Γ1-face term is zero because the actual U1^h is zero on its own complete wall. The upper term is −∫Γ2g conjugate(W1^h), proving B(0,g;h)=0 for every h. The H field is genuine common fluid, not a substituted material eigenfunction of D2.

## 4. Exact test of the actual plane-wave dual return

Every density in the hidden-H eigenspace construction (3.2) is zero on a nonempty open exposed patch P of Γ2 left away from the bump and hidden face. Suppose such a density were equal to the COMPLETE actual q2^d (including any scalar multiple or linear combination of hidden-H eigenmodes). Then the actual physical total field satisfies

    U2^d=0 and ∂ν2U2^d=0 on P.

Extend U2^d by zero across P into a small material collar. Its distributional Helmholtz equation has no wall source there because both Cauchy traces vanish. Unique continuation makes U2^d zero in an exterior neighborhood of P, and then in connected G2. This would force s2^d=−p_d throughout G2, incompatible with outgoing radiation: at any direction θ with θ·d≠1,

    (∂r−ik)p_d(rθ)=ik(θ·d−1)p_d(rθ)

does not tend to zero at the outgoing rate. Therefore no such hidden-only source is an actual q2^d.

This is an actual physical return exclusion for the constructed annihilator subspace. It is NOT exclusion of all possible actual pairs in N: other annihilator elements can have nonzero first component, nonzero density on exposed walls, contributions from D2\D1, and coupled hidden/material traces. The hidden construction itself is not a same-data pair.

## 5. Failed arrow, repaired statement and original terminal effect

The false arrow is

    E(D2,k²)=0 ⇒ ann(T)∩({0}×H^{-1/2}(Γ2))={0}

for arbitrary intersecting original geometries. Equations (2.1) and (3.3) give an exact counterexample. Its valid separated-wall version was proved in PROOF.md §3; the new obstruction is the actual hidden common-fluid geometry.

The repaired general statement is the radiating-source criterion (2.7) of PROOF.md, which retains every bounded component of G1\Γ2. On actual dual data it becomes V=W2^d−U1^d and hence is equivalent to original far-field equality. The present hidden-only subspace fails the physical return by §4, but a coupled annihilator element with full actual normal data remains unexcluded.

First open original arrow: exclude or realize an actual coupled compactly supported V=W2^d−U1^d with all exposed and hidden wall sources retained, beyond the hidden-only subspace just excluded.

## Reproducibility and evidence

The geometry and algebra identities can be checked exactly from the displayed polynomials; `exact_tests.py` checks the critical-level elimination, convexity radius comparison, radial resonance pairing and spherical ℓ=1 determinant using rational polynomial arithmetic. The eigenvalue scaling, strict bump monotonicity and weak source identities are proofs, not outputs of a numerical eigensolver. λ1(H0) is defined spectrally; no guessed numerical value or approximate equality is claimed. No source has been installed, no external runtime inspected, and no verifier/model/Git/Goal operation was performed.

The native theorem search also located Oliver Tse, *On the effects of Bohm's potential on a macroscopic system of self-interacting particles*, paper_id=arXiv:1303.0690, arXiv id=1303.0690, theorem_id=Proposition 3. Its complete quoted mathematical content is: for a bounded convex domain Ω and f∈L²(Ω), the homogeneous Dirichlet problem −Δu=f has a unique weak solution u∈V0=H²(Ω)∩H1_0(Ω), with ||u||H²≤C||Δu||L², where C depends only on the domain diameter. The surrounding paper works in d≤3 on bounded convex Lipschitz domains, so the definitions match H. The paper was downloaded to `sources/1303.0690.pdf`, extracted and read around its domain definitions and Proposition 3; that proposition is recalled from Grisvard rather than proved there. It is corroboration only. The carrying proof is the full Hessian and outer-approximation argument above, not an unexamined reference.

Terminal verdict: CHECKPOINT.

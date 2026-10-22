# Complete C088 scoped proof, selected A-E

All new assertions are exactly those in the accompanying statement. Original arbitrary-obstacle unit-plane uniqueness remains unresolved. The modules below are complete author proofs; their historical status text is preserved and does not assert a fresh verdict. Auxiliary incidences are used only in the explicitly auxiliary diagnostics B-E.

Dependency order: exterior foundations in Appendix0 below support actual scattering solvability, traces and outgoing uniqueness. Module A proves its annihilation directly by Green on the true hidden fluid, so cross-references to the general R2 interface are provenance, not omitted premises. B proves the full finite-jet statement; C uses B and the exact cited finite-dimensional curve-selection theorem with definitions/context. D proves its own actual analytic remainder and all Bessel estimates; E uses D and the explicit whole-response correction. No later Schur computation, optical application, numerical MFS report or previous verifier verdict is a premise.


---
# Module A
Exact source: tasks/R2/HIDDEN_DEFECT.md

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


---
# Module B
Exact source: tasks/R4/FINITE_ORDER_RETURN_PROOF.md

# No finite-order activation of the original plane from a high-multiplicity radial coincidence

AUTHOR_RESEARCH, C088 R4. RH_MODE=RETHLAS_ONLY. This is a scoped complete candidate; no verifier or formal proof is claimed. The original arbitrary-obstacle problem remains UNRESOLVED. The C1 predecessor and its simple-E first version are preserved separately.

## 1. Selected theorem and hypotheses

Fix the original k>0 and d in S². Let

    L=2pi,
    s=(-15+sqrt(40L²-375))/4,
    A=(-L+sqrt(L²+4s))/2, B=A+L,
    a=A/k, b=B/k,
    I0(x)=sqrt(4pi) j0(k|x|).

For any finite integer N>=1, no family satisfying all the following conditions exists:

1. D1(0)=B_a and D2(0)=B_b. For 0<=t<epsilon their boundaries are complete real radial graphs r=r_j(t,omega) over the reference spheres, with r_1(0)=a and r_2(0)=b. Each r_j is a right-C^N curve in C∞(S²); in particular all real graph derivatives through order N exist in every spatial C^m norm.
2. The common incident field is

       I_t=alpha(t) I0+epsilon(t) p_d,

   where alpha,epsilon are scalar right-C^N functions, alpha(0)=1, epsilon(0)=0, epsilon^(j)(0)=0 for 1<=j<N and epsilon^(N)(0)!=0. Complex alpha and epsilon are allowed. The special choice alpha=1-epsilon includes the intended interpolation from I0 to the coefficient-one original plane. No change in k or d is made.
3. Each actual sound-soft scattered field is outgoing, and the two complete complex far fields agree for every t in that interval.

The reference shell has dim E>=8 at eigenvalue k². Thus this statement retains a genuinely degenerate full defect space; it is not the old simple-eigenvalue real-phase obstruction. No assumption says that an arbitrary original ambiguity can be reached by any such path.

## 2. Exact physical seed and multiplicity

The constants satisfy 0<s<5: use pi>3 for positivity and pi²<10 for sqrt(40L²-375)<35. Then 0<A=s/B<s/L<5/6. Using additionally pi<22/7 gives B<44/7+5/6=299/42, hence B²<56. In particular the radii are positive and strictly separated.

On r>a define

    U0(r)=sqrt(4pi)e^(-iA) sin(kr-A)/(kr),
    s0(r)=-sqrt(4pi)e^(-iA) sin A e^(ikr)/(kr).

Expanding the sine proves U0=I0+s0. It vanishes at r=a,b, and s0 is outgoing and nonzero because 0<A<5/6. Exterior Dirichlet uniqueness identifies this as the complete ACTUAL solution for either obstacle. Its pole at the origin is strictly inside both materials. The whole physical normal derivatives are

    q_a=sqrt(4pi)e^(-iA)/a,
    q_b=sqrt(4pi)e^(-iA)/b.                       (2.1)

Both e^(iA)q_j are real, nonzero constants. There is no omitted common component or hidden-fluid branch in this exact spherical seed.

For the multiplicity check, the radial sine is one shell eigenfunction. The recurrence for spherical outgoing Hankel functions gives

    h3(t)=e^(it)P(t)/t⁴,
    P(t)=t³+6it²-15t-15i.

Expanding the polynomials gives

    Im(P(B)conjugate(P(A)))
      =-(B-A)[6(AB)²+45AB+225-15(B-A)²].          (2.2)

By AB=s, B-A=L=2pi and 2s²+15s+75-5L²=0, (2.2) is zero. Thus Im(h3(B)conjugate(h3(A)))=0. Writing h3=j3+i y3, the nonzero radial solution

    R3(r)=j3(kr)y3(A)-y3(kr)j3(A)

has zero endpoints. Nonzero follows from j3 y3'-j3' y3=1/t², obtained from the radial ODE and its large-t normalization. The seven degree-three spherical harmonics multiply R3 to seven further linearly independent eigenfunctions. Other low modes are neither excluded nor discarded.

## 3. Parameter-dependent physical solutions through order N

This paragraph justifies the required higher derivatives; a first-derivative citation alone is insufficient.

Fix a large outer sphere Sigma_R. For each obstacle separately extend its radial graph displacement to a C^N curve of C∞ diffeomorphisms T_j(t) of its truncated reference exterior, equal to the prescribed graph map near the material wall and equal to the identity near Sigma_R. A radial cutoff in a thin reference collar does this; the smallness of the displacement guarantees positive Jacobian. Pull back the total field to the fixed exterior Omega_j^R=B_R\closure(D_j(0)). Its material Dirichlet trace is zero.

Use the exact outgoing exterior Dirichlet-to-Neumann map Lambda_R on Sigma_R, with outward radial derivative. The total-field weak equation has the fixed outer forcing

    (partial_r-Lambda_R)I_t,

and, after pullback, its volume coefficients are

    J_t DT_t^(-1)DT_t^(-T),   -k² J_t,

while the outer DtN term is unchanged because T_t is identity there. Here J_t=det DT_t. All these coefficient maps are C^N in t in every spatial C^m norm, hence the variational operator is a C^N family of bounded maps from the fixed zero-inner-trace H¹ space to its dual. At t=0 it is invertible: the usual coercive-plus-compact exterior form is Fredholm, and its nullspace is zero by complete-wall outgoing uniqueness. This is the same carrying foundation as C087 REQ3 Appendix A, with an exact outer-sphere boundary condition rather than a radiation truncation.

The inverse remains bounded and C^N for small t by the resolvent identity and the elementary derivative formula (A_t^(-1))'=-A_t^(-1)A_t'A_t^(-1), iterated N times. Thus pulled-back total fields are C^N in H¹. Differentiate their weak equations through order N; smooth parameter and spatial coefficients, zero fixed inner trace, and smooth right sides give the corresponding spatial H^m bounds for every finite m by local elliptic regularity, successively for each parameter derivative. This includes original smooth wall collars. The graph curves are C^N in C∞ precisely to supply all spatial derivatives used in this bootstrapping.

Converting from material to Eulerian derivatives by differentiating composition with T_t^(-1) gives fields

    V_j=partial_t^j U_1(t)|_(t=0), j=0,...,N,

defined on fixed compact subsets of r>a, solving Helmholtz there and possessing smooth one-sided traces on r=a. V_0=U0. The jth scattered derivative is outgoing: at Sigma_R its derivative trace obeys the fixed exact DtN relation, and its unique outgoing extension is a compact-surface outgoing representation. It has a smooth far field and O(1/r) decay. Consequently

    V_j=alpha^(j)(0) I0 + outgoing field,   j<N,
    V_N=alpha^(N)(0) I0+epsilon^(N)(0)p_d+outgoing field. (3.1)

Equality of actual far fields for all t implies equality of the two fields on every fixed sufficiently far compact set, by Rellich. Differentiate through order N and continue in the connected reference region r>b. Hence the two obstacle derivatives agree there. Since the D1-derived V_j are defined smoothly through the reference outer sphere, their full exterior radial jets at r=b equal those of the D2-derived derivatives. No value in a moving solid is used; all Eulerian derivatives were obtained from physical fluid compact sets and their genuine one-sided trace limits.

For background comparison, Kirsch1993, DOI10.1088/0266-5611/9/1/005, Theorem2.1 and Remarks(a),(b), proves the first-order version for C2 real deformations and fixed plane incidence: the far-field derivative is that of the outgoing Helmholtz solution with boundary value −(h·nu)q, with local exterior field convergence. Its full proof was read. The higher-order argument above is given explicitly rather than attributed to that theorem.

## 4. Exact boundary-jet recursion

Let h_(j,n)(omega)=partial_t^n r_j(0,omega), real for all j,n. At either reference radius r_j, differentiate the exact physical zero-wall identity

    U_j(t,r_j(t,omega)omega)=0

n times. The ordinary one-variable composition rule isolates

    V_n(r_j,omega)+q_j h_(j,n)(omega)+R_(j,n)(omega)=0. (4.1)

The remainder R_(j,n) is a finite sum of products of lower graph jets h_(j,m), m<n, and radial spatial derivatives of lower field jets V_l, l<n, together with radial derivatives of U0. For example R_(j,1)=0 and

    R_(j,2)=2h_(j,1) partial_r V_1(r_j)
               +h_(j,1)² partial_r² U0(r_j).

There is no angular derivative in this composition because the graph is evaluated at fixed omega. Formula (4.1) at r=b uses the actual D2 boundary identity and the equality of its exterior jets with the common V_l just proved. It is not inferred by putting U_1 inside D2 material at positive t.

Call an angular function FINITE if it belongs to the sum of finitely many spherical harmonic degree spaces. Products of finite functions are finite, since spherical harmonics are restrictions of polynomials and a finite polynomial restriction has a finite harmonic decomposition. Radial differentiation does not enlarge angular support.

## 5. The full shell restriction and the induction

For ANY shell solution w with zero endpoints, each degree-l coefficient R satisfies

    integral_a^b [r²|R'|²+l(l+1)|R|²]dr
       =k² integral_a^b r²|R|²dr
       <=B² integral_a^b |R|²dr.                (5.1)

Since B²<56, every l>=7 with zero endpoints is zero. This retains all actual lower shell resonances, especially the degree-three seven-dimensional block. When nonzero boundary forcing is finite angular, the same conclusion holds for every degree above both its support and this fixed cutoff.

We prove by induction for 1<=n<N that V_n has finite angular support for all r>a, and both real h_(j,n) are finite.

Assume the assertion at all lower orders; for n=1 the assertion is vacuous. Then both R_(j,n) in (4.1) are finite. Multiply by e^(iA) and take imaginary parts. By (2.1), the term e^(iA)q_j h_(j,n) is REAL, so

    Im(e^(iA)V_n)|r=r_j=-Im(e^(iA)R_(j,n))       (5.2)

has finite angular support on both complete walls. For every sufficiently large l, its coefficient has zero endpoints. By (5.1) it vanishes in the full shell. Its radial ODE continues this vanishing to all r>a.

For j=n<N, equation (3.1) shows that every degree l>=1 of V_n is purely outgoing. Fix a real orthonormal basis of spherical harmonics and write a sufficiently high coefficient as c_lm h_l^(1)(kr). The condition just proved reads

    Im(e^(iA)c_lm) j_l(kr)+Re(e^(iA)c_lm) y_l(kr)=0

on the shell. Independence of j_l and y_l forces both real numbers, hence c_lm, to vanish. Therefore V_n is finite angular. Then (4.1), division by the NONZERO CONSTANT q_j, and finiteness of R_(j,n) show that each real h_(j,n) is finite angular. This completes the induction. No a priori angular truncation or imposed symmetric deformation was used; finiteness is a necessary consequence of exact physical matching before the original plane is activated.

## 6. The first nonzero plane order is impossible

At n=N all lower field and graph jets are finite by the induction. Hence R_(j,N) are finite. The same argument (5.2) and (5.1), followed by radial ODE continuation, shows that

    W_N=Im(e^(iA)V_N)

has finitely many angular degrees for ALL r>a. Each remaining radial solution is a combination of j_l,y_l and therefore is O(1/r) for fixed l. Thus W_N=O(1/r), uniformly in angle.

On the other hand, (3.1) and outgoing decay give

    W_N(x)=Im(e^(iA)epsilon^(N)(0) exp(ikx·d))+O(1/r).

The radial I0 term decays as 1/r, regardless of the complex alpha derivative. Since epsilon^(N)(0)!=0, the displayed oscillation attains its fixed positive amplitude on a sequence x=r_n d with r_n tending to infinity. Contradiction.

This proves the theorem for EVERY finite N. It is an induction valid for arbitrary N, not a finite Taylor truncation checked to selected orders.

## 7. Independent coefficient contradiction

Above the finite support of the order-N boundary forcing and the full shell cutoff, take the zonal degree-l component of V_N. Let beta=epsilon^(N)(0). Its plane coefficient is beta(2l+1)i^l in the Legendre convention. Writing its outgoing part t_l h_l, condition Im(e^(iA)V_N,l)=0 gives

    t_l=-i e^(-iA)(2l+1) Im(e^(iA)beta i^l).

One parity of |Im(e^(iA)beta i^l)| is at least |beta|/sqrt(2). For each fixed l the outgoing far-field coefficient is (-i)^(l+1)t_l/k in the normalization s=e^(ikr)a_infinity/r+O(r^-2). Parseval and integral_S2|P_l|²=4pi/(2l+1) then force ||a_infinity||² to dominate a positive constant times sum(2l+1) on an infinite parity subsequence. That diverges, whereas the actual outgoing derivative has a smooth far field. The C087 normalization is F=4pi a_infinity; its squared norm differs by16pi² and gives the same contradiction. This confirms the entire nonresonant angular tail, without a fixed-radius Hankel asymptotic or exchanging an infinite sum and a far-radius limit.

## 8. Hostile checks, source scope and remaining arrow

The exact seed has two distinct admissible obstacles, nonzero actual outgoing scatter, both entire original walls and a full shell eigenspace of dimension at least eight. Its incidence is explicitly auxiliary. Changing alpha(t) alone can preserve same-data radial pairs, for example by moving both concentric radii together with their gap fixed at 2pi/k; the theorem does not reject such paths. No restriction to finite angular graph velocities was imposed. Rather, every lower-order velocity is forced finite by actual matching and outgoingness.

Any real-analytic local path with a nontrivial original-plane coefficient epsilon is excluded, since a nonzero analytic function has some finite first Taylor order. A Puiseux-parametrized path is excluded only WHEN a change of parameter makes the graph families C^N and the plane coefficient activate at a finite nonzero order. Arbitrary Hölder paths, nonsmooth paths, and C∞ flat activations such as exp(-1/t²) are NOT covered. No conclusion about all possible global construction paths is made.

The C1 argument uses the standard first shape derivative but the all-N obstruction and its high-multiplicity calibration are the proposed increment. A scoped pass would still not prove the original theorem. First open original arrow: obtain an incidence-specific static argument for an arbitrary unchanged same-data pair, without a path hypothesis, or supply an exact admissible original-plane counterpair.

Reproducibility: verify (2.2) by exact polynomial algebra; check B²<56; verify the pulled-back fixed-DtN variational family; differentiate BOTH physical zero walls to (4.1); then apply the all-N induction. Exact scripts only check algebra, not PDE existence. Raw search output and the downloaded/read Kirsch primary proof are retained in this task directory. No external result is used to assert a new inverse uniqueness theorem.

Terminal verdict: CHECKPOINT.


---
# Module C
Exact source: tasks/R4/ANALYTIC_STATIC_RETURN_PROOF.md

# Exact local exclusion in each fixed finite-dimensional analytic return family

AUTHOR_RESEARCH, C088 R4. RH_MODE=RETHLAS_ONLY. This is a scoped full-response static corollary of the all-N wall-jet obstruction. It is neither arbitrary-obstacle uniqueness nor a global continuation theorem. No independent fresh verification is claimed.

## 1. Exact selected statement

Use the original fixed k>0,d and the exact high-multiplicity auxiliary seed, constants A,B,a,b and I0 from FINITE_ORDER_RETURN_PROOF.md. Let Q be an open neighborhood of0 in a FIXED finite-dimensional real space R^M. For j=1,2 suppose

    r_j: Q -> C∞(S²;R)

is real analytic into C^m(S²) for every nonnegative integer m, with r_1(0)=a, r_2(0)=b. Assume these are common-domain maps on Q; every r_j(x) is a smooth real radial function. After shrinking Q, positivity and a positive radial gap hold, so

    D_j(x)={rho omega:0<=rho<r_j(x,omega)}

are distinct nested bounded smooth obstacles with connected exteriors. The graph family itself is unrestricted within these hypotheses; it need not have finite spherical-harmonic support.

For alpha,epsilon in C let the common incident field be alpha I0+epsilon p_d. There exists a neighborhood V of (0,1,0) in Q×C×C, treated as a real finite-dimensional space, such that the exact full complex far fields of D1(x),D2(x) agree for this common incidence at a point of V ONLY IF epsilon=0.

This is a local STATEMENT ABOUT ACTUAL STATIC PARAMETER POINTS. No path hypothesis is assumed in its conclusion. Its neighborhood depends on the chosen finite-dimensional analytic graph family; no uniform neighborhood over all such families or over the infinite-dimensional smooth shape space is asserted. The original pure plane point (alpha,epsilon)=(0,1) is generally far from this auxiliary base and is not excluded globally by this theorem.

## 2. Exact imported curve-selection theorem

The sole external geometric theorem used here is the following complete statement. Let Omega be open in R^n, let Z be semianalytic in Omega, and let x0 in Omega belong to the closure of Z. Then there are eta>0 and a curve c:[0,eta)->Omega, real analytic at0, with c(0)=x0 and c(t) in Z for every 0<t<eta. If x0 is not in Z, this curve is nonconstant. Real analytic at0 means its coordinates have convergent power series there, not merely that they are analytic for t>0.

Source: Jesus M. Ruiz, *Basic Properties of Real Analytic and Semianalytic Germs*, Publications de l'Institut de recherche mathematiques de Rennes, 1986, fascicule4, pp.29–51; paper_id `PSMIR_1986___4_29_0`; theorem_id `Curve Selection (7.2)`, printed pp.40–41; arXiv id not applicable. Primary URL: https://www.numdam.org/item/PSMIR_1986___4_29_0.pdf . The paper's definitions and complete printed proof of (7.2) were read from the locally extracted primary text. Its proof builds the coordinate germs in R{t}, which confirms the endpoint-analytic assertion. The supplied algebraic lemmas are part of this imported classical theorem, not claimed as newly reproved here.

In that source a semianalytic set is locally a finite union of sets defined by finitely many strict real-analytic inequalities and real-analytic equalities. This definition concerns FINITELY MANY real ambient coordinates. It does not supply curve selection in an arbitrary smooth shape space or in a general Banach space.

## 3. Real analyticity of the entire actual far response

Let H=L²(S²;C), regarded as a real Hilbert space. Write

    Delta(x,alpha,epsilon)
       =farfield(D2(x),alpha I0+epsilon p_d)
          -farfield(D1(x),alpha I0+epsilon p_d),

using the same fixed normalization for both obstacles. We show Delta is real analytic into H, with the ENTIRE angular response retained.

As in the all-N proof, choose a fixed containing sphere Sigma_R and extend the radial graphs by cutoff to diffeomorphisms of each fixed truncated reference exterior Omega_j^R, identical near Sigma_R. The map x to this extension is real analytic into each C^m: the extension is linear in the radial displacements, and determinants, matrix products and inverses are analytic in a small C^1 neighborhood of the identity. Set X_j={u in H¹(Omega_j^R): the trace on the inner reference wall is zero}, with X_j* its continuous antidual. The pulled-back Helmholtz variational operator, including the fixed EXACT outgoing DtN Lambda_R on the outer trace, therefore is real analytic in bounded-operator norm X_j->X_j*. Its inverse is real analytic near x=0 by its norm-convergent Neumann expansion around the invertible reference exterior operator. Reference invertibility uses actual outgoing Dirichlet uniqueness and the coercive-plus-compact argument, not any interior or shell spectral nonresonance. Thus the deliberately retained shell resonance does not invalidate this step.

The exterior total forcing is (partial_r-Lambda_R)(alpha I0+epsilon p_d), linear in alpha and epsilon. Its pulled-back solution is consequently jointly real analytic in (x,alpha,epsilon) into H¹ on the fixed truncated domain. Subtract the same entire incident field. Near Sigma_R the coordinate map is the identity. The scattered Dirichlet trace on Sigma_R is analytic in H^(1/2), and its normal trace is Lambda_R applied to it. The outgoing Green representation on that fixed sphere expresses the far field as the sum of its two traces paired with smooth angular kernels. This is a bounded linear map to C^m(S²), for every fixed m, and hence to H. Composing proves the claimed real analyticity of Delta.

This proof uses the actual full exterior solution maps. It does not claim access to additional measured incidences. The two scalar coefficients alpha,epsilon are parameters of a proposed physical return family, not additional data used to infer original uniqueness.

An independent primary comparison is Dalla Riva–Luzzini–Musolino, arXiv:2110.05393v2, Theorem4.5, whose full far-field analytic-map proof and geometric definitions were read. That theorem treats a bounded connected C^(1,beta) reference obstacle with connected exterior, injective C^(1,beta) boundary embeddings with injective differential, Im k>=0, and pulled-back C^(1,beta) Dirichlet data; it obtains a real-analytic map to C²(S²). The current reference balls satisfy that geometry. We give the exact fixed-DtN argument above, so no theorem about a different PDE or a nonresonant interior is silently imported.

## 4. One analytic scalar encodes the COMPLETE equality

Define the scalar

    J(x,alpha,epsilon)=||Delta(x,alpha,epsilon)||²_H.

On the underlying real Hilbert space, squared norm is a continuous quadratic polynomial. Hence J is real analytic in the finite real coordinates (x,Re alpha,Im alpha,Re epsilon,Im epsilon). Moreover J=0 if and only if Delta=0 as a full L² function. The actual far fields are smooth, so L² equality is equality for every observation direction. This is not replacement by finitely many observations, moments, multipoles or residual coordinates.

Suppose the theorem were false. There would be points approaching (0,1,0) with J=0 and epsilon!=0. In real coordinates the set

    Z={J=0, (Re epsilon)²+(Im epsilon)²>0}

is semianalytic, defined by one real-analytic equality and one strict real-analytic inequality. Translate the base point to0. The curve-selection theorem yields an analytic-at-zero arc

    t -> (x(t),alpha(t),epsilon(t)),

starting at (0,1,0), lying in Z for every small positive t. In particular the full actual far fields agree on that arc and epsilon(t) is not the zero analytic germ. Its convergent complex power series therefore has a first nonzero coefficient of some FINITE order N>=1: epsilon^(j)(0)=0 for j<N and epsilon^(N)(0)!=0. A real positive coefficient is unnecessary; the all-N theorem permits a nonzero complex coefficient.

Composition of the analytic parameter arc with x->r_j(x) is a C^N curve in every C^m, for each finite N. Thus it is a C^N curve in the C∞ topology required by the all-N physical proof. Positivity, strict radial separation, whole smooth walls and connected exteriors hold in the chosen neighborhood throughout the arc.

Every hypothesis of FINITE_ORDER_RETURN_PROOF.md is now satisfied: exact high-E auxiliary base, arbitrary real graph jets, scalar radial alpha, first finite nonzero plane order N, genuine outgoing scattered fields, and equality of the FULL far fields. That theorem gives a contradiction. Therefore the base point is not in the closure of Z, which is exactly existence of the asserted neighborhood V.

## 5. Scope, checks, and first open arrow

This closes a nonautomatic local static arrow: exact matching points with a nonzero original-plane coefficient cannot accumulate at the high-E auxiliary seed INSIDE any one fixed finite-dimensional analytic shape family. An analytic family with arbitrarily high but fixed smooth angular basis is permitted; finite angular support is never assumed in Section1. Every resonant l3 mode and every other low shell mode remains available.

The closure uses a full exact Hilbert norm and finite-dimensional real-analytic geometry. It does not infer a curve from an infinite-dimensional sequence, use only a finite-mode residual, claim a neighborhood uniform as family dimension grows, or eliminate far-away original-plane coincidences. The all-N theorem separately leaves C∞ flat activation paths open. This static theorem rules out such accumulating static points ONLY in the stated finite analytic family, since there an analytic arc would also exist regardless of how a particular smooth path was parametrized.

Neither theorem solves the original full problem. First open original arrow: extend an incidence-specific static restriction to arbitrary unchanged admissible smooth pairs, with no finite-dimensional-family or auxiliary-seed assumption, or construct an exact admissible original-plane counterpair.

Reproduction: read the all-N proof and its exact high-E algebra; verify the actual fixed-DtN analytic solution map; form the single full residual norm J; check the finite-dimensional semianalytic hypotheses against Ruiz(7.2); then apply the all-N contradiction. No numerical approximation or fresh verdict is used.

Terminal verdict: CHECKPOINT.


---
# Module D
Exact source: tasks/R1/NONLINEAR_RATE_BARRIER_PROOF_V2.md

# A nonlinear local rate barrier at the actual radial same-data seed

Version2. The frozen version1 is preserved byte-for-byte. This version supplies the explicit material-to-Eulerian bridge requested independently by the PHYSICS and ANALYSIS reviewers; it changes no statement or quantitative exponent.

AUTHOR_RESEARCH; no independent verification claimed. RH_MODE=RETHLAS_ONLY. This statement concerns an actual auxiliary radial seed and its actual plane perturbation. It does not replace or settle the original arbitrary-obstacle, coefficient-one-plane problem.

## 1. Exact selected statement

Fix the original k>0 and d∈S². Put

    L=2π, σ=(−15+sqrt(40L²−375))/4,
    A=(−L+sqrt(L²+4σ))/2, B=A+L,
    a=A/k, b=B/k, M=√(4π).

For real smooth f_a,f_b on S² define the radial-graph obstacles

    D_j(f_j)={rθ:0≤r<r_j+f_j(θ)},    r_a=a, r_b=b.

Choose a fixed Banach norm X=C^(m,α)(S²;R), m≥5 and 0<α<1, and set δ=||f_a||_X+||f_b||_X. Restrict to a sufficiently small fixed ball δ<δ0 so these are positive, nested, smooth radial graphs with connected exteriors. Use the same physical incidence on both:

    I_ε=(1−ε)I0+εp_d,
    I0(X)=M j0(k|X|),  p_d(X)=exp(ik X·d),    ε real.

Let F_j(f_j,ε) be the complete complex far field of the ACTUAL sound-soft response to I_ε, in the normalization s=exp(ikr)F/(4πr)+O(r^-2).

For every γ>2/3 and every C0<∞ there is ε0>0 such that no 0<|ε|<ε0 and no such real smooth graph pair satisfy simultaneously

    F_a(f_a,ε)=F_b(f_b,ε) on all S²,
    δ≤C0 |ε|^γ.                                             (1.1)

Equivalently, exact same-data pairs cannot approach this seed with graph size O(|ε|^γ) for any γ>2/3. This is a static statement about possible sequences; differentiability, analyticity, or even continuity of f as a function of ε is not assumed.

The complete shell eigenspace is retained. This seed has at least eight real eigenfunctions at k², including the radial and all seven degree-three modes. No conclusion at γ=2/3 or below is asserted. No existence of any exact pair with ε≠0 is asserted.

## 2. Actual reference fields and normalization

The exact physical reference total field is

    U0(r)=M exp(−iA)sin(kr−A)/(kr),
    s0(r)=−M exp(−iA)sin A·exp(ikr)/(kr).

It satisfies U0=I0+s0, is zero at a and b, and only s0 is outgoing. Exterior uniqueness identifies the same U0 for both reference balls. The actual outward material-normal derivatives are

    q_a=M exp(−iA)/a,      q_b=M exp(−iA)/b.                  (2.1)

The inequalities 3<π<22/7 and π²<10 give 0<σ<5, 0<A<5/6 and B<299/42, hence B²<56. Every shell-resonant spherical degree satisfies ℓ≤6 by the radial Dirichlet energy identity. All of those degrees remain in the argument; they are never inverted or discarded. Here is the exact high-multiplicity calibration. The recurrence gives H3(z)=exp(iz)P(z)/z⁴, where P(z)=z³+6iz²−15z−15i. Direct expansion gives Im(P(B)conjugate(P(A)))=−(B−A)[6(AB)²+45AB+225−15(B−A)²]=0, since AB=σ and 2σ²+15σ+75−5L²=0. Also exp(i(B−A))=1. Thus j3(kr)y3(A)−y3(kr)j3(A) vanishes at both a and b. It is nonzero by the radial Wronskian j3 y3'−j3' y3=1/z². Multiplication by all seven real degree-three spherical harmonics gives seven independent shell eigenfunctions, in addition to the radial mode. This is not a numerical eigenvalue claim, and no assertion that these modes exhaust E is made.

Use real orthonormal spherical harmonics. The normalized zonal harmonic is Z_ℓ(θ)=sqrt((2ℓ+1)/(4π))P_ℓ(θ·d). The coefficient of the actual plane in this mode is

    c_ℓ=sqrt(4π(2ℓ+1)) i^ℓ.

Only degree zero is affected by subtracting I0. All selected degrees below are large and therefore use this exact coefficient without any incident truncation.

Write H_ℓ=j_ℓ+i y_ℓ for the outgoing spherical Hankel function, and D_ℓ=(2ℓ−1)!!, with D0=1. A term t_ℓ H_ℓ(kr)Z_ℓ has normalized far-field coefficient (4π/k)(−i)^(ℓ+1)t_ℓ. Every conversion between far field and outgoing coefficient below retains this fixed factor.

## 3. A genuine fixed-chart quadratic remainder

We prove the required remainder in the physical field trace, rather than assume a formal Newton expansion.

Fix R>b+1, enlarged if necessary in physical units, and let Ω_j=B_R\closure(B_(r_j)). Let V_j={u∈H¹(Ω_j):γ_(r_j)u=0}. Extend each graph f_j by a bounded linear real extension E_j f_j to a C¹ vector field supported in a collar of its reference inner sphere, zero near ∂B_R, with E_j f_j(r_jθ)=f_j(θ)θ. For δ0 small, Φ_f=Id+E_j f is a C¹ diffeomorphism from Ω_j to the deformed truncated exterior. Positivity of its Jacobian and preservation of the walls follow from ||E_jf||_(C¹) being small. Smooth f gives a smooth diffeomorphism and the original admissible smooth obstacle.

Let Λ_k be the outgoing exterior DtN map on the fixed sphere ∂B_R with outward radial derivative. Pull the physical TOTAL field back by Φ_f. It belongs to V_j and solves the exact variational problem

    a_f(u,v)=L_ε(v),
    a_f(u,v)=∫_(Ωj)[C_f∇u·∇conjugate(v)−k²J_f u conjugate(v)]
                            −<Λ_k γ_Ru,γ_Rv>,
    L_ε(v)=<∂r I_ε−Λ_kγ_R I_ε,γ_Rv>,                       (3.1)

where J_f=det DΦ_f and C_f=J_f(DΦ_f)^−1(DΦ_f)^−T. The right side is affine in ε and independent of f because Φ_f is the identity near the outer sphere.

Here a_0:V_j→V_j* is a bounded isomorphism. For clarity, its Fredholm foundation is the usual outgoing truncated exterior problem: use the coercive form ∫(|∇u|²+|u|²)−<Λ_iγu,γu>, where Λ_i is the decaying Yukawa DtN on the outer sphere. Its boundary contribution is nonnegative by the exterior Yukawa energy identity. The volume embedding is compact, and Λ_k−Λ_i:H1/2→H−1/2 is compact. The latter follows by subtracting the two exterior solutions with equal Dirichlet trace: the difference has zero boundary value, forcing in H¹, and hence H³ regularity on a smaller smooth collar, so its normal derivative gains regularity and is compact in H−1/2. Thus a_0 is Fredholm of index zero. A vector in its kernel extends across ∂B_R as an outgoing exterior solution with matching value and normal traces. Its complete inner Dirichlet trace is zero. The imaginary flux, Rellich, and connected-exterior continuation give zero. Fredholm index zero gives the stated isomorphism. These are the precise real-frequency exterior foundations also proved in staged C087 REQ3 AppendixA; no shell nonresonance assumption enters.

As maps of f in a sufficiently small X ball, J_f and C_f are real analytic into L∞. Indeed DΦ_f depends bounded-linearly on f, its determinant is polynomial, and the inverse is given by a convergent matrix Neumann series in L∞. Consequently a_f is analytic in bounded-operator norm V_j→V_j*. The operator inverse

    a_f^−1=[I+a_0^−1(a_f−a_0)]^−1 a_0^−1

is analytic in a fixed smaller ball by its Neumann series. Therefore u(f,ε)=a_f^−1 L_ε is analytic in f and affine in ε as a V_j-valued map. Its second f derivatives and its first f derivative for the incident-difference response are uniformly bounded on a smaller fixed ball. Taylor's integral formula proves

    ||u(f,ε)−u(0,0)−D_fu(0,0)f−ε∂εu(0,0)||_(H¹(Ωj))
        ≤C(||f||_X²+|ε| ||f||_X).                           (3.2)

Taking the fixed outer trace yields the SAME bound in H1/2(∂B_R). Because the pullback is the identity there, these are actual physical traces. The incident field is affine in ε, so its trace has zero remainder. Thus the remainder is the trace of an actual outgoing remainder FIELD on r>R, obtained by subtracting the reference scattered field and the two first variations from the actual scattered field.

For the difference of the two obstacles, denote this outgoing remainder by E and its unit-sphere outer trace by e_R(θ)=E(Rθ). Equations(3.2) and trace continuity give

    ||e_R||_(H1/2(S²))≤C(δ²+|ε|δ).                          (3.3)

All constants depend on the fixed reference geometry, k,R and chart, not on spherical degree or on a putative ε-dependent path. In particular the normalized far-field remainder also satisfies ||E∞||_(L²)≤C(δ²+|ε|δ), but (3.3) is the stronger physical estimate used below.

The distinction between material and Eulerian derivatives is essential here. For a fixed real graph direction f_j write V=E_j f_j, Φ_t=Id+tV, and u_t=U_t∘Φ_t, where U_t is the actual physical TOTAL field at fixed reference incidence I0. The analytic derivative dot u=∂_t u_t|_0 belongs to V_j and therefore has ZERO inner trace. The physical, or Eulerian, derivative is instead

    w=dot u−V·∇U0.                                        (3.4)

This identity follows by writing U_t=u_t∘Φ_t^−1 and differentiating on any fixed compact subset of the reference exterior. More explicitly, u_t=U0+t dot u+o(t) in H¹, U0 is smooth, and composition by Φ_t^−1 tends strongly to the identity in H¹ on a smaller compact subset. Differentiating the smooth reference term gives −V·∇U0; the composed t dot u term gives t dot u+o(t). Thus (3.4) is an actual compact-exterior H¹ derivative. Differentiating the physical Helmholtz equation against any fixed compactly supported test function gives (Δ+k²)w=0. On the inner sphere, V=f_jν and the tangential gradient of the identically zero reference trace vanishes. Hence the trace of (3.4) is

    γ_(rj)w=0−f_j ∂νU0=−f_j q_j.                         (3.5)

Near the outer sphere V=0 identically, so w=dot u there, including their outer value and normal traces. Differentiation of the exact transparent condition at fixed incidence consequently gives ∂r w=Λ_k γ_Rw, which identifies the outgoing exterior extension. Exterior Dirichlet uniqueness now identifies w with the physical outgoing solution used for the modal columns in section4. In particular, although (3.2) is first proved for the material pullback, its fixed-outer first variation is EXACTLY the outgoing Eulerian derivative with trace (3.5). This is the bridge that makes the whole-field remainder (3.3) and the modal boundary equations refer to the same physical derivative. The separately linear incident derivative is taken at f=0, where no change-of-coordinates correction is involved. This is also precisely the theorem of Kirsch1993DomainDerivative, Theorem2.1 and following Remarks(a),(b), DOI10.1088/0266-5611/9/1/005: on a bounded connected C² sound-soft obstacle in dimension2 or3, fixed k and plane incidence, every real C² boundary deformation has a far-field derivative equal to the outgoing Helmholtz response with trace −(deformation·ν)∂νU, with compact-exterior field convergence. R1 read that theorem's entire Section2 proof in `../R4/downloads/Kirsch_1993.txt`. Its real-deformation and connected-ball hypotheses hold here; linear integration gives the smooth radial Herglotz seed, and the incidence variation is separately linear. The stronger analytic remainder above is proved directly from (3.1), not imported from a first-derivative theorem.

## 4. Exact high-mode sensitivity of the two REAL controls

Let f_(a,ℓ),f_(b,ℓ) be the real coefficients against Z_ℓ. In an outgoing-coefficient equation, the real shape-derivative columns for the difference a minus b are

    −q_a/H_ℓ(A),       +q_b/H_ℓ(B).                          (4.1)

Indeed a sphere with boundary datum −q_j f_(j,ℓ) has outgoing coefficient −q_j f_(j,ℓ)/H_ℓ(kr_j). Different angular degrees do not mix in this reference derivative. Every nonlinear interaction of the actual deformed obstacles remains in E.

The outgoing coefficient of the reference plane response for sphere r_j is −c_ℓ j_ℓ(kr_j)/H_ℓ(kr_j). After multiplying by exp(iA), the exact full-data equality and its Taylor expansion therefore give, in each ℓ≥1,

    u_ℓ f_(a,ℓ)+v_ℓ f_(b,ℓ)=ε z_ℓ+η_ℓ,
    u_ℓ=−Q_a/H_ℓ(A),  v_ℓ=Q_b/H_ℓ(B),
    Q_a=M/a, Q_b=M/b,
    z_ℓ=exp(iA)c_ℓ[j_ℓ(A)/H_ℓ(A)−j_ℓ(B)/H_ℓ(B)],           (4.2)

where η_ℓ is, up to a sign and the unit phase exp(iA), the outgoing Hankel coefficient of E. Equality of full far fields justifies equality of outgoing coefficients, either by their fixed nonzero far-field multiplier or by Rellich outside R.

Regard (4.2) as a two-by-two REAL system. Put

    Δ_ℓ=j_ℓ(A)y_ℓ(B)−j_ℓ(B)y_ℓ(A).

Its determinant is Im(conjugate(u_ℓ)v_ℓ)=Q_aQ_b Δ_ℓ/(|H_ℓ(A)|²|H_ℓ(B)|²). In this convention Δ_ℓ is POSITIVE for all sufficiently large ℓ. The first-row norm of its inverse is exactly

    d_ℓ=|H_ℓ(A)|²|H_ℓ(B)|/(Q_a|Δ_ℓ|).                     (4.3)

Let f*_(a,ℓ) be the first real coordinate solving the exact unit-plane target (η_ℓ=0,ε=1). The two-wall real calculation gives

    f*_(a,ℓ)=−a sqrt(4π(2ℓ+1))/M
             ·[cos(A+ℓπ/2)j_ℓ(A)+sin(A+ℓπ/2)y_ℓ(A)].      (4.4)

This uses the actual plane coefficient, not an arbitrary residual direction. On one fixed parity and all sufficiently large ℓ,

    |f*_(a,ℓ)|≥sqrt(2ℓ+1)D_ℓ/(8k A^ℓ)≥c D_ℓ.             (4.5)

The cancellation-aware proof of (4.5) is reproduced in section5. The inverse formula implies the exact stability estimate

    |ε| |f*_(a,ℓ)|≤|f_(a,ℓ)|+d_ℓ|η_ℓ|.                    (4.6)

Low shell resonances make some low-degree real systems singular; they have no bearing on a system with sufficiently large ℓ. No uniform inverse on the full angular space, and no removal of the full E, is being assumed.

### Independent unequal-coefficient elimination

Root subsequently supplied the author note `phase_082/ROOT_APPROX_MODE_IDENTITY.md`; R1 read and checked it after deriving (4.2)–(4.6). It gives an equivalent direct audit that no exact-zero substitution is hidden in the inverse estimate. Write C for the phase-normalized incident coefficient, T_a,T_b for the two phase-normalized outgoing coefficients, and ξ_a,ξ_b for the real wall coefficients. Their ACTUAL linear boundary equations are C j_A+T_a H_A=−Q_a ξ_a and C j_B+T_b H_B=−Q_b ξ_b. Put ζ=T_a−T_b and D'=j_B y_A−j_A y_B=−Δ_ℓ. Multiplying their difference by H_B gives

    H_B ζ=C(j_B−j_A H_B/H_A)−Q_a ξ_a H_B/H_A+Q_b ξ_b.

The identities j_B−j_A H_B/H_A=iD'/H_A and Im(H_B/H_A)=−D'/|H_A|² therefore give the exact relation

    Im(H_B ζ)=D'/|H_A|²·[Re(C conjugate(H_A))+Q_a ξ_a].     (4.7)

The outer real control is retained and disappears only from this imaginary part because it is real. Setting C=ε exp(iA)c_ℓ and using the nonzero outgoing discrepancy ζ from the linearized equation yields precisely the bound (4.6), with discrepancy controlled by the actual Taylor remainder, rather than set to zero. This note is acknowledged as root author input; it carried no verification verdict. The physical outer-trace gain in section6 and the2/3 rate are separate R1 derivations.

## 5. Explicit Bessel estimates and determinant sign

The spherical recurrence f_(ℓ+1)=(2ℓ+1)f_ℓ/z−f_(ℓ−1), for f=j,y,H and ℓ≥1, follows from the radial equation and its standard initial functions. For a fixed z>0, set U_ℓ=z^(ℓ+1)|H_ℓ(z)|/D_ℓ. Since U0=1 and U1=sqrt(1+z²), the recurrence and the triangle inequality give

    U_(ℓ+1)≤U_ℓ+z²U_(ℓ−1)/[(2ℓ−1)(2ℓ+1)].

Taking successive maxima and using Σ_(ℓ≥1)1/((2ℓ−1)(2ℓ+1))=1/2 proves

    |H_ℓ(z)|≤K_z D_ℓ/z^(ℓ+1),
    K_z=sqrt(1+z²)exp(z²/2).                                (5.1)

For 0<A<1, the signed normalized recurrence for T_ℓ=A^(ℓ+1)(−y_ℓ(A))/D_ℓ has a minus sign, with T0=cos A and T1=cos A+A sin A. Strong induction using the same telescoping sum gives T_ℓ≥1/4. Hence

    −y_ℓ(A)≥D_ℓ/(4A^(ℓ+1)).                               (5.2)

Rodrigues integration by parts gives

    j_ℓ(z)=z^ℓ/(2^(ℓ+1)ℓ!)∫_(-1)^1 exp(izt)(1−t²)^ℓdt.

Its absolute value is at most z^ℓ/(2ℓ+1)!!. The exact weighted second moment is 1/(2ℓ+3). Since cos(zt)≥1−z²t²/2,

    j_ℓ(z)≥z^ℓ/(2ℓ+1)!!·[1−z²/(2(2ℓ+3))].                (5.3)

In particular j_ℓ(B)≥B^ℓ/[2(2ℓ+1)!!] for all sufficiently large ℓ. Combining (5.2)–(5.3),

    −j_ℓ(B)y_ℓ(A)≥B^ℓ/[8(2ℓ+1)A^(ℓ+1)],
    |j_ℓ(A)y_ℓ(B)|≤K_B A^ℓ/[(2ℓ+1)B^(ℓ+1)].

The ratio of the second bound to the first is at most 8K_B(A/B)^(2ℓ+1), tending to zero. Therefore for every ℓ beyond a fixed threshold,

    Δ_ℓ≥B^ℓ/[16(2ℓ+1)A^(ℓ+1)]>0.                          (5.4)

Substituting (5.1),(5.4) into (4.3) proves

    d_ℓ≤16 K_A²K_B(2ℓ+1)D_ℓ³/[Q_a A^(ℓ+1)B^(2ℓ+1)]
        ≤C C1^ℓ(1+ℓ)^p D_ℓ³                               (5.5)

for fixed positive constants C,C1 and a fixed polynomial power p (p=1 suffices after changing C). This independently verifies the proposed cubic-factorial far-residual sensitivity, including its determinant sign convention.

For (4.5), choose the fixed parity with |sin(A+ℓπ/2)|≥1/√2. The regular term cannot cancel the Neumann growth: for ℓ≥2,

    |cosφ j_ℓ(A)+sinφ y_ℓ(A)|
      ≥[1/(4√2)−A^(2ℓ+1)/((2ℓ+1)!!D_ℓ)]D_ℓ/A^(ℓ+1)
      ≥[1/(4√2)−1/45]D_ℓ/A^(ℓ+1)
      ≥D_ℓ/(8A^(ℓ+1)).                                    (5.6)

Equations(4.4),(5.6), a=A/k and M=√(4π) give exactly (4.5).

## 6. The physical outgoing remainder improves the rate

For every z>0 the exact spherical-Hankel modulus identity is

    z²|H_ℓ(z)|²=Σ_(j=0)^ℓ c_(ℓ,j)z^(−2j),
    c_(ℓ,j)=(ℓ+j)!(2j)!/[(ℓ−j)!(j!)² 2^(2j)]>0.             (6.1)

Here c_(ℓ,0)=1 and c_(ℓ,ℓ)=D_ℓ². For completeness, the finite outgoing polynomial obtained from H0=−i exp(iz)/z and the spherical recurrence makes the left side an even finite polynomial in z^−1 with constant coefficient1. If v=zH_ℓ then v''+(1−ℓ(ℓ+1)/z²)v=0. Thus w=|v|² satisfies

    w'''+4(1−ℓ(ℓ+1)/z²)w'+4ℓ(ℓ+1)w/z³=0.

Substituting that finite polynomial gives

    c_(ℓ,j+1)=(2j+1)(ℓ−j)(ℓ+j+1)c_(ℓ,j)/[2(j+1)],

which proves (6.1), positivity, and its final coefficient. Therefore the nonasymptotic bound

    |H_ℓ(z)|≥D_ℓ/z^(ℓ+1)                                  (6.2)

holds for all ℓ and every positive real z.

Project the actual outgoing remainder E on Z_ℓ outside the fixed sphere R. Its radial coefficient is η'_ℓ H_ℓ(kr). The trace coefficient is η'_ℓ H_ℓ(kR). Since η_ℓ in (4.2) differs from η'_ℓ by at most a unit phase/sign, equations(3.3),(6.2) give

    |η_ℓ|≤C(δ²+|ε|δ)(kR)^(ℓ+1)/D_ℓ.                       (6.3)

This factor 1/D_ℓ is a consequence of the actual outgoing PDE remainder. It would be unavailable for an arbitrary L² far-field error detached from a bounded physical trace. Combining (5.5),(6.3) gives

    d_ℓ|η_ℓ|≤C C2^ℓ(1+ℓ)^p D_ℓ²(δ²+|ε|δ).                 (6.4)

Also |f_(a,ℓ)|≤||f_a||_(L²(S²))≤Cδ. With (4.5)–(4.6), every sufficiently large degree on the selected parity obeys

    c |ε| D_ℓ ≤ Cδ+C C2^ℓ(1+ℓ)^p D_ℓ²(δ²+|ε|δ).            (6.5)

No angular mode has been omitted from the nonlinear remainder. Its bound is uniform in degree before choosing ℓ as a function of ε.

## 7. Exact exponent comparison and proof of the theorem

Suppose (1.1) holds along a sequence with η=|ε|→0 and δ≤C0η^γ, γ>2/3. On the fixed surviving parity choose the largest ℓ for which D_ℓ≤η^(−1/3). For small η this ℓ exceeds every fixed threshold above. The next same-parity degree has

    D_(ℓ+2)=(2ℓ+1)(2ℓ+3)D_ℓ>η^(−1/3),

so

    η^(−1/3)/[(2ℓ+1)(2ℓ+3)]<D_ℓ≤η^(−1/3).                 (7.1)

Moreover D_ℓ≥ℓ!≥(ℓ/e)^ℓ implies ℓ=o(log(1/η)). Consequently every fixed C^ℓ(1+ℓ)^q is η^(−o(1)). This is an elementary estimate of the selected integer degree, not an interchange of infinite series.

Divide (6.5) by ηD_ℓ. Equations(7.1) and δ≤C0η^γ bound its three right-hand contributions by constants times

    η^(γ−2/3−o(1)),
    η^(2γ−4/3−o(1)),
    η^(γ−1/3−o(1)),                                       (7.2)

respectively. All three tend to zero for γ>2/3, contradicting the positive constant on the left. This proves the sequence exclusion. If the asserted uniform ε0 for a fixed C0 failed, choosing a sequence ε→0 from its failures would give that contradiction, so the quantified version in section1 follows.

The originally proposed γ>3/4 calculation is also valid as a weaker result. If only ||E∞||_(L²)≤C(δ²+ηδ) is used, then |η_ℓ| has no 1/D_ℓ gain and (6.5) has D_ℓ³. Choosing D_ℓ≈η^(−1/4) gives the normalized exponents γ−3/4, 2γ−3/2 and γ−1/2, all positive for γ>3/4. The improvement to2/3 is justified specifically by the true outer-trace Taylor bound and outgoing continuation, not by changing the nonlinear remainder assumption silently.

## 8. Hostile checks, limitations, and original endpoint

The reference ε=0 radial same-data pair remains legal and nontrivial; the theorem explicitly requires ε≠0. Arbitrary low-mode resonant motions are allowed and enter δ; they cannot cancel a selected high-degree real system, while their nonlinear interactions are retained in the uniform remainder. Arbitrary nonaxisymmetric smooth graph components are also permitted. The selected zonal coefficient is merely one actual projection of the full data equation.

The result does not assume a path or differentiable return, and therefore goes beyond the preceding C¹ tangent obstruction. It excludes rates such as δ=O(|ε|^(3/4)) and O(|ε|), but not δ=O(|ε|^(1/2)), a critical2/3 rate, or slower approach. Finite-cutoff tangent matching remains possible at large cost; it does not contradict the exact full-data sequence exclusion.

Only a fixed neighborhood of this explicit auxiliary radial pair is considered. No arbitrary original pair is assumed connected to it. No statement about ε=1, a remote path, topology-changing limits, or the original full-class uniqueness alternative follows. The first open physical arrow is to control an exact continuation outside this excluded cusp, or derive a static original-plane obstruction independent of the auxiliary seed.

## 9. Reproducibility and proof status

The proof uses fixed-domain variational inversion, exact real two-wall modal algebra, Rodrigues, a spherical recurrence and its positive modulus polynomial, and an explicit integer-degree selection. The primary shape derivative source is fully stated in section3 and was read with its complete proof. Native theorem search was executed and its raw result is saved; none of its unrelated returns is imported. No numerical campaign, solver, installation, verifier, descendant or formalization was used. Exact symbolic/rational checks of the exponent identities and coefficient recurrences are preserved separately; they support algebra, not a numerical certificate of the theorem.

Terminal verdict for this bounded author result: CHECKPOINT.


---
# Module E
Exact source: tasks/R1/ACTUAL_ONE_STEP_CONTRACTION_PROOF_V3.md

# A legal nonlinear one-step correction in the actual radial-plus-plane system

Version3. Both frozen earlier versions are preserved byte-for-byte. This version adds an admissible C-infinity limiting-pair qualification to the conditional iteration discussion in section7; the finite-step theorem is unchanged. All nonlinear-field dependencies below refer specifically to `NONLINEAR_RATE_BARRIER_PROOF_V2.md`, including its explicit material-to-Eulerian derivative bridge.

AUTHOR_RESEARCH, independently unverified. RH_MODE=RETHLAS_ONLY. This proof is a complementary quantitative construction to the frozen local2/3 rate barrier; it is not an exact same-data counterpair and does not reach the original pure-plane endpoint.

## 1. Exact selected statement

Use the fixed k,d and explicit high-E radial seed of `NONLINEAR_RATE_BARRIER_PROOF_V2.md`: M=√(4π), 0<A<5/6, B=A+2π, a=A/k, b=B/k, I0=M j0(k|X|), Iε=(1−ε)I0+εp_d. The reference balls have the same actual radial scattered field, and their actual normal derivatives are q_a=M exp(−iA)/a and q_b=M exp(−iA)/b.

Fix m≥5, α∈(0,1) and X=C^(m,α)(S²;R). For every sufficiently small real ε≠0 there are EXPLICIT real finite-harmonic graph functions f_a(ε),f_b(ε) defining positive nested complete smooth radial-graph obstacles with connected exteriors, such that for every τ>0,

    ||f_a(ε)||_X+||f_b(ε)||_X ≤ Cτ |ε|^(3/4−τ),             (1.1)
    ||F_a(f_a(ε),ε)−F_b(f_b(ε),ε)||_(L²(S²))
                            ≤ Cτ |ε|^(3/2−τ).              (1.2)

Here F_j is the complete complex far field of the ACTUAL physical sound-soft response to the full Iε. The constants and smallness threshold may depend on τ and the fixed chart. No incoming mode is truncated. The ratio of this residual to the reference pair's residual tends to zero. For all sufficiently small ε the constructed residual is nevertheless nonzero, by the frozen2/3 rate barrier.

The construction and estimates are analytic, with no PDE solver or numerical residual substituted for the actual response. They establish one genuine local nonlinear contraction of the residual, not an exact nonlinear root, an iterative convergence result or a path to ε=1.

## 2. Explicit finite correction

Let P_ℓ denote the Legendre polynomial relative to the original axis d. The actual incident derivative p_d−I0 has coefficients

    α_ℓ=(2ℓ+1)i^ℓ−M·1_(ℓ=0)

multiplying j_ℓ(kr)P_ℓ(θ·d). Define C_ℓ=exp(iA)α_ℓ and the real radial combination

    w_ℓ(z)=Re(C_ℓ)j_ℓ(z)+Im(C_ℓ)y_ℓ(z).

For an integer N≥1 set

    h_a^N(θ)=−a/M Σ_(ℓ=0)^N w_ℓ(A)P_ℓ(θ·d),
    h_b^N(θ)=−b/M Σ_(ℓ=0)^N w_ℓ(B)P_ℓ(θ·d).                (2.1)

These are real smooth normal graph directions. In each retained degree choose the common outgoing first-variation coefficient

    t_ℓ=−i exp(−iA) Im(C_ℓ).

Then exp(iA)[α_ℓj_ℓ+t_ℓH_ℓ]=w_ℓ is real at both walls, and its boundary values equal −exp(iA)q_j times the specified real velocity coefficients in (2.1). Exterior uniqueness on each reference ball identifies this with its actual physical first variation. Thus the two full far-field derivatives agree exactly in degrees≤N.

This choice is allowed at every shell-resonant degree as well: it selects the zero parameter in the exact real endpoint-matrix kernel, rather than projecting away that kernel. All other possible resonant motions remain unneeded choices. Degrees>N have zero wall velocity, but the original incident derivative and its full physical responses in those degrees remain.

## 3. A complete upper bound on the real graph control

Put D_ℓ=(2ℓ−1)!!. The elementary spherical recurrence estimate from the frozen proof gives, for every fixed z>0,

    |H_ℓ(z)|≤K_z D_ℓ/z^(ℓ+1),
    K_z=sqrt(1+z²)exp(z²/2).                                 (3.1)

Since w_ℓ(z)=Re(C_ℓ conjugate(H_ℓ(z))), its absolute value is at most |α_ℓ||H_ℓ(z)|. The actual plane coefficient satisfies |α_ℓ|≤C(1+ℓ), including the altered constant degree.

Here is an elementary sufficient graph-norm estimate without a hidden uniform harmonic bound. Write P_ℓ as a polynomial in μ. Its coefficient absolute sum S_ℓ obeys S_(ℓ+1)≤2S_ℓ+S_(ℓ−1), by the Legendre recurrence, with S0=S1=1. Thus S_ℓ≤3^ℓ. The coefficient absolute sum of its rth derivative is at most ℓ^r3^ℓ. Since μ=θ·d has bounded derivatives in a finite smooth sphere atlas, the chain rule gives

    ||P_ℓ(θ·d)||_(C^(m+1)(S²))≤C_m 3^ℓ(1+ℓ)^(m+1).

On compact S² the C^(m+1) norm bounds C^(m,α), so this estimate also bounds X. Combining it with (2.1),(3.1), summing finitely many terms, using D_ℓ≤D_N, and increasing fixed constants gives

    ||h_a^N||_X+||h_b^N||_X ≤ C K^N(1+N)^p D_N              (3.2)

for fixed C,K≥1 and a fixed integer p. In particular this is an upper estimate in the TRUE real graph chart needed by the nonlinear remainder. It is not merely a modal L² bound or a freely prescribed complex loading.

## 4. The complete omitted actual plane-response tail

In a degree ℓ>N the actual first wall velocities vanish. The outgoing reference-ball plane-response coefficient is therefore

    t_(j,ℓ)=−(2ℓ+1)i^ℓ j_ℓ(kr_j)/H_ℓ(kr_j).

The exact bounds |j_ℓ(z)|≤z^ℓ/(2ℓ+1)!! and |H_ℓ(z)|≥D_ℓ/z^(ℓ+1) give

    |t_(a,ℓ)−t_(b,ℓ)|
        ≤[A^(2ℓ+1)+B^(2ℓ+1)]/D_ℓ²
        ≤C K0^ℓ/D_ℓ².                                    (4.1)

These estimates were proved in the frozen rate proof by Rodrigues and the exact positive Hankel modulus polynomial. No large-degree asymptotic error is omitted.

The normalized far-field multiplier has modulus4π/k and the Legendre squared norm is4π/(2ℓ+1). Hence Parseval gives a squared tail bounded by a constant times

    Σ_(ℓ>N) K0^(2ℓ)/[(2ℓ+1)D_ℓ^4].                         (4.2)

The ratio of successive positive summands is at most K0²/(2ℓ+1)^4 and is eventually≤1/2. Thus, after enlarging constants to cover a fixed initial range,

    ||D_shape Δ(0,0)(h_a^N,h_b^N)+∂εΔ(0,0)||_(L²)
                        ≤C K1^N/D_N²,                     (4.3)

where Δ=F_a−F_b. Every degree>N is included in this convergent tail. Equation(4.3) does not replace the incident plane by its finite angular truncation.

## 5. Actual nonlinear recomputation and legal step

Define η=|ε| and choose N=N(η) to be the largest integer with

    D_N≤η^(−1/4).

For small η this integer tends to infinity, and

    η^(−1/4)/(2N+1)<D_N≤η^(−1/4),
    N=o(log(1/η)).                                         (5.1)

The last assertion follows from D_N≥N!≥(N/e)^N. Therefore every fixed K^N(1+N)^p is η^(−o(1)). Set the ACTUAL graph functions to

    f_a(ε)=ε h_a^(N(η)),      f_b(ε)=ε h_b^(N(η)).           (5.2)

Equation(3.2) proves δ(ε)≤η^(3/4−o(1)), which means exactly (1.1). In particular δ→0 in C² as well as X. For sufficiently small η,

    ||f_a||∞<a/2,
    ||f_a||∞+||f_b||∞<(b−a)/2.

Thus both radial graphs are positive and separated. Each is a complete embedded C-infinity sphere because it is a finite harmonic graph; its interior is bounded and its exterior is connected. The two obstacles remain distinct, since their radial gap is positive. No singular, unbounded, or limiting material replaces these actual finite graphs.

Apply the fixed-domain analytic field map of `NONLINEAR_RATE_BARRIER_PROOF_V2.md`, section3, to these ACTUAL deformed obstacles. That proof gives a uniform physical Taylor remainder, first in the field trace and then in the normalized full far-field L² norm:

    Δ(f,ε)=D_shapeΔ(0,0)f+ε∂εΔ(0,0)+R(f,ε),
    ||R(f,ε)||_(L²)≤C(δ²+ηδ).                              (5.3)

The physical derivative in (5.3) is precisely the one used in (2.1). To make that identification explicit, if Φ_t=Id+tE_j h_j and u_t=U_t∘Φ_t is the material pullback, then γ_inner dot u=0 while w=dot u−(E_j h_j)·∇U0 has γ_inner w=−h_jq_j and solves the outgoing homogeneous Helmholtz equation. The extension E_j is identically zero near the fixed outer sphere, so w=dot u there. Therefore the analytic pullback Taylor estimate and its outer-field/far-field remainder use the same physical Eulerian solution whose real boundary coefficients were matched in section2. These identities and the compact-exterior differentiation argument are proved in the cited version2, equations(3.4)–(3.5); no zero-trace material derivative is substituted for the physical boundary derivative.

The radial reference difference Δ(0,0) is exactly zero. Equations(4.3),(5.2),(5.3) therefore recompute the TRUE nonlinear full residual with the bound

    ||Δ(f(ε),ε)||_(L²)
        ≤η C K1^N/D_N²+Cδ²+Cηδ
        ≤η^(3/2−o(1))+η^(3/2−o(1))+η^(7/4−o(1)).           (5.4)

For every τ>0 this gives (1.2), after increasing constants and decreasing the smallness threshold. No simulated residual or formal Newton step is used in (5.3)–(5.4): (5.3) is an estimate for the actual outgoing physical solutions, uniform throughout the fixed graph neighborhood.

## 6. Strict contraction and simultaneous nonzero residual

At the undeformed pair, exact linearity in incidence and the common radial response give

    Δ(0,ε)=ε P,
    P=F_(B_a)(p_d)−F_(B_b)(p_d).

Here P is nonzero. For a sufficiently large degree the determinant j_ℓ(A)y_ℓ(B)−j_ℓ(B)y_ℓ(A)>0, proved explicitly in the frozen rate argument; hence j_ℓ(A)/H_ℓ(A) differs from j_ℓ(B)/H_ℓ(B). The actual plane coefficient is nonzero in that degree, so the corresponding far-field difference coefficient is nonzero. Consequently ||Δ(0,ε)||=η||P|| with ||P||>0.

Taking any τ<1/2 in (1.2) gives

    ||Δ(f(ε),ε)||/||Δ(0,ε)||≤Cτ η^(1/2−τ)→0.              (6.1)

Thus this is an actual strict nonlinear residual contraction for all sufficiently small η.

It cannot silently be an exact root. Choose, for example, τ=1/24 in (1.1): then δ≤Cη^(17/24), and17/24>2/3. The frozen nonlinear rate barrier excludes exact full-data equality in this graph neighborhood for all sufficiently small η. Hence the constructed residual is strictly positive even though it obeys (1.2).

## 7. Why no iterative or original endpoint follows

The reference modal system is diagonal only because the current seed is radial. After the first correction the actual geometry is nonspherical. No uniformly controlled real inverse for its new two-wall derivative, nor a uniform lower bound on the relevant singular directions, has been supplied. The new residual is also not the original plane target direction for which the finite correction was explicitly designed. Reusing its data-specific coefficient cancellation as if it applied to an arbitrary later residual would be false reasoning.

More sharply, an iteration converging in the same C^(m,α) chart to an admissible C-infinity limiting pair, with total graph size O(η^γ), γ>2/3, and with full residual tending to zero would contradict the proven local static barrier. The smooth-limit qualification is necessary for this invocation of the stated barrier: C^(m,α) convergence alone does not preserve C-infinity regularity. The actual far-field map is continuous in this chart by section5's analytic construction, so under the stated qualification the residual limit is the far-field difference of that admissible smooth limiting pair. Therefore any proposed such scheme must fail at least one of uniform correction control, convergence, the claimed residual limit, or the retained graph-size estimate. This argument does not identify an actual divergent sequence; it identifies the exact missing implication that a putative convergence proof would have to address.

The first unproved arrow is: control subsequent ACTUAL nonspherical two-wall residual corrections in a way that preserves admissibility and converges to full data equality, while escaping the excluded local size bound. The present one-step estimate does not establish that arrow. Moreover the incidence remains Iε with small ε, not the original p_d at ε=1. No continuation in ε to that endpoint, compactness, or original counterpair follows.

## 8. Dependencies and reproducibility

The real finite correction, fixed graph analyticity and outgoing-transfer bounds are fully proved in this R1 packet. The earlier complete physical shape derivative dependency is Kirsch1993DomainDerivative, Theorem2.1 and Remarks(a),(b), DOI10.1088/0266-5611/9/1/005, stated and context-checked in the frozen nonlinear proof after reading its full primary proof. No new external theorem is needed here. The exact original k,d and amplitude-one plane are unchanged inside the incident mixture.

To reproduce, use (2.1) as the finite real graph directions, choose N by (5.1), and apply the exact factorial and analytic-remainder bounds. There is no solver-dependent or floating-point claim. No original terminal theorem, independent fresh verification, or formalization is claimed.

Terminal verdict for this bounded author result: CHECKPOINT.


---
# Appendix0: complete reused exterior foundations
The following exact complete C087 REQ3 AppendixA is mathematical background, not an inherited verdict.

## Appendix A. Carrying exterior PDE foundations and normalization

This appendix records the exact elementary exterior facts used above. All boundaries in the selected theorem are compact C∞ boundaries, all real wave numbers are positive, and the real-frequency exterior is connected. These facts are not being inferred from a verifier verdict or from another author's summary.

### A1. Local regularity, traces and continuation

A weak H¹ solution of (Δ+k²)u=0 in an open set is smooth and real analytic there. One direct reduction is to V(x,t)=e^(kt)u(x), which is distributionally harmonic in four dimensions. Mollification, the harmonic mean-value identity and the Poisson formula on smaller balls give smoothness and convergent local power series; restrict t=0. A solution vanishing on an open subset of a connected domain therefore vanishes on that domain by continuation of its convergent power series along overlapping balls.

On a smooth boundary collar, the local elliptic estimate needed in section4 is: if z∈H¹, z has zero Dirichlet trace, and (Δ+k²)z=f with f∈H¹, then on every smaller collar

    ||z||_H³ <= C(||f||_H¹ + ||z||_H¹(larger collar)).

To obtain it, flatten the boundary in a finite C∞ atlas, multiply by an interior collar cutoff, and apply tangential difference quotients to the weak equation; the zero Dirichlet trace is preserved by tangential differentiation. The energy estimates control two tangential derivatives and their first gradients. In the flattened equation, the coefficient of the second normal derivative is bounded away from zero, so the equation recovers the two-normal derivative from tangential second derivatives, first derivatives and f. Differentiating that relation once, using the tangential bounds and f∈H¹, recovers all third derivatives. Absorbing cutoff and smooth-coefficient commutators on the larger collar gives the stated estimate. Iteration gives C∞ boundary regularity for smooth Dirichlet data and smooth forcing. The estimate requires no analyticity of the boundary.

The trace map H¹→H^(1/2) and a bounded right inverse can be seen in a half-space by extending tangential Fourier data with the factor exp(-t sqrt(1+|ξ|²)); its H¹ energy is equivalent to the H^(1/2) boundary norm. Flattening and a partition of unity yield the stated maps on every compact smooth wall. The normal trace of an H³ function is H^(3/2). Bounded smooth domains admit bounded H¹ extensions by reflection in boundary charts; Fourier truncation on a containing cube then proves compactness of H¹→L². These observations also justify compactness of a gain-of-one surface Sobolev embedding used below.

For smooth incident data, the exterior solution is smooth up to each complete original wall. Since its Dirichlet trace is zero, normal coordinates give U(s,t)=t∫_0^1∂_tU(s,λt)dλ on the fluid side. Its extension by zero to the material side is locally Lipschitz. Integration by parts against a compact smooth test function gives exactly

    (Δ+k²)W=(∂_ν U)δ_(∂D),

where ν points out of material. There is no derivative-of-delta term because the value trace is zero. If both value and normal traces vanish on a boundary patch, extension by zero across that patch is a weak homogeneous Helmholtz solution. The analytic continuation just proved then gives local Cauchy uniqueness. This also applies to an interior solution with zero Cauchy data and does not require an analytic wall.

### A2. Outgoing expansion, Rellich and exterior Dirichlet uniqueness

For an outgoing solution outside a containing sphere, exterior Green representation using Φ_k(x,y)=e^(ik|x-y|)/(4π|x-y|) is

    u(x)=∫_(Σ_R)[u(y)∂_(ν_y)Φ_k(x,y)-Φ_k(x,y)∂_νu(y)]ds_y,

where ν_y is the outward normal of the containing ball. This follows from Green's second identity on the region between Σ_R and a larger sphere and the outgoing condition; the far outer boundary terms cancel in the limit. Expanding the kernel on the fixed compact Σ_R gives, uniformly in θ and after radial differentiation,

    u(rθ)=e^(ikr)f(θ)/(4πr)+O(r^-2),
    ∂_ru(rθ)=ik e^(ikr)f(θ)/(4πr)+O(r^-2),

with f smooth in θ. The boundary integral and its differentiated kernels also show continuous dependence of f in every angular C^m norm on the fixed boundary Cauchy traces.

If an outgoing field has f=0, expand it on each outer sphere in the complete spherical harmonics Y_lm. Each radial coefficient solves the spherical Bessel ODE, and its outgoing condition leaves only a multiple of h_l^(1)(kr). The coefficient of e^(ikr)/r is the same nonzero constant multiple of that multiple, namely (-i)^(l+1)/k. Thus f=0 makes every outgoing coefficient zero. Completeness gives u=0 outside the sphere. Interior analytic continuation then gives u=0 on its connected true exterior. This is the needed Rellich argument.

For an outgoing homogeneous Dirichlet solution in G_D, Green's identity on B_R\closure(D) gives

    Im∫_(Σ_R)∂_ru conjugate(u)=0,

because the **whole** material boundary has zero trace. Passing to infinity using the preceding expansion yields

    k/(16π²)||f||²_L²(S²)=0.

Rellich and connected-exterior continuation give u=0. The proof neither deletes any material component nor imposes a radiation condition on a total field.

### A3. Existence, continuity and boundary smoothness of the exterior solution

Here is a standard combined-layer construction with its injectivity argument included. Write S_k and D_k for the single- and double-layer potentials built with Φ_k and the outward material normal. On a compact smooth surface their boundary traces satisfy

    γ_ext D_k=(1/2 I+K_k), γ_int D_k=(-1/2 I+K_k),
    γ_ext S_k=γ_int S_k=S_k,
    ∂_ν^ext S_k-∂_ν^int S_k=-I,
    ∂_ν^ext D_k=∂_ν^int D_k.

These jumps follow by isolating a flat tangent-plane patch: the leading normal kernel is the half-space Poisson kernel with total mass one-half on each side; the remaining curvature kernel is weakly singular and has the same trace from both sides. In local surface coordinates S_k and K_k have at worst an integrable 1/|x'-y'| singularity. The tangential Fourier transform of that leading kernel has order -1; localization and smooth remainders give bounded H^s→H^(s+1) maps. In particular K_k and S_k are compact on H^(1/2), and the potential with H^(1/2) combined density is H¹ on either side up to bounded collars, with the displayed traces. These are the layer estimates required in this construction; their local derivation is independent of any obstacle inverse theorem.

For prescribed Dirichlet f∈H^(1/2)(∂D), seek

    w=D_kψ-iS_kψ,
    (1/2 I+K_k-iS_k)ψ=f.

The boundary operator is Fredholm of index zero since it is one-half the identity plus a compact map. To prove injectivity, suppose its right side is zero. By A2 the exterior potential is zero. The jumps then give w_int=-ψ and ∂_νw_int=i w_int on the complete interior wall. The imaginary part of interior Green's identity is

    ∫_(∂D)|w_int|²=0.

Hence both interior Cauchy traces vanish. The zero-extension Cauchy argument of A1 gives w_int=0 in every material component, so ψ=0. Fredholm index zero proves existence and bounded inverse for every real k>0, without an interior Dirichlet eigenvalue exclusion. The resulting potential is outgoing and A2 gives uniqueness. The bounded inverse and layer bounds give continuity from H^(1/2)(∂D) to H¹ on fixed closed exterior collars and to the smooth far field.

If f is smooth, the equation ψ=2f-2(K_k-iS_k)ψ bootstraps ψ through all Sobolev orders, and the layer traces plus local elliptic estimates give smoothness of w up to the original wall. Since e^(ikx·ω) is smooth jointly in x and ω on compact x-sets, differentiating its parameter ω and using the same bounded solution map proves the smooth angular kernels used in the main proof. Smoothness and compactness of F_D then follow from the fixed-surface far-field representation in A2.

For Yukawa parameter i, existence and decay may instead be constructed variationally. Extend h∈H^(1/2)(∂D) to a compactly supported H¹ function near the wall and solve for the zero-trace correction using the coercive form ∫_(G_D)(|∇w|²+|w|²). The Hilbert-space Riesz representation theorem yields the unique H¹ exterior solution. Green's identity, justified first on large truncated domains and then by H¹ decay, gives

    -<Λ_(D,i)^ext h,h>=∫_(G_D)(|∇w|²+|w|²).

The bounded trace extension and the variational estimate prove the bounded DtN map and the energy identity used to define b_i. The boundary estimates in A1 apply equally to this parameter.

### A4. Physical unitarity with all constants

For g∈C∞(S²), choose polar coordinates about θ and let a_θ(t) be its azimuthal average at ω·θ=t. Its endpoint values are a_θ(1)=2πg(θ), a_θ(-1)=2πg(-θ). Integration by parts twice gives

    Hg(rθ)=(2π/(ikr))[e^(ikr)g(θ)-e^(-ikr)g(-θ)]+O(r^-2),

uniformly with radial derivatives. Combining this with the f-normalized scattered expansion yields outgoing and incoming total coefficients

    A=(-2πi/k)[I+ikF_D/(8π²)]g=(-2πi/k)S_Dg,
    B=(2πi/k)g(-θ).

The imaginary Green flux of the total physical solution is zero because its value trace vanishes on **every** physical wall. In the limiting outer flux, outgoing/outgoing and incoming/incoming terms contribute k(||A||²-||B||²); the two mixed oscillatory contributions have zero imaginary part (or cancel directly). Thus

    0=(4π²/k)(||S_Dg||²-||g||²).

Density extends this isometry to L²(S²). Because F_D is compact, S_D=I+icF_D is Fredholm of index zero. An isometry is injective; index zero makes it surjective, hence S_D is unitary. This proves both S_D*S_D=I and S_DS_D*=I with c=k/(8π²).

For distributional inputs, no norm conservation statement about ||δ_d|| is made. After cancelling the identity, both unitary equations are equalities of smooth-kernel operators. Equality on L² implies equality of their smooth kernels everywhere, so the operator identities extend to distributions by kernel pairing. Physical compact-region convergence for cap approximants follows from A3; this is the only passage to the original plane used above.

Finally, the polarized total-flux limit used in (R4) is obtained by the same outgoing/incoming expansion for U_2 and U_1. Their common incoming term gives ||g||² and their outgoing cross term gives <S_2g,S_1g>. Its coefficient 8π²i/k is twice the imaginary-flux coefficient, exactly as displayed in section2. This completes the physical foundations needed by the selected theorem.

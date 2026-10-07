# Independent audit of Lemmas 3–5 and the final theorem

Run: `20260909T040533Z_bc8e7db5e963`.

RH_MODE: `AUDIT_RH`. History visibility: supplied statement, supplied proof, and verification contract only. This is a bounded mathematical audit; it does not adjudicate or modify canonical project status. Lemmas 1–2 and the external layer-potential source are a conditional dependency boundary being checked separately by the parent verifier. No mathematical software or numerical evidence is used here.

## Hypotheses used

The background is the exact coefficient-one, fixed real positive k, fixed incident direction physical sound-soft field for a nonempty smooth one-sided bounded obstacle with connected exterior. The operator argument fixes one center strictly within that exterior before making any small-radius choice. The conditional inputs from Lemma 2 are a jointly smooth regular part near that center, the outgoing Dirichlet Green function, and its smooth, nonzero far field. The final theorem additionally uses the open dense transverse-current conclusion of Lemma 1.

## Lemma 3, in written order

The Newton kernel addition formula with the stipulated factor 1/(4π) gives the degree-l trace eigenvalue 1/(2l+1), and the exterior eigenvalue r^(-l-1)/(2l+1). These eigenvalues establish the claimed Sobolev isomorphism because the H^(s+1)/H^s spectral weight is comparable to l+1.

Write R_t=S_t−S_0−itM. Its kernel is t²qF(tq), where q is chord distance and F is smooth with uniformly bounded derivatives for the small parameter range. Since q is globally Lipschitz on the sphere product and its weak first observation derivative has absolute value at most 1, the kernel and its first observation derivatives are bounded by C t². Cauchy–Schwarz on the compact product gives ||R_t||_(L²→H¹)≤C t².

For a rotational vector field X, rotational invariance gives X_observation K=−X_source K. Rotation fields have zero surface divergence, so integration by parts yields X R_t μ=R_t Xμ. This identity is valid weakly for the Lipschitz remainder kernel. Repeated application gives X_1⋯X_j R_tμ=R_t X_1⋯X_jμ. For j≤s, the right side has an H¹ bound by C t²||μ||_(H^s). Rotational fields span the tangent spaces and their products give equivalent integer Sobolev norms. Thus ||R_t||_(H^s→H^(s+1))≤C_s t². No higher pointwise derivative of the nonsmooth chord-distance kernel is required. The claimed expansion follows.

Findings: zero critical errors; zero gaps.

## Lemma 4, in written order

A closed ball around the center lies inside the original exterior. To preserve exterior path connectivity, any path meeting the removed ball can be rerouted inside a slightly larger ball, through its connected concentric sphere or annulus. Endpoints in that annulus can first be connected to the larger sphere without crossing the removed ball. The original boundary and the new sphere are separated, so the new obstacle satisfies the stated smoothness and one-sidedness conditions.

In the exact Green representation, the outside factor ε cancels the 1/ε from the singular kernel at x=x0+εω. The resulting exact boundary operator is S_(kε)+εR_ε with the displayed signs. The original boundary condition follows from the old Green function's zero Dirichlet trace; the added term is outgoing and solves Helmholtz outside both obstacles.

Joint regular-part smoothness implies R_ε=4πH_D(x0,x0)M+O(ε) as H^s→H^(s+1). In this estimate the remainder kernel and any fixed finite number of angular derivatives are bounded by O(ε). Combining with Lemma 3 gives T_ε=S_0+εβM+O(ε²), with β=ik+4πH_D(x0,x0). Taylor expansion gives f_ε=U0+εg·ω+O(ε²) in H^(s+1).

The bounded operator S_0^(-1)(T_ε−S_0) on H^s is O(ε), so a Neumann inverse exists for every sufficiently small positive radius. Inserting μ_app=U0+ε(3g·ω−βU0) into the boundary equation leaves an O(ε²) residual in H^(s+1), because S_0(3g·ω)=g·ω and S_0(1)=M(1)=1. The uniformly bounded inverse proves μ_ε−μ_app=O(ε²) in H^s. Exterior Dirichlet uniqueness identifies the represented solution with the exact physical solution.

On a fixed compact set K separated from the unit sphere, all free kernels and their first observation derivatives are uniformly bounded. The off-sphere free potential is

U0/r + ε[(g·y)/r³ − βU0/r + ikU0] + O_(C¹(K))(ε²).

The regular part is 4πεH_D(x0,x0)U0+O_(C¹(K))(ε²). Subtraction from the Taylor expansion of U(x0+εy) gives precisely U0 A+ε[(g·y)C−βU0 A]+O_(C¹(K))(ε²). The source locations remain in the fixed exterior neighborhood for all sufficiently small ε.

For the current calculation write a=U0 A and b=(g·y)C−βU0 A. The physical current is

ε^(-1) Im(conj(a)∇a) + Im(conj(a)∇b+conj(b)∇a) + O(ε).

The first term is zero. The β terms sum to −(β+conj(β))|U0|² A∇A and have zero imaginary part; this does not assume β is real. The remaining expression is

A∇[(J0·y)C]−(J0·y)C∇A.

The differentiated C¹ remainder contributes O(ε), including its product with the ε^(-1) leading physical gradient. Hence the error claimed for the physical current is uniform on each fixed K.

Using ∇A=y/r³ and ∇C=3y/r⁵, the associated real linear operator is

AC I + [3A/r⁵−C/r³] y⊗y.

Its tangential eigenvalue is AC=(r−1)²(r²+r+1)/r⁴. Its radial eigenvalue is AC+3A/r³−C/r=1−2/r+2/r³−1/r⁴=(r−1)³(r+1)/r⁴. Therefore N/T=(r²−1)/(r²+r+1) tends to zero as r decreases to 1. All printed expressions agree.

Findings: zero critical errors; zero gaps, conditional on the stated Lemma 2 boundary.

## Lemma 5, in written order

The far field of the exact layer is the integral of the Green far field against the exact density with factor −ε. Joint smoothness gives G_D^∞(θ,x0+εη)=G_D^∞(θ,x0)+O_(C^m_θ)(ε) uniformly in η for any fixed m. The density is U0+O_(H^s)(ε), hence U0+O_(L¹)(ε). The leading integral is therefore −4πεU0G_D^∞(θ,x0), with the stated O_(C^m)(ε²) remainder.

Arbitrary angular differentiation acts on the smooth far-field kernel, so the fixed density regularity s≥6 does not impose an upper limit on m. The constants may depend on m and the center as allowed.

A nonzero transverse current implies U0≠0. The conditional nonzero Green far field then makes a=4π|U0| ||G_D^∞(·,x0)||_(L²)>0. The exact difference norm lies between aε−Cε² and aε+Cε², giving the claimed two-sided positive multiple bounds and nonvanishing after decreasing the radius threshold.

Findings: zero critical errors; zero gaps, conditional on Lemma 2's smoothness and nonvanishing assertions.

## Final theorem, in written order

Lemma 1 supplies a transverse point in every prescribed exterior open set. A small closed neighborhood lies inside that open set.

For b=|P_dJ0|>0, e_T=P_dJ0/b, and ω=(d+te_T)/sqrt(1+t²), direct calculation gives d·P_ωJ0=(t²L−tb)/(1+t²). The stated t is positive and obeys t|L|<b/2, so this expression is strictly negative. The N/T limit permits one fixed r*>1 for which the absolute radial contribution is at most half the negative tangential contribution. Since T(r*)>0, the limiting longitudinal current is at most −T(r*)m0/2. The uniform O(ε) current remainder can be made less than T(r*)m0/4 for every sufficiently small radius. Thus c*=T(r*)m0/4 is fixed and strictly positive. Restricting the radius further keeps the fixed scaled evaluation neighborhood inside the chosen exterior neighborhood. Current continuity supplies the nonempty exterior open set. Lemma 5 applies because the chosen current is transverse.

For the sequence, the one-sided smooth boundary supplies a nonempty local exterior near any boundary point b0. Lemma 1 allows a transverse x_n within distance 1/n. Once x_n is fixed, the center-dependent threshold and the C^n far-field convergence permit a positive ε_n below all the displayed bounds. No uniform estimate in n is being used. Nonvanishing and backflow hold after decreasing the radius. Increasing C^n norms imply convergence in each fixed C^m. Every satellite closure point lies within ε_n+|x_n−b0|<2/n of the old obstacle closure, while the old closure is a subset of the new one; this proves the stated Hausdorff estimate.

Findings: zero critical errors; zero gaps, conditional on the verified carrying Lemmas 1–2.

## Dependency boundary and reproducibility

The checked implication is (Lemma 1 and Lemma 2 and the standard Newton kernel harmonic expansion) ⇒ Lemmas 3–5 and all three final theorem conclusions. No external source check of Lemma 2 is claimed by this bounded review. No earlier author or verifier conclusion was used. No equal-data, topology-preserving boundary convergence, global uniformity, or original A/B conclusion follows or is promoted here.

To reproduce, check the rotation integration-by-parts identity, substitute μ_app into the exact boundary operator, multiply the two-term scaled field expansion with the ε^(-1) physical-gradient factor, and factor the resulting radial and tangential coefficients. These are analytic checks; no floating computation is involved.

## Supplemental stress test: Lemmas 1–2 and the original hypotheses

At the parent's separate request, the two earlier lemmas were independently reconstructed from the supplied proof. This supplemental check uses no earlier verdict, no outside project history, and no external source inspection. The standard layer jump/mapping facts are treated as explicit dependencies whose public-source verification belongs to the parent verifier.

### Lemma 1

The real and imaginary parts of a homogeneous Helmholtz solution are real analytic in its open domain. Hence the current and its fixed transverse projection are real analytic. Vanishing on a nonempty open subset implies global vanishing on connected G, component by component. Thus J=qd for a real analytic q.

The exact identity div J=Im(|∇U|²+conj(U)ΔU)=0 uses the real fixed k and homogeneous Helmholtz equation. Since d is constant, it gives d·∇q=0. For a ball containing the obstacle, every forward d-ray from x·d>R remains outside that ball. The coefficient-one incident wave has modulus one, and the stated physical scattered-field asymptotics imply J(x+td)→kd. Constancy along that ray therefore yields q(x)=k. Analyticity on connected G then gives J=kd everywhere.

The nonempty bounded open obstacle has a boundary point. One-sided smoothness supplies an exterior approach to that point; the physical total field is smooth up to the boundary locally, and its Dirichlet value is zero. Thus its gradient stays bounded locally while U tends to zero, so J tends to zero. This contradicts k>0. The transverse zero set has empty interior; continuity makes its complement open, and empty interior of the zero set makes that complement dense. No division by U, phase choice, continuation through D, connectivity of D, or boundary connectivity is used.

Findings: zero critical errors; zero gaps, conditional on the explicitly listed standard local regularity and scattering facts.

### Lemma 2: boundary geometry and invertibility

The boundary is a closed bounded smooth embedded surface and is therefore compact. Connected coordinate neighborhoods cover it; a finite subcover proves that it has finitely many connected components. Distinct compact boundary components are separated, so off-diagonal layer kernels are smooth. The local jump and mapping statements therefore extend componentwise from the connected-surface setting. This extension concerns local operator properties; invertibility is established independently in the supplied proof.

The compact perturbation B=I/2+K−iηS has Fredholm index zero on C(Γ). A kernel element belongs to L²(Γ), and its identity φ=−2(K−iηS)φ plus the stated H^s→H^(s+1) mappings inductively puts it in every H^s, hence in C^∞. The combined potential has zero exterior Dirichlet trace and is outgoing. Its imaginary flux identity on the truncated exterior gives zero outgoing far-field norm. Rellich followed by unique continuation on connected G makes that potential identically zero on G.

The specified jump conventions give

v⁻=v⁺−φ=−φ,

∂νv⁻=∂νv⁺−iηφ=−iηφ.

In particular there is no sign change from having multiple boundary components: ν is the outward normal of D on each component. Green's first identity gives

∫_Γ conj(v⁻)∂νv⁻=iη∫_Γ|φ|²=∫_D(|∇v⁻|²−k²|v⁻|²).

The right side is real, while η>0, so φ=0. This establishes injectivity and hence the bounded inverse without any interior spectral exclusion. The sum can be understood directly as integration over D. It is also a finite componentwise sum: each bounded nonempty component of D has a boundary, and along any connected boundary component the locally adjacent interior component is constant, so the number of interior components is bounded by the finite number of boundary components. No connectedness of D or Γ is introduced.

### Lemma 2: regular part and its far field

For each source separated from Γ, applying the fixed bounded inverse to the smooth C(Γ)-valued incident boundary kernel constructs φ_y exactly. In a fixed exterior compact neighborhood, every source derivative of that kernel is uniformly bounded in C(Γ). The density consequently has the same smooth parameter dependence in C(Γ). The observation kernels of the combined potential and every fixed observation derivative are uniformly smooth away from Γ. Differentiation under the surface integral therefore establishes joint smoothness of H_D near the diagonal without invoking reciprocity or a nonresonant single-layer inverse.

The stated far-field kernel follows by differentiating e^(−ikθ·z)/(4π) in the source normal: its double-layer factor is −ikθ·ν(z), and the combined single-layer factor is −iη. Adding the fundamental-source far field e^(−ikθ·y)/(4π) gives the full Green far field. Uniform smooth angular and source derivatives follow from the same compact integral estimates.

If this full far field vanished, Rellich would give a zero solution outside a ball containing D and y. The punctured set G\{y} is connected: an open connected Euclidean domain is polygonally connected, and any path through y can be detoured inside a small ball contained in G, since a punctured ball in dimension three is path connected. Unique continuation then gives zero on all of G\{y}. The fundamental kernel equals 1/(4π|x−y|)+O(1), while H_D is smooth near y, so its pole cannot vanish. This is the required contradiction.

Findings: zero critical errors; zero gaps in the analytic reconstruction, conditional on the parent's independent validation of the listed classical layer/scattering dependencies.

### Scope stress test

Connectedness of the exterior is used precisely for unique continuation, both in the transverse-current lemma and the combined-potential uniqueness argument. One-sided smoothness supplies the correct local exterior and outward interior normals, boundary regularity, and smooth compact boundary calculus. Nonemptiness and k>0 are indispensable to the transverse-current contradiction. Coefficient one fixes the asymptotic current to kd. Disconnected obstacles, handles, and disconnected boundaries introduce no further restriction. The construction adds one separated smooth component and does not claim preservation of boundary topology, a center-uniform bound, equality of data, or either original alternative A or B.

First unsupported implication within this supplemental analytic reconstruction: none identified. Public-source applicability remains an explicitly separate audit responsibility, not an assumed completed verdict.

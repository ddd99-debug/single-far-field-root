# C088 ANALYSIS: exact joint-trace obstructions and separated-wall closure

Status: reviewer-authored mathematical derivation, awaiting a different nonauthor reviewer before use as a carrying result. This document is not an independent audit of its own new proof and has not been submitted to a verifier. Original full problem remains unresolved.

RH_MODE=RETHLAS_ONLY. Exposure: current C088 packet followed by the complete staged C087 REQ3 statement and proof, including Appendix A. History-aware, not blind. All mathematical roles use the required Astra/ultra configuration; hidden effective backend is unverified.

## 1. Definitions, hypotheses and exact Sobolev spaces

Fix k>0. D1 is an admissible smooth sound-soft obstacle, G1 its connected exterior, Γ1 its whole boundary, and ν1 points from material into fluid. For h∈L²(S²), U1^h=Hh+s1^h is the actual response, with Hh(x)=∫e^(ikx·ω)h(ω)dω and only s1^h outgoing. Put q1^h=∂ν1U1^h. On a second complete smooth wall Γ2 separated from Γ1 and contained in G1, put f2^h=U1^h|Γ2. Thus the own-solid zero extension W1 agrees with U1 on Γ2 in the two configurations treated below.

The bounded map is

    T:h ↦ (q1^h,f2^h) ∈ Y=H^(-1/2)(Γ1) × H^(1/2)(Γ2).

The anti-dual source space is

    Y'=H^(1/2)(Γ1) × H^(-1/2)(Γ2),
    L_(α,β)(h)=∫Γ1 α conjugate(q1^h) − ∫Γ2 β conjugate(f2^h).

Each integral denotes the corresponding continuous Sobolev pairing, linear in the source α or β. The displayed integral notation is literal for smooth fields. Crucially, arbitrary dual α,β are not the original actual pair (W2^d,q2^d). Their relationship is an additional physical restriction, analyzed separately in section 6.

The surface fields are actually smooth for h∈L² because Hh has compact-region derivatives of every order and the exterior solution depends continuously on its boundary input. The weaker spaces Y are chosen because they are the natural full trace spaces and support the claimed closures. No assertion of density in a stronger norm is made.

For arbitrary intersecting walls, W1 is globally H¹loc and its Γ2 trace belongs to H^(1/2), but the source construction below has not been proved for intersecting Γ1,Γ2. No separated-wall theorem is silently applied to that case.

## 2. Background exterior source problem and exact adjoint formula

For any (α,β)∈Y', define v to be the unique outgoing H¹loc field in G1 such that

    (Δ+k²)v=β δΓ2 in G1,
    v|Γ1=α.

Existence at every real k>0, including every interior or shell eigenvalue, is explicit. Let Φ=e^(ik|x−y|)/(4π|x−y|), so (Δ+k²)Φ=−δ. Form the single layer S2β=∫Γ2Φβ. It belongs to H¹loc, has continuous value across Γ2, and its derivative jump in ν2 is −β. The field −S2β therefore has source +βδΓ2. Add the unique outgoing homogeneous exterior D1 solution with boundary value α+(S2β)|Γ1. Since the walls are separated, the cross-wall trace is smooth, hence admissible. The sum has the required boundary and source. Uniqueness follows by subtracting two such fields, which removes the source and leaves the homogeneous outgoing Dirichlet problem in G1.

Use v∞ normalized by v(rθ)=e^(ikr)v∞(θ)/(4πr)+O(r^−2). Set S1=I+ikF1/(8π²), which is unitary on L²(S²). Then

    L_(α,β)(h)=<v∞,S1 h>=<S1* v∞,h>.                 (2.1)

Proof: for smooth data, the second Green identity on B_R∩G1, with the Γ2 jump included, is

    ∫Γ2 β conjugate(U1^h)
      =∫∂B_R (∂r v conjugate(U1^h)−v∂r conjugate(U1^h))
        +∫Γ1 α conjugate(q1^h).

The inner-wall sign is plus because the truncated-exterior normal is −ν1 and U1^h=0. Thus the outer flux is −L_(α,β)(h). The total-field expansion from C087 REQ3 Appendix A4 is

    U1^h(rθ)=(-2πi/k)e^(ikr)(S1h)(θ)/r
                 +(2πi/k)e^(−ikr)h(−θ)/r+O(r^−2).

In the flux, the outgoing v paired with the conjugate of the outgoing part of U contributes the factor

    (2ik)/(4π) · (2πi/k)=−1,

while the equal-phase incoming cross term cancels. Therefore outer flux=−<v∞,S1h>, proving (2.1). Smooth densities are dense in Y'; continuity of the layer/source construction and of the trace pairings extends the formula to the stated Sobolev spaces. Smooth h are dense in L², so there is no loss in first using their asymptotic expansion.

Since S1 is unitary,

    (α,β) annihilates T(L²(S²)) iff v∞=0.            (2.2)

This equivalence uses all test h only as mathematics. It does not assume additional measured same-data illuminations. The complete source problem, not separate marginal-density assertions, controls the joint range.

## 3. Disjoint geometry: exact finite resonance defect

Assume closure(D1)∩closure(D2)=∅ and the exterior of closure(D1)∪closure(D2) is connected. (This last condition is stated explicitly; separated balls satisfy it.) Write

    E2={φ∈H¹_0(D2):(Δ+k²)φ=0},
    N2={∂ν2 φ:φ∈E2} ⊂ H^(-1/2)(Γ2).

Every component is included in E2. The exact annihilator is

    Ann(T)={ (0,−∂ν2φ): φ∈E2 }.                     (3.1)

Proof of necessity: (2.2) and Rellich imply v=0 in the connected exterior of the union. In particular v=0 in an exterior collar of every Γ1 and Γ2 point, so α=0 and the interior trace of v on Γ2 is zero. Let φ=v|D2. It is an interior Helmholtz solution with zero Dirichlet trace, hence belongs to the full E2. The source jump is

    β=∂ν2v|ext−∂ν2v|int=−∂ν2φ.

Proof of sufficiency: given φ∈E2, extend it by zero from D2 into the remainder of G1. This lies in H¹loc, is outgoing because it is compactly supported, has boundary value zero on Γ1, and has distributional source −(∂ν2φ)δΓ2. It is exactly the source problem of section 2. Its far field vanishes, so it is an annihilator. No resonant component is discarded.

The finite-dimensional space N2 has dimension dim E2. Injectivity of φ↦∂ν2φ follows because zero value and normal trace permit a homogeneous zero extension and unique continuation. Thus Hahn–Banach gives the exact norm closure

    closure_Y Ran(T)=H^(-1/2)(Γ1) × N2^⊥,            (3.2)

where N2^⊥={f∈H^(1/2)(Γ2):∫Γ2 n conjugate(f)=0 for every n∈N2}. In particular the product closure is all Y precisely when k² is not a Dirichlet eigenvalue in D2. This conclusion is asymmetric in D1,D2 because T uses the D1 physical response. No interior nonresonance assumption on D1 is needed.

Exact resonant countertest at the original fixed k: take D2=B_R(c), R=π/k, and any disjoint D1 with connected union exterior. The smooth nonzero eigenfunction φ(x)=j0(k|x−c|) has φ|Γ2=0 and ∂ν2φ=−1/R. Hence for every actual U1^h,

    ∫Γ2 U1^h ds=0.

The nonzero dual pair (0,1) annihilates T, up to its harmless scalar factor. This is a real PDE obstruction, not a finite-mode approximation. At a disjoint ball with radius R=π/(2k), k² lies below its first Dirichlet eigenvalue π²/R²=4k², so the closure is the full product by (3.2).

## 4. Nested geometry: infinite compatibility and the full shell resonance

Assume closure(D1)⊂D2 and put Ω=D2\closure(D1). All components of Ω are retained, including any component not meeting Γ1. Define

    V={v∈H¹(Ω):(Δ+k²)v=0 and γΓ2v=0}.

The exact annihilator is

    Ann(T)={ (γΓ1v,−∂ν2v|Γ2): v∈V }.               (4.1)

Proof: if (α,β) is an annihilator, its source field is zero in connected G2 by Rellich. Its shell restriction belongs to V, with inner value α and derivative jump β=−∂ν2v. Conversely any v∈V extends by zero across Γ2 into G2, remains H¹loc in G1, has boundary α=γΓ1v and precisely the source β=−∂ν2v. Its outgoing far field is zero. Equation (2.2) proves (4.1).

At a shell Dirichlet eigenvalue, the full eigenspace

    EΩ={φ∈H¹_0(Ω):(Δ+k²)φ=0}

therefore supplies all pairs (0,−∂ν2φ). These are retained exactly, whether or not a chosen energy form has a larger radical. Nothing here identifies EΩ with that radical.

Away from shell Dirichlet eigenvalues, arbitrary inner data α∈H^(1/2)(Γ1), with outer value zero, determine a unique v∈V. Thus (4.1) is already infinite-dimensional. Equivalently the original trace pair (q,f) is constrained by the bounded off-diagonal DtN relation q=A f obtained by solving the shell problem with zero inner value and outer value f. The map f↦q is bounded H^(1/2)(Γ2)→H^(-1/2)(Γ1). Its graph is a proper closed subspace of Y. At resonance one must replace this graph by the full multivalued relation; deleting EΩ is invalid.

The following exact harmonic description proves the failure of product density at every k for a concrete nested geometry, without invoking a resonance-excluding DtN inverse.

## 5. Concentric-ball annihilators at every k and all angular orders

Let D1=B_a(0), D2=B_R(0), 0<a<R. For orthonormal complex spherical harmonics Y_lm on the unit sphere define

    q_lm=∫S² q(aω) conjugate(Y_lm(ω))dω,
    f_lm=∫S² f(Rω) conjugate(Y_lm(ω))dω.

Let j_l,y_l be the regular and singular spherical Bessel solutions. Their Wronskian is j_l(z)y_l'(z)−j_l'(z)y_l(z)=z^−2. The unique radial solution with value zero and radial derivative one at r=a is

    t_l(r)=k a²[j_l(ka)y_l(kr)−y_l(ka)j_l(kr)].

It follows from separation of variables, with no truncation, that every physical response obeys

    f_lm=t_l(R)q_lm for every l,m.                    (5.1)

Each coordinate functional f_lm−t_l(R)q_lm is continuous on Y. It is nonzero and the functionals are linearly independent because their second coordinate coefficients are different harmonics. Hence Ran(T) has infinite codimension in Y, even though each separate finite harmonic coefficient can be independently excited.

In fact its exact closure is the closed relation defined by all of (5.1). To prove the reverse inclusion, start with any (q,f) in that relation and truncate both harmonic expansions at angular order L. The simultaneous truncations converge in H^(-1/2)×H^(1/2). Each finite pair is physically realized by a finite harmonic Herglotz density because the D1 normal-response multiplier is

    q_lm=β_l h_lm,
    β_l=−4π i^(l+1)/(k a² h_l^(1)(ka)) ≠0.           (5.2)

For verification, the actual exterior mode is

    4π i^l h_lm [j_l(kr)−j_l(ka)h_l^(1)(kr)/h_l^(1)(ka)]Y_lm,

whose radial derivative and Wronskian give (5.2). The outgoing Hankel value is never zero at positive real ka because simultaneous zeros of real j_l and y_l contradict the Wronskian. Choose h_lm=q_lm/β_l for the finitely many retained modes. This proves the exact closure statement and does not claim bounded control costs as L increases.

To express one annihilator in the source normalization of section 1, choose

    α(aω)=t_l(R)Y_lm(ω)/a²,
    β(Rω)=Y_lm(ω)/R².

Then L_(α,β)=t_l(R)conjugate(q_lm)−conjugate(f_lm)=0. These are legitimate smooth source pairs. They are generally not actual (W2^d,q2^d).

For l=0 the coefficient simplifies exactly to

    t_0(R)=a sin(k(R−a))/(kR).

At R−a=π/k it is zero while the constant-channel q is nonzero. The joint range contains a nonzero (q,0) resonance direction, and its annihilator contains the corresponding (0,β) direction. This agrees with the complete C087 auxiliary Herglotz resonance. It does not rule out that calibration, nor does it replace its illumination by the original plane wave. At every other l any zero t_l(R) must likewise be retained; there is no simple-eigenvalue assumption.

## 6. Actual-source restrictions and exact terminal scope

For the original relative identity, the particular dual pair is

    α_actual=W2^d|Γ1, β_actual=q2^d.

Its annihilation of all tests is equivalent to the original equality (using the polarized C087 formula and unitarity), so merely placing it in an annihilator is not an additional measurement or a new terminal theorem.

The disjoint description does nevertheless cleanly distinguish arbitrary dual sources from actual ones. For any nonempty admissible D and coefficient-one plane incidence, its full actual normal derivative q_D^d cannot belong to {−∂νφ:φ∈H¹_0(D), (Δ+k²)φ=0}. Suppose it did. Define Z=U_D^d in G_D and Z=−φ inside D. Both value traces are zero and the normal derivatives match, so Z is a global distributional Helmholtz solution. Then Z−p_d is global Helmholtz and outgoing outside a ball. Green's imaginary flux on a ball has no inner boundary, so its outgoing far field is zero; Rellich and continuation force Z−p_d=0 globally. But Z|∂D=0 whereas p_d never vanishes, a contradiction. This argument uses the whole actual q_D^d, not one component or one angular coefficient.

Combining this observation with (3.1) excludes distinct completely disjoint pairs under the stated connected-union-exterior hypothesis. It is an elementary scoped uniqueness consequence, not a proof of the unrestricted original target. In the nested geometry, membership instead asks whether actual q2^d is the outer normal trace of a shell Dirichlet eigenfunction; gluing that shell function leaves the inner obstacle D1 and therefore creates no whole-space contradiction. The auxiliary radial Herglotz example shows why the shell membership cannot be declared impossible for all illuminations.

Diagonal calibration: when D1=D2, W1|Γ2=0 and T=(q1,0), so every (0,β) annihilates T. The separated-wall source proof is not applied at coincident walls. The original actual pair has α=0 and is consistent. Reverse nesting Γ2⊂D1 likewise gives second trace zero directly and requires no external continuation through material.

Nonnested intersecting walls and hidden common-fluid pockets are not covered by (3.1) or (4.1). The original W extensions retain their wall sources there. Any application of the separated-wall conclusion to such geometry would be the first unsupported implication.

## 7. Dependency and reproducibility audit

Carrying local input read in full: staged_continuation/terminal_stage_20260927b/C087/phase081/SUBMITTED_PROOF_REQ3.md, including all of Appendix A. Specific dependencies used are the Sobolev traces and normal jumps, all-real-k exterior Dirichlet existence, outgoing normalization, unitarity, Rellich and Cauchy uniqueness proved there. The C087 verdict is not a substitute for these statements and proofs. The present new dual construction is independently derived above, not asserted to inherit the earlier accepted scope.

Abstract functional-analytic ingredient: a continuous linear map between Hilbert spaces has range closure equal to the annihilator of its continuous anti-dual kernel. This is the Hahn–Banach separation theorem. Its hypotheses hold for bounded T into Y. All finite-dimensional eigenfunction spaces are complete eigenspaces of the ordinary bounded smooth Dirichlet problem.

The native search_arxiv_theorems query was actually run and persisted in canonical memory. It did not retrieve a theorem matching this exact joint map; no returned theorem is imported. Web background search likewise produced no carrying source. No external paper theorem, numerical approximation, model vote or verifier output is used as evidence for the derivation. Thus no external theorem identifiers are silently missing from a proof step.

To reproduce, check (i) the sign of (Δ+k²)Φ and the Γ2 derivative jump; (ii) the inner normal in the Green identity and the −1 flux coefficient; (iii) both directions of (3.1) and (4.1); (iv) the Bessel Wronskian, derivative of t_l and nonzero multiplier (5.2); (v) that physical gluing in section 6 uses the actual full q. No computation is needed for these exact formulas. No finite harmonic truncation is used as evidence for equality of full far fields.

First open original arrow: exclude the actual unit-plane paired density from the nontrivial annihilator in arbitrary intersecting/nested geometry while retaining complete wall sources and every hidden-fluid component. Nothing here proves that arrow.

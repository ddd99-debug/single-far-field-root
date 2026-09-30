# A1: complete moving-coordinate second trace and critical far-field pairing

RH_MODE=RETHLAS_ONLY. AUTHOR_A1. Exposure HISTORY_AWARE_WITH_FROZEN_DEPENDENCIES. Requested model gpt-6-astra / ultra; effective backend identity UNKNOWN. No independent review or fresh verifier verdict is asserted by this author document. This is a local analytic tool for the original fixed-incidence problem, which remains UNRESOLVED.

## 1. Scope, normalization and dependency boundary

Fix the original real k>0 and d in S² and retain p(x)=exp(ik x·d) with coefficient one. Every obstacle below is a bounded smooth open subset of R³ with connected exterior; its boundary may have several components. Normals point from material into the exterior. Only the scattered field and its Euler derivatives are outgoing. Set

    u^s(rθ)=exp(ikr) f(θ)/(4πr)+O(r^−2).

For a complete current wall Γ, U=p+u^s is the actual total field, q=∂νU, Λ is the complete outgoing Dirichlet-to-Neumann map, and F is the complete outgoing Dirichlet-to-far-field map in this normalization. All components and their interactions are included.

The mathematical dependencies used here are exactly these:

1. The complete exterior Dirichlet problem at the fixed real k is uniquely solvable for smooth complete-wall data, its smooth solutions have the outgoing expansion, and Λ extends boundedly H^{1/2}(Γ)→H^{−1/2}(Γ). These assertions hold on every fixed smooth obstacle with connected exterior, without an interior spectral exclusion.
2. The actual total field is twice differentiable along any finite collection of smooth small material deformations, after pullback to a fixed exterior and in the boundary regularity needed below. Its Euler derivatives solve homogeneous Helmholtz equations and are outgoing. Smoothness of the coordinate Hessian and its symmetry follow from the same construction.
3. For the uniform-family corollary ONLY, the finite constants explicitly listed in §7 are assumed. Establishing those constants on a C^{8,1/2} safe normal-graph ball is A2's separate responsibility. A fixed-base calculation or a bare assertion of continuity does not establish them.

Here is the carrying construction behind dependencies 1–2, rather than an appeal to a past verdict. Enclose the obstacle in a fixed sphere S_R. Its exact outgoing exterior DtN acts diagonally on spherical harmonics by k h_l'(kR)/h_l(kR). The Wronskian of the regular and irregular spherical Bessel functions makes every denominator nonzero at real k. The eigenvalues have leading part −(l+1)/R, and their imaginary parts are 1/[kR²|h_l(kR)|²]>0. On the bounded exterior shell, the Helmholtz form with this exact spherical DtN is a compact perturbation of the coercive zero-frequency form. Its kernel is zero: the imaginary identity kills every outer trace coefficient, and connected-exterior unique continuation kills the remaining field. The Fredholm alternative gives its inverse. A bounded H^{1/2} trace lift and the weak conormal identity give the asserted Λ map. Smooth boundary regularity upgrades smooth data to the needed smooth traces. Under a smooth ambient map equal to the identity near S_R, the pulled volume coefficients are det(DT) DT^{-1}DT^{-T} and det(DT). These depend smoothly in operator norm H¹→(H¹)* on the deformation. At each fixed basepoint the inverse has its usual norm-small Neumann expansion. Applying the local elliptic estimates to parameter differences supplies derivatives in each required boundary Sobolev order. This proves actual physical differentiation; no total field is subjected to outgoing radiation.

The full fixed-domain proof is read in input/C089/phase083/SUBMITTED_PROOF_REQ1.md, Appendix F, and the existing general straight-path second trace is reproduced in input/C089/phase083/submission_001_inputs/A1_COMPLETE_SELECTED_PROOF.md §2. The exact reciprocal normalization is independently reconstructed below and agrees with its §3 and A3_COMPLETE_PROOF.md §2. These are reused foundations, not novelty claims. None of the old numerical arrays or verdict labels is a premise.

## 2. Geometry and exact boundary identities

Let X_t be a smooth material parametrization of complete walls, with X_0 parametrizing the current Γ. At t=0 set

    V=∂t X_t,    A=∂t² X_t,    v=V·ν,    τ=V−vν.

Here A is MATERIAL acceleration. It need not be zero for a flow of an autonomous ambient vector field. Let W=D_Γν be the Weingarten map, II(ξ,ζ)=ξ·Wζ and H=tr W=div_Γν. Thus an outward sphere of radius r has H=2/r and II(ξ,ξ)=|ξ|²/r.

On U|Γ=0 we have ∇U=qν. Differentiating along tangential ξ gives

    D²U(ξ,ν)=ξ·∇_Γq,
    D²U(ξ,ζ)=q II(ξ,ζ).

For the second identity, if γ is a surface curve with γ'(0)=ξ, differentiate U(γ(s))=0 twice. Since ν·γ''=−II(ξ,ξ), D²U(ξ,ξ)=q II(ξ,ξ); polarization gives the general identity. In tubular normal coordinates,

    ΔU=∂ννU+H∂νU+Δ_Γ(U|Γ).

The boundary value U=0 and the Helmholtz equation therefore give ∂ννU=−Hq. In particular

    D²U[V,V]=−H v²q+2v τ·∇_Γq+q II(τ,τ).          (2.1)

For later transport checks, differentiate ν_t(X_t)·∂iX_t=0 and |ν_t|²=1. This yields

    νdot=−∇_Γv+Wτ,
    vdot=A·ν−τ·∇_Γv+II(τ,τ),
    Jdot/J=div_ΓV=Hv+div_Γτ,                      (2.2)

where the dot is material differentiation and J is the surface Jacobian of X_t relative to the parameter surface. The last formula follows by differentiating the square root of the determinant of the surface metric: its logarithmic derivative is the tangential trace of DV. All formulas use the actual current normal; νdot generally does not vanish for an affine material path.

## 3. General second Euler boundary condition, with acceleration

Let w=∂tU_t|Euler and z=∂t²U_t|Euler at t=0. They may first be defined on fixed compact subsets of the exterior and then extended to the boundary by the regularity in §1. Since the incident field is unchanged, both are outgoing. Differentiate U_t(X_t)=0 once and twice:

    w|Γ=−vq,
    z|Γ=−2V·∇w−D²U[V,V]−q A·ν.                 (3.1)

The complete outgoing problem gives ∂νw=Λ(−vq), while ∇_Γw=−∇_Γ(vq). Consequently

    −2V·∇w=2vΛ(vq)+2q τ·∇_Γv+2v τ·∇_Γq.

Combining with (2.1) cancels the two terms involving τ·∇_Γq and proves

    z|Γ=2vΛ(vq)+q[Hv²+2τ·∇_Γv−II(τ,τ)−A·ν].   (3.2)

No q^{-1} occurs. The formula remains valid at every zero of q.

There is a second derivation that checks the material transport terms. Differentiate q_t(X_t)=∇U_t(X_t)·ν_t(X_t). Since ∇U=qν and νdot is tangential,

    qdot=Λ(−vq)−Hvq+τ·∇_Γq.

Differentiate w_t(X_t)=−v_tq_t along the path. The left side is z+V·∇w, and substituting the formulas for vdot, qdot and ∇_Γw gives exactly (3.2). Thus neither current-normal transport nor material acceleration was silently discarded.

## 4. Affine original-base normal coordinates at an arbitrary moving base

Fix Γ₀=∂D₀ with its outward ν₀. For real smooth g in a safe normal-graph neighborhood set

    X_g(x)=x+g(x)ν₀(x),    Γ_g=X_g(Γ₀),    S(g)=f_{D_g}.

For a real smooth direction h the path is X_{g+th}=X_g+t hν₀. At its current basepoint define on Γ_g

    η=h∘X_g^{-1},    e=ν₀∘X_g^{-1},
    a=e·ν_g,        b=e−aν_g,
    c=H_g a²+2b·∇_g a−II_g(b,b).

Thus V=ηe, v=aη, τ=ηb, and A=0 because the original material parametrization is affine. Although A=0, vdot and νdot from (2.2) are generally nonzero. In a sufficiently small normal-graph neighborhood a>0, but the calculations below do not divide by a or use a positive lower bound on q.

Equations (3.1)–(3.2) give the exact actual coordinate derivatives

    DS(g)h=F_g(−aηq_g),
    D²S(g)[h,h]=F_g B_g(h),
    B_g(h)=2aηΛ_g(aηq_g)+q_g cη²+2q_g aη b·∇_gη.    (4.1)

The final term in (4.1) is essential. Current pure-normal graph formulas apply at g=0, where a=1 and b=0, but cannot simply be integrated along g+th without this correction.

For two real smooth directions h₁,h₂, write η_i=h_i∘X_g^{-1}. Direct polarization gives

    B_g(h₁,h₂)=aη₁Λ_g(aη₂q_g)+aη₂Λ_g(aη₁q_g)
      +q_g cη₁η₂+q_g a b·∇_g(η₁η₂).               (4.2)

This is a real-bilinear symmetric Hessian. The physical incidence has not become variable, and the loads are the actual shape-induced ones.

## 5. Exact reciprocal kernel and closed-surface transport pairing

For θ∈S² let P_θ(y)=exp(−ikθ·y). On the SAME complete obstacle D_g, solve the sound-soft testing problem U^θ=P_θ+s^θ, with only s^θ outgoing, and put

    K_g(θ,y)=∂ν_g U^θ(y).

These fields are mathematical test functions and do not add measured incidences. For the outgoing solution E with trace β, the fundamental solution exp(ik|x−y|)/(4π|x−y|), the exterior orientation, and Green representation give

    F_gβ(θ)=∫Γ_g [β∂νP_θ−P_θ∂νE] dS.

The bilinear Green identity between the two outgoing fields E and s^θ has zero infinity term. Since s^θ=−P_θ on Γ_g, it reads

    ∫Γ_g [β∂νs^θ+P_θ∂νE] dS=0.

Adding yields the exact identity, with positive sign and no complex conjugate,

    F_gβ(θ)=∫Γ_g K_g(θ,y)β(y)dS_y.              (5.1)

For complex distributions the bilinear integral pairing is understood as the usual H^{−1/2}–H^{1/2} sesquilinear pairing with the second argument conjugated. Its absolute-value estimate is unchanged.

Set K=K_g(θ,·), q=q_g temporarily. The transport contribution in (4.2) satisfies

    ∫Γ_g Kqa b·∇_g(η₁η₂)dS
       =−∫Γ_g div_g(Kqa b)η₁η₂dS.             (5.2)

This is an ordinary integration by parts on the entire closed surface. Each boundary component is closed; summing it creates no edge terms. If one uses a partition of unity instead, its derivative terms must all be retained and cancel on summation. Therefore define

    L_{g,θ}=Kq[H_g a²+2b·∇_g a−II_g(b,b)]−div_g(Kqa b).

The resulting exact far-field Hessian identity is

    D²S(g)[h₁,h₂](θ)
      =⟨Λ_g(aη₂q),K aη₁⟩_bil
       +⟨Λ_g(aη₁q),K aη₂⟩_bil
       +∫Γ_g L_{g,θ}η₁η₂dS.                  (5.3)

Every derivative of the controls has disappeared from the lower-order integral. The order-one DtN part is estimated by critical duality, not as a pointwise product or an H^{1/2} algebra.

Here is the full pullback, including area. Let J_g>0 be defined by X_g^*(dS_g)=J_gdS₀ and let

    β_g=(D_Γ₀X_g)^{-1}(b∘X_g)

be the tangent vector field on Γ₀. The inverse here is the inverse of D_Γ₀X_g between the two tangent planes. Chain rule gives (b·∇_gη_i)∘X_g=β_g·∇₀h_i. Thus

    ∫Γ_g Kqa b·∇_g(η₁η₂)dS
      =∫Γ₀ J_g[(Kqa)∘X_g] β_g·∇₀(h₁h₂)dS₀
      =−∫Γ₀ div₀{J_g[(Kqa)∘X_g]β_g}h₁h₂dS₀.    (5.4)

In particular the pulled lower-order coefficient is EXACTLY

    J_g[(Kqc)∘X_g]−div₀{J_g[(Kqa)∘X_g]β_g}.       (5.5)

The Jacobian cannot be pulled outside the divergence. Equivalently the tangent Piola formula is

    J_g[div_g Z∘X_g]
      =div₀[J_g(D_Γ₀X_g)^{-1}(Z∘X_g)]

for every tangent Z. Formula (5.4) proves it distributionally, which suffices here. Smoothness gives its pointwise version.

## 6. Sobolev tools and the fixed-base critical estimate

For 0<s<1 on a compact smooth two-dimensional surface, use an equivalent H^s norm consisting of the L² norm and finitely many chart Slobodeckij integrals. For s=1/2 each local double integral has denominator |x−y|³. If φ is C¹, then

    |φ(x)u(x)−φ(y)u(y)|²
      ≤2||φ||∞²|u(x)−u(y)|²
        +2 Lip(φ)²|x−y|²|u(y)|².

The second kernel is |x−y|^{-1}, integrable on a two-dimensional chart. With a finite partition of unity this proves

    ||φu||_{H^{1/2}}≤C_geom ||φ||_{C¹}||u||_{H^{1/2}}.  (6.1)

Complex φ causes no change. The same proof on uniformly bilipschitz charts gives a uniform multiplier constant. If X_g and its inverse have uniform bilipschitz constants and 0<j_*≤J_g≤j^*, direct change of both variables in the Slobodeckij integral gives

    C_pull^{-1}||h||_{H^{1/2}(Γ₀)}
      ≤||h∘X_g^{-1}||_{H^{1/2}(Γ_g)}
      ≤C_pull||h||_{H^{1/2}(Γ₀)}.               (6.2)

The area factors are J_g(x)J_g(y) in the seminorm and J_g(x) in the L² term. For distinct boundary components, use charts on each component; cross-component pieces are harmless bounded L² terms because the fixed compact components have positive separation and the ambient diffeomorphisms preserve a uniform separation. Thus no connected-boundary hypothesis has entered.

At g=0, a=1 and b=0. Formula (5.3) reduces to

    D²S(0)[h₁,h₂](θ)
      =⟨Λ₀(h₂q₀),K₀(θ,·)h₁⟩_bil
       +⟨Λ₀(h₁q₀),K₀(θ,·)h₂⟩_bil
       +∫Γ₀ K₀H₀q₀h₁h₂dS₀.

Bound Λ₀:H^{1/2}→H^{−1/2}, apply (6.1) to q₀ and K₀, and apply Cauchy–Schwarz to the last term. Smooth dependence of the testing solution on θ, or the uniformly bounded smooth incident data and a fixed-domain boundary estimate, bounds ||K₀(θ,·)||_{C¹} uniformly on S². Therefore

    ||D²S(0)[h₁,h₂]||_{L²(S²)}
      ≤C₀||h₁||_{H^{1/2}(Γ₀)}||h₂||_{H^{1/2}(Γ₀)}.  (6.3)

This fixed-base result is the critical counterpart of the inherited s<1/2 obstruction and is a direct duality corollary of known shape differentiation. It is preparation, not yet a uniform-neighborhood theorem.

## 7. Uniform transfer lemma under explicit operator/geometric bounds

Let a family of real smooth graph bases g have the following constants, independent of g and θ:

    ||Λ_g||_{H^{1/2}(Γ_g)→H^{−1/2}(Γ_g)}≤M_Λ;
    ||q_g||_{C¹(Γ_g)}≤M_q,
    sup_θ||K_g(θ,·)||_{C¹(Γ_g)}≤M_K;
    ||a_g||_{C¹}+||b_g||_{C¹}+||H_g||∞+||II_g||∞≤M_G;
    uniform area, atlas and multiplier constant M_mult;
    pullback equivalence (6.2) with constant C_pull.

These geometric norms are computed in uniformly controlled charts or equivalently using the current induced metric. A2's explicit safe-family theorem is needed to establish all of them simultaneously; the present lemma does not deduce them from compactness of a smooth graph ball.

The coefficient L_{g,θ} in (5.3) then satisfies ||L_{g,θ}||∞≤M_L, with M_L a finite expression in M_q,M_K,M_G and the uniform chart constants. Indeed its only differentiated product is div_g(Kqa b), which uses at most one tangential derivative of K,q,a,b; c uses H,II and ∇a. No higher derivative of h_i appears.

For the first dual term in (5.3),

    |⟨Λ_g(aη₂q_g),K_g aη₁⟩_bil|
      ≤M_Λ ||a q_g η₂||_{H^{1/2}}||K_g aη₁||_{H^{1/2}}
      ≤M_Λ M_mult² ||a q_g||_{C¹}||K_g a||_{C¹}
             ·||η₂||_{H^{1/2}}||η₁||_{H^{1/2}}.

The second term has the identical bound. The last term is bounded by M_L||η₁||₂||η₂||₂. Hence there is M_H<∞, independent of g,θ,h₁,h₂, such that

    |D²S(g)[h₁,h₂](θ)|
       ≤M_H||η₁||_{H^{1/2}(Γ_g)}||η₂||_{H^{1/2}(Γ_g)}.

Integrating in θ and using (6.2) proves

    ||D²S(g)[h₁,h₂]||_{L²(S²)}
       ≤sqrt(4π) M_H C_pull²
          ||h₁||_{H^{1/2}(Γ₀)}||h₂||_{H^{1/2}(Γ₀)}.   (7.1)

This proves a uniform real-bilinear response estimate for ALL real smooth controls, with constants independent of their oscillation frequencies. It extends by density as a bounded bilinear map H^{1/2}×H^{1/2}→L², but that extension is only a response operator; a general H^{1/2} function need not define an admissible obstacle.

If the whole segment g+th, 0≤t≤1, lies in this family and actual twice continuous differentiability along it holds, Banach-valued fundamental theorem of calculus gives

    S(g+h)−S(g)−DS(g)h
      =∫₀¹(1−t)D²S(g+th)[h,h]dt.

This is a Bochner integral in L²(S²). Bound (7.1) therefore gives

    ||S(g+h)−S(g)−DS(g)h||₂
      ≤(sqrt(4π) M_H C_pull²/2)||h||_{H^{1/2}(Γ₀)}².  (7.2)

The order of the proof is essential: establish uniform current-base bounds and current-coordinate transport before integrating. Smooth controls may have arbitrarily high frequency subject to the separate high-regularity safe-segment condition. No estimate here replaces that condition by an H^{1/2} smallness condition.

## 8. Exact hostile tests and rejected shortcuts

### 8.1 Translation of the actual obstacle and its exact unit-plane field

For a constant c∈R³ let D_t=D+tc. The exact solution is

    U_t(x)=exp(ikt c·d)U(x−tc).

Its incident part is exactly p(x), not a rescaled physical incidence. Thus

    w=(ik c·d−c·∇)U,
    z=(ik c·d−c·∇)²U,
    f_t(θ)=exp(ikt c·(d−θ))f(θ).

Let v=c·ν, τ=c−vν. Then ∇_Γv=Wτ, so τ·∇v=II(τ,τ), and

    Λ(vq)=−ik(c·d)q−Hvq+τ·∇q.

Substituting into (3.2), with A=0, yields

    z|Γ=−2ik(c·d)vq−Hv²q+2vτ·∇q+qII(τ,τ),

which is exactly the trace of (ik c·d−c·∇)²U by (2.1). The outgoing uniqueness then gives the exact second far-field derivative −k²[c·(d−θ)]²f. This checks the H and II signs with an actual physical scattering family.

### 8.2 A fixed surface under tangential reparametrization

Let X_t be a diffeomorphic reparametrization of one unchanged Γ, with V=τ tangential. Then v=0 and differentiating ν·V=0 along surface curves gives A·ν=−II(τ,τ). Formula (3.2) gives z=0, as required by an unchanged physical obstacle. Omitting the acceleration would instead produce the generally false nonzero trace −qII(τ,τ). Conversely, the straight map x+tτ(x) has A=0 and genuinely leaves the surface at second order, so its second trace −qII(τ,τ) is correct.

### 8.3 Pure normal affine base and sphere sign check

At g=0, V=hν₀, τ=0 and A=0. Formula (3.2) is exactly 2hΛ(hq)+Hh²q. On an outward sphere H=2/r, matching U_{νν}=−2q/r. This is the inherited C089 formula with its original orientation.

### 8.4 q zeros and disconnected boundaries

Every proof line involves multiplication by q or tangential derivatives of q, never division. At a zero of q, the nonlocal term 2vΛ(vq) need not vanish; it is retained. Thus replacing the Hessian by a local factor q times a scalar would be an additional false simplification. All integration by parts is componentwise on closed surfaces and every Λ is the complete exterior operator, so no disconnected-component feedback is omitted.

### 8.5 The area-weight hostile test

Already on a periodic one-dimensional parameter circle, an identity without the density term fails: let J(t)=2+sin t, A(t)=1, β=∂t and h(t)=1+cos t. Then

    ∫₀^{2π} J A β(h²)dt=−∫₀^{2π}J' h²dt=−2π,

while the incorrect expression −∫J div(Aβ)h²dt is zero. This is an auxiliary exact chart-density test, not a physical obstacle counterexample. It isolates precisely the missing ∇J contribution that (5.4) retains. The higher-dimensional surface identity follows from the same product rule and divergence theorem.

### 8.6 High-frequency controls and false endpoint claims

The inherited wall-frequency family h_n=χ cos(ns₁) has ||h_n||_{H^{1/2}}² of order n, consistent with an order-n Hessian. It does not contradict (7.1). The inherited exclusion for H^s-squared remainder bounds at s<1/2 therefore remains intact. This proof does not assert a sharper-than-critical bound, an H^{1/2} geometry class, a residual-energy negative direction, or an actual right inverse.

## 9. Source context and exact literature applicability

Public source downloaded and text-extracted here: Costabel–Le Louër, *Shape derivatives of boundary integral operators in electromagnetic scattering. I: Shape differentiability of pseudo-homogeneous boundary integral operators*, paper_id=Costabel_LeLouer_2012_PartI, arXiv:1105.2474. Lemma 4.2 and its complete proof, Lemma 4.3 and proof, Theorem 4.5 and proof, and Theorem 5.4 and proof were read in the local extraction. The theorem-search results were unhelpful for the exact critical bound and are preserved as actual raw output.

The exact geometric result used only as an independent consistency check is: for a smooth compact reference Γ, a smooth sufficiently small deformation r, Γ_r=(I+r)(Γ), pullback τ_r u=u∘(I+r), and surface density J_r defined by (I+r)^*dS_r=J_r dS, the maps J(r)=J_r and N(r)=ν_r∘(I+r) are infinitely Gâteaux differentiable and

    dJ[r,ξ]=J_r τ_r div_{Γ_r}(τ_r^{-1}ξ),
    dN[r,ξ]=−[τ_r∇_{Γ_r}(τ_r^{-1}ξ)]N(r).

These are Lemmas 4.2 and 4.3; the paper's ∇ of a vector has component gradients as columns. Its wedge/cofactor proof expands the transformed tangent frame and differentiates its determinant/norm. Taking ξ as the material velocity exactly reproduces (2.2). It is not an exterior acoustic inverse theorem and does not itself establish uniform finite-C^{m,α} constants, critical H^{1/2} controls, or residual reachability. Those limits are why the current direct derivation and the separate A2 operator module are necessary. The actual proof above derives the geometric identities without relying on this citation as a black box.

Local PDFs and extracted text are in downloads/ under this A1 directory. No theorem was imported from the unrelated theorem-search hits. The other suggested literature has not been used to claim priority or a stronger result.

## 10. Exact selected statement and first open implication

**Selected analytic transfer theorem.** Under dependencies 1–2 of §1, the actual full far-field map for the same fixed coefficient-one incident plane has, at every smooth safe original-normal-graph base g, the complete coordinate Hessian formulas (4.1), (4.2), (5.3) and the area-corrected pullback (5.4)–(5.5). At each fixed base its Hessian obeys a critical H^{1/2}-product bound. Under the explicit uniform family bounds of §7, that bound is uniform over all bases and all smooth real directions, and every safe segment obeys (7.2). Every statement retains all components and the complete outgoing operator, without dividing by the physical normal trace.

**Proof.** Sections 2–5 derive the complete actual second response from the PDE and exact material boundary chain rule. Section 6 proves the multiplier and pullback tools. Section 7 bounds every term and then performs the integral Taylor step. This is the entire proof of the selected transfer theorem.

**First external module obligation.** To remove the explicit uniform-family assumptions, the integration must supply A2's proof of the listed constants on an explicit C^{8,1/2} safe ball. A1 does not label that obligation proved before seeing that module.

**First physical open arrow after that obligation is met.** Obtain actual real smooth two-sided controls for the current full residual with a uniformly sublinear linearized residual, critical control cost, and simultaneous high-regularity safety. Nothing in this author module proves that arrow. Consequently it supplies a local analytic tool, no original uniqueness proof, no admissible equal-data counterpair, no established iteration and no near-root claim.

Terminal verdict for the original research lane: CHECKPOINT.

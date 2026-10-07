# Selected theorem V2: complete relative-scattering identity and resonant energy correction

V1 is preserved as `RELATIVE_STATEMENT.md`. V2 clarifies that E is contained in the radical (no equality of kernels is asserted), specifies the b_i adjoints throughout, and is supported by the expanded physical foundations in `RELATIVE_PROOF_V2.md`.

Fix k>0. Let D_1,D_2⊂R³ be bounded open sets with complete one-sided C∞ boundaries and connected exteriors G_j=R³\closure(D_j). Components and topology are unrestricted. For g∈C∞(S²), define the entire Herglotz field Hg(x)=∫_(S²)e^(ikx·ω)g(ω)dω and the actual complete Dirichlet solution U_j^g=Hg+s_j^g in G_j, with only s_j outgoing. Normalize

    s_j^g(rθ)=e^(ikr)(F_jg)(θ)/(4πr)+O(r^-2).

Let q_j^g=∂_(ν_j)U_j^g on every wall, where ν_j points from material into fluid. Define W_j^g to equal U_j^g on G_j and zero in its own material, retaining its distributional wall source. Let c=k/(8π²), S_j=I+icF_j, K=S_1*(F_2-F_1), C=Re K. Angular inner products are linear in the first entry. Boundary duality follows the same convention.

**A. Arbitrary original geometry identity.** For every g,

    <Kg,g>=∫_(∂D_1) W_2^g conjugate(q_1^g)
              -∫_(∂D_2)q_2^g conjugate(W_1^g).

Both integrals are over complete original boundaries. This formula requires no nesting, transverse intersection, smooth union, absence of hidden fluid, or equality of fields on bounded common-fluid components. It extends to g=δ_d and hence to the original coefficient-one plane p_d without giving δ_d an angular L² norm.

**B. Strictly nested physical factorization.** Assume additionally closure(D_1)⊂D_2 and set Ω=D_2\closure(D_1). Let Λ_(2,k)^ext be the full outgoing exterior DtN map on ∂D_2 in direction ν_2. Set v=A_volg=U_1^g|Ω and h=γ_2v. Then, including all shell resonances,

    <Kg,g>=-∫_Ω(|∇v|²-k²|v|²)+<Λ_(2,k)^ext h,h>.

In particular -<Cg,g>=Q_k(v), with Q_k(v)=∫_Ω(|∇v|²-k²|v|²)-Re<Λ_(2,k)^ext h,h>. This is a subclass statement; the arbitrary pair is not silently replaced by a nested pair.

**C. Physical solution-space correction.** Let X_H={v∈H¹(Ω):(Δ+k²)v=0 weakly, v|∂D_1=0} and E=X_H∩H¹_0(Ω). Equip X_H with

    b_i(v,v)=∫_Ω(|∇v|²+|v|²)-<Λ_(2,i)^ext γ_2v,γ_2v>,

where Λ_(2,i)^ext is the decaying exterior Yukawa DtN map. The b_i norm is equivalent to H¹. Q_k is represented on X_H by I plus a compact self-adjoint operator, and E is contained in the radical of Q_k on X_H; no converse kernel characterization is asserted. Let P_E be its b_i-orthogonal projection. Then Q_k(v)=Q_k((I-P_E)v). For α=1/2 there exist finitely many b_i-orthonormal e_ν∈X_H∩E^⊥ and real λ_ν<α, namely the indicated eigenvectors/eigenvalues of the restricted form, such that

    -<Cg,g> >= α||A_volg||²_(b_i)
        -α||P_E A_volg||²_(b_i)
        -Σ_ν(α-λ_ν)|b_i(A_volg,e_ν)|².

All finite angular correction functionals are smooth and the formula extends to δ_d.

**D. Exact original same-data return.** If a distinct strictly nested pair satisfied the original single-plane equality at δ_d, then v=A_volδ_d is nonzero and belongs to E. Consequently (I-P_E)A_volδ_d=0, the last sum in C vanishes, and the first two terms in C cancel exactly. This factorization alone yields no contradiction.

In all expressions containing A_vol*, the adjoint is taken from the Hilbert space (X_H,b_i) to L²(S²), so <A_vol*A_volg,g>=||A_volg||²_(b_i). With this convention, M=-C-αA_vol*A_vol has only finitely many negative angular eigenvalues μ_j, with L²-normalized smooth eigenfunctions z_j. At that hypothetical original matching input,

    Σ_(μ_j<0)(-μ_j)|z_j(d)|² >= α(1+k²)||v||²_L²(Ω)>0.

The proof uses finite-rank domination and cap limits of a smooth nonnegative remainder, not a pointwise infinite spectral expansion.

**E. Physical calibration with explicitly different illumination.** For concentric balls of radii a and a+t and normalized constant angular g_0=1/√(4π), the actual full response satisfies

    <Kg_0,g_0>=-(16π²/k)e^(-ikt)sin(kt),
    <Cg_0,g_0>=-sin(2kt)/c.

At t=π/k this is zero while the actual shell field is a nonzero member of E with squared L² norm 8π³/k³. This is an exact physical resonance under Herglotz incidence √(4π)j_0(kr); it is not a unit-plane counterpair. At t=π/(4k) and 3π/(4k), the real signs are respectively negative and positive.

Scope: A is an arbitrary-pair identity; B–D are nested-pair factorization and a tested limitation; E is a fully physical auxiliary-illumination calibration. None proves or refutes the original unrestricted uniqueness question. Complete proof: `RELATIVE_PROOF_V2.md`, including full physical foundations. No independent verifier or formalization is claimed.

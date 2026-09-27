# B2 V2: exact static return of the plane-annihilator boundary system

Status: AUTHOR_RESEARCH; no independent verifier call by this child. RH_MODE=RETHLAS_ONLY. The original inverse problem is UNRESOLVED.

Fix exactly the original k>0 and d in S², and p(x)=exp(ik d·x), with coefficient one. Let D be any nonempty admissible obstacle: a bounded open subset of R³ with complete one-sided C∞ boundary Γ and connected exterior G. Write D_1,...,D_m for its connected material components. No connected-boundary, convexity, analyticity, symmetry, diameter or spectral assumption is imposed.

Let ν point from D into G, H=div_Γν (so H=2/a on a sphere of radius a), and T be the outgoing exterior scalar Dirichlet-to-Neumann map, with derivative in direction ν. T acts componentwise on vector boundary data. For smooth complex q on Γ, define

    B_d q = T(νq) − ∇_Γq + Hνq + ik d q.

For λ=(λ_1,...,λ_m) in C^m, let w_λ be the unique outgoing scalar Helmholtz field in G with complete trace

    w_λ = λ_j p  on every part of ∂D_j.

Define q_λ=(∂_ν−ik ν·d)w_λ. Then:

1. The map λ↦q_λ is a complex-linear isomorphism from C^m onto ker B_d in C∞(Γ). In particular dim_C ker B_d=m. Its associated outgoing vector field is exactly F=(∇−ikd)w_λ, and F|Γ=νq_λ.
2. The physical original unit-plane solution U=p+u^s is selected by precisely λ=(-1,...,-1); then q_λ=∂_νU. Thus B_dq=0 is not by itself the entire physical zero-wall condition. For m=1 it determines a line of normal loads, whose original normalization still has to be fixed.
3. If w_λ(rθ)=e^{ikr}A_λ(θ)/r+O(r^-2), then every λ satisfies

       ∫_Γ ν |q_λ|² dS = 2k² ∫_{S²}(θ−d)|A_λ(θ)|² dS.

   For λ≠0 its d component is strictly negative. Consequently this whole-wall sign identity cannot recover the missing equality of component levels: it already holds for unequal λ_j.
4. Let D^(1),D^(2) be two original admissible obstacles, G_j their actual exteriors, and E the unbounded component of G_1∩G_2. Equality of their outgoing plane-annihilator vector fields on E is equivalent to equality of their original scattered fields on E. For the remainder of this item, ASSUME these equivalent matching exterior conditions (in particular, they hold if the original full complex far fields agree). Under this matching hypothesis and the physical normalization, the global zero extensions V_j=1_{G_j}U_j/p are well-defined locally Lipschitz functions, equal on E and zero in their own solids. Their difference Z=V_1−V_2 is compactly supported because it vanishes on E, which contains the exterior of an enclosing ball. The common asymptotic V_j=1+O(1/r) by itself does not imply compact support. Under the stated matching hypothesis, Z obeys

       ∇Z = 1_{G_1}p^-1(∇−ikd)U_1 − 1_{G_2}p^-1(∇−ikd)U_2,
       (Δ+k²)(pZ) = q_1 δ_{Γ_1} − q_2 δ_{Γ_2}.

   These formulas retain both hidden-fluid fields, all original wall loads, and all bounded components of G_1∩G_2. No field is continued physically through another solid.

These are an exact characterization and a hostile return of a candidate global plane-specific method. They neither determine D from one far field nor construct an admissible distinct same-data pair. The first unproved physical arrow remains: the same outgoing scalar germ, with actual level −p on both complete walls and all hidden-fluid continuations, forces the two solids to agree.

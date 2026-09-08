# C003-LAYER: physical source compatibility and an exact sign obstruction

Fix any real k>0 and any d in S², and put p(x)=exp(ik x·d). Use the outgoing fundamental solution Φ_k(x,y)=exp(ik|x-y|)/(4π|x-y|), so an outgoing wave is e^{ikr}F(θ)/r+O(r^{-2}). For a finite union Σ of disjoint smooth closed surfaces and a smooth complex density σ, define

S_Σσ(x)=∫_Σ Φ_k(x,y)σ(y)ds_y,
F_Σσ(θ)=(4π)^{-1}∫_Σ exp(-ikθ·y)σ(y)ds_y,
Q_Σ(σ)=∫_Σ (S_Σσ) overline(σ)ds.

The layer has its common continuous trace in Q. The following assertions hold.

1. For every admissible obstacle D in the original problem, its physical zero extension W_D (equal to U_D outside D and zero in D) satisfies W_D=p+S_{∂D}ρ_D in all of R³, where ρ_D=-∂_ν U_D and ν points from D into its exterior. Conversely, a smooth density ρ on ∂D satisfies this physical zero-extension identity if and only if p+S_{∂D}ρ=0 throughout D. The boundary equation alone need not impose interior cancellation at an interior Dirichlet eigenfrequency.

2. Im Q_Σ(σ)=k||F_Σσ||²_{L²(S²)}. Nevertheless, on the single fixed surface system Σ=∂B_a∪∂B_b, a=3π/(4k), b=3π/(2k), the restriction of Re Q_Σ to ker F_Σ is indefinite and has an infinite-dimensional positive subspace consisting of smooth densities. A negative vector has layer potential v_0 with q(v_0)=-8πka², where q(v)=∫_{B_b}(|∇v|²-k²|v|²)dx. Positive vectors can be chosen with every angular degree ℓ≥5. All these potentials are continuous, compactly supported in closure(B_b), and solve (Δ+k²)v=0 off Σ. Thus their only Helmholtz sources are smooth surface densities, with no volume source.

3. For each of the negative radial mode and the positive zonal modes in assertion 2, the density can be split between ∂B_a and ∂B_b to give two nonzero outgoing fields w_1,w_2, solving Helmholtz in the respective complete ball exteriors, with the same nonzero far field F. There is an explicit nonzero scalar λ such that p+λw_1 and p+λw_2 have exactly the same coefficient-one incident plane wave, exactly equal complex far fields λF, and satisfy the scalar optical-theorem equality Im(λF(d))=k||λF||²/(4π). Their difference has negative, respectively positive, q. Neither field vanishes on its entire respective sphere boundary.

These are source-operator and auxiliary-field assertions. Assertion 3 is not a physical sound-soft pair. In particular, the theorem neither disproves a sign inequality restricted to actual same-data physical zero extensions nor resolves either alternative of the original uniqueness problem.

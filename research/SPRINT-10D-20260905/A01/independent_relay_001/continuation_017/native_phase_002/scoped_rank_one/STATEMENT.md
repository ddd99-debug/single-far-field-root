# SCOPED statement: rank-one physical kernel and spectral exceptions under T1 zero-band hypotheses

Fix k>0. Let g0 be a positive antipodally invariant finite atomic probability measure on S² with at least two distinct atoms, and put V(y)=∫exp(i y·ω)dg0(ω). Suppose on |y|≤7 that |V(y)−sin(|y|)/|y||<1/50, with the removable value at zero. Suppose for every θ∈S² the radial derivative ∂rV(rθ) is <−2/25 on I1=[π−1/4,π+1/4] and >2/25 on I2=[2π−1/4,2π+1/4].

Let r1(θ),r2(θ) be the unique zero radii of V(rθ) in these bands, and let D_a={0}∪{x≠0:k|x|<r_a(x/|x|)}, a=1,2. For an angular distribution g∈D'(S²), write v_g(x)=⟨g(ω),exp(ikx·ω)⟩ with linear distributional pairing. Let F_D g be the full complex far field of the physical sound-soft scattered field for this entire incidence, normalized by u^s(rθ)=exp(ikr)F_Dg(θ)/r+O(r⁻²).

Then:

1. The annulus C=D2\closure(D1) is a bounded connected smooth domain; φ(x)=−V(kx) is strictly positive on C, zero with nonzero normal derivative on ∂C, and spans the complex Dirichlet eigenspace of −Δ at k² on C. The first Dirichlet eigenvalue is k², so −Δ−k² has no negative Dirichlet eigenvalues on C and has a one-dimensional kernel.
2. On the whole angular distribution space,
   ker(F_D1−F_D2)=span_C{g0}.
   In particular its L² kernel is zero, and (F_D1−F_D2)δ_d≠0 for every d∈S².
3. Let H=−(F_D1+F_D1*)/2 on L²(S²), extended by its smooth kernel to distributions, and let B={x:|x|<1/k}. Let E be any finite-dimensional subspace contained in the span of smooth eigenfunctions of H with nonzero eigenvalues. There is no constant c>0 such that
   ⟨Hf,f⟩_{L²(S²)} ≥ c ||v_f|∂B||²_{L²(∂B)}
   for every f∈L²(S²) orthogonal to E.

This is a conditional theorem for the stated zero-band hypotheses. The exact T1 measure and obstacles supplied in the phase_002 references satisfy these hypotheses by the unchanged accepted T1 proof. The theorem neither reverifies T1's grid estimate nor proves the original arbitrary-obstacle single-plane-wave uniqueness problem.


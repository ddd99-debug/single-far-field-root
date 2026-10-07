# Finite extension span versus finite physical cardinality

CHECKPOINT

RH_MODE=RETHLAS_ONLY. This is the bounded follow-up requested while the parent coordinates verification. Only this new artifact and native memory records are produced in this follow-up. Frozen candidate_v1 and all verifier inputs remain unchanged. No new verifier call is made.

## Exact question

Fix the original coefficient-one plane p(x)=exp(ikx·d), k>0 and d∈S². Let F be a family of admissible smooth bounded sound-soft obstacles, with connected individual exteriors and one common full complex far field. Let W_D be the physical total field extended by zero to closure(D). Suppose

    dim_C span{W_D:D∈F}=n<∞.

Does it follow that F is finite without assuming connected pairwise common exteriors? The arguments below do not settle that implication in the unrestricted smooth class. They do give two exact counting consequences with explicit additional hypotheses, and identify what the interface/algebraic shortcut still lacks.

## 1. Physical support rigidity, with proof

Choose n family members whose zero extensions W₁,…,W_n form a basis, and put S=∂D₁∪…∪∂D_n. Then ∂D⊂S for every D∈F.

Indeed, if x∈∂D\S, choose a small ball avoiding S. Each basis extension is either identically zero there or a real-analytic Helmholtz solution there. Thus their linear combination W_D is analytic on the whole ball. It vanishes on the nonempty obstacle-side open set, so analyticity makes it zero also on the exterior-side open set. Unique continuation in connected G_D then contradicts the coefficient-one plane-wave behavior at infinity. Therefore such x does not exist.

This is an actual use of the physical PDE and connected individual exteriors. It is stronger than a statement about the support of arbitrary finite-dimensional continuous function spaces.

## 2. Finite counting when the basis arrangement has finitely many cells

Assume additionally that R³\S has M connected components. Then

    |F|≤2^{M-1}.

Every connected component of R³\S avoids ∂D and is therefore entirely inside D or entirely outside closure(D). The unique unbounded component must be outside because D is bounded. Thus there are at most 2^{M-1} assignments.

The assignment determines the domain. If two candidates agree on R³\S, they have the same closure: S has empty interior, so the complement of S is dense in every nonempty open subset of either domain. Smooth one-sided domains are regular open, D=int(closure(D)); equality of closures therefore gives equality of domains. This proves the count.

The finite-cell condition is not automatic for finitely many compact smooth basis surfaces. For exact geometric diagnosis, take Γ₀=S² and choose pairwise disjoint coordinate disks on a small spherical patch, with coordinate centers (2^{-j},0) tending to an interior point and coordinate radii r_j=2^{-j²-10}. On disk j put a positive smooth bump h_j with support closure of that disk and amplitude exp(-1/r_j²), using disks which shrink sufficiently rapidly. The sum h=∑h_j is smooth and flat at the accumulation point. The radial graph Γ₁={(1+h(θ))θ:θ∈S²} is another smooth embedded sphere. For each bump, the lens

    {rθ: θ in that bump's open support, 1<r<1+h(θ)}

is a distinct component of R³\(Γ₀∪Γ₁). Consequently this complement has infinitely many cells. Both enclosed obstacles are smooth and star-shaped, with connected exteriors. No equality of their scattering data is asserted; indeed the previously inspected contact-rigidity theorem forbids such a nested touch-and-depart equal-data example. The construction refutes only the purely geometric inference that a finite smooth arrangement necessarily has finitely many cells.

## 3. A second exact count when open boundary patches are not shared

Suppose a subfamily F'⊂F has the property that no two distinct members share a nonempty relatively open boundary patch. Then its zero extensions are linearly independent over C. Therefore |F'|≤n.

To prove this, consider a finite linear relation ∑c_i W_i=0. Distributionally,

    (Δ+k²)W_i=(∂_{ν_i}U_i) δ_{∂D_i},

where ν_i points into the exterior. The sign follows from integration by parts: the zero trace removes the derivative-of-test boundary term, and the integration domain's inner normal is -ν_i.

For any selected i with nonempty obstacle, each closed set ∂D_i∩∂D_j has empty relative interior in ∂D_i. A finite union of these sets cannot cover a boundary patch, so there is a nonempty relatively open patch of ∂D_i avoiding every other boundary. The normal derivative ∂ν_i U_i cannot vanish identically on that patch: zero Dirichlet and Neumann data permit extension by zero across it, the extension solves Helmholtz distributionally, and analytic continuation would make the physical field zero. Thus the source density is nonzero somewhere on the exclusive patch. Restricting the source relation to that patch forces c_i=0. Repeating for every nonempty obstacle eliminates those coefficients. If the empty obstacle is present, its extension is p, and the remaining relation c p=0 also forces its coefficient zero. This proves independence. The finite-subfamily argument gives the bound for arbitrary F'.

Consequently an infinite physical family in a finite extension span would necessarily involve repeated open boundary patches. This is a rigorous obstruction, but not yet a finite count for families with many shared patches and hidden intersections.

## 4. Finite quadratic equations: necessary but not a physical parameter space

Write a prospective extension as W(a)=∑a_l W_l and its source as T(a)=(Δ+k²)W(a)=∑a_l T_l, where T_l=(∂ν_l U_l)δ_{∂D_l}. Since every basis extension equals the common nonzero exterior field near infinity, physical normalization requires ∑a_l=1.

Every genuine physical extension also satisfies the measure identity

    W(a) T(a)=0.                                             (1)

This product is well-defined: T(a) is a finite sum of smooth surface measures and W(a) is continuous. Every physical source lies on a boundary where the field is zero. The measures W_l T_m span a complex vector space of dimension at most n². Expressing (1) in a basis of that finite-dimensional space gives finitely many quadratic polynomial equations in the coefficients a_l. Thus no infinite-generation problem is involved.

However, these equations do not impose the physical exterior equation away from the boundary of the actual open zero set. They allow derivative jumps on a zero surface lying inside the connected nonzero exterior. The following exact auxiliary line exhibits this defect.

Replace incidence only for this test by the entire standing field F(x)=j₀(k|x|)=sin(k|x|)/(k|x|). Let a=π/k and b=2π/k. The balls B_a and B_b are sound-soft for this same changed incident field with zero scattered field. Their zero extensions are

    W_a=F 1_{r>a},     W_b=F 1_{r>b}.

For every t∈C put W_t=(1-t)W_a+tW_b. Its source is supported on the two spheres, and W_t is zero on both spheres. Hence W_t(Δ+k²)W_t=0 for every t. The whole affine line passes the finite quadratic equations and the common-exterior normalization.

Only t=0 and t=1 give the physical zero extensions of these ball choices. If t≠1, W_t=(1-t)F is nonzero in the shell a<r<b, so the interior of its zero set is B_a. If also t≠0, its normal derivative has a nonzero jump tF'(b) at r=b. Because the consecutive zero of j₀ is simple, F'(b)≠0. That sphere lies inside the connected exterior of B_a, and the interface source violates the Helmholtz equation there. At t=1 the shell is zero and the sphere b becomes the actual obstacle boundary; the source on a disappears. Thus an algebraic coefficient path cannot be converted into a physical obstacle path without an additional argument.

This example has changed incidence and is not an original-target counterexample. It is an exact test of the proposed algebraic-to-physical inference. In particular, local normal-graph path rigidity cannot be applied to the spurious intermediate points of this algebraic line.

## 5. Exact infinite-family test for unqualified finite-span counting

Here is a countably infinite two-dimensional-span construction which keeps the original plane outside a ball, smooth bounded obstacles, connected exteriors, outgoing behavior at infinity, homogeneous boundary values, and local phase independence. It fails the full exterior Helmholtz equation explicitly. This demonstrates exactly why a proof must continue to use that PDE rather than only finite span and the other listed properties.

Use orthonormal coordinates with x₁=x·d. Define

    H(s)=exp(-1/s²) for s>0, and H(s)=0 for s≤0,
    c_j=2^{-j},  r_j=2^{-j²-10},
    x_j=(c_j,0,0),  t_j=H(c_j),  D_j=B_{r_j}(x_j).

Choose a smooth radial cutoff χ with χ=1 for radius≤1, χ=0 for radius≥2, and 0<χ<1 strictly in the intervening annulus. Put χ_j(x)=χ(|x-x_j|/r_j). Its supports are pairwise disjoint and lie in B₁. Set

    h(x)=H(x₁)+∑_{j≥1}χ_j(x)[H(c_j)-H(x₁)].                  (2)

The sum is locally finite away from 0 and is C∞ across 0. For every derivative order m, derivatives of the j-th correction are bounded by a fixed polynomial in 2^j and r_j^{-1}, multiplied by exp(-c·4^j) for some c>0. Since r_j^{-1}=2^{j²+10}, these bounds tend to zero faster than any power of c_j. All correction derivatives are consequently flat at the accumulation point, proving the claimed smoothness.

On D_j the function h is the constant t_j. The interior of {h=t_j} is exactly D_j. Within the j-th transition annulus,

    h-t_j=(1-χ_j)[H(x₁)-t_j],

so outside D_j this equality can hold only on the plane x₁=c_j. Other bump supports lie in disjoint x₁ intervals; h there is between values of H in that other interval and cannot equal t_j. Outside all bumps the assertion follows from strict increase of H on s>0 and t_j>0.

Choose a radial C∞ cutoff η which is one on B₁, zero outside B₂, and strictly decreasing with radius between 1 and 2. Define the real functions

    f₀=1-η+ηh,    g₀=η,

and the complex fields

    Z_j(x)=p(x)[f₀(x)-t_j g₀(x)].                            (3)

They lie in the fixed two-dimensional complex span of pf₀ and pg₀, and are distinct because the t_j are distinct. They equal p outside B₂. The interior of their zero set is exactly D_j. In B₁ this follows from (2); on 1<|x|<2, where the bumps are absent, an open zero set is impossible: for x₁>0 vary x₁ along a sphere and use H'>0, and for x₁≤0 use strict radial variation of η. Thus there are no additional open zero regions.

Each D_j is a smooth ball with connected exterior. The restriction Z_j|_{G_j} is smooth up to ∂D_j and zero there. Its scattered part Z_j-p is smooth and compactly supported, hence outgoing and has zero far field. Each real/imaginary pair is locally independent on every nonempty open exterior subset: the amplitude in (3) is real and has no open zero region there, and the phase exp(ikx·d) cannot satisfy a fixed real linear relation on an open set.

The exact failure is the PDE, not a numerical residual. At x=(1/4,1/2,0), the point is in B₁, outside every bump support and every D_j. There the amplitude is H(x₁)-t_j and

    (Δ+k²)Z_j=p(x)[H''(x₁)+2ikH'(x₁)]≠0,

because H'(1/4)>0. Also all boundary jets vanish at ∂D_j, which would contradict boundary unique continuation for a true exterior Helmholtz solution. This construction therefore refutes only the unqualified finite-span inference; it does not satisfy the original physical scattering assumptions and is not alternative B.

## Conclusion, first open arrow, and reproducibility

The current physical conclusion is support rigidity plus the two proved conditional counts: finite basis-arrangement cells give at most 2^{M-1} obstacles, and absence of pairwise shared open boundary patches gives at most n obstacles. Neither condition was silently added to the original target.

Exactly one first open arrow remains in this follow-up:

**Finite-dimensional span of genuine physical zero extensions ⇒ only finitely many genuine physical members, despite possible infinitely many hidden arrangement cells and shared smooth boundary patches.**

This arrow is not proved or refuted for the original physical problem. The finite quadratic system has spurious continuous families, and the exact infinite-span-count test shows why omitting the full PDE would be invalid. No physical counterexample is claimed.

A fresh native arXiv theorem search was made for the full finite-span/support/finite-cell implication. It returned unrelated Runge and definable-stratification results, including arXiv:2310.18060 Corollary 2.6, arXiv:2301.04264 Theorem 2.13, and arXiv:1109.5079 Lemma 5.1. No theorem from those papers is imported, so no downloaded-paper dependency is introduced. All calculations and constructions in this document are exact and can be checked from the displayed formulas; no numerical result or verifier pass is asserted.

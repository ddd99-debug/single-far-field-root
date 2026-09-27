# Complete author proof V2 of the static-return statement

All notation and assumptions are in STATEMENT_V2.md. Dot and cross products are extended complex-linearly. The sign convention is (Δ+k²)Φ_k=−δ_0 for Φ_k(x)=exp(ik|x|)/(4π|x|). The entire operator P=∇−ikd annihilates exactly the specified plane p up to a constant factor. The correct identity is curl(Pu)=+ik d×Pu for Helmholtz u; the minus sign in the exploratory initial note was an algebraic error and is not used here.

## 1. Exact analytic dependencies and their scope

The only imported scattering result needed is smooth exterior Dirichlet solvability and its usual representation: for real k>0, a bounded C² obstacle with connected exterior, including a finite disjoint union of smooth material components, and continuous complete Dirichlet trace f, there exists a unique outgoing solution w of (Δ+k²)w=0 in the exterior with w=f on the complete boundary. With smooth boundary and trace it is smooth up to the boundary from the exterior. It has outgoing far-field asymptotics, and an outgoing field with zero far field vanishes on the connected exterior.

Primary source: David Colton and Rainer Kress, *Inverse Scattering*, Göttingen preprint 2009-16, paper_id=colton-kress-2009-16, arXiv_id=not applicable, Theorems 2.1, 2.4, 2.5 and Lemma 2.2. Local files: sources/colton-kress-2009.pdf and .txt. The source's initial geometry paragraph explicitly permits a finite number of obstacles after stating the connected-boundary setup. I read that paragraph and the complete proof of Theorem 2.5, including its combined-potential equation and interior impedance uniqueness argument. The proof integrates over the whole material set and therefore works componentwise without assuming the union connected. Smoothness is the ordinary elliptic boundary bootstrap for a smooth Dirichlet trace; alternatively the smooth-boundary combined-layer equation bootstraps its density and then its one-sided traces. No interior nonresonance is assumed: the combined single/double layer avoids it.

For clarity, the theorem's carrying uniqueness argument is elementary here because our data are smooth. Green's identity on an exterior truncated by a large sphere gives zero outgoing far-field norm for zero Dirichlet data; the outgoing spherical-harmonic expansion then vanishes, followed by continuation in the connected exterior. Existence uses w=(D−iS)φ and (I+K−iS)φ=2f. Compactness on the smooth compact boundary makes this Fredholm. A null density gives zero exterior field; its interior traces satisfy −w_−=φ and −∂_νw_−=iφ. The imaginary part of the interior Green identity gives ∫Γ|φ|²=0. This includes every material component and proves injectivity, hence surjectivity. Local smoothness follows by the smooth elliptic boundary estimates. The source does not supply any single-incidence inverse uniqueness theorem here, and none is imported.

Two elementary distribution facts used below are proved as needed: the global primitive of a curl-free locally bounded vector field on R³, and the whole-space uniqueness of an entire outgoing Helmholtz field. There is no assumption that the physical exterior is simply connected.

## 2. Boundary differential identities

Let F be a smooth vector field up to Γ from G, with F|Γ=νq. Extend ν locally as the gradient of signed distance, so ∂_νν=0 and curl ν=0. Direct differentiation in a local orthonormal tangential frame gives

    div F|Γ = ν·∂_νF + Hq,
    curl F|Γ = ν×(∂_νF−∇_Γq).                         (2.1)

One way to check the curl identity without dropping curvature terms is to write F=q_ext ν+E, where q_ext is constant in the normal direction and E has zero complete trace. Then curl(q_extν)=∇_Γq×ν, and curl E|Γ=ν×∂_νE. Their sum is (2.1).

If u solves Helmholtz and u/p is constant on every connected boundary piece under consideration, put v=u/p and F=Pu=p∇v. Its boundary trace is purely normal, F=νq, q=p∂_νv. The equation for v is

    Δv+2ik d·∇v=0.

Since ∇_Γv=0, the one-sided boundary equation gives ∂²_νv=−H∂_νv−2ik(d·ν)∂_νv. Tangentially differentiating q=p∂_νv and using ∇_Γp=ikp d_T now gives

    ∂_νF = ∇_Γq−Hνq−ikdq.                           (2.2)

Every constant coefficient derivative of an outgoing Helmholtz field is outgoing. For example differentiate its Green representation over a fixed enclosing sphere: every derivative of the outgoing kernel has the same radiation condition. Hence if w is outgoing, Pw is outgoing. Equation (2.2), uniqueness of the exterior scalar Dirichlet problem for each vector component, and F|Γ=νq imply B_dq=0. This proves that every λ in the statement maps into ker B_d.

## 3. Returning an arbitrary kernel element to a scalar outgoing field

Take q∈ker B_d and let F be the outgoing vector Helmholtz solution with complete trace νq. By the definition of T and B_d,

    ∂_νF=∇_Γq−Hνq−ikdq.                             (3.1)

Define the vector R=curl F−ikd×F and scalar s=div F+ikd·F. They solve scalar Helmholtz componentwise and are outgoing, because F is. Formulas (2.1) and (3.1) give R|Γ=0 and s|Γ=0. Exterior uniqueness on the actual connected G therefore yields

    curl F=ikd×F,        div F=−ikd·F  in G.         (3.2)

This step uses the entire physical wall, not an exposed patch.

Set α=p^-1F in G and α=0 in D, considered as a locally bounded distributional vector field on all R³. In G,

    curl(p^-1F)=p^-1(curl F−ikd×F)=0.

The distributional boundary term in curl α is ν×p^-1F δΓ=0 because F is normal. Thus curl α=0 on R³. This is the point at which the solid is filled with the explicitly declared zero vector extension, not with a physical Helmholtz continuation.

Here is a primitive argument that does not presume any topology of G. Mollify α on R³ to α_ε. It remains curl-free. The smooth radial homotopy

    v_ε(x)=∫_0^1 α_ε(tx)·x dt

has gradient α_ε, as differentiation and curl α_ε=0 show. Subtract the average over a fixed unit ball. On each larger ball, the gradients are uniformly bounded and the normalized functions obey Poincaré bounds; a diagonal local Sobolev compactness argument gives a distribution v with ∇v=α. Since α is locally bounded, v has a locally Lipschitz representative. On each material component D_j it is a constant b_j, and on G it is smooth. The one-sided smoothness of α implies one-sided smoothness of v at Γ, and its trace from G equals b_j by continuity.

Put u=pv on R³. In G, Pu=F and

    (Δ+k²)u=div F+ikd·F=0.

In each D_j, u=b_jp and also solves Helmholtz. Its trace is continuous, and its normal derivative jump (exterior minus material) equals

    ∂_νu|G−ik(d·ν)b_jp = ν·Pu=q.

An integration by parts against any compactly supported smooth test function therefore gives the exact distribution identity

    (Δ+k²)u=qδΓ.                                    (3.3)

In particular no double-layer term occurs, and the complete normal source q is retained.

Let w=−Φ_k*(qδΓ). It is outgoing and (Δ+k²)w=qδΓ. Thus h=u−w solves homogeneous Helmholtz on all R³ distributionally. Interior elliptic regularity makes h smooth and analytic. This regularity can also be reduced to the harmonic Weyl lemma by the lift h(x)exp(kt) in R⁴. The vector Ph is entire homogeneous Helmholtz and, outside a large ball,

    Ph=F−Pw,

which is outgoing. Each component of an entire outgoing Helmholtz field vanishes: Green's identity on balls gives zero imaginary flux, the outgoing asymptotics give k times its far-field squared norm, the outgoing spherical expansion then vanishes outside a ball, and analytic continuation gives vanishing everywhere. Hence Ph=0, so ∇(h/p)=0 on R³ and h=Cp for one scalar C.

We have proved the exact global return

    u=Cp+w,        w|∂D_j=(b_j−C)p.                 (3.4)

Write λ_j=b_j−C. The outgoing Dirichlet uniqueness identifies w=w_λ and F=Pw_λ. Consequently q=q_λ. The arbitrary additive constant in v changes both b_j and C by the same amount and leaves λ unchanged. It is a gauge choice, not an extra physical incoming coefficient.

## 4. Isomorphism and the physical normalization

Surjectivity was proved in Section 3. For injectivity, suppose q_λ=0. Its outgoing vector F=Pw_λ has zero Dirichlet trace and hence is zero in G. Therefore w_λ=cp in connected G. An outgoing field is O(1/r), whereas |p|=1, so c=0. On ∂D_j, λ_jp=0 and p never vanishes, giving every λ_j=0. Linearity is immediate from the linear exterior problem.

There are finitely many material components: a compact smooth boundary has a finite cover by connected graph neighborhoods and therefore finitely many boundary components, and each bounded material component meets that boundary. Thus the kernel dimension is exactly m.

For the original physical w=u^s, its trace is −p on every component. Hence its λ-vector is exactly (−1,...,−1). On Γ,

    q_λ=∂_νu^s−ik(d·ν)u^s=∂_νu^s+ik(d·ν)p=∂_νU.

Conversely choosing that complete λ-vector gives the original unit-plane solution by exterior uniqueness. Nothing permits replacing it by unequal levels, a global standing wave, or an arbitrary Herglotz illumination.

## 5. Complete-wall pressure identity, including unequal levels

Fix a real constant vector a, write ν_a=a·ν, a_d=a·d, and a_T=a−ν_aν. Let V_a=a·Pw. It is outgoing, with trace ν_aq and normal derivative

    ∂_νV_a=a_T·∇_Γq−Hν_aq−ik a_dq.

On ∂D_j, w=λ_jp and ∂_νw=q+ik(d·ν)λ_jp. Applying the conjugated Green identity to the two outgoing fields w,V_a on the exterior gives

    ∫Γ (bar(w)∂_νV_a−V_a∂_νbar(w))
       =2ik∫S² bar(A_λ) V_a^∞,
    V_a^∞(θ)=ik[a·(θ−d)]A_λ(θ).                    (5.1)

The boundary integrand is −ν_a|q|² plus

    bar(λ_j)bar(p)[a_T·∇_Γq−Hν_aq−ik(a_d−ν_a d·ν)q].

Its latter integral vanishes on each complete ∂D_j by surface integration by parts, because div_Γ a_T=−Hν_a and ∇_Γbar(p)=−ikbar(p)d_T. Every boundary piece is included; the λ_j is constant on that material component. Therefore (5.1) becomes

    −∫Γ ν_a|q|²=−2k²∫S² [a·(θ−d)]|A_λ|²,

which proves the vector identity. If λ≠0 then w≠0, so its continuous analytic far field is not identically zero. Since 1−θ·d>0 except at θ=d,

    d·∫Γν|q|²=−2k²∫S²(1−θ·d)|A_λ|²<0.

This demonstrates, by a complete proof, that the sign mechanism is blind to the equal-level physical selection: unequal λ_j obey the same sign law.

## 6. Pair consequence and the hidden regions

Let D^(1),D^(2) be two original admissible obstacles, G_j their actual exteriors, E the unbounded component of G_1∩G_2, U_j=p+u_j^s, q_j=∂_νj U_j and F_j=PU_j=Pu_j^s. If the original far fields agree, Rellich and continuation give u_1^s=u_2^s and F_1=F_2 in E. Conversely, if F_1=F_2 in E then P(u_1^s−u_2^s)=0 there. Hence u_1^s−u_2^s=cp on connected E. It is outgoing and O(1/r) near infinity, forcing c=0. Thus this transformed equality is equivalent to the original exterior equality; it has not created a stronger measurement.

From this point through the pair conclusions below, ASSUME the equivalent matching exterior conditions just proved: u_1^s=u_2^s on E, or equivalently F_1=F_2 on E. Equality of the original full complex far fields is a sufficient hypothesis by the first direction above. No matching conclusion is asserted for an arbitrary unmatched pair.

Define V_j as in STATEMENT_V2.md, with U_j extended by zero only into its own solid. The zero Dirichlet trace gives V_j∈W^{1,∞}_loc and its distributional gradient contains no surface delta. In G_j, ∇V_j=p^-1F_j; in D^(j), V_j=0 and ∇V_j=0. The physical incoming coefficient fixes V_j=1+O(1/r) at infinity. That shared asymptotic alone implies only Z=O(1/r), not compact support.

Compact support follows instead from the exact matching hypothesis: U_1=U_2 on E, so V_1=V_2 there and Z=0 on E. Choose R so that both obstacle closures lie in B_R. The connected set R³\overline(B_R) lies in the unbounded component E. Consequently Z vanishes outside B_R, and supp Z is contained in the compact closure of B_R. Direct subtraction of the global gradient and complete source identities gives the two displayed identities in STATEMENT_V2.md. Those distribution identities are algebraically valid even for unmatched pairs; it is the additional matching hypothesis that supplies Z=0 on E and compact support here.

Their values on all relevant regions must be kept:

* On E, Z=0.
* On D^(1)∩D^(2), Z=0.
* On D^(1)\overline(D^(2)), Z=−U_2/p, using only the second actual fluid field.
* On D^(2)\overline(D^(1)), Z=U_1/p, using only the first actual fluid field.
* On each bounded common-fluid component H of G_1∩G_2, Z=(U_1−U_2)/p. Equality in E supplies no automatic equality in H.

Up to boundary sets these exhaust space. In particular the compact source is q_1δΓ1−q_2δΓ2, with all original walls and orientations retained. It is not silently replaced by a homogeneous zero-boundary cavity mode. There is no physical evaluation of U_j inside D^(j).

The scalar constant C in Section 3 is fixed to 1 when one chooses the original zero solid extension: all b_j=0, λ_j=−1, and u=U_ext. There is no physically adjustable C left. What remains unknown is whether this same fixed scalar outgoing germ can have two distinct admissible complete zero walls with their true hidden-fluid continuations. The classification and flux identity do not prove otherwise.

## 7. Scope and first unsupported line

The proof establishes a complete static-return classification on each fixed actual geometry and a precise equivalence for a hypothetical original pair. It exposes exactly why a homogeneous vector boundary equation and its strictly negative pressure moment do not supply uniqueness. The next line, “the compact source/gradient identities force Z=0 and the original walls agree,” has no proof here. A compactly supported nonradiating source need not vanish; retaining its wall terms is essential. Neither the dimension count nor a pass on this scoped theorem would close the original problem.

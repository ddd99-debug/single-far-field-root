# C002 — complete own-fluid pockets are observable from exposed normals

AUTHOR_RESEARCH. This is a global analytic consequence for the SAME hypothetical actual original-p pair. It is not a construction, a uniqueness proof, independent acceptance, or a finite angular approximation. It tests the claim that hidden comparison-cell loads may be freely assigned. It does not use connectedness of the entire original boundary; that missing use is reported explicitly.

## 1. Exact statement

Assume the full T030 original hypotheses and full far-field equality. E is the unbounded common-fluid component and K=R^3\E is the compact filled union. For j=1,2 put

    Q_j=int(K)\closure(D_j).

These are genuine subsets of G_j. They combine discrepancy material of the opponent with all hidden common fluid, joined through the opponent's walls when those walls lie in G_j. No U_j is evaluated in D_j. If Q_j is empty the assertions concerning it are omitted. Set

    E_j={phi in H^1_0(Q_j;C): (Delta+k^2)phi=0 weakly}.

Then:

1. The actual U_j|Q_j belongs to the COMPLETE finite-dimensional eigenspace E_j and is nonzero on every nonempty connected component of Q_j. In particular Q_j has finitely many components, without a transversality or finite-intersection assumption.
2. Every component Q_{j,alpha} has a nonempty relatively open smooth port P_{j,alpha} in Gamma_l\closure(D_j), l=3-j, on its boundary, with E on the other side. Ports can be chosen relatively compact in such smooth patches. Their normal from Q_j into E is nu_l.
3. The observation map

       O_j:E_j -> direct_sum_alpha L^2(P_{j,alpha}),
       O_j phi=(partial_nu_l phi|P_{j,alpha})_alpha

   is bounded and injective. It has a bounded inverse on its finite-dimensional image. No dimension, simple eigenvalue or uniform constant is postulated.
4. The actual observed vector is exactly (q_l[p]|P_{j,alpha})_alpha, with the SAME coefficient-one p. Thus U_j on ALL Q_j, all hidden-fluid restrictions, and all traces of V on original walls are uniquely determined by these exposed actual normals and the fixed geometry. Explicit reconstruction and bounds are given below.

## 2. Dependencies and scope

The complete old G002 eigendomain proof was FULL-read at inputs/c107/corpus_text/119e8db77a33b36e2a0c502eb77cd9e3459f26a7.txt. It uses these SAME filled own-fluid domains, not arbitrary symmetric-difference cells. Sections3–4 below reconstruct its needed argument globally, including an elementary H^1_0 approximation. The additional observation organization uses only compact embedding for H^1_0 on a bounded open set, smooth local boundary regularity at an exposed port, and Helmholtz unique continuation in a connected true domain. No old verdict is a premise. The first two analytic facts can be obtained respectively by zero extension into a containing ball and the usual flattened smooth-boundary local elliptic estimate. No global Lipschitz regularity of Q_j is needed.

The conclusion is exact finite dimension of the WHOLE k^2 eigenspace, not a truncation of the incoming plane or scattering spectrum. It has no uniformity as the geometry varies. Boundary-connectedness, SC, general position, minimum q, small size and perturbation are not assumed or inferred.

## 3. Complete eigendomain membership, including rough artificial boundaries

K is compact because E contains an exterior ball. Its boundary is contained in Gamma_1 union Gamma_2: a boundary point away from both would have a connected small ball wholly in common fluid, which lies in a single component, contradicting the boundary status. For the same local-ball reason, the boundary of a component of the open Q_j is contained in partial Q_j, hence in partial K union Gamma_j.

U_j is continuous up to its own smooth boundary and vanishes there. On partial K\Gamma_j it is a genuine smooth field in G_j; approaching from E, equality with U_l and the zero trace on Gamma_l give U_j=0. Thus U_j vanishes continuously on the entire partial Q_j. No value on a solid is used.

The ordinary zero extension W_j across its own smooth zero wall is Lipschitz on a fixed ball containing K: local C^1 boundary regularity and zero trace give this in smooth wall charts, and finitely many charts suffice. Its restriction to closure Q_j is therefore Lipschitz, with some finite L depending on the actual field and geometry. Let Z_j=U_j on Q_j and zero elsewhere. For x in Q_j and y outside, a nearest boundary point z gives |Z_j(x)|<=L dist(x,Q_j^c)<=L|x-y|. For two points in Q_j use the Lipschitz W_j bound; for two outside use zero. Hence Z_j is compactly supported Lipschitz and in H^1(R^3).

For completeness, Z_j|Q_j belongs to H^1_0(Q_j) even if partial Q_j is rough. Choose a Lipschitz cutoff chi_delta equal zero when dist(x,Q_j^c)<=delta, equal one when the distance>=2delta, with |grad chi_delta|<=C/delta. The products chi_delta Z_j have compact support in Q_j. Their H^1 error is supported in the inner 2delta boundary strip; this strip decreases to the empty set within Q_j. Since |Z_j|<=2L delta there, the extra gradient term is bounded by 2CL and tends to zero in L^2 by continuity of measure. All other terms tend to zero by dominated convergence. Mollification within the positive support gap gives C_c^infinity(Q_j) approximants. The PDE in true G_j then extends from compact smooth tests to all H^1_0(Q_j) tests. Therefore U_j|Q_j is in E_j.

The same proof applies to the restriction to every connected component and its zero extension to Q_j. If the restriction vanished on any component, interior unique continuation in connected G_j would force U_j=0 throughout G_j. But along td at large t, exp(-ikt)U_j(td)=1+O(1/t). This contradiction uses the actual coefficient-one incident plane.

## 4. Finite dimension and finite number of physical pockets

For phi in E_j, the weak eigenidentity gives ||grad phi||_2^2=k^2||phi||_2^2. Zero extension embeds H^1_0(Q_j) isometrically into H^1_0(B_R) for one containing ball. Compact embedding into L^2(B_R) implies the L^2 unit sphere of E_j is compact. Thus E_j is finite-dimensional.

If Q_j had infinitely many nonempty components, their nonzero actual restrictions just constructed, normalized and extended by zero, would give infinitely many L^2-orthonormal vectors of E_j. That is impossible. In particular

    number of components of Q_j <= dim_C E_j < infinity.

This does NOT imply finitely many original-wall intersection curves or finitely many separate hidden common-fluid components. Many hidden components can be joined within one Q_j through the opponent's material, where U_j is legal. It does not authorize replacing all fine comparison cells by independent eigenmodes.

## 5. Every component has an exposed foreign port

Fix x in a component Q_{j,alpha}. Since G_j is open and connected, take a compact continuous path within G_j from x to a point of E. Its image has positive distance from closure D_j. At a first exit from Q_{j,alpha} toward E, there is z in partial K intersect G_j. More formally the first boundary point of the path's initial Q_{j,alpha} segment lies in partial Q_{j,alpha}\closure D_j, hence in partial K; if the path subsequently runs along partial K, use any neighboring local exterior point. Such z lies on Gamma_l and away from Gamma_j.

Take a sufficiently small smooth wall chart around z, disjoint from closure D_j. The G_l side is connected common fluid and meets E, so this entire side is in E. The D_l side lies in int(K) intersect G_j, hence in Q_j. It is connected and meets Q_{j,alpha}, so it belongs to that component. Thus a smaller relatively open patch of Gamma_l is the required port. Choose a nonempty relatively compact subpatch P_{j,alpha}; its outward normal from Q_j is exactly nu_l. This argument does not cross D_j and does not assume a smooth boundary for the rest of Q_j.

## 6. Injective full-eigenspace observation

Each phi in E_j solves homogeneous Helmholtz and has zero H^1 trace on the locally smooth wall at a port. Local smooth-boundary regularity yields a normal derivative smooth on a neighborhood of closure P_{j,alpha}. The local estimate, or finite-dimensionality after regularity, gives boundedness of O_j into the stated L^2 port spaces.

Suppose O_j phi=0. At every selected port, both value and normal derivative vanish. Extend phi by zero across that ONE smooth port. Integration by parts has no surface source because both Cauchy traces vanish; the extension solves homogeneous Helmholtz locally and is zero on an open E-side set. Interior unique continuation gives phi=0 in a neighborhood inside the corresponding Q_{j,alpha}, then throughout that connected component. All components have a port, so phi=0 on Q_j. This proves injectivity. This is a mathematical zero-extension proof for zero Cauchy data, not a physical continuation of U_j through material.

Choose any L^2(Q_j)-orthonormal basis phi_ja of the entire E_j, a=1,...,m_j. Define t_ja=O_j phi_ja and

    G_j[a,b]=sum_alpha integral_P(j,alpha) t_jb conjugate(t_ja).

The Hermitian Gram matrix is positive definite by injectivity, with an actual geometry-dependent smallest eigenvalue mu_j>0. For phi=sum_b c_b phi_jb,

    ||phi||^2_H1(Qj)=(1+k^2)||c||^2,
    ||O_j phi||^2=sum_alpha ||partial_nu_l phi||^2_L2(P)
                    >=mu_j ||c||^2.

Thus ||phi||_H1 <=sqrt((1+k^2)/mu_j)||O_j phi||. No computable or uniform lower bound for mu_j is claimed; it may deteriorate sharply with geometry or ports.

## 7. Actual source substitution and all hidden traces

At P_{j,alpha}, U_j is smooth across Gamma_l because the chart is entirely in G_j. On its E side U_j=U_l. Taking the SAME-oriented derivative nu_l from that side gives

    O_j(U_j|Q_j)=r_j,
    r_j=(q_l[p]|P_{j,alpha})_alpha,
    q_l[p]=partial_nu_l p-Lambda_l(p|Gamma_l).

These are actual normals of the full own-exterior problem, not adjustable port forcing. With b_j[a]=sum_alpha integral_P r_j conjugate(t_ja), the exact coefficients are c_j=G_j^{-1} b_j. The membership condition r_j in ran O_j remains required: this inverse formula is the actual coefficient vector only when ALL residual orthogonal components vanish. A least-squares projection of arbitrary r_j is not an exact physical fit.

Write Psi_j=sum c_ja phi_ja. On every hidden common-fluid H, U_j=Psi_j|H and

    V|H=Psi_1|H-Psi_2|H.

On D2 intersect G1, V=Psi_1; on D1 intersect G2, V=-Psi_2; on E and common material V=0. These statements determine all of V. The complete traces on original walls are obtained from the resulting H^1 field, without masked H^{1/2} extensions. In particular, on a Gamma1 hidden-fluid face h_1=-gamma Psi_2 and on a Gamma2 hidden-fluid face h_2=gamma Psi_1.

Using the zero extensions Z_j of Psi_j from Q_j, the actual identity is V=Z_1-Z_2 a.e. in R^3. The extensions are H^1 and the previous finite-dimensional estimates give

    ||V||_H1(R3) <= C_1 ||q_2[p]||_L2(P_1)
                         +C_2 ||q_1[p]||_L2(P_2),
    C_j=sqrt((1+k^2)/mu_j).

This is a true fixed-geometry bound; it does not compare a small far field with a strong trace norm or assume small-F stability. It is generally nonzero even under exact same data because exposed q need not vanish.

## 8. What this closes and the first still-open source arrow

The following inference is now justified: hidden/discrepancy Cauchy data of an ACTUAL same-data pair are not independent cell loads; they are determined by exposed actual normals through the complete own-fluid pocket eigenspaces. The normal observation is injective even at internal resonances, retaining every resonant direction. This sharpens an interface list into a global reconstruction and an actual finite-dimensional estimate.

It does not prove V=0, force matching walls, or give a new source-specific exclusion. The first unproved arrow is: for any different CB pair, show that its SAME actual plane normal vectors cannot satisfy the two complete port-range conditions together with the remaining full matching relations. Boundary-connectedness alone has not been used to prove this incompatibility. Nor is the Gram inverse a geometric control or a construction.

Nearest-prior assessment: eigendomain membership is OLD G002; port Cauchy injectivity and finite-dimensional norm equivalence are standard tools. Their present all-hidden reconstruction is an author synthesis. No world/library novelty or coverage increment is claimed. M should evaluate usefulness separately from correctness; no standard lemma is proposed merely to fill a review cycle.

Reproduction: form Q_j from the ACTUAL filled union, establish zero traces as in section3, choose one legal port per connected component using section5, keep the ENTIRE E_j, check the normal sign nu_l, and verify the Gram identity and actual source substitution. No numerical computation, source loading, model/helper call or verifier was used.

# Complete proof of the scoped exposed-wall theorem E

This is the lead's independent reconstruction of USER_TASK §3, using the complete local boundary lemma from the exact C096 repaired proof (SHA256 b79891465333682491bf56095e0af4477662ca0910bdcb6339e94e0da28fb319). No correctness label is a premise. The previous nonnegative graph argument is extended here only after proving accessibility for both signs. Independent review and exact service verification are still pending at this draft freeze.

## 1. Actual fields and all-mode exterior equality

Smooth homogeneous Dirichlet walls give U_j C∞ up to each compact boundary chart from its own fluid side. One may flatten a smooth wall, use tangential difference quotients in the local energy equation, and bootstrap Sobolev regularity; the equation then determines successive normal derivatives. The bounded-domain local argument does not need a global interior Dirichlet inverse. All estimates below are for a fixed pair and compact charts, not uniform across a degenerating family.

For completeness, equal far fields give U_1=U_2 on G_∞ and nowhere else is equality presumed. Outside a containing sphere the outgoing difference w=s_1−s_2 has each spherical harmonic coefficient c_lm h_l^(1)(kr). The radial ODE is a''+2a'/r+[k²−l(l+1)/r²]a=0; outgoingness removes h_l^(2). The far-field coefficient in the stipulated normalization is 4π(−i)^(l+1)c_lm/k. Equal full complex far fields therefore annihilate every c_lm, for every l,m. Completeness gives w=0 outside the sphere. Constant-coefficient interior analyticity propagates equality along the connected G_∞. No bounded common-fluid component is thereby identified.

## 2. A signed flat-contact lemma

Let h be a real C∞ function on a coordinate disk V⊂R² and g a complex C∞ function. In a compact smaller region suppose |g|≤C|h| wherever h≠0. Put F=closure_V(int_V{h=0}). Suppose F has an interior-to-V boundary point and both F and its complement occur near that point. Then there is a point z∈F in this region at which every derivative of g vanishes.

To prove this, first choose a compact coordinate ball around the boundary point. Choose y_0 outside F so close to that point that r=dist(y_0,F)>0 is attained at z∈F and the closed ball of radius r lies in that coordinate ball. This is legitimate even though F is only relatively closed in V: the distance is less than the distance to the chosen coordinate-ball boundary. The open tangent ball B(y_0,r) is disjoint from F. The set {h≠0} is dense in it, for an open subset on which h=0 would be contained in int{h=0}⊂F. By continuity |g|≤C|h| throughout that ball.

Every derivative of h vanishes at z, as points of int{h=0} approach z. For each integer N≥0 Taylor's theorem gives |h(y)|≤C_N|y−z|^N near z. For any vector v with (y_0−z)·v>0 the ray z+tv lies in B(y_0,r) for sufficiently small t>0, since its squared distance to y_0 minus r² equals t²|v|²−2t(y_0−z)·v. Thus g(z+tv)=O(t^N) for every N on this open half-space of directions. The first nonzero homogeneous Taylor polynomial of g, if one existed, would vanish on that open half-space. A polynomial cannot do so without vanishing identically. Hence all tangential derivatives of g at z are zero.

This proof uses density in a selected tangent ball. It does not promote a bound on an arbitrary thin tangential cusp to a flat jet at a preselected tip. The sign of h is immaterial because h itself has a flat jet at z and the bound is on |h|.

## 3. Complete reused boundary-continuation lemma

**GL86, exact imported form.** In a connected open subset Ω of R^n, n≥3, let A be real symmetric, uniformly elliptic and Lipschitz. A real weak H¹_loc solution of div(A∇w)=0 that has ∫_{B_r(x_0)}|w|²=O(r^N) for every N at one interior point is identically zero. Uniform ellipticity means λ|ξ|²≤ξ·A(x)ξ≤λ^−1|ξ|² for one λ∈(0,1); Lipschitz means |a_ij(x)−a_ij(y)|≤Γ|x−y| for one finite Γ.

Source: Nicola Garofalo and Fang-Hua Lin, *Monotonicity Properties of Variational Integrals, A_p Weights and Unique Continuation*, Indiana Univ. Math. J.35(1986),245–268; paper_id=DOI:10.1512/iumj.1986.35.35015; theorem_id=Theorem1.2(i), assumptions(1.1)–(1.3); arXiv id=not applicable. Primary article: https://sites.math.washington.edu/~blwilson/Nodal/garafalolin86.pdf . The PDF and extracted text are saved in downloads/lead/GL86.*. The statement, coefficient definitions, §2 frequency proof and §3 doubling/continuation proof were read; original scanned pp245–246 and255–257 were inspected. The n≥3 and H¹ weak-solution hypotheses are literal. This import has no lower-order term.

Here is the full application, reproduced rather than invoking a boundary theorem on a cusp. Suppose U is C∞ up to a smooth physical wall, solves (Δ+k²)U=0 on its exterior side, has zero wall value, and its outward normal derivative has zero tangential jet at z. Use smooth normal coordinates Φ(y,t)=b(y)+tν(y), with t≥0 in the actual fluid, and v=U∘Φ. The metric is G_αβ(y,t)dy_αdy_β+dt², with no mixed tangential-normal entries. Let J=sqrt(det G)>0. Then

    ∂t(J∂t v)+∂α(JG^{αβ}∂β v)+k²Jv=0.

All tangential derivatives of v(y,0)=0 vanish, and all tangential derivatives of ∂t v vanish at z by assumption. Solve this equation for ∂t²v and induct on the number of normal derivatives after differentiating tangentially. Each right-hand term has strictly fewer normal derivatives of v. Every mixed derivative at (z,0) is consequently zero.

Introduce a fourth real coordinate s and set W(y,t,s)=exp(ks)v(y,t). With A_4=diag(JG^−1,J,J) in the variable order (y_1,y_2,t,s), the equation is div_4(A_4∇W)=0; the last coordinate contributes exactly k²JW. Extend W oddly through t=0 and extend the three matrix blocks evenly using |t|. On a sufficiently small full ball the resulting matrix is real symmetric, uniformly elliptic and Lipschitz. The zero mixed normal blocks are essential: a generic graph flattening followed by this reflection would not suffice.

The reflected field belongs to H¹. Its trace is zero and its normal conormal is even, so integration by parts on the two half-balls has cancelling interface fluxes. Equivalently, transform tests on the negative half by reflection and use their odd difference, which has zero trace, in the original half-ball equation. The full reflected field thus solves the potential-free equation weakly, with no interface delta source. The flat jet gives pointwise O(|X−(z,0,0)|^N) for every N on both halves, hence the GL86 infinite-order L² condition. Apply GL86 separately to the real and imaginary parts in dimension4. U is zero on a nonempty open subset of its own fluid side.

This verifies every imported hypothesis on the smooth wall of one obstacle. No comparison gap is required to be Lipschitz, and no solution is extended through physical material in the original scattering problem.

## 4. Accessible coincident walls and a common upper fluid region

Let M⊂S_1 consist of points where the two boundaries locally coincide with the same material side and the common outward fluid collar belongs to G_∞. The assumed patch makes M nonempty. M is relatively open by its definition.

Suppose M is not closed. Choose x_0∈closure(M)\M. Points x_n∈M tending to x_0 also lie in S_2, which is compact and closed. Thus x_0∈S_2. Smoothness of the two embedded surfaces and equality of their outward normals at x_n imply equality of the tangent planes and outward normals at x_0. The implicit function theorem in S_1 normal coordinates now writes S_1 as t=0 and S_2 as t=h(y), where h is a real smooth function and h(0)=0. Their local material sides are respectively t<0 and t<h(y); this orientation follows by continuity from the common outward normals. Shrink the ambient chart to exclude every other sheet of either embedded boundary.

Choose a connected coordinate disk V and a height T>0, with the closure of this smaller cylinder inside that chart and |h(y)|<T/3 on it. The set

    Vplus={Φ(y,t): y∈V, max(0,h(y))<t<T}

is connected: every point joins vertically to the slice t=2T/3 and points of that slice join along paths in V. It lies in G_1∩G_2. It meets the outward collar of some x_n∈M in the chart; hence its entirety belongs to G_∞. In particular U_1=U_2 there, with all derivatives at interior fluid points.

Within this chart, the points of M on S_1 are exactly int_V{h=0}. One direction follows from local equality of surfaces. In the other direction, on a neighborhood where h=0 the sides agree and the positive collar lies in Vplus⊂G_∞. If h were identically zero on some neighborhood of x_0, this would put x_0 in M, contrary to choice. Therefore int{h=0} is nonempty near x_0 but is not dense in every smaller neighborhood of x_0 (density would force h=0 by continuity). The relatively closed set F=closure_V(int{h=0}) is nonempty and proper in a sufficiently small connected chart, and has a boundary point strictly inside V. Compactly localize around such a point for §2.

## 5. Both signs use actual fluid segments

Write g(y)=∂t(U_1∘Φ)(y,0). It is smooth on V. All second t derivatives used below have a common finite bound C on the compact smaller chart on the corresponding field's own closed fluid side, by §1.

If h(y)>0, the segment 0≤t≤h(y) is in the closure of G_1 and its interior in G_1. The lower value of U_1 is zero. At the upper endpoint, equality in Vplus and the zero trace of U_2 give U_1(Φ(y,h(y)))=0. Taylor's integral formula at0 yields

    0=h(y)g(y)+h(y)²∫_0^1(1−a)∂t²(U_1∘Φ)(y,a h(y)) da,

so |g(y)|≤C|h(y)|.

If h(y)<0, use U_2, not U_1, on h(y)≤t≤0. This is a real closed fluid segment for D_2. Its lower endpoint is S_2, so U_2 there is zero. For t>0 the fields agree in Vplus. Since t=0 is then strictly inside G_2 and lies on S_1, smooth limits from t>0 give U_2(Φ(y,0))=0 and ∂t(U_2∘Φ)(y,0)=g(y). Taylor's formula from0 to the negative number h(y) yields the identical displayed formula with U_2 in the integral. Hence again |g(y)|≤C|h(y)|. The fixed coordinate vector ∂t need not be normal to S_2; only its smooth directional second derivative along this actual segment is used.

No value of U_1 inside D_1 or of U_2 inside D_2 has been used. The two signs together establish precisely the hypotheses of §2.

## 6. Closing the coincident set and identifying the material

Section2 selects a point z∈S_1 where the normal derivative g has every tangential derivative zero. Section3 then makes U_1 zero in an open subset of G_1. Interior analytic continuation and connectedness of G_1 give U_1≡0 throughout G_1. But s_1=−p would have modulus1 at large radius, contradicting s_1=O(r^−1). Thus the supposition that M is not closed was impossible.

M is nonempty, open and closed in the connected S_1, so M=S_1. Hence S_1⊂S_2. Local equality makes that inclusion open in S_2; compactness makes it closed. Since S_2 is connected, S_1=S_2. The sides agree near every boundary point by the definition of M. Finally D_1 is a connected component of R³\S_1: it is open there and relatively closed there because its entire boundary is S_1. The same holds for D_2. Their common local inward collar lies in both, so they are the same component. Thus D_1=D_2.

## 7. Scope, source provenance and reproducibility

This proves exactly E_STATEMENT.md. It applies to CB as defined and consequently to SC through the separately proved C096 smooth-category inclusion. No new topology surgery, unchanged analytic patch, spectral inverse, finite-mode truncation, second incident field or chosen Green load is involved. C096 T is a special nested case; E only removes global nesting when an exposed same-side common patch remains. There is no conclusion about hidden shared patches or pairs having no such patch.

The nearest-ball mechanism and boundary lemma are explicit C096 dependencies; the candidate signed extension came from USER_TASK §3. The lead independently supplied/checks the common-height path argument, signed actual-fluid Taylor formulas and local identification of M with int{h=0}. Targeted native theorem retrieval returned unrelated elastic, multi-measurement and far-field-operator results; these are not used. Public searches located the primary GL86 article and conventional local-size/nearby-obstacle uniqueness literature, but no exact provenance for E was established in this bounded search. This is not evidence of worldwide novelty.

Reproduction: check the input proof hash against INPUT_MANIFEST; read §§1–6 above, compare the GL86 original assumptions and Theorem1.2(i), and independently test the two signed Taylor formulas and accessible-collar construction. Later review/verification attaches only to exact frozen bytes and must be recorded separately. The first unsupported extension is complete original-plane matching or all-class exclusion for distinct CB/SC materials without an exposed common open wall. E alone does not finish C097.

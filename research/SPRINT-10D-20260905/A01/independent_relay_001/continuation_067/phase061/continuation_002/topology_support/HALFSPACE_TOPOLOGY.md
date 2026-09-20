# Smooth half-space chambers with invariant rim components

Terminal verdict: **CHECKPOINT**. Complete author-side topology proof of the exact bounded support question. No verifier call; no conclusion about the original inverse-scattering problem. Same reused gpt-6-astra / ultra support role, backend identity UNVERIFIED; RH_MODE=RETHLAS_ONLY.

## 1. Statement and hypotheses

Let D be a bounded open subset of R3 with smooth boundary in the ordinary one-sided domain sense, and suppose

\[
G=\mathbb R^3\setminus\overline D
\]

is connected. Let H be an affine plane, r its reflection, and H+ one of its open half-spaces. Let W be a nonempty connected component of G intersect H+. Suppose that for every rim point

\[
q\in\partial W\cap\partial D\cap H,
\tag{1.1}
\]

the entire connected component Sigma of boundary(D) containing q satisfies r(Sigma)=Sigma. Then W is unbounded. In fact W is the entire connected upper-half exterior of a certain finite subfamily of obstacle components identified in the proof.

The additional transversality assumption in the parent's question is not needed. It follows at each rim from the stated whole-component invariance and the connected-exterior hypothesis; see Section 6. Whole-component invariance remains an explicit hypothesis. No local symmetry conclusion is promoted to that hypothesis here.

Choose coordinates H={z=0}, H+={z>0}, r(x,y,z)=(x,y,-z). All boundary and closure operations below are in R3 unless specified otherwise.

## 2. Finite solid decomposition and the exact dependency

The companion RESULT.md, Sections 2-3, contains a complete smooth separation proof and proves the following precise statement. Every connected component Sigma of boundary(D) separates R3 into its connected bounded side I_Sigma and connected unbounded side E_Sigma, with boundary(I_Sigma)=Sigma. Connectedness and unboundedness of G imply G subset E_Sigma. A one-sided boundary chart then excludes any original boundary point in I_Sigma, so I_Sigma is an entire connected component of D.

Consequently the original obstacle is a finite disjoint union of these bounded solids, and their closures are pairwise disjoint. To check exhaustion, any component of bounded D has a boundary point q in boundary(D); the local interior side at q belongs to the solid I_Sigma for q's boundary component. That original component is therefore exactly I_Sigma. Distinct such solids cannot have intersecting closures: their boundaries are distinct disjoint components of the compact boundary manifold, and the bounded sides are distinct components of D. The boundary manifold has only finitely many components, because it is compact and locally connected.

Positive genus, knotting, and linking are permitted. None of these solids is assumed to be a ball. This report uses only that explicit separation result, not a historical verdict or a PDE result.

## 3. Every incident wall reaches a rim or lies wholly above H

Call Sigma selected if

\[
\Sigma\cap\partial W\cap H^+\ne\varnothing.
\tag{3.1}
\]

Let C be a connected component of the smooth open surface Sigma intersect H+ that meets boundary(W). The subset

\[
A=C\cap\partial W
\]

is closed in C. It is also open in C: at q in A choose a sufficiently small boundary chart lying in H+, avoiding every other original boundary component. Its exterior half-chart is a connected subset of G intersect H+ and meets W because q is in boundary(W). The whole half-chart therefore lies in W. Every nearby wall point is a limit of that half-chart and lies outside W, so the nearby wall patch is contained in boundary(W). Thus A is relatively open and nonempty, and connectedness gives

\[
C\subset\partial W.
\tag{3.2}
\]

There are exactly two relevant alternatives.

* If the closure of C meets H, every q in that intersection lies in boundary(W), by (3.2) and closedness of boundary(W). It is an actual rim point (1.1), not an inaccessible contact. The hypothesis implies reflection invariance of the entire Sigma.
* If the closure of C avoids H, C is closed in Sigma. Indeed its closure is contained in {z>=0}; any added closure point with z>0 would belong to C because components are closed in Sigma intersect H+. Components of the open surface Sigma intersect H+ are open in Sigma as well. Hence C is a nonempty clopen subset of connected Sigma, so C=Sigma and Sigma is wholly in H+.

Therefore every selected original boundary component is either reflection-invariant or wholly contained in H+. The argument does not require a finite number of components of Sigma intersect H+ and does not assume rim accessibility; it proves the needed accessibility directly.

If Sigma is wholly in H+, its bounded solid closure is wholly in H+ with positive distance from H. For example, let m=min_Sigma z>0. A downward vertical ray from any point with z<m avoids Sigma and reaches infinity. Such a point is in E_Sigma, so I_Sigma contains no point with z<m. Compactness then gives the asserted positive separation. If Sigma is invariant, r(I_Sigma)=I_Sigma because reflection preserves the unique bounded complement component.

## 4. Two connectivity lemmas, with proofs

### 4.1 Reflection and the open half-space

Let Y be any connected reflection-invariant open subset of R3. Then Y intersect H+ is connected whenever it is nonempty.

Take p,q in Y intersect H+. Open connected subsets of R3 are path connected, so choose a path gamma in Y from p to q. Define the fold F(x,y,z)=(x,y,|z|). Reflection invariance gives F(gamma) subset Y intersect {z>=0}. This folded path is compact. Since Y is open, it has a positive distance delta from the closed complement of Y (if the complement is empty, choose any delta>0). For 0<epsilon<delta, the path

\[
\gamma_\epsilon(t)=F(\gamma(t))+\epsilon e_z
\tag{4.1}
\]

lies in Y intersect H+. Its endpoints are p+epsilon e_z and q+epsilon e_z. The vertical segments from p and q to these shifted endpoints also lie in Y intersect H+, by the same distance bound. Their concatenation proves path connectedness.

This argument avoids the potentially ambiguous assertion that a chamber and its reflected copy must glue across the entire plane. The exact open-set perturbation handles all plane contacts simultaneously.

### 4.2 Adding separated compact solids wholly inside the upper half-space

Let Y be a connected open subset of H+. Let K_1,...,K_N be pairwise disjoint compact smooth solids contained in Y, each with connected boundary and with an exterior collar contained in Y. Then

\[
Y\setminus\bigcup_{j=1}^N K_j
\]

is path connected, provided it is nonempty.

For two points in that complement, choose a path in Y. Perturb it smoothly and transversely to the finite family of smooth boundaries, leaving its endpoints fixed. Its intersections with the boundaries are finite. Choose the exterior collars mutually disjoint and inside Y, and away from the endpoints. Every excursion through a solid can be replaced by a path in its connected exterior collar between points just before entry and just after exit. Such a collar is a product of the connected boundary with a short positive interval, so it is path connected. Finitely many replacements produce a path avoiding all K_j. This also proves the usual full-space version by taking Y=R3.

The collars are available in the application because the solids are finite, compact, and mutually disjoint, and the wholly-upper ones have positive distance from H. Linked solids do not invalidate the argument: it uses local collars, not a simply connected exterior or a straight path to infinity.

## 5. Completion of the no-bounded-chamber proof

Partition the selected solids into the reflection-invariant family S and the wholly-upper family A, assigning any duplicate description only once. A nonempty connected reflection-invariant boundary cannot in fact be wholly upper. Put

\[
K_S=\bigcup_{\Sigma\in S}\overline{I_\Sigma},\qquad
K_A=\bigcup_{\Sigma\in A}\overline{I_\Sigma}.
\]

The full exterior Y_0=R3 minus K_S is connected by the full-space collar-detour argument, and is reflection-invariant. Section 4.1 shows that Y=Y_0 intersect H+ is connected. Each wholly-upper solid in K_A is compactly contained in Y, is separated from H and K_S, and has a connected exterior collar in Y. Section 4.2 gives that

\[
X=H^+\setminus(K_S\cup K_A)
\tag{5.1}
\]

is connected. It is unbounded because all the selected solids are bounded.

W is a nonempty open subset of X. It is relatively closed in X as well. Indeed

\[
\partial W\cap H^+\subset\partial D.
\tag{5.2}
\]

To verify (5.2), a point of G intersect H+ has a small connected ball inside that open set. If the ball meets W, it is contained in W. An interior point of D cannot be a limit point of W. These observations leave only boundary(D). Every boundary component meeting the left side of (5.2) is selected and is removed in (5.1). Hence boundary(W) intersect X is empty.

Connectedness of X now implies W=X, which is unbounded. Unselected obstacle components require no separate classification: none can create a relative boundary of W inside X, precisely because any such boundary point would select its entire original boundary component by (3.1). Contacts occurring only on H do not enter the relative-boundary argument, since X is contained in the open half-space. This resolves both possible bookkeeping omissions in the proposed argument.

## 6. Rim transversality is automatic under whole-component invariance

Suppose q in Sigma intersect H and r(Sigma)=Sigma. As above, its bounded side I_Sigma is invariant. Reflection therefore carries its outward unit normal into itself at the fixed point q:

\[
Dr\,n_\Sigma(q)=n_\Sigma(q).
\]

The fixed vectors of Dr are parallel to H, so the surface normal is parallel to H. It is orthogonal to e_z and hence is not parallel to the normal of H. Thus Sigma and H meet transversely, indeed orthogonally. This conclusion uses invariance of the occupied side, which follows from invariance of the whole compact separating surface; invariance of a local unoriented wall germ alone would not justify that step.

## 7. Exact hostile geometries and hypothesis tests

### 7.1 Transverse rims alone permit bounded upper chambers

Use the explicit rounded shell from the same support's earlier transplantation work, with aperture facing downward. Fix L>0. For x nonzero put rho=|x|/L and t=z/|x|. Let

\[
\eta(s)=\begin{cases}e^{-1/s}&s>0,\\0&s\le0,\end{cases}
\quad
\chi(s)=\frac{\eta(s)}{\eta(s)+\eta(1-s)},
\quad h(t)=\tfrac12\chi(4t-2),
\]

and define

\[
D_- =\{x\ne0:(\rho-1)(\rho-2)+h(-t)<0\}.
\tag{7.1}
\]

This is a bounded smooth open obstacle contained in L<|x|<2L. Its boundary is regular: away from rho=3/2 the radial derivative is nonzero; at a possible zero radial derivative the boundary equation gives h(-t)=1/4, thus -t=5/8, where the tangential derivative is nonzero. Smooth flat cutoffs cause no singularity at their endpoints, because the radial derivative there is nonzero. The obstacle stays away from x=0, so the spherical-coordinate notation introduces no boundary singularity.

Its exterior is connected. At each direction for which a radial shell interval remains, the interval lies between two roots around rho=3/2. Fluid inside the inner root connects radially to B_L; fluid outside the outer root connects radially to infinity. Directions sufficiently close to the negative z-axis have h(-t)>1/4 and no shell interval at all, joining these two fluid regions. At the zero-discriminant directions there is only a boundary point at rho=3/2, whose exterior points still join one of these regions. This accounts for every exterior point.

In the upper half-space h(-t)=0, so the obstacle is exactly the upper part of L<|x|<2L. Consequently

\[
W=B_L\cap H^+
\]

is a bounded component of its upper-half exterior. Its rim is the equatorial circle |x|=L,z=0. The inner sphere meets H transversely there. However the entire original wall component is not reflection-invariant: its downward aperture connects the inner and outer wall sheets, while the upper shell is intact. In particular the north point L e_z belongs to boundary(D_-), and its reflected south point -L e_z does not. The theorem's invariance hypothesis fails exactly where required. This is an admissible geometric countertest, not a physical scattering counterpair.

### 7.2 Connected full exterior is necessary

For D={1<|x|<2}, both boundary components are reflection-invariant under H={z=0} and meet H transversely. Nevertheless B_1 intersect H+ is a bounded upper-fluid component. The full exterior is disconnected. Its inner spherical boundary bounds fluid, not an occupied solid, so the solid-decomposition dependency in Section 2 fails. This example is outside the original admissible class and tests only the necessity of that hypothesis.

## 8. Provenance, limitations, and first missing physical arrow

This is a direct topology proof, derived for the parent's focused half-space question. The only carrying local dependency is the complete smooth separation and occupied-side proof in companion RESULT.md, Sections 2-3, itself reconstructed after reading the permitted phase033/P Section 2. The rounded-shell example is the support's own earlier explicit construction. An actual native theorem search for reflection-invariant open sets, folding paths, and complements of disjoint solids returned only unrelated results; none is imported. Its raw output is saved alongside this note. No numerical computation, verifier, new agent, or external paper theorem is used.

There is no remaining unproved implication in this conditional topology statement. Its first missing arrow for the proposed cut-and-reflect physical mechanism is precisely:

> The actual field/interface conditions of the proposed construction imply reflection invariance of every whole original boundary component that contains a rim point of the chosen chamber.

Local reflection of a field or of a short wall patch does not supply this global whole-component hypothesis. This note does not claim that implication, nor does it exclude a mechanism in which the relevant rim component fails it. Reproduction requires checking Sections 2-6 and the exact shell formula in Section 7; no numerical tolerance is involved.

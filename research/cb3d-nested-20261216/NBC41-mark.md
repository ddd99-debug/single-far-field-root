# NBC41-04. In the pure one-sheet case ordinary marks make their whole through component summable

Use the actual one-sheet setting of N260, N262 and N264. Consider terminal path vertices of the two colors of NGP40-01 joined by actual through-analytic physical relations as in N262. The vertex measure is the two copies of the pole measure. At a mark the opposite ordinary terminal value $d$ belongs to the open finite domain $D$ in the $a,c$ convention. Assume at most one mark per vertex, or combine repetitions with the same data beforehand. Use the hypotheses of N262 on each finite through path between marked vertices: genuine nonextension, the actual regular two-entry equations, independence at ordinary zeros and the stated finite-clock hypotheses. The marks and incidences are assumed measurable in the path sense of NGP40-03. Positive prices at both ends ensure that discarding null sets and their saturations is legitimate. NBC41-01 gives these positive prices for eligible joint steps with terminal values inside the material.

The following restriction follows specifically from the actual plane comparison, even though the bounded comparison components in N264 have not been ruled out.

## 1. Locally finite ordinary values in each component

For every compact $J\subset D$ there is a finite bound, independent of the component, on the number of marked vertices of a single component whose ordinary terminal value belongs to $J$. This does not require a smooth boundary of the deleted continuum, finitely many incoming edges at an unmarked vertex, or open angular comparisons.

Indeed there is an $\eta_J>0$ such that for any translation $\phi(s)=s+b$ with $|b|<\eta_J$, every point of $J$ lies in the unbounded component of $D\cap\phi^{-1}D$. To see this, join each point to a fixed remote exterior circle by a path in $D$ and continue in the exterior. A small neighborhood of the point uses the same path with a short initial segment. A finite selection gives uniform positive clearance from $L$ on the compact path portions. The large exterior remains available under all the small translations.

Fix one marked vertex in a component, with ordinary value $d_0$. For every marked vertex $i$ there is a path from that vertex, hence by N262 an affine map
\[
              \phi_i(s)=\alpha_i s+b_i,\qquad \alpha_i=\pm1 ,
               \qquad d_i=\phi_i(d_0).
\]
Use the identity for the starting vertex. This is a relation of actual **analytic germs** on the synchronized tails, including the first coordinates and both field entries. For any two such choices one can compose the inverse of the first comparison with the second through the common starting germ. On sufficiently short terminal segments they have the same starting coordinate, and the same ordinary branch at its mark. The analytic product identities can be composed at ordinary interior points of these segments. This gives a comparison of the form N264 (1) with $\phi=\phi_j\phi_i^{-1}$, after division by the square-root factors. The constant multiplier is nonzero.

If $\alpha_i=\alpha_j$ and $d_i,d_j\in J$ are within $\eta_J/2$, this map is a translation by $d_j-d_i$. Its opposite coordinate comparison is in the unbounded component: use the compact path clearance argument also for all sufficiently close ordinary positions to $d_i$, reducing $\eta_J$ in advance. N264 forces the identity and equality of determinations. This step uses the pure plane and its actual nonzero continuous far-field correction, not just invariance of an isolated pressure or the dimension of a kernel. The first-coordinate path germs then coincide, since their correspondence is exactly the identity on their common tail. Equality here is in the actual one-sheet projection and the same conformal clock. If the colors differ count at most one copy of each color. Thus for given sign and color distinct vertices are separated by $\eta_J/2$ in the ordinary value. A finite packing of $J$ proves the assertion. Countably many choices of $J$ in an exhaustion suffice for all measure assertions. No measurable choice of the individual signs or the starting mark was needed for this packing proof.

## 2. Summation over the whole marked part

Now use the positive-price weights $w(v,u)$ of NGP40-03, with that note's measurable path tests and finite charge. On almost every component containing a mark,
\[
                              \sum_{u\sim v} w(v,u)<\infty,           \tag{1}
\]
where $\sim$ includes all vertices of the connected component and $v$ itself. In particular this is a summability conclusion without any assumed growth bound, including when there are many unmarked vertices far from the marks.

Take a fixed increasing compact exhaustion $J_k$ of $D$. On a marked component let $k$ be the first index with an ordinary marked value in $J_k$, and let $A$ be the set of all such marked vertices in that component. It is finite nonempty by §1. The probability distribution
\[
                           p_u(v)={\bf1}_{v\in A}/|A|
\]
is the same for every vertex $u$ of the component. These tests use only countable reachable path lists and terminal germ equality. In particular they do not require a measurable enumeration of a quotient of the entire path space. The path transport (5) of NGP40-03 gives, on the marked part,
\[
 \int\frac{{\bf1}_{v\in A}}{|A|}
                      \sum_{u\sim v}w(v,u)\,d\beta(v)
                           =|\beta| .
\]
Consequently (1) holds almost everywhere on the selected vertices, hence on the marked part by saturation and the multiplicative weight law. One may also apply the same argument to any positive-charge subdiagram for which the comparisons and mark selection are retained.

If the actual graph additionally satisfies the finite bound $e+m\le 2n-1$, its total charge on this part obeys
\[
       Q_{\rm marked}\le 2|\beta_{\rm marked}|-
                  \int_{\rm marked}
                      \frac{\sup_{u\sim v}w(v,u)}
                           {\sum_{u\sim v}w(v,u)}\,d\beta(v).
\]
The discount is strict for positive marked vertex measure by (1). The finite incidence bound itself is not assumed to follow from N262, and a uniform discount for a varying source exhaustion requires a fixed positive-measure class or a limiting application.

## 3. Scope

The packing uses the ordinary value in the **open domain**, not just a terminal singular value at which local access might be arbitrarily narrow. N264 does not exclude a large isolated translation with two bounded comparison components. This proof instead excludes arbitrarily close such identifications between distinct vertices of fixed sign and color with ordinary values in a compact set. Components without any mark, paths with non-through relations to the intermediate coordinates, and multi-input histories are not disposed of by this argument. It exploits the original plane in N264 and cannot be substituted unchanged for a comparison of arbitrary mixed incidences.

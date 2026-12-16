# N454. Removing the length factor in the high-variable order of the actual two-sign profiles

Use the one-sheet continuation and the harmless change of length unit of N287, taking the small inner disk to have radius below $1/32$. Take either determination and either true sign. On a low leg contained in $|\xi|\le1/16$ starting at $a$ of modulus $1/16$, let $L_0$ be its finite physical length. Use a fixed high anchor $b$ of modulus one. Suppose the logs of the short values along the leg are bounded by $M\ge0$. With $x$ its endpoint, $1\le|y|\le R$, $R\ge2$, the weighted **nonplane** term $G$ of N287 obeys
\[
             |G(x,y)|\le C(1+L_0)\exp(M+C\sqrt R).                 \tag{1}
\]
The same estimate holds for the true weighted cosine. A fixed exterior high circle greater than one can replace the unit circle. The estimates are invariant under the rotations in NNT42. The constant is allowed to depend on the preset positive wavenumber in these units. The low leg can be the portion after the last crossing of this small circle on a longer radial leg. Its continuation, including the choice of the initial determination, is the one used for the test at the endpoint.

To check (1) use the exact Riemann formula NAP36-2 (2),(3) for the mixed equation, retaining $1/(4(\xi-\eta)^2)$. Choose the high leg from $b$ to $y$ by angular arcs and an outward radius, $1\le|\eta|\le|y|$, allowing a bounded extra turn. The two low determinations at $a$ may also be taken. On the whole rectangle the cross ratio satisfies
\[
 \left|\frac{(x-\xi)(y-\eta)}{(x-y)(\xi-\eta)}\right|
            \le \frac{(1/8)2}{(15/16)^2}< 1/3 .
\]
Thus no Fuchsian continuation or turns of an unknown kernel on the preceding physical leg need be priced. The hypergeometric factors $F_j$ there, including one derivative, are bounded uniformly in $j$ on this compact disk by their series. Also $|(x-\xi)(y-\eta)|\le C R$ and the first partials of both this product and the ratio are bounded by $C(1+R)^2$. Summing the actual $(j!)^{-2}$ series, with one derivative if desired, gives
\[
          |\mathcal R|+|\mathcal R_\xi|+|\mathcal R_\eta|
                                      \le C\exp(C\sqrt R).
\]
For example the series without polynomial factors is bounded by $\exp(2C'\sqrt R)$ on taking the product of two exponential series, and factors $j+1$ can be absorbed by increasing $C'$. The Riemann formula is valid also for the indicated paths with self intersections by the regular kernel on the product or by integration along the parameter intervals.

The low trace $G(\xi,b)$ costs $C\exp M$, since the weighted plane is bounded on this fixed test. On the high leg the initial trace $G(a,\eta)$ costs $C\exp(C\sqrt R)$ by the compact-source formula of N287 with $a$ in a fixed compact set outside both complete signed walls. Both initial determinations obey that bound. For the cosine alone these two estimates follow by inclusion of the genuine entire sine, using its high-variable square-root growth on bounded low variables, and by the two fixed short determinations. The integrals on the two initial legs thus prove (1), since the high length is at most $CR$. No bound on the plane on the long leg has been assumed.

In particular in the higher short exterior on all the stops of N450, the loss **in addition to** the maximum short log on a preceding low leg is at most $C(\sqrt R+\log n)$ for $R\ge 2$ and $L_0\le C(1+\sqrt n)$. The latter length bound is available either deterministically before disk depth $\exp(-Cn)$ by N444 or through the terminal segment off the stated exponential length exceptions there. At a cutoff endpoint whose physical modulus is below $1/16$ it is enough to start at the last crossing before that endpoint. At compact endpoints outside that circle the ordinary compact-source estimate itself suffices. This includes the case when the entire very short terminal segment starts in the inner disk and remains there. For a fixed exterior high anchor $b_*$ one can also bound $\partial_x G(x,y)-\partial_x G(x,b_*)$ with this order, by integrating the mixed equation along the high leg for the continued weight. For the single-valued exterior cosine the corresponding subtracted derivative has this bound on the whole exterior annulus. If a translated exterior test near radius one calls for radii slightly below one, the same argument on $|\eta|\ge 3/4$ works with a slightly larger strict upper bound on the ratio, using initial anchor $b$ of modulus one and the fixed compact annulus for the final short adjustment.

The distinction from the elementary Volterra bound $\exp(C\sqrt{R L_0})$ is significant all the way out to $R=o(n^2)$. A bounded physical starting low coordinate on a genuine wall is not sufficient for the estimate without the correct high trace. In R998 type examples an extra transverse incident response of positive type in the high coordinate cannot be included in the compact-source term.

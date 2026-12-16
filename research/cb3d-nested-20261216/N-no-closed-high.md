# N274. No closed controlled exterior circles in a slit cusp

Work conditionally on the isolated toroidal pair. Fix two of the connected cusp components of NPH-1 with distinct fixed intersections at the same focus $e$, sufficiently large to have no lateral edge over a common closed $x$ annulus. Call the component of interest $\mathcal C$ and the other the comparator. Use $q=a,\ b=c-e$ and $x=x(q)=(q-u)/(q-v)$ as in NTW40. The assertion depends on the product proof for arbitrary shears, hence on N270.

Choose a fixed large $R_*$ as in N272 for the two-component list. Choose an ordinary compact system $K$, disjoint from the two foci and the simultaneous zero set of $D(q,e)$, with the following pieces in its interior:

* the circle $|q|=R_*$ and a thin annulus about it,
* a circle $|x|=r<1$ and a thin annulus about it, strictly inside the common $x$ annulus,
* a tube joining them.

These choices are possible by discreteness, avoiding $x=1$ on compact paths and taking $R_*$ large. Use finite compact charts and the enlarged price $T$ of NTW40-barrier §§2–4 for this system, including its larger comparison charts. Fix the exterior logarithm of $x$ for $|q|\ge R_*$ by $\log x\to0$ at infinity. Actual profile determinations on other charts are obtained by continuation with bounded changes of a normalized short coefficient at changes of the reference paths. We may enlarge the tests for finitely many more compact paths. The product bound uses only the original price dominated by this one.

For any fixed $C\ge 2$ use sufficiently large cutoffs in the order of N272 and NTW40-barrier so that if $P\in\mathcal C$ has sufficiently high $|q|$ and $T(P)\le C|q|$ then:

1. over $b(P)$ there is no other point in these cusps with $|q|\ge R_*$ and the local $b$ degree is one;
2. there is no point in these cusps with $q\in K$ over $b(P)$.

The analogous assertions hold for the comparator. The constants in the leading log estimates are independent of the auxiliary charts, so first choose $R_*$ for the product exclusion, then $K$, then the ordinary test family. Choose $\rho>0$ small so the corridor $K\cup\{|q|\ge R_*\}$ for $0<|b|<\rho$ stays inside the given cusp type, and $b$ has a single-valued logarithm on each component of the projected corridor for $\mathcal C$. For the latter use a controlled path to zero of the comparator from NTW40-barrier §3. Its tail from the last crossing of $|b|=\rho$ excludes this whole corridor by 1 and 2. A loop in the punctured disk missing this tail has zero winding about zero. The same works on a slightly open enlargement of the parts used for paths. NMQ-4 gives a holomorphic logarithm of $x$ along each lifted corridor component, by $\ell+\log y$ with $y=x(c)$. This is for the deep corridor only.

## Closed circle obstruction

For all sufficiently large $s$ there is no compact regular level component $\Gamma$ of $|q|=s$ in $\mathcal C$ on which $T\le C s$ everywhere. Regularity here refers to $q$. By N152 the curve would lie over $|b|<\rho$. By 1 its $b$ image would be a Jordan curve and $b$ a local coordinate at each of its points. The bounded complementary domain $D_0$ has closure disjoint from 0, because the $b$ winding is zero. This follows from the slit above or directly from $\ell$ on the high annulus. The closure lies strictly inside the small disk.

Whichever side of $\Gamma$ enters $D_0$ has a collar mapping there. If it is the higher side, the component of
\[
       \{|q|>s,\quad b\in D_0\}
\]
at this collar has closure compact on the normalization by NMQ-3 and N152. Indeed $|q|>s$ excludes the foci, $b\in\bar D_0$ stays off 0, and $q\to\infty$ at such $b$ is impossible. The cusp edge is inaccessible. Its boundary must have $|q|=s$, since crossing $\partial D_0$ requires a point of $\Gamma$ by 1. This contradicts the maximum principle.

If the lower side enters $D_0$, take a regular starting point in that collar and follow an ordinary path in $R_*<|q|<s$ down to the thin annulus of $K$ and thence through the tube to the $x$ circle band in $K$, always below $s$. Avoid the countable critical values of $q$ and choose a circle in the band avoiding them too. Continue around this circle arbitrarily many times in the increasing argument direction. Such paths exist by generic polygonal arcs inside the open corridor (each forbidden point removes only a null set of intermediate vertices). Throughout, an inverse cannot leave $D_0$ by 1 and 2. As long as the path is in a fixed compact portion of the corridor, $b\in\bar D_0$ gives compactness by NMQ-3, with no escape from the cusp. Thus continuation exists along every finite segment by local inversion. Over the basepoint of the repeated circle there are only finitely many such inverse points with $b\in\bar D_0$, again by compactness and finite local degree. Two full-turn returns must agree. But $\log y$ is single-valued over $\bar D_0$ and $\ell$ is single-valued, so the net $x$ winding between these returns is zero. This contradiction proves the assertion.

In particular a positively directed angular interval on a regular high level which stays controlled cannot revisit a point. This does not assert that all angular intervals stay controlled or that the entire projection $q$ has a logarithm.

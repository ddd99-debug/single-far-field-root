# NBC41-05. What failure of the integrated bound now forces: exponentially many almost identity transfers on one interior disk

Work on the part of the genuine one-sheet through-terminal system covered by NBC41-01 through 03, with finite trace limits. Require the positive-price transfer of NGP40-03, its measurable incidence hypotheses and finite diagram bound $e+m\le2n-1$ on the actual subdiagrams. Keep finite total charge. The following is a necessary obstruction if $Q>2|\beta|$. It does **not** assume an open arc of regular boundary values. Derivatives and disks below are in the physical meridian plane. A vertex still retains its whole terminal germ.

After restricting to some fixed uniform data of NBC41-03, there is $h>0$ with the following property. For arbitrarily small fixed $\epsilon>0$ one can take a further measurable restriction, a typical terminal vertex at $x\in L\cap K^\circ$ and arbitrarily large $n$ such that for some
\[
                      e^{-5\epsilon n}<r<e^{-3\epsilon n}
\]
there are at least $e^{hn/2}$ distinct holomorphic return germs $P$ on $B(x,2r)$ with
\[
         \sup_{B(x,2r)}\big(|P-\operatorname{id}|/r+|P'-1|\big)
                                      \le e^{-\epsilon n}.            \tag{1}
\]
These returns are compositions of at most $2n$ actual through maps or their analytic inverses. The last inverse portion need not be a charged itinerary on the original measured restriction. Rather, the returns carry a **whole component** of $D\cap B(x,r)$, including a disk of radius $c r$ about a point $z_0$ at distance at most $r/16$ from $x$, into the local continuation component of the original trace. The constant $c>0$ can depend on the selected path but not on $n$. On that component, with $u=(z-x)/r$, $u_0=(z_0-x)/r$, and $G(u)=F(x+ru)$ in a fixed determination, one has
\[
       G\big((P(x+ru)-x)/r\big)
                =G(u)+A(u)+\int_{u_0}^{u} K(u,t)G(t)\,dt,                \tag{2}
\]
where $A$ and $K$ are holomorphic on the whole unit disk and its square and have sup norms at most $e^{-\epsilon n}$. On the left $G$ is used on the larger local component containing the indicated image. Thus the excess cannot be achieved here just by a tree of expanding outer contractions or by an arbitrary collection of almost coincident endpoints on disjoint sides of a thin boundary finger.

## 1. Selecting the words

If $\limsup n^{-1}\log\# B_n(v)\le h$ almost everywhere for the distinct vertices in graph balls on some restriction, then
\[
                            Q\le(1+e^h)|\beta|.                      \tag{3}
\]
In this argument we can and do take locally finite graphs by cutting both prices below at a positive threshold, then increasing the allowed systems. To see (3), first restrict to the vertices where the ball sizes are bounded by $j e^{(h+\eta)n}$ at all $n$ for fixed $\eta>0$. Compute balls in the resulting induced graph. NGP40-03 (5) bounds the integral of $W_n$ by $j e^{(h+\eta)n}|\beta|$. Hence $Z_{h+2\eta}<\infty$ almost everywhere by monotone summation. Apply NGP40-03 (3), let $j\to\infty$, then $\eta\downarrow0$. Null exceptional sets have null saturation by the incidence prices. The same estimate holds using the whole initial $|\beta|$ on a restricted right side.

If $Q>2|\beta|$, choose $h>0$ small and a fixed exhaustion slice retaining charge greater than $(1+e^h)|\beta|$. Use the radius and bound cutoffs of NBC41-03 and keep only edges with both prices above a fixed positive threshold. By (1) of that note, for any fixed small $\epsilon>0$ we can further restrict to the vertices where every word of length at most $n$ starting there has derivative bounded by $C_\epsilon e^{\epsilon n}$ at the start for every $n$, retaining the strict excess by increasing $C_\epsilon$. Reversing a word on the restriction gives the reciprocal lower bound; the same upper and lower estimates hold on all subwords at their own centers. By (3) there are typical vertices with more than $e^{hn}$ distinct reachable vertices for arbitrarily large $n$. Fix such a representative at $x$ with NBC41-02. Keep only one color of targets at a cost of at most a factor two. Distinct resulting terminal germs give distinct composed analytic maps, since the identical map would produce the identical terminal path in the one-sheet surface, with its clock. Word choices are on a countable family of initial analytic elements. At a typical $x$, distinct analytic word elements at $x$ with different germs also have distinct values, by point polarity applied to their isolated coincidence sets.

## 2. A thick common component

Use the good scales of NBC41-02 for $m=1$, with density error less than $1/10$. Choose $j$ with $r=32 C r_j$ in the displayed range. This is possible for all sufficiently large $n$ under consideration by the positive relative length of the corresponding interval of dyadic indices. Let $z_0=B_{t_j}$. The terminal portion lies within $r/16$ of $x$, and the component of $D\cap B(x,r)$ that it occupies contains the disk about $z_0$ of radius $r_j=r/(32C)$.

We may require $F$ uniformly bounded on the smaller disk $B(z_0,r_j/3)$ for these large $j$. Here is a pathwise justification. On the event of convergence of $F$ the conditional probability at $t_j$ of a later oscillation of size greater than one tends to zero. Indeed the events that the diameter of the whole future range starting at $t_j$ exceeds one decrease, and conditional expectations of each fixed earlier indicator tend to its value in the increasing filtration up to the lifetime. Compare with each of these fixed earlier indicators. On the other hand, if $|F(w)-F(z_0)|>2$ at some point of the smaller disk, a scalar component in a unit direction has a connected superlevel of real part greater than one going from $w$ to radius $2r_j/3$, by the maximum principle. A path in this superlevel crosses a fixed fraction of $r_j$ inside the disk. The conditional probability to hit that path before leaving $B(z_0,3r_j/4)$ is bounded below uniformly. For example, scale the disk to radius one, average its positive Dirichlet Green kernels over points of the crossing selected by their radii in a fixed subinterval of $(1/3,2/3)$ in the original units, and stop upon hitting the crossing or the outer circle. The average is bounded above by radial logarithmic integrability as in NBC41-02, and bounded below at the center. One may use a compact subpath reaching both chosen radii and a Borel selection by first crossing. This contradicts small conditional oscillation probability. The claim follows for all sufficiently late first-distance hits on paths of finite limit.

## 3. Near coincidences on the same branch

For each selected word $T$, every prefix $T_i$ is univalent on $B(x,8r)$ with
\[
               T_i'(z)/T_i'(x)=1+O(n C_\epsilon e^{-2\epsilon n}).
\]
Use the distortion induction of NBC41-03 with $\sum_{i=0}^n|T_i'(x)|\le(n+1)C_\epsilon e^{\epsilon n}$. Every intermediate image then lies in the correct analytic chart, and the full component rule NBC41-01 applies from the starting component all along the word. Use the notation $W_b$ for the component of $D\cap B(x,br)$ containing the tail at $x$, for $b=1,2,4,8$.

Group the complex centers $T(x)$ and derivatives $T'(x)$ in boxes of side $e^{-8\epsilon n}$ in each real coordinate. The centers are bounded and the derivatives bounded by $C_\epsilon e^{\epsilon n}$, so at most $O_\epsilon(e^{34\epsilon n})$ boxes suffice. Also group by the unit leading phase of the transfer of (1) of NBC41-01, a fourth root of unity. Use the same starting determination and choose the target signs consistently on the common interior disks below, splitting by the two possible signs if needed. For $\epsilon<h/100$ some group still has at least $e^{hn/2}$ members for large $n$.

With $T_0$ one member and $P=T_0^{-1}T$, the inverse is defined on $T(B(x,2r))$ by the derivative estimate and the center and derivative closeness. The ratio bounds, including the reciprocal derivative bound, give
\[
             |P-\operatorname{id}|/r+|P'-1|
                                    =O_\epsilon(n e^{-2\epsilon n})
\]
there in source coordinates. In particular $P(z_0)$ lies well inside the disk about $z_0$ of radius $r_j/3$. Since $T(W_2)$ lies in $D\cap T_0(B(x,4r))$ and meets $T_0(W_4)$ at $T(z_0)$, it belongs to this very component by (5) of NBC41-03. Thus $P(W_2)\subset W_4$; in particular no differing side of a slit was merged. The signs can be aligned on the common neighborhood of the image of $z_0$ before choosing $T_0$, using the same near coincidence argument for any two members of the box. This proves the geometric assertion (1).

## 4. Small analytic operators

For each such word express the target trace at $T(x+ru)$ in terms of the initial $G$. The Volterra calculation in NBC41-03 §3 applies in the forward direction. On fixed normalized disks, say radius $5$, its bounds now use $r|T_i'(x)|$ in place of $d_i$. Each analytic coefficient after changing the integration variable includes that factor or the corresponding factor at the next prefix. The regular terms after subtracting center values have the same bound by Cauchy and the fixed uniform data. Consequently the forward equation has the form
\[
             \gamma G(u)+b_T+A_T(u)+
                         \int_{u_0}^u K_T(u,t)G(t)\,dt,             \tag{4}
\]
with common $\gamma$ after selection, $b_T$ a constant and
\[
                     \|A_T\|+\|K_T\|=O_\epsilon(n e^{-2\epsilon n})
\]
on normalized disks of radius $4$. In changing the lower limit from the boundary to $u_0$, use NBC41-02 (1) at $m=1$ on the original path segment. In the normalized variable the analytic moments of the centered trace are bounded by $(1/32)^{l+1}$, and the additional constant input has an elementary primitive. Cauchy summation on the larger disk proves that this recentering costs only a fixed multiple of the same small bound. The formula holds throughout $W_4$ in normalized coordinates by analytic continuation, since the ordinary lower limit now lies inside.

Write $p(u)=(P(x+ru)-x)/r$. Equate (4) for $T$ at $u$ with (4) for $T_0$ at $p(u)$. At $u_0$ the difference of the constants $b_T-b_{T_0}$ is $O_\epsilon(n e^{-2\epsilon n})$ by closeness to the identity and the Cauchy derivative bound on the fixed smaller disk of $G$ from §2. In the integral on the $T_0$ side integrate first to $p(u_0)$ within that disk, at the same cost, then substitute $t=p(v)$ in the remaining integral. The resulting equation for $G(p(u))$ in terms of $G(u)$ has leading coefficient one and a self-kernel and other analytic terms of size $O_\epsilon(n e^{-2\epsilon n})$. Inverting this Volterra operator as in NBC41-03 gives (2) on the unit disks with the asserted bounds for large $n$. All changes of path here take place in the appropriate simply connected components or in the analytic kernel variables.

The obstruction is local in the shrinking radii $r$. The fact that many nearby returns exist on one such disk does not show that their normalized differences converge to nonzero analytic generators on a fixed disk, or that all words arising by further composition are charged steps. This prevents a conclusion from (2) alone. A further argument showing that the actual physical germ cannot support this many small returns would yield the integrated bound on the stated finite-limit through part. This test does not assert a global estimate on non-through contacts or on unmatched projections.

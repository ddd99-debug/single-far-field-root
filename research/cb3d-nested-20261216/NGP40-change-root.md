# NGP40-03. A quantitative rerooting criterion for summing the diagram bound

Use the path measures in NGP40-01. The vertices are two copies of the actual $X$ terminal germs, with vertex measure $\beta=2\pi(P_{o,x}+P_{o,y})$ of total mass $4\pi$. As there, this notation refers to integrating measurable functions invariant under shortening, without a standard quotient assumption. A spherical or conformal time change on a genuine tail is retained on each incidence.

Assume on the part to be tested that every joint edge has two positive prices and every ordinary mark has one positive price. They give decompositions of their measures as in (3) of NGP40-01. Repetitions can be combined if the grouped edge has the same two ends and total prices at most one at each. Assume measurable correspondence of incidences, every finite diagram of actual terminal germs obeying
\[
                         e+m\le 2n-1                             \tag{1}
\]
for $n>0$, with $e$ edges and $m$ marks. Null exceptions may be discarded with saturation. For instance this is a hypothesis on the applicability of N256, not a statement that every physical terminal is covered by that theorem. Each incidence has price $0<r_e(v)\le1$. Write $Q$ for total charge of the diagram, each edge counted once by either endpoint and each mark once. The hypotheses include integrability of the total charge.

For a connected pair of vertices define
\[
 w(v,u)=\prod_{e=(i,j):\,v\leadsto u}\frac{r_e(i)}{r_e(j)},\quad
 W_n(v)=\sum_{d(v,u)\le n}w(v,u),\qquad
 Z_\epsilon(v)=\sum_u e^{-\epsilon d(v,u)}w(v,u).                    \tag{2}
\]
Here $d$ is ordinary undirected graph distance, and $w(v,v)=1$. The weight uses each **distinct vertex**, not each word to it.

For every $\epsilon\ge0$ on a union of components where $Z_\epsilon(v)<\infty$ almost surely, the following estimate holds with both measures restricted there:
\[
   \frac{2}{1+e^\epsilon}Q
       \ \le\ 2|\beta|-\int \sup_u
                         \frac{e^{-\epsilon d(v,u)}}{Z_\epsilon(u)}
                                         \,d\beta(v).                \tag{3}
\]
In particular if all $W_n$ are finite and their exponential growth rate is zero almost everywhere, $Q\le2|\beta|$ by taking $\epsilon\downarrow0$. A positive-measure part with $Z_0<\infty$ gives a strict discount on that part, even for infinite components. On that part the integral in (3) at zero is exactly
\[
                 \int\frac{\sup_u w(v,u)}
                            {\sum_u w(v,u)}\,d\beta(v)>0
\]
if the part has positive measure. One can also apply the argument on increasing positive-edge subdiagrams exhausting the charge, with a uniform discount when available.

## 1. Exact rerooting

The transfer of the same edge measure to both endpoints says, for arbitrary nonnegative tests of directed incidences,
\[
 \int\sum_{e=(v,u)}\frac{r_e(v)}{r_e(u)}F(v,e,u)\,d\beta(v)
   =\int\sum_{e=(v,u)} F(v,e,u)\,d\beta(u).
 \tag{4}
\]
In particular a null set of vertices has null saturation. The lists are countable by NGP40-01 and become locally finite on cutting both prices below at $1/j$, up to a null saturated set. Successive application of (4) gives the same identity on paths of any fixed length, with the product of the weights. This follows by summing the remaining suffix at the first end, applying (4), then summing the incoming prefix at the new end in the next application. Tests may involve the full finite path.

Apply this to loops at a vertex, restricting prices as above and restricting to at most $l$ such loops there. The loops counted at the initial and at the final vertex are identical, with the same ordering of their directed edges. Testing separately where the product exceeds one and where it is below one proves that it is one almost surely. Let $l,j$ and the length run through the positive integers. Concatenating two paths with the same endpoints and reversing one now proves path independence in (2). This argument concerns actual terminal germs, not merely two equal limiting projected coordinate values. Equality of terminal germs can be tested on a countable family of final segments in remaining time.

Consequently the path identity gives
\[
 \int\sum_u w(v,u)F(v,u)\,d\beta(v)=
                \int\sum_v F(v,u)\,d\beta(u)                        \tag{5}
\]
over connected vertices. Indeed first restrict the graph by the price cutoff and take pairs at bounded distance, dividing by the finite number of eligible paths of bounded length between the given pair. Increase both cutoffs. The tests use no selection of a distinguished point on a whole infinite component. In particular all sums over distinct vertices can be defined by countable word lists with duplicate endpoint tests. Paths matching only a prescribed terminal angle, without matching the projected tail, need not obey (4).

## 2. Payment to roots with overlap

At vertex $u$ use the probability distribution on roots $v$
\[
 p_u(v)=\frac{w(u,v)e^{-\epsilon d(u,v)}}{Z_\epsilon(u)}.
\]
For adjacent $u,u'$ the ratios $p_u(v)/p_{u'}(v)$ over all $v$ lie in an interval with upper to lower ratio at most $e^{2\epsilon}$. The relative weights in (2) have constant ratio and the distances change by at most one. Thus
\[
                       \sum_v\min(p_u(v),p_{u'}(v))
                              \ge\frac2{1+e^\epsilon}.               \tag{6}
\]
For example, if the likelihood ratio ranges from $a\le1$ to $b\ge1$, the deficit from one is at most $(1-a)(b-1)/(b-a)$ by linear interpolation of the convex positive part. Under $b/a\le e^{2\epsilon}$ this is at most $(e^\epsilon-1)/(e^\epsilon+1)$ by elementary maximization, with equality at $a=e^{-\epsilon}, b=e^\epsilon$. Constant ratio one gives the claim directly.

Give a mark at $u$ its full distribution $p_u$, and an edge its common subdistribution $\min(p_u,p_{u'})$. Count each undirected edge by half from both ends. Reroot these payments by (5). At a fixed root $v$ put
\[
                 b_v(u)=w(v,u)p_u(v)=
                              e^{-\epsilon d(v,u)}/Z_\epsilon(u).
\]
The incoming amount from a mark is at most $b_v(u)$. An edge contributes
\[
  w(v,u)r_e(u)\min(p_u(v),p_{u'}(v))
                 \le\min(b_v(u),b_v(u')) .
\]
The two half payments give exactly the stated left side since $w(v,u)r_e(u)=w(v,u')r_e(u')$. By (5),
\[
                       \int\sum_u b_v(u)\,d\beta(v)=|\beta|.
\]
Hence almost surely there are only finitely many vertices above any fixed positive $b_v$ level. Integrating (1) over these levels bounds the total received at $v$ by $2\sum_u b_v(u)-\sup_u b_v(u)$. If a finite vertex set had infinitely many eligible edges, (1) on finite sublists would already be violated. Integrate in $v$ and use (6) to get (3).

## 3. Scope for the actual experiment

If the full compact-source exhaustion is used, the positive-price increments can be taken in order: $v$ increases, hence so do its terminal prices wherever the comparison applies. A fixed pair of positive endpoints has relative weight $\lim g_{\rm target}/g_{\rm source}$ independent of the source restriction. Alternatively one may apply (3) separately to each compact choice and then take the supremum. For a contradiction when the physical lower bound is $8\pi$, a discount **uniform in this exhaustion** is needed, or the theorem must apply to the limit diagram. When $p_E>0$, compare instead with $8\pi-4\pi p_E$ from NGR-1. This requires a correspondingly greater discount. No discount for exterior visits has been inserted in (3) without hypothesis.

The argument can be read in a more general form: any probabilities on the countable component with overlap at least $1-\delta$ on each edge give the left coefficient $1-\delta$, with $b_v(u)=w(v,u)p_u(v)$ on the right. Summing sparse finite inequalities on the original graph without such a step is invalid. The proper annuli of NGP40-02 with $m>2$ already violate that conclusion. In particular, that model cannot satisfy subexponential growth of the distinct weighted vertices almost everywhere. The calculation neither rules out exponential growth on a genuine terminal configuration nor proves that a positive price is always present on both sides. These are additional mathematical conditions, not physical assumptions on an obstacle.

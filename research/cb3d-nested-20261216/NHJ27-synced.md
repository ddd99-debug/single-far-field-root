# NHJ27. A high root at a separated joint first stop of any fixed finite diagram

Use NHJ27-clocks, NHJ27-mass and the actual one-puncture meridian equation. Start with any **fixed finite** connected marked graph of N185 on a common germ, with distinct vertices as analytic coordinate germs. Denote one chosen vertex by $b$. There is no requirement that the physical real germs share a real point. The growth union in NHJ27-mass supplies the additional high labels over the $b$ projection. No fixed additional label is presumed high.

For arbitrarily large levels and on events of probability at least $c f_n/\log n$, stop when any vertex first encounters $K_n$ of the fixed short test. At that same stop the following hold.

1. Every vertex $x$ is exterior to or on $K_n$, $g_n(x)\le C n^{-1/2}$, and $J(x)/e^n=1+O(n^{-c_1})$. All distinct vertices have distance at least $\ell_n n^{-1/2000}$.
2. At each edge $(x,y)$, both physical signs satisfy
\[
                 Z_j(x,1)^2+Z_j(y,1)^2=O(e^{2n}n^{-c_1}).
\]
The squares admit either radial determination, with the marks kept in the original equations. Some one sign is large throughout the graph, with anchored modulus $(1+O(n^{-c_1}))e^n$.
3. Over the actual chosen vertex $b$ **at that stop** there is a marked height $a$ with $|a|\le (M+1)n$, $k|\Im a|/2=n+o(n)$. It is the only marked height over $b$ above any fixed positive multiple of $n$, for sufficiently large selected levels. The same linear bound on the cone price $\lambda_*$ holds at all vertices.

In particular, an arbitrarily prescribed finite list of low neighbors can be included without a close hit or a loss behind a deeper threshold. The additional high marker comes from the full union and may vary with the event and level. Nothing here implies that any other designated vertex has a high marker at the same stop.

## Fixed short tests in the two-end estimate

We justify using N183 and N185 at the same $K_n$ as NHJ27-mass. Keep the fixed test annulus $1\le |T|\le2$ but continue the **comparison** annulus out to $R=n^{1/100}$. The only change needed in the rectangular estimate is control of the two anchor legs, and comparison of their endpoint values to $J$.

With the conformal map of N183 and its good bent radial arcs, write $x=\Phi(v)$ along any such arc. For $|v|\le1-h_0$, $h_0=n^{-1/2}$, and $|x|\le R$, the fixed test satisfies $J(x)\le \exp(n-c n^{1/2}/D_n)$ by harmonic interpolation, with an elementary fixed-annulus bound away from zero. On $1\le |T|\le R$ the desired early bound for $Z_j(x,T)$ follows as well. Where $|x|\ge1/8$ the actual expansion R2243 costs $O(R+\log R)$ in the log since both reciprocal arguments are bounded. On the last path portion where $|x|\le1/8$, propagate the identity of N187
\[
          \partial_x (Z_j)_T=V(T-x)Z_j,\qquad
          Z_j(T,x)=Z_j(1,x)+\int_1^T (Z_j)_T(t,x)\,dt
\]
with compatible exchanged weighting. The coefficient is bounded on the enlarged $T$ strip. The length of the early arc is $O(R+\ell_n\log n)$ by N183 (4). Gronwall with operator norm $O(R)$ costs $\exp(O(R(R+\log n)))$, negligible compared to the attained exponential gap. The initial fixed-annulus bounds also apply to the derivative on this strip with margins. This gives the early bound $\exp(n-n^{2/5})$ for the full comparison and its derivative wherever needed off the diagonal.

The remaining arc after depth $h_0$ has length $O(\ell_n h_0^{1/4})$ by the good-cell bounds, and $|x|=O(\ell_n)$ there. Integrating the same equation gives
\[
               \sup |(Z_j)_T|
                     \le C(\exp(n-n^{2/5})+\ell_n h_0^{1/4}e^n)
\]
on the remaining part since $R\ell_n h_0^{1/4}=o(1)$. Thus the full comparison over both turns differs from its anchor by $O(e^n n^{-1/40})$. This also bounds the entire remaining legs by $2e^n$. The normalization of the weight in this calculation is continuous on the test strip; the interchange of the two true coordinates is the one in N183. No diagonal pole in the differentiated equation is crossed in the small-$x$ part.

The rest of the proof of N183 (6),(7) and its finite graph extension N185 now applies verbatim to the fixed short test, with only a harmless factor 2 in the later bounds. For clarity, on every edge with physical separation $\ge\ell_n n^{-1/2000}$, the early coefficient integral is $O((R+\log n)^2)$ and the later one $O(n^{-1/40})$. Hence the joint zero forces the opposite squared anchored values. Starting at a contacting vertex and applying the comparison through the finite graph gives the first two assertions. The angular cell errors have probability $O(n^{-c_2})$. The chance that any coordinate reaches $R/2$ before first stop is $O(D_n/\log n)$ by the Green test and the chance of any two distinct coordinates failing separation before the temporary stop is $O(D_n/\log n)$ by the logarithmic estimate of N185. These costs are for a fixed graph and a starting chart with all initial coordinates bounded away from zero and all pairwise differences bounded below. In particular they are $o(q_N)$ by (2) of NHJ27-clocks, unlike an argument using only a starting event of order $1/\log n$.

## Transporting the high label back to the joint stop

For definiteness choose a small ordinary starting disk on the $b$ projection of the fixed graph, with compact closure in a regular chart and the initial separations just specified. Use a smooth starting distribution on this disk. It is dominated by a constant times a smooth radial starting distribution on a fixed punctured annulus. The clock proof in NHJ27-clocks works unchanged with this latter annulus instead of $1<|b|<2$: all active $b$ lie strictly inside it for large $N$. Thus all the upper bounds on discarded counts and paths in NHJ27-mass also apply to the disk start. The lower bound on the terminal expected count remains true since harmonic measure at each point of this fixed disk is uniformly comparable with $\omega_n$, by the disk Poisson kernel and N183 (4). The same N201 conclusion therefore gives events as in NHJ27-mass of probability $\ge c q_N$ on average over the block.

Follow the diagram over this same $b$ path. The first graph stop $\tau$ comes no later than $\tau_n$ for $b$. All individual projections have ordinary Brownian paths up to time change; this applies also to other vertices reached through a spanning tree by continuation of the fixed germs. If the designated projection stays in a compact punctured annulus, each next height is bounded by R2243, cannot reach zero by polarity, and continuation across a finite potential loss follows by compact normalization as in N185. Apply this along the finite path, or stop first on a compact exhaustion.

After removing the exceptional events above, $J(b(\tau))\ge(1-O(n^{-c_1}))e^n$. It follows that $\tau_{n-h}\le \tau\le\tau_n$ for $h=\lfloor N^{3/4}\rfloor$. The actual label of NHJ27-mass has the path property (5) throughout this interval. Its value transported to $\tau$ therefore satisfies the claimed large-height bounds, regardless of which vertex contacted first.

Finally the good radial paths to all the endpoint values give $\lambda_*\le C n$ even for a noncontacting vertex. Indeed their total length after entry below $1/8$ is $O(1+\ell_n\log n)$ to the early cutoff and $O(\ell_n h_0^{1/4})$ thereafter. Along them $J\le e^n$. The same analytic propagator with bound $\exp(C\sqrt T)$ as in (6) of NHJ27-mass now controls the scattered derivative on every dyadic strip by $n+C\sqrt{|t|}+C\log(e n|t|)$ in the logarithm. The initial data for the last $1/8$ entry lie on a fixed compact annulus. Thus N196 and N201 apply also to the transported label at $\tau$. Selecting deterministic levels from the positive average proves the result.

All conclusions concern a fixed finite graph. One cannot add the high label as a vertex to the *original fixed graph* in N185, since its starting germ is selected from all labels in the count argument. The logarithmic loss was absorbed only for the initially fixed vertices.

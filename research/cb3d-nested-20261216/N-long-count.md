# N446. A long low descent and exponentially few short hits with too few high incidences

Keep the N442 setting. At the first short contact $S_n$ of the pole motion, for some fixed $\Delta,c,C>0$, **without an upper depth cutoff**, the following holds.

1. Except with probability $C e^{-cn}$, every low parent at generations $0,\ldots,\lfloor\Delta n\rfloor-1$ has at least $d-1$ low children. In the terminology of NHI50-1 these are exactly the children of physical modulus $\le1$, all of them in the half-collar. Every low descendant through that depth has short log $n+O(e^{-cn})$.
2. For $1\le j\le\lfloor\Delta n\rfloor$, except for hit probability $\le C e^{-c j}$ there is a low word of length $j$ with at least $c j$ parents having a high child. Marks here are high incidences at this same instant, not ordinary terminal marks. All probabilities are unconditional, including the hit.

## 1. Uniform tests in a pressure band

Use the compact cut launches and the one first upper stop through level $\lfloor\Delta n\rfloor+1$ of NEE51-6 §§1–2. They also work for a root started on a fixed near-boundary circle with all its initial outputs compact, and stopped at its first collar departure. For this version launch descendants immediately if in a half-collar, otherwise at the half-collar cut, continuing until its full cut or earlier loss. The immediate launches can continue only a bounded number of generations by expansion and compactness of the starting circle. Constants for this initial part may depend on that circle. The exponential rate and allowable $\Delta$ can be fixed independently of such a fixed circle: in the stopped estimates compact starting distances and densities only affect fixed prefactors and the initial bounded log, and the bound on expected launch count afterwards is $C C_2^j$. More directly, one may fix the circle by the harmonic comparisons of §3 first, and then take all small exponents.

Take a root upper threshold $l\in[n-1,n]$. At any tested stopping time up to the first root reach of $l$ or earlier killing, use all currently tracked active pairs. The first global upper violation of $(1+\eta)n$ is excluded as in NEE51-6 by the upward bounded transfer. At an observation with a parent of short log at least $n-3$, and any output of modulus $\le1$, the absolute difference of short amplitudes is $\le C e^{(1-\kappa)n}$ for fixed $\kappa>0$, except for exponentially small probability per launch. The reverse estimate from a child in this short range to its active parent holds as well. Use (2) of NEE51-6, with the harmless fixed change in lower log threshold.

To ensure at most one high child without any depth cap, apply the proof of NLG49-6 §1 at the present observation in the common $(1+2\eta)n$ chart exactly as in NHI50-1 §4. In detail the length to the parent from modulus 2 is $\le C(1+\sqrt n)$ off an exponentially small error by N444 §2, also at this stop. The two ordered integrals and compact-source bound for the cosine give log area-test cost at most
\[
 C(1+n+(1+\sqrt n)R^{1/3})\le C'R,\qquad R\ge n,
\]
using the full short history upper estimate, at both determinations. Thus for $R=\max(n,Q_1)$ the product estimate NLS45-09 gives $Q_1Q_2\le C R$ and hence $Q_2\le C'\sqrt n$. The bounded high test of NEE51-6 §3 excludes every output of modulus in $(1,C'\sqrt n]$ with the same exponential exception form. Its log cost before the terminal piece is $\le C(1+\gamma n)+o(n)$, incompatible with the weighted unit plane at an actual such zero of a high-pressure parent. These estimates do not require that the parent be at its own first hit.

Sum over the expected launches, taking $\Delta$ small enough for the exponential savings. The losses on a word of length $O(n)$ add in absolute amplitude, so at the first root contact, and at any tested stop with root log $\ge l-1/2$, all low amplitudes are within $e^{(1-\kappa')n}$ of the root, $\kappa'>0$. Every such child is indeed tracked, since a child of modulus $\le1$ must be in its half-collar by this estimate, and its ancestors likewise. This proves part 1. We can also require that **throughout** a given connected interval with root log between $l-1/2$ and $l$, the low tree has constant incidence counts by continuation. In fact a change needs a first crossing of $t=b_0$ or $b_0/2$ for an output of an active low parent. At such a crossing the child is bounded with bounded short log, contrary to the previous comparison at that stop. To avoid selecting an interval with future information, test the first occurrence, before termination, of any collar-cut value on a path whose previous positions are in the closed half-collar, with root log in the closed band. All earlier positions on that path are bounded and transfer up to the crossing. Allow the full collar for the previous positions with a closed cut strictly between its two cuts if needed, or test first the half-collar boundary. Finitely many tracked paths are continuous up to their cuts; use localization before outer death and the closed-test stopping rule. The same proof at the stops of interest excludes any output between the two cuts. This permits the constant-count comparison between any two such observed endpoints if the root stayed in the band, without counting its number of returns to the band.

## 2. Transmission with exponentially small price decrement

Put $R_0=1$ and $R_j(X)=d^{-1}\sum_{Y\text{ in collar}}R_{j-1}(Y)$ on the collar, zero outside for $j\ge1$, as in NHI50-2. Let $p_l^j$ be its expected value at the first full marginal contact with level $l$, zero on failure. Thus $0\le p_l^j\le p_l$. Choose $\epsilon=e^{-a n}$ with $0<a<\kappa'/4$. Start $X$ on a fixed circle $|X|=R$ near 1, with active outputs $Y$, and stop at $\tau$, the inner cut or root death. Write $I$ for the inner cut event. Let $S$ denote the root first hit of $l$, and $S'$ for an initial output the first reach of $l-\epsilon$ by that output on its tracked motion from the start.

If $S<\tau$ and this child is low there, then $S'<S$ off exponential errors. At $S'$ before $S$ the root has short value at least $l-2\epsilon$ by upward transfer of §1. The chance that it now reaches $l-1/2$ before $l$ or earlier killing is at most $4\epsilon$. Indeed $l-f$ is nonnegative superharmonic in the intervening band by the actual short logarithms, which are a local maximum over the compact tests on the two turns. Apply optional sampling and localization from $S'$ without conditioning on the subsequent root hit. Thus off an exponentially small probability the low tree on this child, including $R_{j-1}$, is unchanged by continuation to $S$ on the indicated event. Only the $d$ initial children need this comparison. In particular it does not condition a lifted trajectory on its retrospectively chosen winning descendant.

Fix a compact disk $K$ with $|M\cap\{b\in K\}|>0$, where $M,b$ are the ordinary marks and their interior outputs of NLG49-1. At these starts we have
\[
\begin{split}
 p_l^j(X)\le {}&
 {\bf E}[1_I p_l^j(X_\tau)]+\frac1d\sum_Y p_{l-\epsilon}^{j-1}(Y)
       +C e^{-c n}\\
 &-\frac1d\sum_Y{\bf E}\big[1_{I^c}1_{\{Y_\tau\in K\}}
           1_{\{\text{no earlier }Y\text{ hit of }l-\epsilon\}}
                             p_{l-\epsilon}^{j-1}(Y_\tau)\big].       \tag{1}
\end{split}
\]
Indeed upper bound the root contribution before $\tau$ by the actual $R_{j-1}$ values at those $S'<\tau$, using nonnegativity to keep even the children later unneeded. For each child remove at least the displayed cost from its full marginal expectation: after no earlier hit this expectation from $Y_\tau$ is supplied by marginal completion, disjoint from preterminal hits. The remaining root contribution costs at most the indicated inner correction. This is the stopped, finite-threshold version of the comparison in NHI50-2. Branch values on compact prefixes are polar; one can integrate over the starting circle avoiding any exceptional choices of the finite diagrams.

## 3. Uniform contraction on one interior circle

Use $w$ of N283, N293 §4, normalized relative to angular probability length $d\ell$, analytic, positive and bounded above and below. Write $L(p)=\int w(\xi)p(R\xi)d\ell(\xi)$. Every $p=p_l^j$ or $p_{l-\epsilon}^{j-1}$ in (1) is nonnegative harmonic on the disk of radius $r_n=1-e^{-a' n}$ with some $a'>0$, uniformly for the indicated thresholds. This follows by first stopping in a ball strictly before the contact region, using polynomial pressure. Choose $a'$ small enough for harmonicity on a neighborhood of the closed disk. Hence $L(p)\asymp p(0)$ with constants independent of fixed $R$ for large $n$.

The first term in (1) integrated against $w$ costs at most $C(1-R)p_l^j(0)$, by annular exit and compact Harnack. The subtraction has integrated value at least $c_0 p_{l-\epsilon}^{j-1}(0)$ with $c_0>0$ independent of $R$ sufficiently near 1. In fact compact Harnack gives the lower bound at every arrival in $K$. The averaged number of these arrivals is bounded below by the ordinary angular length in the choice of $K$, times the radial annular outer-exit probability and $\min w$, by N281 and the genuine outer list. The exclusions for an earlier hit cost $o_R(1)$ in probability, uniformly for fixed $R$ by (2) of N442 on its compact initial output set.

For the positive output term with $p=p_{l-\epsilon}^{j-1}$,
\[
   \int w(\xi)\frac1d\sum_{Y(R\xi)}p(Y)\,d\ell(\xi)
             \le L(p)+C(1-R)p(0)+C_R e^{-a'n}.                     \tag{2}
\]
To see this, replace $p$ at these points and at the input circle by $H(z)=p(r_n z)$ at cost $C_R e^{-a'n}$ by the compact gradient estimate for $0\le p\le1$. Now $H$ is harmonic through the unit circle. The output mean $D_H$ is nonnegative harmonic in the collar, bounded for this $H$, with outer values given by the actual limiting lists. Stationarity gives equality of its outer integral against $w$ and that of $H$ (Poisson restart at interior arrivals). Both functions have outer mass $\le C H(0)$ since $\min w>0$. On a fixed inner circle in the collar both are bounded by $C H(0)$ by Harnack. Thus for either one, pairing against $w$ on radius $R$ changes the outer integral by at most $C(1-R)H(0)$. Indeed extend the outer data by disk Poisson to that radius, with error on $w$ of order $1-R$ in sup norm by smoothness, and bound the annular inner correction by inner exit probability times the inner supremum of the difference. This proves (2).

Fix $R$ sufficiently near one, absorbing the two $O(1-R)$ errors against the lower bound on the subtraction. We get constants $\theta<1$, $c>0$ such that
\[
                    L(p_l^j)\le \theta L(p_{l-\epsilon}^{j-1})
                                           +C e^{-cn}.              \tag{3}
\]
No monotonicity of the spatially weighted probabilities in $l$ is used. Iterate from $l=n$ for $j\le\Delta n$, with all intermediate levels in $[n-1,n]$. This gives $p_n^j(0)\le C e^{-c_1 j}$ for some $c_1>0$. On a good tree where every length-$j$ low path has at most $b j$ parents losing a high child, $R_j\ge((d-1)/d)^{b j}$ by uniform choices among the low children as in NHI50-2 §4. Choose $b$ small, proving part 2. The argument estimates actual hits without dividing by any divergent integral. It gives no distributional independence between the many high incidences.

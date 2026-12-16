# NLD38-1. A switching charge after first entrance into the diagonal tube

Use N243, N245 and the fixed small exponent $\beta$ of NLR37-grid. This note treats actual near-diagonal competition, including the dependence on the last selected level. It does not assume the equality of the two short-test magnitudes at a close zero. All estimates below apply at all sufficiently large $n$.

Write $X$ for the projection making the first combined decision at level $u$ of one sign $j$, $Y$ for the other, and $v$ for the opposing level. Interchange names and signs for the other possibilities. For a planar point put
\[
 A_j(q)=\{a_j\ge q\}\cup\{0\}\cup\{p_j\ge q\},\qquad
 W_{q,v}(z)=\Pr_z\{\text{hit }A_{-j}(v)\text{ before }A_j(q)\}.
\]
Use the same tie conventions throughout. Only the first hits from the initial points and from surviving paths enter. The zero adjoined to the short compactum is polar. We keep the actual short tests in this notation, rather than assigning gates in filled holes. The short compactum of each sign is a continuum containing zero by the subharmonic maximum principle as in NLG37-low. To see this for the closed superlevel itself, use components of the strict superlevel at threshold $q-\delta$ in the small punctured disk. Each has closure meeting zero by the maximum principle and the lower bound on the threshold compared with the outer boundary maximum. Add zero, take closure of the union, and then intersect as $\delta\downarrow0$. The real cutoff on the logarithm is identically one wherever the level can be attained.

Denote by $L^{X,j}_n$ the contribution in this orientation to $L_n$ of N245. Thus the initial decision is a short hit by $X$, with $|Y|\le1$, $|X-Y|<n^{-\beta}$ there, and $Y$ wins the opposing decision at its own clock. All charges below use the same normalization as $L_n$, namely $du\,dv/n$ against the finite positive starting law on the square, not just probability without the extra factor $n$.

## Tube and shifts

Use a single genuine joint motion for the whole square until $T_*$, the first combined decision at the common higher threshold $3n$ for any projection and sign. Afterwards, when needed, complete the two planar coordinates by Brownian motions. This is permitted exactly as for the strip stop of N243. Up to $T_*$ neither coordinate can have hit the common short compactum $K_{3n}$. All comparisons of marginal winners with N245 are unchanged, since once one winner is known the other projection has the ordinary continuation law. Let $\tau$ be the first time $|X-Y|\le n^{-\beta}$ by $T_*$, infinite on failure. It is the same time for **all** $u,v$. For some constant $C$,
\[
                p_n=\Pr\{\tau<\infty\}
                   \le C\frac{1+\log(1/\operatorname{cap}K_{3n})}{\log n}
                     =o(1).                                        \tag{1}
\]
Indeed $\log|X-Y|$ is subharmonic up to stopping and its negative part at $\tau$ costs at least $\beta\log n$. The positive part at any earlier stopping time is bounded by $C+g_{3n}(X)+g_{3n}(Y)$ by the exterior expansion, where $g_{3n}$ is the Green function of the common compactum. The nonnegative harmonic terms have expectation at most their starting expectation. Use compact exhaustion and the tube stop, then Fatou on the probability of entering the tube. More explicitly one can count a path upon its entry at any compact stop and let exhaustions increase, since the terminal points before or at $T_*$ are finite and nonzero almost surely. A start already in the tube also satisfies the required negative bound. The initial log absolute difference is integrable under the two smooth bounded-density real starts: $X-Y=2i\Im X$, with a simple zero in arclength at each real-axis pole. This proves (1).

For $1\le A\le n/4$ first delete the part of $L_n^{X,j}$ on which
* $X$ fails to win the same sign with level raised to $u+2A$, or
* $Y$ fails to win the opposing sign when its $j$ gate is lowered to $u-2A$.

These deletions cost at most $4 A p_n$. For each path and fixed $v$, each projection has an interval of levels on which $j$ wins. This follows directly by using its $j$ record by its **own** first opposing decision. Changing that threshold by $2A$ can switch winners on a set of length at most $2A$. The tube event is common and independent of the choice of levels in this pathwise counting sense. This uses no statistical independence. In particular ties of threshold times do not matter in this integration.

## A comparison allowing corners and fillings

Let $\Omega=\mathbb C\setminus A_j(u+2A)$. Say that a chain with at most $m$ steps joins $x$ to $y$ if there are $x=x_0,\ldots,x_m=y$ in $\Omega$ with
\[
      |x_{i+1}-x_i|<\tfrac1{16}\operatorname{dist}(x_i,\mathbb C\setminus\Omega).
\]
Repeat vertices if needed. Then
\[
          W_{u-2A,v}(y)\le W_{u+2A,v}(y)
                    \le C_0^m W_{u+2A,v}(x)                          \tag{2}
\]
for an absolute $C_0$. Indeed take a point $x_i$ and set $r=\operatorname{dist}(x_i,A_j(u+2A))/16$. If the opposing target misses the disk of radius $2r$, the comparison follows by positive harmonic Harnack in that disk. Otherwise the opposing continuum or half-plane meeting the disk extends outside the disk of radius $8r$, since its short continuum contains zero and $|x_i|\ge16r$. Starting at $x_i$ there is an absolute positive chance of making a winding subloop about $x_i$ in the annulus between $2r$ and $8r$ before leaving the disk of radius $8r$. Such a subloop meets any connected set crossing the annulus, and no same-sign target is possible in this disk. This is the scaled Brownian loop bound used in NLG37-low (a fixed finite chain of open tubes forcing a transverse self-crossing and one winding suffices). Hence $W_{u+2A,v}(x_i)$ is bounded below absolutely, which also proves the step of (2). No boundary differentiability or comparison across a screened prime end is used.

One may require a strict chain as written, since this is an open condition on the two points and the level; the open short sublevel varies by a continuous test away from zero. For a hitting-time argument use its closure, with the chain steps relaxed to $1/12$ while the endpoints are away from $A_j(u+2A)$. At fixed initial point the intermediate vertices then stay in compact subsets of the domain locally in that initial point: distance to the forbidden set changes by at most a fixed fraction at each of the at most $m$ steps. The proof using Harnack works unchanged for the relaxed constant. One may instead stop at the first rational-grid observation of a strict chain, refining the time grid. A strict chain strictly before all stopping boundaries is eventually seen by continuity.

## A whole interval of joint motion

For the event under study write $t_0$ for the later of $\tau$ and the first $j$ hit at $u-A$ by $X$. This time is at most the first decision under study. Keep only paths where the comparisons are still alive at $t_0$. Look from $t_0$ until the first of

* the $X$ hit of $A_j(u+A)$,
* either hit of the opposite target $A_{-j}(v)$,
* the $Y$ hit of $A_j(u-2A)$.

One can stop earlier at $T_*$ without changing this interval on the retained event. Call the right endpoint $t_1$. The interval includes the right-hand side immediately after the first $j$ decision at $u$, apart from ties of that decision with the opposing one. A tie with an opposite decision has zero weight in the square integration. If a path ever admits the chain (2) at a time $[t_0,t_1)$, its contribution to $L_n^{X,j}$, after the two deletions, is at most
\[
                            3 C_0^m A p_n .                          \tag{3}
\]

In fact stop at the first such observation as above, requiring $\tau$ already reached, both opposing targets still unhit, $X$ already having attained $u-A$ but not $u+A$, and the $Y$ lower gate unhit. The first-decision order and subsequent winner information are **not** imposed in defining this stopping time. From that time the conditional probability that $Y$ actually wins the opposing gate at the lowered threshold pair is $W_{u-2A,v}(Y)$. By (2) its contribution is bounded by $C_0^m$ times the conditional probability that $X$ wins the opposing gate at the raised threshold pair. On the latter event $X$ won $j$ at $u-A$ and lost it at $u+2A$. The set of such $u$ at each $v$ and on each extended path has length at most $3A$, and $\tau$ has occurred. This proves (3) by integration. Passing from deterministic time grids uses the strict-chain observation and Fatou's lemma.

The same proof using just the first decision at $u$ as the comparison stop suffices for the static form of (3). The interval needs no prior estimate on the length of joint continuation in either planar clock.

### Consequences

For any slowly increasing $m=m_n$ and $A=A_n$ with $C_0^m A p_n=o(1)$, including some choices tending to infinity in both parameters, the contribution of a chain through that many steps at **any** of the indicated times is $o(1)$. In particular on the rest, at the first decision and throughout $[t_0,t_1)$, the intrinsic distance measured by $\int |dz|/\operatorname{dist}(z,A_j(u+2A))$ tends uniformly to infinity. For a path of bounded such length, dividing it into successive portions of sufficiently small fixed intrinsic length would give a bounded chain by the elementary Lipschitz bound on distance to a closed set.

At the initial short decision this forces, for each fixed $\delta>0$ and all sufficiently large $n$ on the rest,
\[
             \operatorname{dist}(x,A_j(u+2A))
                               \le (1+\delta)|x-y|.                 \tag{4}
\]
Otherwise even the straight segment from $x$ to $y$ has bounded intrinsic length. The nearby forbidden set in (4) must be the short compactum. This is not an $o(|x-y|)$ estimate. Also $Y$ has a true path from outside avoiding the lower short compactum at $u-2A$ up to its opposing hit on the retained event. Thus one cannot treat all near pairs as a single point of the same shifted domain for purposes of estimating the mismatch.

This uses the two simultaneous projections until the indicated shifted stops and the actual two signs. The argument is harmonic and does not identify the pure plane by itself. It does not contradict genuine mixed walls. The remaining case is long separation within the shifted domain in spite of small Euclidean distance and the genuine common zero constraint. No assertion about $H_n$ or the other alternatives in the general question is made.
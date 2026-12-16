# NSH26. The short-test contact controls all heights up to a logarithmic loss

Retain the actual setting of NSH26-visible and NSH26-neighbor, with a single fixed starting germ. For each $N$ define the tests $J$ of N183 with fixed $R=N^{1/100}$ and levels $N\le n\le2N$ (use these tests also at earlier levels). All estimates of N183 and NSH26-visible used here apply with this comparable fixed radius. Let $n$ be uniformly chosen in this integer interval independently of the motion. Write $L=\log N$.

There is an absolute $B>0$ such that, losing probability $o(1/\log N)$ for the full motion, the following assertion holds on the success events of NSH26-visible. Over the **very same** first $b$ contact at $K_n$ there is no joint height in
\[
                   1\le |t|\le T=N/L^{4B}.                           \tag{1}
\]
One does not enlarge the compactum to include these test heights. For each of the two signs the weighted **total** $Z_\sigma(t,b)$ on the two-turn strip at the contact is constant to absolute error $O(e^n/L^2)$ throughout (1), with the continued weights. At the growing sign its modulus is $(1+O(1/L^2))e^n$. 

In addition, one may demand for the chosen additional germ $y$ on the success event that
\[
            |y(v)|\le C N\log\log N \qquad(0\le v\le\tau_b).         \tag{2}
\]
Here the $y$ motion is continued after a possible earlier $y$ contact. Thus if this germ is in the second-large-label possibility of NSH26-neighbor, its endpoint size lies between $N/(\log N)^{4B}$ and $C N\log\log N$. There is still a joint success probability $\ge c/\log N$ with that note's alternatives. In particular one can use deterministic levels chosen from these blocks. The lower exclusion in (1) is simultaneous for **all** heights, whereas (2) is for the finite preselected list of continuations.

## A bound on every final interval of levels

Use the planar $b$ clock from the fixed start, continued as an ordinary motion if the prescribed $a$ lift is stopped early. Let $\tau_j$ be the first exit from $\{0<|b|<1/4,\ J(b)<e^j\}$, including an exit at the outer radius. The compactum $K_j$ is filled. On success until $\tau_n$ the path stays in $|b|<1/8$ and reaches the level from its exterior component, so $\tau_n$ is exactly the first $K_n$ contact. All the exit times below use levels $\ge N/2$ for large $N$. The fixed start is inside the open sets since its test log cost is $O(1+N^{1/100})$. The complementary condition for N139 follows from its sublevel argument for $J$.

Choose $B$ sufficiently large in terms of the positive exponent $\gamma$ in (1) of N139. Let $H$ be a power of 2 comparable to $N/L^{3B}$ and $d=L^{2B}/N$. For every dyadic $h$ from 1 up to $H$, require
\[
   \tau_n-\tau_{n-h}\le (hd)^2,\qquad
   \sup_{\tau_{n-h}\le v\le\tau_n}|b(v)-b(\tau_{n-h})|\le Lhd.         \tag{3}
\]
The first condition fails on average over $n$ with probability at most
$C[L^{-2B\gamma}+(1+\log N)h/N]$. Indeed apply N139 in each residue class modulo $h$ to consecutive sets in that class, using the preceding first level as initial set, with sequence length comparable to $N/h$ and time scale $hd$. The second condition costs at most an additional $C e^{-c L^2}$ by the Brownian maximum estimate after each corresponding restart. Summing over $O(\log N)$ dyadic values proves (3) outside an event of probability $o(1/\log N)$. Also require the clock before $\tau_n$ to be at most $N$, losing $O(1/N)$ by the containing disk.

## Forced equation and its propagation

Fix one sign and a common mark at $t=1$, with its continuous determination on the $b$ path. Put $\zeta=\log t$ on the fixed rectangle
\[
 -\log 2<\Re\zeta<\log T+\log 2,\qquad -1<\Im\zeta<4\pi+1 .
\]
This is a strip chart, so it is permissible to take several turns; the compact inner rectangle $0\le\Re\zeta\le\log T$, $0\le\Im\zeta\le4\pi$ suffices for all the marks. Define
\[
  F(t,b)=Z_\sigma(t,b)-Z_\sigma(1,b),\qquad
  (L_b f)(t)=\int_1^t V(x-b)f(x)\,dx,\qquad
             V(v)=-k^2/4+1/(4v^2).
\]
On either rectangle take paths going first along the unit circle and then radially. The operator has sup norm $\le C T$, is holomorphic in $b$ on $|b|<1/4$ and preserves holomorphic functions of $\zeta$. The physical weighted equation gives
\[
 dF=\big(L_b F+L_b{\bf1}\,Z_\sigma(1,b)\big)\,db .
\]
There is no derivative of the anchor in the equation for this difference. Let $W(b,b_0)$ be the fundamental operator of $\partial_b W=L_b W$ normalized to identity at $b_0$. The coefficients are single-valued on the entire disk regardless of monodromy of the data. The straight segment iteration gives
$\|W(b,b_0)^{\pm1}\|\le e^{CT|b-b_0|}$. These propagators on nested rectangles restrict compatibly by their path definition. On every path interval with initial point $b_0$ the forcing contribution in its initial frame is therefore the martingale integral
\[
  \int W(b_0,b)\,L_b{\bf1}\,Z_\sigma(1,b)\,db .                       \tag{4}
\]
This follows also by scalar Itô differentiation of the holomorphic product. The initial frame is chosen at an adapted stopping time. No propagator from an unknown terminal point occurs inside the stochastic integral.

## Bounds for the terminal sum

For $h=1,2,4,\ldots,H/2$ use the interval from $\tau_{n-2h}$ to $\tau_{n-h}$, and also the single last interval $\tau_{n-1}$ to $\tau_n$. Write $h=1$ for this last interval but drop the $-h$ in the forcing level there. In each interval choose its starting $b_0$ in (4) and if necessary truncate after clock $(2hd)^2$ or at displacement $2Lhd$. On (3) no earlier truncation is needed. Up to its end the anchor is bounded by $e^{n-h}$, respectively $e^n$ on the last interval. The expected squared $L^2(dA_\zeta)$ norm of (4) on the outer rectangle is at most
\[
          C L(Thd)^2 \exp(2(n-h)+C T Lhd),                            \tag{5}
\]
with the indicated last-interval modification, by Itô isometry and the area of the rectangle. One can first integrate on compact rectangles and use the bound on the full one. The integrals are holomorphic in $\zeta$ by the variation formula, so the area mean controls the inner supremum with a fixed constant. By Markov, simultaneously outside probability $O(L^{-5})$ after summation, each such supremum is at most $L^3$ times a constant times the square root of (5). Propagate to the terminal point using $W(b(\tau_n),b_0)$ **after** integration. The extra factor is at most $e^{C T Lhd}$. Because $TLhd=h L^{1-2B}$, the total terminal sum is bounded by
\[
        C e^n L^{7/2-2B}\left(1+\sum_{h\ge1}h e^{-h/2}\right)
                     =O(e^n/L^2).
\]
For the initial interval up to $\tau_{n-H}$ simply use the disk bound on $W^{\pm1}$, time cutoff $N$ and the forcing level $e^{n-H}$. The analogous terminal cost including both propagations is at most $N^{C_0}\exp(n-H+C T)$ outside probability $O(L^{-6})$. The initial $F$ itself after propagation has cost at most $N^{C_0}e^{C T}$ by the fixed-start expansion and the actual plane. Both errors are absorbed since $H/T\asymp L^B$. This proves the estimate for $F$. The short tests at $K_n$ already have maximum $e^n$ and are contained in (1). Thus the conclusion at the growing sign follows, including exclusion of any zero in (1).

## Preventing a faster horizontal escape of the second lift

During the whole successful path up to $\tau_b$ the running estimates of NSH26-visible give both scattered profiles an upper log bound $C N$ for $1\le |t|\le n^{9/8}$. At a joint height $y$ there, one of the plane signs has modulus at least $c\exp(k|\Im y|/2)$ after weighting, by $|b|\le1/8$ and $|y|\ge1$. Hence $|\Im y|\le C_1 N$ while $|y|\le n^{9/8}$, including the trivial case $|y|<1$. The fixed $y$ germ can be followed up to the contact since the compact $b$ trajectory stays away from zero at each fixed $N$ almost surely. Its own projected path is planar Brownian motion up to time change. To attain real modulus $C_2 N\log\log N$ in this strip before reaching a horizontal boundary costs at most $C_3\exp(-c C_2\log\log N)$. For example use the positive harmonic function $\cosh(\pi x/(4C_1N))\cos(\pi y_{\rm im}/(4C_1N))$ on the rectangle, with $x=\Re y$, $y_{\rm im}=\Im y$, and stop at its boundary. The rectangle fits inside the allowed cone for large $N$. Taking $C_2$ large gives the desired negligible error even before conditioning. This proves (2).

Thus a moving large second mark, when present, has the same logarithmic size as the first over the visible set. Neither (1) nor (2) controls the relative real displacement at order one. The small contact or close alternative of NSH26-neighbor is unchanged.

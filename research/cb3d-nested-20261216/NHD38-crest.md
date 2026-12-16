# NHD38-01. Charging a large growth defect at the preceding signed crest

Use N245 with $N=n=2^j$ on its selected blocks. Write $q=u_\sigma\in[N,2N]$ for the short threshold of a fixed sign and $v$ for the other threshold. Consider the event that the signed short hit at $X$ is the final decision at $S$ in that note, with $|Y_S|>1$. We estimate portions of
\[
       \left\langle\mathbf E\, (q-p(Y_S))_+\ \mathbf1_{\rm event}\right\rangle,
       \qquad p(y)=-\sigma k\Im y/2+\tfrac12\log N .
\]
The brackets average the two free thresholds. Use the absolute laws of the physical oval starts, with a fixed normalization if desired. This is a reduction in the one-puncture alternative, not a reduction of any other case to it.

Let $M=C_0 N\log N$ as in NHA37-displacement, increasing its fixed constant for the safety strip of N245. On $0<|b|<r_*$ use the actual price
\[
        P(b)=\log^+\big(N^{1/2}\|H_\sigma(t,b)\|_{L^4(1/4<|t|<10M)}\big)
\]
on both turns. The small physical disk is as in NHA37-displacement. Use dyadic $h$ starting with the least dyadic $h_0\ge(\log N)^{40}$ and ending with the greatest dyadic $\le N/16$. If $P(X_S)>q-h/4$ and $|X_S|<r_*$, let $I_h$ be the closed interval from the last passage of $P(X)=q-h/4$ in that disk to $S$. The price on the fixed entry circle is $o(N)$, so this interval exists. It is nested in $I_{2h}$.

Say that $h$ has low anchors when this interval exists and everywhere on it
\[
        p(Y)\le q-h,\qquad
        a_\sigma(X)\le q-h\ \text{at every time with } |Y|<1.         \tag{1}
\]
The following part of the defect has mean $o(1)$, **with the full instantaneous terminal weight**.

* The starting scale $h_0$ has low anchors.
* For the largest scale $h$ with low anchors, either it is the last allowable scale, or some time of $I_{2h}$ has $p(Y)>q-2h$.

The second condition is a previous crest on the real signed height. It need not be near the terminal value. No comparison of the terminal height with that previous crest is assumed. A preceding large $a_\sigma(X)$ while $Y$ is small may be a different source of the missing growth. That case is not covered by this assertion.

## 1. A compulsory movement and the size of its layer

Ignore an exceptional probability $O(N^{-6})$ for each of $O(\log N)$ scales. This costs $o(1)$ with the full weight since $|p|\le C N$. On the remaining paths the $Y$ coordinate stays below $M$ in modulus, the full two-sign price of NPA27-product stays below $C N$ in the indicated disk, and the good-path bounds in NHA37-displacement hold. These estimates apply with the new strip bound and stopping time. Indeed the short threshold vector is bounded above by $2N$, and each single projected path may be completed up to its short-union gate at $2N$ for the price bound. The strip cutoff at $3N$ replaces $2N$ only in the polynomial count of Brownian grid steps and in the choice of $C_0$ for the horizontal tail.

On a scale with (1), $|Y_S|>1$ and the prescribed plane give $P(X_S)\ge q-C\log\log N$ by the cone integration in NHA37-displacement. There is a subinterval of $I_h$ in which
\[
       q-h/4\le P(X)\le q,\qquad
       \operatorname{diam} X \ \ge\
       \rho_h:=\frac{c h\min(h,\sqrt N)}{N(\log N)^{10}}.              \tag{2}
\]
For precision, stop this subinterval at the first $P=q-h/30$ after the last $q-h/4$ passage. It lies in the open marked region $W$ of NHA37-displacement, since (1) supplies the two alternative anchors. The net increase is at least $h/5$. Sections 2–4 there prove (2) for **any stretch in this region** with that net increase. The good-circle construction and the simultaneous grid bounds in that proof apply without any future stopping-time selection of the endpoints. In particular no upper price hypothesis on the part of the path after that subinterval is needed. The estimate rules out $h>\sqrt N(\log N)^{11}$ already by the diameter of the small disk. It therefore also rules out reaching the last allowable scale.

Set
\[
 B_{q,h}=\{b:0<|b|<r_*,\ q-h/4\le P(b)\le q\},\qquad
 A_{q,h}=\operatorname{area}(B_{q,h}).
\]
For this fixed $N$ the price is independent of $q$, so
\[
                N^{-1}\int_N^{2N}A_{q,h}\,dq\le C h/N.               \tag{3}
\]
We will charge a previous stop by $O(h)$ times an angular probability. This requires controlling possible travel from the previous stop to (2).

## 2. The disk location of the earlier stop

Use the exterior disk of the **single** sign $K_q^\sigma$, writing $z=\Phi_q^{-1}(X)$, $g=-\log|z|$ and $D=D_{2N}$. Throughout $I_{2h}$,
\[
               g\le C D(h+U_q)/N                                    \tag{4}
\]
by NHA37-reverse (2), with $P\ge q-h/2$ and $C(\log N)^{16}\ll h$. The positive harmonic $U_q$ has boundary $p_*$-moment with block mean $o(1)$, $p_*=21/20$, by the proof of NHA37-reverse. The same is true of the moment of its running maximum. The disk coordinate is an ordinary planar Brownian projection up to the contact, from initial parameters staying a fixed distance from the unit circle. The two actual starts are not replaced by angularly uniform independent coordinates.

Use a dyadic upper scale $\delta$ for $\sup_{I_{2h}}(1-|z|)$, the least dyadic majorant, with a lower cutoff comparable to $N^{-4}$. When that supremum exceeds $1/16$, (4) and $h\le\sqrt N(\log N)^{11}$ force $\sup U_q\ge cN/D$. The averaged probability is $o((D/N)^{p_*})$, negligible even with the original $C N$ weight. On the other paths, simultaneously in scales, the angular range on $I_{2h}$ is at most
\[
                              C\delta\log N                           \tag{5}
\]
outside probability $O(N^{-8})$. Indeed in $1-|z|\le\delta\le1/8$ the logarithm lifted locally to real arguments is a strip Brownian motion of width at most $2\delta$. The probability of moving an angular distance $L\delta$ before leaving a strip of width $4\delta$ is $C e^{-cL}$ by the usual rectangle estimate (or independent coordinates and the strip exit time bound). For arbitrary subintervals of the path, use a grid of displacements $\delta/100$ in the disk as in NHA37-displacement §4. After an initial partial grid step use the next grid starting point and the larger strip. The expected number of grid steps before the disk exit is $O(\delta^{-2})$, by isometry and the bounded disk exit clock. Conditional union over these starting points and the dyadic scales proves (5).

On the dyadic depth $\delta$ partition the angle circle into intervals of lengths comparable with $\delta$. A set of $m$ such intervals enlarged by $C\delta\log N$ on either side can be hit at some depth $\le\delta$ with probability at most $C m\delta\log N$. To see this, at the first such hit the conditional probability of eventually exiting in the union enlarged by another $O(\delta)$ is bounded below by an absolute constant from the Poisson law. The full exit density from the compact starts is bounded. The same statement holds for an earlier selected visit to any of these regions. One can take closed regions in this argument, with constants increased at the interval endpoints.

### Larger depths

When $\delta>C_1 D h/N$, for a sufficiently large fixed $C_1$, some parameter of depth in $[\delta/2,\delta]$ has
$U_q\ge cN\delta/D$. Collect the angular intervals with such a witness. Their total length is at most
\[
 C\left(\frac{D}{N\delta}\right)^{p_*} B_q,\qquad
 B_q=\int_{\mathbb T}(U_q^*)^{p_*}\,dm
\]
by fixed hyperbolic distortion of the Poisson kernel and Jensen's inequality. Indeed the Poisson average of the boundary power is bounded below by $c(N\delta/D)^{p_*}$ on the entire interval at radius $1-\delta$, and its full mean on that circle is $B_q$. By (5) the entire earlier part of $I_{2h}$ is within the enlarged union. Sum the bound for the probability of visiting the corresponding regions, first in $\delta$ and then with weight $h$ in $h$. The result is at most
\[
                  C\log N\ B_q \sum_{h\ge h_0} h^{1-p_*}.            \tag{6}
\]
Its block average tends to zero.

### Smaller depths

Suppose $\delta\le C_1 D h/N$. For each interval take the region in the physical $b$ plane inside $B_{q,h}$ whose disk parameters have depth at most $\delta$ and angles within $C\delta\log N$ of the interval. Write $a$ for its area. By (2) and (5) at least one such region supports a projected displacement $\rho_h$. In fact we can require, except for probability $O(N^{-8})$ over all the choices, that one such region has
\[
                             a\ge c\,\rho_h^2/(\log N)^2.             \tag{7}
\]
For the proof, given a fixed region of area $a$, planar Brownian motion started anywhere has probability at most $C e^{-c t/a}$ to remain there up to time $t$. At intervals of length $C' a$ the free planar heat kernel makes the probability to be in the set at most $1/2$, uniformly, and one iterates. Sets of zero area give zero survival. To have a subpath confined there with displacement $\rho_h$ first allow an initial partial step of an ambient grid of step $\rho_h/100$ for $X$. From the next grid start either the motion stays in the region for time $t=\epsilon\rho_h^2/\log N$ or travels $\rho_h/4$ within that time. The latter costs $C e^{-c\rho_h^2/t}$ by planar Gaussian maxima. Choose $\epsilon$ small and then the constant $c$ in (7) small. Conditional union over the expected $O(N^2/\rho_h^2)$ grid starts before the safety strip exit gives the claimed error, as the total number of intervals and scales is polynomial in $N$ and $1/\rho_h=O(N)$. This argument is valid before the short stop and includes nonadapted subintervals of the trajectory.

At a fixed $\delta$ the sum of the physical areas over the enlarged intervals is at most $C\log N\, A_{q,h}$ by bounded overlap at this multiplicity. The number of intervals obeying (7) is thus at most $C(\log N)^3 A_{q,h}/\rho_h^2$. In particular at least one is within $C\delta\log N$ of every possible earlier angle in $I_{2h}$ on the successful path. The visit probability bound after enlargement, summed on the smaller dyadic depths, is
\[
                  C\,\frac{D h}{N}\,(\log N)^4 A_{q,h}/\rho_h^2 .    \tag{8}
\]
The extra logarithm accounts for enlarging both to test physical area and to locate the earlier point. The smallest allowed depth only changes the bound by an absolute factor. Multiplying by $h$ and averaging in $q$ with (3) bounds the contribution at this $h$ by
\[
                  C D(\log N)^{24} \frac{h}{\min(h,\sqrt N)^2}.
\]
The dyadic sum tends to zero, since $h_0\ge(\log N)^{40}$ and $h\le\sqrt N(\log N)^{11}$.

## 3. Stopping at the earlier witness

For each $h$ form the deterministic union of disk regions found above for all $\delta$, enlarging at an interval endpoint as needed. If the previous height crest in the statement occurs, some time in $I_{2h}$ satisfies simultaneously
\[
                p(Y)\ge q-2h,\qquad z(X)\text{ in this union}.
\]
Take the first time up to $S$ that **any** such test succeeds, resolving ties deterministically. The tests may be taken closed at the small disk depths, and a contact can be included by the stopped Brownian limit. In fact the relevant previous time is before contact if the final correct signed height is below $q-2h$. Otherwise the contact itself can be used. One can also use open neighborhoods at a fixed larger enlargement, lower the signed threshold to $q-3h$ and take increasing compact exhaustions. No knowledge of the subsequent path is required to detect the test.

On this stopping event $E$ let $h_*$ be its chosen scale. The bounded signed-height martingale until $S$ yields
\[
 \mathbf E[\mathbf1_E(q-p(Y_S))_+]
 \le 3\mathbf E[\mathbf1_E h_*]+\mathbf E[(p(Y_S)-q)_+].
\]
The first term is bounded by the weighted visit probabilities (6), (8). The second term appears **only once**, so N245 (3) absorbs it in the square average. The earlier polynomial exceptional probabilities also give $o(1)$ with the full terminal weight. All arguments were for a fixed orientation and sign. They apply to each of the finitely many choices.

This proves the stated reduction. It excludes substantial instantaneous deficits even on the paths with arbitrarily long prior drawdowns in this class. It uses the plane only through the true weighted anchors and the predecessor results with both continued signs, which have not been shown for the mixed experiment. The small signed shortages or low reentries that can occur in the last price intervals are still open.

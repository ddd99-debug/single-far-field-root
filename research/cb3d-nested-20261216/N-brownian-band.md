# N311. Full signed exploration by a pair in a high window

This result concerns the ordinary, untilted surface. Use the one-sheet finite expanding correspondence with no small ties and take a fixed pair of distinct active germs over one low position $a$. Let their high physical positions be $q_1,q_2$ in the signed coordinates of N303. Use their ordered normalization. Consider any sequence of ordinary interior starts on this surface, and numbers $S\to\infty$ with
\[
   cS\le |q_j(0)|\le C S .
\]
For each fixed $0<l<c<C<L$ suppose initially
\[
    \sup_{l S/10\le |t|\le 10 L S}
          \log(2+|Z_h(t,a)|+|(Z_h)_t(t,a)|)\le C_0 S+o_{l,L}(S),
              \qquad h=\pm k/2,                                    \tag{1}
\]
with $Z_h=\sqrt{t-a}\,W_h$ the actual odd cosine tests and $C_0$ independent of $l,L$. This holds in N303 initial charts by (4) there. The two full entries vanish at each of the two roots on its own determination. Assume also $\Im(q_1(0)-q_2(0))=o(S)$, automatic on the growing record windows. Then for every fixed $l,L$ as above and Brownian motion on the pair surface up to first exit of either high modulus from $(l S,L S)$,
\[
          \sup_{u\le \tau_{l,L}} |q_1(u)-q_2(u)|/S
                                \longrightarrow0
                            \quad\hbox{in probability}.              \tag{2}
\]
There is no hypothesis of a tilt reaching a pole, or any sign hypothesis on the two determinations relative to one another. In particular the scaled initial pair also agrees up to $o(1)$.

## 1. Clocks and compact stopping

By N301 the missing continuum is inside the material. For fixed $l,L$, until the stop both roots stay high, so $a$ is in a shrinking collar by NNT42. Its time-changed planar Brownian clock to the stop is $o(1)$ in probability. Indeed started anywhere in the shrinking collar, an ordinary planar Brownian motion has time to hit $L_{\rm miss}$ tending to zero in probability, with $L_{\rm miss}$ denoting the missing continuum. For example its probability to reach any fixed small radius from its start before the continuum tends uniformly to zero by circular annuli: a connected set meeting inner and outer circles is hit whenever an intermediate Brownian crossing makes an encircling loop in that annulus. Such loops have a uniform positive probability in separated annuli by scaling and the Brownian support property. Then bound the time to exit the small disk by its mean. The actual low projection can be stopped earlier. Each high clock is $O_{\Pr}(S^2)$ by the outer radial barrier in its own motion.

There is no a.s. earlier failure of the lift. Indeed all three coordinates have finite clocks and ordinary limits on any premature loss except possibly the low limit on $L_{\rm miss}$. Distinct opposite root germs then give distinct high limits a.s. by polarity. This violates NRS-2 to NRS-4 at an interior singular material point on the common low future. Compactness of local normalization treats any other premature approach. This is exactly the ordered-pair argument of N303 §2. We can equivalently run on the first high clock by local conformal invariance and skip the polar critical values. These assertions apply also on larger fixed radial bands and up to additional real-line barriers.

## 2. An estimate using only the smaller signed height

At all stopping times up to $\tau_{l,L}$ we have, simultaneously on these paths for each sign $h$,
\[
 \log(2+\max_{j=1,2}|Z_h(q_j(u),a(u))|)
 \ \le\ \max\left\{C_0S,\ \sup_{w\le u}\min_j\Re(h q_j(w))\right\}
                   +o_{\Pr}(S).                                     \tag{3}
\]
The supremum controls instantaneous values, not just the other slot's running maximum separately. Increase $C_0$ to be positive if needed.

Here is a weighted area proof. The test annulus $\mathcal A$ has radii $l S/2$ and $2L S$. Keep both test turns by using the full angular double cover. The odd weighted quantities change at most by sign and their absolute values can equivalently be integrated over the base annulus. Use the scaled logarithmic distance on the annulus specified below, with either test turn allowed. The energy norm for $H=(Z_h)_t$ centered at $p$, $l S\le|p|\le L S$, is
\[
        N_p(H)^2=\theta^2\int_{\mathcal A}
                 |H(t)|^2 e^{-2\theta\,\mathrm{dist}(p,t)}\,dA(t),
                     \qquad \theta=\gamma/\sqrt S ,
\]
where $\gamma>0$ will be chosen small, fixed before $S\to\infty$. For the reported bounds constants may depend on the fixed band. The norm of a constant is bounded uniformly. For $|q-p|\le1/\theta$ one has
\[
       N_p(Z_h)\le C |Z_h(q,a)|+C\theta^{-1}N_p(H).                 \tag{4}
\]
For clarity about paths on this annulus, we give the precise weight without needing polar geodesic coordinates. On the universal logarithmic strip take
\[
  t=p\exp(z/S),\qquad
  S\log(lS/(2|p|))<\Re z<S\log(2LS/|p|),\quad |\Im z|\le\pi S.
\]
Use distance $|z|$ minimized over all turns, i.e. the product metric of log radius and shorter angle multiplied by $S$, in the very definition of $N_p$ above. This is the metric used below. It has the triangle inequality, changes by $O(1/\theta)$ for the indicated small displacement of the center, and $dA(t)$ is comparable with $dA(z)$ uniformly on the rectangle. The annular diameter is $O(S)$. The weight is therefore not being changed by comparing two merely comparable exponents.

On this rectangle a disk of radius $(2/\theta)$ times any fixed band constant about zero is inside for large $S$. On a smaller such disk $|H|$ is bounded by $C N_p(H)$ by the mean inequality. Changing the primitive starting point from $q$ to $p$ thus costs $C\theta^{-1}N_p(H)$, with any sign allowed. Integrate on straight radii from zero in $z$, with $|dt/dz|\le C$. On the initial part of length $1/\theta$ use the same sup bound. For the rest use the weighted radial $L^2$ estimate: with $r\ge v\ge1/\theta$ the kernel on multiplying by $\sqrt r e^{-\theta r}$ and dividing by $\sqrt v e^{-\theta v}$ is bounded by $C\exp(-\theta(r-v)/2)$. Its $L^1$ cost is $O(1/\theta)$. Integrate the resulting square estimate over angles, stopping each ray at the rectangle. This proves (4) also on the lifted tests. The center here and below stays in the unbuffered band. On that band point evaluations of $Z_h$ are controlled by $C e^{C\theta S}N_p(Z_h)$ by disk mean estimates.

Freeze a center $p$ at the current chosen root until that root moves $1/\theta$. Choose the root as follows. For a small fixed $\delta>0$, at the start of each selection interval choose a root realizing the smaller signed real height. Retain the selection until one of the two motions moves $\delta S$ from its position at the selection. Restart both selection and center then. Restart just the center at the smaller displacement $1/\theta$. For fixed $\delta$ all selection counts are $O_{\Pr,\delta}(1)$, while the total of the small center restarts is $O_{\Pr}(\theta^2 S^2)$ with tightness uniform for fixed small $\gamma$ as $S\to\infty$. Indeed for the small restarts charge the squared displacements to the two high quadratic variations by stopped isometry on disjoint time intervals; their expected sum is $O(S^2)$ by the outer radial bounds. The same calculation applies to the larger displacements on the selection intervals. Within such an interval the chosen sign height exceeds the smaller one by at most $2|h|\delta S$. At small center changes the squared norm changes at most by a factor $\exp(C)$ by the triangle inequality. At new selection changes that bound is $\exp(C\theta S)$.

Put
\[
    m(u)=\max\big(C_0 S,\sup_{w\le u}\min_j\Re(h q_j(w))\big)
                    +(1+2|h|)\delta S,\qquad
    J(u)=\log(1+e^{-2m(u)}N_p(H(u))^2).
\]
On each current interval the norm in the Hilbert-valued stochastic differential $dH=VZ_h\,da$ of the coefficient is at most
\[
              C (e^{m}+\theta^{-1}N_p(H))
\]
by (4), the genuine root value (5) of N303 and the $O(\sqrt S)$ log cost of the sine terms. This uses the test derivative of the cosine, not a normal derivative of a free wave. The transports are continuous in the chosen sign frames. Itô's formula gives upper drift bound $C\theta^{-2}d\langle a\rangle$ and martingale bracket bound $C\theta^{-2}d\langle a\rangle$ for $J$. Indeed the negative quadratic term of the log can be dropped from the upper drift bound and $dm\ge0$. The coefficient estimate gives the bracket by Cauchy–Schwarz after division by $1+e^{-2m}N_p^2$. The calculation can use compact localization and elementary scalar isometry integrated on the annulus. These bounds apply to the summed continuous parts across all restarts. Thus their upper contribution to the running maximum is $o_{\Pr}(S)$ for fixed $\gamma$ by §1 and the stopped maximal inequality. The initial $J$ is bounded by (1) for $S$ large. The jump contributions total
\[
       O_{\Pr}(\gamma^2 S)+O_{\Pr,\delta}(\gamma\sqrt S).
\]
The first probability bound has the uniform constant described above. At any time use (4) again to pass to the values of $Z_h$ at **both** roots, with extra log cost $O(\theta S+\log S)$. First choose $\delta$ small, then $\gamma$ small, and let $S$ grow. This proves (3) in the sense that the positive part of the excess divided by $S$ tends to zero in probability.

## 3. Simultaneous arrival and return

For a fixed $K$ larger than the initial moduli divided by $S$ and with $K|h|>C_0+1$, stop at the first of the four lines $\sigma\Re q_j=K S$, $\sigma=\pm1$, $j=1,2$. Also stop at radial exits from $(l' S,L' S)$, $l'$ small and $L'$ large, chosen independently of $S$. The probability of a radial stop first is arbitrarily small uniformly in $S$ when first $L'$ is chosen large, then $l'$ small. In either marginal scaled Brownian clock, leaving a very large disk before the fixed lines is unlikely by strip exit, and hitting the small disk before leaving the large disk is controlled by the planar annulus log formula. These bounds also hold when the process is stopped earlier on the other projection.

At a line stop (3) applied with the corresponding sign and (5) of N303 imply that at some time up to the stop **both** signed real coordinates have been at least $(K-o_{\Pr}(1))S$ simultaneously, since the winning plane there has log cost $|h| K S+O(\log S)$ and the entire correction is subexponential. For fixed $\epsilon>0$, once both are above $(K-\epsilon)S$, the probability that either falls below $(K-\sqrt\epsilon)S$ before the first line stop is at most $2\sqrt\epsilon$ by the one-dimensional gambler's bound from the first simultaneous crossing. Include both possible signs by a union bound. Consequently at the line stop
\[
                     |\Re(q_1-q_2)|/S=o_{\Pr}(1)
\]
on this event for fixed radial bounds.

At the full stopping time $\Re(q_1-q_2)/S$ is bounded by $2K$. Its terminal second moment can thus be made arbitrarily small, in upper limit, by the radial choices. This is a real martingale up to the stop, so the same controls its squared running maximum up to a factor four. The imaginary part of the scaled difference has the identical bracket, hence its changes from the initial value have the same small squared-maximum bound. To determine the initial imaginary part one uses the near-common complex roots of NNT42-3 in the application. For a general start satisfying (1), the real-part conclusion and control of the changes do **not** give the missing imaginary constant. In particular the general conclusion is
\[
 \sup_{u\le\tau_{l,L}}
 \big|q_1(u)-q_2(u)-i\Im(q_1(0)-q_2(0))\big|/S\longrightarrow0 .     \tag{5}
\]
Here choose $K>L$ and the auxiliary radial band to contain $(l,L)$ before sending its errors to zero. This proves (2) for the specified starts with initial imaginary difference $o(S)$.

As a consequence at a growing record start the first high clock can explore any fixed compact planar path from its scaled start avoiding zero, to any fixed positive tube tolerance, with probability bounded below. Take a larger radial band with margins and use the planar Brownian tube property for $q_1/S$ and (2) for the second. At every such scaled excursion the two high positions coalesce to leading order in probability. The proof does not keep the integer separation fixed to order one or identify the two analytic markings. The two fixed plane signs enter (3) and the two opposite line stops. These arguments do not transfer from spherical mixtures by matching finitely many moments.

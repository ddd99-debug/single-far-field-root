# NDI48-5. Each individual physical oval component has ordinary losses

Assume the one-sheet two-oval hypotheses of N361 and N287–291 with the nondegenerate full omitted continuum $L$ strictly inside the signed material. Use $x=z+i\rho,\ y=z-i\rho$ in the physical plane. No expanding collar or finite charge is assumed. Each connected normalized component $C$ retained in N287 has **positive probability of ordinary loss** from every interior start. Both projections cannot always reach $L$ together even on a single such component.

The proof uses the success probability for **any** decision in the true two-sign race. Its logarithmic period, rather than a boundary value of the signed odd payment, detects a single real oval.

## 1. The scalar marginal has a nonzero logarithmic period

For each pair of thresholds in $[N,2N]^2$ use the two true short and two distant gates of N287. For a starting point $z$ let $p_N(z)$ be the square-averaged probability of making any decision before hitting $L$. It is between zero and one. On any fixed compact subdomain of $D$ it is harmonic for all large $N$, since the gates miss that subdomain. This is the **unscaled** scalar in N293; no consequences requiring a finite collar there are used.

By N291 and the ordinary list theorem the set $M$ of angles carrying ordinary marks has positive length. From a fixed ordinary marginal start, the event that its disk angular end belongs to $M$ has strictly positive probability. On that event a true ordinary lift exists on a final segment almost surely by NLT43-4 and the projected comparison of N361. Both short tests stay bounded along such a path. Indeed at a genuine ordinary opposite the true zero determines the additive cosine anchor by the compact test primitive. Its derivative and this input have finite limits by the one-mark argument of NRY47-3, or the bounded linear memory estimate of N161. The same mixed-equation estimate on a compact buffered path system carries the bound to the full remote annulus and both turns, as in NUC44-5 §1 and N293 §1. The other entire term stays bounded. The marginal path itself is bounded, since its planar Brownian clock to the nondegenerate compactum is finite almost surely. On the earlier compact portion the short tests are bounded as well. Thus on this event all sufficiently high thresholds produce no decision, for every pair in that square. In particular at a fixed point of a surrounding circle $|z|=R$ outside both walls, $\liminf(1-p_N)>0$. By compact Harnack on $1-p_N$ the same is true uniformly on the whole circle.

On a circle $|z|=cN$ with fixed sufficiently small $c>0$ inside the two distant lines one has $p_N=1-o(1)$ uniformly. To fail the projection must hit a fixed small disk containing $L$ before the two distant lines. After scaling by $N$ this probability tends to zero uniformly on the starting circle, by the fixed strip estimate in N287 or by a disk exit cutoff at large radius and point polarity in the scaled bounded disk. The strip widths after scaling are uniformly bounded, so exiting a very large disk before the lines costs arbitrarily little. The intervening annulus has no short or distant targets. Its circular mean is affine in $\log |z|$, with coefficient
\[
      A_N=\frac{\operatorname{mean}_{cN}p_N-\operatorname{mean}_R p_N}
                        {\log(cN/R)}\ \ge\ c_1/\log N .             \tag{1}
\]
In particular, for either signed real oval $\Gamma$ oriented counterclockwise,
\[
       \int_\Gamma d^c p_N=2\pi A_N,\qquad
       d^c f=-f_v\,du+f_u\,dv,\quad z=u+iv.                         \tag{2}
\]
Indeed $p_N$ is harmonic on the whole annular region between that oval and the fixed exterior circle, including their neighborhoods for large $N$, by the strict inclusion of $L$ inside both ovals. Equation (2) follows from closedness of $d^c p_N$ there. This does not require convergence of $p_N$ divided by its value at an interior point.

## 2. A simultaneous-only component would cancel that period

Suppose $C$ has no ordinary loss. The probability of ordinary loss is a nonnegative harmonic function of the ordinary start, so failure at one point implies this statement on the entire component. Every true paired motion on $C$ then runs to full lifetime in both projections. On $C$ let $b_N$ be the averaged probability of different two-sign outcomes, counting a decision in only one projection as different. Use the actual joint motion and common thresholds. At a point $P\in C$,
\[
                    |p_N(x(P))-p_N(y(P))|\le b_N(P).               \tag{3}
\]
Equality of the completed marginal Brownian laws with the genuine projected laws here uses no ordinary loss.

By the upper estimates of N289, N291 §4, along the selected subsequence of $N$ the integral of $b_N$ over the portion of the true start law $\pi$ on this component is $o(1/N)$. In this use of N291 one restricts only to the **non-ordinary** mismatches in the integrated bound for the two true starts. The exceptional distant-at-lifetime outcomes that N291 assigns to ordinary loss do not occur on $C$. When there is no decision on the true portion, neither projection can make one afterwards on this component. The preterminal error bounds are nonnegative bounds under the full dominating law, hence apply to its restriction. The restriction has positive mass on a compact regular arc: by NLP39-02, $\pi$ contains the nonzero absolute outer density and its positive harmonic sweep onto the inner oval. The retained components contain a whole real oval by NDI48-2 §1, with exchange and reflection preserving that oval's component.

The functions $b_N$ are nonnegative harmonic on every fixed relatively compact subdomain of the ordinary normalized component for sufficiently large $N$. Both gates then miss the pair there, so the Markov property applies before any decision, including after averaging. A fixed connected compact neighborhood of the lifted real oval and the indicated arc is available. The oval lift is compact by the ordinary unramified graph along that oval. Harnack and the arc estimate give
\[
             b_N=o(1/N)
\]
uniformly in a smaller fixed neighborhood of the lifted oval. By (3) and interior derivative estimates for harmonic functions this bounds the differential of $p_N(x)-p_N(y)$ there by $o(1/N)$ in ordinary coordinates.

Both projections are holomorphic on the normalization, so $d^c$ commutes with their pullbacks. On the oriented real lift the first traverses $\Gamma$ once and the second traverses the **same** symmetric curve once in the opposite direction. Thus
\[
  o(1/N)=\int_{\widehat\Gamma}d^c(p_N(x)-p_N(y))
                            =4\pi A_N ,
\]
contradicting (1). This proves the assertion.

## 3. Consequence for arbitrary ties

By NDI48-1 no actual simple folded cycle of length $l\le m+1$ can occur on positive terminal measure. In particular if $m=\infty$, no finite cycle is available, contradicting N361 as in NDI48-4 §3. Hence there is a finite marked return. This route does not use price summability, through-coordinate rank, or an assumed relation between two angular charts. It also excludes short cycles in the finite-$m$ case.

The argument uses N291 twice, first for positive ordinary length somewhere, then for its error bound on the part away from ordinary loss. It does not estimate the contribution of surviving ordinary coordinates on a component with positive losses. The pure unit plane is essential in those preterminal error bounds. A true mixed double wall cannot be inserted with the same remote remainder estimate, as checked in NRY47-6 §2.

# NSH26. A visible part of a moving profile boundary supports a large root in every indicated direction

Work in the single axial puncture alternative of R2243. Use one fixed closed reduced joint curve with an unbounded first height $a$, the second height $b$, and the two actual physical fields on the radial cover. In particular $|a|\to\infty$ implies $b\to0$ uniformly on it. Use the filled compacta $K_n$ of N183 with test radius $n^{1/100}$, and denote their exterior harmonic measure at infinity by $\omega_n$. Here $n$ can run through all large integers, with no averaging in $n$ or assumption of ordinary projection degree.

Fix either sign $\sigma$, put $p(a)=-\sigma k\Im a/2$, and take any point $w\in\mathbb C$ with $p(w)=1$. For any fixed $\epsilon>0$, a subset of $\partial K_n$ of $\omega_n$-measure at least $c(w,\epsilon)/\log n$ carries a true marked joint point with
\[
            |a/n-w|<\epsilon .                                      \tag{1}
\]
It may be required on the same set that on the full double cone $1\le |t|\le n^{9/8}$ the two weighted scattered profiles $G_j(t,b)=\sqrt{t-b}\,s_j(t,b)$ obey
\[
  \log^+\sup|G_\sigma(t,b)|\le(1+\epsilon)n,\qquad
  \log^+\sup|G_{-\sigma}(t,b)|\le\epsilon n.                         \tag{2}
\]
In particular the sign at the defining maximum of $K_n$ is $\sigma$ when $\epsilon$ is small. The event can be realized from a **fixed** regular joint start with $|a|$ large and $|b|<1/8$, by a common motion that keeps $|b|<1/8$ until first contact. The measure bound is logarithmic, not a positive limiting density. It does not say that a previously selected N173 window is visible.

## Two stopped motions in the first coordinate

Use $R_0>10$ so large that $|b|<1/8$ for $|a|\ge R_0$, and take a fixed regular start with $|a_*|>2R_0$. Run planar Brownian motion in $a$ on the joint normalization until hitting $R_0$ or $n^{1/2}$ in modulus. The chance of the latter event is
\[
    \frac{\log(|a_*|/R_0)}{\log(n^{1/2}/R_0)}\asymp1/\log n .          \tag{3}
\]
On that event restart up to the first exit of $n^{1/4}<|a|<C n$, with $C>2+2|w|$ enlarged if necessary. Throughout these motions the lift is available almost surely by the N135 continuation argument. Namely, the bounded $b$-motion has a finite limit at a possible finite loss, and cannot reach zero by polarity. The projected coordinate avoids critical and singular values, and compact normalization then permits continuation. The root equation uses the actual mark throughout.

We need the following running estimate on both motions, with errors negligible in probability **conditional on (3)**:
\[
 \log^+\sup_{1\le|t|\le n^{9/8}} (|G_j(t,b)|+|H_j(t,b)|)
       \le \max(0,\sup_{\rm past} p_j(a))+o_{\Pr}(n),                 \tag{4}
\]
where $H_j=\partial_tG_j$, $p_j(a)=-j k\Im a/2$ and past includes the current point. For the first motion we will use a slightly larger $t$ cone in the supremum. The bounded $G$ for a fixed $b$ on a cone growing like $n^{9/8}$ is not assumed uniform as $b\to0$.

Here are details for extending N135. Take inner test radius $1/2$ throughout, so the coefficient $-k^2/4+1/(4(t-b)^2)$ is uniformly bounded. In estimate (3) of N135 replace the bypass circle by $3/4$, and the inner margin by $1/4$. The same proof uses the integral of $(|t|-1/2)^{-1/2}$ at the inner edge, now with $|b|<1/8$. The derivative weight for centers $|a|\le3/\eta$ uses $|t|$ in place of the distance, as in N169 §2. Interpolate to the smoothed distance for centers $3/\eta<|a|<4/\eta$ with a scaled smooth cutoff. Since the two distances differ by at most $O(1/\eta)$ there, this keeps the weight comparable and its first and second relative derivative bounds $O(\eta),O(\eta^2)$. The outer radius can be any fixed multiple of $n^{9/8}$ for these estimates: the centers have $|a|\le Cn$, are inside half the outer radius, and the outer boundary layer $2/\eta$ used in the area-mean inequality of N135 is $o(n^{9/8})$. Thus the proof of (5) of N135 gives the same martingale and drift bounds by
\[
              C\big(\eta^2 d[a]+\eta^{-2}d[b]\big),                 \tag{5}
\]
using the running boundary load $\sqrt{a-b}\exp(jik(a+b)/2)$ in the primitive estimate. The prefactor there can be $C\sqrt{n}$ in both motions. The brackets use real-part clocks.

On the first motion use outer radius $8n^{9/8}$ and $\eta=n^{-1/4}$. The initial logarithmic cost is $O(1+n^{9/16}+\log n)$ by the fixed-$b_*$ expansion of R2243, also for the derivative on this cone. The expected integral in (5) is $O(n^{1/2})$ because the two expected clocks are $O(n)$ and $O(1)$. Markov and martingale maximal inequalities allow conditioning on (3), losing only $O(\log n)$ in probabilities. For example the probability of a drift or martingale error exceeding $n^{9/10}$ is $o(1/\log n)$ prior to conditioning. The removal of the weight costs $O(\eta n^{9/8}+1)=O(n^{7/8})$ in the logarithm. This gives (4) to radius $4n^{9/8}$; also the past $p_j$ is $O(\sqrt n)$ on this part.

On the second motion take outer radius $2n^{9/8}$ and
\[
      d_n=\max(n^{-1/2},\sup_{|a|\ge n^{1/4}}|b|),\qquad
                          \eta=\sqrt{d_n/n}.
\]
Its expected clock cost in (5) is $O(n d_n)=o(n)$ uniformly from every restart, by the bounds $O(n^2), O(d_n^2)$ on the two expected clocks. There is no factor $\log n$ to pay in this second estimate, since the conditioning event is known at the restart. The weight loss is $O(n^{5/8})$ and the previous sup bound controls the initial weighted integral on the outer annulus. Near the inner test edge the previous sup bound in (4) is asserted only for $|t|\ge1$. For this initial integral one may either take the second inner test radius to be 1, or use directly the first-stage terminal weighted integral **before** removing its weight: on $1/2<|t|<2n^{9/8}$ removal of that weight costs only $O(n^{7/8})$ in the logarithm. The latter choice keeps the second inner radius $1/2$ and proves (4) as stated. All estimates hold for both signs and both determinations.

## Forcing first contact

Take a sufficiently small fixed $\tau>0$ depending on $w,\epsilon$. On the second motion reach $|a|=c_0 n$ before $n^{1/4}$ with $c_0$ small enough that $|p(a)|\le\tau n$ on the way. The probability is bounded below by a constant, by the annular logarithm. In the scaled coordinate $a/n$ take a short circular turn of radius $c_0$ to the ray of $w$, then move on this ray out to $(1+4\tau)w$ and stop. Require the scaled Brownian motion to stay in a narrow tube about this parametrized path up to the ending time. Choose the deviation below $\tau$ in $p$ and small also compared to $\epsilon$, and keep away from 0. Its probability is bounded below uniformly in the initial angle. This follows by finite successive disk crossings along the path with control of the excursions, or the elementary Brownian tube estimate and compactness of the angles. On this event the upper running $p(a)/n$ at the end is at most $1+5\tau$, and the ending value is at least $1+3\tau$. By making the tube still narrower we may instead take these bounds $1+4\tau+\eta_0,\ 1+4\tau-\eta_0$ for any fixed $0<\eta_0\ll\tau$. The opposite sign pays at most $2\tau n$ throughout. The deviations in (4) can be required below $\eta_0 n$ since the new event has fixed positive conditional probability.

At the ending point the true root has
\[
        \log |G_\sigma(a,b)|= p(a)+\tfrac12\log|a-b|+O(1).
\]
Use the maximum modulus of $G_\sigma(t,b)$ over the two-turn circle $|t|=r$, at $r=1, |a|, n^{9/8}$. Its logarithm is convex in $\log r$ by the three-circle inequality on the cover. The weight of the first circle at the middle radius is $1/9+o(1)$. The outer upper bound of (4) therefore gives
\[
 \log\sup_{|t|=1}|G_\sigma(t,b)|
                 \ge (1+4\tau-C'\eta_0)n .
\]
Take $\eta_0$ small so this exceeds $n+1$. Adding the bounded weighted plane on $|t|=1$ gives $J(b)>e^n$ in N183. The fixed starting $b_*$ was outside $K_n$ since $\max_{K_n}|b|\to0$. Thus the path encounters $K_n$ and at first contact $J=e^n$. The plane on $1\le |t|\le n^{1/100}$ has log cost $O(1+n^{1/100})$, so (4) forces the running maximum of $p(a)/n$ at this first contact to be at least $1-2\eta_0$. The parametrized path passed this level only in its final segment, where $a/n$ is within $O_w(\tau+\eta_0)$ of $w$. Take the constants sufficiently small for (1),(2). This also prevents a contact on the first motion.

The full successful path event has probability at least $c/\log n$. Its $b$ projection, in its own clock up to that contact, is planar Brownian motion from $b_*$, extended independently after a stop if necessary. Thus the set of such contacts has at least the same lower bound for first-hit probability. Harmonic measure from $b_*$ and from infinity are uniformly comparable by (4) of N183 since the disk start is $O_{b_*}(\ell)$. The sets can also be defined with non-strict closed bounds and slightly reduced tolerances so that measurability follows from compact projection away from zero. This proves (1) and (2).

The forcing of contact uses the growing **actual plane** on the moving mark and the running bound for the continued conjugate. A mixed Herglotz field would alter the boundary load of the scattered profile or its growth bound as an incident-plus-scattered remainder, so the claim is not a statement about the R998 double wall. The lower bound here is independent of any existence of a second high height or of a topology for coincident endpoint germs.

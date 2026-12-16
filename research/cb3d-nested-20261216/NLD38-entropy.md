# NLD38-2. Swept short-test mass, reverse entropy and the active angular width

This is a boundary-regularity-free angular estimate for use with NLD38-1, NLR37-grid and NLG37-low. Fix a sign of the actual short tests and both radial determinations. The pole $o$ can be any fixed compact start away from zero or infinity, or infinity itself. We also explain the change to an arbitrary pole already outside a lower gate. The conclusion concerns angles and depth, not the physical length of an arbitrarily distorted terminal arc.

## Measures that survive a change of threshold

Put $f=\max(c_*,\log J_j)$ in the small punctured disk and extend by $c_*$ across its exterior on the sphere, taking $c_*$ larger than the compact test bound on a fixed outer collar. Thus $f$ is continuous subharmonic off 0 and has locally finite positive Riesz measure $\mu=\Delta f/(2\pi)$. For $q>c_*$ let $\Omega_q$ be the component of $\{f<q\}$ containing infinity. The one-sign argument of NLR37-grid gives a full compactum with connected complement $\Omega_q$, and $\Omega_q$ is simply connected on the sphere. Equivalently the closed short superlevel with zero added is connected by the maximum principle, and one fills the complementary components missed by infinity. Use thresholds for which $o\in\Omega_q$. Write $Z_q:\Omega_q\to\mathbb D$ for the Riemann map taking $o$ to zero and $\Phi_q$ for its inverse. The arguments with inverted physical coordinate are identical. Write $\omega_q$ for uniform measure in the exit angle and
\[
 G_q(z,w)=\log\left|\frac{1-\overline{Z_q(w)}Z_q(z)}{Z_q(z)-Z_q(w)}\right|,
 \qquad
 P_q(w,\zeta)=\frac{1-|Z_q(w)|^2}{|Z_q(w)-\zeta|^2}.
\]
Where the pole is written as infinity use its conformal value zero. The bounded nonnegative superharmonic deficit has the exact representation
\[
           q-f(z)=\int_{\Omega_q}G_q(z,w)\,d\mu(w),\qquad z\in\Omega_q.     \tag{1}
\]
Indeed use the Poisson-Jensen formula on an exhausting sequence of interior circles in the disk. The bounded boundary remainder tends to zero: almost every exit has a finite nonzero physical point with $f=q$, since the exceptional physical point zero is polar and the outer collar is in the domain. Equivalently use the ordinary planar Brownian path approaching the boundary in the conformal time. The Green integral increases to the one displayed. This proof does not require only one boundary access to a physical point.

Define an angular density, with infinite values allowed,
\[
    \lambda_q(\zeta)=\int_{\Omega_q}P_q(w,\zeta)\,d\mu(w),
    \qquad m_q=\min(H,1+\lambda_q),\qquad
    I(q)=\int\log m_q\,d\omega_q,\quad H>2 .                              \tag{2}
\]
At a smooth regular arc $\lambda_q$ is the ratio of the normal slope of $f$ to the Green slope with pole $o$, by the ordinary boundary flux formula when the sources stay away from the arc. We use only (2), including when the switch of maximizing tests creates interior Riesz mass. Fix the *same* $H$ for all compared thresholds.

Run a single planar Brownian motion from $o$ through its exits at increasing $q$. For $p<q$ and almost every exit from $\Omega_p$, the point $X_p$ lies in $\Omega_q$: $f(X_p)=p<q$ and the point is approachable from the smaller domain. Thus the forward angle kernel is $P_q(X_p,\zeta)d\omega_q(\zeta)$, and maps uniform angular measure to uniform angular measure. In particular
\[
 \lambda_q(\zeta)\ \ge\
  \int P_q(X_p,\zeta)\lambda_p(\zeta_p)\,d\omega_p(\zeta_p).
\]
To see this as an inequality of measures start the motion at each $w\in\Omega_p$, first exit at $p$ and then at $q$, then integrate in $\mu$. The only extra contribution on the left is from $\Omega_q\setminus\Omega_p$. Apply concavity and monotonicity of the truncation and the reverse Markov kernel to obtain
\[
  {\bf E}(m_p\mid \zeta_q)\le m_q,\qquad
  R(p,q;\zeta_q)=\log m_q-{\bf E}(\log m_p\mid\zeta_q)\ge0 .               \tag{3}
\]
In particular $I$ is nondecreasing. With the reverse filtration of any finite increasing sequence of exits, $(m_q)$ and $(\log m_q)$ are supermartingales in decreasing order. Conditional expectations given later angles in the sequence are unchanged by the Markov property. All these facts involve the projected planar path only, and so apply as marginal estimates to the true joint Brownian motion by completing either projection.

We need also a *potential* bound for the earlier swept mass. For $z\in\Omega_q$ with $f(z)\ge p$,
\[
     \int G_q(z,X_p)\lambda_p(\zeta_p)\,d\omega_p(\zeta_p)
            \ \le\ q-f(z)\le q-p .                                       \tag{4}
\]
For each $w\in\Omega_p$ use the nonnegative superharmonic kernel $G_q(z,\cdot)$ stopped at the first $p$ exit. Integrate the resulting inequality in $w$ and apply (1). The pointwise condition on $f(z)$ in (4) matters; an arbitrary component of a filled hole need not have this value bound.

## An angular shadow with possible screening

Let $\zeta$ be the eventual angle of the $q$ exit. Suppose $z\in\Omega_q$, $t=1-|Z_q(z)|\le t_*$ for small fixed $t_*$ and
\[
          |Z_q(z)-\zeta|\le C_* t,\qquad f(z)\ge p=q-A,\quad A\ge1 .
\]
There are constants $c,C>0$ depending only on this fixed aperture such that, for almost every such $\zeta$,
\[
      {\bf P}\{ m_p\le C A/t\mid\zeta_q=\zeta\}\ge c .                    \tag{5}
\]
Here and below for each fixed $(p,q)$ the estimates are simultaneous for all the witnessing points $z$ in the cone. Indeed the conditional law of the earlier exit is the explicit kernel in (3), and all inequalities on this kernel are deterministic in the point $z$.

For details, in the $q$ disk put $w=Z_q(z)$, $V=Z_q(X_p)$. On $|V-\zeta|\ge c_0 t$, with a fixed small $c_0>0$,
\[
                 G_{\mathbb D}(w,V)\ge c_1 t
                              \frac{1-|V|^2}{|V-\zeta|^2}.              \tag{6}
\]
Use $-\log a\ge(1-a^2)/2$ at the pseudohyperbolic ratio and $|1-\bar w V|\le C |V-\zeta|$ there. By (4) the conditional expectation of $\lambda_p$ on this event is bounded by $C A/t$.

The event in (6) has conditional probability bounded below. Here is a direct proof to account for shielding of a particular earlier arc. In the $q$ disk a Brownian path from 0 conditioned to exit at $\zeta$ first reaches $|z'|=1-C_2t$ within angular distance $t$ of $\zeta$ with probability bounded below, by integrating the Poisson kernel on this arc. Take $C_2$ fixed and large compared with the aperture, decreasing $t_*$ accordingly. It can then reach a neighborhood of $w$ along a route of length $O_{C_*}(t)$ at distance $\ge c_2 t$ from the unit circle, and make a winding subloop about $w$ in the annulus of radii $t/8,t/4$, all with a fixed positive conditional probability. This follows by scaling the usual finite tube construction of the Brownian loop, or by using finitely many overlapping interior balls followed by the loop. The conditioning factor is the ratio of Poisson kernels, bounded below by a constant throughout this construction from the first circle onward. The entire route through the loop has stayed outside $|\cdot-\zeta|<c_0t$ for small fixed $c_0$. The loop must hit the complement of $Z_q(\Omega_p)$, since it surrounds $w$ outside that simply connected subdomain and the whole loop is in the disk. Thus the earlier $p$ exit already occurred outside the small cap, even if a different part of the earlier compactum was encountered first. This proves the conditional lower bound, and Markov's inequality in (6) proves (5).

For clarity, the disk path conditioned on its final angle gives the indicated conditional law also when the $p$ exit touches portions arbitrarily close to the $q$ boundary. One can stop on inner compact exhaustions first; the terminal $V$ is strictly interior almost surely in the unconditioned motion. Conditional mass escaping to the circle is zero for almost every final angle. Equivalently take the density for paths stopped on the compact route just used and use the Markov property at their $p$ exit.

By (3) and $\log^+ x\le x$, (5) implies
\[
 R(q-A,q;\zeta)\ge c\,\log^+\!\left(\frac{m_q(\zeta)t}{C A}\right)-1 .
                                                                            \tag{7}
\]
In particular large backward active angular widths pay a **conditional** entropy charge, even when the ultimate record selection is biased.

## Simultaneous deficits with no logarithmic union penalty

Fix a small constant $b>0$. At integer-spaced levels $q$ in a block $[N,2N]$ consider all positive integral deficits $A\le N/2$. Real translates of this grid are allowed. At an angle $\zeta$ of $q$, call a failure the existence of a point as above satisfying
\[
                    t>C_b A e^{bA}/m_q(\zeta).                         \tag{8}
\]
Equivalently one may check these points only on a fixed collection of the actual bent paths in the cone. Then
\[
        \sum_q {\bf P}\{\text{failure at }q\}
                    \le C_b' [I(2N)-I(N/2)] .                           \tag{9}
\]
To prove this, use instead the measurable larger failure event that some $A$ has $R(q-A,q;\zeta)\ge c b A$, guaranteed by (7) for a sufficiently large $C_b$. Use the same shifted grid for exits down through all the required lower levels. Scan the path in *decreasing* order. At a failure at $q$ choose one such $A$ measurably, skip the $A$ grid slots from $q$ through $q-A+1$, and resume at $q-A$. The skipped blocks cover all failures. Taking conditional expectation, the sum of the expected decreases of $\log m$ on the selected blocks dominates $c b$ times the expected total length skipped. On the intervening steps the expected decrease is nonnegative by (3). This is optional sampling on a finite reverse Markov chain, or direct telescoping after conditioning at every examined level. The total expected decrease is bounded by the right side of (9) before multiplication by $C_b'$, proving the result. A union bound for dyadic $A$ would have introduced an unneeded factor $\log N$.

The same reasoning works with an arbitrary starting pole already in $\Omega_{N/2}$, using that pole in every map and every density. More generally it works on any consecutive grid with the pole inside the smallest domain it uses. If only the sign and one trajectory at its first hits from infinity or a fixed exterior compact are needed, angular densities at those fixed starting points relative to the maps with pole infinity are uniformly bounded for large levels. Thus (9) transfers as a marginal angular estimate using a fixed pole at infinity. For an interior companion completed from the stopped point, the aperture in the shadow lemma may be enlarged by a fixed factor. An event of a bad bent path then puts a fixed fraction of its completion law in the bad angular set, exactly as in NLR37-grid. Neither the earlier thresholds for the second coordinate nor the record ordering are required to be independent.

With a common clipping upper bound $H=2^{C J}$ for $2^{J/2}\le N\le2^J$, (9) has bounded average over these dyadic blocks. Indeed the sum of all the entropy increments is at most a fixed multiple of $C J$ by monotonicity and bounded overlap. This statement is a block average. It does not assert an $o(1)$ budget in any particular block, or that every usable block of a different selection satisfies a simultaneous uniform bound.

The result uses no smoothness of the test boundaries, no differentiation of the full-test maximum and no neglect of new pockets when domains merge. In particular the entropy counts all Riesz mass admitted by the opening. What is still missing is a quantitative connection of the angular widths in (8) to the physical singular kernel at a true close pair, or an alternative cancellation. The lemma alone holds for subharmonic tests considerably more general than the two physical tests, so cannot supply the pure-wave contradiction on its own.
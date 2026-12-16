# N281. Measurable reachability for the active Green correspondence

This is a lemma for one possible regime of the physical problem. Use $t(x)=-\log |x|$ in the unit disk, $t(0)=+\infty$. Over $A_\delta=\{0<t<\delta\}$ let $y_1,\ldots,y_d$ be the sheets of a finite proper holomorphic correspondence into the disk (count projection multiplicities, no global labeling required). Suppose
\[
                   t(y_j(x))\ \ge\ \lambda t(x),\qquad \lambda>1.
\]
At almost every angle $\zeta$ on the unit circle the entire unordered multiset has a radial limit $Y(\zeta)$ by the bounded holomorphic elementary symmetric coefficients. Some members may be interior points, called stops here. A measurable set $E$ on the circle such that
\[
              Y(\zeta)\subset E \quad\text{for a.e. }\zeta\in E
\]
has either zero or full length. In particular the null/full conclusion requires **all** outgoing edges from $E$ and no stops there.

## Proof

For any nonnegative bounded Borel $f$ on the circle let $P f$ be its disk Poisson integral. The sum of $P f(y_j(x))$ is nonnegative harmonic on $A_\delta$ by local branches and removability at branch values. Its circle mean is affine in $t$. At two fixed distinct positive interior $t$ values the mean is bounded by $C\|f\|_1$ since the images there stay in a compact subdisk. Thus uniformly as $t\downarrow0$ the same bound holds, with a new constant. For continuous $f$ passage to the limit shows that the measure obtained by counting only boundary outputs from Lebesgue input is dominated by $C$ times length. This holds on all Borel sets by positivity and regularity. In particular pullback of any null set by any boundary output is null.

Assume $0<|E|<2\pi$, taking Borel representatives. Let $u$ be the bounded harmonic extension of $1_{E^c}$ on the outer circle and zero on the inner circle of $A_\delta$. Extend $u$ by zero to the deeper disk, a continuous subharmonic function there and across the inner seam by the submean inequality. Then
\[
                   U(x)=\max_j u(y_j(x))
\]
is bounded subharmonic on $A_\delta$, including branch values by continuity and removable singularities. At the inner circle $U=0$ in a whole neighborhood. At the outer circle $U$ has boundary values at most $1_{E^c}$ in the following sufficient sense. Approximate $1_{E^c}$ in $L^1$ by continuous functions $f$ with $0\le f\le1$. The corresponding extended $u_f$ satisfies $|u_f-u|\le P|f-1_{E^c}|$ throughout the disk. The harmonic mean estimate implies a uniform $L^1$ error bound on the maxima on approaching circles. For continuous data these maxima converge in $L^1$ to the maximum of the extended $u_f$ on $Y$. On $E$ the latter has integral at most $C\|f-1_{E^c}\|_1$ by boundary pullback. Hence $(U-u)^+$ has circle integrals tending to zero. Annular harmonic comparison gives $U\le u$ (equivalently take affine majorants of the circle means of the nonnegative subharmonic positive part). This does not require nontangential landing of individual continuations.

Fix $t_0\in(0,\delta)$, take $0<\epsilon<\min_{t=t_0} u$, and let $V=\{0<t<t_0,\ u<\epsilon\}$. This is nonempty by the radial limit on $E$. On each component $V_0$ the number of outputs with $t(y_j)<t_0$ is constant, since $U\le u<\epsilon$ there and no output can cross $t_0$. All $d$ lie on that side somewhere on $V_0$. Indeed Brownian motion started at any interior point of $V_0$ and stopped upon leaving $V_0$ has positive probability of exiting at the unit circle through $E$. Otherwise the bounded martingale $u$ would have terminal value at least $\epsilon$ almost surely, being $\epsilon$ at an interior exit and $1$ at almost every other outer exit. Here one can run the motion in the whole annulus and stop earlier. Outer exit distribution is absolutely continuous and the bounded harmonic functions $u$ and the elementary coefficients converge a.s. to their angular boundary data on outer exit, by the conditional expectation representation for annular Brownian motion. On a path exiting through a typical point of $E$, all outputs approach the circle. Therefore all outputs of every point of $V$ belong to $V$. Iteration contradicts $t(y_j)\ge\lambda t(x)$. This proves the lemma.

## Consequences and scope

For any positive-length target set of angles, almost every angle reaches the target or a stop by a finite forward path. Apply the lemma to the complement of this basin. If stops have positive input measure then almost every angle can reach a stop. If there are no stops a.e., every one of a countable list of positive-length targets is reachable for a.e. starting angle. One may discard all finite backward preimages of a null set. These consequences do not assert that every particular target is reachable when there are stops. In that situation a finite path ending at another stop may absorb every forward choice.

NNT42 supplies precisely the properness and expansion in its second alternative, for the actual joint reduced set on the one-sheet axis-meeting surface. The first alternative (arbitrarily low ties), other surfaces, and the relation of this measurable statement to pressure compatibility are separate issues. No through analytic coordinate relation on the physical rim was used.

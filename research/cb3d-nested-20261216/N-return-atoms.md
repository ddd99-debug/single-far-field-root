# N428. Finite angular returns despite intermediate cuts

Use NNT42 with no low ties. Fix $m\ge1$. Count words
$X=X_0\to X_1\to\cdots\to X_m=Q$
with multiplicities, taking active steps with intermediate inputs of depth $t=-\log|X|<b$ in a fixed expanding collar. If $r=t_X\downarrow0$ and $|X-Q|\le C r$, then on a subsequence $|X-\xi|=O(r)$ at one of finitely many fixed angles $\xi$ depending on $C,m$ and the correspondence. No global covering by full words is assumed.

Set $u=\log|X/Q|$. Then $u\ge(\lambda^m-1)t_X$. For $t_X<b/8$ the words with $u<b/2$ are locally proper up to this level cut: every intermediate input has depth $<5b/8$, and on compact base neighborhoods all depths are bounded away from zero. Use finite analytic projections via normalized successive fiber products. Pad up to $d^m$ slots.

Put $c=b/10$. Take a smooth nonnegative nondecreasing concave function $f$ constant 1 above $3c$, with $-f''$ bounded below by a positive constant on $[c,2c]$ (integrate a smooth nonnegative density supported inside $(0,3c)$ backwards for $f'$, then normalize). The sum of $f(u)$ padded by 1 is bounded positive superharmonic. Its negative Laplacian controls the density
\[
                     \sum_{c\le u\le2c}|\nabla u|^2
\]
off ramification. Thus this density has finite integral weighted by $1-|X|$ in a narrower outer collar, by evaluating a Green potential at a fixed point as in N422. The traced terms are constant per discarded slot near the cut. At a projection branch of order $e$, smooth traced terms have gradients locally $O(|X-X_*|^{-1+1/e})$, so no flux atom occurs.

Take $\chi$ smooth nonnegative, 1 through $c$, 0 above $2c$, and put
\[
          H=(X+Q)/(X-Q),\qquad V=\sum \chi(u)\Re H
\]
padded by zero. On the transition band $|Q/X|\le e^{-c}$, and $|\nabla H|\le C'|\nabla u|$ by differentiation of $Q/X$. Hence $|\Delta V|$ is bounded by a constant times the preceding density and has finite boundary-distance mass. On a narrower annulus let $P$ be the Green potential with $-\Delta P=|\Delta V|$. Then $V+P$ is nonnegative superharmonic. The potentials are locally continuous since at branching the local densities are $O(|X-X_*|^{-2+2/e})$.

Write $X=\xi_r e^{-r}$, $\xi_r\to\xi$ on the circle. Under $X(z)=\xi_r e^{-rz}$ the Riesz potential part of $r(V+P)$ tends to zero in local $L^1$ on the right half-plane. Indeed the N422 §2 majorant for the integral of the scaled Green kernel is $C_K(1-|w|)$ independently of the center, with limit zero for fixed mass location $w$. Compact inner contributions are negligible by cutting to a smaller collar. The harmonic part has finite outer measure $\nu$. If $|\xi_r-\xi|/r\to\infty$, its scaled Poisson integral tends to zero by dominated convergence including at the atom $\xi$. In any case its limiting upper bound on a fixed compact set $K$ is $C_K\nu(\{\xi\})$, since contributions off that atom tend to zero.

On a small disk about 1, $rV$ stays bounded below by a fixed positive constant. Each step of the chosen word initially has depth between $r$ and $C_1r$ by expansion and its final position. By NEE51-5 §1, a path in a sufficiently small hyperbolic ball moves all its lifts within balls of prescribed bounded hyperbolic radius, even at collisions. Iterate $m$ times along segments from 1. Lifts exist by local properness at each step, the depth bounds up to a fixed factor ensuring none meets an intermediate cut. Thus some final position stays within $O(r)$ of $X(z)$ throughout. The numerator $|X(z)|^2-|Q|^2$ of $\Re H$ is at least a fixed multiple of $r$ by expansion, and the cutoff is 1. Integrate the lower bound for $rV\le r(V+P)$ on this disk. The preceding convergence forces bounded aperture and a positive uniform lower bound on the atom. This proves the assertion. By NEE51-9 each step of such a return therefore has fixed angular centers and a real dilation in the limit.

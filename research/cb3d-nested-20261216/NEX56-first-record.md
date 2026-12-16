# NEX56-07. The first vertical record at a genuinely quadratic high branch

Here is an independent pressure-versus-high-line comparison in the actual one-sheet finite expanding case. Use the rotated physical coordinates of NNT42, $h=k/2>0$, the two actual exponents $\pm h(x+v)$, the weighted nonplane term $G$ of N287 and the near-pole choice of length units there. Write $t=-\log|X|$, $s=\log(1/t)$, $x=\psi(X)$. Let
\[
 \beta=\limsup_{n\to\infty}\frac1n
                \sup_{s(X)\le n,\ X\ {\rm in\ the\ collar}} f(X)
\]
for the full two-sign short log of N442. As usual $\beta$ is finite by NLS45-09 and compact transfer. Choose arbitrary angles $\xi_j$ and $n_j\to\infty$. Suppose for each fixed $0<\delta<1$ there is $c_\delta>0$ such that along the radii $X=\xi_j\exp(-e^{-s})$
\[
       \operatorname{length}\{\psi(X):\,\delta n_j\le s\le n_j\}
                              \le e^{-c_\delta n_j}.                \tag{1}
\]
Physical diameter in (1) suffices as well. Indeed at each level of this interval a one-sided subinterval of fixed length in $s$ is available. Koebe distortion there bounds $d_x=\operatorname{dist}(x,L)$ by a constant times the diameter of the image, and bounds radial speed by $C d_x$. The factor $n_j$ is absorbed by decreasing $c_\delta$. On any disk-hyperbolic ball of a fixed radius about any such point, and for a geodesic segment to any point of that ball, the same exponential length estimate holds by distortion.

For the greatest modulus $Q_1$ of the actual active positions, I obtain
\[
        \limsup_j \frac{Q_1(\xi_j\exp(-e^{-n_j}))}{n_j^2}
                          \le \frac{\beta}{\pi h}.                 \tag{2}
\]
In particular there is no nonzero quadratic coefficient along such radii if $\beta=0$. The argument does not postulate a small high-variable exponential type coefficient. It uses a *first* record in that variable to avoid having to pay the full compact-source bound when freezing the low coordinate.

## 1. A local propagation fact

Suppose $V_j$ are holomorphic on disks around 0 of radii tending to infinity and
\[
      \limsup_j n_j^{-1}\log\sup_{|z|\le R}|V_j(z)|\le C
\]
for every fixed radius $R$, with the same finite $C$. After subselection the normalized log suprema on every fixed positive-radius open disk converge to the same limit $m\in[-\infty,C]$. Indeed take a limit on the unit disk and use three circles with an arbitrarily large outer radius to show equality on all concentric disks, including smaller disks, then on disks with arbitrary centers by the same argument and inclusions. In particular if the limit is finite, no continuum of uniformly positive diameter in a fixed compact disk can have normalized log supremum $\le m-\varepsilon$ along a subsequence. One elementary verification for a path is to restrict to the portion from a chosen point through its first crossing of some fixed small radius, and interpolate on $\lceil a n_j\rceil$ points with equally spaced distances from that point inside that radius. The interpolation weights on a comparable disk cost $\exp(C_0 a n_j)$ by the factorial lower bound on the products of node differences. With an outer contour of eight times the radius the Cauchy interpolation remainder there costs $\exp[(m+o(1))n_j](2/7)^{a n_j}$. Choose $a>0$ small in comparison with $\varepsilon$. This gives a strictly smaller log upper bound on an open disk of uniform radius, impossible after taking a convergent subsequence of the centers. The same argument with the outer contour bound $\exp[(m+\delta_0+o(1))n_j]$ gives some strictly smaller log limit when $\delta_0>0$ is sufficiently small in terms of $\varepsilon$. Only paths and line intervals will be needed.

## 2. Pressure calibration on a radial path

Take any sequence of endpoints on the rays with depth $n\to\infty$ satisfying (1), allowing an appended disk-hyperbolic segment of bounded length. Here the depth of the base of the segment is called $n$ and its final depth is $n+O(1)$. Suppose the final high position $A$ satisfies $|A|\ge c n^2$, $c>0$. We claim
\[
                      h|\Re A|\le(\beta+o(1))n.                    \tag{3}
\]
By NHQ46-01 every position throughout this path has modulus at most $C(1+n)^2$ and real part bounded by $C(1+n)$ in the rotated convention. If a root has modulus $\ge c' n^2$ it is simple and alone at this scale, since all the other positions have modulus $O(\sqrt n)$ by NLS45-09. Consequently the high graph can be followed continuously backwards at least to any smaller fixed quadratic cutoff, with no critical point of this projection. Fix the sign $\sigma=\pm1$ of $\Im A$ after extraction and put $R_1=|\Im A|$. Take any fixed $e>0$ and choose $r_0>0$ much smaller than $c$, with $r_0$ small in terms of $e$ and of the fixed constants in N454. Choose $\delta>0$ still smaller, so that $C(1+\delta n)^2<r_0n^2/2$ for large $n$ and the earlier short-log bound $(\beta+o(1))\delta n$ is at most $en/8$. The high path thus traverses every level $\sigma\Im A=r$ between $r_0n^2$ and $R_1$. Use the final connected portion at or above $r_0n^2$. Both physical signs are continued along it from the actual terminal determination. Even if two determinations agree at an exceptional value, the analytic root identities continue on this simple graph. All its arguments are far in the same half-plane. Signs of square roots can be fixed there.

Freeze the low variable at the earlier point $x_0$ of depth $\delta n$. For either true sign $g=\pm h$, take $V(v)=G_g(x_0,v)$ on the vertical high ray $v=i\sigma r$ from $r=1$ onward, with the determination obtained by moving back along the low path and using the high half-plane. The small bounded turn to a fixed short anchor is harmless. The choice is coherent on the high path by continuation on the product of the low interval and the remote half-plane. N454 and the radial length estimate N444 up to depth $\delta n$ give
\[
      \log^+ |V(v)|\le(\beta+o(1))\delta n+C\sqrt{|v|}+O(\log n)      \tag{4}
\]
for $|v|\ge1$ on these determinations. In particular, by choosing $r_0,\delta$ as above the bound is $<en/2$ for $1\le |v|\le 2r_0n^2$. We will show
\[
          \log^+ |V(i\sigma r)|<(\beta+e)n
                           \qquad (1\le r\le R_1).                 \tag{5}
\]

If (5) fails let $R$ be the first equality, $m=\beta+e$. For every fixed $K$ and every $r_0n^2\le r\le R$ the log upper bound on
$|v-i\sigma r|\le K n$ is $(m+o(1))n$, uniformly in $r$. Otherwise center at a violating sequence and use §1 with $v=i\sigma r+n z$. Bound (4) gives the required common upper exponent, since $r\le C n^2$ and $K$ is fixed before $n\to\infty$. A larger limiting exponent is inconsistent with the vertical line segment of length $n$ just below that center, where the exponent is at most $m$. For the centered disks at $i\sigma R$ the common limiting exponent is exactly $m$ by the attained value. Together with (4) this prices all the earlier vertical ray and the fixed-$K$ horizontal offsets from this last center.

Now on the product of the low path after $x_0$ and a high path from the short anchor up the vertical ray to $i\sigma R$ and into any such last disk, the low initial data at the short anchor cost at most $\exp((\beta+o(1))n)$ and the initial trace at $x_0$ costs at most $\exp((m+o(1))n)$. The multiplier $g^2+1/(4(x-v)^2)$ is bounded on this rectangle. Its double integral norm is at most $C n^2\exp(-c_\delta n)$ by (1). Absorbing the mixed term and subtracting the frozen value gives, uniformly on the low interval and last disk,
\[
              |G_g(x,v)-V(v)|\le \exp((m-\varepsilon)n)            \tag{6}
\]
for some $\varepsilon>0$ independent of $n$. The short trace difference is included here, using the strict $e$ margin.

At a true high position,
\[
                   G_g(x,v)=-\sqrt{x-v}\,e^{g(x+v)}.
\]
The high path crosses the horizontal level $R$ within $C n$ of $i\sigma R$ and contains a connected subpath of diameter at least $n$ starting there and staying in a fixed $K n$ disk. To see this follow it backwards toward the level $r_0n^2$, recalling $R\ge2r_0n^2$. On this subpath (6) first gives $g\Re v\le(m+o(1))n$. The exponential low displacement permits freezing the square root and $e^{g x}$ as well, so that
\[
             |V(v)+\sqrt{x_0-v}\,e^{g(x_0+v)}|
                          \le \exp((m-\varepsilon')n)              \tag{7}
\]
with $\varepsilon'>0$. In the variable $z=(v-i\sigma R)/n$ extract a limit of the starting point of that subpath. On a small fixed disk about that point the left side of (7) has ambient log upper bound $(m+\delta_0+o(1))n$ for arbitrarily small fixed $\delta_0>0$ by shrinking the disk, since $g\Re z$ at the limit center is at most $m$. Apply the last interpolation assertion of §1 to the initial crossing of a sufficiently small concentric radius. On a whole smaller disk about the limit point the left side then has log upper bound $(m-\varepsilon'')n$ with $\varepsilon''>0$. In a further open subdisk on the side $g\Re z<m$, the prescribed plane also has exponent strictly below $m$. This makes the frozen $V$ smaller than $m$ there, contradicting the common local exponent at the center $i\sigma R$. This proves (5).

Apply the same uniform disk argument to the full ray through $R_1$ using (5). Its log upper bound on fixed-$K$ terminal disks is at most $(\beta+e+o(1))n$. Propagate to the final point on the low path by the bounded multiplier and (1) as above. Both real signs of the true unit incident then imply $h|\Re A|\le(\beta+e+o(1))n$. As $e$ was arbitrary, (3) follows.

## 3. Integrating the strip bound with the sharp constant

Let $S(X)$ be the sum of the $d$ active physical positions, holomorphic through ramification by symmetry. It has $|\Re S|\le C(1+s)$ by NHQ46-01. Its hyperbolic derivative on the near-boundary collar is therefore bounded by $C(1+s)$, by the harmonic gradient estimate in a disk-hyperbolic ball of fixed radius. Where $|S|\ge\epsilon s^2$ there is a single quadratic high position and the others are $O(\sqrt s)$. At every such sequence on the indicated rays, $s\in[\delta_1 n_j,n_j]$ with fixed $\delta_1>0$, the same remains true with a smaller $\epsilon$ on every disk-hyperbolic ball of fixed radius, by the derivative bound. The shorter prefixes ending at those levels satisfy (1), and appending a bounded hyperbolic segment preserves the condition as explained at the start. Hence
\[
          \sup_{\text{fixed ball}}|\Re S|\le(\beta/h+o(1))s
\]
by (3), uniformly on those selected levels by subselection. On a disk-hyperbolic ball of radius $T$ the derivative in hyperbolic arclength at the center of a holomorphic map to $|\Re z|\le L$ is at most $2L/(\pi\tanh(T/2))$. Indeed move the center to zero, scale that disk and apply Schwarz–Pick after mapping the vertical strip to the unit disk. Radial hyperbolic speed in $s$ is $1+o(1)$. Taking $T$ arbitrarily large gives
\[
      |dS/ds|\le (2\beta/(\pi h)+o(1))s
\]
along levels above the specified quadratic cutoff in this interval. If the endpoint is above the cutoff, integrate from the last crossing of the cutoff or from $\delta_1 n_j$ if there is none. The initial contribution is at most $(\epsilon+C\delta_1^2+o(1))n_j^2$. Below the cutoff there is nothing to prove. Let $\epsilon,\delta_1$ decrease to zero. The trace differs from a greatest-modulus label by $O(\sqrt{n_j})$ by NLS45-09, giving (2).

Condition (1) is not a consequence of simple connectivity. The comparison retains the full three-dimensional multiplier and the pure high-variable trace in (4), and uses the actual two signs at the crossing. An additional entire belt of positive high-variable type as in R998 destroys the uniform local exponential bound in §1 at imaginary centers of quadratic modulus. No entire physical pair has been excluded solely by this estimate.

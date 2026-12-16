# NDT28. Cross-level area and the absolute scattered profile to linear distances

Work on the single axial puncture alternative of R2243, N183, N187 with the **fixed** test $1\le |T|\le 2$ on both signs, both marks, $J$ the maximum of the weighted modulus there. Use the conformal maps $\Phi_n$, compacta $K_n$, radial sizes $\ell_n$ and $D_n=1+\log(1/\ell_n)=o(\log n)$ as in NHJ27. All angles use normalized measure. Write
\[
 h_n(z)=n-\log J(\Phi_n(z)) .
\]
For $1/4<|z|<1$ this is a nonnegative superharmonic function for large $n$, by the definition of the compacta and the logarithmic analytic maximum. The image is contained in a fixed small disk there by exterior distortion. N187 gives
\[
              h_n(z)\ge c n(1-|z|)/D_n.                            \tag{1}
\]
The radial limits $b=\Phi_n(e^{i\theta})$ have $b\ne0$, $J(b)=e^n$ almost surely. A null set may be deleted at each level below.

There exist arbitrarily large levels such that, outside a set of angles of measure $o(D_n/\log n)$, the following holds for **every** dyadic $1\le j\le n^{3/4}$ and every $r\ge1/2$ with $h_n(r e^{i\theta})\le j$:
\[
          \int_r^1 |\Phi_n'(s e^{i\theta})|\,ds
                     \le \epsilon_n\,j^{3/2}/n,\qquad \epsilon_n\to0. \tag{2}
\]
In particular for any fixed $M$ and the two actual scattered profiles
$G_\sigma(t,b)=\sqrt{t-b}\,s_\sigma(t,b)$ one has at those contacts
\[
 \sup_{1/2\le|t|\le Mn}
     |G_\sigma(t,b)-G_\sigma(1,b)|=o(e^n) .                           \tag{3}
\]
Compare with continuation of all weights on a logarithmic strip covering both turns. Changing the initial mark is also allowed, with the corresponding continuation. The statement is valid also for $M$ increasing sufficiently slowly. Neither an angular derivative hypothesis at the contact nor a full-circle bound at the radius of an arbitrary contact is required.

## 1. Average log deficit on shorter boxes

Fix an angular interval $I$ of length comparable with $v\ll1$, a point above it of depth $1-|z|\in[v/2,v]$ with $h_n(z)\le j$, and $0<u\le v$. Then
\[
 \int_{\theta\in I,\ u/2\le1-r\le u} h_n(r e^{i\theta})\,dr\,d\theta
                          \le C j v u .                              \tag{4}
\]
Indeed if $u\le v/4$, use the concentric annulus with outer radius $s\in[1-u,1-u/2]$ and inner radius $1/3$. The disk Poisson kernel from the chosen point to that outer circle is bounded below by $c/v$ on $I$. The part lost to trajectories first hitting $1/3$ is bounded above by an absolute constant by the disk Poisson kernel there. Integrating the positive superharmonic inequality in $s$ proves (4). For $u>v/4$, the box is covered by a bounded number of overlapping disks of radii comparable with $v$ whose fixed enlargements stay in the annulus. The area mean inequality at the chosen point first controls a disk about that point by $C j v^2$. Propagate to neighboring disks by choosing points of value $\le C'j$ in overlaps of area comparable with $v^2$, then using the area mean inequality at each new point. A bounded chain covers the box, proving (4) also in this range.

## 2. Integrated angular distance

Put $v_j=C_*D_n j/n$ with the constant from (1), and $v=2^{-l}v_j$, $l\ge0$. Partition the circle into intervals $I$ of equal lengths between $v/2$ and $v$, and retain every interval having the point in §1. At a depth scale $u=2^{-p}v$, subdivide each retained interval into $2^p$ equal subintervals $J$. For their boxes
\[
 Q_J=\{r e^{i\theta}:\theta\in J,\ u/2\le1-r\le u\}
\]
denote by $a_J$ the average of $h_n$ and by $b_J=u\sup_{Q_J}|\Phi'_n|$. By (4),
\[
       a_J\le C j2^p,\qquad
       \sum_{J\subset I} a_J |J|\le C j|I| .                       \tag{5}
\]
Koebe distortion via finitely many disks in the box makes the derivative comparable throughout it. If $a_J\le L$, at least half the area has $h_n\le 2L$. Thus
\[
                 b_J^2\le C\int_{Q_J\cap\{h_n\le2L\}}
                                     |\Phi'_n|^2\,dA .               \tag{6}
\]
Use functions $b_p(\theta)$ equal to $b_J$ on each such $J$ and zero outside the retained intervals, suppressing $n,j,l$. For $A\ge1$ let $b_p[A]$ be set to zero also where $a_J>C j2^p/A$, with the constant in (5). For any interval $[n_0,T]$ of sufficiently large levels, restricting to $j\le n^{3/4}$,
\[
        \int^{T}_{n_0}\frac n{D_n}
                      \int b_p[A]^2\,d\theta\,dn
                             \le C\,2^{-l}j^2/A .                   \tag{7}
\]
In fact at each $n$, summing (6) with angular weight at most $u$ costs $C u$ times the area in a fixed physical disk of
\[
             0\le n-\log J(x)\le 2C j2^p/A.
\]
Here $J(x)$ denotes the fixed physical test, not the interval. Multiply by $n/D_n$ and integrate in $n$. Each point costs an interval of length $\le2C j2^p/A$, proving (7). The maps and the estimates can be taken measurable by monotone domain convergence outside the countable discontinuities in the conformal radius as in N187.

Cross terms in the square of the sum over scales are summable **without** a second factor for the number of scales. For $p'<p$ put $A=2^{(p-p')/2}$. The term with $b_p[A]b_{p'}$ costs $\le C2^{-l}j^2 A^{-1/2}$ in (7) by Cauchy–Schwarz. Within any interval $J'$ at depth index $p'$ the other $p$-intervals, with $a_J>C j 2^p/A$, occupy a fraction at most $C'2^{-(p-p')/2}$ by (5), even using the bound on the sum over all of $I$. Since $b_{p'}$ is constant there, Cauchy–Schwarz gives the same bound for this cross term. Nonnegative truncations of the individual $b_p$ only decrease these bounds. Consequently the integral in (7) for the square of the sum over indices $0\le p\le P$ is at most
\[
                         C\,2^{-l}j^2(1+P).                          \tag{8}
\]

For $p>P(n,j,l)=\lceil 12(\log_2\log n+l+\log_2 j+1)\rceil$ use only $b_p[2^{p/2}]$. By (5) the lost angular measure is $\le C2^{-p/2}$ for each $j,l,p$. Summation over $p>P(n,j,l)$ and over all $l,j$ loses $O((\log n)^{-6})$ at that level. The truncated tail has integrated square bounded by $C2^{-l}j^2$ by (7) and the triangle inequality in the weighted $L^2$ norm. On $n\le T$ use $P(T,j,l)$ for (8). Denote the resulting sum at level $n$, with the stated tail cutoff using $P(n,j,l)$, by $B_{j,l}(\theta)$. On every remaining angle the length from a point in an eligible box of depth band $[v/2,v]$ to the terminal point is bounded by $B_{j,l}$. We have
\[
 \int_{n_0}^T \frac n{D_n}\, Q(n)\,dn\ \le C(1+\log\log T),\qquad
 Q(n)=\sum_{1\le j\le n^{3/4},\,j\ {\rm dyadic}}\sum_{l\ge0}
                       j^{-3}\int B_{j,l}^2\,d\theta .              \tag{9}
\]
The sums converge by the factor $2^{-l}j^{-1}$ even with the extra $l+\log j$. In applying these inequalities one may cover interval endpoints twice, as this affects neither integrals nor the claims almost everywhere.

**Selection.** The logarithmic loss in (9) requires care. For $T\to\infty$ that inequality alone gives a bounded liminf for $n^2 Q(n)\log n/D_n$, not necessarily a vanishing one. In fact the left side of (9) is $o(\log\log T)$: first keep only levels $\ge n_1$ in (7), so the fixed disk there can be taken of radius $\sup_{n\ge n_1} C\ell_n\to0$ by distortion. Thus the right side of each (7), then (8) and (9), acquires the area of that disk as a factor, with the constants independent of $n_1$. Earlier levels have finite total cost. As $\int^{T} dn/(n\log n)=\log\log T+O(1)$, we can therefore select levels with
\[
                       n^2 Q(n)=o(D_n/\log n).
\]
Markov's inequality with a sufficiently slow $\epsilon_n\to0$, and the deleted angles of the tail, prove (2) simultaneously at every indicated depth and level $j$.

## 3. The actual scattered wave

On the final radial part $1/2\le r<1$ put $x=\Phi_n(re^{i\theta})$. Almost surely the total length on this portion is finite, and outside an additional $o(D_n/\log n)$ angular set it is bounded by $\log n$, by area and Cauchy–Schwarz. Along the earlier part from $r_0=C_0\ell_n$ to $1/2$ use the same start as in NMA26-price, chosen with $|x|<1/8$. This earlier length is bounded and has $J/e^n\le e^{-cn/D_n}$. Use the mixed evolution in the $x$ variable for $H_\sigma=\partial_t G_\sigma$ on the enlarged two-turn strip with $3/8\le |t|\le 2Mn$. Between two physical endpoints the homogeneous propagator has norm $\le C_M\exp(C_M\sqrt{n|x-x'|})$ by the two ordered integrations in NMA26-price. The inhomogeneous term is $V(t-x)G_\sigma(1,x)$, with $|V|\le C$ on this strip. Integrate the variation-of-constants formula along the **actual** path. The initial profile and derivative have norm at most $\exp(C_M\sqrt n)$ by R2243 on the compact starting annulus. The terms from that start, the early arc, and the bounded plane subtracted from the anchor are $o(e^n/n)$ at the endpoint, since $D_n=o(\log n)$. On the later path the portion with $h_n$ above the last dyadic $j\le n^{3/4}$ contributes $o(e^n/n)$ also, since the propagator costs at most $C_M\exp(C_M\sqrt n)$ by bounded endpoints.

On every other portion split by $j/2<h_n\le j$ (including $0\le h_n\le1$ at the first step), both its **total** length and the displacement from every point of it to the terminal point are bounded by (2), using the infimum of the eligible radii. Therefore
\[
 n e^{-n}\|H_\sigma(\cdot,b)\|
 \le o(1)+C_M\epsilon_n
     \sum_{j\ge1,\ j\ {\rm dyadic}}
           j^{3/2}\exp(-j/2+C_M\sqrt{\epsilon_n}\, j^{3/4})=o(1).
\]
Contour lengths in $t$ at most $C_M n$ give (3). No analytic extension across the center of $K_n$ was made. The homogeneous propagator may use a straight segment in its analytic coefficient as in N187; the actual forcing uses only the accessible exterior.

## 4. Uniformity along paths

A further consequence on the *same* selected levels is useful. Consider a planar Brownian projection started anywhere in a fixed compact punctured annulus (time change allowed) and stopped on first reaching $K_n$. Then, with failure probability $o(D_n/\log n)$, (3) holds **simultaneously** whenever the path is inside the small physical disk, $|z|>1/2$, $h_n(z)\le1$, including the terminal point. Here $z=\Phi_n^{-1}(x)$.

In fact, for any interior point $z$ with the indicated bounds choose $j=1$ and the dyadic $v$ and retained interval $I$ of that depth. If any angle $\theta$ of $I$ belongs to the all-scale good set above, approach $z$ radially along $\theta$ up to depth $1-|z|$, then transversely along that circle in $I$. The transverse length in the physical plane is at most $C b_0(\theta)$ by distortion, with $p=0$ in the box notation. At this retained interval $b_0(\theta)\le B_{1,l}(\theta)\le\epsilon_n/n$. The earlier radial lengths and the argument of §3 then give (3) at $z$: the extra distance for any portion is $\le C\epsilon_n/n$ and the added forcing costs $O(\epsilon_n e^n/n)$ in the derivative norm. Use both determinations. A failure therefore requires the entire angle interval $I$ to be in the deleted set. At that point the disk Poisson probability of terminating inside $I$ is bounded below by a universal constant. Equivalently the bounded martingale of the conditional probability of hitting the deleted set has reached this constant. Its starting value is $o(D_n/\log n)$ by the bounded Poisson density from the fixed starting annulus. The maximal inequality proves the assertion, with the contact itself handled by §3. This estimate applies to each of finitely many vertices in a stipulated diagram. Each marginal may be continued separately to the boundary after the diagram's common first stop.

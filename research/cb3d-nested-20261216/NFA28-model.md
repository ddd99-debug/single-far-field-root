# NFA28. A marked angular countertest with two nested real circuits

This tests the proposed exchange of slopes at the angular face, including N207, the size conclusion of N209, and the count and gap conclusions of NFA28. It is **not** a physical counterexample. In particular the analytic divisor here varies with the level and is not a pair of actual Helmholtz fields. The true horizontal growing-line law is deliberately tested below.

Take $n\to\infty$, $L=\log n$, $D_*=\sqrt L$, $d=e^{-D_*}$ and $m=\lceil2\sqrt L\rceil$. Use the disk $K=\{|x|\le d\}$ with $\Phi(z)=d/z$ and the same map for $y=\Phi(w)$. Put $r^2=zw$ on the genuine double cover, so $d/r$ is the physical spherical radius on a chosen mark. Define
\[
   P(v)=(1-v)(1-v/4)(1+5v/4),\qquad C=\sqrt{n/d},
\]
and on the twice punctured product use the reduced marked divisor
\[
             P(r^2/d^2)-C r(z^m+w^m)=0.                              \tag{1}
\]
Both projections are nonconstant on every component, as is seen by fixing one coordinate and using the nonconstant polynomial of degree $2m+1$ in $r$ with constant term 1. The divisor respects swap and conjugation. Neither axis $z=0$ or $w=0$ is approached with the other variable bounded, by the constant term when the variables belong to a fixed such problem. In particular both Green coordinates above positive cutoffs have compact joint support. No simultaneous escape of the two physical heights occurs. N207's proof applies to this analytic incidence.

## Physical geometry only

On the real meridian let $z=d u e^{i\theta}$, $w=\bar z$, $r=d u$, with $u>0$. Then (1) reads
\[
                 P(u^2)=2 C d^{m+1} u^{m+1}\cos(m\theta).
\]
For $1/2\le u\le 3$ the right side tends to zero with every fixed number of derivatives, since $mD_*\ge2L$ and $\log C=(L+D_*)/2$. The simple positive roots at $u=1,2$ give analytic periodic solutions near those values, separated uniformly. In physical coordinates $x=e^{-i\theta}/u$, $y=\bar x$. Each solution is analytic in $\cos\theta$ by the Chebyshev polynomial identity. The resulting radial graphs rotated about the axis give two smooth strictly nested star-shaped obstacles meeting both poles. They have connected material, full connected boundary and connected exterior. Their presence is a test of the geometry alone.

## Whole boundary counts and small weights

For $|z|=1$, write $w=r^2/z$ and divide (1) by $C z^m$. The equation is
\[
      r+z^{-2m}r^{2m+1}=(C z^m)^{-1}P(r^2/d^2).                     \tag{2}
\]
There is one root
\[
           r=(C z^m)^{-1}(1+o(1)),\quad
           y=n z^{2m+1}(1+o(1)),
\]
uniformly on the circle. Indeed apply Rouché on $|r|=2/C$ using $P(0)=1$, and substitute into (2). This is one **marked** root. The other $2m$ roots are near
\[
       r_j^0=z\exp(i\chi_j),\quad \chi_j=(2j+1)\pi/(2m),
                     \qquad 0\le j<2m .
\]
Put $\eta=d^{-6}/C=n^{-1/2+o(1)}$. On pairwise disjoint disks of radius $A\eta/m$ about $r_j^0$, the derivative of the left at the center is $-2m$ and its second derivative is $O(m^2)$ uniformly for fixed $A$. The right side is $O(\eta)$ with first derivative $O(\eta)$. For sufficiently large fixed $A$, Rouché gives precisely one root in each disk, and
\[
             r_j=r_j^0-\frac{P((r_j^0)^2/d^2)}{2m C z^m}
                             +O(\eta^2/m).                          \tag{3}
\]
All roots are accounted for with multiplicity and are simple over this contour. At the low roots $|w|=1+O(\eta/m)$, $|y|=d(1+O(\eta/m))$. Thus there is precisely one high root, no root in $B\le |y|\le n^{1-\epsilon}$ for fixed $B,\epsilon>0$ and all large $n$, and the **sum** of all low $g(y)$ is $O(\eta)$ uniformly in $z$. The same integral bound holds in the $\limsup_{\delta\downarrow0}$ form of N209 by continuous dependence on the roots of (2) at fixed $n$. Here $f_n(1)=\log n+o(1)$, $\alpha_n=1$.

Nevertheless the expected number of exterior low roots is $(1+o(1))m$. In fact $P(v)$ has leading coefficient $5/16$, so writing $z=e^{i\theta}$,
\[
       |r_j|^2-1
          =-\frac{\eta}{m}\left\{\frac5{16}
                \cos((5-m)\theta+5\chi_j)+O(d^2+\eta)\right\}.
\]
The cosine is positive for half the angles up to an exceptional proportion $O(d^2+\eta)$ from the error. For each fixed large $n$ ties are null since a nonconstant real analytic function has isolated zeros and the estimates give both signs. Consequently the limit of half the slope count in N207 (3) as $\delta\downarrow0$ is $1+(1+o(1))m$. But the difference quotient at every fixed positive thickness $h$, measured as $[F(0+,0)-F(0+,h)]/h$ in NFA28-energy, tends to $1$ by the $O(\eta)$ **total** weight estimate. On the physical interior the two real circuits are still present for all large $n$. Thus even the marked analytic symmetry, geometric legality, and positive angular-transport identities alone do not justify exchanging these limiting slopes.

In this example the sole high modulus divided by $n$ tends to $1$ while the high complex variable divided by $n$ tends in distribution to uniform arclength on the unit circle. This contradicts the physical horizontal-line law of NHJ27-lines. There is also no single common divisor or true pressure at different $n$. The example therefore leaves open a possible obstruction from the actual change of physical level and signed phases. 

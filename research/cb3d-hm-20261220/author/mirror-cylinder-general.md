# Removing all transverse symmetry at the circular opening

HM author proof, using the multiplier calculations in [mirror-cylinder.md](mirror-cylinder.md). Here the zeroth angular order of the actual incident plane is decisive. We retain the full positive hidden wall and the true outgoing end.

## 1. Result

In the geometry of §1 of that proof let the radius be $R$, with the rim at $x=0$, and let
\[
             h_-=\max\{0,-\min_{|u|\le R}f(u)\}.
\]
Require **no** symmetry of $f$ in the horizontal variables. Keep only the actual mirror-pair question with $d$ parallel to the mirror. The material away from the prescribed graph and exterior plane can be arbitrary subject to those hypotheses and the original CB conditions.

There are absolute constants $\delta>0$ and $c_0>0$ such that a mirror match is impossible if
\[
             c=kR<c_0,\qquad k h_-\le c^{-\delta}.                \tag{A1}
\]
In particular there is no bound at all on the height of the positive hidden wall. The depth of the negative annulus can be any prescribed number of wavelengths by taking the opening sufficiently small. Even the negative depth can grow by a power of $1/c$ in wavelengths. The rest of either body can be large independently. The sign choice $h_-$ rather than $\|f\|_\infty$ matters.

After scaling to $R=1$, use $t=-x$, $r=|u|$, $H=h_-/R$, $L=\log(1/c)$. Keep the full physical plane $p=e^{icd'\cdot u}$ and genuine physical field $U$ on the inner graph domain. The trace $a=U|_{r=1}$ and radial derivative $b=\partial_r U|_{r=1}$ are taken for $t\ge0$ and extended evenly in $t$. As before
\[
                          a(0,\phi)=b(0,\phi)=0
\]
at a match, by the two tangential derivatives of the Dirichlet trace and the plane derivative. More precisely the two graph tangential derivatives together with the zero plane derivative make the full gradient zero. This includes smooth nonradial graphs. Use $\|\cdot\|_\infty$ on the whole cylindrical side.

Define $W,N_\pm,D,g,j$ by (N3)–(N4) with all angular orders and the present $p$. In particular $W$ solves the modified exterior equation, $j=b-\partial_r W=g+Da$. All uses of that construction except the odd projection and the odd estimates apply verbatim. The even-reflected physical field, before the replacement by $W$, is defined and outgoing on the full complement of the compact cylinder
\[
                            r\le1,\qquad |t|\le H .
\]
Indeed on the half $t>H$ the graph restriction covers the complete disk. On $r>1$ there is the zero plane derivative. At the free end the reflected field agrees with the actual physical field by evenness in the unbounded common fluid. **The height of the positive cap does not enter this cylinder.**


## 2. Positivity and a priori bounds from the jump

Write
\[
 P=
   \begin{cases}
       J_0(cr)/J_0(c), & r\le1,\\
       K_0(cr)/K_0(c), & r\ge1 ,
   \end{cases}
 \qquad
      \lambda=cJ_0'(c)/J_0(c)+M_0(c^2)=L^{-1}+O(L^{-2}).
\]
For sufficiently small $c$ this function is positive and the jump $\lambda$ is strictly positive. The estimate follows from the small-argument zero-order calculation in §4 of [mirror-cylinder.md](mirror-cylinder.md) and the regular Bessel series. Glue $U$ to $W$ on $t>-h(u)$ as before, where $h$ is the scaled graph extended by zero off the disk.

Comparison holds on this full domain without an angular Dirichlet condition. Indeed if $w$ is a continuous piecewise real solution with nonnegative graph data and jump, zero exterior Neumann data and the same $O(T)$ squared integral growth in $|t|\le T$ as before, test by its negative part with a squared cut-off. For a compactly supported energy function $v$ with zero graph data the form obeys
\[
 \begin{split}
 \mathcal E(v)
   &=\int |\nabla v|^2-c^2\int_{r<1}|v|^2+c^2\int_{r>1}|v|^2\\
   &=\int P^2|\nabla(v/P)|^2
                    +\lambda\int_{r=1,t>0}|v|^2.                 \tag{A2}
 \end{split}
\]
Expand the square and integrate by parts on the two sides. The graph term is zero, the exterior Neumann term for $P$ is zero, and $P=1$ on the side. Use a cut-off $\chi$ in both $r$ and $|t|$, equal to one up to $T$ and zero after $2T$, with $|\nabla\chi|\le C/T$. For $v=\chi w_-$ the sign assumptions imply $\mathcal E(v)\le\int w_-^2|\nabla\chi|^2=O(T^{-1})$. Sending $T$ to infinity in (A2) gives zero gradient of $w_-/P$ locally and zero side trace. The domain is connected, so $w\ge0$. The growth constants can depend arbitrarily on the individual candidate.


Apply comparison to $\|j\|_\infty P/\lambda$ minus every real projection of the glued field. With
\[
                         B=1+\|j\|_\infty/\lambda
\]
this proves
\[
       \|a\|_\infty\le B,\qquad
       |U|\le 2B\ \text{inside the cylinder in }L_f,\qquad
       |W|\le B\ \text{outside}.                                 \tag{A3}
\]
The bound on $P$ is immediate for small $c$ by its series inside and decay and monotonicity outside. For any single physical candidate smoothness, the exterior construction and the outgoing end give finite $\|j\|_\infty$. For example the constant part of $W$ is smooth, and the remainder has bounded local $C^1$ estimates by the regularity of the side data, their fixed-order bounds on unit patches, and the finite energy of the remainder. No uniform bound on these derivatives was used.

## 3. A uniform decay estimate along the cylinder

The true scattered trace satisfies
\[
      |a(t,\phi)-p(1,\phi)|\le
                    C B\min\{1,(H+2)/|t|\}.                      \tag{A4}
\]
Only the estimate for $|t|>2(H+2)$ requires proof. Apply the outgoing three-dimensional Green representation to the physical reflected scattered field outside the cylinder of radius one with caps at $\pm T$, $H+1<T<H+2$. This uses **the true field**, not the modified $W$. The lateral traces are $a-p$ and $b-\partial_r p$. The representation is legitimate up to the lateral rim by continuity of the one-sided field and derivatives. One can first use radius $1+\epsilon$, then pass to the limit. At $t=0$ the reflected traces from the two sides agree through first order by the zero plane derivative. Average the representation in $T$ against a fixed smooth nonnegative function of $T-H$ compactly supported in $(1,2)$ with integral one.

For evaluation at $r=1$, large $|t|$, all kernels and their source derivatives through order two are bounded by $C/|t|$ on the integration surface and on the outer layer $1\le r\le2$ at the same source heights. This follows by direct differentiation of $e^{ic|X-Y|}/(4\pi|X-Y|)$ with $c<1$. On the two caps the fields themselves are bounded by $C B$ by (A3) and reflection. The normal derivative term there can be integrated by parts in $T$ after averaging, since the disk coordinates are fixed and the weight vanishes at both ends. Its contribution and the direct cap terms are $O(B/|t|)$.


On the lateral side the averaged cut-off is a smooth function $\eta(s)$ of source height $s$, equal to one for $|s|\le H+1$ and supported in $|s|\le H+2$, with first two derivatives absolutely bounded. Replace $b$ by $j+\partial_r W$ using its even extension. All terms except the one with $\partial_r W$ are bounded by $C B(H+2)/|t|$ by area. To bound this last pairing take an extension of the test $\eta(s)$ times the Green kernel to $1\le r\le2$ by the same expression times a radial cut-off equal to one near one and zero before two. Its first two derivatives and values are still $O(1/|t|)$. Green's second identity with $W$ in that layer replaces the unknown derivative by the product of the boundary value with the test derivative and the volume integral of $W$ times the modified operator on the test. The layer volume in use is $O(H+2)$. The bound (A3) gives the same claimed estimate. This proves (A4). In particular the estimate costs one power of the length, with **no pressure norm** on a potentially complicated graph.

## 4. The true zero-order operator

We prove
\[
 \begin{split}
      \|g-L^{-1}\|_\infty&\le C L^{-2},\\
      \|Da\|_\infty&\le
                C B\,\frac{1+\log(2+c(H+2))}{L^2}.               \tag{A5}
 \end{split}
\]
The small-argument calculation of (N8) before the order-one recurrence gives
\[
        M_0(c^2)=L^{-1}+O(L^{-2}),\qquad
        M_0(-c^2-i0)=L^{-1}+O(L^{-2}).
\]
Indeed the inverse negative logarithmic derivative with respect to logarithmic radius gives $1/M_0=L+O(1)$ on both branches. The error bounds here and below are absolute. Since $p=1+O(c)$ in fixed $C^l$ norms on the disk, summation over nonzero orders as in (N8) gives the first bound of (A5).

For $m=0$ extend (N6) by using zero in place of $m$. Its proof is unchanged except for the minimum radial energy as $s\downarrow0$. This tends to zero by a logarithmic cut-off, or directly by the expansion above. The density satisfies for sufficiently small $q_0>0$
\[
  0<w_0(q)\le C/(1+|\log q|)^2\quad (0<q<q_0),\qquad
                \int_{q_0}^\infty w_0(q)q^{-2}dq<\infty.          \tag{A6}
\]


The density is increasing on $(0,q_0)$ after decreasing $q_0$. In fact the Riccati identity used in (N8) gives $q w'_0=\Re M_0(-q-i0)\,w_0$, and the real part is positive by the expansion. It follows that
\[
    M_0'(c^2)=\int_0^\infty\frac{w_0(q)}{(q+c^2)^2}\,dq
                            \le C c^{-2}L^{-2}.
\]
For $q<c$ use the logarithmic bound at $c$ and integrate the rational factor, and for $q\ge c$ use (A6) and boundedness on the intervening compact interval.

First control all nonzero orders. Apply (N9) to $a$ minus its angular mean, with both sine and cosine modes. The remainder has operator norm $O(c^2)$ in the unweighted sup norm by (N11), as the coefficient bound is immediate and we no longer even need the factor $m$. For the first derivative term use the full-circle version of the argument of (N10), comparing the exterior modified field and its mass derivative now with the zeroth-order radial solution and derivative. There is no Dirichlet symmetry plane in this comparison. It gives the operator bound $2c^2M_0'(c^2)\le C/L^2$. Thus all nonzero orders together cost at most $C B/L^2$.

For the zero order write the mean trace as a constant (the angular mean of $p|_{r=1}$) plus a function $A(t)$ obeying (A4). On the constant the multiplier $M_0(c^2)-M_0(-c^2-i0)$ costs $O(L^{-2})$. The kernel acting on $A$ is the inverse Fourier transform of
\[
   \int_0^\infty w_0(q)
      \left(\frac{1}{q+\xi^2-c^2-i0}
                       -\frac{1}{q+\xi^2+c^2}\right)dq .          \tag{A7}
\]
For $q\ge2c^2$ the kernel has $L^1$ norm at most
\[
                  Cc^2\int_{2c^2}^\infty w_0(q)q^{-2}dq
                                       \le C/L^2
\]
by convolution of the two decaying kernels and the preceding split at $q=c$. The modified term alone for $0<q<2c^2$ has norm $O(L^{-2})$ by (A6).


For the outgoing term on that interval use (N14) with $B_0(s)=w_0(c^2s)$ on $[0,2]$. The bound (A6) and monotonicity give both a supremum and a total variation at most $C/L^2$. One integration by parts when $c|t|\ge1$, and direct estimation otherwise, give the kernel bound
\[
                         \frac{C c}{L^2(1+c|t|)}.                \tag{A8}
\]
The estimate intentionally stops before a second integration by parts. The zero-order endpoint has much weaker regularity. The kernel here is in $L^2$, and the bound (A4) also gives $A\in L^2$. To verify the Fourier reading there is no hidden point distribution in (A8), since the explicit inverse is in $L^2$ and agrees with (A7) on intervals away from $\pm c$ by the limiting argument for (N14). The $L^2$ convolution against $A$ is a bounded function with the expected product transform by Plancherel and approximation.

It remains to estimate
\[
   \sup_s\int_{\mathbb R}\frac{c}{1+c|s-t|}
                      \min(1,(H+2)/|t|)\,dt
                           \le C(1+\log(2+c(H+2))).
\]
The supremum is attained at $s=0$ by writing both symmetric decreasing factors as positive integrals of indicators of centered intervals, for which overlap is maximal at zero shift. Integrate up to $H+2$ and then use the tail bound $(H+2)/|t|^2$. Thus (A8), (A4) and the preceding bounds give (A5).

## 5. Closing the physical test

Under (A1), $\log(2+c(H+2))\le C+\delta L$. Therefore from $j=g+Da$, (A3) and (A5),
\[
          \|j-L^{-1}\|_\infty\le
                           C B(\delta+L^{-1})/L .                 \tag{A9}
\]
Choose $\delta$ small and then $c_0$ small so $C(\delta+L^{-1})\le1/16$ and $\lambda\ge1/(2L)$. It follows that $B\le 1+2(1+B/16)$, hence $B\le4$. Consequently $\Re j\ge 3/(4L)$ uniformly, including at $t=0$ by continuity.


Comparison (A2) applied to the real part of the glued solution gives $\Re W\ge0$ on $r>1,t>0$, and on $t=0$ by continuity. Its value at $r=1,t=0$ is zero. Thus $\partial_r\Re W\ge0$ there. Since the genuine radial derivative $b$ vanishes at the same rim, (N4) gives $\Re j\le0$, contradicting (A9).

For example the completion in §7 of [mirror-cylinder.md](mirror-cylinder.md) now allows multiplication of the inner graph near the disk by
\[
             1+\epsilon'\frac{z}{R}\exp[-R^4/(R^2-r^2)^2]
\]
with small nonzero $\epsilon'$ and flat continuation at $R$. This breaks the transverse reflection used there while retaining $J$. One may equally use arbitrary positive smooth multipliers on compact subregions, keep the negative depth within (A1) with strict margin and increase the positive cap without bound, increasing the upper and fold heights as necessary. Ordering, signs, the two crossings and the free paths are unchanged. The theorem does not depend on any analytic continuation of the back face.

The argument stops at the actual normalized estimate (A9). For unrestricted negative depths the absolute convolution step from (A8) to (A5) does not provide a small constant. For fixed non-small apertures even the sign estimates for the incident side map were not established. There is no conclusion about unrestricted mirror geometries or about general CB.


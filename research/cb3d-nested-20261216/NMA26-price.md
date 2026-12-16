# NMA26. Prices of high contacts and an expanding gap in the weighted count

The setting and all measures are those of NMA26-reciprocal. Use the fixed compactum test $1\le |T|\le 2$ of N187. Write $D_n=1+\log(1/\ell_n)$ and
\[
               f_n(R)=m_n(\log R),\qquad
               \alpha_n=\mu_n\{|y|>B\}
\]
for a fixed $B>0$. For all sufficiently large $n$ one has
\[
       f_n(B)\le(\log n+C_B)\alpha_n+C_Be^{-cn}.                       \tag{1}
\]
For any $S$ between $\max(4,B)$ and $c_* n$ with sufficiently small fixed $c_*>0$, one has
\[
       \mu_n\{B\le |y|\le S\}
            \le C_B(1+\log S)\frac{S^2D_n\ell_n^2}{n}.               \tag{2}
\]
All labels and all projection multiplicities are included. Thus for $0<\gamma<1/2$ the reciprocal formula gives
\[
 f_n(B)\ge(\gamma\log n-\log B)
          \{\alpha_n-O_B((1+\log n)n^{2\gamma-1})\}.
\]
For the swap-invariant union used in (8) of NMA26-reciprocal,
\[
  f_n(B)\ge \tfrac13\log^+\frac{M(1/(2\ell_n))}{B},
  \qquad
  \mu_n\{|y|>n^\gamma\}\ \ge\
       \frac{c_B\log M(1/(2\ell_n))}{\log n} .                        \tag{3}
\]
Indeed $g_{K_n}(x)\ge\log^+(|x|/\ell_n)$ by inclusion in the disk and Green monotonicity. Apply NTH-02 at radii $B$ and $1/\ell_n$, using its subharmonic maximum-to-mean bound. The logarithm on the right grows faster than $D_n$ by N119, so the error in (2) is negligible here. This does not imply a lower bound larger than one.

## Upper price

Use $x(r)=\Phi_n(r e^{i\theta})$ from $r_0=C_*\ell_n$ to $1$, as in N187. For fixed $B$, $C_*$ can be chosen so large that these $x$ are in a fixed disk of radius much smaller than $\min(1,B)$. The starting values at $r_0$ are in a compact punctured annulus independent of $n$. The length up to $r=1/2$ is bounded uniformly by N183 (4). Put
\[
 A(\theta)=\int_{1/2}^1|\Phi_n'(r e^{i\theta})|^2\,dr,\qquad
 {\bf E} A\le C\ell_n^2
\]
by the area formula. Here expectation is normalized angular integration. The total length is at most $C+\sqrt{A}$.

The argument in NMA26-reciprocal §3 for the weighted scattered term $G=\sqrt{t-x}\,s_\sigma(t,x)$ gives for $|t|=R\ge 3$ along the path, including both marks,
\[
       |s_\sigma(t,x)| \le
                C e^{C\sqrt R}\{1+e^n(1+\sqrt A)\}.                  \tag{4}
\]
The homogeneous estimate there is uniform in the two endpoints of the $x$ paths and the initial data bound is uniform now by the fixed initial annulus. At $R=M_0 n$ for a sufficiently large fixed constant $M_0$ and $|\Im y|\ge4n/k$, divide both true radial totals of the growing sign by the prescribed plane. The product has logarithmic positive part bounded by $C e^{-cn}(1+\sqrt A)$ and the initial product has distance at most $C e^{-cn}$ from one. The annular Jensen argument of that section gives $F_n(y)\le C e^{-cn}$ on the indicated part of the circle. On the remaining belt $F_n(y)\le 3 f_n(M_0 n/2)$ by the same Poisson comparison using the truncated traces. Take $M_0$ so large that the belt occupies at most $1/6$ of the circle. Then
\[
       f_n(M_0 n)\le C e^{-cn}+\tfrac12 f_n(M_0 n/2)
                \le C e^{-cn}+\tfrac12\{f_n(M_0 n)+(\log 2)\alpha_n\}.
\]
The last inequality uses (7) of NMA26-reciprocal. Integrating that slope bound down to $B$ proves (1).

## Moving-band multiplicity

Work on a finite logarithmic strip of $t$ containing $b_0<|t|<eS$ and at least two turns with margins, where $b_0$ is fixed much smaller than $B$ and 1. The initial $x$ cutoff above is chosen much smaller than $b_0$. For the scattered term $H=G_t$, the homogeneous propagator between two $x$ endpoints $x_1,x_2$ has bound
\[
                   \|W(x_2,x_1)\|
                       \le C\exp(C\sqrt{S |x_2-x_1|}).
\]
This follows from the two ordered integrations of NMA26-reciprocal §3 with $|x_2-x_1|^j$ retained in the $j$th term. The propagator uses a straight segment in the homogeneous equation only. The source $G(1,x)$ is integrated along the actual path. The early path to $r=1/2$ has bounded length, and $J/e^n\le\exp(-c n/D_n)$ there by N187. Its contribution to $S e^{-n}\|H\|$ at the endpoint is $o(1)$ uniformly for $S\le c_* n$, by the propagator bound. The initial term is also $o(1)$ by the fixed compact starting annulus estimate. Subtracting the plane at $t=1$ costs a bounded term, which on the late path can be included in $C e^{n-c n(1-r)/D_n}$ by decreasing $c$. The derivative of the weighted plane added back over the whole $t$ band costs at most $C e^{C S}$, negligible after normalization for the stated choice of $c_*$.

For the late integration the distance to the endpoint is at most $\sqrt{(1-r)A}$ by Cauchy–Schwarz. Put $P=S^2D_n A/n$. The exponent satisfies
\[
 -c n(1-r)/D_n+C\sqrt S((1-r)A)^{1/4}
             \le -c n(1-r)/(2D_n)+C'P^{1/3}
\]
by maximizing the difference over $1-r\ge0$. Hence a further Cauchy–Schwarz in the radial integral yields
\[
       S e^{-n}\| (Z_\sigma)_t\|
         \le o(1)+C S \sqrt{D_n A/n}\,e^{C P^{1/3}}
         =o(1)+C\sqrt P\,e^{C P^{1/3}}.                               \tag{5}
\]
The values at $x(1)$ are limits along the radial path at almost every angle by finite length and the nonzero terminal mark. There is a sign and an interior $t$ test mark with modulus $e^n$. Paths of length $O(S)$ reach all other comparison points on both marks with continuous weights. Thus there is no zero of that sign on the band when $P$ is below a fixed positive threshold. Above that threshold (5) and integration in $t$ bound its log supremum by $n+C(1+P^{1/3})$.

For clarity about the Jensen cost, the weighted total on the double annulus $b_0<|t|<e S$ is single-valued on the cylinder $\log t$ of period $4\pi i$. Both square roots return after two turns. Its Dirichlet Green function with pole at the maximizing test mark has lower bound $c_B/(1+\log S)$ at every comparison point with $B\le |t|\le S$. On a fixed inner compact band up to $|t|=3$ this follows by comparison with a fixed annulus with room on both sides containing the pole, taking $b_0$ smaller if needed. From 3 to $e S$ compare with the linear function of $\log |t|$ equal to the previous lower bound at 3 and zero at $e S$. Jensen with the maximizing mark then bounds the complete count by $C_B(1+\log S)(1+P^{1/3})$ when $P$ is above the threshold. Projection multiplicities are charged by the zeros just as in N187. Combining both regimes gives the pointwise count bound $C_B(1+\log S)P$. Its angular expectation is (2).

The argument needs the actual two growing plane signs for (1) and the physical puncture and escape premises throughout. A free incident correction would introduce other terms into (4) after division by the plane at the cone. No contradiction for a genuine mixed example is inferred. Even here, none of (1)–(3) controls how the large labels divide among the physical components or forces constancy of their integer count in the conformal angle.

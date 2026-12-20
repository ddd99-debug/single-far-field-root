# One-point tests of true angular phase, intensity and radial separation

**Question.** Does one prescribed unit plane determine a legal three-dimensional smooth sound-soft material by its full complex far-field column? Here we prove a single-point restriction on the [half-turn construction](core.md) using the true angular result of [pressure-azimuth.md](pressure-azimuth.md) and the analytic caps of [spectrum-germ.md](spectrum-germ.md). The new inputs are the reduction to a formal Cartesian jet at one point, including an axis point, and the use of a *single* principal determinant at each separation order. These are author calculations.

## 1. A single true field

Take any original legal material $A$, fixed $k>0$, $p=e^{ikd\cdot X}$ with coefficient one, and the actual total $U=U_A$ with the stated three-dimensional radiation condition on $U-p$. At a point $P\in\partial A$ suppose the true graph over its tangent plane has the Taylor remainder bound
\[
 |h(Y)-T_{N-1}h(Y)|\le C^{N+1}N![\log(e+N)]^N |Y|^N
\]
for all $N\ge1$ on a fixed disk centered at $P$. This is a one-point condition, implied by local Gevrey-2 regularity. It has no crossing-angle hypothesis.

We first record the following consequence of the cap argument. For any real analytic expression in $X$ and finitely many derivatives of the real and imaginary parts of $U$, if its full one-sided formal jet at $P$ vanishes then the expression vanishes on an open part of the true fluid near $P$. This assertion concerns expressions analytic near the evaluated jet values. Formal fractions may be handled by clearing their denominators first.

For a proof, use the estimates (T6) and the zero-coefficient estimate of [spectrum-transfer.md](spectrum-transfer.md), §2. They use only the current one-point bound on $A$, with $q=1$, as detailed in §§2–4 of [spectrum-germ.md](spectrum-germ.md). Substitute the analytic cap fields $v_j$, using also their partners $\overline{v_j(\bar X)}$ for the real and imaginary parts. All fixed derivatives have the same exponentially small consecutive differences on smaller balls and have the correct Taylor limits. By the zero-coefficient estimate the expressions on the caps are $O(e^{-c n_j})$ on a ball of radius $a r_j$, $r_j=\delta/(n_j\log(e+n_j))$, $n_j=2^j$. The same holds for each fixed Cartesian derivative of the expression after a fixed shrink.

Take the complex inward normal line of the fluid at the point, $X=P+zN_A(P)$, $\Re(1/z)>D$ for large fixed $D$. At $|z|\asymp r_j$ in the smaller ball the real disk perpendicular to the normal, centered at $P+\Re z\,N_A$ of radius $|\Im z|$, has a full collar of radius $c|z|^2$ in the fluid, since $\Re z>D|z|^2$ and the wall has quadratic height. The real cap error in (T6), harmonic lifting on real collar balls and the finite-speed wave argument of [spectrum-germ.md](spectrum-germ.md), §5, give the complex estimate for every fixed derivative of $U-v_j$ and of the conjugate partner separately. The derivative costs are powers of $|z|^{-1}$, absorbed by decreasing the exponent. The actual jets stay in the domain of the analytic expression for small enough $z$ by the cap bounds. Each fixed Cartesian derivative of the true expression thus continues on the complex line and decays as
\[
         C_\alpha \exp[-c_\alpha/(|z|\log(e+1/|z|))].
\]
On inverting the line parameter, the negative logarithm on an interior vertical line has divergent integral with weight $(1+t^2)^{-1}$ if the function is nonzero. The disk-map and Fatou proof in §5 there forces vanishing. All Cartesian derivatives are therefore zero at real inner points on the line. Real analyticity of the fluid solution gives the open set assertion. In particular this procedure does not suppose that the Taylor series of $U$ converges at the wall.

## 2. The two determinants

Choose $o$ anywhere on the proposed axis parallel to $d$. Use the globally defined Cartesian differential operators
\[
        T=(d\times(X-o))\cdot\nabla,\qquad D=(X-o)\cdot\nabla .
\]
They commute. In polar coordinates about $o$ they are $\partial_\phi$ and $r\partial_r$. In the field of fractions of the formal Cartesian power series at $P$ take
\[
         H\in\left\{
             \frac{\bar p U}{p\bar U},\
             U\bar U,\
             \frac{TU}{U}-\frac{T\bar U}{\bar U}
                  \right\},
                   \qquad K=L(T)H
\]
for any fixed complex polynomial $L\ne0$. Here fields denote their formal jets. They are not identically zero as series for $U,\bar U$, by the finite order argument of [spectrum-point.md](spectrum-point.md), §5. No value of a pressure quotient at its zero is needed.

For $N\ge0$, $l\ge1$, set $a=(N+1)(l+1)$ and define
\[
       W_{N,l}=\det\left[(T+i m)^j(K^b)\right]_{
             0\le j<a,\ (m,b)\in\{0,\ldots,N\}\times\{0,\ldots,l\}} .
\]
For $M\ge1$ define
\[
                     B_M=\det[D^i T^j K]_{0\le i,j\le M}.
\]
**Claim.** If even **one** $W_{N,l}$ or **one** $B_M$ vanishes as a formal series fraction for one listed observable and one such operator $L$, the entire actual material $A$ is rotational about this axis. Conversely if $A$ is rotational, all these determinants vanish. In particular every one is nonzero in the formal fraction field for a half-turn candidate $A\ne RA$ tested at its own half-turn axis.

Indeed clearing by powers of $U,\bar U$ and of the nonvanishing plane converts the identity to §1. The cleared expression is globally analytic in the connected own fluid, so it vanishes there, and the uncleared equality holds in particular in the large-radius region where $|U|\ge1/2$.

For $W_{N,l}$, take a complete angular circle off the axis at large radius. Multiplying column $(m,b)$ by $e^{im\phi}$ converts the determinant to the angular Wronskian of $e^{im\phi}K^b$. The functions are real analytic in $\phi$. The zero Wronskian gives constant linear dependence on that circle by the elementary distinct-order basis argument of [pressure-azimuth.md](pressure-azimuth.md), §2. Therefore $K$ is algebraic over the Laurent angular variable on every such circle, with no assumption of a uniform relation across radii. The Cartesian determinant never introduced an undefined azimuth at $P$.

For $B_M$, let $D_m=\det[D^i T^jK]_{0\le i,j<m}$. If $K$ is zero on a large-radius box the separation result is immediate. Otherwise choose the largest $m\le M$ for which $D_m$ is not identically zero there. On a smaller box where $D_m\ne0$, solve
\[
                    D^i T^m K=\sum_{j<m} c_j D^i T^jK,
                                  \qquad 0\le i<m .
\]
The same identity holds for $i=m$ by $D_{m+1}=0$. Differentiate the first $m$ equations with $D$ and subtract the next ones. Invertibility gives $Dc_j=0$ for each $j$. At fixed latitude every function of $\phi$ in this radial family thus solves the same scalar order $m$ linear ODE on the angular interval. The coefficients are analytic and independent of the radius. The solution space has dimension $m$, giving the required separation rank on a box. This avoids assuming vanishing of all the other minors.

In either case apply [pressure-azimuth.md](pressure-azimuth.md), §§1–5, at precisely this true field and axis. Its physical steps use the prescribed plane at the end to isolate the angular response, and exclude a transverse actual wall for a finite azimuthal band by the two reversed Laurent polynomials on a true angular graph and their resultant. In particular it does not merely infer shape symmetry from a formal restriction on an arbitrary angular array. Conversely a rotational material has $TU=0$ by covariance of this same incident wave. The formal determinants then vanish since $TK=0$ and the $m=0$ Wronskian columns with $b=0,1$ have zero entries after the first row. This proves the claim.

## 3. Use in the difference room

On a hypothetical matched half-turn pair a smooth physical room field on $B\setminus\overline A$ is the restriction of $U_A$. At any exposed seam point all its Cartesian jets are those of $U_A$ and $U_B$ by taking limits from their genuine sides, using Rellich in the unbounded component first. Thus the determinants can be tested on the formal room jet even at an incident-axis pole. The remainder bound on one actual wall at that point suffices. This test concerns **full formal** vanishing, not a long prefix of zero coefficients, a rank of a numerical matrix or a truncated harmonic solution. Compactly supported nonphysical formal changes and mixed illuminations do not supply the prescribed end term in the angular theorem. The argument does not guarantee the pointwise graph bound anywhere for a general smooth pair.

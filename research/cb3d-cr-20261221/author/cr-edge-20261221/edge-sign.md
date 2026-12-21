# Sign information can replace the decay rate in the confocal case

## SJ1. Statements

Keep the actual one-room mirror geometry and the confocal coordinates (K1). We consider a negative wall whose displacement $H(-x,\theta)$ from the confocal graph $t=0$ has **zero Taylor series** at $x=0$, uniformly around the circle. This assumption also follows under a hypothetical match from the quasi-rotational hypothesis of J and the formal result CP. In this chapter $x>0$ is the absolute value of the negative arm parameter and is unrelated to the original Cartesian coordinate.

**Theorem SJ.** The following geometries cannot match.

1. The negative arm is independent of angle and lies weakly to one side of the confocal graph in a collar. In this rotational case there is no need to assume the zero Taylor series separately, by CP.
2. The negative arm has the stated zero Taylor series and lies weakly to one side of the confocal graph. Its degree-two physical complex amplitude $c$ is nowhere zero. No rotation or angular analyticity is assumed here.
3. More generally in the zero-series case, put $C(\theta)$ equal to the coefficient in $W=C(\theta)st+O((|s|+|t|)^3)$ in the coordinates of (K1), with $W$ the weighted actual common exterior field. The coefficient exists in this form under a hypothetical match and is a nonzero constant multiple of $c$ as a function. It is enough that for some fixed trigonometric polynomial $f$, possibly complex, and $c_*>0$,
$$
       \Re\int_0^{2\pi} f(\theta) C(\theta) H(-x,\theta)\,d\theta
                       \ \ge\ c_* \int_0^{2\pi}|H(-x,\theta)|\,d\theta
                                                                    \tag{SJ1}
$$
for all sufficiently small $x>0$. In this claim one can multiply $f$ by a constant phase. The polynomial and the sign condition are on the **same** data at all these radii.

No quantitative rate of flatness occurs in these exclusions. For assertion 2 use a trigonometric polynomial uniformly approximating $\bar C$ or $-\bar C$ according to the side. Such an approximation is available by smoothness and ordinary Fourier summation. Indeed in a match the homogeneous quadratic is harmonic and vanishes on both characteristic tangent faces, giving the stated form, with $C=4b^2 c$ in the convention of E. Assertion 2 also follows when the sign and lower bound on $C$ are needed only on the angular support of the displacements. If $H$ vanishes identically in a collar the exact confocal case of K applies directly.

We prove assertions 1 and 3 by retaining the error in a smooth auxiliary extension through the negative wall, rather than analytically continuing through it. The extension is used only in the estimates below. The physical field is unchanged.

## SJ2. A smooth extension and its exact differential error

Assume a match. Use the field and common jets of K1, now with only the zero Taylor series assumption. On the closed local half-square $s\ge0$, take the actual glued $W$ for $t\ge0$, and for $t<0$ take a smooth extension of the weighted reflected physical field from its side $s>H(t,\theta)$. Denote the resulting function by $W^*$. Such smooth local extensions exist by the smooth one-sided boundary regularity. One can also construct one in normal coordinates by matching the sequence of normal derivatives on the wall from the interior. For example on the new side use the sum of their normal Taylor terms of degree $j$, each times a cutoff equal to one near zero and supported in a strip of width $\delta_j$. Choose $\delta_j$ small enough that the terms with $j\ge2$ have norm at most $2^{-j}$ up to order $\lfloor j/2\rfloor$, using compactness of the local patch and the positive power left after these derivatives. This yields all prescribed jets and a smooth extension.

The two definitions agree locally across $t=0$ for $s>0$ by the physical reflected fluid condition, and at the origin their derivatives agree to all orders by the common jets. Thus $W^*$ is smooth up to the half-square boundary. The original field solves the equation for $s,t\ge0$ away from the tip because at least one true fluid contains each such point. For $t<0$, the error of the weighted equation is zero on the fluid side and flat at $s=H(t,\theta)$ by the smooth extension. Consequently for every $L\ge1$ and $s\ge0$, it is bounded by
$$
                      C_L |H(t,\theta)|^L
$$
there, by Taylor's theorem since any nonphysical part used has $0\le s\le H(t,\theta)$. The weighted equation in (K1) is (K4) before Fourier projection, with $1/4+\partial_\theta^2$ in place of $1/4-n^2$.

For any fixed projected Fourier mode write $Y=Y^*(s,t)$ and use $V$ from (K4). Then
$$
 \begin{split}
       R(s,t)&=(\partial_s^2+V(s)+\partial_t^2+V(t))Y,\\
 |R(s,-x)|&\le C_L M_L(x),\qquad R(s,x)=0,\quad
        M_L(x)=\frac{1}{2\pi}\int_0^{2\pi}|H(-x,\theta)|^L d\theta .
 \end{split}                                                       \tag{SJ2}
$$
All angular terms in this statement are the true ones in the transformed equation, including the ones differentiated in the smooth extension. No angular derivative estimate of $H$ relative to its value was needed. For this mode set $F(s)=Y(s,0)=Y(0,s)$ on $s>0$ and $g(x)=Y(0,-x)$ on $x>0$. These functions have zero Taylor series at zero.

## SJ3. A real-axis moment estimate

Define $F(\sigma+i\tau)$ on the whole small closed right half-disk by the wave problem (K5) with initial data $Y(\sigma,t),iY_s(\sigma,t)$ of this extension, for every $\sigma\ge0$. The function is smooth up to the boundary by the wave formula there. It is no longer assumed holomorphic. Precisely, if $B$ is the wave solution of (K5), then
$$
       B_\sigma+i B_\tau
$$
satisfies the same wave equation since $(\partial_\sigma+i\partial_\tau)V(\sigma+i\tau)=0$. At time zero its value is zero and its first time derivative is $iR(\sigma,t)$ by direct differentiation. Thus (SJ2) and the one-dimensional d'Alembert estimate on the diamond give
$$
       |\partial_{\bar z} F(\sigma+i\tau)|
                     \le C_L \int_0^{|\tau|} M_L(x)\,dx .        \tag{SJ3}
$$
Indeed the free solution from the initial velocity is one half its integral over a subinterval of $[-|\tau|,|\tau|]$, and the potential part has operator norm less than $1/2$ in the uniform norm for a sufficiently small diamond. The initial trace $F(s)$ is flat. The smooth complex function on the half-disk is flat as well, since (SJ3) gives a flat Cauchy–Riemann error and hence all its Taylor coefficients are determined by those on the positive real ray.

Define $D$ by (K8) with the straight radial path and this $F$. In particular
$$
            D(z)=F(z)+z\int_0^1 K^o(z,h z) F(h z)\,dh .
$$
It too is smooth and flat, and
$$
                 |\partial_{\bar z}D(z)|
                         \le C_L\int_0^{|z|} M_L(x)\,dx          \tag{SJ4}
$$
by (SJ3) and holomorphy of the kernel. At $\sigma=0$ apply the two transmutations of K3 to the imposed wave equation itself. The free wave identity there now gives **exactly**
$$
                D(i x)+D(-i x)-D(x)
                     =g(x)+\int_0^x K^o(x,-h)g(h)\,dh .        \tag{SJ5}
$$
Indeed no shift or limit to an unproved analytic boundary is needed, and the lower real segment contributes just the displayed terms in $g$. All terms from the upper real segment are in $D(x)$.

For $P=2/3+4n$ with $n\ge1$ and fixed small $R_0>0$, integrate (SJ5) against $x^{-P-1}$ from zero to $R_0$. On each quadrant deform the weighted imaginary-ray integral to the real ray by Stokes' formula for $z^{-P-1}D(z)\,dz$, with the branch from the positive real axis. The inner arc terms vanish by flatness for each fixed $P$. The outer arcs cost at most $C R_0^{-P}$. The two real-ray contributions have factors $e^{iP\pi/2}$ and $e^{-iP\pi/2}$ and hence cancel the subtracted $D(x)$ since $2\cos(P\pi/2)=1$. By (SJ4) the area errors are bounded by
$$
   C_L\int_0^{R_0} r^{-P}\int_0^r M_L(x)\,dx\,dr
                 \le \frac{C_L}{P-1}\int_0^{R_0} x^{1-P} M_L(x)\,dx .
$$
The Volterra term is bounded using the kernel supremum and interchange of integrals. This yields the estimate
$$
 \begin{split}
 \left|\int_0^{R_0} x^{-P-1} g(x)\,dx\right|
 \le C R_0^{-P}
  &+\frac{C}{P}\int_0^{R_0} x^{-P}|g(x)|\,dx\\
  &+\frac{C_L}{P-1}\int_0^{R_0} x^{1-P} M_L(x)\,dx .
 \end{split}                                                       \tag{SJ6}
$$
The constants are independent of the moment index $n$ for a fixed Fourier mode, and so can be used also on any fixed finite list of modes. The last term records the full error made in using the auxiliary extension.

## SJ4. Sign and the physical pressure

Under (SJ1), take the real part of the angular integral of $f W^*(0,-x,\theta)$ with normalized measure. It is a fixed finite combination of the corresponding $g$ in (SJ6). The actual reflected trace at $s=H(-x,\theta)$ is zero. Therefore
$$
 \begin{split}
 W^*(0,-x,\theta)
    &=-\int_0^{H(-x,\theta)}\partial_s W^*(s,-x,\theta)\,ds\\
    &= x C(\theta) H(-x,\theta)+O(x^2|H(-x,\theta)|).
 \end{split}                                                       \tag{SJ7}
$$
For negative upper limit use the same smooth extension of the reflected physical field on its full local chart. Its derivative has the indicated Taylor expansion uniformly along the short segment by flatness of $H$. Thus the chosen combination is at least $c_* x M_1(x)/2$ after shrinking $R_0$, while every individual $|g(x)|\le C x M_1(x)$. Define
$$
                         B_P=\int_0^{R_0} x^{-P} M_1(x)\,dx .
$$
Sum (SJ6) on the finite list, with $L=2$. The middle term costs at most $C B_P/P$ and the last costs at most $C B_P/(P-1)$ since $M_2\le (\sup_\theta|H|) M_1$. Consequently
$$
                    B_P\le C R_0^{-P}
$$
for every sufficiently large $P$ in the sequence. If $M_1$ were positive anywhere in $(0,R_0)$, a smaller closed subinterval on which it is bounded below by a positive constant would contradict this estimate as $P\to\infty$. Thus the actual wall is exactly confocal on the negative collar. This is impossible by Theorem K, or by the analytic negative-germ result and the unbounded positive paraboloid.

For assertion 1 the rotational negative arm and CP give the confocal Taylor series. By J4 a nontrivial real projected mean has a finite leading order $j=2\bmod4$. No assumption of a nowhere vanishing quadratic coefficient is needed. Its leading polynomial in the current $(s,t)$ coordinates is a nonzero real multiple of $\Im(s+i t)^j$, by harmonicity and the formal zero traces. Use this one real mean as $Y$ in (SJ2). Since $H$ is independent of angle, (SJ7) for the mean has the form
$$
             g(x)=\big(c_0 x^{j-1}+O(x^j)\big)H(-x),
                       \qquad c_0\ne0 .
$$
Indeed integration to the displaced endpoint now commutes with the projection, and the first derivative at $(0,-x)$ has precisely this nonzero leading term up to the indicated sign. Under the one-sided assumption this $g$ has fixed weak sign and modulus at least $c x^{j-1}|H(-x)|$. Use (SJ6) with $L=2$ and
$$
              B_P=\int_0^{R_0} x^{j-2-P}|H(-x)|\,dx .
$$
The middle term is bounded by $C B_P/P$. The last term is bounded by $C B_P/(P-1)$ since $x^{3-j}|H(-x)|$ is bounded by flatness. The same moment comparison gives an exact confocal collar, again impossible. This proves Theorem SJ.

Thus even an arbitrarily slow flat one-sided displacement is excluded in the indicated classes. A sign-changing radial displacement accumulating infinitely often at zero is not handled by this positivity proof. No inference of a sign or of the lower bound in (SJ1) from general physical matching is made.

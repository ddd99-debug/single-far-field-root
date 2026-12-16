# NFA53-8. Finite radial compensation and a full heat comparison from the exterior to the walls

Use NFA53-1 to 7 with actual prescribed pure illumination. All bounds below may depend on the actual body. For one of the two bodies let $Z_D$ be the whole signed squared-radius sum of NFA53-6. Set
\[
  Q_D(\alpha)=D_D(\alpha)+\Phi(\alpha)-\mathscr P/|\alpha-1|,\quad
  j_D(t)=\mathop{\rm ess\,sup}_{\theta}
      \left(4\pi^2 t^2 Z_D(t,\theta)-\mathscr P/t\right)_+,\quad
  L_D(t)=\int_0^t j_D(u)\,\frac{du}{u}.
\]
Here $\Phi$ is the continuous two-ray correction of NFA53-5, $\mathscr P$ the exact outgoing coefficient from NFA53-2, and $Q_D$ is filled in continuously at 1. Then $j_D$ is bounded with bounded support in $[0,\infty)$, $j_D(t)=O(t^\delta)$ as $t\to0$ for some $\delta>0$, and $L_D$ is bounded. These estimates concern the signed sum over **all** inverse points, without an assumption on their absolute number.

Let $P_s(\theta)$ be the angular heat kernel of mass one, with Fourier series $(2\pi)^{-1}\sum_{m\in\mathbb Z} e^{-m^2s}e^{im\theta}$, and denote convolution with it by $\mathsf H_s$. For a target function write $Q_D[t](\theta)=Q_D(1+t e^{i\theta})$. Use $s_D=w_D-1$, $h_D=|s_D|$ and $W_D$ the actual exterior meridian. For $0<t<R$ define
\[
 \begin{split}
 I_D(t,R;\theta)&=4\pi^2\int_{W_D,\ t<h_D<R}
      P_{\log(h_D/t)}(\theta-\arg s_D)\,
                        \rho|\nabla h_D|^2\,d\rho dz,\\
 C_F(t,R;\theta)&=2\pi|F|\int_{(L_0\cup L_1)\cap\{t<u<R\}}
       P_{\log(u/t)}(\theta-\phi)(n\cdot E)^2\,d\ell ,
 \end{split}
\]
where on the two rays of NFA53-5 the target is $1+u e^{i\phi}$, $n=e^{i\phi}$ and $E=F/|F|$. Then
\[
 \boxed{\quad
 Q_D[t](\theta)+I_D(t,R;\theta)+C_F(t,R;\theta)
 \ \le\ (\mathsf H_{\log(R/t)}Q_D[R])(\theta)+L_D(R)-L_D(t).
 \quad}                                                               \tag{1}
\]
The right side is finite for every $\theta$, even at the direction and radius hitting the wall value. The term $C_F$ is strictly positive by the ray $L_1$.

Under a true match choose $R$ beyond the values $|s_D|$ in both exteriors. At $t=1$, $\theta=\pi$, the actual wall target is 0. In particular, writing $I_\Omega$ for the same nonnegative integral over the shell, one obtains
\[
 \boxed{\quad
 D_\Omega(0)+I_\Omega(1,R;\pi)
 \le (\mathsf H_{\log R}Q_B[R])(\pi)-Q_B(0)
       -I_B(1,R;\pi)-C_F(1,R;\pi)+L_A(R)-L_A(1) .
 \quad}                                                               \tag{2}
\]
Both terms on the left are strictly positive. This is a comparison in the true two-wall experiment, including the exterior at full coefficient one. The upper bound still requires the signed-radius compensation of $A$. It is not controlled by the other exterior quantities in the requisite direction.

## 1. Bounding the signed sum all the way to the zero wall value

NFA53-4 and NFA53-5 bound $Z_D$ on compact target sets missing 0 and 1. To include 0, choose a fixed unit complex number $e$ with $\Im\bar e\ne0$ such that the real scalar
\[
                         g=\Im(\bar e w_D)
\]
has some nonzero derivative of finite positive order at every point of the complete wall meridian. Here are details of that choice.

The pressure $q$ has finitely many zeros by R2467. It has finite order at each zero. Indeed otherwise the tangential jet of $q$ together with the zero trace gives a vanishing full jet of $U$ by successively solving the Helmholtz equation for the second normal derivative in smooth boundary coordinates. This contradicts finite boundary order as used in R27 from its original predecessor 2c98210dc59fde04. At a pole use ordinary surface coordinates and rotational invariance, so vanishing to all orders on a signed meridian implies vanishing of the whole surface jet. Avoid the finitely many unoriented directions of the first nonzero derivatives of $\bar p q$ at its zeros, and avoid its directions at nonzero poles. On the nonzero open arcs also avoid the critical values of the smooth unoriented direction of $\bar p q$, a null set by Sard's theorem on compact exhaustions. At the remaining nonzero points either the normal derivative of $g$ is nonzero or its tangential derivative is nonzero as a function on the wall. Thus the required finite jet exists. At interior points of the closed meridian, including free-axis points in signed coordinates, the scalar is real analytic and nonconstant since it approaches $\Im\bar e$ at infinity and vanishes on the wall. Here and below the full field is used for boundary data, without an analytic continuation assumption on the inner wall.

Choose a sufficiently large compact truncation. On it every level $g=c$ of the actual exterior has bounded meridian length with a bound independent of $c$. Indeed at every point some derivative tensor of positive order is nonzero. Two independent directions can be chosen close together with nonzero pure directional derivatives of that order. Use small convex boxes where both stay nonzero, extending through a smooth boundary just to the finite order needed for this box by the reflection construction of R27. Extend across the axis by evenness. Every parallel line in either direction meets the extended level a bounded number of times by Rolle's theorem. For a regular level the two projected counts bound its length in the box by integrating the absolute projections of the tangent in the two independent perpendicular directions. A finite cover gives the uniform estimate. Only almost every level is needed here by Sard and Fubini. In particular the argument can be restricted throughout to regular levels.

Use the vertical winding formula of NFA53-4,5. For $\alpha$ in a sufficiently small disk around 0, close the vertical paths at large distances near 1. They miss the ray $\alpha+[0,\infty)e$ there because $\Im\bar e\ne0$. Outside a null set of $\alpha$ the ray avoids the constant material value 0 and $c=\Im(\bar e\alpha)$ is a regular scalar level. For almost all vertical radii the winding about $\alpha$ is bounded in absolute value by the number of intersections with that level. Indeed on the complement of the intersections the argument can be taken off the ray, with a jump of at most one full turn per intersection. The integral in radius of this count is bounded by the length estimate by projection of the level. In the formula $Z_D=-2k\int r\,n(r,\alpha)\,dr$ all radii are bounded by the fixed truncation, so $Z_D$ is essentially bounded near 0 as claimed. The same argument covers the shell, or one can subtract the two exterior densities.

It follows that $D_D+\Phi$ is locally semiconvex at 0 too. On a disk punctured at 0 its Hessian lower bound is uniform by (4) of NFA53-5, the positive energy measure and the signed bound just proved. Add the corresponding quadratic and pass to the limit on segments missing the center to infer convexity through 0 by continuity. There is no hidden negative atom at the center. In fact the Hessian of a locally Lipschitz convex function in two dimensions has trace mass $O(r)$ in small disks, by testing with cutoffs of gradient $O(1/r)$ and using bounded gradients. Thus (4) there extends across 0. The two-dimensional energy pushforward has no atom there by interior analyticity, and the wall carries no area in the source.

## 2. A positive power in the remainder of NFA53-6

For clarity we refine the earlier $o(1)$ bound for
\[
                    t^2(4\pi^2 Z_D-\mathscr P/t^3)
\]
to $O(t^\delta)$ for some $\delta>0$. All constants and finite orders here concern just this fixed field. Use the notation $Q(v,x)$, $a=|f|$, $x=1-\mu$, and $\tau=x(2-x)$ from NFA53-6, in which $Q(v,x)$ is the outgoing profile, not the potential $Q_D$. Remove angular intervals of width $O(\eta)$ about the finitely many zeros of $f$ and of $(x^2 |f|^2)'$ on $[0,2]$, including endpoints. On the remaining intervals,
\[
                  a\ge c\eta^m,\qquad |(xa)'|\ge c\eta^m
\]
for a finite $m$, by real analyticity of $|f|^2$ and $x^2|f|^2$ and their finite orders. In the second bound use $(x^2|f|^2)'=2xa(xa)'$. Take $t$ sufficiently small compared to a fixed high power of $\eta$.

For the sawtooth integral of NFA53-6 (3), the removed intervals about the amplitude zeros cost $O(\eta^2+t)$ after multiplication by $t^2$ by the two projection counts there. At other removed points the amplitude is locally bounded below, and the large graph with normalized weight of bounded derivative costs $O(\eta)$. Any bounded-radius level portions cost $O(t^2)$ there. On the retained intervals, for $R\ge C\eta^{-m}$ with sufficiently large $C$, the modulus $|Q(1/R,x)|/R$ decreases strictly in $R$ and starts above $t$. Thus there is a single upper graph. The lower portions $R\le C\eta^{-m}$ outside the fixed zero neighborhoods in NFA53-6 are empty for small $t$ by the uniform amplitude lower bound there and $t\eta^{-m}\ll1$. Within those fixed neighborhoods their total normalized variation costs $O(t^2\eta^{-2m})$ by the two projection counts.

On the upper graph put $y=tR_t$. Then $y=|Q(t/y,x)|$ and $y\ge c\eta^m/2$. The derivative of the right side in $y$ is $O(t\eta^{-2m})$, hence bounded in magnitude by $1/2$. Implicit differentiation to order two, using bounded derivatives of $Q$ and the lower bound on its modulus, gives
\[
   \|y-a\|_{C^2}\le C t \eta^{-M},\qquad
   \|(\arg Q(t/y,x))'\|_{C^1}\le C\eta^{-M}
\]
for some finite $M$. For the first estimate differentiate also in $t$ between 0 and $t$, noting that each of these finitely many derivatives is a finite sum of products with possible denominators only powers of $y$, the modulus and the implicit derivative bounded away from zero. Increasing $M$ covers the derivatives of $a$. Therefore the phase derivative has magnitude at least $c\eta^m/t$ for small enough $t\eta^{-M-m}$, and its second derivative is bounded by $C\eta^{-M}/t$ after increasing $M$. Integration against the bounded periodic primitive of the sawtooth, exactly as in NFA53-6, now costs $O(t\eta^{-M'})$ with some finite $M'$ independent of $\theta$.

For the first integral in NFA53-6 (4) use the difference quotient there. The removed intervals cost $O(\eta)$ by its uniform bound. On the retained intervals the upper endpoint in $u=tR$ is
\[
          y=a+t\,\Re(\bar f f_1)/a^2+O(t^2\eta^{-M''})
\]
by the same implicit differentiation. Any changes to the interval at $u<Ct\eta^{-m}$ cost $O(t^2\eta^{-3m})$ after division by $t$ and inclusion of the weight $u^2$. The rest of the difference quotient therefore has error $O(t\eta^{-M''})$ after increasing $M''$. For the middle integral in (4), after its normalization remove also $u<\eta$, costing $O(\eta)$ by boundedness on the superlevel. On the remaining region $Q(t/u,x)-f$ and its $x$ derivative are $O(t/\eta)$ and the reciprocal amplitudes are bounded by powers of $\eta^{-1}$. The moving threshold changes over a $u$ interval of length $O(t/\eta)$ about $a$. Thus that integral too has normalized error $O(\eta+t\eta^{-M''})$ after increasing the exponent. The last term costs $O(t|\log t|)$. Choosing $\eta=t^\gamma$ with a sufficiently small fixed positive $\gamma$ makes all these errors bounded by a positive power of $t$. The coefficient of $t^{-2}$ cancels exactly as in NFA53-6.

Consequently $j_D(t)\le Ct^\delta$ near 0. The signed bound in §1 and the bounds away from 0 and 1 give its essential boundedness on the remaining compact intervals. It vanishes beyond the bounded range of $|w_D-1|$, so $L_D$ is finite and bounded. Essential bounds are used with measurable representatives of the inverse sums, and values of $j_D$ on exceptional radii can be set to zero.

## 3. Heat inequality including both pressure cuts

In polar coordinates $\alpha=1+t e^{i\theta}$ centered at the pure end,
\[
 t\partial_t Q_D+\partial_{\theta}^2 Q_D
                    =t^2 n^t(\operatorname{cof}D^2 Q_D)n .
\]
By NFA53-5 (4), extended at the wall target in §1, this equals the sum of
\[
 4\pi^2 t^2 E_{nn},\qquad
 -4\pi^2t^2 Z_D+\mathscr P/t,\qquad
 2\pi |F|t^2(n\cdot E)^2(\mathcal H^1|_{L_0}+\mathcal H^1|_{L_1})
\]
in distributional notation with planar area as reference. The trace-free angle term disappears in this direction. The positive energy measure $E_{nn}$ is the pushforward of $\rho|\nabla h_D|^2d\rho dz$ off 1. Since $tL_D'=j_D$, adding $L_D$ makes the middle term nonnegative.

Put time $\sigma=-\log t$. The operator on the left becomes $-\partial_\sigma+\partial_\theta^2$. For the continuous function $Q_D+L_D$, integrate the resulting heat inequality between $-\log R$ and $-\log t$ with the positive circular heat kernel. A measure in the target plane acquires the factor $u^{-2}$ from the change to $d\sigma d\phi$, cancelling the explicit $u^2$. This gives exactly (1) by pushforward. One way to justify the integration with measure sources is to mollify on a slightly enlarged compact time interval with a positive smooth kernel. Duhamel's formula for the smooth inequality gives the estimate with convolved positive sources. Keep only source times in compact interior subintervals by continuous cutoffs, pass to the limit there, and then exhaust the open interval. Continuity on both end circles and monotone convergence of the positive integrals suffice. In particular this proof never assumes an angular phase lift or bounded inverse distortion.

At a match $Q_A-Q_B=D_\Omega$ everywhere. For the chosen outer $R$ the difference is zero on that target circle and the two sets of remote data agree. Apply (1) to $A$ at the target 0. Split $I_A=I_\Omega+I_B$ along the actual complete wall. This proves (2). The first term on its left is positive by NFA53-4. The second is positive as well: NCM36-01 for the actual plane gives a disk of attained values around zero in the shell. An open subset of that disk has $|w-1|>1$ and contains ordinary regular targets by Sard. On an inverse neighborhood the modulus derivative is nonzero and the heat kernel is positive. This uses no extension through the inner body and is valid for either topology.

The finite payment $L_D$ in this argument comes from the pure signed profile. With a smooth overlapping incoming component, (1) of NFA53-7 gives $4\pi^2t^3\bar Z\to\mathcal Z>\mathscr P_m$. Thus using even the actual mixed pole in place of $\mathscr P$ forces $j_D(t)\ge c/t$ a.e. near zero and makes $L_D$ infinite. The comparison genuinely uses purity. The estimate in the remaining true pure case allows a large compensation on finite annuli, which the near-pole asymptotics do not exclude.
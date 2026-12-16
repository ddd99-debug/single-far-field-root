# NCL25. A pointwise contraction for the entire lattice, including its physical propagating term

This uses NCL25-faces and NCL25-positive and restores the zeroth mode with exactly its true outgoing impedance. Fix $0<R<S<\infty$ with $R\ge R_A$. In particular one may take $[R,S]=[R_A,R_B]$ at a match, using only radii strictly greater than $R_A$. For the prescribed plane there are $\varepsilon>0$ and a single finite $m_*$ depending only on $k,R,S$ such that for every integer $m\ge m_*$,
$-k<\beta<k$, $R_A<r_1<r_2$ in $[R,S]$, and $\lambda,c\in\mathbb C$,
\[
 \begin{split}
 \mathcal F(r,\theta)&=F(r,\theta)+\lambda G(r,\theta)+c J_\beta(r),\\
 \|\mathcal F(r_2)\|_\infty
     &\le e^{-\varepsilon(r_2-r_1)}\|\mathcal F(r_1)\|_\infty .       \tag{11}
 \end{split}
\]
The norm is the angular supremum of the absolute value. The scalar $cJ$ changes the origin of the zeroth mode by a known outgoing calibration, without varying the incident wave. In particular the true data themselves satisfy (11) with $\lambda=c=0$. The same proof allows any angular multiplier producing smooth data in place of $1+\lambda Q\partial_\theta$.

Conversely in the class with smooth additional illumination, validity of the weak version of (11) with $\varepsilon=0$ and $\lambda=0$ for all $c$ along any sequence $m\to\infty$ on one nontrivial radial interval implies that the smooth addition vanishes. The physical pressure and the full lattice are still required. There is no assertion that a shell cutoff has property (11).

## Strict radial damping

Put $a=\sqrt{k^2-\beta^2}$ and $\Lambda=J_\beta'/J_\beta$. The outgoing solution of (3) has
\[
  b=\inf_{[R,S],|\beta|<k}(-\Re\Lambda)>0,\qquad
  B=\sup_{[R,S],|\beta|<k}|\Lambda|<\infty .                        \tag{12}
\]
Here is the scalar argument from N34. For $a>0$ write $M=|J_\beta|^2$. Its third-order equation is
\[
 M'''+4(a^2-3/(4r^2))M'+3M/r^3=0 .
\]
For this physical normalization $M=1+\int_0^\infty e^{-tr}w(t)dt$ with
\[
 w(t)=\frac{3[t^2+\int_0^t(t^2-s^2)w(s)\,ds]}{2t(t^2+4a^2)} .
\]
Indeed on any compact interval the Volterra kernel is bounded, the positive iteration gives $w(t)>0$ for $t>0$, and $w(t)\le3(1+\int_0^t w)/(2t)$ gives polynomial growth at infinity. Substitution by Laplace convolution gives the stated equation. This solution tends to one at infinity. The products $J_\beta^2$, $J_\beta\bar J_\beta$, $\bar J_\beta^2$ span the three-dimensional solution space, since their leading oscillations $e^{2iar},1,e^{-2iar}$ are linearly independent even modulo $o(1)$. Thus the normalization at infinity proves the formula, and $M'<0$ strictly. The outgoing Wronskian prevents zeros. At $a\to0$ the scaled expansion in NCL25-defects gives $\Lambda\to-1/(2r)$ uniformly on $[R,S]$. All remaining parameters are covered by the continuous dependence of the scaled solution on $ar>0$, proving (12).

## Control at a point attaining the modulus

For a pure field the mean of $\mathcal F$ obeys $\mathcal F_0'=\Lambda\mathcal F_0$ by (4). The other modes have exactly the same radial multipliers as in (8). At an angular maximum of its modulus, translate and rescale so $f(0)=1,\ \|f\|_\infty=1$ as before, but allow the actual complex mean $f_0$. Put
\[
 d=1-\Re f_0,\qquad I=\int\frac{1-\Re f(s)}{1-\cos s}\frac{ds}{2\pi}.
\]
Then $I\ge d/2$ and
$|f_0-1|\le\|f-1\|_2\le\sqrt{2d}\le2\sqrt I$.
For $Q=2km\ge20(k+1/R)$ the error multiplier $E$ in NCL25-positive, set to zero at $n=0$, has coefficient $\ell^2$ norm at most
$e_Q=4(k^2+3/(4R^2))/Q$. Its value on $f$ at the maximum has modulus at most $e_Q\|f-1\|_2$. The sign multiplier bound $2\sqrt I$ needed in (8) did not use the mean. Thus at this point the normalized real rate of change is bounded above by
\[
 \Re(\Lambda f_0)-QI+2k\sqrt I+2e_Q\sqrt I
 \le -b-QI+2(B+k+e_Q)\sqrt I
 \le -b+(B+k+e_Q)^2/Q .
\]
Choose $m_*$ so this is at most $-b/2$ for all larger $m$. The maximum derivative inequality proves (11) with $\varepsilon=b/2$, including the zero case by the radial equations. The estimate is uniform in latitude and in the two complex parameters. The dependence on $S$ in (12) is important for grazing cylindrical propagation.

## Converse and physical check

For fixed $r,\beta$ the functions $F$ converge uniformly in the angular variable to $F_0$ as $m\to\infty$. This follows from the shifted Riemann sums defining $F$ and integrability of $Y$ and $Y_z$ there, or by the $O(T)$ bound on the error using the integrated derivative. In the weak contraction at any two fixed radii choose $c=-F_0(r_1,\beta)/J_\beta(r_1)$. Passing to the limit gives $F_0(r_2,\beta)+cJ_\beta(r_2)=0$. Thus the zeroth mode is proportional to the outgoing solution throughout the interval and by (3) on the full free cylinder. This gives $c_-=0$ in (4). For any active latitude of R998 the two solutions are independent and one can choose $r_2$ arbitrarily close above $r_1$ where the limiting value is nonzero. Hence the inequality fails for every sufficiently large finite $m$ at that latitude for the indicated fixed choice of $c$.

In a true match the interval in (11) can traverse the entire outer radius range beyond $A$ where the shell occurs. Both the shell and exterior summands enter at each radius with their true signs. NCL25-defects shows why obtaining (11) for either summand alone would be false. The remaining issue is to use the separate complete zero walls to force a violation for their sum, or to realize exact compensation including the same complete walls. None of (9)–(11) implies that step.

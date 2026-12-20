# Countercheck of cost.md and a low-frequency obstruction without a source norm budget

**Later comparison.** [The twisted fold test](fold.md) rules out every true double-wall completion retaining the two equatorial rows (30), irrespective of the high-order corrections. It leaves calculations on outgoing fields without the two complete walls and conclusions with weaker hypotheses distinct.

This is a non-author stress test of cost.md, **not** a formal review. It does not change its text. The calculation in §2 below is an additional author-side derivation. The copy of cost.md checked for (29)–(31) had SHA-256 digest `dcfdc56bf5b8bf44f288802bb7b874e8607dd9ac9809e31016bea92a70d5d25a`.

## 1. Attempts to invalidate the two bounds

I found no counterexample or broken implication within the stated scope. Here are the vulnerable points and my checks.

### Interior versus exterior control

The fixed source sphere and its unweighted $\ell^2$ norm in the statement matter. Neither an arbitrary norm on coefficient sequences nor the measured far-field norm gives the analytic bound used there. The estimates allow arbitrarily large finite values of this specified norm. A replacement norm would work if it controlled the same fixed complex neighborhood bounds up to a constant or fixed power, with corresponding constants in the estimates.

The multiplier identity in ray.md at $K=1$, $Z=X$, $\chi=1$, $\alpha=1$, $\beta=\max(r,T)$ gives the bulk $|\nabla w|^2+|w|^2$ in $r<T$, with exterior bulk $|\nabla w-i\hat Xw|^2$. The material flux at the inner boundary of the fluid has sign $-(X\cdot\nu)|\partial_\nu w|^2$. The cutoff source is independent of the obstacle and the remaining bulk pairing is bounded by a fixed constant times the square root of the interior energy. The outgoing expansion kills the exterior flux at infinity. This proves the needed physical $L^2$ bound. The zero-extension positive-part argument of localized.md uses only the true Dirichlet trace on this material. Its four-dimensional subharmonic lift works because $(\Delta_x+\partial_{z'}^2)e^{z'}|v|= e^{z'}(\Delta_x+1)|v|$. Mean value followed by Cauchy-Schwarz gives the uniform physical bound. This procedure never estimates the continued field inside both materials.

At $t=0$ at least one of the two physical radii is $R/(1+|\epsilon C|)\le R$. Thus the open planar annulus is covered by the two true exteriors. The analytic series represents the same total there. The annulus may touch both walls at its inner end, where control of the derivative cannot be assumed. In (32) the loss of a square root at the endpoint of an interval yields $n\sqrt h=O(1)$ for $n\asymp 1+\log\mathcal N$, exactly the reason to keep $h=(1+\log\mathcal N)^{-2}$. The two-variable polynomial bound follows by first holding the second variable real and then repeating with the first variable fixed complex. The estimate of $G$ has an initial real bound $B\ge1$, so the additive approximation error of one is harmless.

For the vertical step the side containing the selected real interior point need not stay the side with the smaller radius. However a segment of the chosen sign starting strictly exterior to **one fixed** obstacle cannot enter that obstacle before a zero on its wall. At every nonzero segment point the triangle estimate with $\Re(\bar F ZG)\ge0$ gives
\[
 |U|\ge |Z|B\big(1/2-C(|Z|/(h^2B)+|Z|^2/h^2)\big).
\]
It is positive out to $c_3h$ if $Bh$ is sufficiently large. This uses the complex control of the field along the entire segment, not the physical bound on a priori unknown exterior subsegments. The endpoint then contradicts the physical bound. A maximum of $|G|$ only at the annulus edge is no exception since a real interior point with half that value suffices.

### Both radial sheets, both signs of latitude

For (29) let $a_0=U_{ss}(1,\theta,0)$, $\delta=b_0h^3$, $I=[1-\delta,1+\delta]$. Along the contradiction sequence $\epsilon h^{-5}\to0$ the scales satisfy
\[
 \epsilon=o(\delta),\quad
 \epsilon h^{-2}+\epsilon^2 h^{-3}=o(\delta),\quad
 \epsilon^2h^{-4}=o(\delta^2).
\]
They remain valid if $\mathcal N$ stays bounded. The lower bound on $|a_0|$ permits the real projection $f=\Re(U/a_0)$ at each fixed angle, even if $a_0$ itself grows or has arbitrary phase. The interval is chosen with $b_0$ small first. The $U_{ss}$ variation on it is $O(b_0)+o(1)$ in absolute value, giving $1/2\le f_{ss}\le3/2$. Both the complex critical point and the real projected minimum are within $o(\delta)$ of the center. They generally are different points.

With $M$ the minimum of $f$ on $I$, the choice of sign with $tM'(0)\ge0$ is legitimate angle by angle. It may change with angle. The bound $|M''|\le C h^{-4}$ follows by differentiating $f_s=0$ at its real minimizer. On the selected half interval, $M(t)\ge-C\epsilon^2h^{-4}$. At either fixed endpoint of $I$, integration of $f_{ss}\ge1/2$ gives a gain at least $(\delta-o(\delta))^2/4$, so $f>0$ at both endpoints. At $t=0$ both real graphs are strictly inside $I$. Each stays there by continuity, because $U=0$ implies $f=0$. This implies $M(t)\le0$ throughout the selected half. Expanding at that half's far end gives $T\epsilon |M'(0)|\le C\epsilon^2h^{-4}$. The lower bound on $M$ now holds on both halves, and the endpoint barrier holds on the other half too. No choice of labels, exchange at an interior meeting, or additional complex roots can bypass these two real endpoints. If only one sign of latitude were available this part of the argument would lack a premise.

At $t_*=T\epsilon$, half-turn exchange gives a meeting by continuity on the angular circle. The empty-interior assumption on the equal-graph set, in the full angular domain, lets one divide twice using smooth divided differences also if the entire latitude coincides. It suffices to divide $U$ by the first linear factor as a smooth function in real variables, then extend vanishing of the quotient on the second graph by density. At that meeting the simple critical point has derivative $(s_{1,t}+s_{2,t})/2$ by differentiating the two-factor representation. In particular its derivative is real. Replacing $(\sigma')^2$ by $|\sigma'|^2$ elsewhere would be incorrect.

For the critical value, the terms with $\sigma''$ in its third derivative combine to $3\sigma''(U_{ss}\sigma'+U_{st})=0$. The differential inequality on $\sigma''$ and the coarse bound $|\sigma'|\le Ch^{-2}$ control the variation of $\log(1+|\sigma'|)$ by $O(\epsilon h^{-5})$ on the whole interval. Consequently the third order Taylor error divided by $\epsilon^2 |a_0|(1+|\sigma'(t_*)|^2)$ is $O(\epsilon h^{-5})$. The angular derivative at the initial radius is controlled by the equatorial equations in a complex angular disk, including $C=0$ by continuity. Transport from that initial radius to the critical point changes $U_{\theta\theta}$ by $O(\epsilon h^{-5}+\epsilon^2 h^{-6})=o(1)$. The normalized initial radial shift costs $O(\epsilon^4h^{-6})=o(\epsilon^2)$ since $U_{ss}/a_0$ is bounded on the radial disk. These estimates preserve the strict contradiction for any fixed $T>1$.

### Rescaling with the paid rows

For (31), $\epsilon^5 h^{-7}\to0$ implies $\epsilon/h\to0$. On the radial Cauchy circle of radius a fixed small multiple of $h$, $|P|\gtrsim h^2$. Thus the bounds on $E_0,E_1$ cost respectively $h^{-8}$ and $h^{-7}$, the latter including one physical derivative. Divisibility for real angles suffices by the radial integral. In $y=(s-1)/\epsilon,\ \tau=t/\epsilon$ the scaled field is $\epsilon^{-2}U$ and the scaled initial derivative is $\epsilon^{-1}U_t$. The two errors are $O(\epsilon^6 h^{-8})$ and $O(\epsilon^5 h^{-7})$. The first is smaller than the second. The angular derivatives in the scaled equation come with two powers of $\epsilon$, so Taylor recurrence through total degree six preserves the bound. The seventh-order tail is $O(\epsilon^5 h^{-7})$. Six bounded real angular derivatives of the profile more than suffice for the finite recurrence.

The limiting comparison polynomial at $\tau=T$ has squared half-gap with modulus at least $T^2-T\sup|B_\epsilon|-1$ for the chosen $T$, uniformly positive even for complex slopes. A single larger contour on $0\le\tau\le T$ traps both real roots before testing simplicity at the last latitude. Neither graph can escape to a third root outside this contour. Taking the two contradiction scales back to $\log\mathcal N$ gives exponents $1/10$ and $5/14$. There is no consequent upper bound on this logarithm in the stated hypotheses.

## 2. Independent additional obstruction for (30), without any bound on the cost

### Claim

Suppose the two smooth real graphs of cost.md and the equatorial rows (30) hold. For all sufficiently small positive $\epsilon$ depending only on $R$, the profile $B_\epsilon$ **cannot be a trigonometric polynomial of degree at most four**. This includes the initial Hardy choice and the attempt to repair it by adding a multiple of $\cos^3\theta\sin\theta$. There is no bound here on the size of the coefficients of the polynomial, on $\mathcal N$, or on the analytic remainders. The hypothesis of bounded complex angular norm in (30) is unnecessary for this claim. The same local obstruction applies to a real analytic solution of the Helmholtz equation near the equatorial merger with these jets, if the slope profile has the stated half-turn periodicity.

### Local critical value

At the equatorial simple roots the differentiated graph equation gives $U_t=-U_s\,s_t$, where $U_s=\pm2\epsilon\cos\theta$ is real. Thus $B_\epsilon$ is real there and hence everywhere by continuity. The half-turn implies $\pi$ periodicity by the same root data. Near $\theta=\pi/2$ use
\[
    x=\cos\theta,\quad y=(s-1)/\epsilon,\quad \tau=t/\epsilon,\qquad
    V=\epsilon^{-2}\Re U(1+\epsilon y,\arccos x,\epsilon\tau),
    \qquad B_\epsilon(\arccos x)=\sum_{n\ge0}b_n x^n .
\]
The local coordinates in the arguments of $U$ are $s,\theta,t$ in that order. Use real analytic germs for $V$. In the initial data its total-degree-six Taylor polynomial in $(y,x,\tau)$ sees only
\[
       V(y,x,0)=y^2-x^2+\text{terms of degree at least eight},
 \qquad V_\tau(y,x,0)=\sum_{n=0}^5 b_n x^n+
                              \text{terms of degree at least six}.
\]
Indeed $P=\epsilon^2(y^2-x^2)$ and the $i\sigma P^2$ term is purely imaginary. The scaled equation is
\[
 \begin{split}
  (1-\epsilon^2\tau^2)V_{\tau\tau}
  ={}&-(1+\epsilon y)^2 V_{yy}+2\epsilon^2\tau V_\tau\\
     &-\frac{\epsilon^2}{1-\epsilon^2\tau^2}
              \big((1-x^2)V_{xx}-xV_x\big)
       -\frac{\epsilon^2R^2}{(1+\epsilon y)^2}V .
 \end{split}                                                       \tag{S1}
\]
The recurrence in powers of $\tau$ involves at most two derivatives in $y,x$ on the right. Thus all coefficients through total degree six are exactly determined by the displayed initial data. There is no estimate of any unknown seventh or higher coefficient involved.

At $\tau=0$ the two real graphs are $y=\pm x$ in some fixed order near zero. Smooth labeling cannot switch at zero because their two slopes are different. Their difference has nonzero $x$ derivative, so there is a smooth curve of mergers over small $\tau$. At each point of that curve, $V=V_y=V_x=0$. The first derivative in $y$ vanishes by divided differences and the derivative in $x$ by differentiating a graph equation. The Hessian in $(y,x)$ at the origin is $\operatorname{diag}(2,-2)$. Consequently the analytic critical point $(y_*(\tau),x_*(\tau))$ given by $V_y=V_x=0$ is locally unique and coincides with this curve. In particular
\[
                        M(\tau)=V(y_*(\tau),x_*(\tau),\tau)\equiv0.  \tag{S2}
\]

### Forced coefficients

The first coefficient in (S2) gives $b_0=0$. The quadratic part of $V$ is then
\[
                   y^2-x^2+b_1 x\tau-(1-\epsilon^2)\tau^2 .
\]
Hence $y_*'(0)=0$, $x_*'(0)=a=b_1/2$, and $a=\pm\sqrt{1-\epsilon^2}$. Fix one sign for this local computation.

For $2\le n\le5$, the coefficient of $\tau^{n+1}$ in $M$ depends on $b_n$ affinely, with multiplier
\[
               K_n(\epsilon)=
       \sum_{j=0}^{\lfloor n/2\rfloor}
         \frac{(-\epsilon^2)^j n!}{(n-2j)!(2j+1)!}\,a^{n-2j}.    \tag{S3}
\]
Indeed changing $b_n$ by one first affects $V$ in degree $n+1$. Its homogeneous change solves
\[
        (\partial_{\tau\tau}+\partial_{yy}
                   +\epsilon^2\partial_{xx})\,\delta V=0,\qquad
       \delta V|_{\tau=0}=0,\qquad \partial_\tau\delta V|_{\tau=0}=x^n
\]
in that degree, by (S1). The answer is independent of $y$ and is given by the same sum as (S3) with $a^{n-2j}$ replaced by $x^{n-2j}\tau^{2j+1}$. The critical point moves by $O(\tau^n)$, contributing only $O(\tau^{2n})$ through the old critical value since its gradient vanishes. As $2n>n+1$, the change in degree $n+1$ is obtained by evaluating on the tangent $y=0,\ x=a\tau$. This proves (S3), also proving that higher data do not enter the coefficient in question.

Since $K_n(0)=(\pm1)^n\ne0$, the equations $[\tau^{n+1}]M=0$ determine $b_2,\ldots,b_5$ uniquely for small $\epsilon$ and the chosen sign. The determined numbers are analytic in $\epsilon$ near zero by the finite recurrence, the constant invertible critical Hessian, and division by (S3). They depend only on the sign, $R$ and $\epsilon$, even if the actual profiles at different $\epsilon$ are unrelated. At $\epsilon=0$ the polynomial $y^2-(x-a\tau)^2$ solves the recurrence with vanishing critical value. Thus $b_2,\ldots,b_5$ have limiting value zero. Changing $\epsilon$ to $-\epsilon$ and $y$ to $-y$ leaves the recurrence and slope data unchanged. Uniqueness makes these numbers even analytic functions of $\epsilon$. Changing $(x,\tau)$ to $(-x,-\tau)$ sends the input slope to $-B_\epsilon(\arccos(-x))$ in local $x$ coordinates, preserving $b_1$ and again the vanishing critical value. We conclude
\[
       b_1=\pm 2\sqrt{1-\epsilon^2},\qquad b_2=b_4=0,\qquad
                              b_3,b_5=O_R(\epsilon^2).             \tag{S4}
\]
The argument uses the recurrence at $\epsilon=0$ solely to evaluate analytic coefficients of a finite algebraic system. It does not take a limit of physical fields through the merger.

### Low angular degrees and the surviving freedom

A $\pi$-periodic trigonometric polynomial of degree at most four has modes $0,\pm2,\pm4$. In the local $x$ coordinate its odd part comes from the two sine modes and has the form
\[
                     x\sqrt{1-x^2}\,(A+D x^2).
\]
Consequently $b_5=-b_3/2-3b_1/8$, incompatible with (S4) for all sufficiently small $\epsilon$ for either sign. This proves the claim. It is a restriction on the paid profile in the first latitude row, not a restriction to a finite outgoing series.

For contrast, the sine modes $2,4,6$ give the full three-dimensional set $x\sqrt{1-x^2}\,(A+D x^2+E x^4)$, allowing arbitrary $b_1,b_3,b_5$ by a triangular real system. They can satisfy all these critical-value tests through degree six. At degree seven the unspecified term from $P^3 E_1$ in (30) can enter already. Its leading part in the initial slope is $\epsilon^5(y^2-x^2)^3\Re E_1(1,\pi/2)$. To see the freedom at the level of local real jets, change that real value by one. The homogeneous contribution at the tangent in degree seven, divided by $\epsilon^5$, tends as $\epsilon\to0$ to the value at $y=0,x=a\tau$ of
\[
    \sum_{j=0}^3\frac{(-1)^j\tau^{2j+1}}{(2j+1)!}
                         \partial_y^{2j}(y^2-x^2)^3 .
\]
Each summand has negative coefficient of $\tau^7$ after this substitution at $a=\pm1$. Thus a nonzero multiplier is present at small positive $\epsilon$. The argument through (S4) cannot be iterated by simply ignoring the higher Cauchy data. No whole-wall solution or universal obstruction for general angular profiles follows.

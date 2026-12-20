# The true exterior makes equatorial continuation exponentially expensive

**Later comparison.** [The twisted fold test](fold.md) rules out every true double-wall completion retaining the two equatorial rows (30), irrespective of the high-order corrections. It leaves calculations on outgoing fields without the two complete walls and conclusions with weaker hypotheses distinct.

This argument concerns the actual three-dimensional coefficient-one incident wave and any would-be **exact** double wall of the stated type. Author proof. It combines the physical a priori bound, a propagation estimate from a complete real annulus, and a merger constraint. Neither graph curvature nor the rate at which the two radial heights change away from the equator is bounded here.

## Statement

Use unit frequency, $d=e_3$, and the half-turn $(X,Y,Z)\mapsto(-X,-Y,Z)$. Denote a fixed reference radius by $R>0$ in this note, $s=R/r$, $t=Z/r$ and the azimuth by $\theta$. Assume the two smooth positive radial graphs are exchanged by this half-turn, inside a fixed ball, and strictly outside a fixed source sphere $r_c<R$. They are entire real zero walls of the **same**
\[
 U=e^{iZ}+\sum_{l,j} c_{lj}\frac{h_l^{(1)}(r)}{h_l^{(1)}(r_c)}Y_{lj},
             \qquad \mathcal N=2+\|c\|_{\ell^2},
\]
as in the problem, with only even azimuths. Assume equality of the two graphs has empty interior, and that their equatorial $s$ values are $1\pm\epsilon\cos\theta$ with $0<\epsilon\to0$. This includes the prescribed Hardy interpolation track. Set $C=\cos\theta$, $P=(s-1)^2-\epsilon^2 C^2$.

1. If $|U_{ss}(1,\theta,0)|\ge\nu>0$ for every angle then
\[
                     \log\mathcal N\ge c_\nu\epsilon^{-1/10}.      \tag{29}
\]
2. Under the equatorial conditions
\[
 U(s,\theta,0)=P+P^4 E_0,\qquad
 U_t(s,\theta,0)=\epsilon B_\epsilon(\theta)+i\sigma P^2+P^3 E_1,    \tag{30}
\]
with $\sigma$ real bounded and $B_\epsilon$ uniformly bounded and holomorphic on a fixed angular strip, we have the stronger estimate
\[
                     \log\mathcal N\ge c\epsilon^{-5/14}.         \tag{31}
\]
Only local analytic divisibility near the two equatorial graphs, including the two mergers, is assumed in (30). No bound on $E_j$ is assumed. In fact the proof of (31) only uses boundedness of the profile in a fixed finite number of derivatives on the real circle. The constants depend on the fixed radius bounds and the bounds stated in each assertion. These are lower bounds **at the interior source sphere**. They exclude bounded or polynomially growing corrections of the indicated types, without imposing a bound on all physical continuations into a material.

## 1. The annulus and its Cauchy data

In its own exterior each radial solid has exactly $U$ as its physical total by outgoing uniqueness. There is a bound $|U|\le C_0$ there in any fixed larger ball, independent of the slopes. Here are details. The multiplier in §1 of ray.md with $Z$ there equal to the position vector and $\chi=1$ has $\alpha=1$ and no $\Delta\alpha$ error. Its integral inequality holds at frequency one directly, with the source on a fixed annulus and derivative of the cutoff bounded. The boundary sign holds because the solid is star shaped. This controls the local $L^2$ norm uniformly. For either real component extend its absolute value by zero through the material. As in (9) of localized.md, this gives a nonnegative distributional subsolution $(\Delta+1)|v|\ge0$, by testing with derivatives of smooth convex approximations of the positive and negative parts flat on the negative axis. Thus $e^{z'}|v|$ is subharmonic after adjoining one coordinate. The mean value inequality on unit balls gives the claimed bound from the $L^2$ estimate, with fixed enlargement of the observation region. This calculation only takes place in each own fluid and on its true Dirichlet wall.

Use a fixed annulus $R\le r\le R+b$ in the plane $Z=0$, with $b>0$. Every one of its points is exterior to at least one material or on its wall, and **all** points with $r>R$ are strictly exterior to one. Write $F=U|_{Z=0}$ and $G=\partial_Z U|_{Z=0}$ in this annulus, with Cartesian normal derivative. Hence $\|F\|_\infty\le C_0$. Put $B=\max(1,\|G\|_\infty)$ on the same real annulus. Initially this could be large.

Both functions extend in $r,\theta$ to a fixed complex product neighborhood with bound $C\mathcal N$. For clarity, the Hankel expansion after extracting $-i(2l-1)!!r^{-l-1}$ is
\[
  e^{ir}\sum_{m=0}^{l}\frac{(-ir)^m}{m!}
                 \prod_{j=0}^{m-1}\frac{2(l-j)}{2l-j}.
\]
It tends uniformly to one on bounded disks by the exponential series. The finite remaining real denominators are nonzero by the Bessel Wronskian. The degree $l$ spherical harmonic evaluation row has norm $\sqrt{(2l+1)/(4\pi)}$ on the real sphere by rotation invariance and integration. Small complex rotations of total imaginary angle $\eta$ increase this bound by at most $e^{l\eta}$, by diagonalizing each real rotation in its own axis basis with weights between $-l$ and $l$. Thus $r_c e^\eta/|r|<1$ with fixed margin suffices for normal convergence and Cauchy estimates, also for the Cartesian derivative. This is the full series. It does not assert continuation for physical matches without a source ball.

Put $h=(1+\log\mathcal N)^{-2}$. On the complex $c h$ neighborhood of the real annulus in the two **Cartesian planar** variables,
\[
                         |F|\le C,\qquad |G|\le C B.             \tag{32}
\]
To verify this first work on fixed rectangles in radial and angular variables, covering the circle by finitely many intervals. Approximate a function with complex bound $C\mathcal N$ by its tensor Chebyshev polynomial of coordinate degrees $n=\lceil C_1(1+\log\mathcal N)\rceil$. After affine rescaling the intervals to $[-1,1]$, substitute $(w+w^{-1})/2$ in each variable. Analyticity holds in fixed annuli $\rho^{-1}<|w|<\rho$, $\rho>1$, so Laurent truncation gives error $\le1$ on fixed smaller ellipses by geometric summation and sufficiently large $C_1$. Invariance under $w\mapsto1/w$ gives a polynomial. On points within $c h$ of an interval the larger inverse root has modulus $\le1+C\sqrt h$ by the quadratic formula. A degree $n$ polynomial there is bounded by its real interval supremum times $(1+C\sqrt h)^n$, by the maximum principle outside the unit disk after division by $w^n$. Apply this successively with the other coordinate fixed. The factor is bounded, and the analytic polar charts have bounded derivatives on this real annulus and small neighborhoods. This proves (32) including the inner endpoint.

With $D=1+\Delta_{X,Y}$ the genuine field has the expansion
\[
        U=\sum_{j\ge0}(-1)^j
        \left[\frac{Z^{2j}}{(2j)!}D^j F+
                     \frac{Z^{2j+1}}{(2j+1)!}D^j G\right].
\]
This follows from the equation and real analyticity. By (32) and Cauchy's inequalities a bound for $D^j F$ and $D^j G$ on a smaller complex planar neighborhood is $C^{j+1}(2j)!h^{-2j}$ times $1,B$, respectively (expand the trinomial). Therefore for $|Z|\le c_2 h$,
\[
          |U-F-ZG|\le C(|Z|/h)^2(1+|Z|B).
\]
We claim $B\le C_3/h$. If $Bh$ were sufficiently large, choose a real interior point of the planar annulus with $|G|\ge B/2$. Choose the sign of a real vertical segment there so $\Re(\bar F ZG)\ge0$. For $0<|Z|\le c_3 h$ the error divided by $|Z|B$ is at most $C(c_3/(hB)+c_3^2)$, less than $1/4$ for $c_3$ small and $hB$ sufficiently large. Thus $|U|\ge |Z|B/4$ on the punctured segment. The point at $Z=0$ is strictly outside one material. The segment cannot meet that material, since its first contact would be a real zero. At the endpoint the uniform exterior bound is contradicted. The whole segment is outside the source sphere. This proves the claim.

Consequently on complex polydisks of radius $c_4 h$ in $(s,\theta,t)$ at $(1,\theta_0,0)$, uniformly in real $\theta_0$, the analytic field satisfies $|U|\le C$. In particular for any fixed orders $i,j,l$ on smaller polydisks,
\[
           |\partial_s^i\partial_\theta^j\partial_t^l U|
                         \le C_{ijl} h^{-i-j-l}.                 \tag{33}
\]
There was no cone or curvature assumption on the material. The sign choice in the vertical segment argument is what buys control of the other Cauchy datum.

## 2. Transfer at a critical radial value

We prove (29) by contradiction along a sequence with $\epsilon h^{-5}\to0$. Fix $T>1$. For each real $\theta$ use the disk $|s-1|\le b_0 h^3$, with $b_0>0$ small depending on $\nu$. Denote its two equatorial roots by $1\pm e$, $e=\epsilon\cos\theta$. If they coincide the derivative vanishes too, by continuity of divided differences from other angles. Taylor's formula and (33) give
\[
   U_s(1,\theta,0)=O(\epsilon^2 h^{-3}),\quad
   U(1,\theta,0)=-\tfrac12 e^2 U_{ss}(1,\theta,0)+O(\epsilon^3 h^{-3}).
\]
For $e\ne0$ use the difference and average of the two identities at $1\pm e$. The bounds also hold on a smaller complex angular disk of radius $c h$, by the identity theorem in $\theta$ applied to the two equatorial root equations and the same Taylor estimates. In particular $U_{\theta\theta}(1,\theta,0)=O(\epsilon^2 h^{-4})$ by Cauchy, since $U(1,\theta,0)=O(\epsilon^2 h^{-2})$ there.

For $0\le t\le T\epsilon$ the derivative $U_s$ has a unique zero $\sigma(t)$ near 1 in the disk just chosen. In fact $U_{ss}$ differs from $U_{ss}(1,\theta,0)$ by at most $C b_0+O(\epsilon h^{-3})$, and $U_s(1,\theta,t)=O(\epsilon^2 h^{-3}+\epsilon h^{-2})=o(h^3)$. Compare on the boundary to $U_{ss}(1,\theta,0)(s-1)$ by Rouché. The zero is simple and
\[
       |\sigma(t)-1|\le C(\epsilon^2 h^{-3}+\epsilon h^{-2}),\quad
       |\sigma'|\le C h^{-2},\quad
       |\sigma''|\le C h^{-3}(1+|\sigma'|)^2 .
\]
All differentiations are with $\theta$ fixed. We must ensure the physical sheets stay here up to a meeting. A large common slope of both sheets is allowed, so one cannot assume this from the equatorial separation. The following argument proves it.

Let $a_0=U_{ss}(1,\theta,0)$ and project to $f=\Re(U/a_0)$ on real arguments. On the same disk's real interval, for **both** signs $|t|\le T\epsilon$, $1/2\le f_{ss}\le3/2$ and its unique minimum is at $\sigma_R(t)$ within $o(h^3)$ of one by the same derivative bounds. Its value $M(t)$ has $-C\epsilon^2\le M(0)\le0$ by the two roots, and $|M''|\le C h^{-4}$ by $M''=f_{tt}-f_{st}^2/f_{ss}$. Choose the sign of $t$ for which $t M'(0)\ge0$. On that half interval $M(t)\ge-C\epsilon^2 h^{-4}=o(h^6)$ in the sense of a lower bound by a negative quantity of that order. The boundary values of $f$ at both endpoints in $s$ are therefore positive by convexity. The two physical real sheets cannot escape through either endpoint, and so $M(t)\le0$ throughout that half interval. At its far end Taylor's formula gives $|M'(0)|\le C\epsilon h^{-4}$. Now $M(t)\ge-C'\epsilon^2 h^{-4}$ on **both** halves, and both real roots remain in the interval all the way to $T\epsilon$. In this step we used existence of whole real graphs also for negative latitude. No uniform radius of a complex root chart was assumed.

Set $t_*=T\epsilon$. On this latitude some angle $\theta_*$ has equal heights by exchange under the half-turn. Their common radius is a double root by continuity of divided differences from unequal heights. With this fixed $\theta_*$ it must be $\sigma(t_*)$. At the meeting $U_t=0$ and $\sigma'(t_*)$ is real. Indeed locally the analytic function is divisible by $(s-s_1)(s-s_2)$ with a smooth quotient for the smooth real heights $s_i$: divide first by the integral of the derivative formula for a simple linear factor, then note the quotient vanishes at $s_2$ by density and divide again. Thus $U_{st}=-U_{ss}(s_{1,t}+s_{2,t})/2$ there.

Write $F_*(t)=U(\sigma(t),\theta_*,t)$. Then $F_*(t_*)=F_*'(t_*)=0$ and
\[
       F_*''=U_{tt}-U_{ss}(\sigma')^2,\qquad
       |F_*'''|\le C h^{-3}(1+|\sigma'|)^3.
\]
For the second identity differentiate along the critical curve using $U_{st}+U_{ss}\sigma'=0$, leaving only third derivatives of $U$ contracted with $(\sigma',1)$ three times. Throughout the interval $1+|\sigma'|\le 2(1+|\sigma'(t_*)|)$ for small $\epsilon$, by the displayed differential bound for $\sigma''$ and $\epsilon h^{-5}=o(1)$. Also $U_{ss}=a_0+o(1)$ and $U_{\theta\theta}=o(1)$ there along the critical curve, by (33) and the initial angular derivative estimate. The exact PDE
\[
   s^2U_{ss}+(1-t^2)U_{tt}-2t U_t+
             (1-t^2)^{-1}U_{\theta\theta}+R^2 U/s^2=0
\]
at the meeting yields
\[
   F_*''(t_*)/a_0=-(1+|\sigma'(t_*)|^2)(1+o(1)).
\]
The third derivative remainder in transferring to zero is $o(\epsilon^2(1+|\sigma'(t_*)|^2))$ after normalization. Yet
$F_*(0)/a_0=-e^2/2+o(\epsilon^2)$ by the initial Taylor formula and $\sigma(0)-1=O(\epsilon^2 h^{-3})$ (the correction costs $O(\epsilon^4 h^{-6})$ after division by $a_0$). Hence
\[
          1\ge T^2(1+|\sigma'(t_*)|^2)(1+o(1))-o(1),
\]
a contradiction. This proves (29).

## 3. Paid equatorial rows

For (31) suppose $\epsilon^5 h^{-7}\to0$. In particular $\epsilon/h\to0$. On a disk $|s-1|<c h$ at the equator and angular disks of radius $c h$, (33) and (30) give
\[
           |E_0|\le C h^{-8},\qquad |E_1|\le C h^{-7}.
\]
Indeed on the outer radial circle $|P|\gtrsim h^2$, and Cauchy integration of each quotient gives the bounds inside too. Local removability for all real angles suffices since this integral supplies the holomorphic extension. All fixed derivatives incur at most $C_j h^{-j}$ on smaller disks by Cauchy. If only finitely many bounded real angular derivatives of $B_\epsilon$ are given, differentiate the same radial contour integral at real angles instead, to the required order.

Uniformly for bounded complex $y,\tau$ and real angles we have
\[
    \epsilon^{-2}U(1+\epsilon y,\theta,\epsilon\tau)
                =y^2-C^2+B_\epsilon(\theta)\tau-\tau^2+o(1).
\]
In detail, truncate in $s-1,t$ through total degree six. The analytic remainder after normalization is $O(\epsilon^5 h^{-7})$ by (33). To check the polynomial, rescale the exact PDE as above. It solves for the two $\tau$ derivatives using bounded-coefficient multiples of the two $y$ derivatives, and angular derivatives accompanied by $\epsilon^2$ (also lower order terms). At $\tau=0$ the errors from $E_0,E_1$ in value and first $\tau$ derivative are respectively $O(\epsilon^6 h^{-8})$ and $O(\epsilon^5 h^{-7})$, including fixed $y$ derivatives and scaled angular derivatives $\epsilon\partial_\theta$. These tend to zero. The explicit $i\sigma$ term contributes $O(\epsilon^3)$. Equating the polynomial coefficients successively in $\tau$ preserves the errors through total degree six. The surviving limiting equation is $U_{\tau\tau}+U_{yy}=0$ in the scaled variables with initial polynomial $y^2-C^2$ and prescribed slope $B_\epsilon$, giving the displayed formula.

Fix $T>1$ greater than $2+\sup|B_\epsilon|$. On $0\le\tau\le T$ a fixed sufficiently large $|y|$ encloses exactly the two zeros by Rouché and continuity. On the last latitude the limiting quadratic has its two roots uniformly separated because $|T^2+C^2-B_\epsilon T|$ is uniformly positive. The small analytic error preserves this by separate small circles around its two roots. The two real heights begin inside the large circle and cannot cross its boundary. Their half-turn exchange forces a double root somewhere on that latitude, impossible. This proves (31). As in roots-band.md, one can instead use any shorter fixed rescaled interval under compact analytic angular control, but here whole legal walls are stipulated.

The two estimates improve the corresponding power costs for hypothetical physical matches. They do not exclude much larger interior data, continuation from a different carrier, a different equatorial pair, or arbitrarily high degeneracy. The argument also explains why merely improving directional interpolation at fixed source budget does not produce a whole wall.

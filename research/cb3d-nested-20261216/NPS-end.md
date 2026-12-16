# N-PS. Shift-average currents at the true outgoing end

Research continuation of NPS-1. This isolates the outgoing branch when accompanied by local radial passivity. It does not by itself contradict a second wall.

## Averaging the boundary observable

Write $m=|Z|=\rho|u_\rho|$, and let $b>0$ be the shift of NPS-1. The mean of the one-form (2) there over a full uniform turn of $\beta$ is, for $m>0$,
\[
 \langle\omega_b\rangle_\beta=\frac{K_b(m)}{2k\rho}*dm,
 \qquad
 K_b(m)=\frac2{\pi^2}\left[1+\frac{m^2-b^2}{2mb}
                       \log\!\frac{m+b}{|m-b|}\right].           \tag{4}
\]
Use $K_b(0)=0$ and $K_b(b)=2/\pi^2$ by continuity. At $m=0$ the one-form is zero, also by the direct formula. For clarity, all shift identities of NPS-1 may first be used with integration in $b$ against a smooth nonnegative density supported away from zero.

To prove (4) take $A+iB=m e^{iv}$ and turn $v$ uniformly. The first term in (2) averages to zero by oddness. The coefficient of the angular differential in the other terms vanishes by the same symmetry. For the radial coefficient the mean of $F_b\cos v$ equals the mean of
\[
 \frac{m|\sin v|(m-b\cos v)}{\pi(m^2+b^2-2mb\cos v)}
\]
by integration by parts, since $\partial_v\arg(m e^{iv}-b)=m(m-b\cos v)/(m^2+b^2-2mb\cos v)$. This equals the radial coefficient of the remaining term of (2) before division by $2k\rho$. The sum of the means is
\[
 \frac{2m}{\pi^2}\int_{-1}^1\frac{m-bx}{m^2+b^2-2mbx}\,dx,
\]
which proves (4). The equality at $m=b$ follows by continuity or one-sided integration, since the endpoint factors are bounded by direct projection in (2). For every $m>0$, $K_b(m)>0$. For $m<b$ use $\int_0^t(1-x^2)^{-1}dx<t/(1-t^2)$ with $t=m/b$. The formula is also bounded uniformly for positive $m,b$ by continuity in $m/b$ including both endpoints.

On a regular hard wall take $\tau=(-\nu_z,\nu_\rho)$ with $\partial_\tau\nu=\kappa\tau$ and use arclength $\ell$. Then at $\nu_\rho q\ne0$
\[
 \frac{\partial_\nu m}{\rho}
   =-\operatorname{sgn}(\nu_\rho)\,\partial_\tau(\nu_z |q|).
\]
Indeed $u_{\nu\nu}=-(\kappa+\nu_\rho/\rho)q$ and the mixed Cartesian Hessian entry is $\partial_\tau q$. Differentiating $m=\rho|u_\rho|$ cancels the axial curvature term. This gives the oriented wall contribution to (4), with the sign of the boundary orientation. At $\nu_\rho q=0$ the unaveraged magnitude derivative need not exist but the product with $K_b(m)$ extends by zero.

## Outgoing versus an added incoming spherical term

At a fixed polar angle $0<\theta<\pi$ on a large circle $R$, take outward derivative $\partial_R$ and positive unit tangent $\tau$. The density of the one-form with respect to angular arclength $d\ell/R$ is
\[
 R\langle\omega_b(\tau)\rangle_\beta
       = K_b(m)\partial_Rm/(2k\sin\theta).                      \tag{5}
\]
On the true pure end (5) tends to zero. More exactly consider also regular mixed ends
\[
 u=p+\frac{a_+(\theta)e^{ikR}+a_-(\theta)e^{-ikR}}R+O(R^{-2})
\]
with the corresponding derivative expansions through order two, as hold for smooth Herglotz corrections plus compact outgoing scattered fields. Then
\[
 \rho u_\rho=ik\sin^2\theta\,(a_+e^{ikR}-a_-e^{-ikR})+O(R^{-1})
\]
with the first radial derivative expansion. For fixed $b>0$ define $Q_b(v)=\int_0^v K_b(s)\,ds$. The map $\zeta\mapsto Q_b(|\zeta|)$ is $C^1$ including at zero. Its gradient is uniformly continuous on bounded sets. Hence (5) is
\[
 \frac1{2k\sin\theta}\frac d{dR}
 Q_b\!\left(k\sin^2\theta\,|a_+e^{ikR}-a_-e^{-ikR}|\right)+o(1).
\]
The derivative on the right is continuous periodic. It tends to zero precisely when it is identically zero, equivalently $a_+\,\overline{a_-}=0$ by the strict increase of $Q_b$. The same conclusion holds with a nonzero nonnegative smooth compact average in positive $b$. The real surface flux in the original order-one variable also satisfies
\[
 \lim_{R\to\infty}\Im\!\left(\overline{\rho u_\rho}\,
                      \partial_R(\rho u_\rho)\right)
    =k^3\sin^4\theta (|a_+|^2-|a_-|^2).
\]
Thus vanishing of (5) together with a nonnegative limiting flux at every nonpolar angle forces absence of the entire incoming spherical term, and conversely. In the actual illumination class $p+Hh$ with smooth density, the incoming coefficient is a nonzero fixed constant times $h(-\theta)$ in directional notation, so this pair of endpoint conditions selects exactly $h=0$. No inference from just the first condition is valid without ruling out the reverse sign.

In particular the mixed example R998 does not enjoy both conditions. In fact its forward belt has an open subbelt of nonzero density. On the opposite belt the outgoing correction from the entire mixed illumination has zero coefficient, so the outward spherical coefficient there is just the analytic scattered pattern divided by $4\pi$. That pattern is not identically zero by R998. An open subset has both signs present, forcing nonvanishing radial oscillation in (5). This is a physical-end distinction. The signed integral in (3) still contains a bulk difference, so this distinction is not an incompatibility theorem for a pair of walls.

# NEN45-1. True moving hyperbolic cone and its nonvanishing energy scale

This uses N301, N323, N327, N333, N339 with precisely the cleared same-ray finite-ratio hypothesis in N333 and degree two, including one persistent ordinary companion. Coordinates are those of N327 with axial direction $v=\pm i$. The actual joint root has $y(e^s)=e^{\phi(s)}$, with $\phi(s)=s+2T+o(1)$ at $s\to-\infty$, $0<T<\infty$. The two genuine components are taken as real quadratures, using conjugacy in N335. The discrete sign of the entire pair at the joint root is fixed on this final interval. In the quadrant $0<x<y$ with bounded small $y$ use that determination, with axis-regular unweighted full field $U(x,y)$ as in N327 (2), including its signed entire contribution on the diagonal. It is not a freely chosen solution of the limiting scale equation.

## The moving edge

All fixed positive derivatives of $\phi(s)-s$ are $o(1)$ and the convergence holds holomorphically in a thinner fixed strip. In fact the two opposite disk coordinates separate by a fixed amount since only one stays in a compact subset. By the bounded monic coefficients and clearance there is a single joint root mapping a small relative disk at each $x$ holomorphically to $D$. In the disk uniformization the chart maps infinity to zero. Schwarz–Pick gives a hyperbolic displacement $O(\epsilon)$ from the joint center $y(x)$ on a disk of radius $\epsilon x$ for small fixed $\epsilon$. The inverse chart is univalent and finite on the Euclidean disk of radius $(1-|Y|)/2$ centered at the outgoing disk value $Y$ for all late centers. Koebe and distortion bound physical displacement by $C\epsilon\,\mathrm{dist}(y(x),\partial D)\le C\epsilon y(x)$ in axial coordinates. Thus the quotient by $x$ extends with uniform bounds above and away from zero, and all translation limits in log coordinates are constant by the real limit. The graph can be written uniquely as
\[
  x=e^{\tau-\eta},\qquad y=e^{\tau+\eta},\qquad
  \eta=T(\tau)=T+o(1),\qquad T^{(j)}(\tau)=o(1)\quad(j\ge1)
\]
for sufficiently negative real $\tau$ by inversion of $(s+\phi(s))/2$.

## Nonexponential energy

Set $P(\tau,\eta)=e^{\tau/2}U(e^{\tau-\eta},e^{\tau+\eta})$. Each real linear projection satisfies
\[
 P_{\tau\tau}-P_{\eta\eta}-\coth\eta\,P_\eta-P/4+k^2e^{2\tau}P=0,\qquad
 P_\eta(\tau,0)=0,\qquad P(\tau,T(\tau))=0 .
\]
Indeed $\sqrt{y-x}\,U=\sqrt{2\sinh\eta}\,P$ obeys the mixed equation of N327. Axis regularity comes from the even three-dimensional recurrence. For $w=\sinh\eta$ put
\[
 E(\tau)=\tfrac12\int_0^{T(\tau)}
       [P_\tau^2+P_\eta^2+(k^2e^{2\tau}-1/4)P^2]w\,d\eta.
\]
This is uniformly equivalent to the same integral with all three coefficients one. To see coercivity, integration by parts with $w$ gives
$\int w'P^2=-2\int wPP_\eta$ with no endpoint term and $w'/w\ge\coth(T+1)>1$. No spectral simplicity is used. Direct differentiation yields
\[
 E'=k^2e^{2\tau}\int wP^2-\tfrac12 w(T(\tau))\,T'(\tau)(1-T'(\tau)^2)P_\eta(\tau,T(\tau))^2 .
\]
On every late interval $I$ of length at most 2,
\[
    \int_I P_\eta(\tau,T(\tau))^2d\tau\le C\sup_I E .
\]
For this, multiply the equation by $w\chi P_\eta$ with smooth $\chi=1$ near $T$ and zero near $0$. After integration in time and space the time endpoint terms are $\int w\chi P_\tau P_\eta$, the moving endpoint coefficient is $-w(T(\tau))(1-T'^2)/2$, and the remaining terms have bounded coefficients relative to $w$ on the fixed support. Here one uses $P_\tau=-T'P_\eta$ at that boundary. The estimate follows since $T'=o(1)$.

Consequently $\sup_I E-\inf_I E=o(1)\sup_I E$, uniformly for all scalar projections. A nonzero projection cannot vanish in energy on any late interval, by analytic uniqueness. The full pair cannot vanish identically, by continuation of its actual Cauchy germs and the two growing plane components in N323, or directly by the affine independence of the limiting compact profile after subtraction of the anchor. Thus the sum of the two energies is positive and at worst subexponentially small,
\[
           E_{\rm sum}(\tau)\ge c_\epsilon e^{\epsilon\tau}
                   \quad(\tau\ll0,\ \epsilon>0).
\]
This follows by iterating the unit interval comparisons, with the finite initial interval absorbed in $c_\epsilon$.

## Oscillation of the true anchor

Write $A(s)=F_B(e^s)$ in N333. For some real component the local oscillations
\[
      D_p(s)=\|A-\mathrm{avg}_{[s,s+1]}A\|_{L^p[s,s+1]}
\]
cannot be $O(e^{c s})$ for any fixed $c>0$. Otherwise each component converges to a constant at an exponential rate in local $L^p$ by summing the estimates for overlapping intervals. Its derivatives to every fixed order then decay at some exponential rate on the real line by uniform bounds for all derivatives in the strip of N327 and elementary interpolation (first use the Lipschitz estimate to pass to sup, then difference quotients). Applying N333 §1 before taking limits gives
\[
 D(s)=e^{s/2}f(e^s)=-\int_0^\infty A'(s+t)(e^t-1)^{-1/2}dt + O(e^{s/2})
\]
with a fixed smooth extension of $A$ constant after a finite time. Use the small-$x$ cutoff in the differentiated Abel formula there. The derivative of $(B-x)^{-1/2}$, smooth-kernel terms and the tail at fixed positive $x$ contribute the stated error. Hence $D$ is exponentially small. Its first derivative is as well, since its derivatives through order two are bounded. In detail the twice-integrated Abel equation gives $g_1(x)=f(x)/\sqrt{B-x}$ as the derivative of an upper Abel integral plus an integral of $g_1$ against a smooth Volterra kernel and a bounded endpoint term. The derivative of the upper Abel integral is $O(x^{-1/2})$, its next two derivatives are $O(x^{-3/2})$ and $O(x^{-5/2})$ by moving derivatives to the input cut off near zero. The smooth Volterra term has the same or better derivative bounds by the already established bound on $g_1$ and then its first derivative. This proves the assertion by interpolation. The entire correction costs $O(e^{s/2})$. Formula N327 (2), scaling its segment to $[0,1]$, now shows that $P,P_\tau,P_\eta$ are exponentially small uniformly on the entire interval including the axis, contradicting the energy estimate. The argument also proves $E_{\rm sum}(\tau)\to0$ from N339 without assuming an exponential rate.

The derivative of the opening need not be summable. The observation controls only the logarithmic scale of the true energy and supplies starting sequences for normalization. It alone gives no impossibility.

# The last complete circle and the angular condition of W

Use the assumptions of Theorem W except for (W1). It suffices in that theorem to have numbers $a>0,C>0,N\ge0$ with
$$
  \left|[e^{in\theta}]\,W(r,\mu(r),\theta)\right|
                         \le C r^{-N} e^{-a|n|}                 \tag{W4}
$$
on the **single family at the upper angular limit**. Here the coefficient is the Fourier coefficient with integration against $e^{-in\theta}$ and factor $1/(2\pi)$. Values at contacts with the physical wall are obtained by the smooth trace from the fluid and equal zero. No radial differentiability of $\mu$ is requested. In fact (W4), (W1), and analyticity of the wall germ at the entire seam are equivalent under the other assumptions of W and the physical match.

Indeed (W1) implies (W4) by continuity. The actual solution has size $O(r^2)$ uniformly at the seam by its smooth real expansion. The geometric interpolation of this bound with (W4), with weights $N/(N+2)$ and $2/(N+2)$, respectively, gives the uniform bound
$$
                 C' e^{-a' |n|},\qquad a'=2a/(N+2)
$$
at the upper limit. It holds at the lower limit as well by reflection. In the meridian region $0<r<R$, $|\phi|<\mu(r)$ each Fourier coefficient $W_n$ satisfies
$$
 (-\Delta_{t,x}+V_n)W_n=0,\qquad
                 V_n=\frac{n^2-1/4}{(b+t)^2}-1
$$
by the equation on complete circles and the circular weight. Thus $V_n\ge c n^2$ for all sufficiently large $|n|$. Take $R$ fixed and small. A positive supersolution for these indices is
$$
        P_n=C_1\left(e^{-a'|n|}
                     +e^{-\lambda |n|(R^2-r^2)}\right)
$$
with $\lambda>0$ small, since the Laplacian of the second exponential is that exponential times $4\lambda|n|+4\lambda^2 n^2 r^2$. The first term handles the two side limits and the second handles the outer circle by the elementary uniform bound on the field there. At the vertex $W_n$ tends to zero. The maximum principle applied to each real projection gives $|W_n|\le P_n$ throughout the region. For instance one may take a positive interior maximum of the difference with the supersolution, since the quantities extend continuously to the compact closure. Hence (W1) holds on $r<R/2$ with $N=0$ and a possibly smaller uniform angular rate. The finitely many remaining indices are harmless. Theorem W now gives analyticity.

Conversely, if the positive graph is jointly analytic at the seam, the actual physical match gives absence of all logarithms and hence analytic continuation by A. This analytic field agrees throughout the local glued fluid by interior uniqueness. It has a uniform angular strip at small spatial radii, by compactness, so (W4) follows by shifting the Fourier contour.

This equivalence does not show that the real-fluid Fourier bound is automatic. In particular smoothness gives rapid decay in $|n|$ but does not by itself give (W4).

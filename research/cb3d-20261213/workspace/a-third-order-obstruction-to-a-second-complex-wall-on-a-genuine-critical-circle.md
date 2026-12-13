# A third-order obstruction to a second complex zero wall on a true critical circle

## Statement

For every preassigned \(k>0,d\in S^2\), take the coefficient-one incident \(e^{ikd\cdot x}\) and the full complex far field in the \(e^{ikr}/(4\pi r)\) convention. There exist smooth solid tori of revolution in the original CB class with an equatorial circle on a spherical wall patch such that, for the true total \(U\) and its radial conormal \(q\),
\[
 q=0,\qquad \Im(\overline{q_s}\,q_{ss})\ne0
\]
on the entire circle. Here \(s\) is signed meridional arclength on the spherical wall and \(n\) is signed radial distance from it using the same radial orientation for \(q\). In the analytic continuation through the wall one has, near that complete circle,
\[
                 c\,|n|(|s|+n^2)\ \le\ |U|\ \le\ C\,|n|(|s|+n^2).
\]
A nonexceptional real phase has a unique additional nodal sheet normal to the wall there; its quadratic meridional bending coefficient distinguishes it from that of every other nonexceptional phase modulo \(\pi\). The exceptional real phase has two additional sheets, with meridian tangents \(s=\pm n/\sqrt{3}\). These bodies are determined against all legal competitors by the same original complete complex far field.

More generally, at a smooth curve of complex conormal zeros of a smooth physical Dirichlet wall, a second smooth complex zero wall transverse to the first at a point with \(q_s\ne0\) requires \(\Im(\overline{q_s}q_{ss})=0\). Here \(s\) is the surface geodesic coordinate perpendicular to the critical curve. The conclusion concerns the fluid-side jet alone. In particular the actual example violates a necessary crossing condition at finite order on the very circle where its total and gradient both vanish.

## Proof

**The normalized conormal of the two apertures.** Use the true smooth tori and both aperture asymptotics of the appended construction. At unit radius the frequency \(t\) belongs to \([18/25,39/50]\), the northern opening has geodesic radius \(\epsilon\), and the southern one has radius \(\epsilon\lambda^{1/3}\), \(1/5\le\lambda\le7/10\). The fixed-\(\epsilon\) thickness is chosen before applying the two-parameter zero argument, uniformly small enough for \(o(\epsilon^9)\) accuracy of the actual conormal and its first two meridian derivatives about the equator after radial pullback. This accuracy uses convergence on a fixed smooth spherical patch away from the openings; higher local norms follow by ordinary boundary regularity there. Thus the equatorial complex zero is exact for the smooth positive-thickness body.

Write \(b=\cos\vartheta\) for the observation on that sphere, \(K_t(b)\) for the interior ball's off-diagonal outward conormal Poisson kernel with source at the north pole, and \(K_{\rm eq}(\alpha)\) for its azimuthal average with a source at polar distance \(\alpha\) evaluated at the equator. Let \(R(b,\alpha)\) be the corresponding northern average at observation \(b\), divided by \(K_{\rm eq}(\alpha)\). The southern normalized kernel is \(R(-b,\alpha)\). Write \(Z(b)=K_t(b)/K_t(0)\). Then \(R(b,0)=Z(b)\). Writing \(R=Z+\alpha^2 R_2+O(\alpha^4)\), spherical averaging about the source and the spherical Laplacian on zonal functions give
\[
 R_2(b)=\tfrac14\big[(1-b^2)Z''(b)-2bZ'(b)-Z''(0)Z(b)\big].
\]
In particular
\[
 R_2''(0)=\tfrac14\big[Z''''(0)-6Z''(0)-Z''(0)^2\big].                \tag{1}
\]

**Uniform sign from all angular momenta.** For the ball the interior Dirichlet-to-Neumann multiplier of spherical order \(l\) is \(t j_l'(t)/j_l(t)=l-c_l\), with \(c_l=tj_{l+1}(t)/j_l(t)\). For this frequency interval \(0<c_l<1/4\) uniformly. Indeed the defining alternating power series of the spherical Bessel function divided by \(t^l/(2l+1)!!\) lies between \(1-t^2/[2(2l+3)]\) and 1, by the ratios of consecutive terms. This gives \(c_l\le t^2/(2l+3-t^2/2)<1/4\).

The sequence \(c_l\) has a positive Hausdorff moment representation \(c_l=\int_0^1 v^l\,d\mu_t(v)\). To see this, start with the zero sequence and iterate \(x_l\mapsto t^2/(2l+3-x_{l+1})\). The Bessel three-term recurrence makes \(c\) a fixed point. The iterates are nonnegative and bounded by \(c\), and the map is a strict contraction in sup norm on this order interval since \(t^2/(3-1/4)^2<1\). Each iterate is a moment sequence. Indeed \(a_l=(2l+3)^{-1}=\frac12\int_0^1 v^l\sqrt v\,dv\), shifts correspond to multiplying the measure by \(v\), and products of moment sequences correspond to pushing their product measures forward by multiplication. Expand \(t^2a_l\sum_{m\ge0}(a_l x_{l+1})^m\); the masses sum to a finite number. Weak compactness on \([0,1]\) gives the representation at the limit, of mass \(c_0<1/4\).

Let \(P_v(b)=(1-v^2)(1-2vb+v^2)^{-3/2}\) be the spherical Poisson generating function \(\sum(2l+1)v^lP_l(b)\) (in this single formula \(P_l\) is a Legendre polynomial). Abel regularization of the conormal kernel then yields off the diagonal
\[
 -4\pi K_t(b)=2(2-2b)^{-3/2}+\int_0^1 P_v(b)\,d\mu_t(v).             \tag{2}
\]
In detail, the \(l\) multiplier gives \(\rho\partial_\rho P_\rho\) and the \(c_l\) multiplier gives \(\int P_{\rho v}\,d\mu_t\) before letting \(\rho\uparrow1\). On a band about \(b=0\) the kernels and any fixed number of derivatives in \(b\) converge uniformly under the integral. Distributional uniqueness of the spherical harmonic expansion identifies this smooth off-diagonal limit with the DtN kernel.

Normalize (2) at zero. The result is an average of \((1-u b)^{-3/2}\) over a probability measure on \([0,1]\), with an atom of mass at least \((1/\sqrt2)/(1/\sqrt2+1/4)>1/2\) at \(u=1\). The Laplace term has weight \(1/\sqrt2\); the remaining terms have \(u=2v/(1+v^2)\) and total unnormalized weight at most \(c_0\). Write \(m_j\) for the moments of this probability. Then \(Z'(0)=3m_1/2\), \(Z''(0)=15m_2/4\), and \(Z''''(0)=945m_4/16\). Since \(m_4\ge m_2^2\) and \(m_2\) is uniformly larger than \(1/2\), (1) gives
\[
 4R_2''(0)\ge 45m_2^2-\tfrac{45}{2}m_2>c>0,\qquad Z'(0)>c .
\]
These signs concern the full conormal kernel.

**The complex third-order jet.** Write \(Q(b)\) for the actual pulled-back conormal divided by the northern complex weight \(A_N\) of the appendix. The southern-to-northern weight ratio is \(-1+o(\epsilon^6)\) and \(|A_N|\asymp\epsilon^3\). The appendix's normalized disk moment formula applies also to the real tests \(\partial_b^j R\), \(j=0,1,2\), because these are uniformly smooth polar tests away from the two disks' observation diagonal. Its strictly positive variance constant is denoted \(C_*\). North and south are related by \(b\mapsto-b\). Thus
\[
\begin{aligned}
 Q(0)&=0,&
 \Re Q'(0)&=2Z'(0)+O(\epsilon^2),& \Im Q'(0)&=O(\epsilon^4),\\
 \Re Q''(0)&=O(\epsilon^2),&
 \Im Q''(0)&=\epsilon^4 C_*(\chi_N-\lambda^{4/3}\chi_S)R_2''(0)+o(\epsilon^4).
\end{aligned}
\]
Here \(\chi_N<-9/10\) and \(\chi_S>2/5\) throughout the interval by the rational spherical-pressure certificate in the appendix. The thickness errors are \(o(\epsilon^6)\) after division by \(A_N\). Uniformity of the disk expansion follows equivalently by passing to a convergent parameter subsequence. It follows that \(\Im(\overline{Q'}Q'')<-c\epsilon^4\) for all sufficiently small members of the construction. In the actual unnormalized conormal the absolute value is bounded below by \(c\epsilon^{10}\) in these unit-size coordinates. Multiplication of the conormal by a nonzero scalar and a real local change \(b=b(s)\) preserve nonvanishing, since the Wronskian is multiplied by the scalar's absolute square and by \((b')^3\). Radial pullback changes the conormal by a constant nonzero real factor. Ordinary spatial scaling now gives all prescribed \(k,d\).

**Intrinsic crossing test and the real nodal branches.** Use Euclidean normal distance \(n\) to a smooth wall, and geodesic coordinates \(s,y\) on it, with \(s\) signed distance from the critical curve and \(y\) along it. On the spherical example take \(s\) measured from the equator. The Dirichlet equation on the wall gives
\[
 U_{nn}=-Hq,\qquad U_{nnn}=(H^2-\partial_nH-k^2)q-\Delta_\Gamma q ,
\]
where \(\Delta=\partial_n^2+H_n\partial_n+\Delta_{\Gamma_n}\), \(H=H_0\). Since \(q=0\) along the curve, \(\Delta_\Gamma q=q_{ss}+h q_s\) there, with \(h\) real. In the plane perpendicular to the curve, the leading nonzero homogeneous term of a real quadrature with \(a_\phi=\Re(e^{-i\phi}q_s)\ne0\) is \(a_\phi n s\). In the full chart the leading term is still this one because \(q_y=0\). Any transverse second complex wall through the point must therefore have tangent plane \(s=0\). Indeed every tangent vector of that wall lies in the zero set of \(ns\), and a two-plane contained in two distinct two-planes lies in one of them. Its tangent plane consequently contains the \(n\) direction. For the phase with \(a_\phi=0\) the Hessian of the real total vanishes at the point; its Taylor coefficient on the \(n\) axis of degree three is \(-\Re(e^{-i\phi}q_{ss})/6\). A curve on the transverse wall tangent to the \(n\) axis forces this coefficient to vanish. Since all the Hessian terms of this real quadrature vanish, the same conclusion uses only its one-sided expansion. When \(q_s\ne0\) this gives the stated necessary condition.

For the constructed axisymmetric circle the Wronskian is nonzero, so the exceptional real quadrature has \(b_\phi=\Re(e^{-i\phi}q_{ss})\ne0\). Its cubic term is
\[
                    (b_\phi/6)n(3s^2-n^2).
\]
Its analytic quotient by \(n\) has a nondegenerate indefinite quadratic critical point, giving exactly two transverse analytic branches with tangents \(s=\pm n/\sqrt3\) by the real analytic Morse lemma. For every other real phase the quotient has nonzero derivative \(a_\phi\) in \(s\) at zero, so its unique secondary graph has
\[
 s=\frac{\Re(e^{-i\phi}(q_{ss}+h q_s))}{6\Re(e^{-i\phi}q_s)}\,n^2+O(n^3).
\]
The Wronskian makes this fractional linear function of the real phase line injective away from its pole. Rotation and compactness extend the statements around the entire circle. For the complex total its analytic quotient by \(n\) equals \(q_s s-(q_{ss}+h q_s)n^2/6+O(s^2+|sn|+|n|^3)\). The two coefficients in front of \(s,n^2\) are independent over \(\mathbb R\), giving the upper and lower bounds after shrinking the neighborhood. Finally the global far-field uniqueness of these same finite tori against every original body is proved in the appended construction. No assumption on a competitor's topology is involved.

## Historical scope

The original two-window example supplied \(q=0\), \(q_s\ne0\) on a true physical ring. Its corrected secondary-sheet proof uses propagation through a finite radial interval and leaves the higher branches of the derivative-null phase unspecified. The present conormal-kernel moment calculation tests the complex crossing at the wall itself, gives its finite order and proves the behavior of that phase for the chosen finite bodies. The general original CB conjecture remains open.


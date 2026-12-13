# An equation for the two curvature components at a closed quarter-angle crossing

Let \(\gamma(s)\) be a smooth embedded closed curve of length \(L\) with periodic orthonormal parallel normal frame (Bishop frame). Two smooth walls intersect on it. Take the normal ray directions in the frame to be constant, at angles \(0,\alpha\), with \(\alpha=\pi/4\) or \(3\pi/4\). Let each wall agree with its straight transverse ray to order five along the curve: its graph displacement is \(O(r^6)\) in smooth signed ray coordinates. The higher jets and all shapes away from the curve may vary. Denote the curvature vector \(\gamma''\) in the normal frame by \(\kappa\), and its components in the angular-bisector and the perpendicular directions by \(u(s),v(s)\). Put \(P=uv\).

If the curve is exposed for distinct original smooth obstacles with equal one-unit-plane data, a nonzero smooth \(L\)-periodic scalar \(a\) must satisfy
\[
                   (P a')'+
       \left[\frac{|\kappa|^2P+P''}{4}
                         -\frac{u'v'}{12}\right]a=0.             \tag{1}
\]
The equation for a suitable real quadrature has real nonzero \(a\). It is independent of its unknown first transverse degree and of \(k,d\). The same conditions apply to two such local zero walls for any nonflat smooth Helmholtz field in their fluid sides. No curvature nonvanishing or division by \(P\) is needed in (1).

In particular, if \(P\) is nowhere zero define
\[
      Q=\frac{|\kappa|^2-(\log|P|)''}{4}
                          -\frac{u'v'}{12P}.
\]
The kernel of \(b\mapsto b''+Qb\) on the arclength circle must be nonzero. If \(\int_0^L Q\,ds>0\) and \(\max Q<(2\pi/L)^2\), the kernels are zero and equality of the original far fields is impossible at **every** \(k,d\).

## Geometric calculation

Take transverse polar coordinates \(r,\phi\) in the parallel frame, put \(H=\kappa\cdot(r\cos\phi,r\sin\phi)\), \(h=1-H\), and replace the physical quadrature \(U\) by \(W=\sqrt h\,U\). In the tube the exact conjugated equation is
\[
 \left[\Delta_\perp+\partial_s(h^{-2}\partial_s)+k^2+
 \frac{|\kappa|^2}{4h^2}+\frac{H_{ss}}{2h^3}
                  +\frac{5H_s^2}{4h^4}\right]W=0 .              \tag{2}
\]
Indeed the metric in the parallel frame is \(dx^2+dy^2+h^2 ds^2\); apply the divergence formula, differentiate \(h^{-1/2}W\), and multiply by \(\sqrt h\). Formula (2) also follows by setting the normal-frame twist to zero in [the complete tube expression, equation (14)](./pharos/facts/97a3c2ad3e87809a.md).

The common one-sided physical jets on the exposed component exist, and a nonzero quadrature has a least transverse degree as a section around the complete curve, by part A of that same archived result. Its leading term is \(a(s)r^m\sin(m\phi)\) with \(m\in4\mathbb N\). Write \(W_{m+j}\) for subsequent homogeneous terms. Through degree \(m+4\) their values vanish on both straight rays, because the graph displacement is \(O(r^6)\). The transverse recurrence in (2) gives \(W_{m+1}=0\); the degree \(m+2\) section is a scalar function of \(s\) times \(r^{m+2}\sin(m\phi)\). These statements use the nonresonance of \(m+1,m+2\) with the two-ray boundary and the constant-angular form of the order-zero operator \(B_0=\partial_s^2+k^2+|\kappa|^2/4\).

Project the degree \(m+2\) equation for \(W_{m+4}\) against \(\sin((m+4)\phi)\) on \([0,\alpha]\). The endpoint terms vanish. The \(B_0W_{m+2}\) term vanishes by Dirichlet sine orthogonality, and the contribution from \(W_{m+1}\) is zero. The remaining expression is the angular projection of
\[
 \sin(m\phi)\!
 \left[3H^2 a''+6 HH_s a'+
 \left(\frac{3|\kappa|^2H^2}{4}
                    +\frac{3HH_{ss}}2+\frac{5H_s^2}4\right)a\right] ,
\]
after removing the common power \(r^2\). All these terms come from order two in the coefficients of (2). In bisector coordinates \(\psi=\phi-\alpha/2\), write \(H/r=u\cos\psi+v\sin\psi\). The product \(\sin((m+4)\phi)\sin(m\phi)\) is odd about the angular midpoint since the numerator of \(\alpha/\pi\) is odd. It annihilates the even parts of the degree-two trigonometric polynomial, leaving a nonzero multiple of the coefficient of \(\cos\psi\sin\psi\). The multiplier is nonzero by the elementary integral (5) in [the circular all-angle calculation](./2026-12-02-circular-crossing-all-rational-tilts.md) with \(q=4\), in which the coefficient of \(e^{2i\phi}\) is nonzero and the even bisector part contributes zero.

The coefficients of \(\cos\psi\sin\psi\) in \(H^2,HH_s,HH_{ss},H_s^2\), after division by \(r^2\), are \(2P,P',P''-2u'v',2u'v'\), respectively. Dividing the resulting identity by six gives (1). In the nonzero case \(b=\sqrt{|P|}a\) obeys \(b''+Qb=0\). The constant trial function gives a negative first eigenvalue of \(-\partial_s^2-Q\) when \(\int Q>0\). The min–max principle bounds its second eigenvalue below by \((2\pi/L)^2-\max Q>0\). Hence zero is absent.

For a circle, choose a tilt with \(uv\ne0\); the curvature is constant in the parallel frame and \(Q=1/(4R^2)\). The inequalities persist for genuinely nonplanar closed curves. For an explicit example take
\[
        \gamma_\epsilon(t)=(R\cos t,R\sin t,\epsilon\sin 3t).
\]
For small \(\epsilon\ne0\) it is smooth, embedded, nonplanar and has positive curvature. Its half-period central symmetry takes its unit tangent and Frenet normal to their negatives and its binormal to itself. The Frenet torsion at arclength \(s+L/2\) is therefore the negative of the torsion at \(s\). Its full integral is zero, so rotating the periodic Frenet normal–binormal frame by minus the primitive of the torsion gives a periodic parallel normal frame. Choose its constant initial rotation with both bisector curvature components nonzero at \(\epsilon=0\). Smooth dependence in every needed derivative keeps \(P\ne0\), \(\int Q>0\), and \(\max Q<(2\pi/L)^2\) at small \(\epsilon\). These noncircular crossings are excluded by a finite wall jet without any global obstacle symmetry. The original unrestricted conjecture remains open.

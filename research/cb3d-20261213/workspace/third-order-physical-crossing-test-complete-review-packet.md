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



# Appendix. Complete physical torus, two aperture moments, certificates, and unrestricted comparison

# Pairwise distinct secondary real phase sheets on a genuine critical wall circle

## Statement

For each fixed \(k>0,\ d\in S^2\) there is a smooth original sound-soft solid torus for which the true coefficient-one plane field has a complete circle of critical zeros on a spherical wall patch. Its conormal has a simple meridional zero on that circle. Write \(q_\vartheta\ne0\) for the meridional derivative at the critical circle. Every phase \(\phi\) satisfying \(\Re(e^{-i\phi}q_\vartheta)\ne0\) has an additional real analytic nodal surface germ meeting the physical wall at a right angle along the whole circle. This derivative test covers all phases modulo \(\pi\) except the unique line on which it vanishes. The higher-order real nodal branches of that remaining phase are left unspecified. **No two different phases modulo \(\pi\) with these germs have the same secondary germ.** The complex zero set close enough to this circle consequently contains just the physical wall in the two-sided analytic continuation. The complete FF4 of the solid determines it against all original competitors, with arbitrary topology and no housing assumption. In particular a common critical circle with the correct crossing angle and real nodal sheets for independent phases can fail the local complex crossing condition itself.

The terms of order four in the disk radius in the normalized interior field distinguish the secondary sheets. All observations and the constructed smooth body concern the original one plane. The two polar test kernels in the proof are real interior Poisson kernels, not additional experiments.

## Proof

We use the fully stated and proved two-window construction and rational polar-pressure inequalities in the appendix. Work in its unit-radius spherical geometry, \(t\in I=[18/25,39/50]\), \(1/5\le\lambda\le7/10\). The physical radii of the two disk openings in these coordinates are \(h_N=\epsilon,\ h_S=\epsilon\lambda^{1/3}\). The material for a fixed positive thickness has its inward equatorial face at \(r=1-\delta\). The reference screen field has interior trace \(w=w_N+w_S\) supported on the disks and \(\|w\|_1=O(\epsilon^3)\). It is axisymmetric, including on each disk. Choose \(\epsilon_j\downarrow0\), and take the positive thickness at each \(j\) as small as desired **uniformly before** the degree argument selecting \(t_j,\lambda_j\) at an actual pressure zero. Besides the estimates of the appendix we can make the actual and screen totals, and inward equatorial derivatives, differ by \(o(\epsilon_j^9)\) in any fixed smooth norm on closed equatorial meridian collars, including the parts inside the ball. When comparing from inside, pull the finite field back by the radial map \(x\mapsto(1-\delta)x\) in the fixed unit ball. On the boundary patch compare radial derivatives of the pulled-back field, so its vanishing at the chosen zero is exact. The stated accuracy follows from the uniform fixed-\(\epsilon\) convergence on compact parameter rectangles in the appendix and ordinary interior/boundary estimates. In particular we can impose this accuracy in \(C^3\) on a fixed angular band about the equator with \(1/2\le r\le1\), as well as on the exterior testing sphere. The two fields vanish on the equatorial face. Division by \(1-r\) preserves the required \(C^1\) accuracy there by integrating the radial derivative. We retain the uniform far bound and the global single-realizer conclusion of the appendix.

### Complex second moments on the individual apertures

Use \(L=N_t^{\rm int}-N_t^{\rm ext,+}\) from the disk equation. Write \(L_{\mathbb R}\) for its real kernel part. Its restriction to real data is real symmetric, has positive principal symbol \(2|\xi|\), and its imaginary kernel is smooth (the two radiation choices have the same local real singular kernel, or use the Green far-field identity for the imaginary DtN part). The interior DtN is real and symmetric below the first eigenvalue. Compress \(L_{\mathbb R}\) to the zero-extended trace space of a single disk of radius \(h\) centered at \(p=N\) or \(S\); denote its inverse by \(S_h\). The Gårding estimate and small-support Sobolev estimate of the appendix give coercivity there and \(\|S_h f\|_1\le Ch^3\|f\|_\infty\), uniformly in \(t\). On each disk the true trace solves exactly
\[
   w_p=S_h f_p,\qquad
   f_p=g_t-L_{p,-p}w_{-p}-i(\Im L)_{p,p}w_p .
\]
The off-diagonal kernel between the two distinct polar neighborhoods and the same-disk imaginary kernel are smooth, uniformly in \(t\). Thus on a fixed neighborhood of \(p\), \(f_p-g_t=O(\epsilon^3)\) in every fixed smooth norm, by the trace \(L^1\) bound. Rotation invariance and smoothness give, in the polar distance \(\alpha\) from this pole,
\[
 f_p(\alpha)/f_p(0)=1+\beta_p\alpha^2+\alpha^4R_p(\alpha),\qquad
 \beta_p-\frac{g_{t,p,2}}{g_t(p)}=O(\epsilon^3),
\]
where \(g_{t,p,2}\) is the coefficient of \(\alpha^2\) in \(g_t\). All remainders are uniformly bounded; the polar values stay separated from zero.

In addition to (2) of the appendix the actual sphere pressures satisfy
\[
 \chi_N(t):=\Im(g_{t,N,2}/g_t(N))<-9/10,\qquad
 \chi_S(t):=\Im(g_{t,S,2}/g_t(S))>2/5                               \tag{1}
\]
throughout \(I\). In the Legendre expansion of \(g_t\), the coefficient of \(\alpha^2\) at the pole is obtained by multiplying each polar term by \(-\ell(\ell+1)/4\). This is the Taylor formula for \(P_\ell(\pm\cos\alpha)\). The appended certify_polar_pressure_phase_curvature.py verifies (1) by rational interval arithmetic with the same spherical Hankel recurrence. For terms \(\ell\ge14\) the real-part lower bound \(10^{13}2^{\ell-14}\) for \(H_\ell\) from the appendix applies. The *upper bounds* on consecutive curvature terms then have ratio \((2\ell+3)(\ell+2)/(2(2\ell+1)\ell)\le (31/29)(16/14)/2<2/3\). This yields the stated all-mode enclosure, also sufficient for the undifferentiated sums.

Let \(K(\alpha)\) be the azimuthal average on the polar ring of radius \(\alpha\) of the interior outgoing-in-radius conormal Poisson kernel evaluated at the equatorial point on the unit sphere. Here “outgoing-in-radius” denotes solely the outward unit normal of the bounded ball in this real kernel. Reflection makes \(K(\alpha)\) the same at the two poles. It is real and smooth there, \(K(0)<0\). Define
\[
 A_p=\int_{O_p}K(\alpha)w_p\,dS,\qquad
 \mu_p[T]= A_p^{-1}\int_{O_p} K(\alpha)T(\alpha)w_p\,dS .
\]
The leading disk limit gives \(|A_p|\asymp\epsilon^3\), uniformly, since both weights and polar pressures stay bounded away from zero. The screen conormal at the equator is \(A_N+A_S\), so the exact actual zero and the thickness choice give \(A_N+A_S=o(\epsilon^9)\).

For real smooth even \(T(\alpha)=T_0+T_2\alpha^2+O(\alpha^4)\) in a compact smooth family the means satisfy
\[
 \Re\mu_p[T]=T_0+O(h^2),\qquad
 \Im\mu_p[T]= h^4 c_0\,\chi_p(t) T_2 +o(h^4),                       \tag{2}
\]
uniformly also on convergent parameter sequences. We give the calculation to keep the complex phase and the smoothing terms separate. Put
\[
 M_{mn}=\langle |y|^{2m},S_*|y|^{2n}\rangle_{B_1},\quad m,n=0,1,
 \qquad S_*=(2|D_y|)^{-1}_{B_1},
 \qquad c_0=\frac{M_{11}M_{00}-M_{10}^2}{M_{00}^2}>0 .
\]
Here \(S_*\) is the positive real inverse tested in the zero-extension trace space of the unit disk. Strict positivity of its Gram determinant follows because \(1\) and \(|y|^2\) are linearly independent as functionals on that space. The one-disk blow-up proof in the appendix gives
\[
 h^{-3-2m-2n}\int\alpha^{2m}S_h(\alpha^{2n})\,dS\longrightarrow M_{mn}.
\]
Indeed the geodesic coordinate rescaling sends \(\alpha/h\) exactly to \(|y|\) on the unit disk, and its weak limit with polynomial right-hand side is the same coercive disk operator. The estimates are uniform under \(t\) in \(I\).

Remove the scalar \(f_p(0)\) from both numerator and denominator. Set \(D_0=\int K S_h1,\ D_1=\int K S_h(\alpha^2)\), \(N_0=\int K(T-T_0)S_h1,\ N_1=\int K(T-T_0)S_h(\alpha^2)\). These numbers are real; \(D_0\asymp h^3\) in absolute value, \(D_1,N_0=O(h^5)\) and \(N_1=O(h^7)\). In \(\mu_p[T]-T_0\) the numerator is \(N_0+\beta_p N_1+O(h^9)\) and the denominator is \(D_0+\beta_p D_1+O(h^7)\). The remainders use the above \(L^\infty\)-to-\(L^1\) bound. Its imaginary part equals
\[
       \Im\beta_p\,\big(N_1/D_0-N_0D_1/D_0^2\big)+O(h^6).
\]
The disk limits, \(K(\alpha)=K(0)+O(\alpha^2)\) and the coefficient \(T_2\) now give (2). In particular no rate of convergence of the real disk inverse beyond its leading limit is being used.

### The secondary real surface and its complementary phase

Use the northern and southern interior Poisson kernels of the unit ball, and write
\[
 T_p(x,\alpha)=
   \frac{\operatorname{avg}_\varphi P_t(x,\omega_p(\alpha,\varphi))}
        {(1-r)K(\alpha)},\qquad x=(r,\vartheta)
\]
in axisymmetric meridian variables near the equator \(1/2\le r\le1\). Division by \(1-r\) extends smoothly up to the boundary in this band, since the poles are far from the band and the Poisson kernel has zero trace there. The same is true of meridional derivatives. All quantities in this test are real. If \(\mathcal V_j\) denotes the **actual** interior physical field pulled back as above and divided by \((1-r)A_N\), then
\[
 \mathcal V_j(x)=\mu_N[T_N(x,\cdot)]-\mu_S[T_S(x,\cdot)]+o(\epsilon_j^4)
\]
uniformly in the band, also with one meridian derivative. Indeed one uses the exact interior Poisson representation of the screen solution and \(A_S/A_N=-1+o(\epsilon_j^6)\). The thickness errors after division by \(A_N\) are \(o(\epsilon_j^6)\).

Its real part is uniformly \(O(\epsilon_j^2)\)-close in \(C^1\) there to
\[
 B_t(x)=\frac{P_t(x,N)-P_t(x,S)}{(1-r)K(0)} .
\]
This function vanishes at the equator and its meridional derivative there is bounded away from zero on \(1/2\le r\le1\), uniformly for \(t\in I\). For \(r<1\) this follows by the boundary point lemma on the flat plane for the positive northern half-ball kernel; at \(r=1\) it follows from the mixed derivative in the appendix. Thus the real zero of \(\mathcal V_j\) near the equator is a unique graph \(\vartheta_j(r)=\pi/2+O(\epsilon_j^2)\) through the equatorial wall point for \(1/2\le r\le1\). The graph is real analytic, including near the spherical face by the local analytic Dirichlet continuation. Its underlying real quadrature depends on the harmless constant phase of \(A_N\).

Suppose infinitely many of the chosen smooth bodies had a second coincident germ for two independent real phases. Both quadratures would vanish there, hence so would the complex total. The germ would lie on the above unique secondary real graph; in the full rotation-symmetric local chart it is that graph. By real analyticity the imaginary part of \(\mathcal V_j(r,\vartheta_j(r))\) would then vanish on the entire radial interval, including its interior. Pass to a subsequence \(t_j\to t_*,\lambda_j\to\lambda_*\). Apply (2), use reflection symmetry \(T_{N,2}(r,\pi/2)=T_{S,2}(r,\pi/2)\) for the coefficients in \(\alpha\), and use \(\vartheta_j(r)\to\pi/2\). Dividing the complementary phase by \(\epsilon_j^4\) gives on each \(1/2<r<1\)
\[
 0=c_0\big(\chi_N(t_*)-\lambda_*^{4/3}\chi_S(t_*)\big)
                         T_{N,2}(r,\pi/2;t_*).                        \tag{3}
\]
The coefficient before \(T_{N,2}\) is nonzero by (1).

This last test cannot vanish identically on the radial interval. The angular second coefficient of the circle average of a smooth sphere function about its pole is one fourth of its spherical Laplacian there, by the geodesic Taylor expansion and circle averaging. Hence identical vanishing of \(T_{N,2}\) gives, by real analyticity on the open equatorial radius, for every \(0<r<1\),
\[
  (\Delta_{p,S^2} P_{t_*})(r,\pi/2;N)
              = c\,P_{t_*}(r,\pi/2;N),\qquad c=4K_2/K(0),
\]
where \(K_2\) is the second coefficient of \(K\). At the center \(P_{t_*}(0,p)\) is independent of \(p\) and positive, so \(c=0\). In the spherical harmonic expansion of this ball Poisson kernel, its degree-two term on this radius is \(5j_2(t_*r)P_2(0)/(4\pi j_2(t_*))\). All denominators are nonzero by the subcritical Dirichlet gap. Taking \(\Delta_{p,S^2}\) kills the constant term, the odd degrees are zero on the equatorial radius, and the degree-two term contributes a nonzero coefficient of \(r^2\) since \(P_2(0)=-1/2\). Terms of higher even degrees vanish to order at least four at the center. This contradicts (3).

It follows that all sufficiently late true bodies in this construction have distinct secondary germs for any two independent phases admitting them. Moreover the normalized complex quotient by its radial wall factor has a nondegenerate real zero graph near the critical circle. The analytic imaginary part restricted to that graph is an axisymmetric function of the single radial variable, vanishes at the wall, and is nonidentically zero by the same argument. Its zeros are isolated; in a sufficiently small two-sided neighborhood the only zero of that quotient on the real graph is the circle itself. Multiplication back by \(1-r\) gives precisely the physical wall as complex zero set in this neighborhood, including the analytic continuation through it. Scaling to the preassigned \(k,d\) and the unrestricted uniqueness follow from the appendix.



# Appendix A. Exact curvature certificate with its interval dependency in Appendix B

```python
"""Exact signs of the angular phase curvatures of the two true polar pressures."""
from fractions import Fraction as F
from certify_opposite_polar_pressures import (
    add, neg, inv, mul, point, cadd, cneg, cscale, cmul, recip,
)

def phase_curvatures(t):
    zero, one = point(0), point(1)
    prev, cur = (one, zero), (inv(t), point(-1))
    powers = (one, zero)
    g = [(zero,zero),(zero,zero)]
    curvature = [(zero,zero),(zero,zero)]
    for ell in range(14):
        term = cscale(point(2*ell+1),cmul(powers,recip(prev)))
        for p,sign in enumerate((1, (-1)**ell)):
            signed = term if sign == 1 else cneg(term)
            g[p] = cadd(g[p],signed)
            curvature[p] = cadd(curvature[p],cscale(point(-F(ell*(ell+1),4)),signed))
        powers = (neg(powers[1]),powers[0])
        nxt = cadd(cscale(mul(point(2*ell+3),inv(t)),cur),cneg(prev))
        prev,cur = cur,nxt
    assert prev[0][0] > 10**13 and cur[0][0] > 2*prev[0][1]
    # From ell=14 onward 1/|H_ell| <= 1/(10^13*2^(ell-14)).
    # The ratio of successive cubic numerator factors is <= (17/14)^3 < 2.
    # The sharper elementary ratio bound below gives a rational geometric sum.
    a = F(29*14*15,4)
    ratio = F(31,29)*F(16,14)/2
    assert ratio < F(2,3)
    tail = 3*a/F(10**13)
    err=(-tail,tail)
    result=[]
    for h,b in zip(g,curvature):
        h=cadd(h,(err,err))
        b=cadd(b,(err,err))
        result.append(cmul(b,recip(h))[1])
    return result

if __name__ == "__main__":
    for j in range(720,780):
        n,s=phase_curvatures((F(j,1000),F(j+1,1000)))
        assert n[1] < -F(9,10) and s[0] > F(2,5)
    print("On [18/25,39/50], Im(g_N,2/g_N)<-9/10 and Im(g_S,2/g_S)>2/5.")


```

# Appendix B. Complete physical critical-circle construction, first certificate and disk proof

# A complete circle of critical wall points on a uniquely determined single-plane obstacle

## Statement

For every preassigned \(k>0,\ d\in S^2\) there is a genuine smooth bounded three-dimensional sound-soft material \(B\) of revolution about \(d\), diffeomorphic to a solid torus, with connected smooth one-sided full wall and connected own exterior. Its true total \(U_B=e^{ikd\cdot x}+s_B\) has vanishing normal derivative along an entire circle on an open spherical portion of its wall. At every point of that circle the meridional derivative of this complex conormal is nonzero. In particular the total and its whole gradient vanish all around the circle, with a nonzero mixed normal-meridional second derivative. Whenever the real quadrature of the nonzero meridional conormal derivative is nonzero, the corresponding real quadrature of the total has a second analytic nodal surface germ crossing the spherical wall orthogonally along the complete circle. The behavior of a phase for which this derivative vanishes is not specified. Agreement of these second germs for independent phases is not assumed.

At this same frequency and direction the full complex FF4 of \(B\) uniquely determines it against **all** original smooth CB competitors of any size or topology, allowing bounded components of the joint fluid. One can arrange \(B\subset B_{(4/5)/k}(0)\) and
\[
                 \sup_{k|x|\ge2}|s_B(x)|<1.                           \tag{1}
\]
Thus the wall condition at a full circle that an exposed transverse crossing would require can occur for the actual prescribed plane on a single-realizer obstacle.

## Proof

We first keep the comparison sphere of radius one and vary the dimensionless wave number \(t\) in \(I=[18/25,39/50]\). Rotate the axis to \(d\). Let \(N,S\) be its two poles and \(y\) a point of its equator, of polar angle \(\vartheta=\pi/2\). Let \(g_t\) be the outer radial derivative of the genuine solid ball total for the plane \(e^{itd\cdot x}\). We will use a shell with two polar windows and evaluate the field on its *inward* equatorial face.

### Relative phases of the two polar illuminations

On \(I\), \(g_t(S)\ne0\) and \(z(t)=g_t(N)/g_t(S)\) satisfies
\[
 -\tfrac12<\Re z(t)<-\tfrac3{10},\qquad
 \Im z(18/25)>\tfrac3{100},\quad \Im z(39/50)<-\tfrac4{100}.         \tag{2}
\]
Here is an exact certificate. The Wronskian \(j_\ell y_\ell'-j_\ell'y_\ell=1/t^2\) in the spherical expansion gives a common factor \(e^{-it}\) times the two absolutely convergent sums
\[
 S_\pm=\sum_{\ell=0}^\infty (2\ell+1)i^\ell(\pm1)^\ell/H_\ell,
 \quad H_0=1,\quad H_1=t^{-1}-i,\quad
 H_{\ell+1}=(2\ell+1)H_\ell/t-H_{\ell-1}.
\]
Indeed \(H_\ell=it e^{-it}h_\ell^{(1)}(t)\). The supplied exact rational interval calculation encloses the terms \(0\le\ell\le13\) on sixty intervals of length \(1/1000\), and separately at the two endpoints. On every interval it establishes \(\Re H_{14}>10^{13}\), \(\Re H_{15}>2\Re H_{14}\) uniformly (using the upper bound for the right side). Because \((2\ell+1)/t>3\) thereafter, the real parts at least double at every further step. The full truncation error in either sum is at most \((4\cdot14+6)/10^{13}\), by the geometric bound for the terms \(2\ell+1\). The complex reciprocals use a strictly positive interval lower bound for the squared modulus including for \(S_-\). All operations and the output inequalities (2) are reproduced in certify_opposite_polar_pressures.py, appended below. No floating-point zero or assumption of a simple crossing is used. The Wronskian and the spherical Hankel formulas are also recorded in [DLMF §§10.49–10.50](https://dlmf.nist.gov/10.50).

### Pressure inside the two windows

In the unit ball at \(t\in I\) the homogeneous Dirichlet eigenvalue gap is uniform, because the first eigenvalue is \(\pi^2\). Denote its Poisson kernel by \(P_t(x,p)\), so the free interior solution for smooth boundary data \(v\) is \(\int P_t(x,p)v(p)\,dS(p)\). Write \(K_t(y,p)=\partial_{\nu_y}P_t(y,p)\) off the boundary diagonal, with radial outward normal. Then
\[
  K_t(y,N)=K_t(y,S)\ne0,\qquad
  \partial_\vartheta K_t(y,N)=-\partial_\vartheta K_t(y,S)\ne0 .     \tag{3}
\]
The kernel is smooth off the diagonal and depends smoothly on \(t\). For completeness, \(P_t(x,N)>0\) in the ball, by the positive Dirichlet Green function below the first eigenvalue and the boundary point lemma at the boundary pole in its second variable. At a different boundary point its normal derivative is strictly negative by the same lemma. Reflection gives the first equality. In the northern half-ball \(H=P_t(\cdot,N)-P_t(\cdot,S)\) is strictly positive. Indeed its Green function is the Dirichlet ball Green function minus its reflected source; the positive Poisson kernel of the half-ball at \(N\) is its derivative in that source, giving just this difference. The reflection in the equatorial plane preserves the operator and the spherical face. Equivalently use positive approximations of the point datum in the northern half-ball. The plane and the spherical wall both have zero trace for \(H\) near their orthogonal intersection.

This axisymmetric field is analytic near the equator up to and through the sphere by analytic elliptic boundary regularity with zero Dirichlet data, away from both poles. In cylindrical meridian coordinates near \(y\) the equation is elliptic with Euclidean Laplacian principal part and smooth lower-order terms (the cylindrical radius is nonzero). The first nonzero homogeneous Taylor term is a nonzero harmonic polynomial in the two meridian variables, vanishes on the two perpendicular tangent rays, and is nonnegative inside their quadrant. It has degree exactly two: a nonconstant homogeneous harmonic polynomial vanishing on both rays is a multiple of \(r^m\sin(m\theta)\) for positive even \(m\) in suitable orthonormal axes, and every \(m\ge4\) changes sign in the quadrant. A constant term is excluded by zero trace. The linear or constant case also cannot vanish on two perpendicular directions without vanishing identically. Thus the mixed derivative normal to the two walls is nonzero, yielding the second assertion in (3) by reflection. Compactness of \(I\) makes the nonzero absolute lower bounds in (3) uniform.

Remove open geodesic disks of radii \(\epsilon,\ \epsilon\lambda^{1/3}\) about \(N,S\) from the unit sphere, with \(1/5\le\lambda\le7/10\). The remaining connected screen has connected fluid. For its physical total the Dirichlet trace \(w\) on the sphere is supported on the two openings, and the interior field is exactly the interior Poisson extension of \(w\). In the common radial normal the interface equation on the disks is
\[
     (N^{\rm int}_t-N^{\rm ext,+}_t)w=g_t .
\]
The restricted trace has zero extension in \(H^{1/2}\), and the equality is in the weak disk pairing. The two-window rescaling in the appended proof applies with the empty interior core and no eigenmode. In this case the interior Poisson map is the ordinary resolvent of the ball with no pole; the proof of the disk inverse is entirely on the outer wall and needs no core. Its principal symbol is \(2|\xi|\). In particular for every smooth test \(v\)
\[
 \epsilon^{-3}\int v w\,dS \longrightarrow
      c_*\big(v(N)g_t(N)+\lambda v(S)g_t(S)\big),\qquad c_*>0,       \tag{4}
\]
with \(\|w\|_{H^{1/2}}=O(\epsilon^{3/2})\), \(\|w\|_{L^1}=O(\epsilon^3)\). All these statements hold uniformly on \(I\) and the indicated compact \(\lambda\) interval and for tests in compact smooth families. Indeed along convergent parameter sequences the lower-order operators and elliptic bounds remain bounded, the two disk radii divided by \(\epsilon\) stay uniformly positive, and the rescaled equations on their individual unit disks have the same unique limits from the appended proof. The input functions \(g_t\) converge smoothly. The compact-parameter conclusion follows by the subsequence criterion.

Let \(q_\epsilon\) be the outward radial derivative of the interior field on an equatorial arc of the unit sphere. Apply (4) to \(K_t(y,\cdot)\) and its meridional derivative, multiplying by a cutoff equal to one on both polar caps and supported away from the equatorial arc. The exact Poisson expression for \(q_\epsilon\) uses precisely those tests. Write \(K=K_t(y,N),\ K'=\partial_\vartheta K_t(y,N)\). At the equator one obtains the uniform limits
\[
 \epsilon^{-3}q_\epsilon=c_*K\,(g_t(N)+\lambda g_t(S))+o(1),\qquad
 \epsilon^{-3}\partial_\vartheta q_\epsilon
       =c_*K'\,(g_t(N)-\lambda g_t(S))+o(1).                         \tag{5}
\]
In the exterior, the trace \(w\to0\) gives convergence to the true solid-ball total in every local free exterior smooth norm, uniformly in these parameters.

### Finite smooth materials and an exact complete critical circle

At each fixed \(\epsilon\), thicken the connected annular screen into a shell of width tending to zero, symmetric about the axis and rounded at its two rims. For instance use parallel concentric faces at \(1-\delta,1+\delta\) outside small collars of the rims and round in the meridian plane inside \(O(\delta)\) of each edge, with a smooth fixed rounding profile and monotone smooth transitions. The equatorial faces remain exactly spherical and both polar openings remain open. The solid is diffeomorphic to a solid torus: it is a rounded thickening of an annulus. It has one complete connected smooth wall, one connected material and a connected own exterior. Smooth rim transport gives continuous dependence on \(\lambda\) over the chosen compact interval. Take \(\delta\) small enough that \(t(1+\delta)<4/5\) uniformly.

For \(\delta\to0\) at fixed \(\epsilon\), the corresponding hard spaces converge in the Mosco sense to the closed screen space. One can include the screen mid-surface away from vanishing rim collars throughout the construction. Weakly bounded hard tests have zero trace on each compact interior subpatch of this surface; the two smooth rims are Newtonian polar by logarithmic tube cutoffs. Density of smooth tests missing the compact screen gives strong recovery by geometric confinement. Along any convergent sequence of \(\lambda\)'s, smooth diffeomorphisms between the nearby rims fix the equator and reduce to the same argument. On an enclosing sphere the outgoing Dirichlet-to-Neumann formulation has a Gårding bound with compact error, and its limiting homogeneous equation has only zero solution by connectedness, Rellich and continuation. Normalization and the recovery tests therefore bound all physical solutions at this fixed \(\epsilon\), and identify their weak \(H^1\) and strong \(L^2\) limits with the screen solution. Testing against the total minus a strong recovery sequence gives strong local \(H^1\) convergence. This argument also works as \(t,\lambda\) tend to any limiting point of the parameter rectangle. Interior elliptic boundary estimates upgrade convergence on the inward equatorial face, parametrized by its polar angle, to smooth convergence of radial derivatives and their meridian derivatives: flatten the concentric faces by smooth maps tending to identity in a fixed equatorial chart, use zero Dirichlet data there, the uniform local \(H^1\) bounds and successively smaller charts. Consequently these convergences are uniform on the compact parameter rectangle. The common free outer collar similarly gives smooth convergence there.

Let \(q_{\epsilon,\delta}\) be radial pressure on the true inner face. The outward material normal on this face has the opposite sign, which leaves its zero and first tangential nonvanishing unchanged. Normalize \(q_{\epsilon,\delta}\) by the nowhere-zero complex number \(\epsilon^3 c_* K g_t(S)\). By first taking small \(\epsilon\), and then small positive \(\delta\) at fixed \(\epsilon\), the resulting continuous map on the rectangle is uniformly as close as desired to \(z(t)+\lambda\). By (2), the real part has opposite strict signs on \(\lambda=1/5\) and \(\lambda=7/10\), and the imaginary part has opposite strict signs on the two \(t\)-ends. The intermediate value theorem in two dimensions (Poincaré–Miranda, equivalently degree on this rectangle) gives a zero of the **actual** complex pressure. The derivative in (5) remains nonzero there: at a root, \(z(t)+\lambda=o(1)\) while \(\lambda\ge1/5\), so \(z(t)-\lambda\) stays away from zero. Use the uniform lower bounds for \(K'\) and \(g_t(S)\) and the stated convergence also for \(\partial_\vartheta q_{\epsilon,\delta}\). These statements hold at every such zero for sufficiently small widths in this order. Rotational symmetry of the body and of the true plane makes the whole equatorial circle on the same true inward face a critical circle.

On its open spherical face the actual total admits an analytic local continuation through the wall. Divide it by \(r-(1-\delta)\); its quotient is analytic and has boundary value \(q_{\epsilon,\delta}\). At a pressure zero, the radial derivative of the quotient is zero because \(\partial_r^2 U_B=-2\partial_r U_B/r\) on the zero spherical face. Its meridional derivative is nonzero by (5). For a real quadrature with nonzero meridional derivative the implicit function theorem gives its unique second surface germ, of revolution about the axis, with normal tangent to the spherical face there. The two surfaces meet orthogonally. Compactness and rotation give the germ along the full circle.

### Global uniqueness against unrestricted original competitors

We give explicit control of the scattering away from the small reference ball. Temporarily measure distances in units \(1/k\) so that the reference radius is \(t\le4/5\), the comparison wave number is one, and \(r\) below is dimensionless. For the sound-soft ball the absolute scattered amplitude at \(r\ge2\) is bounded above by
\[
 \sum_{\ell\ge0}(2\ell+1)\frac{|j_\ell(t)|}{|h_\ell^{(1)}(t)|}
                          |h_\ell^{(1)}(r)|.
\]
Here \(|P_\ell|\le1\) on the real sphere. For \(\ell\ge1\), the same recurrence as above and \(0<t<1\) give
\(\Re H_\ell\ge 2^{\ell-1}(\ell-1)!/t^\ell\): the real parts start increasing, and the next real part is at least \(2\ell/t\) times the current one for \(\ell\ge1\). Also \(|j_\ell(t)|\le t^\ell/(2\ell+1)!!\) by the alternating series. For \(r\ge2\) use the finite spherical Hankel polynomial with coefficients \(A_{\ell m}=(\ell+m)!/(2^m m!(\ell-m)!)\) and \(|e^{ir}|=1\). Since \(A_{\ell,\ell-j}/A_{\ell,\ell}\le1/j!\), bounding each inverse power at \(r=2\) gives
\[
 |h_\ell^{(1)}(r)|\le (2\ell-1)!!\, e^2 /2^{\ell+1}.
\]
The monopole contributes at most \(t/2\). For degree one use \(|h_1^{(1)}(r)|\le1/2+1/4\) and \(1/|h_1^{(1)}(t)|\le t^2\), obtaining at most \(3t^3/4\). The sum at degrees \(\ell\ge2\) is bounded above by \(e^2 t^3(\exp(t^2/4)-1)/4\) by the preceding factorial bounds. Since \(e^2<8\) and \(\exp(4/25)-1<1/5\), the total is at most \(618/625<1\).

The exterior fields of the two-window screens and the thin smooth bodies tend to the respective ball fields on a common free sphere, for instance radius \(3/2\) in the earlier unit-radius coordinates, with both Cauchy traces. This follows in the first limit from the exterior Poisson map of the small trace, and in the second from the uniform strong convergence and exterior elliptic estimates. The outgoing Green representation from that sphere gives uniform convergence of scattered differences on the **entire** region \(t|x|\ge2\) in the unit-radius coordinates, since the kernel and its first derivatives there are uniformly bounded for \(t\in I\), at a fixed separation from the integration sphere. Take the parameters sufficiently small, uniformly before the exact zero is selected, to retain the strict inequality (1).

Return to the original prescribed \(k\) by multiplying all unit-radius coordinates of the chosen true body by \(t/k\). The coefficient-one incident field and the Dirichlet, radiation, critical-circle and nonzero derivative properties transform exactly. For any original competitor \(A\) with the same complete FF4, both totals equal on the unbounded common fluid by Rellich. If \(A\) had a farthest point of radius at least \(2/k\), approach that wall point along its outward radial ray from infinity. The ray is free of both bodies and the true \(B\)-field cannot vanish at its endpoint by (1), whereas the true \(A\)-total has zero wall trace. Thus both candidates lie in the ball of radius \(2/k\). Distinct original bodies in such a housing would have a nonempty bounded component of either own exterior minus the closure of the unbounded common exterior; to see existence, take an interior point of one material lying in the other's fluid, interchanging labels if needed. Smooth one-sided distinct solids have such an open difference. This chamber lies in the housing. The corresponding matched total restricts to a nontrivial Dirichlet \(k^2\)-eigenfunction there. Indeed its traces vanish on its own wall and on the exposed common exterior boundary of the other wall, by equality on the unbounded common fluid. Truncation of each real quadrature away from zero gives compactly supported \(H^1\) approximants on the chamber, proving the zero-trace assertion at arbitrary seams. At least one quadrature is nonzero there by continuation in the connected own exterior and the incident wave at infinity. Zero extension to the housing contradicts its first Dirichlet eigenvalue \((\pi k/2)^2>k^2\). This argument uses no prior restriction on the location of a competitor or on hidden joint fluid.



# Appendix A. Executable rational interval certificate

```python
"""Rational interval enclosure of the two true polar pressures of a sound-soft ball."""
from fractions import Fraction as F

def point(x):
    x = F(x)
    return (x, x)

def add(x, y):
    return x[0] + y[0], x[1] + y[1]

def neg(x):
    return -x[1], -x[0]

def mul(x, y):
    values = [a*b for a in x for b in y]
    return min(values), max(values)

def inv(x):
    assert x[0] > 0 or x[1] < 0
    return 1/x[1], 1/x[0]

def sq(x):
    return (F(0) if x[0] <= 0 <= x[1] else min(a*a for a in x),
            max(a*a for a in x))

def cadd(z, w):
    return add(z[0], w[0]), add(z[1], w[1])

def cneg(z):
    return neg(z[0]), neg(z[1])

def cscale(x, z):
    return mul(x, z[0]), mul(x, z[1])

def recip(z):
    return cscale(inv(add(sq(z[0]), sq(z[1]))), (z[0], neg(z[1])))

def cmul(z, w):
    return (add(mul(z[0], w[0]), neg(mul(z[1], w[1]))),
            add(mul(z[0], w[1]), mul(z[1], w[0])))

def polar_ratio(t):
    # H_l = i*t*exp(-it)*h_l^(1)(t), and R*g has common factor exp(-it).
    zero, one = point(0), point(1)
    prev, cur = (one, zero), (inv(t), point(-1))
    north = south = (zero, zero)
    power = (one, zero)
    nmax = 13
    for ell in range(nmax+1):
        hl = prev
        term = cscale(point(2*ell+1), cmul(power, recip(hl)))
        north = cadd(north, term)
        south = cadd(south, term if ell%2 == 0 else cneg(term))
        power = (neg(power[1]), power[0])
        nxt = cadd(cscale(mul(point(2*ell+3),inv(t)),cur), cneg(prev))
        prev, cur = cur, nxt
    # Re H_{nmax+1} positive; the recurrence gives at least doubling thereafter.
    assert prev[0][0] > 10**13 and cur[0][0] > 2*prev[0][1]
    tail = F(4*(nmax+1)+6,10**13)
    err = (-tail,tail)
    north, south = cadd(north,(err,err)), cadd(south,(err,err))
    return cmul(north,recip(south))

def certify():
    # Grid includes both endpoints. Bounds use only exact rational arithmetic.
    left, right = 720, 780
    for j in range(left,right):
        ratio = polar_ratio((F(j,1000),F(j+1,1000)))
        assert -F(1,2)<ratio[0][0]<=ratio[0][1]<-F(3,10)
    lo = polar_ratio(point(F(left,1000)))[1]
    hi = polar_ratio(point(F(right,1000)))[1]
    assert lo[0] > F(3,100) and hi[1] < -F(4,100)
    print("Re(g_N/g_S) in (-1/2,-3/10) throughout [18/25,39/50].")
    print("Im(g_N/g_S) > 3/100 at 18/25 and < -4/100 at 39/50.")

if __name__ == "__main__":
    certify()


```

# Appendix B. Full proof of the disk limit

# Small openings at the actual shell frequency and the single-plane test for two nested solids

## Statement

Fix the original \(k>0\), \(d\in S^2\) and the unit incident plane \(p_d=e^{ikd\cdot x}\). Let \(C\Subset D\) be any two original bounded smooth sound-soft materials with connected material, complete smooth one-sided wall and own exterior, of arbitrary topology. Use FF4, with scattered field \(e^{ikr}F(\theta)/(4\pi r)+O(r^{-2})\). Write \(\Gamma=\partial D,\ \Omega=D\setminus\bar C\), and use the normal \(\nu\) from \(D\) into its exterior on \(\Gamma\). Fix a real \(L^2(\Omega)\)-orthonormal basis \(\phi_1,\ldots,\phi_m\) of the Dirichlet eigenspace at \(k^2\), allowing \(m=0\). Put \(q_l=\partial_\nu\phi_l\) on \(\Gamma\), and let \(g_e=\partial_\nu U_D(k,e)\) be the true Dirichlet conormal of \(D\) for the plane in direction \(e\).

Fix distinct \(x_i\in\Gamma\) and positive radii \(r_i\), \(1\le i\le J\), \(J\ge1\). Let \(Q_{il}=q_l(x_i)\), \(W=\operatorname{diag}(r_i^3)\), \(G_e=(g_e(x_i))_{i=1}^J\), and assume \(\operatorname{rank}Q=m\). Denote by \(P_Q\) orthogonal projection in the Hermitian inner product with weight \(W\) onto the complex range of \(Q\); for \(m=0\) set \(P_Q=0\). Excise the relatively open geodesic disks of radii \(\epsilon r_i\) centered at these points from the closed surface \(\Gamma\) and call their union \(O_\epsilon\). Take the hard compact set \(K_\epsilon=\bar C\cup(\Gamma\setminus O_\epsilon)\). For small \(\epsilon>0\) its fluid is connected. There is a universal constant \(c_*>0\), defined below independently of \(k\) and the shapes, such that
\[
 \epsilon^{-3}\big(F_{K_\epsilon}(k,d;\theta)-F_D(k,d;\theta)\big)
 \ \longrightarrow\ 
 c_* \sum_{i=1}^J r_i^3 g_{-\theta}(x_i)
       \big((I-P_Q)G_d\big)_i .                                      \tag{1}
\]
The convergence is uniform in \(d\) in each fixed \(C^a\) observation norm. The inner physical total on compact subsets of \(\Omega\) converges to the shell eigenfunction whose coefficients solve the weighted least-squares fit of \(G_d\) by \(Q\), including zero when \(m=0\). No frequency detuning is made, also at multiple resonances.

The right side of (1) is zero on any positive-area observation aperture exactly when \(G_d\in\operatorname{ran}Q\). The original comparison has the following equivalent condition at its one prescribed plane:
\[
 F_C(k,d)=F_D(k,d)
 \quad\Longleftrightarrow\quad
 \|F_{K_\epsilon}(k,d)-F_D(k,d)\|_{L^2(P)}=o(\epsilon^3)
 \text{ for every full-rank array of at most }m+1\text{ openings}       \tag{2}
\]
for any fixed measurable \(P\subset S^2\) of positive area. If the two original columns agree the auxiliary columns coincide exactly for every nonempty opening array, without a rank requirement. When they differ, \(m\) points can first be chosen independently of the incidence to identify all the shell modes, and one additional point witnesses a nonzero coefficient in (1). At \(m=0\) only the additional point is needed. When \(m>0\) and \(J=m\) with full rank, the leading discrepancy vanishes for **every** \(d\), even without any original match.

For each fixed array there also exist genuine connected, positive-volume, smooth original solids \(B_\epsilon\), with connected complete wall and own exterior, whose normalized column differences have exactly the limit (1). They may be chosen independently of \(d\) with \(\sup_d\|F_{B_\epsilon}(k,d)-F_{K_\epsilon}(k,d)\|_{L^2(S^2)}\le\epsilon^4\). Consequently (2) has the identical asymptotic test with these smooth families for its respective arrays. A supercubic small error for an insufficient set of openings is compatible with distinct original columns.

## Proof

The shell is connected. Each component can be reached from the connected inner collar of \(\Gamma\) by following paths in the own exterior of \(C\) to their first approach to the outer boundary. A nonempty opening then joins the shell and the exterior of \(D\). Hard scattering for the compact material and the remaining two-sided smooth screen is understood in the variational zero-trace space. The free-sphere outgoing formulation is Fredholm by a Gårding inequality and compact embedding. A homogeneous solution is zero in the connected fluid by Rellich and continuation, hence zero as an energy field. Equivalently the interface construction below gives the unique physical solution.

We recall the interface operators. Use \(N^+\) for the exterior outgoing Dirichlet-to-Neumann map on \(\Gamma\), in the stated material normal. In the shell use zero data on \(\partial C\). At \(k^2\), an outer trace \(w\) extends as a homogeneous interior solution precisely when \(\int_\Gamma q_l w=0\) for all \(l\). With these conditions choose its unique solution orthogonal in \(L^2\) to the eigenspace and denote its outer derivative by \(N^0 w\). Extend \(N^0\) to arbitrary traces by taking the constant term of the interior Dirichlet-to-Neumann map in the spectral parameter \(\lambda\) at \(k^2\). To see the compatibility and normalization, Green subtraction for the Dirichlet solution with trace \(w\) at \(\lambda\) gives \((\lambda-k^2)(u(\lambda),\phi_l)=\int_\Gamma wq_l\). Removing the finite-rank pole leaves the orthogonal solution on compatible data. Interior elliptic boundary factorization gives the principal symbol \(+|\xi|_\Gamma\) and the exterior map has symbol \(-|\xi|_\Gamma\). For the constant term this follows also by constructing the local elliptic Poisson parametrix holomorphically in \(\lambda\); its order-one symbol is independent of \(\lambda\). The global pole consists of smooth conormal products, and the correction to the parametrix is meromorphically smoothing. Only the outer component is under consideration, so the disjoint inner wall changes no local symbol. These are the usual smooth Helmholtz Dirichlet-to-Neumann properties; see Girouard, Karpukhin, Levitin and Polterovich, section 4, https://arxiv.org/abs/2102.06594. Set \(L=N^0-N^+\), a classical operator with scalar real positive principal symbol \(2|\xi|_\Gamma\) and smooth kernel off the diagonal.

Let \(X_\epsilon\subset H^{1/2}(\Gamma)\) be the traces zero off the openings in the zero-extension trace space, equivalently the closure of smooth tests compact in the union of the open disks. In smooth disk coordinates this is the usual zero-extension \(H^{1/2}\) space; the smooth boundary curves are polar for the ambient three-dimensional energy. The Fredholm shell compatibility uses these same interface traces. In the following the surface pairing is linear on the field and conjugate-linear on the test. The real Gårding lower bound for \(L\) is \(c\|w\|_{H^{1/2}}^2-C\|w\|_2^2\). Since \(\Gamma\) has dimension two, its \(H^{1/2}\) norm controls \(L^4\), whence \(\|w\|_2\le C\epsilon^{1/2}\|w\|_{H^{1/2}}\) on \(X_\epsilon\). The restricted form is coercive for small \(\epsilon\). Define \(S_\epsilon f\in X_\epsilon\) by
\[
 \langle L S_\epsilon f,v\rangle=\int_\Gamma f\bar v,\qquad v\in X_\epsilon.
\]
For a bounded \(f\), Hölder on a set of area \(O(\epsilon^2)\) gives
\[
 \|S_\epsilon f\|_{H^{1/2}}\le C\epsilon^{3/2}\|f\|_\infty,\qquad
 \|S_\epsilon f\|_{L^1}\le C\epsilon^3\|f\|_\infty.                  \tag{3}
\]

We give the local limit of this inverse. On the Euclidean unit disk \(B_1\subset\mathbb R^2\), let \(\psi\) be the real zero-extended \(H^{1/2}\) solution of \(2|D_y|\psi=1\) tested on \(B_1\). The homogeneous norm with Fourier multiplier \(|\xi|^{1/2}\) controls the full supported norm on this disk, so Lax–Milgram applies. Then \(c_*=\int_{B_1}\psi=\langle2|D_y|\psi,\psi\rangle>0\). For smooth functions \(f,t_1\) we have
\[
 \epsilon^{-3}\int_\Gamma t_1 S_\epsilon f
       \longrightarrow c_*\sum_i r_i^3 t_1(x_i)f(x_i).               \tag{4}
\]
To prove this, use geodesic normal coordinates based on an orthonormal frame at \(x_i\) and write \(\delta=\epsilon r_i\). Pull back \(w=S_\epsilon f\) from this disk by \(x=\exp_{x_i}(\delta y)\) and divide by \(\delta\); extend by zero on the rest of the tangent plane. Its \(H^{1/2}(\mathbb R^2)\) norm is uniformly bounded. Indeed a fixed cutoff first separates this component from the others, and its homogeneous squared norm rescales by \(\delta^{-3}\) from that of the unscaled component. Its scaled \(L^2\) norm is also controlled by this supported homogeneous norm. Test with \(\chi(\exp_{x_i}^{-1}(x)/\delta)\) for \(\chi\in C^\infty_c(B_1)\). On the same disk the surface adjoint acting on the test equals
\(\delta^{-1}(2|D_y|\chi)(y)+O_\chi(1)\) uniformly. In the local Fourier formula the order-one symbol differs from its value at the chart center by \(O(\delta)|\xi|\), and its order-zero remainder contributes \(O(1)\) because the Fourier transform of \(\chi\) is rapidly decreasing. The smooth kernel on each other disk gives \(O_\chi(\delta^2)\) there. Chart Jacobians converge uniformly to one. Using (3), dividing the weak equation by \(\delta^2\), and passing to a weak subsequence thus gives \(2|D_y|\tilde w=f(x_i)\) on \(B_1\). The weak limit stays in the closed zero-extension disk space, so it equals \(f(x_i)\psi\). This gives (4) by testing the resulting mass, with the bilinear product as displayed. The bounds (3) and the weak limit proof also give uniform convergence in (4) for \(f,t_1\) in fixed compact subsets of \(C(\Gamma)\), by approximation or finite nets. Smooth angular derivatives of \(g_{-\theta}\) range over compact sets of smooth functions.

Let \(w_\epsilon\) be the full interface trace. Its exterior solution is \(U_D+P^+w_\epsilon\), where \(P^+\) is the outgoing exterior Poisson operator. Its shell solution is the orthogonal Dirichlet extension of \(w_\epsilon\) plus \(\sum_l a_l^\epsilon\phi_l\). Matching the two conormals on the openings and imposing all compatibility conditions give exactly
\[
 w_\epsilon=S_\epsilon\big(g_d-\textstyle\sum_l a_l^\epsilon q_l\big),
 \qquad \int_\Gamma q_l w_\epsilon=0 .
\]
Conversely these equations give a global weak physical solution by Green's formula and the common trace. The matrix of the coefficient system has entries \(\int q_jS_\epsilon q_l\); after division by \(\epsilon^3\) it tends by (4) to \(c_*Q^TWQ\). The right side tends after the same division to \(c_*Q^T W G_d\). Full column rank gives uniform boundedness and convergence of \(a^\epsilon\) to the least-squares coefficients, uniformly in \(d\). Formula (3) gives \(w_\epsilon\to0\) in \(H^{1/2}\); the canonical interior solution operator on the compatible subspace is bounded into \(H^1(\Omega)\). This proves the assertion about the shell limit, with smooth convergence on inner compact sets by interior elliptic estimates.

For every exterior Dirichlet trace \(w\), the FF4 of \(P^+w\) is \(\int_\Gamma g_{-\theta}w\). This is the bilinear Green identity against the physical total for the opposite observation direction; the two outgoing waves have zero mutual flux, the incident test gives the FF4 with the displayed sign. Equation (4) now proves (1), including fixed observation derivatives. The functions \(\theta\mapsto g_{-\theta}(x_i)\) are complex-linearly independent on each positive-area aperture. Indeed an alleged relation continues by real analyticity to the whole sphere. It is the far field of the exterior Dirichlet Poisson solution with boundary distribution \(\sum_i c_i\delta_{x_i}\). The identity for this distribution follows by transposition or smooth approximation, since all angular kernels are smooth on the wall. On a smooth exterior the outgoing Dirichlet Poisson operator extends to distributional boundary data with that distributional Dirichlet trace (also by the elliptic combined layer system on Sobolev spaces of arbitrary order). If its far field is zero, Rellich on a free enclosing sphere and continuation throughout the exterior give the zero solution, whose distributional trace is zero. The point masses at distinct points are independent.

The \(q_l\) are linearly independent even on an arbitrary open patch. A linear combination with zero conormal there and zero Dirichlet trace has zero Cauchy data, and continuation in the connected shell forces the mode to vanish. Hence \(m\) evaluation rows can be chosen invertibly. On those anchors there is a unique interpolant \(q_h\) to \(g_d\) from the conormal eigenspace. Exact equality for \(C,D\) is equivalent to \(q_h=g_d\) on \(\Gamma\): the restriction of a matching \(C\)-total to the shell supplies the eigenfunction, and in the converse direction gluing \(h\) to \(U_D\) across their zero trace and matching conormal gives the true \(C\)-total. In the matching case this same \(C\)-total is the hard solution for every partially screened wall since its trace vanishes on all of \(\Gamma\); uniqueness uses connected fluid. In the mismatching case select another point where the complex residual is nonzero. Its row added to the anchors violates interpolation, hence has nonzero coefficient by (1) and the independence just proved. For \(m=0\), \(g_d\) cannot vanish on the whole wall since its total has a nonzero plane, so one row suffices. For \(J=m>0\) all data vectors lie in the column space. This proves (2).

For completeness the endpoints in this test can be approached with original smooth three-dimensional bodies. Fix \(\epsilon\) first. The compact smooth surface with nonempty boundary \(S=\Gamma\setminus O_\epsilon\) is connected. Join it to \(\bar C\) by a smooth embedded arc with interior in the shell and transverse endpoints, disjoint from the rims. It has zero Newtonian capacity. Take smooth arbitrarily thin regular neighborhoods of \(S\), a small enlargement of \(\bar C\), and a thin solid tube about the arc joining them. The sheet neighborhood is a rounded thickening of a two-sided connected surface with boundary; its single boundary consists of two copies joined around the nonempty rims. One connecting 1-handle joins its boundary to the single boundary of the enlarged \(C\). By rounding with arbitrarily small outward clearance these are smooth original solids containing \(K_\epsilon\) and lying in shrinking neighborhoods of \(K_\epsilon\) union the arc. The complete boundary and material are connected, hence the unbounded fluid is the whole exterior by separation of the compact embedded boundary. This construction keeps every opening nonempty for sufficiently small neighborhood widths at the fixed \(\epsilon\).

The hard spaces converge in Mosco sense on an enclosing ball to that of \(K_\epsilon\). Weak limits vanish on \(K_\epsilon\) by containment and closedness of its hard trace space. Strong recovery uses approximation by functions missing \(K_\epsilon\) and the polar arc, followed by a diagonal choice as the widths shrink. The free-sphere variational equation then gives convergence of the far fields uniformly for all incident directions at the fixed \(k\). Indeed a normalized unbounded subsequence would have a weak homogeneous limit in the hard space, zero by connected-fluid uniqueness; compact \(L^2\) and compact outer \(L^2\) trace convergence and the spherical radiation Gårding estimate contradict unit energy. For a bounded sequence, recovered tests identify the unique limit, and smooth convergence on a free outer collar gives the far fields. Compactness of \(S^2\) treats varying directions. For each fixed \(\epsilon\) choose the width small enough to meet the displayed \(\epsilon^4\) tolerance. This gives the claimed absolute asymptotic on genuine bodies, retaining the degree of accuracy asserted in (2).


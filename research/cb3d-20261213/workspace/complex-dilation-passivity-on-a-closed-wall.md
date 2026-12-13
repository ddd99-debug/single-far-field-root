# Forward scattering in the upper half-plane and continuation to a complex dilation of a closed wall

## Statement

Use the original sound-soft CB experiment, with connected bounded material, connected smooth complete wall, connected own fluid, arbitrary topology, coefficient-one plane and full complex FF4. For any two actual such obstacles \(A,D\), any fixed real \(k>0,\ d\in S^2\), and every \(\lambda\ne0\) with \(\pi/3\le\arg\lambda\le2\pi/3\), the forward amplitudes satisfy
\[
 \Im\{\lambda F_D(\lambda k,d;d)\}\le0,\qquad
 |F_A(k,d;d)-\lambda F_D(\lambda k,d;d)|
 \ \ge\ \frac{k}{16\pi^2}\int_{S^2}|F_A(k,\omega;d)|^2\,d\omega>0. \tag{1}
\]
In \(F_D(\lambda k)\) one solves an auxiliary direct problem at complex wave number, not an additional observation. An exact energy identity for the physical Dirichlet exterior at complex frequency gives (1).

Here is a consequence for a single original measurement. Fix \(0<B=|b|<a\), a center \(c\), and an integer \(m\ge3\). If even one open patch of the smooth boundary of \(A\), in coordinates centered at \(c\), belongs to
\[
                    r^m=a+b\cdot\omega,\qquad x=r\omega,\quad \omega\in S^2,\quad r>0, \tag{2}
\]
there exists \(b_A>0\) such that \(\operatorname{diam} C_F\ge b_A\) simultaneously for all original \(k,d\). The remaining wall is arbitrary. Every sufficiently small source ball centered at \(c\) is excluded directly by (1) and continuation of the characteristic roots to a complex multiple of the real wall. These algebraic surfaces satisfy both the Fischer weight and rational-square necessary tests from point-core-algebraic-wall-degree-five.md at \(c\); hence those two tests alone would permit them.

A more general local hypothesis for the exclusion of a source ball about \(0\) is the following. On the square-root cover \(r^2=z\cdot z,\ r\ne0\), suppose a connected smooth complex surface containing the positive lift of an open maximally totally real analytic patch of the physical wall of \(A\) also contains the lift \((\lambda x,\lambda |x|)\) of an open patch of a connected compact real-analytic wall \(\partial D\) of an original obstacle \(D\) containing a closed ball about \(0\) in its material. It suffices for these germs to be joined by a path along a parametrized complex surface, allowing an immersed or projected chart, on which the zero trace can be continued, with \(r\ne0\) throughout. Then no equivalent compact distribution can be supported sufficiently close to \(0\), for all \(k,d\). A real translation of all coordinates is permitted, normalizing the translated incident coefficient by its constant phase.

## Proof

**A positive imaginary part from the actual exterior problem.** Fix \(D,d\), set \(\zeta\) in the open upper half-plane and write \(p_\zeta=e^{i\zeta d\cdot x}\), \(s_\zeta\) for its decaying scattered wave, and \(v=e^{-i\zeta d\cdot x}s_\zeta\). The exterior Dirichlet resolvent is holomorphic there: \(\zeta^2\notin[0,\infty)\), and compactly cutting off a lifting of \(-p_\zeta\) reduces the boundary data to compact forcing for the self-adjoint nonnegative exterior Dirichlet Laplacian. The decaying outgoing kernel \(e^{i\zeta |x-y|}/(4\pi |x-y|)\) gives the exterior expansion with differentiable angular and radial remainders, using the complete physical conormal or a compact cutoff forcing. Thus \(F_D(\zeta,d;d)\) is holomorphic. Conjugating the direct problem gives \(F_D(-\bar\zeta,d;d)=\overline{F_D(\zeta,d;d)}\).

The gauge satisfies \(\Delta v+2i\zeta\,d\cdot\nabla v=0\) and \(v=-1\) on the boundary. With \(q_\zeta=\partial_\nu(p_\zeta+s_\zeta)\), for \(\nu\) out of the material, we have \(\partial_\nu v=e^{-i\zeta d\cdot x}q_\zeta\). The physical representation \(s_\zeta=-\Phi_\zeta*q_\zeta dS\) gives \(F_D(\zeta,d;d)=-\int_{\partial D}\partial_\nu v\). For \(R=|x|\) large, \(t=1-\widehat x\cdot d\in[0,2]\), \(\beta=\Im\zeta>0\), the expansion and one differentiation give
\[
 |v|\le C R^{-1}e^{-\beta Rt},\quad
 |\nabla v|\le CR^{-1}e^{-\beta Rt}(\sqrt{t}+R^{-1}),\quad
 |d\cdot\nabla v|\le CR^{-1}e^{-\beta Rt}(t+R^{-1}).
\]
The constants are for this \(\zeta\). Since the sphere measure on functions of \(t\) is \(2\pi\,dt\), \(|\nabla v|^2\) and \(|v\,d\cdot\nabla v|\) are integrable outside a ball. The surface integrals of \(|v|^2\) and of \(|v||\nabla v|\) on \(|x|=R\) tend to zero. Consequently \(I=\int_{G_D}\bar v\,d\cdot\nabla v\) is purely imaginary: its real part is the boundary integral of \(|v|^2d\cdot n/2\), zero at infinity and zero on the wall since \(|v|=1\) there and \(\int_{\partial D}\nu\,dS=0\). Multiplying the gauged equation by \(\bar v\), integrating by parts with the fluid normal and using the wall trace gives
\[
 F_D(\zeta,d;d)=-\int_{G_D}|\nabla v|^2+2i\zeta I,\qquad
 \Im \frac{F_D(\zeta,d;d)}{\zeta}
       =\frac{\Im\zeta}{|\zeta|^2}\int_{G_D}|\nabla v|^2>0.            \tag{3}
\]
The energy cannot be zero because \(G_D\) is connected and \(v\) equals \(-1\) on the wall and tends to zero at infinity. This also derives the passivity property used here without an assumption on the obstacle's high-frequency asymptotics. Norris, Acoustic integrated extinction, Proc. R. Soc. A (2015), discusses the forward passivity and causality formulation (https://arxiv.org/abs/1502.07366).

**The sector and its sign.** The holomorphic \(h(\zeta)=F_D(\zeta,d;d)/\zeta\) maps the upper half-plane into itself and \(h(-\bar\zeta)=-\overline{h(\zeta)}\). Apply Schwarz–Pick to the pair \(\zeta,-\bar\zeta\). The pseudohyperbolic distance of these two points is \(|\Re\zeta|/|\zeta|\); for the corresponding outputs it is \(|\Re h|/|h|\). It follows, also on the imaginary axis, that
\[
      |\arg h(\zeta)-\pi/2|\le|\arg\zeta-\pi/2| .
\]
For \(\theta=\arg\lambda\in[\pi/3,\pi/2]\), the argument \(2\theta+\arg h(\lambda k)\) lies in \([3\theta,\pi+\theta]\subset[\pi,2\pi]\). For \(\theta\in[\pi/2,2\pi/3]\) it lies in \([\pi+\theta,3\theta]\subset[\pi,2\pi]\). This is the argument of \(\lambda F_D(\lambda k,d;d)=k\lambda^2 h(\lambda k)\) modulo \(2\pi\). For real \(k>0\) the FF4 optical theorem is \(\Im F_A(k,d;d)=k\|F_A(k,\cdot;d)\|_2^2/(16\pi^2)\). This follows for example by the flux identity on a large sphere, equivalently the usual \(\Im f(d)=k\int|f|^2/(4\pi)\) for \(f=F/(4\pi)\). It is strictly positive by Rellich and the nonzero incident trace on the true wall. This proves (1), including the two endpoint angles.

**Transfer along the lifted wall.** Translate the trial center to zero. Join a fluid-side point of the chart to infinity in \(G_A\setminus\{0\}\), using connectedness and the fact that a point cannot disconnect an open three-dimensional region. The chart is away from zero by the assumption on its lift. For sources supported in a sufficiently small ball about zero, equality of the scattered far field implies by Rellich and continuation along this real connector that the field \(p+\Phi_k*\sigma\) vanishes on the initial wall patch. It vanishes as a holomorphic germ on its complex parameter surface by maximal total reality. Choose a compact path of the kind stated between the two germs. Since \(r^2=Q(z)\ne0\) on its image, for all sufficiently small \(|y|\) the same path has \(Q_y(z)=(z-y)\cdot(z-y)\ne0\), and its root can be transported jointly in \(y\), holomorphically locally in the target. At \(y=0\) the starting root is the specified positive lift and ends at the specified \(\lambda |x|\). The zero trace continues along that path. Clearance depends only on geometry, not on the experiment or source strength.

Choose \(\rho>0\) so that \(\bar B(0,\rho)\subset D\). On all real \(|x|\ge\rho\) the continued outgoing root near the dilated target has a canonical determination
\[
 R_y(x)=\lambda |x|\sqrt{1-\frac{2x\cdot y}{\lambda |x|^2}
                              +\frac{Q(y)}{\lambda^2|x|^2}},
\]
using the root near one for every sufficiently small \(|y|\). On the terminal chart it agrees with the transported root by continuity from \(y=0\) and the two distinct possible roots. For the compact distribution \(\sigma\) define on this real region
\[
 V(x)=e^{ik\lambda d\cdot x}+
         \left\langle\sigma(y),\frac{e^{ikR_y(x)}}{4\pi R_y(x)}\right\rangle .
\]
The finite order of any compact distribution permits local differentiation, including through each continuation step. Complex dilation of the Helmholtz operator gives \((\Delta_x+(\lambda k)^2)V=0\). The trace of \(V\) is zero on an open patch of \(\partial D\) and hence on its entire connected analytic wall. By \(R_y(x)=\lambda |x|-\widehat x\cdot y+O(1/|x|)\) uniformly with the required source derivatives, the second term is decaying outgoing at \(\lambda k\) and has FF4 equal to \(F_A(k,\widehat x;d)/\lambda\). Exterior uniqueness at the upper half-plane wave number makes \(V\) the physical complex-frequency total field for \(D\). This violates (1) in the forward direction. All clearances can be fixed before \(k,d\). This proves the general exclusion.

**The radial surfaces.** The complete positive graph (2) bounds a smooth analytic star-shaped body \(D\) containing a ball about zero. On the smooth connected complex quadric \(\omega\cdot\omega=1\), let \(g(\omega)=a+b\cdot\omega\). Its zero set is nonempty and has smooth simple points: after rotating \(b=B e_3\), it is \(\omega_3=-a/B\), \(\omega_1^2+\omega_2^2=1-a^2/B^2\ne0\). The complement is path connected since the removed complex divisor has real codimension two. At a real chart of (2), a loop to a small meridian about a simple zero and back changes the argument of \(g\) by \(2\pi\). Along the complex parameter surface \(r^m=g(\omega)\), \(r\ne0\), this continues the starting positive \(r\) to \(e^{2\pi i/m}r\). The map to the lifted physical target is \((z,r)=(r\omega,r)\). Repeating the loop reaches \(\lambda r\) for every \(m\)-th root of unity \(\lambda\), also on neighboring terminal germs. At least one such root has argument in \([\pi/3,2\pi/3]\): for \(m=3,4,5\) take \(2\pi/m\), and for \(m\ge6\) the interval \([m/6,m/3]\) contains an integer. The general exclusion applies to any actual \(A\) with this open wall patch, without assuming it equals \(D\).

For the all-center diameter claim the irreducible polynomial of the patch is, in coordinates centered at \(c\),
\[
 \begin{cases}
 Q(Q^{m/2}-a)^2-(b\cdot z)^2, &m\ \text{even},\\
 (Q^{(m+1)/2}-b\cdot z)^2-a^2 Q, &m\ \text{odd}.
 \end{cases}
\]
Both identities follow by substituting \(r^2=Q,\ z=r\omega\) and squaring. Irreducibility follows using independent variables \(q,s\) in place of \(Q,z_3\) after the same rotation: in the first case solve the quadratic in \(s\) with radicand \(q(q^{m/2}-a)^2/B^2\); in the second the completed square has radicand \(a^2q/B^2\). Each is nonsquare in \(\mathbb C(q)\), and the leading coefficient in \(s\) is constant. Passing to \(u=z_1+i z_2,v=z_1-i z_2\) gives \(Q=uv+s^2\); after inverting \(u\) the quotient is the preceding domain with an invertible free variable \(u\). The specialization \(u=0\) is not identically zero as a polynomial in \(s\), so there is no factor lost in localization. At a generic point of (2) the resulting hypersurface is regular (or use the exact local radial equation and avoid the meeting with the other square-root factor). The leading form is \(Q^{m+1}\) and there is no homogeneous term of degree \(2m+1\). At any other center translated by \(e\ne0\) that subleading piece becomes \(2(m+1)(e\cdot z)Q^m\), up to the sign of the translation. It has Fischer weight \(m+1\), excluded by the independently checked degree-unrestricted weight lemma in point-core-algebraic-wall-degree-five.md (native run 20261129T065427Z_02fdc08368b5). At the original center all displayed lower terms have Fischer weight \(<m+1\), using the harmonic decomposition of \((b\cdot z)^2\). The quadratic equations give rational square roots of \(Q\) there. Thus the complex-sector step supplies the exclusion at exactly the center left by these two algebraic tests.

Finally \(C_F\) is nonempty and lies in \(\operatorname{conv}\bar A\), and any neighborhood of \(C_F\) admits a compact smooth source with exactly its far field (Kusiak–Sylvester, The Scattering Support, Theorem 5, https://sites.math.washington.edu/~sylvest/papers/cscattsupp.pdf). Finitely many quarter-radius forbidden balls cover the physical convex hull and give a uniform positive lower diameter as in the weight lemma. No symmetry of the incident direction or of the rest of the material was used.

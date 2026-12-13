# A seventh-order test for scalar Schwarz phase reflection of an actual axial field

Let \(U\) be the true total field for one axial unit plane at \(k>0\) on an analytic sound-soft surface of revolution. On a regular analytic meridian arc at positive radius \(\rho\), write \(z_c=\rho+i z=\gamma(s)\) in oriented Euclidean arclength. Use the conformal complexification \(z_c=\gamma(s+it)\) to define its usual geometric Schwarz reflection \(t\mapsto-t\). Put \(P(s,t)=\sqrt{\rho}\,U(\gamma(s+it))\) for the real physical point with meridian complex coordinate \(\gamma(s+it)\). Both real sides are provided locally by analytic Dirichlet continuation. Define
\[
 W(\rho)=k^2+\frac{1}{4\rho^2},\qquad q=P_t(s,0),\quad
 T(s)=\operatorname{Im}(\bar q q'),\quad
 W_1(s)=\partial_n W-2\kappa W ,
\]
where \(n=i\gamma'\) is the chosen normal and \(\gamma''=\kappa n\). Then
\[
 \operatorname{Im}\!\left(\overline{-P(s,-t)}\,P(s,t)\right)
       =\frac{W_1'T-W_1T'}{90}\,t^7+O(t^9).                       \tag{1}
\]
In particular, even allowing an arbitrary real point-dependent scalar multiplier, the actual complex field cannot obey a point-to-point Schwarz reflection rule on an open arc unless \(W_1'T-W_1T'\equiv0\) on its connected analytic meridian. The factors \(\sqrt{\rho}\) are positive at both physical points, so the conclusion tests phase collinearity of \(U\) itself. The true axial conormal cannot have constant complex phase on an open arc: a real quadrature would then have zero Cauchy data on its rotated surface patch, vanish throughout the connected physical exterior, and contradict the axial plane at infinity. Thus \(T\) is not identically zero. If \(W_1\) is not identically zero, the analytic identity forces \(T=CW_1\) for a single nonzero real constant on the entire meridian. A single failure of this equality at wall data excludes scalar phase reflection.

Indeed the pulled-back equation is
\[
     P_{tt}+P_{ss}+\mathcal W(s,t)P=0,\qquad
     \mathcal W=|\gamma'(s+it)|^2 W(\operatorname{Re}\gamma(s+it)).
\]
On the real wall \(\mathcal W=W\) and \(\mathcal W_t=W_1\). Expand
\(P=tq+t^3 a+t^4 b+t^5 c+t^6 d+O(t^7)\). The missing second-order term is zero by the Dirichlet trace. Equating coefficients gives
\[
  a=-(q''+Wq)/6,\quad b=-W_1q/12,\quad
  d=\frac{W_1''q+2W_1'q'+3W_1q''+3WW_1q}{360}
       -\frac{\mathcal W_{ttt}(s,0)q}{180}.
\]
Writing \(P=O+E\) as its odd and even parts gives the left side of (1) as \(2\operatorname{Im}(\bar O E)\). The fifth-order term vanishes since \(b\) is a real multiple of \(q\). The seventh-order coefficient is \(2\operatorname{Im}(\bar q d+\bar a b)\), giving (1). Oddness of that imaginary part in \(t\) gives the stated remainder.

For a spherical-type real-analytic wall, each pole has an even local graph
\[
                       z=z_0+a\rho^2+b\rho^4+O(\rho^6).
\]
A point-to-point scalar phase reflection on any open part of the meridian requires
\[
                           b=a^3-a k^2                              \tag{2}
\]
at *each* pole. To see this, choose at that pole the orientation with \(\rho\) increasing and \(n=(-z',1)/(1+z'^2)^{1/2}\), so \(\kappa=z''/(1+z'^2)^{3/2}\). Orientation changes do not alter the zero condition. One has
\[
 W_1=-2k^2\kappa+\frac{-n_\rho-\rho\kappa}{2\rho^3}
       \longrightarrow 4(a^3-b-a k^2).
\]
On the other hand \(q=\pm\sqrt{\rho}\,\partial_\nu U\) and
\(T=\rho\,\operatorname{Im}(\overline{\partial_\nu U}
\,\partial_s\partial_\nu U)\) tends to zero by smooth physical boundary regularity. If \(W_1\) vanishes identically its limit already vanishes. Otherwise \(T=C W_1,\ C\ne0\), gives the same conclusion. In particular the actual field at every sphere fails this pointwise phase law at every \(k>0\). Its pole coefficients satisfy \(b=a^3\) with \(a\ne0\). Two nonflat poles of a general spherical-type surface each prescribe the numerical candidate \(k^2=a^2-b/a\); disagreement excludes the law at every frequency.

For an analytic toroidal meridian with \(W_1\) strictly one-signed, (1) would force the actual conormal to be zero-free and to have strictly monotone phase with nonzero winding around the meridian. Indeed \(T/|q|^2=\partial_s\arg q\) then has a strict sign. For a circular meridian of radius \(a\) centered at radial coordinate \(R>a\), inward \(n\) gives
\(W_1=-2k^2/a-R/(2a\rho^3)<0\). For sufficiently small positive frequencies its physical conormal has zero phase winding, hence no scalar reflection can hold. This follows by the standard small-frequency Dirichlet limit to the incident-one exterior capacitary total, whose outward derivative is strictly positive by Hopf and compactness. For example the outgoing single layer at \(k=0\) is invertible from \(H^{-1/2}\) to \(H^{1/2}\) on a smooth closed surface in three dimensions, continues invertibly for small \(k\), and smooth boundary regularity gives convergence of the conormals uniformly.

The geometry also shows why an involution acting as an equation symmetry cannot repair a two-wall construction. A local conformal or anticonformal map \(S\) and nonvanishing scalar \(a\) for which \(a(\psi\circ S)\) is a solution of \((\Delta+W)\psi=0\) for every local solution must have \(a\) constant and \(|S'|^2W\circ S=W\). This follows by independently prescribing the value and first derivatives of a local solution. Thus \(S\) is a local isometry of \(W(\rho)(d\rho^2+dz^2)\). Its Gaussian curvature is
\[
             \mathcal K(\rho)=-4\frac{1+3x^2}{(1+x^2)^3},
                           \qquad x=2k\rho .
\]
It is strictly increasing on \(\rho>0\), so every such local isometry preserves \(\rho\). The remaining coordinate is \(z\mapsto \pm z+\mathrm{constant}\). Among antiholomorphic involutions with a fixed curve these give reflection in a horizontal meridian line. Formula (1) is stronger than this equation-symmetry classification at an individual true solution.

Two analytic zero curves by themselves give a nonlocal Cauchy reflection problem. They do not imply the pointwise phase law tested in this note. The result excludes an attempted inference from analytic Dirichlet reflection to a geometric group orbit of the physical phase. The unrestricted two-wall scattering comparison remains open. [Savina, *On non-local reflection for elliptic equations of the second order in \(\mathbb R^2\)*](https://arxiv.org/abs/1009.1262).

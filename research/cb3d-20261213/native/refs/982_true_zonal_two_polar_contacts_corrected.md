# An axial interval test for an entire sound-soft wall and two forced polar contacts

## Statement

Use coordinates with the preassigned \(d=e_z\). Suppose the smooth compact outer sound-soft solid \(D\) is the radial graph
\[
          r=P(\cos\theta),\qquad P(t)>0\quad(-1\le t\le1),
\]
where \(P\) is a real polynomial of degree \(N\ge2\) with \(P(\cosh u)>0\) for all \(u\ge0\). Write
\[
              m_+(P)=\inf_{u\ge0}P(\cosh u)e^{-u}>0 .
\]
Let \(C\Subset D\) be any original smooth sound-soft solid with connected compact full wall, connected material and connected exterior. If any nonzero real quadrature of the prescribed physical outer total for \(p=e^{ikz}\) fits the complete Dirichlet shell at \(k^2\), then
\[
                  \sup\{z:(0,0,z)\in\bar C\}\ \ge\ m_+(P).                \tag{1}
\]
A fitted quadrature means its actual interior-pointing continuation from the exterior side is supplied by a real shell eigenfunction with the same material-out outer conormal and zero trace on both complete walls. Equivalently its physical exterior-side conormal belongs to the full shell Dirichlet conormal space. Neither analyticity nor a priori rotational symmetry is assumed for \(C\). The supremum for a missed axis is \(-\infty\). If \(P(-\cosh u)>0\) for all \(u\ge0\), the corresponding implication at the southern pole is
\[
                \inf\{z:(0,0,z)\in\bar C\}
                         \ \le\ -m_-(P),\qquad
                m_-(P)=\inf_{u\ge0}P(-\cosh u)e^{-u}.                    \tag{2}
\]
These tests apply at every \(k>0\). Failure of either required axial contact excludes equality of the true complete far fields of the two obstacles for the given plane. It makes the two-phase positive Robin Gram matrix positive definite for every sufficiently large finite diagnostic impedance.

Let \(P_0\) be any real polynomial positive on \([-1,1]\). Its smooth positive radial graph defines the outer body. For even \(N>\max(1,\deg P_0)\) put
\[
                   P_N(t)=P_0(t)+e^{-\sqrt N}T_N(t)
\]
with \(T_N\) the Chebyshev polynomial. For all sufficiently large \(N\) the resulting walls are smooth positive radial graphs and converge smoothly to the starting outer body. If the two principal curvatures of the initial wall are everywhere strictly positive in the convention that round spheres have positive curvatures, the two principal curvatures of all sufficiently late walls are also everywhere strictly positive. Both contact tests apply, and
\[
          P_N(1)-m_+(P_N)\longrightarrow0,\qquad
          P_N(-1)-m_-(P_N)\longrightarrow0 .                              \tag{3}
\]
In particular, for every prescribed positive gap \(\delta\), all sufficiently large \(N\) exclude every smooth \(C\Subset D_N\) with \({\rm dist}(\bar C,\partial D_N)\ge\delta\), at every frequency and even for a single nonzero real quadrature. This applies to the asymmetric polynomial outer body of the six-control construction. The bounds describe necessary axial contacts for other smooth inner bodies arbitrarily near the poles. They do not establish unrestricted uniqueness for any one such outer wall.

## Proof

**Real field and the original radiation law.** Suppose one real quadrature fits. Write it as \(\Re(cU_D)\) with \(c\ne0\). Gluing the given real shell eigenfunction to this exterior quadrature across \(\partial D\) gives a real smooth Helmholtz field \(A\) on the entire exterior of \(C\), zero on its full wall. Equality of value and of the normal derivative in the same orientation makes the gluing a weak solution; interior elliptic regularity applies across \(\partial D\). The outer field is axially invariant. The angular Killing derivative of \(A\) vanishes in the physical exterior of \(D\), solves the homogeneous Helmholtz equation in the connected exterior of \(C\), and hence vanishes throughout that exterior. In particular near every accessible axis point \(A\) is an axisymmetric analytic solution. In fact \(C\) inherits the rotations as well: on its wall the angular derivative is the normal component of the Killing vector times the material-out conormal of \(A\). The conormal has dense nonzero set by boundary Cauchy uniqueness and nontriviality of \(A\). Thus the Killing vector is tangent to the entire smooth wall, whose complete flow preserves that compact wall and its bounded material side. Only local axial invariance near the exterior axis is needed below.

There is an entire incident field with the following explicit form relative to which \(A\) has outgoing scattered part in the exterior of \(C\):
\[
       I(x)=\tfrac12 c e^{ikz}+\tfrac12\bar c e^{-ikz}
                 +\int_{S^2} e^{ik\omega\cdot x}g(\omega)\,dS(\omega),
                     \qquad g\in C^\infty(S^2).                           \tag{4}
\]
For verification write \(u_D^{\rm sc}=e^{ikr}f(\hat x)/r+O(r^{-2})\) with its differentiated expansion. The Herglotz wave in (4) has leading outgoing and incoming amplitudes \(2\pi g(\hat x)/(ik)\) and \(-2\pi g(-\hat x)/(ik)\). This follows by polar stationary phase at \(\pm\hat x\) and likewise for the radial derivative. Set \(g(-\hat x)=-ik\bar c\,\overline{f(\hat x)}/(4\pi)\). Then the incoming spherical amplitude of the Herglotz term is exactly that of \(\bar c\,\overline{u_D^{\rm sc}}/2\). Subtracting (4) from \(A=\Re(cU_D)\) in the far exterior gives an outgoing solution of Sommerfeld's condition. It is the same outgoing solution \(A-I\) throughout the exterior of \(C\). It has the ordinary outgoing free-space layer representation on any real enclosing sphere, using its actual two Cauchy traces. The two atoms and the smooth density in (4) arise from the quadrature of the one originally prescribed plane; both atoms have nonzero coefficients.

**Continuation using a real interval on the axis.** Suppose (1) fails and let \(z_C\) be its left-hand supremum. The actual axis function \(\psi(z)=A(0,0,z)\) is real analytic for all \(z>z_C\). When \(C\) misses the axis use all real heights. On the entire real cone \(z-|s|>z_C\), define
\[
    V(s,z)=\frac1{2\pi}\int_0^{2\pi}
             \psi(z+s\cos\phi)\,e^{ks\sin\phi}\,d\phi .                  \tag{5}
\]
The definition uses only the compact interval \([z-|s|,z+|s|]\) of actual exterior axis data. The function is jointly real analytic there. Indeed each such compact interval has a complex neighborhood carrying the holomorphic extension of its one-variable real-analytic data, by local analytic series and agreement on the real overlaps. The integral then converges holomorphically in a neighborhood of the specified real \((s,z)\).

Near \(s=0\), \(V(s,z)=A(i s,0,z)\) in local complex Cartesian coordinates. To see this, the circular mean of \(e^{k y}\psi(z+x)\) over \((x,y)=s(\cos\phi,\sin\phi)\) obeys \(V_{ss}+s^{-1}V_s=V_{zz}+k^2 V\) because \(\Delta_{x,y}(e^{ky}\psi(z+x))=(\partial_z^2+k^2)e^{ky}\psi(z+x)\). The mean is even and \(V(0,z)=\psi(z)\). Analytic axial invariance at the real physical axis gives the same evenness and equation for \(A(i s,0,z)\) from the cylindrical Helmholtz equation. Equating the coefficients of \(s^{2j}\) recursively determines the solution from \(\psi\): its next coefficient is \((\partial_z^2+k^2)\) times the current one divided by \(4(j+1)^2\).

Set \(s(u)=P(\cosh u)\sinh u,\ z(u)=P(\cosh u)\cosh u\). For all \(u\ge0\) one has \(z(u)-s(u)\ge m_+(P)>z_C\). At \(u=0\) the wall pole has positive clearance from \(C\). For small purely imaginary \(u=i\theta\), evaluation with complex transverse coordinate \(i s(u)\) gives a real signed meridian of the actual outer wall; its total quadrature vanishes. The identity theorem near \(u=0\), then real analyticity of (5) on the entire indicated real cone, yield
\[
                              V(s(u),z(u))=0\quad(u\ge0).                 \tag{6}
\]
In particular this continuation cannot switch sheets while an off-axis part of the inner body protrudes. The integral (5) is a single-valued formula using only the genuine exterior axis interval at each \(u\).

**Return to the physical germ at large complex arguments.** Let \(R_0\) exceed the radius of a real enclosing layer sphere for \(A-I\) about the origin. On the real wedge \(z>|s|+R_0\) evaluate this representation and (4) at \(Z=(i s,0,z)\). For all real source points \(y\) on that sphere,
\[
           \Re((Z-y)\cdot(Z-y))=|(0,0,z)-y|^2-s^2>0 .
\]
Use the square root of positive real part. The result is a single-valued real-analytic function of \((s,z)\) in this wedge. It agrees with \(V\) near \(s=0\) at all sufficiently large real \(z\) by the preceding local identity and the physical representation. Real-analytic uniqueness in the connected wedge gives equality everywhere there (increase \(R_0\) so the wedge is within the domain of (5)). Since \(P\) has degree \(N\ge2\), positive leading coefficient on \(t\to+\infty\), and \(z(u)-s(u)=P(\cosh u)e^{-u}\to\infty\), (6) reaches precisely this physical representation for all large \(u\).

For clarity set \(\xi=e^u\) and write \(r,s,z\) for the Laurent polynomials \(P((\xi+\xi^{-1})/2),\ r(\xi-\xi^{-1})/2,\ r(\xi+\xi^{-1})/2\), respectively. For large \(|\xi|\) the holomorphic wall \(Z=(i s,0,z)\) satisfies \(Z\cdot Z=r^2\), where \(|r|\asymp|\xi|^N,\ |s|+|z|\lesssim|\xi|^{N+1}\). Uniformly in the compact sphere of sources the continued outgoing kernel has distance
\[
                  r\sqrt{1+\frac{-2Z\cdot y+|y|^2}{r^2}},
\]
where the square root is the analytic branch close to one, because the added ratio is \(O(|\xi|^{1-N})\). It is the physical branch for large positive real \(\xi\), by \(r>0\) and the previous wedge. The outgoing layers and their source-normal derivatives consequently have a single-valued holomorphic extension for all sufficiently large \(|\xi|\), bounded by a polynomial in \(|\xi|\) times \(\exp(C|\xi|^N)\). The entire incident part in (4) has no branches. From (6), its sum with these outgoing terms vanishes for all sufficiently large complex \(|\xi|\).

Choose \(\xi\) with \(s(\xi)=-iL\) for \(L\to+\infty\) and \(|\xi|\asymp L^{1/(N+1)}\). Such a branch exists since \(s(\xi)\sim c_0\xi^{N+1}\), \(c_0>0\), by the analytic inverse of a local \((N+1)\)-st root at infinity. Then \(Z_x=L\) is exactly real, and \(z-s=r/\xi=O(L^{(N-1)/(N+1)})\). The imaginary part of \(Z\) therefore equals \(-\beta_L d\) with \(\beta_L/L\to1\). The forward atom in (4) has modulus \(|c|e^{k\beta_L}/2\); its opposite atom decays. The Herglotz term divided in modulus by \(e^{k\beta_L}\) is bounded above by
\[
            \int_{S^2}|g(\omega)|\,e^{-k\beta_L(1-\omega\cdot d)}\,dS
                    \longrightarrow0
\]
by dominated convergence. The outgoing layer bound is at most polynomial times \(\exp(C L^{N/(N+1)})\), also negligible. This contradicts the continued zero identity and proves (1). Applying the argument with the reversed axis and polynomial \(P(-t)\) proves (2), since (4) also has a nonzero atom in that orientation. A full physical match supplies both fitted quadratures by restricting its common field to the shell. The characterization of the positive matrix kernel then gives the stated strict definiteness. [Constant Robin criterion](2026-12-03-constant-robin-positive-gram-on-the-actual-smooth-outer-wall.md)

**Poles of the perturbed analytic housing.** On the real interval, \(\|T_N\|_{C^j[-1,1]}\le C_j N^{2j}\) by the iterated polynomial Markov inequality and \(\|T_N\|_\infty=1\). Composition with the smooth axial coordinate \(\omega\mapsto\omega\cdot d\) gives smooth convergence for the radial surfaces. The positive radial minimum persists by uniform convergence, giving an embedded radial graph. When the initial two principal curvatures are strictly positive at every point, compactness supplies a common positive lower bound for them. The Weingarten map of the perturbed embedded surface converges uniformly in a smooth frame by the established \(C^2\) convergence. Hence both principal curvatures stay positive. The contact-depth and gap conclusions use only the positive radial graph. For even \(N\), \(T_N(\pm\cosh u)=\cosh(Nu)\). For either sign and any accuracy \(\varepsilon>0\), fix \(u_0>0\) small enough that \(P_0(\pm\cosh u)e^{-u}\ge P_0(\pm1)-\varepsilon\) on \([0,u_0]\). For \(u\ge u_0\), the bounds \(|P_0(\pm\cosh u)|\le C e^{(\deg P_0)u}\) and \(e^{-\sqrt N}\cosh(Nu)\ge e^{Nu-\sqrt N}/2\) show that the entire \(P_N(\pm\cosh u)e^{-u}\) tends to \(+\infty\) uniformly on that half-line. The upper bound for its infimum is \(P_N(\pm1)=P_0(\pm1)+e^{-\sqrt N}\). This proves positivity on both extended rays and (3).

A point of \(\bar C\) on the axis lies between the two polar heights of \(D_N\). Its distances to the individual polar points are exactly the vertical distances. A clearance of at least \(\delta\) therefore places every such axial point at least \(\delta\) below the northern pole and above the southern pole. Either test excludes a fitted quadrature once (3) puts the corresponding forced contact depth below \(\delta\). An empty axial intersection already violates (1).

This argument uses a globally single-valued circular mean from the one-dimensional physical axis, two finite-degree Laurent growth rates, and a root at which the transverse coordinate is exactly real. The analytic-wall-marker arguments based on natural boundaries of meridian parametrizations use prescribed singular inner curves and general local variation. The polynomials here extend meromorphically to the entire parameter sphere. Their contact-depth bounds use the real values beyond both poles, with no natural boundary or meridian contour deformation.

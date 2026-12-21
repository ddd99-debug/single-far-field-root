# Exact double resonance and two-phase point responses under real wall changes

Author result for MT. This concerns the single prescribed coefficient-one plane \(p=e^{iz}\) at model wavenumber one. \(M\) is reflection in \(x=0\). The chambers are \(Q=MA\setminus\bar A\). For the **actual** outgoing Dirichlet exterior solution denote by \(q(P)=\partial_{\nu_A}U_A(P)\) the complex pressure, with \(\nu_A\) pointing into the fluid.

**Result.** There are real analytic nonrotational radial bodies \(A\) of the proposed form \(a=b\exp(v+v^2h),\,v=u_x,\,\|h\|_\infty<1\), \(b>0\), with a single exposed orthogonal crossing circle and no hidden common fluid, for which 1 is an isolated eigenvalue of the *full* Dirichlet problem on \(Q\) of multiplicity exactly two. Each prescribed finite order of the parabolic jet \(a/b=1/(1-v)\) at the circle may be retained, choosing the order before the construction. No open patch need have the rotational symmetry of that jet. There are three independent real shape controls for its symmetric splitting matrix.

Moreover, the two real pressure evaluations at **each of any finite list of distinct seam points** add their full joint rank to those three rows. More generally the pressure rows add their full rank modulo the first-order symmetric compressed shape forms on any finite list of complete room eigenspaces and modulo any finite list of derivatives of interior evaluations of \(\Re(\eta\partial_xU_A)\) with fixed \(\eta\). This latter assertion about the quotient of rows holds even at an arbitrary smooth radial body of this type. Here the derivatives of the interior evaluations are shape derivatives at fixed points strictly in the fluid. All the shape directions are real and can be taken to preserve any finite order of the seam jets. No control of the size of the right inverse as the number of points increases is claimed. The rank statement at a fixed material gives local solvability near its *actual* pressures. It does not give a zero-pressure material.

## 1. Construction of the full double level

Start at unit scale \(b=1\) and put
\[
 h(v)=e^{-C v^{2J}}\sum_{j=0}^{2J-1}\frac{v^j}{j+2}.
\]
Take \(2J\ge4\) large enough for the desired jets. First bound the sum by \(3/4\) in a neighborhood of zero, then choose \(C\) large enough to get \(\|h\|_\infty<1\). The log of \(1/(1-v)\) verifies the prescribed contact. The geometry and the necessity of a full real pair of room modes follow as in **sp-edge.md** §1. In particular no gap between the two radii closes away from the seam. Here the room is a body of revolution about \(e_x\) with two regular polar points on that axis.

Use cylindrical coordinates \(x,\rho,\phi\). In angular order \(m\ge0\) the Dirichlet Rayleigh quotient of a meridian amplitude \(F\) has numerator and denominator
\[
 \int (|F_x|^2+|F_\rho|^2+m^2\rho^{-2}|F|^2)\rho\,dx\,d\rho ,
       \qquad \int |F|^2\rho\,dx\,d\rho .
\]
The first \(m=1\) meridian eigenvalue \(\lambda_*\) is simple in that sector. Indeed \(F=\rho f\) converts this quotient into the ordinary quotient with weight \(\rho^3\) and no potential, by integration of the cross term. In the domain obtained by rotating the meridian in four transverse dimensions the positive ground state is rotation-invariant by simplicity and is positive up to first order at either pole by the boundary point lemma. To justify the quotient conversion, start with smooth compactly supported rotational and order-one test functions respectively. Smooth order-one amplitudes near the axis have the form \(\rho f(x,\rho^2)\) with smooth \(f\), by their angular projection. Conversely such functions lift to smooth rotational functions in four dimensions. Density follows by projecting compactly supported smooth approximants into the angular sector. Thus the first \(m=1\) normal derivative along a face at a pole is a nonzero constant times \(\rho+O(\rho^2)\) in meridian amplitude. The corresponding real eigenspace has both factors \(\cos\phi,\sin\phi\). The order \(m=0\) ground state lies strictly below, and every \(m\ge2\) lies strictly above by comparison with the order-one quotient, gaining at least \((m^2-1)/(\max_Q\rho)^2\).

There could be an accidental coincidence with higher \(m=0\) eigenvalues. Resolve all of them at once as follows. Choose an axisymmetric boundary velocity \(V=\chi(\rho/\varepsilon)\) outward on one polar cap and zero elsewhere, with a fixed nonnegative smooth radial \(\chi\) supported in the unit disk and positive near zero. Variations on this cap are available from \(A\) alone because the other face of \(Q\) is induced by the disjoint reflected part of \(\partial A\). The matrix of first variations at a multiple level on an orthonormal real basis is
\[
              -\int_{\partial Q} V\,\partial_{\nu_Q}\psi_i\,
                                      \partial_{\nu_Q}\psi_j\,dS.       \tag{R1}
\]
On the order-one pair it is \(-c\varepsilon^4(1+o(1))I\), \(c>0\). In the order-zero sector the normal traces are smooth even functions of \(\rho\) at the pole. On the kernel of evaluation at the pole the Gram form is \(O(\varepsilon^6)\). If evaluation is nonzero, precisely one eigenvalue of its positive Gram matrix is comparable to \(\varepsilon^2\), and the others are \(O(\varepsilon^6)\) by min–max. If evaluation vanishes, all are \(O(\varepsilon^6)\). Hence no order-zero first derivative coincides with the order-one derivative at small fixed \(\varepsilon\). Angular invariance kills the cross blocks. The level separates under all sufficiently small nonzero multiples of the chosen motion, still with order-one multiplicity two. Approximate the smooth axisymmetric seed obtained after this change by analytic axisymmetric profiles with the specified jet and norm margin. This is possible by polynomial approximation of the perturbation divided by a sufficiently high power of \(v\), as the original perturbation is supported off the seam. Sector separation is open, and the order-one pair stays exactly paired. Dilation by the square root of the new order-one eigenvalue fixes that entire level at 1. This scaling is performed once, before freezing the geometry. It does not force two different eigenvalues to merge.

Here and below the full spectral perturbation used for (R1) can be obtained without assuming smooth eigenspaces through a crossing of simple branches. Pull the mass and energy forms back by smooth varying bi-Lipschitz maps of the whole room. For radial changes preserving the seam jets, use radial affine interpolation between the two wall radii. The apparent ratio of widths at the seam is smooth, since both widths have a simple zero in \(v\). In fixed coordinates the pulled-back forms are differentiable, coercive after a mass shift, and analytic for analytic parameters. Invert the shifted operator by a Neumann expansion and use the compact embedding to get the differentiable resolvent for a contour isolating the *whole* cluster. The contour projection of the old basis followed by orthonormalization for the new mass gives a smooth real frame; equivalently one orthonormalizes by the positive inverse square root of its finite Gram matrix. The compressed matrix is real symmetric. At a scalar level its differential is the derivative of energy minus that level times the derivative of mass on the old basis, since terms from differentiating the frame cancel. For a velocity field \(V_0\) supported away from the seam this form has integrand
\[
 (\operatorname{div}V_0)(\nabla\psi_i\cdot\nabla\psi_j-\lambda\psi_i\psi_j)
 -\nabla\psi_i\cdot(DV_0+DV_0^t)\nabla\psi_j .
\]
It is the divergence of
\((\nabla\psi_i\cdot\nabla\psi_j-\lambda\psi_i\psi_j)V_0
 -(V_0\cdot\nabla\psi_i)\nabla\psi_j-(V_0\cdot\nabla\psi_j)\nabla\psi_i\)
by the eigen-equations, giving (R1) with \(V=V_0\cdot\nu_Q\). No integration at a corner is required.

At the scaled analytic seed the rank of (R1) is three. On a polar annulus with nonzero order-one normal amplitude use three same-profile velocities with angular factors \(1,\cos2\phi,\sin2\phi\). Their pairing with the three entries of the symmetric square of \((\cos\phi,\sin\phi)\) is invertible. As above one can approximate these controls in the radial log profile by analytic functions preserving the prescribed jet and keeping those same angular modes, for instance by factoring powers of \(v\) and \(\rho\) and approximating the coefficient as a polynomial in \(v\). The matrix derivative is continuous in these controls by the volume form calculation. Now introduce another analytic perturbation of angular order three, vanishing to higher than the specified order at \(v=0\), and solve all three entries of the compressed matrix equal to those of \(I_2\) by the implicit function theorem. At small nonzero parameter the level still has exact full multiplicity two and three independent controls. The new profile retains its nonzero angular order three in the log radius.

These analytic surfaces contain no rotationally invariant open patch. Any infinitesimal rotation \(a_0+\omega\times X\) tangent on a patch is tangent everywhere by real analyticity. Along the seam the surface has the meridian profile \(\rho(x,\phi)=b+x-x^2/(2b)+O(x^3)\). The tangency equation through first order in \(x\) is
\[
 a_0\cdot e_\rho-\rho' a_0\cdot e_x
       -(x+\rho\rho')(\omega\times e_\rho)\cdot e_x=O(x^2).
\]
Here \(e_\rho\) is the outward radial vector in the \(y,z\) plane, and the azimuthal derivative of \(\rho\) is \(O(x^3)\). The constant part averaged over the seam gives \(a_0\cdot e_x=0\). Since \(\rho\rho'=b+O(x^2)\), the linear part gives \(\omega\parallel e_x\). Then \(a_0=0\) and the nonzero order-three change contradicts that symmetry. This check does not imply a true matching candidate.

## 2. A tangential estimate reaching the edge

Consider an arbitrary fixed smooth room of the given radial type. Straighten the two physical faces at their common circle by their two defining functions \(r_1,r_2\) positive in the room and use the seam coordinate \(s\) as the third coordinate. These are regular charts since the faces are transverse. Locally the domain becomes \(r_1,r_2>0\). For every Dirichlet eigenfunction \(u\), on a smaller chart,
\[
 \partial_s^j u\in H^1,\qquad
 |\partial_s^j(\partial_{\nu_Q}u)(\tau,s)|\le C_j\tau^{-3/2},
          \qquad 0<\tau\ll1 .                                       \tag{R2}
\]
The second estimate is on either open face, with \(\tau\) the remaining positive face coordinate. All constants can depend on \(u\) and the fixed room.

Indeed the equation in these coordinates is \(-\partial_i(a^{ij}\partial_j u)=\lambda w u\) with smooth coefficients up to the corner, uniformly positive quadratic form and smooth positive mass \(w\). Translations along \(s\) preserve the two zero traces. For the first difference quotient \(D_h u\) in \(s\), test its differenced equation against \(\chi^2D_hu\) with a cutoff inside the chart that need not vanish at either face. The differentiated coefficients are uniformly bounded, and \(\|D_hu\|_2\le C\|u\|_{H^1}\) on the larger chart. Ellipticity and absorption therefore bound \(\|\chi\nabla D_hu\|_2\) uniformly. The induction after \(j-1\) derivatives has only additional divergences of smooth coefficients times gradients of lower derivatives and lower mass terms. Taking the next difference quotient of these terms uses at most \(j-1\) previously controlled tangential derivatives in \(H^1\). The same estimate on nested charts proves the first assertion including zero face traces.

Around a point at distance \(\tau\) along one face rescale a half-ball of radius \(c\tau\) avoiding the other face to unit size. Each rescaled \(\partial_s^j u\) has \(H^1\) norm \(O_j(\tau^{-1/2})\): use the gradient scaling in three dimensions and Poincaré on the flat face for the value. In the rescaled equation all coefficients of the principal divergence terms, even after tangential differentiation *before* rescaling, are uniformly bounded in each fixed smooth norm, and mass terms carry a factor \(O(\tau^2)\). Ordinary flat-boundary elliptic regularity on smaller half-balls, first for \(j=0\) and then successively for the differentiated equations, bounds each fixed higher Sobolev norm by \(C_j\tau^{-1/2}\) with constants also depending on the chosen order. Sobolev embedding and one inverse length for the physical gradient give (R2). Normal coefficients are smooth. Thus any spectral product in (R1), in these face coordinates and including a smooth change of surface measure or reflection, has
\[
              |\partial_s^j K_{\rm spec}(\tau,s)|\le C_j\tau^{-3}
                               \quad\text{for every }j.            \tag{R3}
\]
Only the exponent being independent of \(j\) will matter.

## 3. The true pressure response

Let \(P\) be an edge point. Work on a single face of \(A\), initially with real normal velocities \(V\) supported strictly off the circle. Write \(G\) for the outgoing Dirichlet Green function of \(-\Delta-1\) in the *whole* connected exterior \(G_A\). Then
\[
 Dq(P)[V]=-\int_{\partial A}V(Y)\,q(Y)\,
              K(P,Y)\,dS_Y,\qquad
 K(P,Y)=\partial_{\nu_A(P)}\partial_{\nu_A(Y)}G(P,Y).               \tag{R4}
\]
For justification, pull the exterior problem back by a smooth family equal to the identity outside a ball and near \(P\). Invertibility at the initial shape follows by the standard spherical outgoing boundary form and exterior uniqueness (the form argument is given in **sp-screen.md** §6). The pulled-back inverse is differentiable by a bounded Neumann expansion. The Eulerian derivative is outgoing with boundary value \(-Vq\), by differentiating the zero total trace and keeping the coefficient-one incident field fixed. Green representation uses the inward-to-fluid normal \(\nu_A\), giving (R4). Local regularity gives differentiation at \(P\). This also shows that derivatives of the fixed interior readouts have smooth wall kernels near \(P\). The pressure derivatives are continuous in high enough smooth norms of velocities including directions touching the edge, by the same pulled-back equation and smooth boundary estimates on \(A\). Formula (R4) is used only for separated supports.

In smooth local wall coordinates \(\zeta=(\tau,s)\) centered at \(P\) the kernel has, off the diagonal,
\[
 \Re K(P,Y)=\frac{1+o(1)}{2\pi|Y-P|^3},\qquad
                         \Im K(P,Y)\ \text{smooth}.               \tag{R5}
\]
Here are details independent of any corner on the other wall, since only \(G_A\) enters. First use the positive Dirichlet Green function \(G_+\) of \(-\Delta+1\). It is bounded above by \(e^{-|X-Y|}/(4\pi|X-Y|)\) by the maximum principle. At scale \(r\) near \(P\), \(rG_+(P+rX,P+rY)\) converges off the diagonal to the half-space Laplace Green function. To see this, for fixed interior \(Y\) subtract the scaled free fundamental solution, use its bounded boundary values on the scaled wall and interior harmonic compactness with mass \(r^2\). Every limit has the correct pole, zero boundary trace and the \(1/(4\pi|X-Y|)\) decay bound. The image formula and the maximum principle identify the limit uniquely. On separated \(X,Y\) patches up to the wall, symmetry of the Green function and successive uniform boundary estimates in the two variables upgrade convergence to smooth convergence in local charts. In particular the two inward normal derivatives give \(1/(2\pi|X-Y|^3)\) on distinct limit boundary points.

The difference \(G-G_+\) is uniformly bounded in a neighborhood of \(P\) with either variable approaching the wall. Indeed cut off \(G_+\) near \(P\) and subtract it from \(G\). The remainder has zero boundary trace and a compactly supported \(L^2\) right side bounded uniformly in the source point, because \(1/|X-Y|\) is locally square integrable and cutoff derivatives are separated from the source. The bounded outgoing inverse and local smooth-boundary \(H^2\) estimate give the uniform bound by embedding. Under the same rescaling the difference multiplied by \(r\) tends uniformly to zero and satisfies the rescaled equation with right side \(2r^2\) times the scaled Yukawa function wherever the cutoff is one. The same equations hold in the second variable by symmetry. Uniform boundary estimates in the two separated patches therefore give convergence to zero of the scaled mixed derivatives, which proves the leading part of (R5). Finally \(G\) is symmetric by Green's identity and cancellation of the outgoing Wronskian at infinity. Green's identity between \(G(\cdot,X)\) and \(\overline{G(\cdot,Y)}\) expresses \(G(X,Y)-\overline{G(X,Y)}\) by a flux integral on a fixed enclosing sphere. Its integrand is smooth in \(X,Y\) up to the wall near \(P\), by symmetry and separated-variable regularity. This proves the second assertion of (R5).

For each \(\gamma\ne0\), the smooth function \(\Re(\gamma q)\) has a finite least nonzero Taylor degree \(n\) at \(P\). Otherwise, in a boundary chart both trace and normal trace of \(\Re(\gamma U_A)\) would be flat there, and the equation gives all higher normal derivatives flat by recursion. The finite boundary order argument of **sp-edge.md** then contradicts the independent incident sine and cosine at infinity. No nonvanishing of \(q(P)\) itself is needed.

## 4. Independence of both phases modulo the old rows

Assume a linear dependence modulo the indicated spectral and interior rows with coefficient \(\Re(\gamma Dq(P))\), \(\gamma\ne0\), at one of the distinct seam points. Test on arbitrarily small compact supports in the chosen open face. The reflected motion on the other material simply pulls the corresponding room-face product back by \(M\). On this open face the resulting smooth functions agree pointwise. Include the common positive smooth surface density in the kernels. By (R5) all terms from the imaginary part of \(K\), all other pressure points and all interior observations are smooth near \(P\). The remaining spectral terms obey (R3).

Write \(Y=Y(\tau,s)\) for this face parameterization, using either the original chart or its reflected copy. At \(s=c\tau\), let \(H_n(1,c)\) be the first homogeneous Taylor polynomial of \(\Re(\gamma q(Y))\) evaluated at \((1,c)\). Include a possible nonzero positive scaling of this polynomial from the surface density. Then
\[
 \tau^{3-n}\Re(\gamma q(Y))\,\Re K(P,Y)
   \longrightarrow
 \frac{H_n(1,c)}{2\pi |DY(0,0)(1,c)|^3}.                           \tag{R6}
\]
The convergence is uniform on compact \(c\)-sets. For every fixed step \(a\) and integer \(j>n\), take the \(j\)-fold forward difference in \(c\) of the scaled identity. The spectral terms tend to zero, since (R3) bounds their differenced and scaled size by \(C_{j,a}\tau^{j-n}\). The smooth terms tend to zero by the same estimate or better. Hence every such difference of the right side of (R6) vanishes. Letting the step tend to zero shows that function is a polynomial of degree \(<j\).

This is impossible. The denominator apart from \(2\pi\) is \(Q(c)^{3/2}\) for a real positive-definite quadratic \(Q\) with negative discriminant. Squaring a polynomial identity would give an odd multiplicity of each complex root of \(Q\) on one side and an even multiplicity on the other. The numerator polynomial is nonzero. Thus there is no dependence. Repeating at each point proves the asserted added rank, irrespective of dependencies among the old rows.

For a finite independent list a nonsingular matrix of responses can be selected using finitely many velocities supported off the seam. In radial coordinates these can be approximated in every needed finite smooth norm by functions analytic on the sphere vanishing to any prescribed finite order at \(v=0\), for instance by dividing out a high power of \(v\), approximating by spherical polynomials, and multiplying back. Continuity retains the rank. On the isolated double level, exact preservation of its three matrix entries and local arbitrary small independent variations of the pressure values now follow from the ordinary finite-dimensional implicit function theorem. With more constraints the conclusion applies only to an independent old block whose nonlinear map is specified.

In a sufficiently small compact parameter ball of any one such finite construction the radii, all chart norms and the crossing margins are uniformly bounded, the volume gap has the lower bound in **sp-edge.md**, and every material remains legal. There is no assertion of a single compact ball realizing a full infinite sequence of constraints. In particular neither the finite responses nor the exact double level force the actual room pressure pair to have the required traces or the real mirror normal derivative to vanish on an open patch.

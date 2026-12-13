# Phase transport at a twisted right-angle crossing and exclusion of two orthogonal helicoids

## Statement

Fix the original three-dimensional CB sound-soft problem, with its prescribed unit plane, \(k>0,d\in S^2\), complete complex far field and arbitrary topology. Suppose two distinct representatives have a smooth exposed curve of transverse wall intersection along which the angle is \(\pi/2\). The two one-sided physical solutions then have the same smooth jets on the curve. The following assertions also apply to two intersecting smooth zero sheets within a single true fluid.

Parametrize an open segment of the curve by arclength \(s\), and in its normal plane take an oriented orthonormal frame \(e_1,e_2\) along the transverse tangent lines of the two sheets. Write \(\omega=e'_1\cdot e_2\); this is, up to choices of signs, the geodesic torsion along the two orthogonal sheets. On a connected arc where \(\omega\ne0\), the leading transverse Taylor term of the complex wave has even order \(m\ge2\) and is
\[
   r^m A_m(s)\sin(m\theta).
\]
The complex number \(A_m(s)\) is nowhere zero on that arc and has constant phase there. More precisely it satisfies a scalar homogeneous transport equation with real coefficients
\[
       2m c_m\,\omega\, A_m'=B_m A_m,\qquad
       c_m=\frac{m+2}{2(m+1)}>0,                                    \tag{1}
\]
where \(B_m\) is calculated solely from the two walls and the arclength frame by the recurrence in the proof. The two independent real phases of the actual pure-plane wave have a real basis with distinct even leading transverse orders on the arc. Consequently on a closed curve with nowhere-zero twist the periodic coefficient in (1) must satisfy \(\int B_m/(2m c_m\omega)\,ds=0\) for at least two different even orders, taking a periodic oriented frame from the two oriented walls. Orders here are the first nonzero coefficient functions on the arc; the transport then gives pointwise nonvanishing.

There are two exact exclusions. Suppose that locally the intersection curve is straight, and that, in each transverse normal plane at \(s\), the two sheets near that line are perpendicular straight lines with orientation angle \(\beta(s)\). If \(\beta'\ne0\) on an interval whose interior endpoint in the given patch has \(\beta'=0\), no nontrivial smooth Helmholtz field with the stated two zero traces and finite boundary order can occur. If \(\beta'=\alpha\ne0\) is constant on an open interval, these are patches of two orthogonal helicoids of the same pitch. Such a crossing is impossible for the original pure-plane far-field pair, and such a pair of local zero sheets is impossible in the own fluid of any original single obstacle. No analyticity or symmetry of the rest of either physical wall is needed.

## Proof

At an exposed transverse point the true solutions agree in the open common-exterior quadrant up to the two walls. Smooth one-sided boundary regularity implies that their full jets agree on the intersection curve: the derivatives coincide on that open quadrant, and one takes their one-sided limits. In a true fluid use the single analytic solution directly. Thus one formal transverse Taylor jet obeys both zero traces and the Helmholtz equation to every order. We use only Taylor coefficients of smooth functions and their finite-order identities. The finite boundary order used below holds for any nonzero real physical phase. If all its full jets vanished at a wall point, lift the Helmholtz solution to the harmonic function \(e^{kt}v(x)\) in one extra dimension, use boundary-normal coordinates for the smooth zero-Dirichlet wall, and reflect the function oddly across it, with the tangential and normal coefficient blocks reflected evenly. The reflected function is a weak solution of a uniformly elliptic real symmetric divergence equation with Lipschitz coefficients. Strong unique continuation rules out infinite-order vanishing unless the field vanishes in the connected own fluid. For this reflection proof the interior result is Garofalo and Lin, Theorem 1.2(i), DOI 10.1512/iumj.1986.35.35015. Pharos 2c98210dc59fde04, §2, Git blob 746f15e3a235539abac29eb177c289bec064cefb, establishes the same finite-order conclusion by a one-sided boundary-frequency estimate. The same reasoning applies to a smooth derivative field with zero trace on a local wall patch. For an interior point use ordinary analyticity. No nonzero real linear combination of the two phases of the physical total wave vanishes identically, by its unit-plane plus decaying outgoing asymptotics.

Use Cartesian tubular coordinates \(x=\gamma(s)+x_1e_1(s)+x_2e_2(s)\), \(x_1+ix_2=r e^{i\theta}\). Let \(t=\gamma'\), \(\kappa_i=\gamma''\cdot e_i\), and \(h=1-\kappa_1x_1-\kappa_2x_2\). The Euclidean Laplacian on scalar functions becomes
\[
 L=\Delta_\perp+(\nabla_\perp\log h)\cdot\nabla_\perp+
               h^{-1}T(h^{-1}T),\qquad T=\partial_s-\omega\partial_\theta .
                                                                    \tag{2}
\]
Indeed \(e'_1=-\kappa_1 t+\omega e_2,\ e'_2=-\kappa_2 t-\omega e_1\). The longitudinal orthogonal derivative is \(h^{-1}T\) and the volume element in Cartesian tube variables is \(h\,dx_1dx_2ds\). Integration by parts of the Dirichlet energy gives (2) since \(T\) preserves the unweighted measure. Take the two rays along angles \(0,\pi/2\) on the sheets. Their actual polar arguments are smooth functions for small \(r\ge0\),
\(\theta_j=\theta_j^0+b_j(s)r+c_j(s)r^2+O(r^3)\), by smoothness and transverse intersection with the normal plane. A transverse Taylor term of degree \(n\) is \(r^n p_n(s,\theta)\), with \(p_n\) the restriction of a homogeneous polynomial; applying \(\Delta_\perp\) gives \(r^{n-2}(\partial_\theta^2+n^2)p_n\).

For a nonzero real or complex wave take \(m\) to be the least transverse degree with a coefficient not identically zero on the arc. If all transverse coefficients vanished identically, their longitudinal derivatives would also vanish, contradicting finite order. The trace kills the constant term and the two independent rays kill a purely linear leading term. The lowest equation and the two lowest boundary traces give \(p_m''+m^2p_m=0\), \(p_m(0)=p_m(\pi/2)=0\). Thus \(m\) is positive even and \(p_m=A(s)\sin(m\theta)\).

At the following degree the equation for \(p_{m+1}\) is
\[
 (\partial_\theta^2+(m+1)^2)p_{m+1}
  =-[r^{m-1}](\nabla_\perp\log h)\cdot\nabla_\perp(r^m p_m),
\]
where brackets extract the indicated radial Taylor coefficient. Its two boundary values are \(-b_j\partial_\theta p_m(\theta_j^0)\). Since \(m+1\) is odd the two-value problem on \([0,\pi/2]\) has a unique solution. It has the form \(A(s)g(s,\theta)\) for a real geometric \(g\), determined by the displayed problem with \(A=1\).

At degree \(m+2\), the boundary values are
\[
 p_{m+2}(\theta_j^0)=-b_j\partial_\theta p_{m+1}(\theta_j^0)
        -c_j\partial_\theta p_m(\theta_j^0)
        -\tfrac12 b_j^2\partial_\theta^2 p_m(\theta_j^0).
\]
They are real multiples of \(A\). In the radial degree \(m\) equation the only terms containing a derivative of \(A\) come from \(T^2p_m\). In fact \(h^{-1}=1+O(r)\), \(T(h^{-1})=O(r)\), and there is no lower transverse coefficient. Thus these terms in \(L+k^2\) are \(A''\sin(m\theta)-2m\omega A'\cos(m\theta)\). Multiply the full radial degree \(m\) equation by \(\sin((m+2)\theta)\) and integrate between the rays. The \(p_{m+2}\) term reduces by integration by parts to its two specified endpoint values times real numbers; the \(A''\) term and the \(k^2A\) term vanish by orthogonality. The remaining \(A'\) coefficient is \(-2m\omega c_m\), since \(\int_0^{\pi/2}\sin((m+2)\theta)\cos(m\theta)\,d\theta=c_m\). Every other term is a real geometric multiple of \(A\). This gives (1), including a calculation of \(B_m\): set \(A=1,A'=A''=0\) in this projected equation, using the above \(p_{m+1}\), the explicit endpoint values and (2); \(B_m\) is its resulting residual. Thus there is no assumption on, or dependence on, unknown higher wave coefficients in this geometric quantity.

On a nowhere-zero-twist arc the scalar real ODE implies that a nonzero coefficient never vanishes and is a fixed nonzero complex constant times a positive real solution. Dephase the physical wave by that constant's argument. Its real part has order \(m\); its imaginary part has the degree-\(m\) coefficient identically zero throughout the arc. This second real phase remains globally nontrivial by the plane asymptotics, hence has its own finite even order \(m'>m\), with (1) for that order. For a closed component an oriented periodic frame is obtained using the two smooth material normals and a consistent tangent orientation. Periodicity of each nonzero leading coefficient gives the asserted two integral conditions.

In the straight-axis, straight-transverse-line case, \(h=1,\ b_j=c_j=0\). There are no curvature or endpoint terms. The only surviving term multiplying \(A\) in the projection is \(-m c_m\omega' A\) in \(T^2p_m\); hence \(2\omega A'+\omega' A=0\). On an interval with \(\omega\ne0\), \(\sqrt{|\omega|}A\) is a nonzero constant. An interior endpoint with \(\omega=0\) is impossible since the smooth jet coefficient stays bounded there. This argument allows smoothly varying \(\beta\).

It remains to treat constant nonzero pitch. In the rotating frame both boundary lines have exactly the fixed angles \(0,\pi/2\). All coefficient functions satisfy
\[
 (\partial_\theta^2+(n+2)^2)p_{n+2}
       =-\big[(\partial_s-\alpha\partial_\theta)^2+k^2\big]p_n,
 \qquad p_n(0)=p_n(\pi/2)=0.                                       \tag{3}
\]
Every odd coefficient vanishes: \(p_1=0\), and with a zero right hand side the angular homogeneous solution of odd degree has no Dirichlet kernel on this quadrant. Inductively each even \(p_n\) is a sum of \(\sin(j\theta)\) for positive even \(j\le n\), with coefficients constant in \(s\). Indeed, once \(p_{n-2}\) has that form, the equation determining \(p_n\) has a particular solution of the same form, using only \(j\le n-2\). Add \(a_n(s)\sin(n\theta)\) for the kernel. The compatibility of the next equation with \(\sin((n+2)\theta)\) kills every constant-coefficient sine term, and also the \(a_n''\), \(k^2a_n\), and \(\alpha^2\partial_\theta^2\) terms. It leaves \(2n\alpha c_n a_n'=0\), so the new coefficient is constant. The induction starts at zero \(p_0\), and applies at \(n=2\) in particular.

In fixed physical Cartesian coordinates with the axis as \(z\), let \(X=\partial_z+\alpha(-y\partial_x+x\partial_y)\) be the screw generator. In the moving coordinates it acts as \(\partial_s\) at fixed \(r,\theta\). The preceding calculation makes every jet of \(XU\) vanish on the axis segment. For an exposed physical pair, \(XU_j\) solves Helmholtz (both translations and rotations commute with the Laplacian), and its trace vanishes on the local helicoidal patch of its own wall since \(X\) is tangent there. The stated boundary unique continuation therefore makes \(XU_j=0\) throughout its own connected exterior. For two interior zero sheets unique continuation gives the same conclusion from the interior jet. But \(X(U-p_d)=O(1/|x|)\) at infinity: the angular rotation differentiates the smooth far amplitude, and a translation differentiates the outgoing wave with the same decay. By contrast
\[
 Xp_d=ik\,[d\cdot e_z+\alpha (e_z\times x)\cdot d]\,p_d
\]
does not tend uniformly to zero for any real unit \(d\). The physical origin may be translated to the axis, changing the incident by a constant unit factor, with the identical contradiction. This finishes both constant-pitch exclusions.

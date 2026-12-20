# An explicit curvature resonance at an orthogonal crossing of two true zero walls

## Statement

Fix the original CB single unit plane, arbitrary prescribed \(k>0,d\in S^2\), complete complex far field and unrestricted topology. At a smooth exposed orthogonal crossing of the walls of an exact pair, use arclength \(s\), an oriented tangent \(t\) and orthonormal transverse frame \(e_1,e_2\) along the two wall tangent rays. Put \(\omega=e_1'\cdot e_2\). In the plane normal to the edge at \(s\), write the angles of these two rays of the actual curves as functions of their radial distance:
\[
    \theta_j(s,r)=\theta_j^0+b_j(s)r+c_j(s)r^2+O(r^3),\qquad
    \theta_0^0=0,\quad\theta_1^0=\pi/2 .
\]
Let \(J=c_0+c_1\). These are measured from the two oriented transverse rays in this single frame. Equivalently \(6c_j\) is the arclength derivative, in the ray direction, of the signed curvature of that planar slice curve at the edge. The following also holds for two such zero sheets in a single physical fluid.

If \(r^m A(s)\sin(m\theta)\) is the first transverse Taylor term on an open arc, then \(m\ge2\) is even and
\[
       2\omega A'+\big(\omega'+2(m+1)J\big)A=0 .                    \tag{1}
\]
A first term on an arc means all lower coefficients vanish identically there, and \(A\) is not identically zero. In particular at a simple zero \(s_0\) of the twist every nonzero leading order on an adjacent component of \(\{\omega\ne0\}\) requires
\[
        \ell_m=-\tfrac12-(m+1)\frac{J(s_0)}{\omega'(s_0)}
                                      \ \in\mathbb Z_{\ge0}.          \tag{2}
\]
Here \(\ell_m\) is exactly the order of the zero of that coefficient at \(s_0\), permitting \(\ell_m=0\). Thus \(-2J(s_0)/\omega'(s_0)\) must be a positive ratio of odd integers. Violation at a single point rules out the original collision.

On a closed component with all twist zeros simple and \(\omega\) not identically zero, take a periodic oriented frame from the two material normals. The same leading order persists as a coefficient function around the edge. There are at least two distinct even orders \(m\) satisfying (2) at every twist zero, coming from independent real phases of the prescribed plane. For each of them \(\sum_{\omega(s_i)=0}\ell_m(s_i)\) is even, and
\[
        {\rm PV}\oint J/\omega\,ds=0                                \tag{3}
\]
with equal arclength exclusions on the two sides of each zero. If there are no twist zeros the ordinary integral in (3) must vanish. The closed period condition is the same for the different orders.

There is also an exclusion without any simple-zero hypothesis. On a connected open nonzero-twist interval reaching a zero inside the given wall patch, \(J/\omega\) cannot be absolutely integrable up to that endpoint. In particular two walls with \(J=0\) on a closed planar crossing that separates either entire wall must have \(\omega=0\) along that curve. This last test includes exact ruled strips \(\gamma(s)+r e_i(s)\) around an arbitrary smooth closed planar curve. The result concerns the actual geometry of a putative crossing; nested bodies and other crossing geometries remain possible under these tests.

## Proof

At an exposed transverse point the solutions on the two own fluids agree throughout their common exterior quadrant. Their one-sided derivatives of every order agree at the edge by taking limits from this open quadrant. Both zero traces and the equation therefore constrain the same formal Taylor coefficients. In a single true fluid no gluing is necessary. Nonzero real phases have finite boundary order by the standard Dirichlet boundary strong unique continuation argument: lift \(v\) to the harmonic function \(e^{kz}v\) in an extra coordinate, straighten the smooth boundary using normal coordinates, and reflect the function oddly and the tangential and normal metric-density blocks evenly. The resulting uniformly elliptic real symmetric Lipschitz divergence equation admits interior strong unique continuation, Garofalo–Lin, Theorem 1.2(i), DOI 10.1512/iumj.1986.35.35015. A globally nonzero real phase is assured by the nondecaying \(e^{ikd\cdot x}\) at infinity. Thus a nonzero phase has a least nonidentically vanishing transverse coefficient on any open arc: otherwise all its mixed jets vanish at every interior point. Smoothness suffices throughout.

In \(x=\gamma(s)+x_1e_1+x_2e_2\), \(x_1+ix_2=re^{i\theta}\), write \(h=1-(\gamma''\cdot e_1)x_1-(\gamma''\cdot e_2)x_2\) and \(T=\partial_s-\omega\partial_\theta\). The Euclidean Laplacian is \(\Delta_\perp+\nabla_\perp\log h\cdot\nabla_\perp+h^{-1}T(h^{-1}T)\), directly from the metric determinant \(h\) and longitudinal unit derivative \(h^{-1}T\). Set \(V=\sqrt h\,U\); all zero traces and the leading transverse degree are preserved. Conjugating the first two transverse terms gives
\[
          \Delta_\perp V + |\gamma''|^2 V/(4h^2).
\]
This follows by differentiating \(h^{-1/2}V\) and using the transverse linearity of \(h\). The conjugated longitudinal part on a first term of order \(r^m\) agrees with \(T^2\) in radial degree \(m\), because \(h=1+O(r)\) and \(Th,T^2h=O(r)\). Write the transverse Taylor expansion of \(V\) as \(\sum r^n p_n(s,\theta)\), meaning finite jets to the required orders. At degree \(m-2\), \(p_m''+m^2p_m=0\) in angle with zero values at \(0,\pi/2\). The constant and linear cases vanish by the traces. Hence \(m\) is even, \(p_m=A(s)\sin(m\theta)\), and write \(C=\cos(m\pi/2)=\pm1\).

At degree \(m-1\), \(p_{m+1}''+(m+1)^2p_{m+1}=0\), since the transverse first derivative was eliminated. The boundary shifts prescribe the values \(-mb_0 A,-m C b_1 A\), so
\[
         p_{m+1}=-mA\,[b_0\cos((m+1)\theta)+b_1\sin((m+1)\theta)] .
\]
At the next order, Taylor expansion of the two zero traces gives \(p_{m+2}=-b_j\,\partial_\theta p_{m+1}-c_j\,\partial_\theta p_m\) at each ray, since \(\partial_\theta^2p_m=0\) there. Explicitly,
\[
 p_{m+2}(0)=mA[(m+1)b_0b_1-c_0],\qquad
 p_{m+2}(\pi/2)=-mCA[(m+1)b_0b_1+c_1].
\]
Set \(n=m+2\). Multiply the degree \(m\) equation by \(\sin(n\theta)\) and integrate on the quadrant. Integrating the \(p_n\) equation twice gives the boundary contribution \(n[p_n(0)+C p_n(\pi/2)]=-nmA J\). The curvature potential, \(k^2p_m\), longitudinal \(A''\sin(m\theta)\), and \(-m^2\omega^2 A\sin(m\theta)\) all vanish after projection. The remaining longitudinal term is
\[
       -m(2\omega A'+\omega' A)
       \int_0^{\pi/2}\sin((m+2)\theta)\cos(m\theta)d\theta
       =-m(2\omega A'+\omega' A)\frac{m+2}{2(m+1)}.
\]
Their sum is zero, giving (1). The geometric identification of \(c_j\) follows by expanding a unit-speed plane curve with initial tangent \((1,0)\). In initial tangent-normal coordinates it is \((u-\kappa^2u^3/6,\ \kappa u^2/2+\kappa' u^3/6)+O(u^4)\); polar radius is \(u+O(u^3)\) and the argument is \(\kappa r/2+\kappa' r^2/6+O(r^3)\).

On a nonzero-twist interval a nontrivial solution has fixed complex phase and is a constant times
\[
     |\omega|^{-1/2}\exp\!\left[-(m+1)\int^s J/\omega\,ds\right] .
\]
This already excludes absolute integrability at an endpoint with vanishing twist, since the jet stays bounded at an interior wall point. At a simple zero set \(u=s-s_0\). The coefficient in \(A'/A\) is \(\ell_m/u\) plus a smooth real function across zero. Thus on the nonzero side \(A=C_* |u|^{\ell_m}\) times a positive smooth nonvanishing function across zero, with \(C_*\ne0\). Bounded smooth extendibility gives exactly (2) and the stated vanishing order. Since \(m+1\) is positive odd, (2) gives \(-2J/\omega'=(2\ell_m+1)/(m+1)\).

For a closed component with simple zeros, select a globally least nonidentically vanishing coefficient for a nontrivial phase; (1) holds around the component due to the identically zero lower coefficients. Simple zeros are finite on the compact curve. Nonvanishing on one intervening interval propagates across each zero to the next: the finite nonzero Taylor derivative just found cannot coincide with an identically zero jet on the other side. Relative phases on the intervals differ at most by the sign \((-1)^{\ell_m}\), by that same derivative. A single complex dephasing therefore makes the leading coefficient everywhere real. For the true wave the other real phase is nontrivial and has a strictly greater even order, by finite order and the incidence at infinity. Each real coefficient must return to its sign after one circuit, giving the parity condition. On the complement of symmetric arclength neighborhoods of the zeros, integrate the equation for \(\log(|A|\sqrt{|\omega|})\). At each omitted point the two endpoint logs differ by \(o(1)\), because they have identical absolute finite-order leading Taylor coefficients and \(|\omega|\sim|\omega'(s_i)||u|\). This gives (3). For no twist zeros use ordinary periodicity.

For the final planar assertion, a global planar normal \(n\) and constant binormal frame the oriented edge. Relative to that frame the oriented transverse ray \(e_1\) rotates by an angle with derivative \(\omega\), with compatible orientations. Its winding is zero if the edge separates one original wall. Indeed a push-off of the edge in that wall's material-normal direction misses the whole wall and has linking number zero against the edge that bounds a subsurface of that wall. Either transverse ray differs from this surface normal by a constant rotation in the normal plane, which preserves the framing number. The planar frame has self-linking zero, and changing a normal framing by one full turn changes the linking number of a small push-off by one, as seen in oriented tubular longitude-meridian coordinates. Hence \(\int\omega\,ds=0\). A nonzero continuous \(\omega\) with this integral has a nonzero component with a zero endpoint on the curve. If \(J=0\), the preceding boundedness obstruction excludes it. Thus \(\omega\) vanishes throughout, as claimed.

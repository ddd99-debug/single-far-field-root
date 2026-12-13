# Proposition 399. Exterior Dirichlet energy along the phase of an arbitrary smooth wall function

## statement

Let \(\Sigma\) be a complete physical wall, \(\Lambda\) the outgoing exterior Helmholtz Dirichlet to Neumann operator at the prescribed \(k\), with material-outward derivative. Write \(T=-\Re\Lambda\) for minus the real part of its kernel. Take a smooth real function \(t\) with \(r=|\nabla_\Sigma t|>0\) on an open wall region, and a real smooth amplitude \(a\) compactly supported there. Use the unit frame \(e=\nabla_\Sigma t/r,\ l\perp e\) tangent to \(\Sigma\). On each level curve of \(t\) let \(\kappa_3\) denote its ordinary space curvature and \(C=\langle \partial_l\nu,e\rangle\), the signed geodesic torsion up to choice of frame. With the Hermitian pairing conjugate in the first entry, as \(\lambda\to+\infty\),
\[
 \langle e^{i\lambda t}a,T(e^{i\lambda t}a)\rangle
   \sim \lambda\int_\Sigma r a^2\,dS+E_0+\lambda^{-1}E_{-1}+\cdots,
\]
\[
 E_{-1}=\frac12\int_\Sigma
 \left\{r^2\left|\partial_l(a/r)\right|^2+
       (C^2-\tfrac14\kappa_3^2-k^2)a^2\right\}\frac{dS}{r}.       \tag{399.1}
\]
The expansion in descending integer powers differentiates termwise to any fixed order. This inverse-power coefficient polarizes on real amplitudes for the real part of the pairing.

## proof

Here are details of the local expansion. The outgoing operator is transpose symmetric by Green's formula and the vanishing far-sphere Wronskian for two outgoing solutions. Its imaginary kernel is smooth by the same identity with a conjugate, since the map from wall data to radiation has smooth kernel on the two compact manifolds. In particular \(T\) is real symmetric. One can calculate its quadratic form as the real exterior energy of an approximate solution supported in a collar, up to any prescribed inverse power.

Indeed use coordinates \(x=y+n\nu(y)\), \(n\ge0\), and write the approximate solution as
\[
   e^{i\lambda t(y)}(f_0(y,v)+\lambda^{-1} f_1(y,v)+\cdots),
   \qquad v=\lambda n,\quad f_0=a e^{-rv}.
\]
All further profiles have zero value at \(v=0\). Cut off at fixed small \(n\). Taylor expansion of the smooth metric in \(n\) leads successively to equations
\((- \partial_v^2+r^2)f_j=P_j(y,v)e^{-rv}\)
with \(P_j\) polynomial in \(v\) supported in the amplitude patch in \(y\). They are solved by the same exponential times polynomials, since \(-\partial_v^2+2r\partial_v\) on polynomials with zero constant term is triangular onto all polynomials. The error from cutting off is exponentially small. The Taylor remainders are bounded with any fixed number of derivatives using \(v^m e^{-rv}\) and \(r\) bounded below on the supports. Thus one gets arbitrarily small inverse-power residual in any fixed Sobolev norm by taking sufficiently many profiles. The fixed zero-Dirichlet outgoing resolvent on compactly supported forcing is bounded into local \(H^2\) for \(L^2\) forcing up to the wall, by the ordinary exterior Dirichlet estimate. Equivalently subtract the free volume potential of the residual and use the fixed homogeneous exterior Poisson estimate on its trace. Hence the resulting error in normal derivative is negligible. These estimates hold also for any fixed number of parameter derivatives, by taking more terms, as the equation and resolvent are independent of \(\lambda\). Green's formula for the compact approximation now gives the assertion about the energy \(\int (|\nabla u|^2-k^2|u|^2)\). The same estimates give a differentiated pointwise operator expansion in fixed wall Sobolev norms after removing \(e^{i\lambda t}\), by ordinary higher regularity, with negligible response away from the patch.

Write the shape operator \(S=\partial\nu\) in the frame \(e,l\) with entries \(A,C,C,B\), and \(H=A+B,\ K=AB-C^2\). The Jacobian is \(J=1+nH+n^2K\), and the tangential inverse metric including volume is
\[
 J(I+nS)^{-2}=I+n(HI-2S)+n^2(3S^2-2HS+KI)+O(n^3).
\]
Divide the energy by \(\lambda\). Its leading form is \(\int (|f_v|^2+r^2|f|^2)\,dv\,dS\), minimized at \(f_0\) for this boundary value. The direct coefficient at order \(\lambda^{-2}\) evaluated on \(f_0\), before integrating \(dS\), is
\[
 \frac{(A^2+C^2)a^2}{4r}
 +\frac{|\nabla a|^2-a\langle\nabla a,\nabla\log r\rangle
                  +\tfrac12a^2|\nabla\log r|^2-k^2 a^2}{2r},
\]
where gradients in this calculation are on the wall. In fact the second metric terms in the normal and leading tangential energies sum to
\((A^2+C^2)v^2r^2 f_0^2\), and the imaginary linear tangential terms vanish for a real profile.

The order \(\lambda^{-1}\) operator of this divided form applied to \(f_0\) is
\[
 R=r e^{-\rho}\{a[H-2A\rho]-i[D+E-2E\rho]\},\quad
 \rho=rv,\quad D=2\partial_e a+\kappa a,\quad
 E=a\partial_e\log r,\quad \kappa=\operatorname{div}_\Sigma e.
\]
Indeed its real term comes from \(-\partial_v(vH\partial_v)+v r^2(B-A)\), and the imaginary one from \(-i(2\nabla t\cdot\nabla+\Delta_\Sigma t)\) at fixed \(v\). The first correction is \(f_1=-L^{-1}R\), with \(L=-\partial_v^2+r^2\) and Dirichlet endpoint. The resulting change at order \(\lambda^{-2}\) is \(-\int \bar R L^{-1}R\,dv\), since the cross term with \(f_2\) in the leading energy is zero. For the profile \(r e^{-\rho}(D+E-2E\rho)\) the inverse is \(e^{-\rho}(D\rho-E\rho^2)/(2r)\). Thus the quantity subtracted is
\[
 \frac{(B^2-2AB+2A^2)a^2+D^2-2DE+2E^2}{8r}.
\]

Put \(L_0=\partial_l\log r\). The \(e\)-derivative terms left in the numerator over \(8r\) are
\(-4a\kappa\partial_e a-\kappa^2 a^2+2\kappa a E\).
Their integrated contribution is that of \((2\partial_e\kappa+\kappa^2)a^2\). The orthonormal frame satisfies
\[
 \nabla_e e=L_0 l,\quad \nabla_l e=\kappa l,\quad
 \partial_e\kappa=-\kappa^2-K+\partial_l L_0-L_0^2.
\]
The first equation is symmetry of the Hessian of \(t\) and the last follows by expanding the curvature of the frame with Gauss curvature \(K\). Since \(\operatorname{div} l=-L_0\), integrating the \(\partial_l L_0\) term with weight \(1/r\) combines the remaining level derivatives into \(4(\partial_l a-a L_0)^2\). The remaining geometric coefficient is \(4C^2-B^2-\kappa^2\). Finally \(B^2+\kappa^2=\kappa_3^2\), proving (399.1).

# Proposition 400. An index test along the null directions of the true two-wall shape Hessian

## statement

Keep the prescribed physical experiment, two arbitrary admissible obstacles \(A,B\) and
\[
 D=F_A-F_B,\qquad J=\|D\|_{L^2(S^2)}^2 .
\]
Vary \(A\) by smooth normal graphs with \(B\) fixed. Suppose \(D\ne0\) and \(J\) is stationary for these variations. Put \(\Sigma=\partial A,\ q=\partial_\nu U_A\). Let \(Z\) be the mathematical adjoint total on \(A\) with entire incident \(\int_{S^2} e^{ikx\cdot\omega}\overline{D(-\omega)}\,d\omega\). On \(q\ne0\) write
\[
    q=|q|e^{it},\qquad q_Z=\partial_\nu Z=i b\bar q,\quad b\text{ real}.
\]
If **either** index of the real Hessian is finite, then on every regular phase patch \(b=b(t)\) locally. Its derivative has a fixed weak sign, nonnegative for finite negative index and nonpositive for finite positive index. On each regular level of the phase, including any closed regular component, the form
\[
     \int \left(|w'|^2+(C^2-\tfrac14\kappa_3^2-k^2)|w|^2\right)\,ds
          \ \ge\ 0                                                   \tag{400.1}
\]
must be nonnegative on all smooth real test functions compactly supported on that level. Here the curves lie in \(\{q\ne0,\ dt\ne0\}\), \(s\) is arclength and the notation is that of Proposition 399. A negative test gives both infinite indices at a stationary mismatch. No extra observation on either wall enters the test.

## proof

Use the material-outward normal, so that the far field of an outgoing solution with Dirichlet data \(g\) on \(\Sigma\) is \(\int_\Sigma g q_A^{-\theta}\,dS\) in direction \(\theta\), by Green reciprocity with the total from direction \(-\theta\). Differentiation of the zero trace on the straight graph of speed \(h\) gives outgoing first and second derivative traces
\[
          -h q,\qquad 2h\Lambda(h q)+H h^2 q .
\]
Indeed \(\partial_\nu^2 U_A=-Hq\) on the wall. These differentiations follow by pulling the exterior problem back by a collar displacement on a fixed bounded truncation with the exact outer radiation operator, differentiating its invertible form, and applying smooth interior and boundary estimates. In particular \(J'/2=-\int h\Re(q q_Z)\), proving the multiplier equation above. Neither \(b\) nor the local phase \(t\) can be constant on an open patch. A constant \(b\) gives equality \(Z=i b\overline{U_A}\) by zero Cauchy difference in the connected own exterior. The left side decays as \(O(1/|x|)\) since \(D\) is smooth, whereas the plane part of the right side forces \(b=0\). An entire outgoing incident must be zero, hence \(D=0\) by Fourier uniqueness. A constant \(t\) would make a real quadrature of \(U_A\) vanish by the same argument, impossible at infinity.

With \(c=|q|h\) on a patch, up to a smooth quadratic kernel the Hessian divided by two is
\[
 Q(c)=2\Im\int b\, c e^{-it}T(e^{it}c)\,dS
   =\iint c(x)c(y) (b(x)-b(y))\sin(t(y)-t(x)) T(x,y)\,dS_xdS_y .
\]
Here the norm of the first far derivative has smooth kernel, \(H h^2 q\) gives zero real pairing, and the imaginary kernel of \(\Lambda\) is smooth. The leading symbol of \(Q\) at a unit covector \(\xi\) is
\(db(l_\xi)dt(l_\xi)\), where \(l_\xi\) is a unit tangent perpendicular to \(\xi\). In fact freezing local coordinates, the Taylor difference gives minus the product of the two linear increments, hence the contraction of \(\partial_\xi^2|\xi|\) with \(db,dt\). This also follows by differentiating the leading local expansion of Proposition 399 twice in the components of a linear phase, as each increment differentiates that expansion once. Higher Taylor terms are lower order. In an open set of strict sign, real high-frequency packets with disjoint spatial cutoffs give arbitrarily large subspaces of that sign, since separated kernels are smooth. Thus the indicated sign must hold for all directions if the opposite index is finite. On \(dt\ne0\) this forces \(db=b' dt\) with the asserted sign and dependence, in agreement with the leading-order test of native records 72-U2B2–3.

Now take a small regular band of levels and \(c=a\cos(\lambda t)\), where \(a\) is a real smooth amplitude with compact support in that band. The scalar \(b=b(t)\) is single-valued on the band if the levels in it are connected, by constancy along levels. We claim
\[
             Q(c)=\lambda^{-3}\frac12
        \int_\Sigma b'(t)
          \left\{r^2|\partial_l(a/r)|^2+
           (C^2-\tfrac14\kappa_3^2-k^2)a^2\right\}\frac{dS}{r}
            +o(\lambda^{-3}).                                      \tag{400.2}
\]
To verify it, the sum-phase part of the cosine product is negligible to every order, by the local operator expansion and integration by parts with \(dt\ne0\). For the difference-phase part put \(\delta=t(y)-t(x)\). Taylor expansion gives
\[
     (b(x)-b(y))\sin\delta=-b'(t(x))\delta^2+O(\delta^3).
\]
A power \(\delta^j\) in the pairing with \(e^{i\lambda\delta}\) differentiates the polarized expansion \(j\) times with the factor \(i^{-j}\). For \(j\ge 2\) the terms of degrees 1 and 0 disappear, so \(j\ge3\) has order at most \(\lambda^{-4}\). For a smooth coefficient depending on both \(x,y\) the same estimate follows by cutting off on a product chart and expanding that coefficient in a smooth double Fourier series. The bounds in the expansion for each fixed order involve only finitely many amplitude seminorms, so the rapidly decaying coefficients allow summation. Disjoint charts off the diagonal give negligible terms by integration by parts. The degree-two term therefore contributes half the real second derivative of the polarized pairing for \(b'a,a\). By (399.1) and \(\partial_l b'=0\), this is (400.2). The discarded smooth quadratic kernels are also negligible.

Use \(a=r w\) and \(dS=dt\,ds/r\). If a test on one level has strictly negative energy, extend it smoothly to nearby levels in a product neighborhood of a compact arc or a whole closed regular component. It stays strictly negative. The function \(b'\) cannot vanish on an interval by the constant-multiplier argument. Localize the extended test smoothly in \(t\) on as many disjoint strict-sign subintervals as desired. Formula (400.2) and the smoothness off the diagonal produce arbitrarily many directions of the excluded sign, contradicting finiteness of that index. This proves (400.1) in both cases. The argument applies to either choice of the independently moving body and does not equate the two fields anywhere in a hidden common component.

# Proposition 401. A line field on the entire regularizable part of a physical wall

## statement

Use the stationary mismatch of Proposition 400 with at least one Hessian index finite. On every open subset of the wall where the projective pressure \([q]\in\mathbb{RP}^1\) on \(q\ne0\) has a smooth extension, inequality (400.1) holds on **every** regular level of this extension, including across its pressure zeros. The tangent lines to the levels have a unique continuous extension even across all critical points of that smooth projective map.

Consequently a stationary mismatch on a wall of genus different from one has both indices infinite if the projective pressure extends smoothly everywhere. This includes any nowhere-zero \(q\). On any wall an isolated strict phase extremum at a nonzero pressure also suffices for both infinite indices. These assertions concern the full angular objective at one prescribed plane and make no condition on the rival. In particular a local minimum meeting either sufficient condition forces exact full agreement.

## proof

We first recall a finite order fact and give details to avoid any analyticity assumption on the wall. At every point a nontrivial real Dirichlet Helmholtz solution on a smooth boundary patch has a nonflat conormal, provided its germ in the fluid is nonzero. Otherwise differentiating the equation in normal coordinates with the zero Dirichlet trace recursively makes every jet of the field zero there. Lift it to a harmonic function by multiplication by \(e^{kx_4}\). In normal coordinates with orthonormal initial frame the divergence-form coefficient is the volume density times the inverse metric, with zero mixed normal terms. Extend the coefficients evenly and the solution oddly in normal distance. This gives a weak solution \(u\) with Lipschitz real symmetric elliptic matrix \(M=I+O(|x|)\) in a full ball in dimension \(m=4\). The fluxes agree across the plane. A flat germ would have arbitrarily high power decay.

For completeness set \(\mu=\omega\cdot M\omega,\ \omega=x/|x|,\ X=Mx/\mu\). Then \(X=x+O(|x|^2),\ \nabla X=I+O(|x|)\) and \(\nabla\mu=O(1)\). Write
\[
 H(\rho)=\int_{\partial B_\rho}\mu u^2,\qquad
 I(\rho)=\int_{B_\rho}\nabla u\cdot M\nabla u
           =\int_{\partial B_\rho} u\,g,\quad g=\omega\cdot M\nabla u .
\]
Both quantities are positive for small positive radii by nontriviality and zero center value. At almost every radius
\[
 H'=\left((m-1)/\rho+O(1)\right)H+2 I,\qquad
 I'=\left((m-2)/\rho+O(1)\right)I+2\int_{\partial B_\rho}g^2/\mu.
\]
Indeed the difference between \(\mu\partial_\rho u\) and \(g\) is a tangential derivative with coefficient \(O(\rho)\) of bounded tangential divergence, so tangential integration by parts gives the first error. For the second, integrate the divergence of
\(X(\nabla u\cdot M\nabla u)-2(X\cdot\nabla u)M\nabla u\).
The second derivatives cancel, leaving \((m-2)\nabla u\cdot M\nabla u+O(\rho)|\nabla u|^2\), and on the sphere \(X\cdot\omega=\rho,\ X\cdot\nabla u=\rho g/\mu\). The piecewise smooth calculation has equal interface traces. Cauchy–Schwarz gives \((\log(\rho I/H))'\ge -O(1)\), so \(\rho I/H\) is bounded from above at smaller radii. The first formula now bounds \(H\) below by a positive power times a positive constant, a contradiction. This proves the finite order fact, also used in native 71-VPF4.

Take a compact regular level arc or circle of the extended phase with a small product band around it. Use an angle branch \(t\) and write \(q=e^{it}\alpha,\ q_Z=i e^{-it}\gamma\), where \(\alpha,\gamma\) are real smooth, by stationarity and density of \(q\ne0\). Each zero of \(\alpha\) has finite order by the preceding fact. In the band, for almost every \(t\), every zero of \(\alpha\) on that level has finite order **along** the level. Indeed, in local product coordinates \((t,s)\) consider the least \(p\) such that some \(\partial_t^p\partial_s^j\alpha\ne0\) at the point. If \(\alpha\) is flat along the level, \(p\ge1\). For the least corresponding \(j\), the function \(\partial_t^{p-1}\partial_s^j\alpha\) vanishes, has nonzero \(t\)-derivative and zero \(s\)-derivative. Its smooth zero curve therefore has a critical point of \(t\), excluded by Sard on the countable collection of such regular zero curves of partial derivatives in a countable atlas.

On each such level \(b=\gamma/\alpha\) is constant between adjacent zeros by Proposition 400. The constants agree across any finite-order zero by differentiating the equality \(\gamma=b\alpha\) along the level to that order from both sides. Thus on a compact connected level segment or circle the constant is common. Near such a level choose a smooth transversal with \(\alpha\ne0\). The quotient on it defines a smooth \(b(t)\), and \(\gamma=b(t)\alpha\) throughout the smaller product band by density of good levels. It has the sign restriction on \(b'\) and no constant interval by Proposition 400.

The Hessian test is still valid there with arbitrary real input \(c=\alpha h\) in the closure. Indeed the entire quadratic form uses \(h\) only through \(h q,h q_Z\) after the mean curvature term vanishes. The remaining nonsmooth kernel has the two vanishing differences in Proposition 400 and acts boundedly on \(L^2\), as an operator of order \(-1\) (equivalently its local singularity is bounded by \(C/|x-y|\) on the surface). The far derivative and radiation terms act by smooth kernels in \(c\). For each smooth compactly supported \(c\), take \(h=c\alpha/(\alpha^2+\epsilon^2)\). Then \(\alpha h\to c\) in \(L^2\), since the zero set has area zero by the finite-order argument. Every strictly definite finite-dimensional test obtained with arbitrary \(c\) therefore transfers to genuine smooth speeds. A negative curve test persists on a band of levels, so one can work about a good level there and repeat (400.2). This proves (400.1) on every regular level of the smooth projective extension.

To extend the tangent lines, work inside a small disk on which the projective map is smooth with a real angle lift. Its regular points are dense by Cauchy uniqueness for each fixed real quadrature. Points on levels of regular values are also dense among the regular points by Sard and the submersion property. For such a point in a smaller disk follow the level at unit speed in both directions. There is a common positive time interval \([-2L,2L]\) on which this can be done inside the disk, allowing repeated turns on a closed component. Indeed escape to the edge costs a fixed positive distance and the level has no critical point there. For a short closed component test (400.1) with the constant one to obtain \(\int\kappa_3^2\le4\|C\|_\infty^2\,\mathrm{length}\), using the bound for the shape operator on the disk. This also bounds the integral on a fixed length of a repeated parametrization, by counting periods. For components with period exceeding \(4L\), or open components, a fixed arclength cutoff supported on \((-2L,2L)\), equal to one on \([-L,L]\), gives the same uniform boundedness of \(\int_{-L}^L\kappa_3^2\) by (400.1).

Consequently these unit-speed arcs are precompact in \(C^1([-L,L])\) by the integral bound on their second derivatives and Cauchy–Schwarz. Two possible limiting tangent lines at the same point cannot be transverse. Otherwise the two limiting arcs cross transversely in a surface chart, and nearby actual arcs would also cross transversely, impossible for regular levels of the same function. Thus every limit gives the same line, and sequential compactness gives a continuous extension, agreeing on chart overlaps by density. On a closed orientable surface the double cover of choices of unit vector of a line field has a nowhere-zero tangent vector, hence zero Euler characteristic by the index formula. This forces the original surface to have zero Euler characteristic, proving the genus assertion.

Finally near an isolated strict maximum or minimum, choose shrinking disks with a strict value gap on each boundary. Between the corresponding values choose regular levels enclosing the extremum inside each disk. A smooth closed curve of length \(L_1\) in a ball of radius \(\epsilon\) satisfies \(L_1\le\epsilon \sqrt{L_1\int\kappa_3^2\,ds}\) by integrating by parts against the centered position. This contradicts the constant test in (400.1) since the wall shape operator stays bounded. This last obstruction is local and needs no extension outside the disk.

# Proposition 402. Anisotropic testing at a critical pressure phase of any finite order

## statement

In Proposition 400, at a stationary mismatch of finite index on either side, both \(dt\) and \(db\) are nowhere zero on \(\{q\ne0\}\). In particular, if the true pressure of \(A\) has no zeros, **every** stationary mismatch against **any** \(B\) has infinite positive and negative indices. The same conclusion holds if the true pressure has any critical phase point at nonzero pressure. Together with Proposition 401 this leaves no exception for a critical curve with arbitrarily high finite-order transverse degeneracy in the nonzero-pressure region.

## proof

Suppose one index finite. Fix a point of \(q\ne0\) as origin of a smooth orthonormal-at-zero chart and use a real branch \(t\). The first nonconstant Taylor terms \(P_m\) of \(t\) and \(R_n\) of \(b\) exist. Indeed, infinite flatness of the former would make the conormal of the quadrature \(\Im(e^{-it(0)}U_A)\) flat. Infinite flatness of the latter would make the conormal of \(Z-i b(0)\bar U_A\) flat. Both fields have zero Dirichlet data and nonzero germs by the argument in Proposition 400. Apply the finite order proof in Proposition 401.

The limiting line of Proposition 401 is perpendicular to \(\nabla P_m(v)\) for every \(v\) for which this gradient is nonzero, by approaching along the ray in direction \(v\). Thus \(P_m\) is a power of a single transverse coordinate \(s\), times a nonzero constant. The same is true for \(R_n\) with the **same** coordinate, since \(db\) and \(dt\) are parallel at regular points. This follows first on the open set where both leading gradients are nonzero and then polynomially. Write \((s,u)\) for orthonormal coordinates with \(u\) in the limiting line.

For clarity we give the kernel and scaling details. In wall coordinates the real symmetric operator \(T\) of Proposition 399 has leading off-diagonal kernel relative to surface area
\[
       -\frac{1}{2\pi |x-y|_{g(x)}^3}+O(|x-y|^{-2})
\]
near the diagonal, using the frozen metric for coordinate differences. One way to obtain precisely the needed estimate is to apply the collar construction to cut-off linear phases \(x\cdot\eta\), \(|\eta|=1\), in a chart with input cutoff one on the smaller chart. Removing the phase gives the leading multiplier \(|\xi|_{g^{-1}(x)}\), \(\xi=\lambda\eta\). The remainder is bounded with \(\xi\)-derivatives of order \(j\) bounded by \(C_j(1+|\xi|)^{-j}\) at high frequency. Indeed the profiles depend smoothly on \(\eta\), and the fixed-parameter error estimates in Proposition 399 hold after arbitrarily many fixed angular derivatives by taking additional profiles to absorb the polynomial losses. Fourier inversion of this localized operator on a general test is legitimate by rapid Fourier decay. On each frequency annulus of radius \(2^h\) the remainder kernel is bounded by \(C_N 2^{2h}(1+2^h|x-y|)^{-N}\) by integration by parts, giving the stated error on summation. The leading kernel follows by differentiating the flat Poisson kernel \(n/(2\pi(n^2+|x-y|^2)^{3/2})\) with minus sign at zero and changing orthonormal coordinates. The two vanishing differences in \(Q\) remove the diagonal finite part. Equivalently the kernel after multiplication is the ordinary locally integrable one, by the same dyadic bound with \(2^{3h}\) in place of \(2^{2h}\) and two powers of distance gained.

Test \(Q\) with \(c_\epsilon(x)=\epsilon^{-2}c(x/\epsilon)\) in this chart, with \(c\) real smooth compactly supported and all planar moments through degree \(m+n\) zero. Multiply by \(\epsilon^{3-m-n}\). The limit of the Hessian divided by two is a nonzero real multiple of the form
\[
  \iint c(s,u)c(t,v)
       \frac{(s^m-t^m)(s^n-t^n)}{((s-t)^2+(u-v)^2)^{3/2}}\,
                  ds\,du\,dt\,dv .                                \tag{402.1}
\]
Here \(t\) in the integral denotes a copy of \(s\). Taylor expansion of the normalized differences is uniform in \(C^1\) on fixed compact sets and the two increments give an integrable inverse-distance majorant. Chart area factors tend to one. The smooth remaining kernels, including that of the first far-derivative norm, contribute zero by Taylor expansion and the vanishing moments. These limits are simultaneous on any fixed finite-dimensional test space.

If \(m+n>2\) we show (402.1) has arbitrarily many signs of either kind, even with the moments imposed. Use
\[
     c(s,u)=f(s)L^{-1/2}\psi(u/L),
\]
taking \(\psi\) in an arbitrary finite orthonormal family of real smooth compactly supported functions on the line with moments through \(m+n\) zero. As \(L\to\infty\), the matrix of (402.1) tends to the identity times
\[
      2\int f(s) f(t)\,
      \frac{(s^m-t^m)(s^n-t^n)}{(s-t)^2}\,ds\,dt .
\]
Indeed for each fixed offset \(u-v\) the translated inner products tend to the ordinary ones and are bounded by one. Integration of the transverse kernel gives \(2/(s-t)^2\), with the numerator cancelling the singularity. The quotient is polynomial. On the two points \(0,1\) its matrix has entries \(0,1,1,mn\) in row order, and hence is indefinite. Smooth approximations of linear combinations of these two point masses give each strict sign. First fix a sufficiently large \(L\) for the chosen dimension and sign, then take \(\epsilon\) small. Each resulting test is realized by the smooth normal speed \(c_\epsilon/|q|\). Both indices are infinite, a contradiction. Thus \(m=n=1\).

If \(q\) never vanishes, \(b=q_Z/(i\bar q)\) is a real smooth function on the entire compact surface, so it necessarily has a critical point. This proves the last assertions.

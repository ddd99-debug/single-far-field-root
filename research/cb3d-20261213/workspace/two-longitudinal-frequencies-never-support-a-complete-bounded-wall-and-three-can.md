# Two longitudinal frequencies cannot support a complete bounded zero wall

## Statement

Fix \(k>0\), a real unit axis \(e\), and two real numbers \(b_1,b_2\), possibly equal or opposite. Suppose an entire Helmholtz field \(H\) in \(\mathbb R^3\) satisfies
\[
       (\partial_e-i b_1)(\partial_e-i b_2)H=0 .                    \tag{1}
\]
If \(H\) vanishes on the entire smooth boundary of a nonempty bounded open solid, then \(H=0\). The boundary may have arbitrary topology. In particular, for every original three-dimensional sound-soft obstacle, its physical far-field map is injective on the vector space of distributional incidences
\[
 H_h(x)=\langle h(\omega),e^{ik\omega\cdot x}\rangle,\qquad
          (k\omega\cdot e-b_1)(k\omega\cdot e-b_2)h=0 .             \tag{2}
\]
For measures the latter condition just restricts the angular support to the two latitudes. For higher-order distributions it is the stated multiplication identity. This includes arbitrary azimuthal dependence and the symmetric pair of latitudes. The repeated root allows the corresponding generalized longitudinal solution.

The count of two is sharp. At every \(k>0\) there exists a positive finite atomic angular measure supported on three latitudes about \(e\) whose real entire incident field vanishes on the complete walls of infinitely many disjoint translates of one bounded real analytic solid diffeomorphic to a ball. For this coherent illumination those obstacles all have zero outgoing field. For any original prescribed single unit plane, every two distinct translates in this family have different full complex columns.

Here is a consequence for pairs in the original three-dimensional CB class. Write \(E\) for the unbounded common fluid, and let \(W\) be any nonempty component of \(G_A\setminus\bar E\) or \(G_B\setminus\bar E\). If a complex vector space \(L\) of angular distributions satisfying (2) gives matching complete far fields of \(A,B\) for every one of its members, then
\[
             2\dim_{\mathbb C} L
                      \ \le\ \dim_{\mathbb C}\ker(-\Delta_{D,W}-k^2).
                                                                         \tag{3}
\]
No condition separates the spectral support of \(L\) from its antipodal image. More generally, for a finite set \(T\) of distinct real matched plane directions, the right hand side is at least \(2|T|\) provided \(T\cap(-T)\) is contained in two latitudes for some axis. Only this overlap needs the latitude condition. In particular it suffices that \(T\) contain at most three antipodal pairs; the other directions are unrestricted. The bound also applies to a single preassigned direction. This last conclusion for a singleton was already known. The original pair need not be nested, and bounded components of its joint fluid are allowed.

## Proof

Choose coordinates \(x=(s,t,z)\) with \(z\) in direction \(e\). If the roots differ, write globally
\[
 H(s,t,z)=A(s,t)e^{ib_1z}+B(s,t)e^{ib_2z}.
\]
For a repeated root replace the second basis function by \(z e^{ib_1 z}\). The coefficients are real analytic in \((s,t)\), since they are linear combinations of the two Cauchy data at \(z=0\). The Wronskian of the two basis functions never vanishes at a real height in either case. Assume \(H\ne0\).

Slice the compact smooth wall by a plane \(t=t_0\) crossing the open solid. Choose the slice a regular value of the height restricted to the wall, by Sard's theorem. We can at the same time require that \(A(s,t_0),B(s,t_0)\) are not both identically zero as functions of \(s\). Indeed fix an \(s\) for which at least one coefficient is not identically zero in \(t\); its exceptional zeros in \(t\) are discrete. The projection of the open solid onto the height axis contains an interval. The slice of the wall is a nonempty compact one-dimensional submanifold without boundary and contains a smooth embedded closed curve \(\gamma\). On a bounded interval with the full horizontal projection of \(\gamma\) in its interior, factor the finitely many simultaneous real zeros of \(A(s,t_0),B(s,t_0)\) out of both functions, to their common minimum orders. This works if one coefficient vanishes identically by taking the orders of the other. After division the two analytic coefficients have no common zero on the horizontal projection. Call the resulting separated function of \((s,z)\) \(J\). At every zero of \(J\) on this strip one has \(J_z\ne0\), by the nonvanishing Wronskian. At all curve points whose abscissae avoid the removed finite set, \(J\) vanishes on an open subarc by the original wall condition.

The abscissa is nonconstant on the closed embedded curve: a line contains no embedded circle. Take a sequence of its points with nonexceptional abscissae strictly tending to the maximal abscissa. Along a subsequence they converge on the curve to a maximum point. Parametrize its local arc smoothly by arclength. At the chosen points both \(J=0\) and \(J_s s'+J_z z'=0\). Passing to the limit gives these identities at the maximum. There \(s'=0,\ |z'|=1\), a contradiction. This also handles a vertical segment of extrema and singular zeros of the original field. The proof needs the complete compact wall; \(\sin(bz)\) can certainly vanish on a whole unbounded plane. Formula (2) implies (1) by differentiation, and the Fourier transform of a compactly supported distribution is injective. If an incidence has zero scattered far field, Rellich gives zero scattered field in the connected exterior and the incidence has zero Dirichlet trace on the whole wall. This proves the injectivity assertion.

### Three latitudes

Let \(j_{0,1}\) and \(j_{1,1}\) be the first positive zeros of the ordinary Bessel functions \(J_0,J_1\), respectively. Choose \(\kappa<k\) so close to \(k\) that \(k j_{0,1}/\kappa<j_{1,1}\), and put \(b=(k^2-\kappa^2)^{1/2}>0,\ R=j_{0,1}/\kappa\). In cylindrical coordinates with axis \(e\) consider
\[
       H_0(r,z)=J_0(kr)+a J_0(\kappa r)\cos(bz),\qquad a>1.          \tag{4}
\]
These terms are the averages of unit planes on the equator and on the two latitudes of longitudinal wave numbers \(\pm b\), with total masses \(1,a/2,a/2\). They solve Helmholtz with the single fixed \(k\). On \(0<r<R\) the quotient \(m(r)=J_0(kr)/J_0(\kappa r)\) decreases strictly from 1 to \(-\infty\). Before the numerator's first zero, differentiation of the radial Bessel equations gives
\[
 r[(J_0(kr))'J_0(\kappa r)-J_0(kr)(J_0(\kappa r))']
       =-(k^2-\kappa^2)\int_0^r tJ_0(kt)J_0(\kappa t)\,dt<0 .
\]
After the first numerator zero, that numerator is negative and decreasing and the denominator is positive and decreasing; the derivative of the quotient is still negative. These sign properties follow from \(J_0'=-J_1\) and the choices of radii.

The positive component about the origin has, inside this strip, the description
\[
 |z|<b^{-1}\arccos(-1/a),\qquad m(r)>-a\cos(bz).
\]
Here the component is the one in the period containing \(z=0\); the strict upper bound on \(|z|\) selects it. It is bounded by a single surface of revolution with smoothly closing poles on the axis. Indeed at a positive radius the radial derivative on the zero surface is \(J_0(\kappa r)m'(r)\ne0\). At the two axis points the \(z\)-derivative is nonzero and \(J_0(kr)\), \(J_0(\kappa r)\) are analytic functions of \(r^2\). Each cross-section between the poles is a disk, and the zero surface is an embedded analytic sphere. It bounds a ball-like solid, for example by the smooth Schoenflies theorem in three dimensions. The level surface is regular, so on a small fixed tubular collar it persists as a closed normal graph under any sufficiently small real \(C^1\) perturbation of the field on that collar.

Replace each circular average by the positive equally spaced quadrature with an even number of azimuths, choosing the grids in antipodal pairs on the three latitudes. The resulting plane polynomial is real and converges on each compact together with its first derivatives to (4), by uniform Riemann sums on these compact parameter families. For a sufficiently fine finite grid its exact zero set therefore includes a closed smooth normal graph over that sphere, and this graph is real analytic by the implicit function theorem. Translation through \(2\pi/b\) in the \(e\) direction fixes the entire plane polynomial. The original polar extent is strictly less than one period, so a small enough graph and all its period translates are disjoint. Their zero traces give zero scattered field for this atomic incidence. For a coefficient-one plane in any prescribed direction \(d\), the true single-body column is nonzero (otherwise the plane would vanish on the wall). Translating by a nonzero period vector \(v\) multiplies it by \(e^{ik(d-\theta)\cdot v}\). That multiplier cannot equal one on an open set of observation directions. Analyticity of the nonzero column proves the claimed distinctness for the original data.

### An eigenspace count with overlapping antipodes

For each \(h\) giving matching columns let \(U_h\) be the true total in the own fluid \(G_j\) on whose side \(W\) is taken. Its restriction lies in the complex Dirichlet eigenspace of \(W\). In fact equality of the outgoing fields on \(E\) follows from Rellich and continuation, and every point of \(\partial W\) is on the own wall or on the boundary of \(E\) on the other wall. The continuous total is zero on both types of points. It is smooth up to its own smooth wall, and hence has bounded local gradients on the bounded \(W\). On \(W\), truncate each real quadrature by \(\operatorname{sgn}(v)(|v|-\delta)_+\). These functions have compact support in \(W\), belong to \(H^1_0(W)\), and converge in \(H^1(W)\) by the Sobolev chain rule and vanishing of the gradient almost everywhere on a level set. This justifies the Dirichlet assertion without a regular seam assumption. Since Helmholtz has real coefficients, \(\bar U_h|_W\) is also a Dirichlet eigenfunction.

Take linearly independent \(h_1,\ldots,h_N\) in \(L\). A complex dependence among the \(2N\) restricted fields and conjugates gives \(U_h+\overline{U_g}=0\) on \(W\) with \(h,g\) in their complex span; continuation gives this identity in the whole connected own exterior. Write \(U_h=H_h+s_h\) with \(s_h\) outgoing and define \(Jh\) by \(H_{Jh}=\bar H_h\) (conjugation and antipodal pushforward). Then in the far exterior
\[
             H_{h+Jg}=-s_h-\bar s_g.                                 \tag{5}
\]
The angular distribution on the left must be smooth. To see this directly, choose centered real orthonormal spherical harmonics. In degree \(\ell\) and order \(m\) the radial coefficient of \(H_t\) is \(4\pi i^\ell j_\ell(kr)t_{\ell m}\) for an arbitrary angular distribution \(t\). For a fixed \(\ell,m\), compare the coefficient of the incoming \(r^{-1}e^{-ikr}\) radial term on the two sides of (5). The \(j_\ell\) expansion gives a nonzero constant depending on \(k\), times a unit-modulus factor in \(\ell\), times \(t_{\ell m}\); on the right only the conjugate scattered field contributes, with the rapidly decreasing coefficients of its smooth far field. Thus \(t_{\ell m}\) decreases faster than every power, proving smoothness. Here \(h+Jg\) is supported on a union of at most four latitudes, which has surface area zero. Consequently \(h+Jg=0\). Then \(s_h=-\bar s_g\) is both outgoing and incoming and hence zero by its spherical expansion. Both instances of (2) now give \(h=g=0\) by the first part. This proves independence and (3).

For ordinary plane atoms in a finite set \(T\) the same argument yields \(h+Jg=0\) because the support of that sum is finite. The coefficients of both \(h\) and \(g\) must then lie on \(T\cap(-T)\). If this overlap is on two latitudes, injectivity on (2) again forces both to be zero. Finally, for three representatives \(u_1,u_2,u_3\) of antipodal pairs there is a unit \(e\) orthogonal to both \(u_1-u_2\) and \(u_1-u_3\). The representatives then lie on one latitude and their negatives on its opposite. The same applies to fewer representatives. All these arguments use genuine scattering fields and permit hidden joint fluid.

The earlier vertical-root result in archived Git blob 40b69059f72237da6ce0ab95ca5c4cc4ac57a542, section VF, uses a local height-maximum argument and assumes \(b_1+b_2\ne0\). The global slicing above includes \(b_1=-b_2\), including the repeated zero. The earlier disjoint-support multiplicity bound in plane-column-local-multiplicity.md assumes the selected directions and their negative conjugates are disjoint; the non-scattering exclusion is what permits overlapped supports in (3).


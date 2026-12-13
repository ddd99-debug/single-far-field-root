# Two closed nonspherical grazing walls calibrated to one plane near each wall

## Statement

Fix \(k>0\) and \(d\in S^2\). For all sufficiently large integer angular orders \(m\), there are smooth finite angular densities, giving incident fields \(I_m\), and strictly nested real-analytic nonspherical original solids \(A_m\Subset B_m\), with these properties.

* \(0\in\partial A_m\), \(I_m(0)=1\), and \(I_m\to e^{ikd\cdot x}\) in \(C^\infty_{\rm loc}(\mathbb R^3)\). For each \(m\) the two actual complete complex far fields for \(I_m\) are exactly equal and nonzero. The fields obey full-space outgoing radiation. The only angular degrees about a specified moving center are \(m\) and \(m+2\), allowing a zero coefficient in one part of the decomposition.
* For a fixed \(e\perp d\) there are \(L_m>0\) with \(L_m e\in\partial B_m\), \(kL_m\asymp m^{1/4}\) and \(I_m(L_me+x)\to e^{ikd\cdot x}\) in \(C^\infty_{\rm loc}\). In the frames centered at these two wall points the corresponding walls converge smoothly locally to the common tangent plane \(x\cdot e=0\). The incident waves reproduce the same unit plane locally on both actual walls. In the middle of the comparison shell there are points \(t_me\) with \(t_m/L_m\to1/2\) where \(I_m(t_me)\to-1\).
* The diameters of both solids are asymptotic to \(2m/k\), their wall clearance is comparable to \(m^{1/4}/k\), and their angular measures have total variation at least \(c m^{1/4}\) for large \(m\). The inner body limits locally to a half-space. The outer body contains every fixed compact set eventually in the inner-wall frame.

At finite \(m\) the angular law has a smooth density. There is no bounded pair of physical obstacles in the above geometric limit. More generally a nonzero exact Dirichlet shell field of azimuthal order \(m\) at fixed \(k\), on any shell between solids invariant under rotations about its azimuthal axis, requires outer diameter strictly greater than \(2|m|/k\).

## Proof

Throughout the construction the original angular order \(m\) exceeds a fixed absolute threshold. First use \(k=1\), \(e=e_1\), \(d=e_2\); the rotation axis will be parallel to \(e_3\). Write \(j_\ell,n_\ell,h_\ell=j_\ell+i n_\ell\) for the spherical Bessel, Neumann and outgoing Hankel functions. The scalar
\[
                Y_m(\theta,\phi)=(\sin\theta\,e^{i\phi})^m
\]
is a spherical harmonic of degree and azimuthal order \(m\). Introduce \(g(r)=rj_m(r)\) and \(q(r)=1-m(m+1)/r^2\); its radial equation is \(g''+qg=0\). On \([m+\sqrt m,m+2\sqrt m]\), \(q\asymp m^{-1/2}>0\). Sturm comparison with the constant lower bound for \(q\) gives two consecutive zeros of \(g\) in this interval for large \(m\), since its length \(\sqrt m\) dominates the comparison zero spacing \(C m^{1/4}\). Choose a point \(a=a_m\) between those zeros with \(g'(a)=0\); \(g(a)\ne0\). Set \(\lambda_m=\sqrt{q(a)}\asymp m^{-1/4}\).

Center polar coordinates temporarily at \(c=-ae_1\). An entire regular incident and its actual Dirichlet total for the ball of radius \(a\) are
\[
 I_m^0(x)=Y_m(\theta,\phi)\frac{j_m(r)}{j_m(a)},\qquad
 U_m^0(x)=Y_m(\theta,\phi)
       \left[\frac{j_m(r)}{j_m(a)}-\frac{h_m(r)}{h_m(a)}\right].           \tag{1}
\]
The scattered summand is outgoing and has a nonzero order-\(m\) far coefficient. The radial bracket vanishes simply at \(a\), by the \(j_m,n_m\) Wronskian. Write it as \(\gamma_m\varrho_m(r)\), with \(\gamma_m\ne0\) and \(\varrho_m\) the real radial solution with \(\varrho_m(a)=0,\ \varrho_m'(a)=1\).

Use the variable \(\tau=\lambda_m(r-a)\). On every bounded \(\tau\)-interval the rescaled equation for \(r\varrho_m\) and \(g\) has coefficient \(q(a+\tau/\lambda_m)/q(a)\to1\) in all smooth norms. Indeed \(q'(r)=O(m^{-1})\) there, and \(q^{(s)}(r)=O_s(m^{-s})\) for \(s\ge1\). Consequently
\[
 \frac{g(a+\tau/\lambda_m)}{g(a)}\longrightarrow\cos\tau,\qquad
 \frac{\lambda_m}{a}(a+\tau/\lambda_m)\varrho_m(a+\tau/\lambda_m)
                         \longrightarrow\sin\tau                          \tag{2}
\]
smoothly on bounded intervals by the ODE and its initial data. Let \(b=b_m\) be the second zero of \(\varrho_m\) strictly above \(a\). Equation (2), including convergence of first derivatives near the simple limiting roots, gives \(\lambda_m(b-a)\to2\pi\), and \(j_m(b)/j_m(a)\to1\). The two spheres of radii \(a,b\) already have the same total field (1).

For fixed \(X\) near the origin, in the inner-wall frame one has \(r=a+X_1+O(a^{-1})\). In the frame translated by \((b-a)e_1\), the same formula uses \(b\) in place of \(a\). On any fixed compact set these expansions hold with all fixed derivatives. In the first frame,
\[
       Y_m=\left(\frac{a+X_1+i X_2}{|ae_1+X|}\right)^m
                    \longrightarrow e^{iX_2}.
\]
Take the logarithm near one: it is \(iX_2/a+O(a^{-2})\) with all fixed derivatives on a fixed compact, and \(m/a\to1\). The same calculation uses \(m/b\to1\) in the second frame. In (2) the two centers have \(\tau=0\) or \(\tau=\lambda_m(b-a)\to2\pi\); bounded physical displacements change \(\tau\) by \(O(\lambda_m)\). Thus \(j_m(r)/j_m(a)\to1\) smoothly locally in both frames; (1) gives the two claimed plane limits. At \(r=a+\pi/\lambda_m\) in the equator along the positive \(e_1\) ray from the moving center, (2) gives the limiting value \(-1\).

**Making both closed walls nonspherical.** The real polynomial
\[
       Q_m(t)=t^2-\frac{1-t^2}{2(m+1)}
\]
has the property that \(Y_m Q_m(\cos\theta)\) is a spherical harmonic of degree \(m+2\). Indeed the homogeneous polynomial \((x_1+i x_2)^m[x_3^2-(x_1^2+x_2^2)/(2(m+1))]\) is harmonic by direct differentiation. Choose a real \(\beta_m\) so that \(g_2=j_{m+2}+\beta_m n_{m+2}\) is nonzero at both \(a\) and \(b\). Each evaluation excludes at most one real value, by the positive-radius Bessel Wronskian. With a nonzero small real \(\epsilon\) take the total
\[
        U_m=U_m^0+\epsilon\gamma_m Y_m Q_m(\cos\theta)\,g_2(r).
\]
Its entire incident is \(I_m^0+\epsilon\gamma_m(1+i\beta_m)Y_m Q_m j_{m+2}(r)\), since \(g_2=(1+i\beta_m)j_{m+2}-i\beta_m h_{m+2}\). The remainder is outgoing with a possible singularity only at the enclosed center. Its nonzero degree-\(m\) far coefficient in (1) is unaffected by adding a different degree.

For each \(m\) the two simple zeros of the real equation
\[
                 \varrho_m(r)+\epsilon Q_m(t)g_2(r)=0,\quad -1\le t\le1
\]
continue to whole real-analytic radial graphs \(r=a_m(t),b_m(t)\) uniformly near \(a,b\), by the implicit function theorem and compactness. Both are nonconstant: a constant root near \(a\) or \(b\) would be a common zero of \(\varrho_m,g_2\) there. They are even in \(t\). Each wall is invariant under axial rotations and equatorial reflection. A sphere with those symmetries must be centered at the polar origin, so neither wall is a sphere. The radial graphs enclose nested ball-type original solids with connected complete walls and exterior. At both poles the angular factor also vanishes, and continuity gives exact zero trace on the complete graphs. Exterior uniqueness identifies the displayed common total on the outer fluid with both actual Dirichlet solutions.

Choose \(\epsilon=\epsilon_m\ne0\) so small that each radial perturbation and its first \(m\) angular derivatives on the sphere are \(<1/m\). Also require \(C^m\) errors in the incident with respect to \(I_m^0\) on the balls of radius \(\log m\) about \(0,(b-a)e_1,(\pi/\lambda_m)e_1\) to be \(<1/m\), and the total variation of the added angular term to be \(<1/m\). These are finite conditions at each \(m\), all continuous at \(\epsilon=0\). Move the common center from \(-ae_1\) to \(-a_m(0)e_1\) so the perturbed inner equatorial point is exactly \(0\). This \(o(1)\) translation introduces only a translation phase of modulus one in each angular density; the previously established local smooth limits hold in the translated frames. The new outer point is \(L_m e_1\) with \(L_m=b_m(0)-a_m(0)=b-a+o(1)\). The midpoint test persists after the same translation. Divide the entire incident, scattered and total fields by the incident value at zero, which tends to one and is nonzero for large \(m\). This gives \(I_m(0)=1\) exactly and preserves all limiting claims and exact matches.

Both diameters are asymptotic to \(2m\). Since both graphs are within \(1/m\) of the reference concentric spheres, the clearance differs from \(b-a\) by \(O(1/m)\). In moving Cartesian coordinates each wall on any fixed tangential disk has a single nearby graph converging in all smooth norms to the plane \(X_1=0\). This follows from the spherical radius tending to infinity and the stipulated angular \(C^m\) radial perturbation. The local body-side conclusions follow as well.

The harmonic plane integral over the unit sphere gives \(4\pi i^\ell j_\ell(r)Y_\ell(\hat x)\) for angular density \(Y_\ell\) of degree \(\ell\). The norm of the unperturbed angular measure is therefore \((4\pi|j_m(a)|)^{-1}\int_{S^2}\sin^m\theta\,dS\). The last integral is at least \(c/\sqrt m\) by restricting to an equatorial strip of angular width \(m^{-1/2}\). In \(r\ge a\), the energy \(g'^2+qg^2\) is nondecreasing since its derivative is \(q'g^2\). Its limit at infinity is one by the fixed-order asymptotics for \(rj_m(r)\) and its derivative. Hence \(|j_m(a)|\le1/(a\lambda_m)=O(m^{-3/4})\). The variation bound \(c m^{1/4}\) survives the perturbation, translation and normalization.

For the general diameter test, separate the phase \(e^{im\phi}\) in cylindrical coordinates around the rotation axis. On the Dirichlet shell the energy identity gives
\[
       k^2\int |u|^2
        =\int \left(|\partial_\rho u|^2+|\partial_z u|^2+
                    \frac{m^2}{\rho^2}|u|^2\right)
        >\frac{m^2}{\rho_{\max}^2}\int|u|^2 .
\]
For strictness, the zero-extended eigenfunction is in \(H^1(\mathbb R^3)\); if its meridional derivatives both vanished in the shell, its extended \(z\)-derivative would be zero everywhere, incompatible with nonzero bounded support. The diameter of the rotational outer body is at least \(2\rho_{\max}\) by its complete rotation orbits. This proves the size restriction independent of the constructed family.

To recover prescribed \(k,d\), take a rotation \(O\) with \(Oe_2=d\) and evaluate the constructed fields at \(kO^\top x\). Map the bodies by \(k^{-1}O\); \(e=Oe_1\). The angular measures are rotated, and the far patterns in the prescribed \(e^{ikr}/(4\pi r)\) convention are \(k^{-1}F_m(O^\top\theta)\). Normalization at zero is unchanged.

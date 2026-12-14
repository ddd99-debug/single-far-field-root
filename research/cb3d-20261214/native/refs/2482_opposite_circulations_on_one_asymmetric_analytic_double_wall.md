# Opposite circulations on one asymmetric analytic double wall

## Statement

Let \(k>0\) and a real unit vector \(d\) be prescribed. Use the original sound-soft problem with unit incident \(p=e^{ikd\cdot x}\) and the outgoing condition. We test a proposed sign argument for strict nesting. If two different solids \(A\Subset B\) with connected smooth complete walls and connected own exteriors give the same complex far field, then the inner total \(u\), restricted to \(W=B\setminus\bar A\), is a nonzero Dirichlet eigenfunction at \(k^2\) by Rellich uniqueness and continuation. There is no reality condition on this mode.

For any such complex shell mode define
\[
 v=u/p,\qquad j=|\nabla v|^2d-2\Re(\overline{\partial_d v}\nabla v),
 \qquad
 {\cal C}_d(u)=\int_W j\cdot\Im(\bar v\nabla v).
\]
The two divergence-free fields \(j\pm 2\nabla\Re v\times\nabla\Im v\) project to the same velocity on the value plane of \(v\). The integral measures their common signed angular motion with weight \(|v|^2\). Both have boundary value \(|\partial_\nu u|^2(d-2(d\cdot\nu)\nu)\). The use of this particular \(v\) in the exterior has a physical motivation. For a true pure-plane total the entire first derivative \(p\nabla v=(\nabla-ikd)u\) is outgoing.

There exist strictly nested bounded open solid tori \(A\Subset B\) with real analytic embedded connected complete boundaries, connected own exteriors and no nonidentity Euclidean isometry preserving the pair, with the following properties.

* The full Dirichlet eigenspace in \(W\) at \(k^2\) has complex dimension exactly two. A basis \(u,\bar u\) satisfies
\[
                     {\cal C}_d(u)<0<{\cal C}_d(\bar u).
\]
Thus even with identical pointwise moduli on both conormals and identical reflected wall currents, either sign occurs. The two real quadratures of each mode are independent.
* No incident plane at that frequency in **any** real direction gives equal far fields for the pair. More precisely the entire space of outgoing single layers generated in \(B\) by the outer conormals of the two-dimensional space contains no such plane on any open subset of \(B\).

The first conclusion tests a sign before imposing plane compatibility. The second explicitly separates this issue from the actual scattering problem. No CB counterexample is asserted.

## Proof

### The signed functional

The equation \(\Delta v+2ik\partial_d v=0\) gives \(\operatorname{div}j=0\) by cancellation of mixed derivatives. The cross product is divergence free and annihilates both components of \(v\). On a wall both gradients are normal. The common complex velocity is \(j\cdot\nabla v=-\overline{\partial_d v}(\nabla v)^2\), with bilinear square. As a check there is a Fourier formula. For \(h=u^2/2\) extended by zero, \(h\in H^2(\mathbb R^3)\) as both value and first derivatives vanish. For the unitary Fourier transform with negative phase one has
\[
 {\cal C}_d(u)=\int (2k-\xi_d)(|\xi|^2-2k\xi_d)|\widehat h(\xi)|^2\,d\xi ,
 \qquad \xi_d=d\cdot\xi.
\]
Indeed, write \(J=\Im(\bar u\nabla u)\),
\(T=(|\nabla u|^2-k^2|u|^2)I-2\Re(\nabla u\otimes\nabla\bar u)\).
Then \(j=Td+2kJ\) and \(\Im(\bar v\nabla v)=J-k|u|^2 d\). Expansion gives
\[
 d\cdot T J=-\Im(\overline{h_d}\Delta h),\qquad
 |u|^2 J_d=2\Im(\bar h h_d),\qquad
 \int_W(2|J|^2-|u|^2 T_{dd})=2\int_W(|\nabla h|^2+|h_d|^2).
\]
For the last equality use \(\Delta|u|^2/2=|\nabla u|^2-k^2|u|^2\) and integration by parts. Plancherel gives the stated expression. The rest of the proof establishes actual signs on modes.

### A slowly varying closed guide

Work first near energy one and set \(d=e_3\). Let \(R\) be rotation about this axis through \(2\pi/3\). Use a smooth embedded closed curve \(\gamma(s)\), of arclength period \(3L\), with \(\gamma(s+L)=R\gamma(s)\) and lying away from the axis. On a subinterval of each period \(L\) of positive length it goes straight in direction \(d\). For instance take an orbit of three off-axis points at height zero, rise vertically by one at each and join each top to the next bottom by the straight segment. The three projected connecting edges form a triangle surrounding the axis. Round corners smoothly in disjoint small balls respecting \(R\), leaving straight middle portions, and use arclength. The curve does not contain the whole rotation orbit of some point on a straight portion. Choose a smooth orthonormal normal frame with the same equivariance. One may parallel transport on a period and insert a rotation in the normal plane of angle linear in arclength to correct the constant rotation mismatch after a period.

Let \(D=\{1/2<|y|<1\}\subset\mathbb R^2\). Write \(A_0=-\Delta_D\) for its Dirichlet operator and \(\mu<\mu_2\) for the first two eigenvalues. The positive \(L^2\)-normalized ground state \(\varphi\) is radial by simplicity. For a positive smooth \(L\)-periodic function \(a\) and a small real parameter \(t\) set
\[
 a_t=(a^{-2}+t)^{-1/2},\quad
 P_t(s)=\sqrt{1-\mu a_t^{-2}},\qquad
 X(s,y)=\varepsilon^{-1}\gamma(s)+a_t(s)N(s)y ,
\]
where \(N\) has the two frame columns. Require \(P_t\) bounded away from zero and \(a_t\) finite and positive uniformly on a fixed small closed \(t\)-interval about zero. For small \(\varepsilon>0\) the tubular map embeds the closed disk bundle of outer radius one in these coordinates, by rescaling and the tubular neighborhood theorem. Take \(B,A\) to be the open disk bundles of respective coordinate radii \(1,1/2\). Their difference has coordinates \(s,y\in D\) with \(s\) periodic as above. Here and below this notation means that only the transverse variable \(y\) lies in \(D\). Each solid has connected exterior by separation for a connected embedded closed surface.

We will isolate a double eigenvalue \(E\to1\) for \(t\) in that interval and obtain a mode whose leading physical profile, up to a constant normalization and with volume measured in \(\varepsilon\,dx\), is
\[
 f_t(s,y)e^{i\phi(s)/\varepsilon},\qquad
 f_t=a_t^{-1} b_t(s)\varphi(y),\qquad
 b_t(s)=C_t P_t(s)^{-1/2},\qquad
 \int_0^{3L} b_t^2\,ds=1.
\]
The leading physical derivative is the transverse derivative of \(f_t\) and the longitudinal multiplier \(iP_t\) along \(T_0=\gamma'\). In this description the phase must use the actual leading energy for periodicity, as specified below. Errors in the profile and its first physical derivatives will be \(o(1)\) in \(L^4(\varepsilon\,dx)\). The wave number in \({\cal C}\) at this step is \(\sqrt E\to1\).

We choose \(a\) now. At leading order the demodulated derivative, with a common phase omitted, is
\[
       g+i f_t Z,\qquad g=a_t^{-2}b_t N\nabla_y\varphi,\qquad
       Z=P_t T_0-d .
\]
For the conjugate mode use \(-P_t\) in \(Z\). The limiting integrand times the volume density \(a_t^2\) is
\[
 a_t^2\{ f_t^2[|g|^2 d\cdot Z-2(g\cdot d)(g\cdot Z)]
                    -f_t^4|Z|^2 d\cdot Z\}.                       \tag{1}
\]
On the vertical straight part, with \(c=P_t\) or \(-P_t\), integration in \(y\) gives
\[
 a_t^{-2} b_t^4 \int_D\varphi^4\,
      (1-c)\big[(1-c)^2-(1-c^2)/3\big].
\]
Indeed \(3\int\varphi^2|\nabla\varphi|^2=\mu\int\varphi^4\).
At \(t=0\) take \(a=a_0\) giving \(P_0=2/3\) on a fixed shorter vertical interval. This contribution is strictly negative for the forward phase and strictly positive for the conjugate. Outside it take \(a=M\) large, except for two very short smooth transitions on each vertical piece with \(a_0\le a\le M\). On the wide part the integral of (1) is \(O(M^{-2})\). On the transitions its density integrated over \(D\) is bounded independent of \(M\) and of the transition lengths. These estimates can all be made after removing the common \(C_t^4\). Choose lengths small and \(M\) large and fix this smooth function. By continuity, after reducing the fixed interval of \(t\), both integrated signs have a uniform strict margin. We next justify the exact spectral assertion.

### Isolating an exact doublet

Use the shrinking parameter interval \(0\le t\le\varepsilon^{1/4}\) inside the fixed interval above. Split the periodic problem under \(s\mapsto s+L\) into multipliers \(1,\zeta,\bar\zeta\), with \(\zeta=e^{2\pi i/3}\). Represent the fields on the fixed full period with these equivariances. The change to \(ds\,dy\) from \(\varepsilon\,dx\) multiplies the field by \(a_t m^{1/2}\), where \(m=1-\varepsilon a_t\kappa\cdot y\) and \(\gamma''=N\kappa\). Put \(H=\varepsilon\partial_s\). In these coordinates the positive Dirichlet operator \(P\) has expansion
\[
 P=P^0+\varepsilon P^1+\varepsilon^2 P^2,\qquad
 P^0=-H^2+(a^{-2}+t)A_0,\qquad \Pi P^1\Pi=0,                     \tag{2}
\]
where \(\Pi\) is the transverse projection onto \(\varphi\). All perturbed coefficients, including their \(t\)-derivatives, are uniformly smooth in the derivatives \(H,\partial_y\) of order at most two. To see the expansion, the form on a transformed test \(w\) is
\[
 \int a_t^2 m\left\{
 m^{-2}|(H-\varepsilon B y\cdot\nabla_y)g_0|^2
                      +a_t^{-2}|\nabla_y g_0|^2\right\}ds\,dy,
 \quad g_0=w/(a_t\sqrt m),\qquad B=(a_t'/a_t)I+N^t N'.
\]
At first order the longitudinal square contributes the curvature term proportional to \(\kappa\cdot y\) and the cross term of \(Hw\) with
\(-[(a_t'/a_t)(1+y\cdot\nabla_y)+(N^t N')y\cdot\nabla_y]w\).
Both have zero compression by radial symmetry and integration by parts in two dimensions. The transverse first correction is an integral of a constant transverse vector against \(\nabla_y |w|^2\), hence zero. This proves (2) by polarization. Derivatives \(H\) falling on smooth coefficients carry a factor \(\varepsilon\); in particular we may use a first-order coefficient in the expansion independent of \(\varepsilon\) when written with the differentiations on the right.

In what follows use norms \(H^m_\varepsilon\) formed with \(H,\partial_y\) and measure \(ds\,dy\). Normalized eigenvectors of energy at most two have uniformly bounded \(H^m_\varepsilon\) norms for every fixed \(m\), by the ordinary local elliptic boundary and interior estimates in coordinates \(s/\varepsilon,y\). Indeed the coefficients are uniformly smooth and elliptic there, the boundary is the fixed smooth transverse boundary, and a cover by unit length intervals with slightly enlarged intervals has bounded overlap. The same coordinates and one-dimensional periodic covering give
\[
 \|w\|_{W^{1,4}_\varepsilon}\le C\varepsilon^{-1/4}\|w\|_{H^2_\varepsilon}.
                                                                    \tag{3}
\]
Use ordinary three-dimensional \(H^2\) embedding on the enlarged intervals, sum fourth powers and bound the sum of squared local energies by the square of their sum. Ordinary Sobolev interpolation also holds uniformly by the same localization.

Choose \(E_0=1+O(\varepsilon)\) so that
\[
 r(s)=\sqrt{E_0-\mu a^{-2}(s)},\qquad
 \int_0^L r(s)\,ds=\varepsilon(2\pi n+2\pi/3)
\]
for an appropriate integer \(n\). The action has derivative in energy bounded above and bounded away from zero near one. With \(\phi' = r\) and \(\phi(0)=0\) set \(w_\pm=C r^{-1/2}e^{\pm i\phi/\varepsilon}\) normalized in \(L^2(0,3L)\). These have multipliers \(\zeta,\bar\zeta\), respectively. Substitution gives residual \(O(\varepsilon^2)\) for \(-H^2+\mu a^{-2}-E_0\). Write \(\lambda(t)=E_0+\mu t\). There is a normalized approximate eigenvector in the \(\zeta\) sector
\[
 w_{\rm app}=w_+\varphi+O(\varepsilon)\quad\text{in every fixed }H^m_\varepsilon,
 \qquad \|(P-\lambda(t)) w_{\rm app}\|_2\le C\varepsilon^2.
\]
Indeed after removing \(e^{i\phi/\varepsilon}\), the order-\(\varepsilon\) error is \(P^1\) applied to \(C r^{-1/2}\varphi\) with each \(H\) replaced by \(ir\), times \(\varepsilon\). Its coefficient \(b\) is smooth, periodic of period \(L\), and perpendicular to \(\varphi\) pointwise in \(s\) by (2). Add
\[
 -\varepsilon e^{i\phi/\varepsilon}(a^{-2}+t)^{-1}(A_0-\mu)^{-1}_{\perp} b .
\]
The transverse Dirichlet inverse on the complement produces a smooth zero-trace amplitude, uniformly with all fixed derivatives by the positive gap and elliptic regularity. The leading conjugated action of \(P^0-\lambda(t)\) is exactly \((a^{-2}+t)(A_0-\mu)\). The remaining errors are \(O(\varepsilon^2)\). Normalization preserves these estimates. Conjugation gives the second approximate mode.

Use the window \(|E-\lambda(t)|<\varepsilon^{3/2}\). For a normalized eigenvector \(w\) in the window, in a fixed multiplier sector, write \(w=g(s)\varphi+w^\perp\). If \(\|w^\perp\|_2\le\eta\) for a sufficiently small fixed \(\eta>0\), then
\[
 \|(-H^2+\mu a^{-2}-E_0)g\|_2\le
 C(\varepsilon\eta^{1/2}+\varepsilon^{3/2}).                         \tag{4}
\]
Indeed the compressed first correction vanishes, and interpolation between orders zero and four bounds \(\|w^\perp\|_{H^2_\varepsilon}\) by \(C\eta^{1/2}\). The scalar estimate (4) forces the \(\zeta\) solution close to the span of \(w_+\), the conjugate sector close to \(w_-\), and excludes the trivial sector. Here are details. The two columns \((w_\pm,Hw_\pm)\) form a uniformly invertible matrix since their determinant is a nonzero constant of modulus \(2C^2\). The coordinates of \((g,Hg)\) in this matrix have \(L^2\) norm bounded and their ordinary \(s\)-derivatives have \(L^2\) norm \(O(\eta^{1/2}+\varepsilon^{1/2})\), by the first order system and the residual divided by \(\varepsilon\). Each coordinate is close uniformly to a constant by integration. Translation through \(L\) multiplies it by the ratio of the assigned multiplier to its column multiplier. Each nonmatching coordinate is therefore uniformly small. For fixed small enough \(\eta\) there can be at most one such vector in an orthonormal list per nontrivial sector, by projection on the one-dimensional span, and none in the trivial sector.

It remains to rule out other eigenvectors in the window for some \(t\). The form is analytic in \(t\) on a common domain with compact resolvent for fixed \(\varepsilon\). Its eigenvalues in each sector are locally Lipschitz by min-max. At a.e. \(t\) choose an orthonormal eigenbasis respecting the eigenvalue derivatives, which are the diagonal entries of the compressed form derivative in a basis diagonalizing that compression. This usual perturbation fact also follows by reducing a finite isolated cluster by its contour projection and differentiating the resulting finite Hermitian matrix. The number of indices that can enter the window anywhere in the interval is \(O(\varepsilon^{-1})\) by uniform quadratic-form comparison with \(-H^2+A_0\) and a bounded additive constant. For each branch in the window, (2) and the form bounds give
\[
 E'(t)-\lambda'(t)\ \ge\ (\mu_2-\mu)\|w^\perp\|_2^2-C\varepsilon .
\]
Thus the derivative difference is strictly positive by a fixed amount for every listed vector with \(\|w^\perp\|_2>\eta\), whereas all the remaining ones together contribute at worst \(-2C\varepsilon\). Clip each ordered eigenvalue difference \(E(t)-\lambda(t)\) to \([-\varepsilon^{3/2},\varepsilon^{3/2}]\). Its derivative a.e. is the derivative difference inside the open window and zero elsewhere. The integral of the sum of clipped derivatives is at most \(O(\varepsilon^{1/2})\) by counting indices. Consequently there must be a parameter in the interval of length \(\varepsilon^{1/4}\) with no additional vectors, since otherwise that integral would be bounded below by a positive constant times \(\varepsilon^{1/4}\). Equivalently one may select a differentiability point where the sum is less than the lower bound for one additional vector. The approximate modes force a spectral point within \(C\varepsilon^2\) of \(\lambda(t)\) in each of the two nontrivial sectors. They are conjugate and share one eigenvalue \(E\). Its full multiplicity is exactly two.

The normalized exact eigenvector in the \(\zeta\) sector is, after a phase choice, within \(O(\varepsilon^{1/2})\) of \(w_{\rm app}\) in \(L^2\), by the spectral theorem and the distance to the rest of that sector outside the window. Interpolation with the uniform order-eight bound gives \(O(\varepsilon^{3/8})\) in \(H^2_\varepsilon\), sufficient in (3). The transformation back to the physical field uses uniformly bounded coefficients with bounded scaled derivatives. Its leading phase derivative is \(r\), with \(r-P_t=o(1)\) uniformly since \(t\to0\), and \(C r^{-1/2}-b_t=o(1)\). Multipliers from the actual wave number \(\sqrt E\) likewise tend to those at one. Only the derivative of the phases enters (1), since the phases themselves cancel there. Hölder's inequality for the quartic polynomial now proves both signs for the exact eigenvectors, using the volume weight \(\varepsilon\,dx\) which preserves sign.

### The interior layer, analytic approximation and removal of symmetry

Fix one sufficiently small \(\varepsilon\) and its selected parameter. In the rest of the construction perturbations need only be small for this fixed pair. For a shell eigenfunction \(u\) at energy \(E\) set \(q=\partial_{\nu_B}u\) on the outer wall, with \(\nu_B\) pointing out of \(B\). Use the potential
\[
             L_B u(x)=\int_{\partial B}
                  \frac{e^{i\sqrt E |x-y|}}{4\pi|x-y|}\,q(y)\,dS_y .
\]
This map is injective even restricted to a ball compact in \(B\). If zero there, the potential vanishes in \(B\) by continuation, outside by continuity and exterior Dirichlet uniqueness, and the normal derivative jump forces \(q=0\). Dirichlet and Neumann uniqueness by zero extension through the outer wall then gives \(u=0\) in the connected shell. In case of equal scattering data the layer for the inner total restricted to the shell is the incident plane in \(B\). Indeed outside \(B\) the totals agree by Rellich, so the outer derivative of the inner total is the true exterior conormal of the larger solid. Extending the larger total by zero, its distributional Helmholtz source is that conormal on the wall, whence it equals the plane minus the layer by the outgoing condition.

For the constructed doublet the sum of the three rotations of every \(L_B u\) is identically zero in \(B\) by the two nontrivial multipliers. This excludes every real plane of the prescribed wave number even on an open subset. Otherwise the identity would hold for the plane throughout \(B\) and hence globally, whereas all three rotated planes have value one at zero. On a fixed ball compact in the smaller solid there is thus a strictly positive \(L^2\) distance between the layer space and the compact set of incident planes, by finite dimensionality and compactness of the unit sphere. It remains positive for all sufficiently small smooth perturbations preserving a double eigenvalue near \(E\). Indeed the isolated two-dimensional spectral subspace varies continuously by pullback of the form to a fixed domain and contour projection. The associated basis can be chosen continuously in high Sobolev norms by elliptic estimates, using sufficiently many derivatives of the perturbation. In particular the conormals converge and so do the layers on the fixed ball. Injectivity gives continuous orthogonal projections onto their ranges there. The planes also vary continuously with the energy, uniformly in direction. The two strict circulation signs persist by the same regularity, taking a continued basis vector and its conjugate.

First make both walls real analytic preserving \(R\). For example convolve smooth compactly supported defining functions agreeing with signed distance on collars with narrow Euclidean Gaussians, and use the nearby regular zero sets in the collars. This preserves the rotation and approximates in every fixed differentiability order. The spectral cluster still has one vector in each nontrivial sector by continuity of the spectral projections commuting with the rotation. Reality forces the eigenvalues to coincide. Choose this approximation close enough for all the preceding open conditions and for lack of full axial rotational invariance of \(B\). The latter holds initially because after rescaling the tubes shrink to the curve, which omits a rotated point of itself at positive distance.

The isometry group of this fixed outer body is finite. It is compact, fixing the centroid, which lies on the given rotation axis. If infinite, the closed subgroup theorem in the orthogonal group gives a nonzero connected Lie algebra of rotations. It is either all of \(\mathfrak{so}(3)\), or an axis algebra normalized by \(R\) and thus necessarily the given axis. Either would imply the excluded full axial invariance.

Vary only the inner surface by small normal graphs. Pull the two-dimensional spectral subspace back to a real orthonormal frame and take the two traceless components of its symmetric operator matrix. In any finite analytic family of these variations this is a smooth map, by the same spectral projection argument. At the doublet, in a real orthonormal basis \(u_1,u_2\), its derivative for a speed \(l\) along the material outward normal is the traceless part of
\[
                \left(\int_{\partial A} l\,q_i q_j\,dS\right)_{i,j},
                  \qquad q_i=\partial_{\nu_A}u_i .
\]
Indeed differentiate the Dirichlet form minus the eigenvalue times the mass form using a deformation vector field \(V\). The terms from the moving orthonormal frame vanish by the eigenfunction equation. The integrand from change of variables is the divergence of
\[
 V(\nabla u_i\cdot\nabla u_j-Eu_i u_j)
       -(V\cdot\nabla u_i)\nabla u_j-(V\cdot\nabla u_j)\nabla u_i .
\]
Its normal flux is minus the shell outward speed times the normal derivatives' product, giving the stated sign on the inner boundary. This derivative is onto even using real analytic speeds. A nonzero traceless dependence would force a nonzero quadratic relation on \(q_1,q_2\) pointwise by density of polynomials. On a connected patch with \(q_1\ne0\) the ratio \(q_2/q_1\) would be constant, contradicting Cauchy uniqueness. Such a patch exists by the same uniqueness.

Choose two analytic speeds giving an invertible derivative, and an analytic kernel speed not invariant under any nonidentity isometry preserving both current bodies. Such a choice is possible since for each of these finitely many isometries the invariant subspace has infinite codimension among analytic functions on the inner surface. It moves an open patch since the surface is not planar. Arbitrarily many disjoint pairs of points related by it can be chosen, and their independent value differences are realized by polynomial interpolation. A finite union of proper linear subspaces cannot cover the kernel. The implicit function theorem with the two correction speeds now gives a curve of analytic graphs preserving the doublet with the chosen kernel velocity. For small nonzero parameter none of those nonidentity isometries preserves the new inner surface, by the first derivative of the graph and equivariance of normal coordinates. Other outer symmetries already failed to preserve the initial inner surface and still fail by compactness and finiteness. Smooth embeddedness, the two strict signs and the plane exclusion persist.

Finally if the resulting wave number is \(K>0\), dilate the entire configuration by \(K/k\), carrying fields by composition with the inverse dilation. All first physical derivatives acquire the factor \(k/K\), canceled in the cubic derivative expression for the circulation by volume scaling. The layers at corresponding points have the same values by scaling the kernel, normal derivative and area. A rotation taking \(e_3\) to the given \(d\) finishes the construction.

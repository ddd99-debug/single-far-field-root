# A bounded three-lobe calibration without remote illuminators

MT author result. This construction uses a different finite geometry from the proposed \(b=4\) radial test and from large reflecting plates. It gives the *same actual wall* a complete real double room level, a simultaneous complex pressure zero at a visible crossing point, a zero tangential pressure derivative along the seam, and a nonzero real pressure derivative across the seam. A separate physical check rules this family out as an exact match.

## Claim and conventions

Use model \(k=1\), the sole coefficient-one \(p(X)=e^{iz}\), \(M(x,y,z)=(-x,y,z)\), and \(J(x,y,z)=(x,-y,z)\). There are bounded smooth connected solids \(A\), with connected embedded one-sided boundary and connected own exterior, invariant under \(J\). The mirror pair \(A,MA\) has a single right-angle transverse circle \(x=0,\ \rho=\sqrt{y^2+z^2}=b\), \(b>0\), exposed to the unbounded common fluid. Their boundaries near the circle may be taken to be \(|X|\mp x=b\). The open difference room \(Q=MA\setminus\overline A\) is connected and Lipschitz. There is no hidden common fluid. For the genuine exterior Dirichlet solution on \(G_A\) write \(q=\partial_{\nu_A}U_A\) with the normal towards the exterior. At \(P=(0,0,b)\), with \(\tau=(e_x+e_z)/\sqrt2\) on the wall,
\[
        q(P)=0,\qquad \partial_y q(P)=0,\qquad
                         \Re \partial_\tau q(P)\ne0 .             \tag{C1}
\]
The two equalities are complex, and \(\eta=1\) is fixed. The entire real Dirichlet eigenspace of \(Q\) at 1 has dimension two, with both members \(J\)-even. There are five independent real variations for its three symmetric matrix entries and the two pressure components at \(P\), still in the \(J\)-invariant class. A positive lower bound for the pressure derivative in (C1) and a nonzero lower bound for the total field at a reflected wall point persist on small parameter neighborhoods of the final positive-neck calibration.

No scale or distant cluster is sent to infinity. The input radius and position certificate is **sp-j5.md** with **sp-j5.py** and **sp-j5-output.txt**. Only the final connected approximants are claimed as CB-legal materials. The exact local paraboloid is convenient for checking low jets. The independent reflected-wall obstruction in §6 holds also when it is perturbed. We do not freeze a rotational patch in any search for a counterexample.

## 1. Isolating one pair on a single wing

Start with the two auxiliary balls of **sp-j5.md**. On each ball the full real eigenspace at 1 has just the regular degree-five modes. First deform the upper ball in coordinates relative to its center, preserving rotations around \(e_y\), and use its \(J\) reflection below. On a cap at the outer pole give the upper sphere a real positive outward velocity \(\chi(\theta/\varepsilon)\), with \(\theta\) the polar distance to the pole and \(\chi\) smooth radial nonnegative, positive near zero and supported inside the unit disk. For \(m=0,1,\dots,5\) the restricted first variation is scalar on each cosine and sine pair (with a singleton at zero) and of size
\[
                          -c_m\varepsilon^{2m+2}(1+o(1)),\qquad c_m>0 .
\]
Indeed the normal traces of the degree-five modes at the sphere are their spherical harmonics times a nonzero radial constant. Their polar amplitudes begin with a nonzero multiple of \(\theta^m\), by Rodrigues' formula. The formula follows by integrating their products against the velocity. The derivative formula and the perturbation rule for an isolated full cluster are derived from the mass and energy forms in **sp-rank.md** §1. Cross terms vanish by azimuthal integration.

For small fixed cap size the six slopes are distinct. At all sufficiently small nonzero amplitudes the order-one real pair therefore separates from every other level in the entire spectrum. Within order one the two eigenfunctions remain paired by rotational invariance. Dilate this one body around its fixed center by the square root of that eigenvalue, before adding any probe. Call the resulting solid wing \(D\) and use \(JD\) on the other side. This can be done arbitrarily close to the original balls. Its first-order matrix at 1 has three independent real controls, realized on the upper wing and reflected below. On a latitude annulus of nonzero normal amplitude take normal velocities with common nonnegative cutoff and angular factors \(1,\cos2\phi,\sin2\phi\). Their pairings with the symmetric square of \((\cos\phi,\sin\phi)\) are independent. One can use strips of this annulus avoiding all future neck attachments. Existence of such an annulus follows already from the separated order-one form and nontrivial Cauchy data. Let \(s\in\mathbb R^3\) be these shape parameters, with the isolated upper pair at 1 at \(s=0\).

In the original auxiliary coordinates denote the exterior total of the two perturbed wings by \(U_s\). It depends smoothly on small shape parameters in compact fluid neighborhoods, by pulling back the outgoing boundary problem. By (V1) the true transverse zero at \(s=0\) persists for a sufficiently small initial deformation, and varies with \(s\). The projection clearance and the strict derivative test persist. Hereafter \((x_*,z_*)\) denotes the slightly adjusted zero at \(s=0\).

## 2. Placing the compact wings and the probe

For \(t=(\xi,\zeta)\) near \((x_*,z_*)\), place the two wings by the rigid motion from the old coordinates to the physical construction coordinates whose inverse is
\[
                 (x,y,z)\longmapsto(\xi-x,y,z+\zeta).
\]
The physical wing-only total is
\[
                 W_{s,t}(x,y,z)=e^{-i\zeta}U_s(\xi-x,y,z+\zeta).    \tag{C2}
\]
The prefactor is compulsory for the incident wave to remain exactly \(e^{iz}\). The wings lie in \(x>1\) and are separated from \(y=0\). Both the upper wing and its reflection are moved by the same two parameters, so the spectrum of either unconnected wing does not change with \(t\). The real derivative in \(t\) of \(W_{0,t}(0)\) at its zero is invertible. Further,
\[
                 \Re\partial_\tau W_{0,(x_*,z_*)}(0)\ne0
\]
by (V1) and the smallness of the chosen deformation.

Use a small positive \(b\), a temporarily spherical central probe of center \(C=b e_x\), radius \(r=\sqrt2 b\) and \(P=b e_z\). Write \(\nu_0=(-e_x+e_z)/\sqrt2\), so \(P=C+r\nu_0\). For now all three components are disjoint. The probe and mirror meet orthogonally on the prescribed circle. We need the full three-body pressure, including both directions of interaction.

For a regular Helmholtz field \(F\) near \(C\), let \(S_r F\) be the outgoing scattered field of the isolated probe. On fixed neighborhoods of the wings it has smooth norm \(O(r)\) times a sup norm of \(F\) on a fixed ball about the origin. Indeed the outgoing coefficients are the negatives of the trace coefficients divided by \(h_l(r)\). Evaluation follows by Cauchy–Schwarz from (V5) with radius \(r\), using any positive fixed lower distance and separating order zero. The tail from \(l\ge1\) is \(O(r^4)\) in squared norm. Interior estimates give derivative bounds on smaller neighborhoods. The wing pair maps incident fields on these neighborhoods to its outgoing correction near the origin by a uniformly bounded operator \(S_{s,t}\), with bounded first parameter derivatives. Use the spherical outgoing variational problem of **sp-screen.md** §6 after pulling back the smoothly moving wings, or equivalently solve with the given negative incident trace; the outgoing homogeneous inverse is bounded and differentiable by local operator inversion. For this composition it suffices to bound the incident fields on slightly larger compact fluid neighborhoods, since derivatives there on smaller neighborhoods follow from the equation.

The exact field incident on the probe is the solution of
\[
                        F=W_{s,t}+ S_{s,t}S_r F .
\]
The product acts on regular Helmholtz fields in a fixed closed ball at the origin with the sup norm, and its norm and first parameter derivatives are \(O(r)\). Thus \(F=W_{s,t}+O(r)\) there and in every fixed smooth norm on smaller balls, also after one parameter derivative. The sum \(F+S_r F\) near the probe belongs to the actual global three-component solution by construction and uniqueness.

Now uniformly for \(\omega\in S^2\) the pressure on the probe satisfies
\[
 r q(C+r\omega)=(1-ir)F(C)+3r\nabla F(C)\cdot\omega+O(r^2).           \tag{C3}
\]
This estimate holds in \(C^1\) in the angular variable and in parameters. To see it, Taylor expand the trace of \(F\) and its scaled radial derivative, with remainders \(O(r^2)\) in any fixed angular Sobolev norm. The scaled derivative of the scattered correction multiplies the trace by \(-rh_l'(r)/h_l(r)\), equal to \(1-ir\) in degree zero and \(2+O(r^2)\) in degree one. Its magnitude is bounded by \(l+1+r\) for all \(l\), since the modulus polynomial in **sp-j5.md** §3 gives the real logarithmic derivative bound and the Wronskian bounds the imaginary part. Thus one lost Sobolev order suffices, which proves (C3).

By (C2)–(C3) the map of \(t\) to \(r q(P)\) converges in \(C^1\) to \(W_{s,t}(0)\). With \(s=0\) it has a regular real two-dimensional zero at small fixed \(b\), converging to \((x_*,z_*)\). At this zero \(r\partial_\tau q(P)\to 3\partial_\tau W_{0,(x_*,z_*)}(0)\). In this limit one first differentiates (C3) in the unit sphere tangent \(\tau\) and then divides by \(r\) to obtain the physical tangential derivative of \(r q\). The \(y\)-derivative of the pressure vanishes by reflection, independent of these controls. Thus (C1) holds on the disjoint family. The scale \(b\) is now fixed.

## 3. An entire orthogonal parabolic seam and the pressure derivative

Replace the central sphere profile by
\[
        \rho^2=b^2+2bx-x^2\{1-\chi(x/(\delta b))\},
\]
using an even smooth cutoff equal to one for \(|x|\le\delta b/2\) and zero for \(|x|\ge\delta b\) in the indicated scaled notation. The body fills the disks where the right side is positive. The difference between the squared profiles at \(x\) and \(-x\) is \(4bx\). The circle and tangent planes are unchanged, and near the circle the wall is \(|X|-x=b\). At fixed \(b\) the walls converge to the sphere in \(C^{1,\alpha}\) for every \(\alpha<1\) and have uniformly bounded \(C^{1,1}\) charts. The curvature need not converge.

The pressure and its parameter derivatives at \(P\) converge uniformly for small \(s,t\) as \(\delta\downarrow0\). Indeed the profile changes extend to small \(C^1\) ambient deformations in a fixed collar, using normal projection to the sphere and cutoff along the normal direction. They are disjoint from the wing changes. Pulling back the bounded-domain outgoing problem gives convergence in \(H^1\) by operator inversion, including first derivatives in \(s,t\) since those coefficients converge in the same operator norms. Near the probe all these fields solve the homogeneous Helmholtz equation with zero trace, because the parameter changes are supported away. On smaller charts the uniform \(C^{1,1}\) boundary estimates give bounded \(W^{2,p}\) for any fixed finite \(p\), hence uniformly Hölder gradients. One may start with the \(H^1\) bound, use localized \(W^{2,2}\) on the uniform charts with right side \(-u\), then \(W^{2,p}\) by Sobolev embedding and localization. Compactness identifies the gradients, proving the assertion. The regular zero in \(t\) therefore persists for each sufficiently small positive \(\delta\), at \(s=0\).

It is important to evaluate the transverse pressure derivative *at the retuned zero*. Here is a continuity argument at just these points. With \(\Phi(X)=e^{i|X|}/(4\pi |X|)\), the total extended by zero equals \(p-Sq\), where \(S\) is the single layer over all components. This follows by applying the distributional Helmholtz operator to the extension and using the outgoing condition. The exterior normal derivative trace gives
\[
 q(P)/2=\partial_\nu p(P)
        -\int \nu(P)\cdot\nabla\Phi(P-Y)\,q(Y)\,dS_Y .
\]
The coefficient follows by flattening at \(P\); the normal derivative of the \(1/(4\pi r)\) layer from the exterior has singular mass \(-1/2\), obtained by integration at height \(\epsilon>0\) on the tangent plane. The remainder on a smooth surface is weakly singular. On tangential differentiation at \(q(P)=0\) we obtain
\[
 \partial_\tau q(P)/2=\partial_{\nu_0}\partial_\tau p(P)
       -\int \partial_{\nu_0}\partial_\tau\Phi(P-Y)\,q(Y)\,dS_Y .     \tag{C4}
\]
Here the two vectors in the kernel and the plane term are fixed at \(P\). The derivative of the normal multiplies the gradient of the total at \(P\), which is zero there, since both the trace and pressure vanish. Equivalently the principal gradient of the layer is its mean trace and the jump term is zero there. The differentiation in (C4) needs no additional diagonal term: the original normal kernel is \(O(1/|P-Y|)\) and the density is zero at the observation point. In the difference quotient at displacement \(d\), the two integrals on a disk of radius \(O(|d|)\), divided by \(|d|\), cost \(O(|d|^\alpha)\) using \(|q(Y)|\le C|Y-P|^\alpha\). Outside twice the displacement use the \(O(|P-Y|^{-2})\) differentiated-kernel bound and dominated convergence. The latter bound also follows directly from \(|\nu_0\cdot(P-Y)|\le C|P-Y|^2\), \(\nu_0\perp\tau\), and the radial Hessian formula. The bound and the Hölder pressure estimate are uniform in the retuned family, so (C4) converges to the spherical value. In particular the strict inequality in (C1) survives. Fix a small such \(\delta\) and its retuned \(t\).

## 4. Joining and the whole spectrum

Join the positive-\(x\) side of the probe to the upper wing by one smooth arc entirely in \(x>0,y>0\), with its \(J\)-reflection to the lower wing. Endpoints are distinct, avoid the seam, and are on the smooth inward-facing parts accessible from the gap. Such arcs exist by the clearances: start at a point of the probe with \(x>b,y>0\) on a short outward normal, continue away from the probe while below the upper wing, then approach a lower-facing point of that wing, keeping the arc in the indicated quadrant. Smooth the bends inside the open gap. One can first choose such paths for balls and then perturb them for the small wing changes. Take positive necks of small radius \(\sigma\) with rounded attachments as in **sp-screen.md** §6, containing the original solids and coinciding with them away from the attachment neighborhoods and connecting paths. They lie strictly in their respective quadrants for each sufficiently small radius. Let \(A_{\sigma,s,t}\) denote this connected family. For varying \(s,t\) construct it by applying a common smooth family of ambient diffeomorphisms to the configuration with fixed base parameters. Near each wing use its chosen shape and translation maps, cut off with support away from the probe, \(x=0\) and \(y=0\). Include the \(J\)-reflected changes and extend by \(M\)-reflection to the other half-space. These maps, the identity near \(P\), can be chosen with bounded derivatives on a sufficiently small compact parameter box independently of \(\sigma\).

The central profile remains a smooth ball topologically. Tree attachment of two more balls yields connected material and connected embedded smooth boundary, with connected exterior. The wings and necks lie on the protruding \(x>0\) side where the mirror is contained in the original probe. Thus the only intersection of boundaries is the original circle. The union of both bodies is the central overlapping pair, itself a ball topologically with a transverse edge on its outer boundary, with four disjoint tree attachments. Its exterior is connected by separation, so the complete circle is exposed. In \(x<0\) the room consists of the difference crescent of the central pair, plus the two reflected wings and necks, attached at the outer face of that crescent. The crescent is connected, as seen from its annular or disk sections, with no isolated tangencies. Its two smooth faces meet transversally at the circle. Hence \(Q_{\sigma,s,t}\) is connected and Lipschitz and has connected upper half \(Q\cap\{y>0\}\). The volume of the symmetric difference is bounded below already by the wing volumes. The local cone and \(P\) are fixed. After fixing a small positive neck radius the compact parameter family has bounded geometry in every fixed smooth norm.

In the zero-neck limit the room Dirichlet problem separates into the central crescent, the reflected upper wing and its \(J\)-image. The central crescent lies in a ball of radius \(4b\), so its spectrum is strictly above 1 at small \(b\) by Dirichlet monotonicity. In each \(J\) parity the two wings contribute exactly one copy of the entire upper-wing spectrum. The isolated limit cluster at 1 thus has dimension two in each parity and four in total.

Here are the convergence and derivative details for this assertion and the calibration below. Work on a ball with a fixed free collar. Room energy functions extended by zero belong to \(H^1_0\) of that ball. At base parameters any weak limit lies in the direct sum of the three limiting zero-trace spaces. Indeed it vanishes outside the limiting closed pieces and the curves of zero volume, by testing away from them, and each limiting piece is Lipschitz and disjoint from the others. Conversely every compactly supported smooth test in those pieces is eventually admissible. The same statements for the exterior zero extensions follow from the capacity-zero cutoffs on the arcs as in **sp-screen.md** §6. All statements preserve parity by symmetrizing the tests. Pull parameters back by the common maps above to keep each family of spaces fixed. Their mass and energy forms and first parameter derivatives have smoothly varying bounded coefficients on the one ambient ball. The exterior form has the unchanged outgoing term on the outer sphere.

For the room use the shifted inverse for energy plus mass. For the exterior use the outgoing form. Both inverses on their varying closed spaces have uniformly bounded norms from the dual of \(H^1\) to \(H^1\): coercivity suffices for the former, while for the latter the form bound, recovery tests, compactness in \(L^2\) and uniqueness at the limit prove it by normalized contradiction as in **sp-screen.md**. These assertions are uniform in our compact parameter neighborhood by subsequences. For the fixed exterior right side the solutions converge strongly in \(H^1\). For the shifted room inverse use a sequence of unit-ball volume data weakly converging in \(L^2\). The right sides converge strongly as functionals on \(H^1\) by compact embedding, also with smoothly varying pulled-back mass weights. Testing against recovery approximants of the limiting solution proves strong \(H^1\) convergence as in the exterior argument. For first parameter derivatives the equation is the same inverse with differentiated data minus the differentiated form applied to the original solution. These right sides again converge in the dual norm, by strong convergence just proved. Thus the derivative solutions also converge strongly. On the exterior near \(P\) fixed local boundary estimates now imply convergence of every fixed jet of the fields and their first parameter derivatives. For the room the shifted solution operators and first derivatives converge in \(L^2\) operator norm by the weak-data argument and compactness of the limiting operators. One may put them in ordinary fixed \(L^2\) by conjugating with the smooth positive square root of the volume Jacobian.

It follows by a fixed contour enclosing only the positive shifted spectral value \(1/2\) at the base limit that both parity clusters have exactly dimension two throughout the sufficiently small parameter box and for all small positive \(\sigma\). The spectral projections converge with their first derivatives. In the even sector project the limiting orthonormal frame at the base point and orthonormalize by the positive Gram inverse square root. Invert the compressed shifted resolvent and subtract \(I_2\) to recover the Dirichlet matrix \(D^+_\sigma\). The resulting real symmetric matrices converge in \(C^1\) to their limiting counterparts. No derivative of an individually sorted eigenvector is needed.

## 5. Exact simultaneous calibration and removal of the odd pair

Take the three independent entries of \(D^+_\sigma-I_2\) and the real and imaginary parts of \(r q(P)\) as a five-dimensional real map on \((s,t)\). At \(\sigma=0\) it has a zero by §§1–3. Its Jacobian there is block triangular. The \(s\) derivative on the even room pair is the upper-wing shape matrix of §1, since the two copies are exchanged and the even isometry multiplies each component by \(1/\sqrt2\). The \(t\) derivative of this matrix at the scalar level is zero by rigid translation. The pressure \(t\)-block is invertible by (C2)–(C3) and §3. Thus the zero is regular. By the \(C^1\) convergence just proved it persists at every sufficiently small positive \(\sigma\). Explicitly, multiply the maps by the inverse of the limiting Jacobian at the zero and subtract them from the identity. On a small closed parameter ball centered there these transformations are contractions into that ball at all sufficiently small \(\sigma\). The resulting solutions converge to the base zero, and their Jacobians remain invertible. The \(J\) symmetry implies \(\partial_y q(P)=0\), and the strict real derivative persists. This proves (C1).

One must still exclude the nearby odd pair. At each *positive* \(\sigma\) the even problem on the upper half-room has a variationally free cut at \(y=0\) and Dirichlet data elsewhere, while the odd problem has Dirichlet data also on the cut. This follows by reflection in \(J\) on the two \(H^1\) spaces. The cut contains a nonempty flat open disk in the interior of the unsliced room. Write \(\lambda_j^+\) and \(\lambda_j^-\) for the increasing even and odd eigenvalues with repetitions. Then
\[
                              \lambda_j^- > \lambda_j^+
                           \qquad (j\ge1).
\]
The non-strict comparison is min–max. In case of equality take a nonzero combination of the first \(j\) odd half-room eigenfunctions orthogonal to the even half-room eigenspaces strictly below the common value. Its Rayleigh quotient must equal that value, so it belongs to the even eigenspace there by the spectral theorem. The same function would have zero trace and zero normal derivative on the interior cut disk. By flat reflection or Cauchy uniqueness it is zero on the connected half-room, a contradiction.

The parity pairs in §4 have the same two indices near 1, since the limiting room has identical wing spectra in both parities and no central levels below the cluster. Counts below the cluster are stable by norm-resolvent convergence. At the calibrated parameter the even pair is exactly \(1,1\), so both corresponding odd eigenvalues are strictly above 1. All eigenvalues outside the two pairs are separated from 1. This checks the full eigenspace at the finite positive-neck material. There is no asserted uniform odd gap as the neck shrinks.

The local tangential derivatives of \(U_A\) vanish by the boundary trace and its entire gradient vanishes by (C1). Differentiating the zero trace twice therefore makes the tangential Hessian zero. The equation makes the normal second derivative zero, leaving just mixed derivatives with the normal, equal to the wall derivatives of \(q\). Thus the leading actual Taylor term at \(P\), in the coordinates of the question, is
\[
             (\partial_\tau q(P))\, (t^2-x^2)/2 .
\]
In particular the fixed real projection has a nonzero quadratic coefficient even though all rows \(\partial_t^j\partial_s^l\partial_x\Re U_A(P)\) with \(j+l\le1\) vanish. The statement uses \(\partial_y q(P)=0\) on the seam and a single physical field. No higher mirror jet follows from this calculation.

## 6. A reflected-wall test independent of the fitted rows

The construction does not solve the matching problem. There is a direct check on the same geometries that survives perturbation of their patches. Return first to the exactly spherical disconnected wings without probe, placed as in (C2) using the certified zero. Their entire mirror images lie strictly on the negative side, disjoint from the actual closed wings by a positive distance. The actual field is analytic near and throughout the reflected upper ball. If it vanished on that entire sphere, its interior expansion would be a finite combination of the regular \(l=5\) spherical modes by the spectral assertion of **sp-j5.md**. The combination extends to an entire solution decaying like \(O(1/|X|)\) at infinity. Continuation in the connected exterior of the two original balls would identify it with the total field there, impossible because of the coefficient-one incident plane. Hence there is an open reflected patch containing a point with nonzero value.

Choose an observation point there off any future attachment, and keep a smaller patch with a positive lower bound. This can be done before choosing the arbitrarily small wing deformations and before the scale of the probe, as attachments require only finitely many small disks. The lower bound, possibly reduced, persists under the small changes in §§1–2 by smooth exterior dependence and the \(O(r)\) bound for the probe's scatter on compact sets away from it, including the reflected patch. Then §3 and the strong exterior convergence of §4 preserve it for the final positive-neck calibrated materials, with the observation point transported on the reflected wing. This patch of \(\partial(MA)\) borders the common exterior and lies in the fluid of \(A\). A match would force zero there. This argument uses neither a speculative pressure nor a high-frequency or infinite-distance approximation. In particular an unlimited sequence of successful sampling blocks could not be built inside a fixed small compact neighborhood retaining this lower bound.

The obstruction stems from the continued regular field at the displaced almost spherical wing. The same physical test works if the exact local paraboloid is replaced by arbitrarily small smooth changes preserving its point and tangent data and the \(J\)-symmetry. With fixed positive necks the five controls can be retuned by the ordinary implicit function theorem, and the full odd gap stays positive for sufficiently small changes. Nothing here gives a conclusion for unrelated compact nonrotational geometries.

## 7. An unfitted second-order row on the same seam

The certificate (V7) detects a failure independently of the reflected-wing patch. Use \(\phi\) on \(x=0\) with \(y=b\sin\phi,z=b\cos\phi\). For the central *spherical* probe, (C3) holds also with any fixed finite number of angular derivatives by using sufficiently many Sobolev orders. At the calibrated zero, uniformly in \(C^2_\phi\) as \(b\to0\),
\[
             q(\phi)-q(0)
       =\frac3{\sqrt2}(\cos\phi-1)B+o(1),\qquad
             B=\partial_z W_{0,(x_*,z_*)}(0).                        \tag{C5}
\]
Indeed on the sphere \(\omega=(-1,\sin\phi,\cos\phi)/\sqrt2\) and \(F\) is \(J\)-even. Take the initial wing deformation small enough that \(\Re B<-.008,\ \Im B>1.39\), using (C2) and (V7).

At each fixed small \(b\), the retuned parabolic replacement converges to the spherical value also in \(C^2_\phi\) on the seam. This stronger tangential continuity uses rotation of the central probe only. In a fixed small neighborhood of the full central circle disjoint from the other pieces the generator \(R=z\partial_y-y\partial_z\) commutes with the equation and is tangent to the varying probe surface. Thus \(R^jU\) has zero trace and solves the same local equation. The uniform \(H^1\) estimate and the uniform local \(W^{2,p}\) estimates from §3, applied successively to these fields on smaller neighborhoods, bound their gradients in a fixed Hölder norm for \(j=0,1,2\). At each step the previous \(W^{2,2}\) bound gives the next \(H^1\) bound. The limits agree by interior convergence and compactness up to the wall. The normal derivative commutes with this rotation on that wall by equivariance. This proves convergence of the corresponding angular derivatives of the pressure. After fixing this replacement, the tiny positive neck and five-parameter retuning preserve these estimates by unchanged local charts. The changes of \(q(\phi)\) relative to (C5) can therefore be made arbitrarily small in \(C^2_\phi\) in the order of choices already specified. The wing pair is fixed first, followed by \(b\), then \(\delta\), then the neck size. No joint rate is assumed.

Because every error in (C5) and its first angular derivative vanish at zero by calibration and reflection, its absolute value for \(|\phi|\le\pi\) is at most \(\phi^2/2\) times its \(C^2\) bound, and \(\phi^2\le(\pi^2/2)(1-\cos\phi)\). Thus the final construction can be made to satisfy, for example,
\[
 \Re q(\phi)\ge .01(1-\cos\phi),\qquad
 \Im q(\phi)\le -2(1-\cos\phi).                                      \tag{C6}
\]
In particular all other seam points fail the required full gradient condition. At \(P\) itself, with \(s=y,\ t=z-b\), the adjusted real mirror row satisfies
\[
 b^2 J_{02}= b^2\partial_s^2\partial_x\Re U_A(P)
              =-\Re q''(0)/\sqrt2<-.01.                             \tag{C7}
\]
Indeed along the circle \(\partial_x U_A=-q/\sqrt2\); the second derivative of the path contributes only \(-b\partial_t\partial_xU_A(P)=0\) by the quadratic term in §5. The right side of (C7) is as close as desired to \((3/2)\Re B<-.012\), by taking the \(C^2\) error sufficiently small. Thus the compact calibration achieves the entire block \(j+l\le1\), yet fails already in the next block. This is a fixed-family test. Finite new corrections at small scales need not preserve the \(C^2\) pressure control in (C5).

## 8. Two actual wall patches separate the entire room pressure subspace

Here is an independent exclusion mechanism that does not use the continuation of the incident field from any mirror sphere, nor the explicit formula (C5). Keep the wing shapes, probe and their positive sizes fixed first, and let the neck size tend to zero in the calibrated family. The following lower bound persists for all sufficiently small positive necks.

Choose a fixed relatively open patch \(\Sigma_c\) of the central inner face of \(Q\) away from the seam and attachments, and a patch \(\Sigma_w\) on the reflected upper wing away from attachments. Pull both patches to reference charts, including the square root of the surface Jacobian when measuring \(L^2\) norms. The room outward normal is \(-\nu_A\) at \(\Sigma_c\) and \(\nu_{MA}\) at \(\Sigma_w\). Write \(q_{MA}\) for the physical pressure of \(MA\) under the same incident plane. The phase-labelled physical pair and the room pair are
\[
 P_\sigma(\gamma)=
 \big(-\Re(\gamma q_A)|_{\Sigma_c},\,\Re(\gamma q_{MA})|_{\Sigma_w}\big),
 \qquad
 T_\sigma z=
 \left.(\partial_{\nu_Q}\sum_{i=1}^2 z_i\psi_{i,\sigma})
                                  \right|_{\Sigma_c\ \sqcup\ \Sigma_w}.
\]
Use the converging real orthonormal frame of the whole double level from §§4–5 and the real direct sum of the two \(L^2\) spaces. Then
\[
       \inf_{|\gamma|=1,\ z\in\mathbb R^2}
                 \|P_\sigma(\gamma)-T_\sigma z\| \ge c_*>0 .           \tag{C8}
\]
The constant need not remain uniform as \(b\to0\).

In fact the limit room modes vanish identically in the central component. The converging frame tends on the upper wing to an orthonormal basis of its double level divided by \(\sqrt2\). The convergence of their normal traces on the two patches follows from strong \(L^2\) convergence and local boundary regularity in the smooth moving charts away from the attachments. Consequently the central restriction \(T_{\sigma,c}\) tends to zero in norm, and the wing restriction \(T_{\sigma,w}\) has smallest singular value bounded below by some \(\beta>0\). The latter follows by zero Dirichlet trace, Cauchy uniqueness on the open patch, and independence of the limiting wing basis. For the actual pressures the central map from real phase pairs has smallest singular value bounded below by \(\alpha>0\): a nontrivial real combination vanishing on that open patch at the limit would give zero Cauchy data for the corresponding phase on the connected exterior of the three disjoint solids. It would vanish up to infinity, contrary to the unit plane. Exterior trace convergence in §4 applies to both materials, so the wing part \(P_{\sigma,w}\) also has a uniform upper bound. This verifies the two rank claims at positive small neck size without normalizing the room amplitudes.

An explicit family of dual tests is
\[
 g_c=P_{\sigma,c}(\gamma),\qquad
 g_w=-T_{\sigma,w}(T_{\sigma,w}^*T_{\sigma,w})^{-1}
                                  T_{\sigma,c}^*g_c .
\]
It annihilates every column of \(T_\sigma\), has bounded norm, and satisfies \(\|g_w\|=o(1)\) uniformly in \(\gamma\). Its pairing with \(P_\sigma(\gamma)\) is at least \(\alpha^2-o(1)\), proving (C8). In a true match the same physical phase restricted to the room would have exactly these two normal traces, since the outer face borders the common exterior. The lower bound is a direct incompatibility with the entire room space. The proof applies to any such separation limit with the same localization, boundary convergence and rank hypotheses, even if the wing has no approximately spherical face. It is not a statement about all rooms or about a path from an arbitrary fixed room to a domain with thin necks.

## 9. Breaking the auxiliary \(J\) symmetry with all seven real rows

The \(J\)-even construction also supplies a seven-row submersion in the unrestricted real shape class at each sufficiently small fixed positive neck. The seven observations are the three entries of the complete matrix at the actual double level, both components of \(q(P)\), and both components of its seam derivative \(\partial_y q(P)\). All variations below preserve an open neighborhood of \(P\) and the crossing, so the evaluation point, vectors and angular phase conventions do not move.

At the calibrated body the complex numbers \(\partial_\tau q(P)\) and \(q''(0)\), where the latter derivative is in \(\phi\), are independent over \(\mathbb R\). Indeed their scaled limits up to nonzero real factors are
\[
 \partial_\tau W_{0,(x_*,z_*)}(0)
       \quad\text{and}\quad \partial_z W_{0,(x_*,z_*)}(0).
\]
These are independent by the full transverse rank of the vortex and (C2). Equations (C3)–(C5) and the ordered small choices preserve independence. For every complex \(\gamma\ne0\), \(\Re(\gamma q)\) thus has first nonzero wall Taylor degree one or two at \(P\). If its first derivative vanishes, its second derivative along the seam does not vanish.

The original five controls are even under \(J\), so they do not change \(\partial_y q(P)\). Allow in addition real normal velocities \(V\) odd under \(J\). They do not change the original five rows to first order by symmetry, since the complete room level is \(J\)-even. With \(K\) from (R4) of **sp-rank.md**, the remaining two rows are
\[
 D(\partial_y q(P))[V]
  =-\int_{\partial A} V(Y)q(Y)\,\partial_{y(P)}K(P,Y)\,dS_Y.         \tag{C9}
\]
The first kernel variable is differentiated along the seam with unit speed. For velocities supported away from \(P\) this follows by ordinary differentiation of the separated Green representation. Its kernel is odd under \(J\). In the local wall coordinates \(u\) along \(\tau\) and \(s\) along \(e_y\) with orthonormal first derivatives, the leading real kernel for \(Y=Y(\epsilon u,\epsilon s)\) satisfies
\[
 \epsilon^4\Re\partial_{y(P)}K(P,Y)
       \longrightarrow \frac{3s}{2\pi(u^2+s^2)^{5/2}}
\]
on compact sets off the diagonal. This follows by one more tangential derivative in the smooth separated-chart convergence of (R5). The imaginary part is smooth. If some nonzero real combination of the last two rows vanished on all odd velocities supported off the circle, the odd projected kernel would vanish pointwise on either open face. Multiply it by \(\epsilon^{4-n}\) with \(n=1\) or \(2\) the first nonzero Taylor degree of \(\Re(\gamma q)\). The resulting limit is the displayed kernel times a nonzero homogeneous polynomial. It cannot vanish on the open half-plane \(u>0\). This contradiction supplies two odd controls of full rank, supported off the seam. This proof of the two extra rows only uses the smooth exterior kernel part of **sp-rank.md**, independently of its general edge regularity claim.

Choose the odd controls in a small sector of the probe face and its reflection, and reserve another small pair of patches disjoint from all five old controls and those two new ones. Apply an additional odd normal perturbation on the reserved pair. The implicit function theorem for the seven controls restores the same three spectral entries and both complex pressure conditions. The additional change cannot be undone on the reserved patches. Thus \(J\) need no longer be a symmetry. At positive neck size the odd gap at the initial body is strictly positive, so a sufficiently small perturbation still isolates the complete double level in the unrestricted problem. The rank, strict inequality in (C1), and (C7)–(C8) persist by continuity, with possibly reduced strict constants. The seam alone does not force \(J\)-symmetry anywhere in the argument.

All components can be kept in a ball of radius 31 at model wavenumber one. Indeed the initial wing centers after (C2) are within 19 of the origin and their radii below 9.36. Take all deformations and translations sufficiently small and route both arcs within radius 30, then choose sufficiently thin positive necks. Each wing can retain a ball of radius 9 on the positive side. Thus \(|A\triangle MA|\ge 4(4\pi/3)9^3\). The exterior part of the mirror is the entire planar set \(\rho>b\). No limiting zero-thickness or disconnected configuration is presented as the legal body.

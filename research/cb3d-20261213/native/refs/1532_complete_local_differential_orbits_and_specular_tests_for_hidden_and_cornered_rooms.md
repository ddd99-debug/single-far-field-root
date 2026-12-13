# A finite differential orbit on an open fluid set and the complete obstacle

## Statement

Let \(U=e^{ikd\cdot x}+w\) be the actual total of any original three-dimensional sound-soft body at a prescribed \(k>0,\ |d|=1\). Fix any affine axis \(o+\mathbb R e\), \(|e|=1\), and the commuting generators
\[
              Z=e\cdot\nabla,\qquad L=(e\times(x-o))\cdot\nabla .
\]
Let \(P(z,\ell)\) be a nonconstant polynomial with complex coefficients. On any chosen nonempty open part of the body's own exterior the functions \(P(Z,L)^j U,\ j=0,1,\ldots\), span a finite-dimensional complex space **if and only if** the prescribed direction is parallel to \(e\), the complete solid is invariant under rotations about this affine axis, and \(P(z,0)\) is constant in \(z\). In that case the orbit has dimension one. For an arbitrary constant-coefficient polynomial differential operator \(T(\nabla)\), finite dimensionality of its local orbit is equivalent to \(T(\nabla)\) being constant modulo \(\Delta+k^2\).

In particular take distinct original bodies with equal complete complex far fields for just the prescribed plane. In a true bounded comparison chamber as in the accompanying room theorem, write \(l=(e\times(x-o))\cdot v,\ z=e\cdot v\) for a ray velocity \(v\). Suppose the following quadratic ray integral is invariant under specular reflection on all smooth chamber faces,
\[
               a|v|^2+b l^2+2c l z+s z^2,\qquad (b,c,s)\ne(0,0,0).
\]
Then \(c=s=0,\ b\ne0,\ d\parallel e\), and both complete materials are rotational about \(o+\mathbb R e\). The smooth faces may come from different original walls; no full reflecting wall, real-analytic body, convexity or central symmetry is required. This includes rooms adjoining hidden common fluid under the same dense-face hypotheses. A pure square of a nonzero-pitch screw or of a translation is excluded in every orientation. More generally **no nonscalar constant quadratic form in the velocity** is specular on every face of such a room. For example a straight finite prism with perpendicular end caps and arbitrary smooth bounded cross-section, including a cross-section with holes, cannot be a comparison chamber for this original experiment.

## Proof

Translate the origin to \(o\), retaining a known constant unit incident phase. If the local orbit is finite, some nonzero ordinary polynomial \(J\) annihilates \(P(Z,L)\) on \(U\) in the open set. All the differentiated fields solve Helmholtz, since the generators of rigid motions commute with the Laplacian. Unique continuation gives the identity throughout the body's connected own exterior. The same discussion applies with \(P(Z,L)\) replaced by \(T(\nabla)\).

The differentiated incident term is a spatial polynomial times \(e^{ikd\cdot x}\), while each differentiated scattered term is \(O(1/r)\) along real rays. Indeed translations act on the FF4 far field by \(ik\theta_j\) and rotations act by the angular rotation generator, preserving the outgoing \(1/r\) expansion. These formulas, including differentiated remainders of any fixed order, follow by differentiating the smooth compact wall layer formula away from its sources; centered rotations preserve \(r\). A polynomial tending to zero on all real rays vanishes. Consequently \(J(P(Z,L))w=0\) throughout the exterior. Write \(F_o\) for its centered far pattern, proportional to \(e^{ik\theta\cdot o}F(\theta)\); it is nonzero, since a vanishing scattered field would leave the unit plane zero on a nonempty wall.

For \(-1<t<1,\ t=\theta\cdot e\), expand \(F_o\) in azimuthal modes \(F_m(t)e^{im\phi}\) about \(e\). On mode \(m\) the far-field action of \(P\) is multiplication by \(P(ikt,im)\). Thus
\[
                         J(P(ikt,im))F_m(t)=0 .
\]
If \(F_m\) is not identically zero, it is nonzero on an interval, so the polynomial \(t\mapsto P(ikt,im)\) takes values in the finite root set of \(J\) identically and is constant. If \(P\) depends on its first variable, at least one of its positive-power coefficients is a nonzero polynomial in \(\ell\); its zeros leave at most finitely many possible \(m\). If \(P\) is independent of the first variable, it is nonconstant in the second, and \(J(P(im))=0\) again leaves only finitely many \(m\). The attached finite-azimuth theorem for a genuine single-plane hard column now forces \(d\parallel e\), invariance of the entire original body about this affine axis, and exactly azimuth zero in the nonzero scattered pattern. The argument at \(m=0\) gives \(P(z,0)\) constant for all complex \(z\). Conversely these conditions make \(LU=0\) by rotation covariance and exterior uniqueness, hence \(P(Z,L)U=P(Z,0)U\) is a constant times \(U\). Unique continuation excludes \(U=0\) on the local open set.

For the constant-coefficient case the same separation gives \(J(T(ik\theta))F_o(\theta)=0\). The nonzero analytic pattern is nonzero on a dense open subset of the real sphere. By continuity and connectedness \(T(ik\theta)\) is constant on the whole sphere. To see the polynomial divisibility directly, divide \(T(ik\theta)\) minus that constant by \(\theta_3^2+\theta_1^2+\theta_2^2-1\), keeping \(\theta_3\) as polynomial variable. At each point of the open transverse unit disk the degree-at-most-one remainder vanishes at both distinct real roots; both its coefficient polynomials vanish identically. Rescaling the variables proves divisibility by the Helmholtz polynomial. Its converse is immediate.

**A true room.** Choose a nonempty bounded comparison chamber \(W\) in the own exterior of one of the two originals, on which its true total has complete zero trace. The faces are assumed dense in the boundary and smooth from the fluid side as in the attached room result. That result proves that the symmetric quantization \(K\) of a specular quadratic integral preserves all true zero traces on the faces, and that the restrictions \(K^j U|_W\) lie in the finite-dimensional \(k^2\) Dirichlet eigenspace. It applies at crossings without matching the physical fields in a hidden common-fluid component. Here \(K\) acts on Helmholtz solutions as the polynomial
\[
                 P(Z,L)=-ak^2+bL^2+2cLZ+sZ^2 .
\]
Thus \(s=0\), \(d\parallel e\), and the body providing the chamber is rotational. On the unbounded common exterior the other true total is identical by Rellich, so the same local polynomial annihilation holds there for the second original. It too is rotational. Equivalently one may apply the finite-azimuth theorem to its identical centered column. The constant-coefficient case excludes every nonscalar constant quadratic integral in the same fashion, whether or not it is a polynomial in one axial translation.

It remains to exclude \(c\ne0\). Put \(X=e\times(x-o)\). Every wall normal of either rotational body satisfies \(X\cdot n=0\). On a smooth room face away from the axis, the tangential component of \(T_x n\) with \(s=0\) is \(c(e\cdot n)X\). Hence if \(c\ne0\), every such face has \(e\cdot n=0\). For clarity this cannot bound a genuine chamber even when the two complete walls contain tangential contact sets. Its boundary is contained in the union of their two compact smooth surfaces, so has finite two-dimensional Hausdorff measure. The bounded open set \(W\) has finite perimeter and the Gauss–Green formula holds on its reduced boundary. At almost every reduced-boundary point all the original smooth walls through that point have the same tangent plane as the reduced boundary, ignoring any wall passing transversely there: transverse intersections of the two original walls are locally curves and form a countable union of such patches. The tangent agreement with the containing smooth surface follows from rectifiability (or differentiation on its surface charts). Every off-axis boundary point is approached by regular face points; pass to a subsequence on one original wall and use continuity of its tangent planes. At the almost-everywhere points just described this proves \(e\cdot n_W=0\). The axis contributes zero surface measure. Applying Gauss–Green to \((e\cdot(x-o))e\) with a cutoff equal to one around the bounded chamber gives \(|W|=0\), a contradiction. The finite-perimeter fact used here is the standard criterion \(\mathcal H^{2}(\partial W)<\infty\Rightarrow W\) has finite perimeter, and integration is over \(\partial^*W\).

For a screw with translation part parallel to its rotation axis and nonzero pitch the square, after centering the axis, has \(s\ne0\). For the prism the constant form \((e\cdot v)^2\) about its height direction is conserved at every vertical face and both caps. These examples involve only a chamber of the hypothetical rivals. The global classification of complete-wall quadratic integrals addresses a different hypothesis.


# Finite azimuthal content of the measured scattered field about an arbitrary axis

## Statement

Fix any original three-dimensional sound-soft CB body, any \(k>0\), and the incident wave \(p=e^{ikd\cdot x}\), \(|d|=1\). Let \(\ell=o+\mathbb R e\) be ANY real axis, with no relation between \(d\) and \(e\) assumed. If its centered scattered far field \(e^{ik\hat x\cdot o}F(\hat x)\) has only finitely many azimuthal Fourier indices about \(e\) (uniform finite set of indices, full complex data), then \(d\parallel e\), the material and its whole wall are invariant under every rotation around \(\ell\), and the centered physical scattered field has only index zero. Conversely an invariant obstacle at axial incidence has only index zero. In particular no oblique or equatorial prescribed plane admits even one complete wall for any proposed outgoing field with that finite angular content. A finite collection of coaxial circular line sources with finite trigonometric angular densities has this finite content. If such disjoint circles of positive radius represent a true scattered field, then the incidence is axial and all those densities are constant on their circles.

The aligned-axis case alone was already treated in archived complete submission a210bcf17208bde42ec411bf6813a2c79e311902, M14. The oblique conclusion concerns finite content of the SCATTERED wave only. The total includes the actual prescribed plane. An arbitrary measured far field need not have finite content. General CB uniqueness remains open.

## Proof

Translate the origin to \(o\) and orient the third coordinate along \(e\). Write \(x=(\rho\cos\phi,\rho\sin\phi,z)\) and \(L=-x_2\partial_1+x_1\partial_2\). The incident wave acquires the constant factor \(c=e^{ikd\cdot o}\), of modulus one. Write \(s\) for the outgoing scattered field, \(G\) for the connected physical exterior, and choose a finite nonempty set \(J\subset\mathbb Z\) covering the centered far-field modes. One can always add index zero. The compact-surface Green representation of \(s\) outside a sphere centered at the new origin differentiates in observation angles to every finite order. Equivalently rotations preserve radiation and take the far field to the rotated far field. Thus \(P(L)s\), \(P(w)=\prod_{m\in J}(w-im)\), is outgoing with zero far field. Since \([\Delta,L]=0\), Rellich and analytic unique continuation give \(P(L)s=0\) throughout \(G\).

For each \(m\in J\) apply the Lagrange interpolation polynomial \(P_m(L)=\prod_{n\in J,\ n\ne m}(L-in)/(im-in)\) to \(s\). Then \(\sum P_m(L)s=s\) and \((L-im)P_m(L)s=0\). On \(G\) off the axis the real-analytic scalar \(a_m=e^{-im\phi}P_m(L)s\) is locally a function of \((\rho,z)\). This does not require the entire orbit at the same \(\rho,z\) to be fluid. Its germs and the germs \(a_m^*=\overline{a_m}\) on the real slice have convergent holomorphic extensions in the two base coordinates. They continue as matched germs along every path in \(G\) off the axis. This open set is path connected: a polygonal path in the open connected exterior can have its interior vertices perturbed within clearance to avoid a real line in three-space. Put
\[
 S(y,\eta)=\sum a_m(y)\eta^m,\quad S^*(y,\eta)=\sum a_m^*(y)\eta^{-m},\quad
 H(y,\eta)=S(y,\eta)S^*(y,\eta)-1,\qquad y=(\rho,z).
\]
Here \(\eta=e^{i\phi}\) physically. With \(\gamma=d_1-id_2\) set
\[
 W(y,\eta)=c\exp\!\left(ik[d_3z+\rho(\gamma\eta+\bar\gamma/\eta)/2]\right)+S(y,\eta).
\]
This is holomorphic in \(y\) locally and on all \(\mathbb C^*\) in \(\eta\).

Suppose that the rotation vector is transverse to the wall at one point. This point is off the axis and the wall is a smooth angular graph over an open real rectangle of base coordinates. Shrink the rectangle so that one fixed nearby angle gives a fluid section and the short angular interval from that section up to the wall is fluid. The coefficient germs on the section supply the trigonometric polynomial for every such interval, right up to its endpoint by continuity of the physical \(s\). For every real base point of this rectangle there is consequently a unit-circle root of both \(H\) and \(W\). The identity \(H=0\) there uses \(|p|=1\).

The possibility that \(H\) is independent of \(\eta\) as a polynomial on the initial base rectangle gives a contradiction. All its nonconstant coefficients then continue identically zero; its constant coefficient vanishes on this rectangle as well. At large real \(\rho\) and bounded \(z\), all the \(a_m\) are \(O(\rho^{-1})\) by Fourier projection of the far exterior field, so this constant coefficient tends to \(-1\). In the other case the two extreme powers of \(H\) are \(\pm D\) for an integer \(D\ge1\), because conjugation on the real slice reverses the indices. Their coefficients need only be nonzero as germs; they may vanish at particular base points. These identities of germs persist along any physical fluid path. On the complexified base with these two zero divisors removed, \(\eta^D H\) has precisely \(2D\) nonzero finite roots with multiplicities. The product of \(W(y,\eta_j)\) over all of them is single valued and holomorphic. For instance, locally all roots stay in a compact annulus; approximate \(W\) there by its Laurent sums, locally uniformly in both variables. Each corresponding product is a symmetric Laurent polynomial of the roots with holomorphic coefficients in \(y\); the leading and trailing coefficients of \(\eta^D H\) are nonzero. Their locally uniform limits prove the assertion, including at multiple roots.

The product vanishes on a nonempty real-open subset of the initial rectangle and hence on the complex bidisk away from its two extreme zero divisors. An open connected bidisk minus a proper complex analytic hypersurface is path connected (generic polygonal complex lines allow detours around isolated zeros). Along a real path in \(G\) off the axis, use finitely many overlapping cylindrical boxes and smaller complex bidisks. Consecutive coefficient germs agree on an open real base overlap corresponding to the actual spatial overlap and hence on a complex-open overlap. The nonzero extreme coefficients cannot become identically zero on a later bidisk by continuation; the complement of their zeros meets every open overlap. The holomorphic zero product therefore continues all the way to the far exterior. This argument never posits a global single-valued base function across the material.

For all sufficiently large positive \(\rho\), all azimuths are fluid for \(|z|<1\). There,
\[
  a_m(\rho,z)=t e^{ik/t}A_m(t,z),\qquad
  a_m^*(\rho,z)=t e^{-ik/t}B_m(t,z),\qquad t=1/\rho ,
\]
with \(A_m,B_m\) holomorphic near \(\{0\}\times(-1,1)\). Indeed choose fixed distinct equally spaced angles sufficiently numerous to extract every coefficient by finite Fourier projection without aliasing. On each ray the compact-surface Helmholtz Green representation has
\[
 |(\rho v,z)-y'|=\rho\sqrt{1-2t v\cdot y'_\perp+t^2(|y'_\perp|^2+(z-y'_3)^2)}.
\]
The square root equals \(1+O(t)\) on a fixed complex neighborhood uniformly in compact \(y'\); after extraction of \(t e^{ik/t}\), the kernel and its source normal derivative are holomorphic there. Conjugate Taylor coefficients give \(B_m\). In particular \(H=t^2 A(t,z,\eta)B(t,z,\eta)-1\), with \(A=\sum A_m\eta^m,\ B=\sum B_m\eta^{-m}\).

Choose a fixed real \(z=z_*\in(-1,1)\) so the two extreme coefficients of \(H\) are not identically zero in \(t\); real conjugation relates the extremes. Such a choice exists since otherwise a nonzero analytic coefficient on this exterior open set would vanish identically. For small enough \(0<|t|<\delta\) neither extreme vanishes. The exterior product identity holds there by the one-variable identity theorem from the small positive real ray. After a finite cover \(t=u^N\), every distinct root \(\eta_j\) is meromorphic at \(u=0\). To see this directly, pass to the squarefree part over the field of meromorphic germs in \(t\); its nonzero discriminant has no punctured zeros after shrinking the disk. Monodromy permutes finitely many simple roots; a finite cover kills this permutation. Bounds on the roots of a monic polynomial with meromorphic coefficients give at most power growth, so multiplying by a power of \(u\) removes any singularity. Every such branch must tend to zero or infinity: a finite nonzero limit makes \(t^2 AB\to0\), in conflict with \(H=0\). On at least one branch \(W\) vanishes identically, since the product is identically zero and finite. Thus
\[
 -u^N A(u^N,z_*,\eta_j(u))
 =c\exp\!\left(ikd_3z_*+ik u^{-N}
 \left[(\gamma\eta_j(u)+\bar\gamma/\eta_j(u))/2-1\right]\right).
\]
The left side is meromorphic. For \(\gamma\ne0\) the exponent has a pole of order \(N+|\operatorname{ord}_0\eta_j|>N\), since exactly one of \(\eta_j,1/\eta_j\) has a pole. For \(\gamma=0\) the pole has order \(N\). In both cases its exponential has an essential singularity. This contradiction excludes every transverse wall point.

The smooth rotation vector is now tangent to the entire compact wall, so its flow preserves the wall. Its ambient rotations preserve the unbounded exterior, hence also the one-sided material. A full positive-radius circle lies on the wall, and near it complete fluid circles converge to it by rotation of any sequence of nearby fluid points. Values of \(s\) along each of these circles are Laurent polynomials supported in \(J\); their uniform limit on the wall is supported in the same finite set. By the complete Dirichlet trace that limit equals minus the incident plane on the circle. For \(\gamma\ne0\), its complex-angular extension has an essential singularity at infinity, inconsistent with any Laurent polynomial by the one-variable identity theorem. Thus \(\gamma=0\), as required. The axial incident plane and the rotated material then give the identical forward Dirichlet problem, so exterior uniqueness makes \(s\) invariant. The converse follows from the same forward uniqueness.

For the last assertion the compact line sources are taken with the ordinary outgoing free-space kernel and no other sources. Convolution commutes with centered rotations. A trigonometric density on a coaxial circle produces no azimuthal index outside its finite support. If their sum has the far field of an obstacle, the proved theorem gives axial incidence and zero far field for each nonzero index. The outgoing projected potential then vanishes outside a large sphere by Rellich. The complement of finitely many circles is connected, so it vanishes off them by unique continuation. The potential is locally integrable, and the circles have volume zero; as a distribution the potential is identically zero. Applying \(\Delta+k^2\) recovers the projected line measures, so disjoint support forces every nonzero Fourier coefficient on each circle to vanish. This does not decide whether any collection of uniform rings can supply both closed walls at axial incidence.


# Quadratic billiard integrals in a comparison chamber for a single prescribed plane

## Statement

Fix \(k>0,\ |d|=1,\ p=e^{ikd\cdot x}\). Let \(D\) be any bounded original three-dimensional sound-soft body with connected material, smooth connected complete one-sided wall and connected own exterior \(G_D\). Write \(U=p+w\) for its true outgoing total field. Take a nonempty bounded connected open \(W\subset G_D\) such that \(U\) has zero trace pointwise on \(\partial W\) from \(W\). Assume \(\partial W\) is the closure of its relatively open smooth boundary faces, each with an ordinary side occupied by \(W\). The argument permits edges, tips, several boundary components, and general topology. The true field is smooth up to \(\partial D\) from its own exterior. The result applies to an actual bounded comparison chamber of a pair with the same full complex column whenever its faces satisfy these geometric hypotheses. In a strict nesting these faces are the two complete original walls.

Use \(P_i=\partial_{x_i}\), \(L_i=(e_i\times x)\cdot\nabla\), with a single fixed real origin. Let real matrices \(A=A^\top,\ B=B^\top,\ C\) give
\[
 K=\sum_{ij} B_{ij}L_iL_j+
     \sum_{ij}C_{ij}(L_iP_j+P_jL_i)+\sum_{ij}A_{ij}P_iP_j.
\]
The symmetric coefficient tensor \(T_x\) is defined by
\[
 v^\top T_x v=(x\times v)^\top B(x\times v)
          +2(x\times v)^\top C v+v^\top A v .
\]
Suppose \(T_x n\) is parallel to the face normal \(n\) everywhere on the open faces of \(\partial W\). Equivalently the displayed quadratic expression in a ray velocity is unchanged by specular reflection there; along each straight flight it is already constant. This condition is imposed on the room faces alone.

Then there is a real number \(b_0\) such that
\[
 B=b_0\, d d^\top,\qquad Cd\parallel d,\qquad
 d\cdot\sum_{ij}C_{ij}(e_i\times e_j)=0.                          \tag{1}
\]
In particular **a single compatible quadratic integral with \({\rm rank}\,B\ge2\) excludes a true room for every unit plane at every positive frequency**, including indefinite \(B\). A nonzero rank-one \(B\) allows only its axis of propagation and its reverse. Failure of the mixed conditions excludes the given original plane also when \(B=0\). Adding a scalar multiple of the identity to \(C\) has no effect on (1).

There is a simultaneous spectral condition. For any finite collection \(K_j\) of such integrals of the same room, the real Dirichlet eigenspace in \(W\) at \(k^2\) contains two linearly independent real functions on which **every** \(K_j\) acts as the scalar \(-k^2d^\top A_jd\). The operators need not commute with one another. These two functions occur as restrictions of smooth real solutions from the true own exterior; the corner-domain realizations of general symmetry operators need not be specified. For instance a bounded spherical layer sector \(a<|x-o|<b,\ (x-o)/|x-o|\in\Omega\) with arbitrary smooth angular boundary cannot be such a physical zero room, regardless of the angular shape. Here \(0<a<b\) and \(\Omega\subset S^2\) is a connected open region; the full sphere is allowed. This prohibits this particular private chamber in an original comparison without imposing symmetry on the complete candidate bodies.

## Proof

**Invariance of the physical restrictions.** All translations and rotations commute with \(\Delta\) and have zero divergence; symmetrization gives \(Ku=\operatorname{div}(T\nabla u)\). Along every line \(x+tn\), \(n^\top T_{x+tn}n\) is independent of \(t\), as \((x+tn)\times n=x\times n\). In local outward signed-distance coordinates to an open smooth face extend \(n\) normally. For any smooth Helmholtz solution \(v\) zero on the face, write \(q=\partial_n v\). There \(T\nabla v=t_n q n\), \(t_n=n^\top Tn\); hence the surface divergence of its tangential part is zero. In the normal derivative of its normal part the contribution from the derivative of \(T\) is zero by the line identity. The mixed tangential derivatives of \(v\) have coefficient \(n^\top T\) on tangent vectors, also zero. Thus on the face
\[
 Kv=t_n(\partial_{nn}v+(\operatorname{div}n)\partial_n v)
    =t_n(\Delta v-\Delta_{\partial W}(v|_{\partial W}))=0.
\]
The computation only uses derivatives on the fluid side. Density of the smooth faces and continuity give zero on the entire room boundary. A real smooth-up-to-closure restriction with zero boundary values belongs to \(H^1_0(W)\) here: its first derivatives are bounded on the compact closure from the true exterior, and signed truncations above levels \(\pm\epsilon\) have compact support in \(W\) and converge in \(H^1\). Apply to the real and imaginary parts. Consequently every word in the indicated \(K_j\) applied to \(U\) still restricts to the Dirichlet eigenspace on \(W\). All these functions are restrictions of smooth solutions defined on the same connected \(G_D\); no regularity of a general eigenfunction on an edge is invoked.

First fix a single \(K\). Its cyclic span generated on \(W\) by \(U\) is finite-dimensional by the bounded-domain Dirichlet spectrum. On that span \(K\) is symmetric for the complex \(L^2(W)\) product. Indeed for smooth physical restrictions \(f,g\in H^1_0(W)\) weak integration by parts gives \(\langle f,Kg\rangle=-\int_W \nabla\bar f\cdot T\nabla g\); no regularity of the remaining boundary set is needed. A nonzero polynomial \(H\) with only real roots therefore satisfies \(H(K)U=0\) on \(W\), hence on \(G_D\) by unique continuation. Outside a large ball any finite word in rotations and translations maps \(w\) to an outgoing function of order \(O(1/r)\). This follows either from differentiating the compact-wall outgoing layer formula (rotations about the origin act tangentially at infinity), or from the differentiable far-zone expansion. Thus \(H(K)p\), a polynomial times \(p\), decays at real infinity. It is identically zero. In particular the cyclic polynomials \(p^{-1}K^j p\) span a finite-dimensional vector space.

**The polynomial degrees of the incident wave.** Put \(\ell=x\times d\); then \(L_i p=ik\ell_i p\). Conjugating the translations by \(p\) replaces \(P_i\) by \(P_i+ikd_i\), and conjugating the rotations replaces \(L_i\) by \(L_i+ik\ell_i\). On a polynomial of degree \(r\) the unique part that can raise the degree by two is multiplication by \(-k^2\ell^\top B\ell\). If it is nonzero, iteration on 1 gives nonzero degree \(2j\) for every \(j\), which is impossible. As \(\ell\) spans \(d^\perp\), polarization gives \(B|_{d^\perp\times d^\perp}=0\). In particular
\[
 B=b_0 dd^\top + d v^\top+v d^\top,\qquad v\perp d .
\]
For a vector \(a\), write \(L_a=\sum_i a_i L_i\). The \(B\)-part is now \(b_0 L_d^2+L_d L_v+L_v L_d\). Set \(\ell_v=v\cdot(x\times d)\), \(\eta=(C d)\cdot(x\times d)\). In the conjugated operator, the entire piece raising homogeneous degree by one is
\[
 {\cal H}g=2ik\ell_v L_dg+(ik L_d\ell_v-2k^2\eta)g .                 \tag{2}
\]
Indeed \(L_dp=0\), and a mixed rotation-translation product increases the degree only when its translation and its rotation both act by their plane multipliers. A derivative of the linear rotational multiplier is constant. The pure constant-coefficient translations cannot increase the degree. If \(v\ne0\), choose a real point \(x_*\) on the unit circle \(x\perp d\) at which \(\ell_v(x_*)=0\) and \(L_d\ell_v(x_*)\ne0\). Such points are the simple zeros of a nonconstant first circular harmonic. At \(x_*\) the operator (2) simply multiplies by \(ikL_d\ell_v(x_*)-2k^2\eta(x_*)\ne0\), whose imaginary part is nonzero. Therefore \({\cal H}^j1(x_*)\ne0\) for every \(j\). This is the degree-\(j\) part of \(p^{-1}K^jp\), contradicting finite dimensionality. We must have \(v=0\). Now (2) is just multiplication by \(-2k^2\eta\), so degree growth also forces \(\eta=0\), equivalently \(Cd\parallel d\).

It follows directly that \(Kp=\lambda p\) where
\[
 \lambda=-k^2d^\top A d+ik\,d\cdot\sum_{ij}C_{ij}(e_i\times e_j).
\]
Here the last term is the derivative of the rotational plane multiplier in \(P_jL_i p\). Since \(H(\lambda)=0\) and all its roots are real, the last condition of (1) follows. This proves the claimed geometric exclusion, including the indefinite rank-two case for which the degree-two term alone could disappear.

**All the room integrals at once.** Let \(V\) be the real span on \(W\) of all real and imaginary parts of all words in the \(K_j\) applied to \(U\), including the empty word. The first part of the proof makes \(V\) a finite-dimensional real invariant subspace of the Dirichlet eigenspace at \(k^2\). Every member has a unique continuation provided by its representation as a real combination of the same physical solutions on \(G_D\); two representations give the identical continuation by unique continuation. At infinity it has the form
\[
                 a\cos(kd\cdot x)+b\sin(kd\cdot x)+O(1/r).
\]
The decaying term is a finite sum of outgoing or incoming fields and stays \(O(1/r)\) under each \(K_j\). Independence of the two oscillatory terms modulo decaying functions makes \((a,b)\) uniquely defined. The map \(V\to\mathbb R^2\) recording these coefficients is onto by the two quadratures of \(U\). By (1), \(K_j\) induces multiplication by the same real \(\lambda_j=-k^2d^\top A_j d\) on both components. Its kernel (the kernel of the coefficient map) is invariant under all \(K_j\); its orthogonal complement in \(V\) is invariant as well by the real integration by parts above. The map on that two-dimensional complement is an isomorphism, so each \(K_j\) acts there as \(\lambda_j I\), as asserted. For the example take the three squared rotations about \(o\) summed together as one operator. Its tensor is \(|x-o|^2 I-(x-o)(x-o)^\top\). The normals on spherical faces are radial and the normals on conic faces are perpendicular to the radial vector, hence all are eigenvectors of this tensor. Its angular matrix \(B\) is the identity, excluding all planes.

The coordinate-separation proof in the archive treats conformally separable axial meridians, and a separate proof treats complete confocal ellipsoids. Here the input is one quadratic reflection integral on the faces of any zero room. The test retains crossings when the individual candidates continue outside those faces. Second-order Helmholtz symmetry operators in the Euclidean rotation and translation algebra are classical; the calculation above does not assume a classification or a complete commuting system. [Kalnins and Miller, *Separable coordinates for three-dimensional complex Riemannian spaces*](https://projecteuclid.org/journals/journal-of-differential-geometry/volume-14/issue-2/Separable-components-for-three-dimensional-complex-riemannian-spaces/10.4310/jdg/1214434971.full)


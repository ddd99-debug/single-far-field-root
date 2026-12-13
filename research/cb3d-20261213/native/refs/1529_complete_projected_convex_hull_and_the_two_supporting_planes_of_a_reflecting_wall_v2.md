# A complete reflecting wall forces an axis parallel to the incident plane

## Statement

Fix \(k>0\), a unit direction \(d\), and the coefficient-one plane \(e^{ikd\cdot x}\) in the original three-dimensional sound-soft problem. Suppose two distinct strictly nested original obstacles have the same complete complex far field at this incidence. The quadratic first integrals of straight flight that are invariant under specular reflection on the two shell walls consist of the multiples of \(|v|^2\), with just one possible additional term,
\[
                         [(d\times(x-o))\cdot v]^2 .
\]
The additional term occurs precisely when both complete obstacles are surfaces of revolution about the same line \(o+\mathbb R d\), meaning here that their materials and walls are invariant under the entire rotation group about that line. Both the common line, when it exists, and the space modulo energy are unique. No convexity, central symmetry, or genus restriction on the originals enters the assertion. Here quadratic means a homogeneous quadratic polynomial in the velocity with smooth Euclidean free-flight coefficients, equivalently a Euclidean quadratic Killing tensor of the form below.

More generally consider the actual bounded zero chamber and its quadratic integrals in the accompanying physical proof. It suffices for the reflection conditions to hold additionally on one complete compact embedded \(C^2\) wall of a bounded solid with nonempty interior. A nontrivial integral must then be the square displayed above modulo energy and scale. Every compact connected smooth boundary of a bounded solid on which that integral is conserved has the same axis. If a room face contains a nonempty open patch of the connected, compact, real-analytic boundary of a bounded solid with nonempty interior, that boundary qualifies as the complete compact reflecting wall by analytic continuation of the reflection condition. Thus the result also applies to a crossing room with open faces from two real-analytic candidate walls; its nontrivial integral forces both complete candidates to have the same axis parallel to \(d\).

## Proof

Write the quadratic conserved quantity as
\[
 Q(x,v)=(x\times v)^TB(x\times v)+2(x\times v)^TCv+v^TAv,\qquad A=A^T,\ B=B^T,
\]
and denote its symmetric tensor by \(T_x\), so \(Q(x,v)=v^T T_x v\). This is the usual Euclidean span of symmetric products of translations and rotations for quadratic Killing tensors. The characterization is also obtained directly by polarizing the free-flight condition \((v\cdot\nabla_x)Q(x,v)=0\): it is the rank-two Killing equation. The physical zero-room theorem attached below proves \(B=bdd^T\), \(Cd\parallel d\), and \(d\cdot\sum C_{ij}(e_i\times e_j)=0\) for every such room integral. Its proof uses the actual exterior total and its plane at infinity. On a reflecting wall the condition is exactly \(T_x n\parallel n\) for its normal \(n\). If \(b=0\), \(Q\) is affine in \(x\); the attached width theorem for the complete wall shows it is a multiple of energy. We henceforth take \(b\ne0\). The argument below is geometric.

Choose oriented coordinates with \(d=e_3\), write \(x=(y_1,y_2,z)\), \(y=(y_1,y_2)\), \(v=(v_\perp,v_3)\), and \(X=(-y_2,y_1)\). Subtract \(C_{33} I\) from \(C\), which leaves \(Q\) unchanged. Its last column is now zero and its upper \(2\)-by-\(2\) block is symmetric by the physical conditions. An oriented change of transverse axes diagonalizes it, with entries \(\alpha,\beta\). Denote the first two entries of its bottom row by \(\gamma^T\). In block notation
\[
 T_x=\begin{pmatrix}M(y,z)&W(y)\\ W(y)^T&c\end{pmatrix},\quad
 W(y)=w_0+Ny,\quad N=\begin{pmatrix}0&\alpha\\-\beta&0\end{pmatrix},
\quad c=A_{33},\quad w_0=A_{\perp3}.
\]
In fact the terms involving these diagonal entries in \(Q\) are
\(2\alpha v_1(y_2v_3-zv_2)+2\beta v_2(zv_1-y_1v_3)\). Thus
\[
 M(y,z)= A_\perp+bXX^T+X\gamma^T+\gamma X^T+(\beta-\alpha)zJ,\qquad
 J=\begin{pmatrix}0&1\\1&0\end{pmatrix}.                         \tag{1}
\]

**Horizontal support directions.** For one complete reflecting wall \(S\), let \(K\) be the planar convex hull of the projection of the closed solid it bounds onto the \(y\)-plane. This compact set has interior. For any nonzero planar support direction \(n\), each supporting point \(y\) in the original projection comes from a point of the full wall whose normal is \((n,0)\) up to scale. Symmetry of \(T_x\) and the normal-eigenvector condition then imply \(n\cdot W(y)=0\). Every maximizer in the hull is a convex combination of such projected maximizers, so the same identity holds on the whole exposed face since \(W\) is affine.

The affine flow \(\Phi_t(y)=e^{tN}y+\int_0^t e^{sN}w_0\,ds\) preserves \(K\). Indeed the support function of \(\Phi_t K\) in direction \(n\) equals the support of \(K\) at \(n(t)=e^{tN^T}n\) plus \(n\cdot\int_0^t e^{sN}w_0\,ds\). Differentiating the first term amounts to maximizing \(n'(t)\cdot y\) over its supporting face for the right derivative and minimizing for the left derivative. This follows by compactness of maximizers in the difference quotients. On the entire face the value is \(n(t)\cdot Ny=-n(t)\cdot w_0\), so both derivatives cancel the second term. The support functions agree for all \(t\).

It follows that \(e^{tN}\) preserves \(K-K\), which contains and is contained in disks of positive finite radius. Thus \(e^{tN}\) is bounded for all real \(t\). If \(N\ne0\), necessarily \(\alpha\beta>0\): negative product gives two real eigenvalues of opposite signs and zero product gives a nonzero nilpotent matrix. In particular \(W\) then has exactly one zero \(y_0\).

**Upper and lower supporting planes.** At both a highest and a lowest point of the solid the normal is parallel to \(e_3\). Hence \(W(y)=0\). If \(N\ne0\), both project to the same \(y_0\), at heights \(z_+>z_-\). Write the wall locally near each point as \(z=f_\pm(y)\), with \(\nabla f_\pm(y_0)=0\). Inserting \((-\nabla f,1)\) as an eigenvector gives
\[
                 W=(M-cI)\nabla f+(W\cdot\nabla f)\nabla f .
\]
At either point, with \(H_\pm=D^2 f_\pm(y_0)\), differentiation gives \(N=(M(y_0,z_\pm)-cI)H_\pm\). Since \(N\) is invertible, both Hessians are nonsingular. The upper one is negative definite and the lower one is positive definite. Subtraction and (1) yield
\[
 H_+^{-1}-H_-^{-1}
   =(\beta-\alpha)(z_+-z_-)\,N^{-1}J
   =(\beta-\alpha)(z_+-z_-)\operatorname{diag}(-1/\beta,1/\alpha).
\]
The left side is negative definite. Since \(\alpha\beta>0\), the right side is either zero or indefinite. This contradiction gives \(N=0\), so \(\alpha=\beta=0\). The support condition in all planar directions now gives \(w_0=0\).

**Determination of the tensor.** The tensor is block diagonal, and its transverse block minus \(cI\) is
\[
       E+b(X+\gamma/b)(X+\gamma/b)^T,\qquad
       E=A_\perp-cI-\gamma\gamma^T/b .
\]
On an open patch of \(S\) with \(0<|n\cdot d|<1\), the vertical component of the normal forces its eigenvalue to be \(c\), and the nonzero horizontal component forces this transverse block minus \(cI\) to have determinant zero. Such a patch exists because all unit normal directions occur at support points of a smooth compact solid. Its projection to the transverse plane is open by the inverse function theorem. The polynomial \(\det E+bY^T\operatorname{adj}(E)Y\) therefore vanishes for all \(Y\in\mathbb R^2\). In dimension two this forces \(E=0\). A fixed horizontal translation realizes \(X+\gamma/b=d\times(x-o)\) in transverse coordinates, proving the claimed formula for \(Q\).

For this tensor, off the axis, the normal is either parallel or perpendicular to \(d\times(x-o)\), and the type is locally constant. On a component of parallel type the constant vector \(d\) is everywhere tangent to the wall. Its line cannot leave the component in finite time: it stays at fixed positive distance from the axis, and the wall is closed and the parallel type both closed and open there. An entire line cannot lie in a compact wall. Thus \(d\times(x-o)\) is tangent everywhere and its flow preserves each of the compact reflecting walls in the statement and its bounded side. Conversely, for a wall of revolution this tangency gives specular conservation of the displayed square. If two different parallel lines were axes of one nonempty bounded wall, composition of the two half turns would be a nonzero translation preserving that wall. This proves uniqueness. For the compact real-analytic boundaries of bounded solids specified here the vanishing of \(n\times T_x n\), expressed in any analytic local normal field, propagates from one open patch by the real-analytic identity theorem. A strict nested shell bounded by the two original walls is a true zero room by Rellich and the comparison argument in the attached proof.

For the Euclidean quadratic Killing representation see the Cartesian component formula in J. T. Horwood, R. G. McLenaghan and R. G. Smirnov, *Invariant classification of orthogonally separable Hamiltonian systems in Euclidean space*, §3. The proof above does not require an orthogonally separable coordinate web or a second independent integral. [Article](https://arxiv.org/abs/math-ph/0605023)


# Supporting width theorem, the standalone complete-compact-boundary part

# The width of a closed reflecting wall and a restriction on integrable comparison chambers

## Statement

Let \(S\) be the complete compact \(C^2\) boundary of a bounded smooth solid with nonempty interior in \(\mathbb R^N\), \(N\ge2\). For unit velocities \(v\) consider a real even first integral of straight rays of the form
\[
                     I(x,v)=x\cdot\Phi(v)+a(v),\qquad v\cdot\Phi(v)=0,
\]
with \(\Phi,a\) of class \(C^2\) on the sphere. Suppose \(I(x,v)\) is invariant under specular reflection of \(v\) at every \(x\in S\). Then \(\Phi=0\) and \(a\) is constant. Convexity of the solid and polynomial dependence on velocity are unnecessary.


## Proof
**Width along a flow of unit velocities.** Denote the closure of the solid bounded by \(S\) by \(D_0\). For unit \(n\) choose any support points \(x_+,x_-\) of \(D_0\) in the directions \(n,-n\), respectively. Their outward normals are \(n,-n\). The two reflecting tangent planes have the same linear reflection on velocities. Near \(v=n\) the map \(v\mapsto-r_n(v)\), where \(r_n(v)=v-2(v\cdot n)n\), fixes \(n\) and differentiates as minus the identity on its tangent plane. Reflection invariance and evenness of \(I\) therefore give \(D_v I(x_\pm,n)[\xi]=0\) for every \(\xi\perp n\). On subtracting, with \(y=x_+-x_-\), this becomes
\[
                        y\cdot D\Phi(n)[\xi]=0.                       \tag{1}
\]
Here \(D\Phi\) is the ordinary ambient differential of the sphere map, retaining its normal component.

Let \(H(n)=y\cdot n\) be the width of \(D_0\) in direction \(n\). There is a fixed \(r>0\) such that an interior tangent ball of radius \(r\) exists at every boundary point, by compactness and the \(C^2\) tubular neighborhood. The balls at \(x_+\) and \(x_-\) have centers \(x_+-rn\) and \(x_-+rn\). Testing them in any unit direction \(m\) gives
\[
                        H(m)\ \ge\ (y-2rn)\cdot m+2r .               \tag{2}
\]
Equality holds at \(m=n\), with no uniqueness assumption on the support points.

Let \(n(t)\) be any complete orbit of the tangent vector field \(\Phi\) on the unit sphere. Then \(n''=D\Phi(n)[\Phi(n)]\), so \(y\cdot n''=0\) by (1), whereas \(n\cdot n''=-|\Phi(n)|^2\). Consequently the bounded continuous function \(h(t)=H(n(t))\) satisfies
\[
                              h''\ \ge\ 2r|\Phi(n(t))|^2
\]
in the distributional sense on \(\mathbb R\). Indeed apply (2) at time \(t\) to \(n(t+s)\) and \(n(t-s)\), subtract \(2h(t)\), and divide by \(s^2\). The remainder in the Taylor expansion is uniform on compact time intervals because the support differences \(y\) are uniformly bounded and \(n''\) is continuous. Integrating against any nonnegative smooth compactly supported test and passing to the limit proves the inequality. A bounded convex function on the entire real line is constant, so \(\Phi\) vanishes along every orbit and therefore everywhere. With \(I=a(v)\) alone, every hyperplane reflection preserves \(a\), since every normal direction is attained at a support point. The orthogonal group acts transitively, proving constancy.


# Supporting physical room theorem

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


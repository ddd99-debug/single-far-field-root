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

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


# Inner-wall shape descent for the pure-plane Gram matrix at an exact shell doublet

## Statement

Use \(C\Subset H\Subset D\), \(V=H\setminus\bar C\), \(W=D\setminus\bar C\), \(P,F,G,B_s,R_s,K_s\) from the companion file *A positive boundary Gram matrix and a finite negative-index test for a single-plane match*. The incident is always \(e^{ikd\cdot x}\) at the same \(k,d\). Fix a strictly nested pair with positive clearances and real shell eigenspace at \(k^2\) of dimension exactly two. Fix a sufficiently small \(s>0\) for that pair. The exterior housing \(D\), its collar and the full physical Cauchy traces \(F,G\) are fixed throughout. The material-outward unit normal \(\nu_C\) on \(\partial C\) points into \(V\). Choose real \(L^2(W)\)-orthonormal full shell eigenfunctions \(w_1,w_2\), and let \(v_i\) solve \(B_s(v_i,v)=\langle g_i,\gamma v\rangle\) for the two physical columns \(g_i=G e_i\). Introduce the two pairs of real inner conormals
\[
 q_i=\partial_{\nu_C}w_i,\qquad b_i=\partial_{\nu_C}v_i,\qquad
 q=(q_1,q_2)^T,\qquad b=(b_1,b_2)^T .
\]

1. Every smooth real inner normal velocity \(h\) satisfying
\[
                 \int_{\partial C}h\,qq^T=0                              \tag{1}
\]
is the initial velocity of a local smooth path of genuine inner walls preserving the exact double eigenvalue \(k^2\), both clearances locally and the number of lower full shell eigenvalues. There are precisely three independent linear conditions in (1). On these paths the exact physical Gram matrix obeys
\[
                   K'_s[h]=-\int_{\partial C}h\,bb^T.                     \tag{2}
\]
Both fields in (2) solve the full two-phase boundary test of the companion result. All shape changes are small embedded normal deformations and keep the original topology.

2. Suppose \(q(x_0)=0\) and the tangential derivative \(Dq(x_0):T_{x_0}\partial C\to\mathbb R^2\) is invertible. Then every *simple* positive eigenvalue of \(K_s\) has a strictly decreasing admissible direction (1). If \(b(x_0)\ne0\), the largest eigenvalue of \(K_s\), when positive, also admits a strictly decreasing direction when the two eigenvalues coincide. In the coincident case (2) can be made negative definite. A positive local minimum on the entire unrestricted double-eigenvalue shape set must therefore fail the applicable descent hypotheses.

3. A stronger conditional test needs no transversality. If there are three zeros of \(q\) at which the vectors \(b\) lie in three distinct nonzero real projective directions, (1) and (2) together have rank six as a map to two real symmetric \(2\times2\) matrices. Within the exact-double set every sufficiently small prescribed change of \(K_s\) is attained by a smooth inner-wall deformation. The neighborhood size is local and this conclusion does not assert that a zero matrix lies in it.

## Proof

The real quadratures that enter \(K_s\) belong to the one given incident column. The fixed collar data and the boundary operator at \(\Sigma\) are independent of changes of the inner wall. Both \(v_i\) are smooth near \(\partial C\) by ordinary boundary regularity, since the outer interface lies a positive distance away. Every smooth velocity considered here can be extended to a smooth vector field supported near \(\partial C\) away from \(\Sigma\).

**The exact double-eigenvalue constraint.** Under a finite smooth family of normal graphs on \(\partial C\), pull back the full Dirichlet energy and mass of \(W\) to a fixed reference domain. The preselected isolated two-dimensional spectral cluster varies smoothly, by a closed contour integral of the resolvent of the coercively shifted generalized eigenproblem. Transport an orthonormal basis onto the cluster by projecting the initial basis and applying its smooth inverse square-root mass Gram matrix. The symmetric \(2\times2\) matrix of the transported full Laplacian on that basis equals \(k^2 I\) precisely when both eigenvalues equal \(k^2\). At the double point its derivative in material-out normal velocity \(h\) is the Hadamard matrix
\[
                         \int_{\partial C} h\,q_i q_j .
\]
Indeed the shape derivative of the shifted form on the original eigenspace is the boundary integral \(-\int_{\partial W}(X\cdot n_W)\partial_{n_W}w_i\,\partial_{n_W}w_j\), obtained by differentiating the pulled-back energy minus \(k^2\) times the mass, and integrating the stress divergence using the two Helmholtz equations. Basis derivatives cancel because the unperturbed cluster matrix is the scalar \(k^2 I\). Here \(n_W=-\nu_C\) at the moved wall and the deformation vanishes at \(\partial D\), giving the sign displayed. A reference for the multiple-eigenvalue shape variation is [Suzuki and Tsuchiya](https://arxiv.org/abs/2309.00273).

The functions \(q_1^2,q_1q_2,q_2^2\) are independent on every nonempty open inner-wall patch. If a nonzero homogeneous real quadratic vanished there, choose a smaller open patch with \(q_1\ne0\); otherwise \(w_1\) would have vanishing Dirichlet and Neumann data on an open patch and would be zero. The continuous quotient \(q_2/q_1\) belongs to a finite set, hence is constant on a connected subpatch. The corresponding nonzero real eigenfunction combination then has zero Cauchy data there. Extension by zero across that patch and interior unique continuation on the connected shell contradict linear independence. The same argument works on smooth walls without boundary analyticity.

Choose three smooth normal velocities whose moment matrices in (1) form a basis of \(\mathrm{Sym}_2\). With a fourth arbitrary prescribed velocity satisfying (1), the finite-dimensional implicit function theorem retunes the three auxiliaries so that the transported cluster matrix stays equal to \(k^2 I\). Their retuning derivatives at zero vanish. Spectral gaps persist and keep the strict lower count and the double multiplicity fixed locally. Strict clearance and boundary topology persist for small graphs. The invertibility of \(B_s\) also persists, by pullback and the bounded inverse theorem. Its index and the shell indices stay constant, so the positivity proof in the companion result applies on this path with the same \(s\).

**Response to a change of the material.** The Eulerian derivative \(v'_i\) solves the Helmholtz equation on \(V\). At \(\partial C\) it has trace \(-h b_i\), and at \(\Sigma\) it obeys \(\partial_\nu v'_i+(1-s)P\gamma v'_i=0\). These equations follow by differentiating the inner Dirichlet trace and the fixed outer variational equation. Differentiability also follows from the invertible pulled-back variational problem and compactly supported coordinate change. Integrate \(v'_i\Delta v_j-v_j\Delta v'_i=0\) over \(V\). At \(\Sigma\) the resulting term is \(\langle g_j,\gamma v'_i\rangle\), using symmetry of \(P\); at \(\partial C\) it is \(\int_{\partial C}h b_i b_j\). Their sum is zero. Since \(G\) and \(M\) are fixed, this proves (2).

**A positive stationary eigenvalue.** If a simple positive eigenvalue with real unit eigenvector \(e\) has zero derivative for every (1), formulas (1) and (2) give a real symmetric \(L\) with the pointwise identity
\[
                    (e^Tb)^2=q^TLq\quad\text{on }\partial C.              \tag{3}
\]
Indeed the functional on smooth \(h\) on the left annihilates the kernel of the surjective three-moment map. The coefficients representing it determine \(L\), and testing by all smooth \(h\) yields (3). If the derivative is nonzero for some velocity its sign is reversed by \(-h\), so this exhausts the failure of descent.

At a transverse common zero \(x_0\), (3) gives \(e^Tb(x_0)=0\). Its quadratic Taylor coefficient on the tangent plane is
\[
       D(e^Tb)(x_0)^T D(e^Tb)(x_0)=Dq(x_0)^T L Dq(x_0).
\]
Invertibility of \(Dq\) implies that \(L\) is positive semidefinite of rank at most one. If \(L=0\), the real solution \(v_e=\sum_i e_i v_i\) has zero Cauchy data on \(\partial C\), is identically zero, and hence has zero input \(Ge\), contradicting injectivity of \(G\). Otherwise write \(L=\ell\ell^T\) and use (3) on a connected patch with \(\ell^Tq\ne0\). On that patch \(e^Tb=\pm\ell^Tq\) with a fixed sign. The real functions \(v_e\) and \(\pm\sum_i\ell_i w_i\) have identical Dirichlet and Neumann data on the patch, and thus agree throughout \(V\). The shell continuation gives \(\partial_\nu v_e=-P\gamma v_e\) at \(\Sigma\). Its imposed outer Robin equation then yields \(\gamma v_e=-(sP)^{-1}Ge\), hence \(K_s e=0\) by the companion result. This contradicts a strictly positive eigenvalue, proving the first descent assertion.

If \(K_s=\kappa I\) with \(\kappa>0\), consider the linear subspace of attainable matrices in (2) subject to (1). If it contains no negative definite matrix, separation from the open negative definite cone gives a nonzero positive semidefinite matrix \(J\) orthogonal to the subspace in the trace pairing. The same annihilator argument now gives \(b^TJb=q^TLq\) pointwise. At \(x_0\), \(b(x_0)\ne0\) implies \(J b(x_0)=0\). A nonzero such \(J\) in two real dimensions has rank one, \(J=c ee^T\) with \(c>0\). This reduces to (3), and the preceding proof forces \(K_s e=0\), again impossible. A negative definite first derivative strictly decreases the largest eigenvalue for sufficiently small positive path time.

**Six independent controls.** Any relation between the six moment functions has the form \(b^TJb=q^TLq\) for two real symmetric matrices. At the three specified zeros of \(q\), the quadratic on the left has three distinct real projective roots. Hence \(J=0\) and independence of the three shell moments gives \(L=0\). Choose six velocities giving an invertible derivative for the joint map taking an inner shape to its transported cluster matrix and to \(K_s\). Finite-dimensional inverse mapping and retuning the target cluster to \(k^2 I\) give the last assertion.

The conormal zeros and their rank conditions are explicit geometric hypotheses. On a rotation-invariant doublet consisting of two azimuth-independent functions, \(q\) depends on one meridional coordinate and a transverse zero in the two-dimensional inner surface is impossible. The descent argument using a transverse zero therefore does not decide that axial sector. The three projective-direction test remains available when both obstacles and the actual coefficient-one incident plane are invariant under the same rotations, if the three zero orbits occur at distinct meridional coordinates and one varies the inner wall by real axisymmetric velocities; all six moment functions are then themselves axisymmetric, and axisymmetric testing gives the same rank proof.

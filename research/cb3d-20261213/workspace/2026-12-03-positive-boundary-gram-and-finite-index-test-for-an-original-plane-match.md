# A positive boundary Gram matrix and a finite negative-index test for a single-plane match

## Statement

Fix \(k>0\), \(d\in S^2\), and the unit plane \(p(x)=e^{ikd\cdot x}\). Let \(C\Subset D\) be bounded connected sound-soft solids with smooth compact connected full boundaries and connected exteriors. Assume that the physical total field \(U_D=p+u_D^{\rm sc}\), with the full Sommerfeld condition, continues through \(\Gamma=\partial D\) into a collar. A real-analytic \(\Gamma\) suffices. Choose the inner parallel surface \(\Sigma=\partial H\) at sufficiently small positive depth, within the clearance of \(C\), and put
\[
 S=D\setminus\bar H,\qquad V=H\setminus\bar C,\qquad W=D\setminus\bar C.
\]
Use the normal \(\nu\) directed out of \(H\). The real columns \(F=(\Re U_D,\Im U_D)|_\Sigma\) and \(G=(\partial_\nu\Re U_D,\partial_\nu\Im U_D)|_\Sigma\) refer to the continued physical field. Write \(Y=H^{1/2}(\Sigma;\mathbb R)\). Let \(P:Y\to Y'\) be the collar Dirichlet-to-Neumann map with zero trace on \(\Gamma\) and the outward normal of \(S\) at \(\Sigma\), namely \(-\nu\). Then \(P\) is coercive and symmetric, \(PF=-G\), and \(M=F^*G=-F^*PF\) is negative definite. Transposes below use real trace duality.

On \(X=\{v\in H^1(V;\mathbb R):v|_{\partial C}=0\}\) write \(\gamma v=v|_\Sigma\) and
\[
 a(v,w)=\int_V(\nabla v\cdot\nabla w-k^2vw),\qquad
 A=a+\gamma^*P\gamma .
\]
Let \(n\) count the full Dirichlet eigenvalues of \(W\) strictly below \(k^2\), with multiplicity. Let \(E\subset X\) consist of the restrictions to \(V\) of the real full Dirichlet eigenspace at \(k^2\), let \(m=\dim E\) (possibly zero), and put
\[
                 r=\dim(\gamma E\cap\operatorname{ran}F).
\]

1. For every sufficiently small \(s>0\), the real Robin form \(B_s=a+(1-s)\gamma^*P\gamma\) is invertible as \(X\to X'\). For \(h\in Y'\) let \(v_h\in X\) solve \(B_s(v_h,w)=\langle h,\gamma w\rangle\) for all \(w\in X\), and write \(R_s h=\gamma v_h\). Then
\[
 T_s=R_s+(sP)^{-1}:Y'\longrightarrow Y,\qquad
 K_s=G^*T_sG=G^*R_sG-\tfrac1s M                                      \tag{1}
\]
are symmetric and positive semidefinite. There is no hypothesis on the Neumann eigenvalue count of \(V\). For each \(e\in\mathbb R^2\),
\[
 e\in\ker K_s\quad\Longleftrightarrow\quad Fe\in\gamma E.
\]
In particular \(\dim\ker K_s=r\), and the two true complete far fields are identical for the original unit plane precisely when \(K_s=0\), equivalently \(\operatorname{tr}K_s=0\). Each entry of (1) uses the true outer collar data and two real solves on the whole of \(V\). If \(B_1=a\) is invertible and has negative index \(n+m\), the same statements hold at \(s=1\) with the ordinary mixed Neumann-to-Dirichlet map.

2. The two-phase positive collar projection
\[
 P_2=PF(F^*PF)^{-1}F^*P=-GM^{-1}G^*,\qquad Q=P-P_2
\]
has \(Q\ge0\) and \(\ker Q=\operatorname{ran}F\). Put \(A_\tau=A-\tau\gamma^*Q\gamma\). For every sufficiently small positive \(\tau\),
\[
                 {\rm ind}_-(A_\tau)=n+m-r,\qquad
                 \dim\ker A_\tau=r.                                    \tag{2}
\]
Thus \(r=2\) is equivalent to the equality of the first count to \(n+m-2\) for all sufficiently small positive \(\tau\). For every \(0<\tau\le1\) the same count is at least \(n+m-r\). At \(\tau=1\) the form is \(a+\gamma^*P_2\gamma\), whose boundary term has rank two. An upper bound of \(n+m-2\) for its strict negative count suffices for a pure-plane match. When \(m=2\) this upper bound is simply \(n\). The converse at this endpoint would additionally require excluding other eigenvalues that descend below zero between \(\tau=0\) and \(\tau=1\).

These are criteria for the specified nested physical pair. The two-real-dimensional null requirement retains both phases of the original plane. The parameter \(s\) belongs only to an interior diagnostic solve. All assertions also hold in the rotation-invariant real subspace if both solids and the incident plane are invariant under the same rotations about an axis, with \(n,m,E\) then computed only in that subspace.

## Proof

The thin collar admits a tubular normal chart with uniformly comparable metric and density. Normal integration from the zero wall \(\Gamma\) yields \(\|w\|_{L^2(S)}^2\le c t^2\|\nabla w\|_{L^2(S)}^2\) for every \(w\) with zero trace on \(\Gamma\). Choose the depth \(t>0\) with \(c k^2t^2<1\). The collar energy \(\int_S(|\nabla w|^2-k^2 w^2)\) is then equivalent to the squared \(H^1\) norm on that space. The minimizer with trace \(\phi\in Y\) on \(\Sigma\) solves the collar Helmholtz problem uniquely. The trace theorem and a bounded lifting give equivalence of its energy \(\langle P\phi,\phi\rangle\) to \(\|\phi\|_Y^2\). Green's formula gives symmetry and \(PF=-G\). Continuation to this collar follows, for analytic \(\Gamma\), from analytic elliptic boundary regularity and analytic Cauchy continuation across the noncharacteristic surface, patched in normal neighborhoods of the compact wall.

If \(Fe=0\), the collar quadrature with that coefficient is zero by uniqueness and therefore zero throughout the exterior by continuation. For nonzero \(e\), the quadrature of \(p\) has nonzero fixed oscillation along a ray parallel to \(d\), while the scattered quadrature is \(O(1/|x|)\). This proves \(F\) injective, and strict positivity of \(P\) proves the assertion about \(M\). Both \(V\) and \(W\) are connected. For \(V\), use the path in the full exterior of \(C\) from any point to infinity until its first contact with \(\partial H\). Starting from each point, this reaches the connected interior tubular strip adjacent to \(\partial H\), disjoint from \(C\). The proof for \(W\) uses \(\partial D\) in the same way.

**Eliminating the collar.** Glue every \(v\in X\) to its minimizing collar extension of \(\gamma v\). Any member of \(H^1_0(W)\) is uniquely this extension plus a function in \(H^1_0(S)\), extended by zero. The summands are orthogonal in the full Dirichlet energy shifted by \(k^2\), and the second summand is positive. Thus \({\rm ind}_-(A)=n\), \(\ker A=E\), and \(\dim E=m\). If \(w\in E\) has zero trace on \(\Sigma\), its collar field is zero, and unique continuation on the connected \(W\) gives \(w=0\). Hence \(\gamma|_E\) is injective.

For \(Fe\in\gamma E\) the collar part of the corresponding eigenfunction equals the known continued quadrature by uniqueness of collar Dirichlet data. At \(\Sigma\) their \(\nu\)-derivatives agree and equal \(Ge\). The shell eigenfunction and the exterior quadrature therefore join across \(\Gamma\) and continue to the sound-soft boundary of \(C\). If both columns fit, their complex combination equals \(U_D\) in the exterior of \(D\), has the given incident and outgoing parts there, and solves the true exterior problem of \(C\). Exterior Dirichlet uniqueness yields equal complete far fields. Conversely equality of the far fields implies equality outside \(D\) by Rellich's lemma and unique continuation. The two restrictions of the physical inner-obstacle solution to \(W\) are full real Dirichlet eigenfunctions with the prescribed two collar traces. This proves the equivalence to \(r=2\).

**Negative indices near zero.** The form \(A\) is bounded and Fredholm on \(X\) with its \(H^1\) norm. Indeed \(A+c\|\cdot\|_{L^2(V)}^2\) is coercive for sufficiently large \(c\), and the \(L^2\) term is compact in the energy space. The same reasoning applies to forms with the nonnegative boundary terms used below. Represent \(A\) by a bounded symmetric operator in the energy Hilbert space. On \(E^\perp\) its restriction is invertible and has negative index \(n\). For a bounded nonnegative form \(L\), eliminate this complementary block in \(A-\epsilon L\) for small positive \(\epsilon\). Its negative index is still \(n\). The remaining finite matrix on \(E\) is
\[
                -\epsilon L|_E+O(\epsilon^2)
\]
in operator norm, by block Gaussian elimination. Every \(e\in E\) annihilated by \(L|_E\) also annihilates all of \(L\), by positivity and Cauchy–Schwarz. It lies exactly in the radical of the perturbed full form. On the complementary part of \(E\), the first-order matrix is strictly negative. This proves the exact negative and zero counts for each sufficiently small positive \(\epsilon\), including \(m=0\).

Taking \(L=\gamma^*P\gamma\) gives \(B_s\) invertible with negative index \(n+m\), since \(\gamma|_E\) is injective. For the second choice, completion of a square yields
\[
 \langle Q\phi,\phi\rangle
      =\min_{e\in\mathbb R^2}\langle P(\phi-Fe),\phi-Fe\rangle .
\]
Thus \(Q\ge0\), \(\ker Q=\operatorname{ran}F\), and the radical of \((\gamma^*Q\gamma)|_E\) has dimension \(r\). The preceding elimination gives (2). For any \(0<\tau\le1\), take a negative \(n\)-space for \(A\) and adjoin an \((m-r)\)-dimensional complement in \(E\) to that radical. On this direct sum \(A_\tau\) is strictly negative: \(A\) is strictly negative for a nonzero component in its negative space, while the second term is strictly negative on a nonzero pure component of the chosen complement in \(E\). The lower bound and the sufficient endpoint criterion follow.

**Positivity of the complete boundary map.** Equip \(X\oplus Y\) with the bounded nondegenerate symmetric form
\[
       \mathcal B((v,\phi),(w,\psi))
                =B_s(v,w)+s\langle P\phi,\psi\rangle .
\]
Its negative index is \(n+m\) and its representing operator is invertible. On the graph \(Z=\{(v,\gamma v):v\in X\}\), its restriction equals \(A\), so the restricted index is \(n\) and the radical is the graph of \(E\). For \(h\in Y'\) define \(z_h=(v_h,-(sP)^{-1}h)\). It is \(\mathcal B\)-orthogonal to \(Z\) and
\[
                    \mathcal B(z_h,z_h)=\langle h,T_s h\rangle.
\]
If the right side were negative, \(z_h\) together with a negative \(n\)-space in \(Z\) would span a negative \((n+1)\)-space. Its orthogonal complement in the nondegenerate full form is nondegenerate, of negative index \(m-1\), and would contain the totally isotropic \(m\)-dimensional graph of \(E\). For \(m=0\) the negative \((n+1)\)-space already exceeds the full index. For \(m>0\), diagonalize the invertible bounded selfadjoint representing operator on the complement by its positive and negative spectral spaces. Projection from any totally isotropic subspace to the negative spectral space is injective, since a nonzero vector in the positive space has strictly positive form. The claimed isotropic dimension is impossible. This proves \(T_s\ge0\). Symmetry follows from the defining variational solve and symmetry of \(P\). Exactly the same argument works for any specified \(s>0\) for which \(B_s\) is invertible with negative index \(n+m\), in particular at the stated Neumann endpoint.

For \(e\in\mathbb R^2\), positivity and Cauchy–Schwarz on the complete boundary dual give
\[
 e^TK_s e=0\quad\Longleftrightarrow\quad T_sGe=0
       \quad\Longleftrightarrow\quad
              \gamma v_{Ge}=-(sP)^{-1}Ge=Fe/s .
\]
In this case the variational Robin equation gives \(\partial_\nu v_{Ge}=Ge-(1-s)PFe/s=Ge/s\). The solution \(s v_{Ge}\) therefore joins the physical collar quadrature with both of its traces. It extends to an element of the full shell Dirichlet eigenspace. Conversely if \(Fe\in\gamma E\), the corresponding shell eigenfunction \(w\) has \(\partial_\nu w=Ge\), \(P\gamma w=-Ge\), and \(B_s(w,\cdot)=s\langle Ge,\gamma\cdot\rangle\) on \(V\). Hence \(v_{Ge}=w/s\), giving equality. This proves all the equivalences in (1). In the natural Hilbert structure of \(Y'\), the corresponding selfadjoint positive operator has a positive square root; (1) is the Gram form of the two columns after applying that square root, with the Riesz identification of \(Y\) and \(Y'\).

For axial rotations all forms, trace operators, collar extensions, and interior solves commute with the rotations of the pair. The true exterior field belongs to the invariant sector for axial incidence. Averaging test functions around the axis shows that a variational identity for invariant fields tested only against invariant functions holds for every test function. The proof thus applies verbatim in that closed sector, with its own dimensions and counts.

This diagnostic supplies an exact target even for resonant shells. No pair with zero matrix, or a uniform lower bound on its trace for unrestricted geometries, is obtained here.

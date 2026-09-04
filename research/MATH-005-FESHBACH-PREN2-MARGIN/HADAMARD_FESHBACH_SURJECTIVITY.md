# Hadamard--Feshbach surjectivity

## Fixed-space spectral reduction

Let \(\Gamma_+^0=\partial D_+^0\), and keep \(D_-^0\) fixed. For the
finite parameter \(p=(t,a_0,a_c,a_s)\), put
\(H_p=th_*+a_0h_0+a_ch_c+a_sh_s\). For small real \(p\), let

\[
 \Gamma_+(p)=\{x+H_p(x)\nu_+(x):x\in\Gamma_+^0\}.
\tag{H.1}
\]

Choose an outer-wall collar
\(x=y-s\nu_+(y)\), \(y\in\Gamma_+^0\), \(0\le s<\rho\), and a smooth
cutoff \(\chi\) equal to one at \(s=0\) and zero for \(s\ge2\rho/3\).
Define

\[
 \Phi_p(y-s\nu_+(y))
 =y-s\nu_+(y)+\chi(s)H_p(y)\nu_+(y)
\tag{H.1a}
\]

in the collar and set \(\Phi_p=\mathrm{id}\) elsewhere. After decreasing
the parameter ball, \(D\Phi_p\) is uniformly close to the identity, so
\(\Phi_p:\Omega_0\to\Omega_p\) is an orientation-preserving smooth
diffeomorphism, is the identity near \(\Gamma_-^0\), and has (H.1) as its
outer trace. Write

\[
 J_p=\det D\Phi_p>0,
 \qquad G_p=D\Phi_p^{-1}D\Phi_p^{-T}.
\tag{H.1b}
\]

Both coefficient fields are real analytic in \(p\) in every fixed smooth
coefficient norm required below. The map

\[
 U_p:L^2(\Omega_0)\longrightarrow L^2(\Omega_p),
 \qquad (U_pv)(\Phi_p(x))=J_p(x)^{-1/2}v(x),
\tag{H.1c}
\]

is unitary. Direct change of variables gives the pulled operator

\[
 A_p:=U_p^{-1}(-\Delta^D_{\Omega_p})U_p,
 \qquad
 A_pv=-J_p^{-1/2}\operatorname{div}
 \left(J_pG_p\nabla(J_p^{-1/2}v)\right).
\tag{H.1d}
\]

Set

\[
 {\cal D}=H^2(\Omega_0)\cap H_0^1(\Omega_0),
 \qquad {\cal H}=L^2(\Omega_0).
\tag{H.1e}
\]

Composition by \(\Phi_p\) and multiplication by \(J_p^{\pm1/2}\) are
isomorphisms on \(H^2\) and preserve zero trace. Global Dirichlet
\(H^2\)-regularity on the smooth domains therefore gives
\(D(A_p)={\cal D}\) as a set for every small real \(p\). Formula (H.1d)
and product estimates give

\[
 p\longmapsto A_p\quad\hbox{real analytic in }
 {\cal B}({\cal D},{\cal H}).
\tag{H.1f}
\]

Unitary equivalence makes each \(A_p\) self-adjoint, and Rellich compactness
makes its resolvent compact. This proves the asserted common-domain analytic
operator family rather than assuming it.

For \(z\) on a positively oriented circle \(\gamma\) enclosing \(k^2\)
and no other point of \(\sigma(A_0)\), the map
\(z-A_0:{\cal D}\to{\cal H}\) is an isomorphism. Compactness of \(\gamma\)
and (H.1f) make
\(\|(A_p-A_0)(z-A_0)^{-1}\|_{{\cal B}({\cal H})}<1\) uniformly on
\(\gamma\) for small \(p\). After complexifying the finite parameter, the
coefficient operations in (H.1d) remain holomorphic in a smaller
polydisc. The exact factorization gives the locally normally convergent
series, uniformly on \(\gamma\),

\[
 (z-A_p)^{-1}
 =(z-A_0)^{-1}\sum_{m=0}^{\infty}
 \left[(A_p-A_0)(z-A_0)^{-1}\right]^m
 \quad\hbox{in }{\cal B}({\cal H},{\cal D}).
\tag{H.1g}
\]

Thus \(p\mapsto(z-A_p)^{-1}\) is real analytic in the stronger
\({\cal B}(L^2,H^2\cap H_0^1)\) topology.

Consequently, for small \(p\),

\[
 P(p)=\frac{1}{2\pi i}\int_\gamma (z-A_p)^{-1}\,dz
\tag{H.2}
\]

is analytic in \({\cal B}({\cal H},{\cal D})\). Shrink the parameter
neighborhood so that
\(\delta:=\lVert P(p)-P(0)\rVert_{{\cal B}({\cal H})}<1\). If
\(x\in\operatorname{ran}P(0)\) and \(P(p)x=0\), then
\(\lVert x\rVert\leq\delta\lVert x\rVert\), so \(x=0\). Thus
\(P(p)|_{\operatorname{ran}P(0)}\) is injective and
\(2\leq\dim\operatorname{ran}P(p)\). Interchanging \(P(0)\) and \(P(p)\)
gives the reverse inequality. Hence \(P(p)\) has rank two. Starting from
the real orthonormal basis
\((\phi_c,\phi_s)\) in (B.7), set

\[
 v_j(p)=P(p)\phi_j,\qquad
 e_j(p)=\sum_{\ell=c,s}v_\ell(p)
       [G(p)^{-1/2}]_{\ell j},
 \quad
 G_{\ell j}(p)=\langle v_j(p),v_\ell(p)\rangle.
\tag{H.3}
\]

Here \(G(p)=I+E(p)\), with \(E(p)\) analytic and \(\lVert E(p)\rVert<1\)
after one more shrink. The locally uniformly convergent finite-matrix series

\[
 G(p)^{-1/2}=\sum_{m=0}^{\infty}{-1/2\choose m}E(p)^m
\tag{H.3a}
\]

is the positive inverse square root and is analytic. Thus
\((e_c,e_s)\) is a real-analytic real orthonormal frame for the exact Riesz
subspace in the \(H^2\) topology. Define the exact reduced matrix

\[
 M(p)_{ij}=\langle A_pe_j(p),e_i(p)\rangle,
 \qquad i,j\in\{c,s\}.
\tag{H.4}
\]

This is a real symmetric \(2\times2\) matrix. It is not a formal
first-order effective Hamiltonian: it is the matrix of the full perturbed
operator on its exact invariant two-dimensional spectral subspace.

## Multiple-eigenvalue Hadamard matrix

For a normal velocity \(h\) at \(H=0\), let \(u_j(s)\) be the physical
representative of the analytic frame along the deformation \(sh\), and
write \(\dot u_j\) for its Eulerian derivative.  Differentiating the
Dirichlet condition on the moving wall gives

\[
 \dot u_j=-h\,\partial_{\nu_+}\phi_j
 \quad\text{on }\Gamma_+^0,
\qquad
 \dot u_j=0\quad\text{on }\Gamma_-^0.
\tag{H.5}
\]

Because the frame is \(L^2(\Omega_s)\)-orthonormal and its boundary values
vanish,

\[
 \langle\dot u_j,\phi_i\rangle+
 \langle\phi_j,\dot u_i\rangle=0.
\tag{H.6}
\]

Differentiate the physical energy representation

\[
 M_{ij}(sh)=
 \int_{\Omega_{sh}}\nabla u_j(sh)\cdot\nabla u_i(sh)\,dx.
\]

The transport formula contributes
\(\int_{\Gamma_+^0}h\,
\partial_{\nu_+}\phi_j\partial_{\nu_+}\phi_i\,dS\), because tangential
derivatives of a zero Dirichlet trace vanish.  Green's formula applied to
the two volume derivatives, using
\(-\Delta\phi_i=k^2\phi_i\), contributes the \(k^2\) multiple of (H.6)
plus two boundary terms.  By (H.5), the latter sum is minus twice the
transport term.  The normalization term vanishes, leaving

\[
 DM(0)[h]_{ij}
 =-\int_{\Gamma_+^0}
 h\,\partial_{\nu_+}\phi_i\,
     \partial_{\nu_+}\phi_j\,dS.
\tag{H.7}
\]

Equivalently, in the fixed-space calculation there is no surviving
frame-derivative term in (H.7).  Indeed \(A(0)=k^2I\) on the
Riesz space, and differentiation of
\(\langle e_j(H),e_i(H)\rangle=\delta_{ij}\) cancels the two terms
containing \(De_j\) and \(De_i\).  The sign in (H.7) uses the shell outward
normal on the moving outer wall; this is the same vector as the outer
obstacle normal \(\nu_+\).

The formula is also independent of the analytic orthonormal gauge.  A
second frame changes \(M\) to \(O(H)^{T}M(H)O(H)\).  At the scalar base
matrix \(k^2I\), its derivative is conjugated by the constant \(O(0)\);
the assertion that the derivative spans all real symmetric matrices, and
the later scalar-matrix equation, are therefore intrinsic.

## Three controls and their exact matrix

Use toroidal coordinates from (B.9) and set

\[
 h_0=1,\qquad
 h_c=\cos(2n\theta),\qquad
 h_s=\sin(2n\theta).
\tag{H.8}
\]

By (B.11)--(B.12) and exact angular integration,

\[
\begin{aligned}
 DM(0)[h_0]&=-\pi C_+
 \begin{pmatrix}1&0\\0&1\end{pmatrix},\\
 DM(0)[h_c]&=-\frac{\pi C_+}{2}
 \begin{pmatrix}1&0\\0&-1\end{pmatrix},\\
 DM(0)[h_s]&=-\frac{\pi C_+}{2}
 \begin{pmatrix}0&1\\1&0\end{pmatrix}.
\end{aligned}
\tag{H.9}
\]

For example,

\[
 \int_0^{2\pi}\cos(2n\theta)\cos^2(n\theta)\,d\theta
 =\frac{\pi}{2},
\quad
 \int_0^{2\pi}\sin(2n\theta)\cos(n\theta)\sin(n\theta)\,d\theta
 =\frac{\pi}{2}.
\tag{H.10}
\]

The other entries in (H.9) follow from the same product identities.  Since
\(C_+>0\), these three matrices are a basis of
\(\operatorname{Sym}(2,\mathbb R)\).

More explicitly, for

\[
 {\cal F}(H)=
 (M_{cc}(H)-k^2,\ M_{ss}(H)-k^2,\ M_{cs}(H)),
\tag{H.11}
\]

the derivative with respect to coefficients
\((a_0,a_c,a_s)\) of \(a_0h_0+a_ch_c+a_sh_s\) is

\[
 D_a{\cal F}(0)=
 \begin{pmatrix}
 -\pi C_+&-\pi C_+/2&0\\
 -\pi C_+& \pi C_+/2&0\\
 0&0&-\pi C_+/2
 \end{pmatrix},
\quad
 \det D_a{\cal F}(0)=\frac{\pi^3C_+^3}{2}\ne0.
\tag{H.12}
\]

This is the required three-control surjectivity, including the scalar
direction which pins the common eigenvalue to the prescribed value \(k^2\).

## A genuine free direction

Let

\[
 h_*(\alpha,\theta)
 =(2+\sin\alpha)\cos\theta+
   \sin((2n+1)\theta).
\tag{H.13}
\]

Its angular Fourier support is
\(\{\pm1,\pm(2n+1)\}\), whereas each product
\(\partial_{\nu_+}\phi_i\,\partial_{\nu_+}\phi_j\) in (H.7) has support
only in \(\{0,\pm2n\}\).  Hence exact orthogonality gives

\[
 DM(0)[h_*]=0.
\tag{H.14}
\]

Thus \(h_*\) is not a disguised fourth control: it lies in the kernel of
the complete first-order Feshbach map.  Its two deliberately unmatched odd
frequencies will survive the order-\(t^2\) control correction and eliminate
every common Euclidean symmetry.

## What this file proves

Equations (H.9)--(H.12) give an explicit isomorphism from three physical
outer-boundary velocities onto the three entries of the real symmetric
reduced matrix.  Equation (H.14) supplies an independent free direction.
No generic codimension assertion is being substituted for either fact.

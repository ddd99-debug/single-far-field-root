# Hadamard--Feshbach surjectivity

## Fixed-space spectral reduction

Let \(\Gamma_+^0=\partial D_+^0\), and keep \(D_-^0\) fixed.  For a
small real scalar height \(H\) on \(\Gamma_+^0\), let

\[
 \Gamma_+(H)=\{x+H(x)\nu_+(x):x\in\Gamma_+^0\}.
\tag{H.1}
\]

A tubular extension gives a diffeomorphism \(\Phi_H:\Omega_0\to\Omega_H\)
which is the identity near \(\Gamma_-^0\) and has (H.1) as its outer
trace.  Conjugating the Dirichlet Laplacian by the unitary map containing
the square root of the volume Jacobian gives a self-adjoint compact-resolvent
operator \(A(H)\) on \(L^2(\Omega_0)\).  In every finite-dimensional family
of the heights used below, \(A(H)\) is a real-analytic family with common
domain \(H^2(\Omega_0)\cap H_0^1(\Omega_0)\).

Choose a positively oriented circle \(\gamma\) around \(k^2\) which contains
no other point of \(\sigma(A(0))\).  For small \(H\),

\[
 P(H)=\frac{1}{2\pi i}\int_\gamma (z-A(H))^{-1}\,dz
\tag{H.2}
\]

is analytic and has rank two.  Starting from the real orthonormal basis
\((\phi_c,\phi_s)\) in (B.7), set

\[
 v_j(H)=P(H)\phi_j,\qquad
 e_j(H)=\sum_{\ell=c,s}v_\ell(H)
       [G(H)^{-1/2}]_{\ell j},
 \quad
 G_{\ell j}(H)=\langle v_j(H),v_\ell(H)\rangle.
\tag{H.3}
\]

The positive inverse square root is analytic near the identity.  Thus
\((e_c,e_s)\) is a real-analytic real orthonormal frame for the exact Riesz
subspace.  Define the exact reduced matrix

\[
 M(H)_{ij}=\langle A(H)e_j(H),e_i(H)\rangle,
 \qquad i,j\in\{c,s\}.
\tag{H.4}
\]

This is a real symmetric \(2\times2\) matrix.  It is not a formal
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

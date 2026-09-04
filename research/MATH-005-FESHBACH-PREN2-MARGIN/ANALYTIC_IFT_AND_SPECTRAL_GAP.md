# Analytic IFT and the fixed spectral gap

## The four-parameter deformation

With the four heights from (H.8) and (H.13), define

\[
 H(t,a)=t h_*+a_0h_0+a_ch_c+a_sh_s,
 \qquad a=(a_0,a_c,a_s)\in\mathbb R^3.
\tag{I.1}
\]

For sufficiently small \((t,a)\), this is an embedded real-analytic normal
graph, it stays disjoint from the fixed inner torus, and its bounded side
contains \(D_-^0\).  Let \(M(t,a)\) be the exact Riesz-space matrix (H.4)
and put

\[
 {\cal F}(t,a)=
 \bigl(M_{cc}(t,a)-k^2,\,
       M_{ss}(t,a)-k^2,\,
       M_{cs}(t,a)\bigr).
\tag{I.2}
\]

The collar construction (H.1a)--(H.1f), the explicit
\({\cal B}(L^2,H^2\cap H_0^1)\) Neumann-series resolvent (H.1g), and the
Gram normalization (H.3) prove that the pulled operator, Riesz projection,
normalized \(H^2\) frame, and therefore \({\cal F}\) are real analytic in
the four real parameters. At the seed,

\[
 {\cal F}(0,0)=0,\qquad
 D_a{\cal F}(0,0)\text{ is invertible}
\tag{I.3}
\]

by (H.12).  The real-analytic implicit-function theorem consequently gives
\(\epsilon>0\) and a unique real-analytic function

\[
 a:(-\epsilon,\epsilon)\longrightarrow\mathbb R^3,
 \qquad a(0)=0,
\tag{I.4}
\]

such that

\[
 {\cal F}(t,a(t))=0
 \quad\text{for every }|t|<\epsilon.
\tag{I.5}
\]

Because \(D_t{\cal F}(0,0)=0\) by (H.14), differentiating (I.5) gives

\[
 a'(0)=0,\qquad a(t)=O(t^2).
\tag{I.6}
\]

The resulting family is

\[
 D_+(t)=\text{the bounded domain enclosed by }
 \Gamma_+\bigl(H(t,a(t))\bigr),\qquad D_-(t)=D_-^0.
\tag{I.7}
\]

Shrinking \(\epsilon\) once makes every pair in (I.7) strict nested with
connected physical exteriors.

## Exact prescribed double eigenvalue

Equation (I.5), not just its derivative, says

\[
 M(t,a(t))=k^2I_2.
\tag{I.8}
\]

The range of \(P(t,a(t))\) is an exact invariant subspace for the full
Dirichlet Laplacian.  Thus (I.8) implies

\[
 \dim_{\mathbb C}
 \ker(-\Delta^D_{\Omega_t}-k^2)\ge2,
 \qquad
 \Omega_t=D_+(t)\setminus\overline{D_-^0}.
\tag{I.9}
\]

This conclusion does not identify two approximate cluster eigenvalues or
merely force their first derivatives to agree.  Both eigenvectors in the
exact Riesz subspace solve the exact equation at the authority-fixed
spectral value \(k^2\).

## Preservation of rank and exclusion of a third eigenvalue

Let

\[
 g_0=\operatorname{dist}
 \bigl(k^2,\sigma(-\Delta^D_{\Omega_0})\setminus\{k^2\}\bigr)>0
\tag{I.10}
\]

and take \(\gamma=\{z:|z-k^2|=g_0/3\}\) in (H.2). The uniform
factorization and Neumann series in (H.1g) allow \(\epsilon\) to be reduced
so that \(\gamma\) remains in the resolvent set and

\[
 \operatorname{rank}P(t,a(t))=\operatorname{rank}P(0)=2.
\tag{I.11}
\]

Every eigenvector at the value \(k^2\) lies inside \(\gamma\) and hence in
\(\operatorname{ran}P(t,a(t))\).  Equations (I.9) and (I.11) therefore
give the exact statement

\[
 \boxed{
 \dim_{\mathbb C}
 \ker(-\Delta^D_{\Omega_t}-k^2)=2.
 }
\tag{I.12}
\]

In particular a third eigenvalue cannot enter at \(k^2\): it would produce
a third independent vector in a rank-two Riesz range.  The same contour
also proves that \(k^2\) remains isolated.

## A symmetry-neutral subarc

The central member \(t=0\) is intentionally the symmetric toroidal seed.
The next file proves that every member with
\(0<|t|<\epsilon\) has trivial common Euclidean stabilizer.  If a family
whose parameter interval contains only symmetry-neutral pairs is desired,
choose any \(t_0\in(0,\epsilon)\), restrict to
\(|s|<\min(t_0,\epsilon-t_0)/2\), and relabel

\[
 (D_-^0,D_+(t_0+s))
\tag{I.13}
\]

by \(s\).  It is a real-analytic one-parameter strict-nested family, every
member has the exact isolated multiplicity-two eigenvalue \(k^2\), and no
member relies on the seed symmetry.

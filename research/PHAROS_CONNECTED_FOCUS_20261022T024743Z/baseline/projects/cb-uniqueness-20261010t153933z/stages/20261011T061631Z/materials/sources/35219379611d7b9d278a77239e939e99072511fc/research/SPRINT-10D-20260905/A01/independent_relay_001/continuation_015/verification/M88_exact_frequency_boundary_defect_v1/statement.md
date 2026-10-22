# Exact auxiliary obstructions to continuation from a real Helmholtz frequency

Packet identifier: `C015_complex_frequency_boundary_defect`.

Status: author-side normalized auxiliary statement, prepared for a fresh verifier to be submitted separately by the root. No fresh verdict is contained or asserted here.

Scope: these statements concern entire Helmholtz functions, an interior Dirichlet operator, and elementary parameter dependence. They do not construct physical scattering solutions or a pair of obstacles with the same far field. They do not add frequency data to the original fixed-real-frequency, fixed coefficient-one plane-wave problem. Neither terminal alternative of that problem is asserted. No theorem of the journal version of Liu--Sun--Zhang is used as a proof dependency.

All Sobolev and Hilbert spaces below are complex. On an open set O, write

\[
(f,g)_O=\int_O f\overline g,\qquad
a_O(f,g)=\int_O\nabla f\cdot\nabla\overline g,
\]

with the inner product linear in its first argument. Define
\(H_0^1(O)=\overline{C_c^\infty(O)}^{H^1(O)}\).
A zero-Dirichlet weak Helmholtz solution at frequency k is a function
\(u\in H_0^1(O)\) satisfying

\[
a_O(u,\psi)=k^2(u,\psi)_O
\quad\text{for every }\psi\in H_0^1(O). \tag{W}
\]

Here k² is the algebraic square, not |k|². No pointwise boundary trace on an arbitrary rough open set is silently substituted for membership in H_0^1.

## T1. An entire ball family and its exact boundary defect

Fix an arbitrary real k0>0 and put R=π/k0. For z∈C and x∈C³ define

\[
w_z(x)=\sum_{m=0}^\infty
 \frac{(-z^2(x_1^2+x_2^2+x_3^2))^m}{(2m+1)!}. \tag{1}
\]

This is jointly entire in (z,x), and \((\Delta_x+z^2)w_z=0\). For real x and r=|x| it equals sin(zr)/(zr), with the removable values at zr=0 defined by (1). In particular w_z(0)=1.

Let B=B_R(0)⊂R³ and \(u=w_{k_0}|_B\). Then u is nonzero, belongs to H_0^1(B), satisfies (W) with k=k0, and has

\[
u|_{\partial B}=0,\qquad \partial_\nu u=-1/R,
\qquad \|u\|_{L^2(B)}^2=2\pi R/k_0^2. \tag{2}
\]

For every real ε>0 set zε=k0+iε, and let

\[
t_\varepsilon=w_{z_\varepsilon}|_{\partial B},\quad
q_\varepsilon=\partial_\nu w_{z_\varepsilon}|_{\partial B},\quad
M_\varepsilon=\int_B|w_{z_\varepsilon}|^2,\quad
J_\varepsilon=\int_{\partial B}\overline{w_{z_\varepsilon}}
                    \partial_\nu w_{z_\varepsilon}\,ds.
\]

The two traces are constant on the sphere, and their exact values and mass are

\[
t_\varepsilon=-\frac{i\sinh(\varepsilon R)}{z_\varepsilon R},
\quad
q_\varepsilon=\frac{-z_\varepsilon R\cosh(\varepsilon R)
                         +i\sinh(\varepsilon R)}{z_\varepsilon R^2},
\quad
M_\varepsilon=\frac{\pi\sinh(2\varepsilon R)}
                         {\varepsilon|z_\varepsilon|^2}. \tag{3}
\]

The exact Green identity and its imaginary part are

\[
\int_B\bigl(|\nabla w_{z_\varepsilon}|^2
                    -z_\varepsilon^2|w_{z_\varepsilon}|^2\bigr)
=J_\varepsilon=4\pi R^2\overline{t_\varepsilon}q_\varepsilon,
\qquad
\operatorname{Im}J_\varepsilon=-2k_0\varepsilon M_\varepsilon. \tag{4}
\]

As ε decreases to zero,

\[
\frac{t_\varepsilon}{\varepsilon}\longrightarrow-\frac{i}{k_0},
\qquad q_\varepsilon\longrightarrow-\frac1R,
\qquad M_\varepsilon\longrightarrow\frac{2\pi R}{k_0^2},
\qquad
\frac{\operatorname{Im}J_\varepsilon}{\varepsilon}
\longrightarrow-\frac{4\pi R}{k_0}\ne0. \tag{5}
\]

Moreover w_zε→u in C^m(closure(B)) for each finite integer m≥0, hence in H¹(B). The boundary trace is O(ε) in every fixed C^m boundary norm, but Jε has an imaginary part of exact first order, not o(ε). Thus homogeneous complex-frequency Helmholtz equations plus an O(ε) boundary residual do not, by themselves, force a zero limiting interior field. This last sentence is only a countertest of that abstract implication.

## T2. Failure of a uniform Dirichlet resolvent bound

Let A be the Dirichlet Laplacian in H=L²(B), defined variationally by

\[
\begin{split}
\mathcal D(A)&=\{v\in H_0^1(B):\text{ there exists }f\in H
\text{ with }a_B(v,\psi)=(f,\psi)_B\text{ for all }\psi\in H_0^1(B)\},\\
Av&=f.
\end{split} \tag{6}
\]

For every ε>0 the operator A−zε² is bijective from D(A) onto H and has a bounded inverse on H. Its norm satisfies

\[
\frac{1}{\varepsilon\sqrt{4k_0^2+\varepsilon^2}}
\leq\|(A-z_\varepsilon^2)^{-1}\|_{H\to H}
\leq\frac{1}{2k_0\varepsilon}. \tag{7}
\]

Consequently

\[
\lim_{\varepsilon\downarrow0}\varepsilon
       \|(A-z_\varepsilon^2)^{-1}\|_{H\to H}=\frac{1}{2k_0}. \tag{8}
\]

The lower bound uses exactly the nonzero eigenvector u of T1, not a numerical eigenvalue estimate.

## T3. A nonstationary frequency derivative cannot preserve the full zero boundary

Let O⊂Rⁿ, n≥2, be any nonempty bounded open set. No boundary smoothness or connectedness assumption is made in the first part. Let k0>0 and let u≠0 in H_0¹(O) satisfy (W) at k0.

There do not exist δ>0, a nonzero complex number c, a frequency curve κ:[0,δ)→C, and a family v:[0,δ)→H_0¹(O) such that all of the following hold:

1. κ(0)=k0 and κ(t)=k0+ct+o(t) as real t decreases to zero;
2. v(0)=u and there is h∈H_0¹(O) with
   \(\|v(t)-u-th\|_{H^1(O)}=o(t)\);
3. for every t∈[0,δ) and every ψ∈H_0¹(O),
   \(a_O(v(t),\psi)=\kappa(t)^2(v(t),\psi)_O\).

In particular this excludes a differentiable zero-Dirichlet family parametrized by k0+t or k0+it, and excludes a holomorphic H_0¹-valued family on a complex neighborhood of k0 with the parameter itself as frequency and value u at k0. It does not exclude the trivial family with frequency identically k0; the condition c≠0 is explicit.

There is a corresponding precise compatibility formula when the trace is allowed to vary. In addition assume that O has C∞ boundary and that u∈H²(O)∩H_0¹(O). Keep the same κ, but let v:[0,δ)→H¹(O), with v(0)=u, be right-differentiable at zero in the H¹ norm with derivative h∈H¹(O). Require the same weak equation against all ψ∈H_0¹(O), without assuming v(t) has zero trace for t>0. Then, denoting the trace by γ and the outward unit normal by ν,

\[
\int_{\partial O}\gamma h\,\overline{\partial_\nu u}\,ds
=2k_0c\int_O|u|^2\,dx. \tag{9}
\]

The integral is the L² boundary pairing: γh and ∂νu belong to H^{1/2}(∂O)⊂L²(∂O). In particular γh cannot be zero. The trace family is differentiable in H^{1/2}(∂O) with derivative γh, by continuity of the trace map. The H² assumption in this part is explicit; no such regularity is presumed for rough O in the first part.

For the ball family \(v(t)=w_{k_0+t}\), c=1, formula (9) has both sides equal to 4πR/k0, with γh=−1/k0 and ∂νu=−1/R. For \(v(t)=w_{k_0+it}\) the corresponding values are multiplied by i.

## T4. A single parameter zero does not give a neighborhood zero

For X=C(S²;C) with its supremum norm and the nonzero constant function h≡1, define

\[
F:\mathbb C\to X,\qquad F(z)(\widehat x)=(z-k_0)h(\widehat x).
\tag{10}
\]

Then F is an entire X-valued function, each observation-direction function is real analytic, F(k0)=0 for all observation directions, and F(z)≠0 for every z≠k0. In fact ∥F(z)∥X=|z−k0|. Hence parameter analyticity and full-direction equality at one parameter cannot alone imply equality on a parameter neighborhood, even when every nonreal parameter is nonzero for this particular difference function.

F is an explicit function-level logical countertest. It is not asserted to be the far-field difference of any physical obstacle pair. No realizability of F, extra measurements, or original-problem uniqueness/nonuniqueness claim is part of T4.

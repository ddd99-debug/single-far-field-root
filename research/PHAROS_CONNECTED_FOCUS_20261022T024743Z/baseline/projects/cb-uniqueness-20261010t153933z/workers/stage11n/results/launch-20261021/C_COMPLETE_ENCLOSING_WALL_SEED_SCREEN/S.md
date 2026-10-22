# The passive rank-one family and its complete-shell obstruction

Worker stage11n, continuation round30. Execution backend: PHAROS.
**AUTHOR_UNVERIFIED. No fact_submit is authorized or performed.**
This is one bounded whole-wall consumer investigation. It does not construct
an original equal-FF4 pair and does not exclude the full rank-two family.

## 1. The original field, including every port and the actual background

Fix the original \(k>0\), \(d\in\mathbb S^2\), and
\(p(x)=e^{ikd\cdot x}\), with coefficient exactly one. Let
\[
 K_f=\{r\omega:0\le r<a(\omega)\},\qquad a=L+f>0,
 \qquad \Gamma_f=\partial K_f ,
\]
where \(L>0\) is fixed and \(f\) is a real smooth function. The origin
belongs to the material. The normal \(\nu_f\) points from \(K_f\) into
its connected exterior \(G_f=\mathbb R^3\setminus\overline{K_f}\).
Let \(V_f\) be the actual sound-soft total field for this same \(p\).

Choose \(m\) distinct points \(y_1,\ldots,y_m\) on \(\Gamma_f\) and a
real matrix \(M\in\mathbb R^{m\times n}\) of column rank \(n\).
Let \(P_f(x,y)\) be the full outgoing exterior Dirichlet Poisson kernel,
normalized by physical surface area:
\(\operatorname{Tr}_{\Gamma_f}P_f(\cdot,y)=\delta_y\).
Define all columns, ordinary far fields, Gram entries, and the load by
\[
 H_j(x)=\sum_{p=1}^m M_{pj}P_f(x,y_p),\quad
 F_j=H_j^\infty,\quad
 G=F^*F,\quad b_j=4\pi F_j(-d).                         \tag{1}
\]
Ordinary far field means \(H_j(r\omega)=e^{ikr}F_j(\omega)/r+O(r^{-2})\).
Thus the original FF4 is \(4\pi F_j\). These are the complete kernels,
not a finite angular truncation. The real reciprocity identities make
\(G\) real symmetric and positive definite.

For a real symmetric matrix \(A\), keep the linked coefficient and field
\[
 c=(A-ikG)^{-1}b,\qquad W=V_f+Hc,\qquad
 \operatorname{Tr}_{\Gamma_f}W=\sum_p(Mc)_p\delta_{y_p}. \tag{2}
\]
In particular \(b,G,H,V_f\) all belong to the SAME \(f,M,y_p\) and
original plane. None is an independently prescribed complex trace.

This formulation includes the round28 six-port limit, with its real
signed \(6\times3\) matrix and real exposed function \(f\). It also includes
every fixed round29 multiplet at \(f=0\), where \(m=n=2l+1\) and
\(M=\gamma_l\operatorname{diag}(e^{\mu\beta_p})E\) is invertible.
The statement about general \(f\) and square \(M\) is a kernel theorem;
it does not assert an unproved simultaneous finite-h realization of those
two author constructions.

## 2. Exact passive rank-one selection

Call \(c\ne0\) rank one when
\(\operatorname{rank}_{\mathbb R}[\operatorname{Re}c,\operatorname{Im}c]=1\).
Write \(c=e^{i\theta}z\), \(z\in\mathbb R^n\setminus\{0\}\).
Then the full passive condition is exactly
\[
 z=z_\theta=-k^{-1}G^{-1}\operatorname{Im}(e^{-i\theta}b),
 \qquad A z_\theta=\operatorname{Re}(e^{-i\theta}b).     \tag{3}
\]
For every \(\theta\) with \(z_\theta\ne0\), a real symmetric \(A\) exists.
One has a choice with
\[
 \|A\|\le 3\,|\operatorname{Re}(e^{-i\theta}b)|/|z_\theta|. \tag{4}
\]
This is a finite, geometry-dependent cost; no uniform bound at
\(z_\theta=0\) is asserted. If the physical construction restricts \(A\)
to a fixed compact set, only the corresponding angles are allowed.
When \(z_\theta=0\), the formula \(c=0\) is passive only if \(b=0\).

For fixed geometry the nonzero rank-one fields are therefore precisely
\[
 c_\theta={i\over2k}G^{-1}(b-e^{2i\theta}\overline b),\qquad
 W_\theta=B_0+e^{2i\theta}B_1,                          \tag{5}
\]
where
\[
 B_0=V_f+{i\over2k}HG^{-1}b,\qquad
 B_1=-{i\over2k}HG^{-1}\overline b .
\]
Changing a symmetric \(A\) while keeping its action on \(z_\theta\)
does not change this field. On a putative wall where \(B_1\ne0\),
the complete zero condition is
\[
 -B_0/B_1=e^{2i\theta}.                                \tag{6}
\]
Both its modulus and its phase must hold with ONE constant \(\theta\).
At a point where \(B_1=0\), one must also have \(B_0=0\).
The single real level \(|B_0|=|B_1|\) is not a completed zero wall.

## 3. Complete enclosing walls force a real shell eigenfunction

Let \(\Sigma\) be a compact connected smooth embedded closed one-sided
surface. Let \(D_\Sigma\) be its bounded interior and assume
\(\overline{K_f}\Subset D_\Sigma\). Require the original legal CB
properties: connected material \(D_\Sigma\), connected whole boundary
\(\Sigma\), and connected complete exterior. No genus, convexity,
analyticity, or graph condition is imposed on \(\Sigma\).
The open shell
\[
 \Omega=D_\Sigma\setminus\overline{K_f}                 \tag{7}
\]
is connected. For a bounded smooth connected domain, \(\lambda_j(\Omega)\)
denotes its real Dirichlet eigenvalues, counted with multiplicity.

Suppose \(c=e^{i\theta}z\) is a nonzero passive rank-one coefficient and
\(\operatorname{Tr}_{\Sigma}W=0\) as a COMPLETE complex function.
Then
\[
 v_\theta=\operatorname{Im}(e^{-i\theta}W)
 \in C^\infty(\overline\Omega)\cap H^1_0(\Omega;\mathbb R)
 \setminus\{0\},\qquad -\Delta v_\theta=k^2v_\theta .    \tag{8}
\]
The imaginary quadrature is smooth even at every inner port: the
singular part of a real-frequency Poisson kernel is real. Its finite,
ordinary inner conormals obey the stronger physical identity
\[
 M^T\big(\partial_{\nu_f}v_\theta(y_p)\big)_{p=1}^m=0. \tag{9}
\]
Consequently every such wall has \(k^2\) in its Dirichlet spectrum.

If \(M\) is square and invertible, every conormal in (9) is zero.
Thus every inner port is a critical boundary zero of the smooth real
quadrature \(v_\theta\). It follows that \(v_\theta\) changes sign in
\(\Omega\), and
\[
                 \lambda_2(\Omega)\le k^2.             \tag{10}
\]
The same sign-change conclusion holds when \(\operatorname{range}M\)
contains a nonzero vector with all entries nonnegative.
It does not follow merely from column rank for a rectangular signed
matrix. In particular (9) for the round28 antipodal matrix is only
three weighted relations, not six pointwise zero conormals.

The source-zero case \(c=0,b=0\) also cannot have an enclosing zero wall
with \(k^2<\lambda_1(\Omega)\). Its two real quadratures are smooth;
the nonzero-quadrature argument in the proof still applies.

## 4. A specified whole geometric family has no seed

For \(\delta>0\) define the radial outer container
\[
 K_{f,\delta}=\{r\omega:0\le r<a(\omega)+\delta\}.
\]
For every complete legal \(\Sigma\) satisfying
\[
 \overline{K_f}\Subset D_\Sigma\subset K_{f,\delta},
 \qquad 0<\delta<\pi/k,                                \tag{11}
\]
and every passive rank-one or passive source-zero coefficient in (2),
\[
                     \operatorname{Tr}_\Sigma W\ne0.  \tag{12}
\]
This excludes ALL walls in (11), including nongraph walls with handles,
not only concentric spheres or small deformations of one sphere.
It allows every real exposed \(f\) for which the stated kernels exist.
For square invertible \(M\), or the nonnegative-range condition above,
the endpoint \(\delta=\pi/k\) is also excluded.

For the round29 one-port endpoint \(l=0\), every nonzero scalar
coefficient has rank one. Thus this is an exclusion of the ENTIRE
passive coefficient family of that fixed-degree source in the stated
collar, not merely of a stratum there.

This follows from the complete radial inequality
\(\lambda_1(\Omega)\ge\pi^2/\delta^2\), proved in P.md with no deleted
angular modes. The actual requirement outside this class is stronger
than a large diameter: the same prescribed \(v_\theta\) must be a shell
eigenfunction, and the independent real quadrature must vanish on the
entire wall as well. Neither condition is supplied by choosing an
arbitrary shell with an eigenvalue \(k^2\).

## 5. A positive residual margin for all walls in a fixed collar

Fix \(f,M,y_p\) and
\(0<\delta_0<\delta_1<\delta_2<\pi/k\).
Set \(Q_{\delta_2}=K_{f,\delta_2}\setminus\overline{K_f}\).
There is a unique real smooth comparison solution
\[
 (\Delta+k^2)\psi=0\text{ in }Q_{\delta_2},\qquad
 \psi|_{\Gamma_f}=0,\quad
 \psi|_{\partial K_{f,\delta_2}}=1.
\]
It is positive in the open band and has positive inner inward
conormal. Define, using only this fixed geometry,
\[
 m_\psi=\min_{\delta_0\le r-a(\omega)\le\delta_1}\psi(r\omega)>0,
 \qquad C_\psi=\|\partial_{\nu_f}\psi|_{\Gamma_f}\|_\infty>0.
\]
Put \(\Psi=V_f-k^{-1}\operatorname{Im}H\,G^{-1}b\), let
\(q_R=\operatorname{Re}\partial_{\nu_f}\Psi\) and
\(q_I=\operatorname{Im}\partial_{\nu_f}\Psi\), and let
\[
 \mathcal C_\Psi=
 \begin{pmatrix}\int_{\Gamma_f}q_R^2&\int_{\Gamma_f}q_Rq_I\\
                 \int_{\Gamma_f}q_Rq_I&\int_{\Gamma_f}q_I^2
 \end{pmatrix},\qquad
 \kappa_\Psi=\sqrt{\lambda_{\min}(\mathcal C_\Psi)/|\Gamma_f|}.
\]
The matrix \(\mathcal C_\Psi\) is positive definite, so
\[
 \eta_*={m_\psi\kappa_\Psi\over C_\psi}>0,\qquad
 \|W|_\Sigma\|_{C^0(\Sigma)}\ge\eta_*                  \tag{13}
\]
for EVERY passive rank-one field and every complete legal wall with
\[
 \overline{K_{f,\delta_0}}\Subset D_\Sigma
                         \subset K_{f,\delta_1}.
\]
The passive source-zero case is included. There is no compactness,
curvature, genus, or parametrization bound on this wall family.
The comparison field \(\psi\) is a mathematical barrier, not a physical
illumination or an additional complex shape control.

If an actual exactly retuned positive-h field satisfies, at the SAME
parameters and on the complete closed observation band,
\[
 \|U_h-W\|_{C^0}\le\epsilon_h\longrightarrow0,           \tag{14}
\]
then \(\|U_h|_\Sigma\|_{C^0}\ge\eta_*-\epsilon_h\) for all those walls.
The bound is uniform in any compact source family on which the fixed
comparison constructions and complete fields depend continuously and
the stated geometric margins persist; take the positive minimum of
\(\eta_*\) on that source family. No surface compactness is needed.
It also persists for field perturbations within \(\eta_*/4\), provided
their own complete source-comparison error is less than \(\eta_*/4\).

In particular, the complete original round27 candidate
\[
 \Sigma_\zeta=\{r=L+\pi/(2k)+\zeta Q(\omega)\},\quad
 Q(\omega)={5\over2}\sum_{j=1}^3\omega_j^4-{3\over2},
 \qquad |\zeta|<\pi/(16k)
\]
lies in the excluded family. This remains so for the round28 filled
graphs with \(\|f\|_\infty<\pi/(32k)\), using
\(\delta_0=3\pi/(8k)\), \(\delta_1=5\pi/(8k)\),
and \(\delta_2=3\pi/(4k)\). The field must have passive rank one
(or be passive source zero); the rank-two family is not excluded.

(14) is an explicit source-interface premise, not a newly verified
source theorem. Rounds27–29 supply AUTHOR_UNVERIFIED versions at their
separate fixed-degree/lower-width scopes. In their permitted compact
subfamilies this is a conditional finite-h exclusion, not a claim about
every positive h, arbitrary moving mouths, shrinking gaps, unbounded
degree, or a joint degree/aperture limit.

The complementary rank-two passive family remains open. No complete
enclosing zero-wall seed was found, either there or beyond the shell
restriction for rank one. No real functional correction or nonlinear
degree has consequently been attached to a genuine seed. The exact
first gap and all retained physical derivative obligations are in
P.md section 8 and RESULT.md. None of the new assertions in this packet
is a fact-graph result.

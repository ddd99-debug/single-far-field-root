# Fixed-patch quantitative propagation to a complete outgoing wall

execution_backend: PHAROS. Worker stage11r2b, continuation round31.
Status: **AUTHOR_UNVERIFIED**. No fact_submit is assigned or called.
This is one candidate proposition with its complete internal proof in P.md.

## Actual geometry, load and controls

Fix arbitrary \(k>0\) and \(d\in\mathbb S^2\) before any geometry. The only
physical incident field is \(p(x)=e^{ikd\cdot x}\), with coefficient one.
A legal CB body is a nonempty bounded path-connected open material in
\(\mathbb R^3\), with complete compact connected smooth embedded one-sided
boundary and connected complete own exterior. Handles are allowed.

Fix a legal CB body \(D\), let \(\Gamma=\partial D\),
\(G_D=\mathbb R^3\setminus\overline D\), and let \(U=p+s_D\) be its actual
sound-soft field: \((\Delta+k^2)U=0\) on \(G_D\), \(U|_\Gamma=0\), with
outgoing \(s_D\). Set \(q=\partial_\nu U\), where \(\nu\) points out of \(D\).
The FF4 normalization is
\[
s_D(R\theta)=e^{ikR}F_D(\theta)/(4\pi R)+O(R^{-2}).
\]
Fix a nonempty smooth open patch \(O\Subset\{q\ne0\}\) of \(\Gamma\).
Choose once a nonempty chart disk \(P\Subset O\); its closure is retained
in the controlled patch. All controls below are supported compactly in \(P\).
All other portions of \(\Gamma\), including every conormal zero, remain
part of the actual Dirichlet problem.

Fix an enclosing legal CB body \(B\), \(\overline D\Subset B\), whose full
shell \(B\setminus\overline D\) is connected. Write \(\Sigma=\partial B\)
and let \(N\) point out of \(B\). This is an observation wall, not a second
inserted sound-soft boundary. Define
\[
T=U|_\Sigma,\qquad b=\partial_NU|_\Sigma .
\]
For any legal body \(C\), let \(E_C^+f\) be the full outgoing exterior
Dirichlet solution and \(E_C^-f=\overline{E_C^+\bar f}\) its incoming
counterpart. Their complete exterior DtN maps use the material-outward
normal. On \(\Sigma\) write them as \(\Lambda_B^\pm\).

The mathematical intermediate control class and output are
\[
\mathcal M(g)=\operatorname{Im}\int_\Gamma\bar qg\,dS=0,
\quad g\in C_c^\infty(P;\mathbb C),\qquad
Kg=(E_D^+g)|_\Sigma .
\]
It is not assumed that each such control has a physical nonlinear
realization. On the complete real trace space \(H^{1/2}(\Sigma;\mathbb C)_\mathbb R\)
define
\[
\ell(z)=\operatorname{Im}\left\{
 \langle\Lambda_B^+z,\bar T\rangle_\Sigma+
 \langle b,\bar z\rangle_\Sigma\right\}.                 \tag{S1}
\]
The brackets extend the bilinear surface integral. Sobolev spaces on a
complete surface are defined by the spectral weights \((1+\lambda_j)^t\)
of its Laplace--Beltrami operator. All Hilbert spaces for controls and
duality are regarded as real.

## Independent, fixed continuation hypothesis for the target

Choose \(a>0\) so small that
\(\Psi(y,t)=y-tN(y)\) is a smooth injective tubular chart for \(|t|<4a\),
and its complete inward offsets \(\Sigma_t=\Psi(\Sigma,t)\),
\(0\le t\le3a\), bound nested legal CB bodies \(B_t\) satisfying
\[
B_0=B,\qquad\overline D\Subset B_{3a},\qquad
B_t\setminus\overline D\text{ connected}.              \tag{S2}
\]
Such a choice exists for every fixed geometry above; P.md proves the
topological point. Let
\[
\mathcal A=\Psi(\Sigma\times(-a,5a/2)),\qquad
\mathcal C=\Psi(\Sigma\times[-a/2,a/2]).                 \tag{S3}
\]
Thus \(\mathcal A\) is a fixed complete open collar; \(\mathcal C\) is
a smaller complete compact collar around the original wall.

An admissible target is a trace \(z\in H^{1/2}(\Sigma;\mathbb C)\) such that
\(\ell(z)=0\), whose unique outgoing lift \(E_B^+z\) extends to one
homogeneous Helmholtz field \(Z\) on the entire \(G_{B_{3a}}\), agreeing
with that lift on \(G_B\). Set
\[
M(Z)=\|Z\|_{H^1(\mathcal A)}.                            \tag{S4}
\]
The extension is unique. This is a continuation hypothesis on a fixed
collar, measured directly in its \(H^1\) norm. It assumes neither an
inner-wall preimage nor a patch-control norm, and it contains no
observability or Runge premise. No bound for \(M(Z)/\|z\|\) is implicit.

For \(\tau>0\) let
\(\mathcal T_\tau(\mathcal C)=\bigcup_{x\in\mathcal C}
\{\zeta\in\mathbb C^3:|\zeta-x|<\tau\}\).
When \(V\) has a single holomorphic extension \(V^{\rm hol}\) to this tube,
define, for an integer \(m\ge2\),
\[
\|V\|_{X_{m,\tau}}=
\sum_{|\alpha|\le m}\sup_{\mathcal C}|\partial^\alpha V|
+\sup_{\mathcal T_\tau(\mathcal C)}|V^{\rm hol}|.        \tag{S5}
\]
All derivatives are ambient Cartesian derivatives, not analyticity of
the smooth wall parametrization.

## Candidate conclusion: an actual accuracy--control formula

For each fixed integer \(m\ge2\), there are finite constants \(C_m\ge1\),
\(\tau>0\), and an integer \(n\ge1\), depending only on the fixed
\(k,d,D,B,O,P,a\) and on \(m\), such that for every admissible target
\(Z,z\) and every \(0<\varepsilon<1\), there is
\(g_\varepsilon\in C_c^\infty(P;\mathbb C)\) with exactly
\(\mathcal M(g_\varepsilon)=0\) and
\[
\boxed{\quad
\|E_D^+g_\varepsilon-Z\|_{X_{m,\tau}}
 \le\varepsilon M(Z),\qquad
\|g_\varepsilon\|_{H^{m+2}(\Gamma)}
 \le C_m\varepsilon^{-\mu}M(Z),\quad
\mu=2^{\,n+1}-1 .
\quad}                                                 \tag{S6}
\]
Here \(n\) can be any upper bound on the finite number of radius
\(r,2r,4r\) harmonic three-ball steps in the two chains explicitly
constructed in P.md: first across one actual inner-wall patch after
correcting its surface source, then through the full connected shell to
a neighborhood of the complete \(\Sigma_{2a}\). It is fixed before the
target or accuracy. No favorable numerical size of this exponent is
asserted. The constants and the positive complex width are not uniform
under degeneration of the geometry, patch, nonzero-\(q\) margin or gap.

In particular the complete value and outgoing normal traces obey
\[
\|Kg_\varepsilon-z\|_{H^m(\Sigma)}
+\|\Lambda_B^+(Kg_\varepsilon-z)\|_{H^{m-1}(\Sigma)}
\le C_m\varepsilon M(Z),                              \tag{S7}
\]
with the full outgoing DtN, not a mode truncation. The harmless fixed
constant in (S7) can also be absorbed by choosing a smaller input accuracy.
Sobolev embedding gives the same cost bound in \(C^m(\Gamma)\).
Writing
\[
h_\varepsilon=-\operatorname{Re}(g_\varepsilon/q),\qquad
r_\varepsilon=\operatorname{Im}(\bar qg_\varepsilon)
\quad\hbox{on }P
\]
and zero elsewhere gives real smooth compactly supported functions with
\[
g_\varepsilon=-qh_\varepsilon+i r_\varepsilon/\bar q,
\qquad\int_\Gamma r_\varepsilon=0,\qquad
\|h_\varepsilon\|_{C^m}+\|r_\varepsilon\|_{C^m}
\le C_m\varepsilon^{-\mu}M(Z).                         \tag{S8}
\]
This last identity is algebra and a multiplier bound, not single-geometry
physical synthesis.

## Signs, source jump and necessary scope

For every smooth inner control, including unbalanced ones, the exact
identity is
\[
\ell(Kg)=-\mathcal M(g).                               \tag{S9}
\]
The continuous dual density for \(-\ell\), with pairing
\([z,\lambda]_\mathbb R=\operatorname{Re}\langle z,\bar\lambda\rangle\), is
\[
\lambda_*=i(b-\Lambda_B^-T)\ne0,\qquad
\ell(z)=-[z,\lambda_*]_\mathbb R .                     \tag{S10}
\]
This sign is opposite to the functional called \(\ell_*\) in A36.
For the actual trace,
\[
\ell(-T)=-\frac{k}{16\pi^2}
             \|F_{E_B^+T}\|_{L^2(\mathbb S^2)}^2<0
\quad\hbox{if }T\ne0.                                 \tag{S11}
\]
Thus (S6) does not approximate the arbitrary residual \(-T\).

The proof uses the incoming adjoint on the actual full exterior, with
source \(-\lambda\delta_{\Sigma_a}\), zero trace on all \(\Gamma\),
continuous value across \(\Sigma_a\), and same-normal jump
\([\partial_{N_a}v]_{\rm out-in}=-\lambda\).
Its projected Cauchy defect is \(v-i cU\), with a single real \(c\).
The exact target pairing contains \(-c\ell(z)\); it disappears only
because (S1) is imposed. No source, jump or incoming-plane work is dropped.

This is finite-accuracy propagation for an intermediate control space.
It does not give a bounded exact inverse, arbitrary \(H^{1/2}\) targets
without continuation, an arbitrary preassigned analytic width, an
estimate uniform over moving bodies, a physical realization of \(r\),
small or summable wall steps, an exact second wall, or an original CB pair.
The fixed complete-wall task is answered only on the independently stated
strong target class (S2)--(S4). General original CB uniqueness remains open.

The only accepted analytic predecessor used is fact
**710f3a7e2925744b**, proof §§1,6,8, at its fixed smooth-exterior
linear scope. The FF4 flux normalization also agrees with accepted
**edce6d1507222d53**, part 1. A36 is public unverified advice and is
not a predecessor; the carrying adjoint and moment calculations are
proved here. No external quantitative theorem is invoked as a black box.

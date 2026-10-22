# Complete R2B31 author candidate

AUTHOR_UNVERIFIED. No native fact submission this round.

# BEGIN S.md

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

# END S.md

# BEGIN P.md

# Proof of the fixed-patch quantitative propagation candidate

AUTHOR_UNVERIFIED. This is the single complete proof for S.md.
All lemmas below are internal steps, not separately accepted facts.

## 1. Fixed exterior inverse, offsets and the target norm

We use accepted fact 710f3a7e2925744b, proof §§1,6,8, only for the
fixed smooth-exterior linear problem. Its relevant content is as follows.
Truncating a connected smooth exterior at a large sphere and retaining
the complete outgoing sphere DtN gives a Fredholm form of index zero on
the space with zero obstacle trace. Its homogeneous nullspace vanishes
by the imaginary radiation identity and connected unique continuation.
Consequently it has a bounded \(H^{-1}\)-to-\(H^1\) inverse. Lifting a
Dirichlet trace gives the bounded \(H^{1/2}\)-to-local-\(H^1\) outgoing
solution. Smooth-boundary local elliptic estimates hold, and separated
interior sources give arbitrarily smooth inner conormals. Conjugation
gives the incoming version. No shell Dirichlet inverse is involved.
Thus no spectral exclusion at \(k\) is made in this proof.

For clarity, the energy-space source problem needed here is obtained
directly from this accepted inverse. If \(S\) is a smooth complete
surface separated from \(\Gamma\), and
\(\lambda\in H^{-1/2}(S;\mathbb C)\), then the functional
\[
w\longmapsto\langle\lambda,\overline{w|_S}\rangle
\]
is bounded on the truncated zero-\(\Gamma\)-trace \(H^1\) space. The
incoming form therefore supplies a unique field \(v\) with
\[
(\Delta+k^2)v=-\lambda\delta_S,\qquad v|_\Gamma=0,
\qquad v\text{ incoming},\qquad
\|v\|_{H^1(B_R\setminus\overline D)}
\le C_R\|\lambda\|_{H^{-1/2}(S)}.                       \tag{P1}
\]
Here \(R\) is any fixed sufficiently large truncation radius and the
same incoming field is continued beyond it by the exact DtN.
The trace is continuous across \(S\), since the field is locally \(H^1\).
Testing its distributional equation gives
\[
[\partial_{N_S}v]_{\rm out-in}=-\lambda.               \tag{P2}
\]
The sign uses the same material-outward normal on both sides.
There is no value jump. One can also write
\[
v=S_S^-\lambda-E_D^-(S_S^-\lambda|_\Gamma),\qquad
\Phi^-(x)=e^{-ik|x|}/(4\pi|x|),
\]
where \(S_S^-\) is the incoming single layer. This representation is
not inverted on its own boundary; no interior layer nonresonance is
assumed. The weak construction (P1) justifies it at the stated regularity.

The compact smooth embedded wall has a tubular neighborhood.
Decrease \(a\) so that the tube \(|t|<4a\) misses \(\overline D\).
For every fixed \(t_0\in[0,3a]\), take a smooth increasing diffeomorphism
of \((-4a,4a)\) onto itself that sends \(0\) to \(t_0\) and is the identity
near its endpoints. Acting on each normal fiber with this map, and by
the identity outside the tube, gives a global ambient diffeomorphism.
It fixes \(\overline D\), sends \(B\) to the inward-offset body \(B_{t_0}\),
and sends \(B\setminus\overline D\) to
\(B_{t_0}\setminus\overline D\). Hence all the bodies and shells in
(S2) have the required connectedness and smoothness. Ordering the
signed-distance levels gives the nesting. This construction imposes no
restriction on the genus of either body.

The target continuation \(Z\) is homogeneous on \(G_{B_{3a}}\);
\(\overline{\mathcal A}\) is compact inside that open domain.
It is therefore smooth on a neighborhood of \(\overline{\mathcal A}\),
and the norm \(M=\|Z\|_{H^1(\mathcal A)}\) is finite. Interior estimates
on fixed subcollars give
\[
\|Z|_{\Sigma_a}\|_{H^{1/2}}+
\|Z|_{\Sigma_{2a}}\|_{H^{1/2}}+
\|\partial_{N_{2a}}Z|_{\Sigma_{2a}}\|_{H^{-1/2}}
\le C M.                                               \tag{P3}
\]
For example, trace the \(H^1\) field in a small two-sided collar;
for the normal trace, integrate its homogeneous equation against a
bounded \(H^1\) lift of the test trace. All those collars lie strictly
inside \(\mathcal A\). Unique continuation in the connected
\(G_{B_{3a}}\) makes the continuation unique.
If \(M=0\), this same continuation is zero and the theorem follows with
zero control. Assume \(M>0\) below.

## 2. Complete flux and its sign

For any smooth outgoing control field \(w=E_D^+g\), the bilinear
Green identity for \(\bar U,w\) on the full shell gives
\[
\int_\Sigma(\bar T\,\partial_Nw-w\bar b)
 =-\int_\Gamma g\bar q.                                \tag{P4}
\]
Indeed the fluid-outward inner normal is \(-\nu\), \(U=0\) there,
and its contribution is \(+\int_\Gamma g\bar q\). On \(G_B\) the
field \(w\) is outgoing, so \(\partial_Nw=\Lambda_B^+Kg\).
Since \(\operatorname{Im}(-w\bar b)=
\operatorname{Im}(\bar w b)\), imaginary parts in (P4) prove (S9).

The bilinear exterior reciprocity identity is
\[
\int_\Sigma f\Lambda_B^+h=\int_\Sigma h\Lambda_B^+f .
\]
It follows by applying Green to the two outgoing solutions; their
bilinear Wronskian at infinity vanishes. Conjugation then gives
\((\Lambda_B^+)^*=\Lambda_B^-\) in sesquilinear trace duality.
Consequently
\[
\ell(z)=\operatorname{Im}\langle\bar z,
                         b-\Lambda_B^-T\rangle
       =-[z,i(b-\Lambda_B^-T)]_\mathbb R.               \tag{P5}
\]
Continuity on \(H^{1/2}\) follows at once. All quantities multiplying
the weak trace are smooth.

To check that this functional is nonzero, define a piecewise field
equal to \(iU\) in \(B\setminus\overline D\) and to \(iE_B^-T\)
on \(G_B\). The values agree at \(\Sigma\), and its derivative jump
is \(-i(b-\Lambda_B^-T)=-\lambda_*\). It is incoming at infinity
and has zero inner Dirichlet trace. If \(\lambda_*=0\), (P1) and
uniqueness make it zero throughout \(G_D\). Thus \(U=0\) on a shell
open set and then on the connected \(G_D\). This contradicts
\(U=p+O(|x|^{-1})\) and \(|p|=1\). This proves (S10) without
declaring the actual total field to be outgoing or incoming.

The real shell energy of \(U\) gives
\(\operatorname{Im}\int_\Sigma\bar T b=0\).
For \(w=E_B^+T\), the outgoing imaginary energy identity, with the
full FF4 normalization, gives
\[
\operatorname{Im}\int_\Sigma\bar T\Lambda_B^+T
 =\frac{k}{16\pi^2}\int_{\mathbb S^2}|F_w|^2.            \tag{P6}
\]
This is also the flux normalization in accepted
edce6d1507222d53, part 1. Vanishing far field implies zero outgoing
field and then \(T=0\). Inserting \(-T\) in (S1) proves (S11).

There is also an exact transport identity for the target. Put
\(z_t=Z|_{\Sigma_t}\), \(T_t=U|_{\Sigma_t}\), and
\(b_t=\partial_{N_t}U|_{\Sigma_t}\), and define
\[
\ell_t(z_t)=\operatorname{Im}\int_{\Sigma_t}
       (\bar T_t\,\partial_{N_t}Z-Z\bar b_t).
\]
The current \(\bar U\nabla Z-Z\nabla\bar U\) has zero divergence
where both fields are homogeneous. Applying the divergence theorem
to the whole region between any two offset walls proves
\[
\ell_t(z_t)=\ell_0(z)=0,\qquad 0\le t\le 2a.            \tag{P7}
\]
The restriction of \(Z\) to \(G_{B_t}\) is outgoing, so
\(\partial_{N_t}Z=\Lambda_{B_t}^+z_t\). Thus (P7) is precisely the
same full outgoing flux constraint at every offset, not an artificial
collar target condition.

## 3. Real Hilbert control space and the full adjoint

Fix \(m\ge2\) and set \(s=m+2\). Let
\[
X=\overline{C_c^\infty(P;\mathbb C)}^{H^s(\Gamma)}_\mathbb R,
\qquad X_0=\ker(\mathcal M|_X),\qquad
Y=H^{1/2}(\Sigma_a;\mathbb C)_\mathbb R .
\]
The norm on \(X\) is the inherited complete-wall norm.
The operator
\[
A:X_0\longrightarrow Y,\qquad Ag=(E_D^+g)|_{\Sigma_a}
\]
is bounded and compact. In fact the full exterior Dirichlet bound and
interior regularity in the positive gap give bounded maps from \(X\)
to \(H^r(\Sigma_a)\) for every fixed \(r\), and the embedding
\(H^r\hookrightarrow H^{1/2}\) is compact for \(r>1/2\).
These are bounds at the fixed actual geometry.

Take a real continuous dual functional of \(Y\), represented uniquely
by \(\lambda\in H^{-1/2}(\Sigma_a;\mathbb C)\) with pairing
\([f,\lambda]_\mathbb R=\operatorname{Re}\langle f,\bar\lambda\rangle\).
Set \(L=\|\lambda\|_{H^{-1/2}}\). The real dual norm equals this norm:
the complex Sobolev dual supremum can be made real by rotating a test.
Let \(v=v_\lambda\) be (P1) for \(S=\Sigma_a\), and let
\(a_\lambda=\partial_\nu v|_\Gamma\).
For each finite integer \(j\), separated-source zero-boundary
regularity gives
\[
\|a_\lambda\|_{H^j(\Gamma)}\le C_j L.                  \tag{P8}
\]
One obtains this by applying smooth boundary elliptic estimates to
the homogeneous field in a fixed neighborhood of \(\Gamma\), with
zero trace and no surface source there. Iterated estimates on nested
fixed neighborhoods bound every finite derivative by (P1).

For any smooth \(g\) on \(\Gamma\), use \(w=E_D^+g\) and
\(\bar v\), which are both outgoing. Green's identity, split at
\(\Sigma_a\), has zero bilinear Wronskian at infinity, inner
contribution \(-\int_\Gamma g\bar a_\lambda\), and source contribution
\(\langle w|_{\Sigma_a},\bar\lambda\rangle\). Therefore
\[
[ (E_D^+g)|_{\Sigma_a},\lambda]_\mathbb R
 =\operatorname{Re}\int_\Gamma g\bar a_\lambda.         \tag{P9}
\]
Approximation of \(\lambda\) in \(H^{-1/2}\) and of \(g\) in \(H^s\)
extends this formula to the Hilbert spaces just defined.
This is the actual incoming adjoint, with the complete jump (P2).

Define the nonnegative restricted dual norm
\[
\eta=\|A'\lambda\|_{X_0'}
 =\sup_{\substack{g\in X_0\\\|g\|_{H^s}\le1}}
   |[Ag,\lambda]_\mathbb R|.
\]
In particular \(\eta\le C L\).
Choose once \(\chi_0\in C_c^\infty(P;\mathbb R)\), nonnegative and
not zero, and put
\[
g_*=\frac{i q\chi_0}{\int_\Gamma |q|^2\chi_0}.
\]
The denominator is strictly positive, \(g_*\in X\), and
\(\mathcal M(g_*)=1\). Define a single real number
\[
c=\operatorname{Re}\int_\Gamma g_*\bar a_\lambda ,
\qquad |c|\le C L.                                    \tag{P10}
\]
For every \(g\in X\), the function
\(g-\mathcal M(g)g_*\) lies in \(X_0\). Substituting it into (P9)
gives the quantitative quotient estimate
\[
\left|\operatorname{Re}\int_\Gamma
       g\,\overline{(a_\lambda-i c q)}\right|
\le C\eta\|g\|_{H^s}.                                 \tag{P11}
\]
The factor \(i c q\) has the correct sign because
\(\operatorname{Re}(g\,\overline{i c q})=
c\,\operatorname{Im}(\bar qg)\).
This uses a fixed complement of the moment-zero space, not a projected
control whose output is assumed unchanged.

## 4. From the projected weak conormal to a small actual surface source

Choose a small real cutoff \(\chi\in C_c^\infty(P)\), equal to one
on a neighborhood of a smaller nonempty wall patch. For every
\(\varphi\in H^s(\Gamma)\), \(\chi\varphi\in X\), with its norm
bounded by \(C\|\varphi\|_{H^s}\). Applying (P11) to both real
directions, or using the equality of real and complex dual suprema,
shows that the smooth function
\[
f_\lambda=\chi(a_\lambda-i c q)
\]
satisfies
\[
\|f_\lambda\|_{H^{-s}(\Gamma)}\le C\eta,\qquad
\|f_\lambda\|_{H^s(\Gamma)}\le C_s L.                  \tag{P12}
\]
The second estimate follows from (P8), (P10), and the fixed smooth \(q\).
With the spectral Sobolev definitions, Cauchy--Schwarz on the full
eigenfunction expansion gives
\[
\|f_\lambda\|_{L^2}^2
\le\|f_\lambda\|_{H^{-s}}\|f_\lambda\|_{H^s},
\qquad
\|f_\lambda\|_{L^2}\le C_s(\eta L)^{1/2}.              \tag{P13}
\]
No high-frequency truncation or unknown inverse is used here.

In the shell \(\Omega_a=B_a\setminus\overline D\), set
\[
y=v_\lambda-i cU .
\]
It is homogeneous, has zero trace on all \(\Gamma\), and
\(\partial_\nu y=a_\lambda-i c q\). The a priori bound is
\[
\|y\|_{H^1(\Omega_a)}\le C L.                          \tag{P14}
\]
The fixed norm of \(U\) is included in \(C\).

Choose a Euclidean ball \(Q\) centered on the patch where \(\chi=1\).
Its closure meets \(\Gamma\) only there, misses \(\Sigma_a\), has a
smooth one-sided material interface, and is so small that
\(k^2<\lambda_1(-\Delta,Q)/2\). Such a ball exists at the already fixed
\(k\). Extend \(y\) by zero from \(Q\cap G_D\) into \(Q\cap D\),
calling this extension \(\widetilde y\). Zero Dirichlet trace gives
\(\widetilde y\in H^1(Q)\). Its distributional equation is
\[
(\Delta+k^2)\widetilde y
 =(a_\lambda-i c q)\delta_{\Gamma\cap Q}.              \tag{P15}
\]
For example, integrate by parts twice against a compactly supported
test in \(Q\); the value term vanishes and the derivative with normal
into the fluid has the displayed positive sign. This is the
zero-extension identity also used in fact 710f3a7e2925744b, §6.

The right side of (P15) has \(H^{-1}(Q)\) norm at most
\(C\delta\), where \(\delta=C_s(\eta L)^{1/2}\).
Indeed the smooth-interface trace theorem bounds a test's
\(L^2(\Gamma\cap Q)\) trace by its \(H^1(Q)\) norm, and (P13)
bounds the density on this cap.
The coercive Dirichlet form on the small ball gives a correction
\(w_0\in H_0^1(Q)\) with the same source and
\[
\|w_0\|_{H^1(Q)}\le C\delta.                           \tag{P16}
\]
Consequently \(H_0=\widetilde y-w_0\) is a homogeneous Helmholtz
field on the entire ball \(Q\), including through the actual curved
wall. Its \(H^1(Q)\) norm is at most \(CL\).
On any fixed smaller ball \(Q_-\Subset Q\cap D\), it equals \(-w_0\)
and hence has \(L^2\) norm at most \(C\delta\).
Only the auxiliary small ball was chosen coercive; the shell and
physical bodies may be resonant.

## 5. A finite chain proof of the quantitative continuation bound

Here we prove the only quantitative unique continuation estimate used,
instead of assuming an observability inequality.

If a complex field \(u\) solves \((\Delta+k^2)u=0\) on an open
subset of \(\mathbb R^3\), then
\[
\mathscr H(x,t)=e^{kt}u(x)
\]
is complex harmonic in four real dimensions. On any fixed bounded
\(t\)-interval, its \(L^2\) norms on fixed balls and cylinders are
controlled by those of \(u\), with constants depending on the radii
and \(k\). In the reverse direction, the norm of \(\mathscr H\)
on a four-ball of radius \(r\) controls the norm of \(u\) on the
concentric three-ball of radius \(r/2\): integrate over
\(|t|<r/2\) for \(|x-x_0|<r/2\).

For a harmonic function on a neighborhood of the closed four-ball
of radius \(4r\), expand into homogeneous harmonic polynomials.
Orthogonality of different degrees on the three-sphere gives
\[
\|\mathscr H\|_{L^2(B_\rho^4)}^2
 =\sum_{j\ge0}A_j\rho^{2j+4},\qquad A_j\ge0 .
\]
The expansion converges at all smaller radii. Applying
Cauchy--Schwarz to the sum at \(\rho=2r\) yields
\[
\|\mathscr H\|_{L^2(B_{2r}^4)}
\le
\|\mathscr H\|_{L^2(B_r^4)}^{1/2}
\|\mathscr H\|_{L^2(B_{4r}^4)}^{1/2}.                  \tag{P17}
\]
The formula applies to a complex function because the squared norms
and the degree orthogonality are Hermitian.

Take centers \(x_0,\ldots,x_J\) at \(t=0\), with successive distances
at most \(r\), and require every closed four-ball \(B_{4r}^4(x_j,0)\)
to lie in the harmonicity region. The next radius-\(r\) ball is
contained in the previous radius-\(2r\) ball. If every larger-ball
norm is at most \(CL\) and the initial small-ball norm is at most
\(C\delta\), repeated (P17) gives, after \(J\) enlargements,
\[
\|\mathscr H\|_{L^2(B_r^4(x_J,0))}
\le C L^{1-2^{-J}}\delta^{\,2^{-J}}.                  \tag{P18}
\]
Index the chain to include every enlargement actually used; adding
one unnecessary step only weakens the exponent and is permitted.
Constants absorb the finite chain lengths and fixed radii.

First apply this construction to \(H_0\) in \(Q\).
Choose a fixed material ball inside \(Q_-\), a fixed fluid ball
\(Q_+\Subset Q\cap G_D\), and a finite chain joining their centers
inside \(Q\). The lifted function is harmonic in \(Q\times(-1,1)\).
Choose a sufficiently small common chain radius so that all the
radius-\(4r\) four-balls stay inside that cylinder.
The starting four-ball norm is \(O(\delta)\), while the a priori
norms are \(O(L)\). After \(n_0\) enlargements, (P18), dimension
reduction, and (P16) give on a smaller fixed fluid ball
\[
\|y\|_{L^2(Q_+')}
\le C L^{1-2^{-n_0}}\delta^{\,2^{-n_0}}.               \tag{P19}
\]
In adding back \(w_0\), use \(\delta\le CL\), which follows from
\(\eta\le CL\). Thus its \(O(\delta)\) term is bounded by the
right side of (P19), after adjusting a fixed constant.

Next choose two fixed complete collars \(V\Subset V'\Subset\Omega_a\)
of \(\Sigma_{2a}\), with
\[
V'\subset\Psi(\Sigma\times(3a/2,5a/2)).
\]
The shell \(\Omega_a\) is connected and open. Cover the compact
\(\overline{V'}\) by finitely many small balls. Join their centers
to the seed \(Q_+'\) by finitely many paths inside \(\Omega_a\).
Their union is compact inside the open shell; choose a positive
common radius smaller than its distance to the boundary and the
seed radius. Each path then has a finite subdivision with consecutive
centers at distance at most that radius. The same construction in
\(\Omega_a\times(-1,1)\) gives finite chains whose radius-\(4r\)
four-balls remain inside it. The initial lifted norm is bounded by
(P19), and all a priori norms are \(O(L)\) by (P14).
If the chosen common radius is smaller than the original cover radii,
take a finite net in each original cover ball and connect its points
to that ball's center by straight subchains inside a slightly larger
ball still compact in the shell. Decrease the common radius once to
fit those larger balls. This supplies a finite cover of
\(\overline{V'}\) by the smaller final balls without assuming that the
first set of centers alone covers it at the reduced radius.

Let \(n_1\) bound the number of additional enlargements in these
finitely many chains and any final enlargement used to cover
\(\overline{V'}\). Applying (P18), summing a finite cover, and using
interior Caccioppoli on \(V\Subset V'\) gives
\[
\|y\|_{H^1(V)}
\le C L^{1-\theta}\delta^\theta,\qquad
\theta=2^{-n},\quad n=n_0+n_1 .                       \tag{P20}
\]
For chains shorter than \(n\), weaken their exponents to \(\theta\);
\(\delta\le CL\) justifies this with fixed constants. Taking
\(n\ge1\) covers a degenerate zero-step choice too.
This constructs the integer in S.md solely from fixed geometry and
finite ball choices. No control or target occurs in those choices.

Substitution of \(\delta=C_s(\eta L)^{1/2}\) into (P20) proves
\[
\boxed{\quad
\|v_\lambda-i cU\|_{H^1(V)}
\le C L^{1-\beta}\eta^\beta,\qquad
\beta=2^{-(n+1)}\in(0,1).
\quad}                                                 \tag{P21}
\]
If \(\eta=0\), (P13)--(P19) have zero right sides, so the same
conclusion holds exactly. If \(L=0\), the adjoint and all quantities
are zero. Thus no quotient by a potentially zero norm is required.

The global shell may have handles and long narrow passages.
They only increase a finite chain length or decrease a chosen radius.
This proof claims no uniform exponent or constant for such
degenerating geometries.

## 6. Exact target pairing, with the scalar term retained

Let \(z_a=Z|_{\Sigma_a}\). Apply the bilinear Green identity to
\(Z,\bar v_\lambda\) on the exterior of the entire \(B_{2a}\),
split at \(\Sigma_a\), and truncate at a large sphere.
Both \(Z\) and \(\bar v_\lambda\) are outgoing beyond \(\Sigma_a\);
their bilinear Wronskian at infinity vanishes.
The source jump (P2) and inner orientation give
\[
\langle z_a,\bar\lambda\rangle_{\Sigma_a}
 =
\int_{\Sigma_{2a}}
 \left(Z\,\partial_{N_{2a}}\bar v_\lambda
                 -(\partial_{N_{2a}}Z)\bar v_\lambda\right). \tag{P22}
\]
Every component of both surfaces is included. For weak \(\lambda\),
pass from smooth densities by (P1), or interpret the two traces
by energy duality.

Write \(v_\lambda=y+i cU\) on the interior surface.
The part of (P22) involving \(i cU\) is
\[
i c\int_{\Sigma_{2a}}
       \left(\bar U\,\partial_{N_{2a}}Z
                           -Z\,\partial_{N_{2a}}\bar U\right).
\]
Its real part is \(-c\ell_{2a}(z_{2a})=-c\ell(z)\).
In particular the exact real identity, before imposing compatibility,
is
\[
[z_a,\lambda]_\mathbb R
 =
\operatorname{Re}\int_{\Sigma_{2a}}
       (Z\,\partial_{N_{2a}}\bar y
                   -(\partial_{N_{2a}}Z)\bar y)
-c\ell(z).                                             \tag{P23}
\]
This is where the physical scalar moment matters. For the targets in
S.md the last term vanishes by (P7). It is not discarded because \(c\)
is small, and \(c\) need not be zero.

The trace and homogeneous normal-trace estimates on the fixed collar
\(V\), together with (P3), bound the remaining pairing by
\(CM\|y\|_{H^1(V)}\). Combining with (P21) gives, for every dual density,
\[
|[z_a,\lambda]_\mathbb R|
\le C_0 M\|\lambda\|_{H^{-1/2}}^{1-\beta}
                 \|A'\lambda\|_{X_0'}^\beta.           \tag{P24}
\]
The right side has been proved from the actual geometry, full incoming
source and local ball construction. It is not an assumption equivalent
to the sought approximation conclusion.

## 7. Quantitative real duality and the power-law cost

Set \(\mu=(1-\beta)/\beta=2^{n+1}-1\).
For any \(0<e<1\), concavity of \(t^\beta\), or its tangent at
\(t_0=[e/(C_0(1-\beta))]^{1/\beta}\), yields for all \(t\ge0\)
\[
C_0t^\beta\le e+C_1 e^{-\mu}t,\qquad
C_1=\beta C_0^{1/\beta}(1-\beta)^{(1-\beta)/\beta}.
\]
Apply this to (P24), with \(t=\|A'\lambda\|/\|\lambda\|\);
the case \(\lambda=0\) is separate and trivial. We obtain
\[
|[z_a,\lambda]_\mathbb R|
\le eM\|\lambda\|_{Y'}+
          C_1e^{-\mu}M\|A'\lambda\|_{X_0'}.             \tag{P25}
\]

Here is the complete approximate-solvability argument. Let
\(R=C_1e^{-\mu}M\), and in the real Hilbert space \(Y\) consider
\[
\mathcal S=A\{g\in X_0:\|g\|_X\le R\}
                +\{w\in Y:\|w\|_Y\le eM\}.
\]
The first summand is compact. To see this, a bounded sequence in the
Hilbert ball has a weakly convergent subsequence with limit in the
ball, and compactness of \(A\) gives strong convergence of its images.
The sum of this compact set and the closed ball is closed.
Both summands are convex and centrally symmetric.
If \(z_a\) were outside \(\mathcal S\), real Hahn--Banach separation
would produce a real continuous dual density \(\lambda\) with
\[
[z_a,\lambda]_\mathbb R>
\sup_{s\in\mathcal S}[s,\lambda]_\mathbb R
=R\|A'\lambda\|+eM\|\lambda\|,
\]
contradicting (P25). Thus there is \(g\in X_0\) satisfying
\[
\|Ag-z_a\|_Y\le eM,\qquad
\|g\|_{H^s}\le C_1e^{-\mu}M.                           \tag{P26}
\]
This proof needs neither a closed full range nor an exact right inverse.
All dual spaces in it are the actual Sobolev spaces already specified.

The obtained control can be made smooth without losing its moment.
Choose \(f_j\in C_c^\infty(P;\mathbb C)\) converging to \(g\) in \(X\),
and put
\[
g_j=f_j-\mathcal M(f_j)g_* .
\]
Then \(g_j\in C_c^\infty(P)\), \(\mathcal M(g_j)=0\) exactly, and
\(g_j\to g\) in \(H^s\), since \(\mathcal M(g)=0\).
Choose one sufficiently late index so that the new trace error is
at most \(2eM\) and the control bound is at most
\(2(1+C_1)e^{-\mu}M\). This step only selects an index by convergence;
the requested \(H^s\) bound is already uniform. It does not claim a
bound for all higher smooth norms at once.

## 8. Transfer from the interior observation wall to a complete strong collar

For a smooth control selected in §7, set \(W=E_D^+g-Z\) on
\(G_{B_a}\). Both fields are homogeneous there and outgoing at infinity.
Consequently
\[
W=E_{B_a}^+(Ag-z_a).
\]
The fixed exterior bound from §1, for a fixed large surrounding sphere,
gives an \(H^1\) norm at most \(C eM\).
The compact collar \(\mathcal C\) lies strictly outside \(B_a\);
its distance to \(\Sigma_a\) is positive. Choose a slightly larger
open neighborhood of \(\mathcal C\) still compact in \(G_{B_a}\).
Interior derivative estimates on that neighborhood give
\[
\sum_{|\alpha|\le m}\sup_{\mathcal C}|\partial^\alpha W|
\le C_m eM.                                           \tag{P27}
\]
These estimates concern ambient Helmholtz solutions, so no analytic
regularity of the walls is required.

We also justify one positive complex width, independent of \(e,Z,g\).
For a homogeneous solution on a real ball of fixed radius \(r\),
lift it to the harmonic function \(e^{kt}W(x)\) in four dimensions.
The harmonic Poisson formula on a smaller four-ball bounds its order
\(j\) derivatives by \(C A^j j!r^{-j}\) times its local \(L^2\) norm.
To obtain this bound directly, differentiate the Poisson kernel with
the evaluation point at distance at least a fixed fraction of \(r\)
from the boundary; each derivative has the indicated factorial
bound, and an intermediate radius with controlled surface \(L^2\)
norm is supplied by integration over radii. Evaluating at \(t=0\)
gives the same factorial bound for the Cartesian \(x\) derivatives
of \(W\). A finite real-ball cover of a neighborhood of
\(\mathcal C\) therefore provides uniform constants \(C,A,r>0\)
and convergent holomorphic Taylor expansions on complex balls of
one radius \(\tau_0>0\), with sup norms at most \(CeM\) on their
half-radius balls.

For precision about gluing, choose the Taylor radius uniformly for
every real center in a fixed neighborhood of \(\mathcal C\), using
the same interior distance bound. Two equal-radius complex Euclidean
balls with real centers that intersect have an open real intersection
as well. The Taylor realizations agree with the same real field there,
so the holomorphic identity theorem gives agreement on their connected
complex intersection. Shrinking the common radius once, their union
contains all \(\mathcal T_\tau(\mathcal C)\) and carries one holomorphic
field with
\[
\sup_{\mathcal T_\tau(\mathcal C)}|W^{\rm hol}|
\le C eM.                                             \tag{P28}
\]
The real-overlap argument uses equality on an open subset of
\(\mathbb R^3\), which determines a holomorphic function of three
variables by its Taylor coefficients. No monodromy or unrelated germs
are being assumed away.

Let \(C_{\rm prop}\) dominate the constants in (P27)--(P28).
In §7 take \(e=\varepsilon/[4(1+C_{\rm prop})]\) and then the
smooth moment-corrected approximation described there.
Its error in (S5) is at most \(\varepsilon M\), and its norm is
at most \(C_m\varepsilon^{-\mu}M\). This proves (S6).
The full value trace has \(H^m\) norm bounded by its ambient \(C^m\)
norm. The outgoing normal trace equals the actual normal derivative
of \(W\) and has \(H^{m-1}\) norm bounded by the same ambient norm
and fixed smooth wall charts. This proves (S7).

## 9. Control multipliers and exact limit of the result

On the fixed patch \(P\), the functions \(q,\bar q\) and their
reciprocals have bounded derivatives of every specified finite order.
On a two-dimensional compact smooth surface,
\(H^{m+2}\) embeds continuously into \(C^m\).
The definitions in (S8) therefore obey their claimed norm bound.
Multiplication gives
\[
-q\{-\operatorname{Re}(g/q)\}
 +\frac{i\,\operatorname{Im}(\bar qg)}{\bar q}
=q\,\operatorname{Re}(g/q)+i q\,\operatorname{Im}(g/q)=g.
\]
Also \(\int r=\mathcal M(g)=0\).
The compact supports ensure smooth zero extension to the rest of the
complete wall. All zero sets of \(q\) off the patch remain untouched.

For an absolute requested error \(\delta_{\rm out}<M\), (S6) can be
written as
\[
\|g\|_{H^{m+2}}\le
C_m M^{1+\mu}\delta_{\rm out}^{-\mu}.                 \tag{P29}
\]
For an actual residual of weak size \(e_{\rm res}\), obtaining a
relative error \(\vartheta e_{\rm res}\) would therefore require
\(\varepsilon=\vartheta e_{\rm res}/M\) when this is below one.
No estimate of \(M/e_{\rm res}\) is supplied here.
The polynomial bound as \(\varepsilon\downarrow0\) neither proves
small exact controls nor rules out some more efficient control for a
special target. It is an upper bound, not a lower bound.

The proof has never made \(Z=-U\) on a collar. The target is the
outgoing lift of a wall trace, and (S11) excludes \(-T\) from the
fixed-wall moment-zero space whenever \(T\ne0\). Ordinary motion of
the outer wall, the separate nonlinear realization of \(r\), and
summability of the actual geometry costs are different questions.
The fixed positive \(\tau\) in this theorem is an error-estimation
width for one geometry; it is not a uniform positive terminal width
for a changing-body iteration.

This completes the author proof at the claimed scope. It remains
unverified until an authorized native gate; no gate is used this round.

# END P.md

# BEGIN RESULT.md

# R2B31 result

**AUTHOR_UNVERIFIED, no gate.** A complete positive candidate is supplied
in S.md and P.md for the assigned intermediate control class.

For every fixed actual original-plane CB body, every fixed nonzero-\(q\)
patch, and every fixed complete enclosing wall with a connected positive
gap shell, a target in the actual flux kernel can be approximated with
\[
\|E_D^+g-Z\|_{X_{m,\tau}}\le\varepsilon M,\qquad
\|g\|_{H^{m+2}(\Gamma)}\le C_m\varepsilon^{-\mu}M,
\qquad \operatorname{Im}\int_\Gamma\bar qg=0 .
\]
Here \(g\) is smooth and compactly supported in the prescribed patch,
\(m\ge2\) is any fixed finite integer, and \(Z\) must be the target's
outgoing lift with one continuation across a fixed complete inward
collar. Its direct \(H^1\) collar norm is \(M\). The output norm includes
ambient \(C^m\) error on a smaller complete collar and a holomorphic
sup norm on one fixed positive complex tube. Full value and outgoing
normal traces are consequently controlled on the original wall.

The exponent is explicit in a finite geometric construction:
\(\mu=2^{n+1}-1\), where \(n\) bounds the number of radius-\(r,2r,4r\)
harmonic three-ball steps from one corrected actual wall patch to an
interior complete offset surface. No favorable size of \(n\), or
uniformity as geometry degenerates, is asserted.

The new carrying step is a proved estimate for the actual incoming
adjoint after subtracting \(icU_D\). The restricted dual norm controls
its full complex conormal modulo this one real scalar. Smooth source
separation, Sobolev interpolation, zero extension across the actual
wall, correction of the small surface source in a small coercive ball,
and finite harmonic three-ball chains prove the required Hölder bound.
The complete observation jump gives an exact Green pairing containing
\(-c\ell(z)\); the target's scalar constraint cancels it. Real
Hahn--Banach separation gives the accuracy--control bound. This is
not a conditional theorem whose premise is the missing Runge estimate.

The correct signs are
\[
\ell(Kg)=-\operatorname{Im}\int_\Gamma\bar qg,\qquad
\lambda_*=i(b-\Lambda_B^-T),\qquad
\ell(z)=-[z,\lambda_*]_{\mathbb R}.
\]
This is the negative of A36's \(\ell_*\), with the same kernel.
In particular \(\ell(-T)=-k\|F_{E_B^+T}\|_2^2/(16\pi^2)<0\)
when \(T\ne0\). The theorem therefore does not repair an arbitrary
actual residual \(-T\) at fixed outer wall.

The target continuation assumption is independent of patch control:
it is a fixed inward collar of the observation wall, still positively
separated from the obstacle. No target preimage on \(\Gamma\) or norm
of such a preimage is assumed. It is an infinite-dimensional target
class: outgoing Dirichlet fields from the smaller fixed offset body
provide independent traces, and one real linear condition is imposed.
The auxiliary body is a mathematical continuation surface, not a new
physical source or a replacement obstacle.

This advances the propagation-cost interface only. It does not
establish n37's physical signed realization, the prescribed-epsilon
geometry cost, a uniform estimate for \(M/\|\text{actual residual}\|\),
an exact inverse, an iteration on changing bodies, a second zero wall,
or an original counterpair. For absolute output error \(\delta<M\),
the bound reads \(CM^{1+\mu}\delta^{-\mu}\). Whether it is useful for
a physical sequence still requires the independent physical budget.

Route worth continuing: **yes, at this fixed-geometry candidate scope**.
The recommended next step is an independent whole proof check of the
weak conormal interpolation, the surface-source correction and the
complete Green pairing before any authorized verifier gate.
No new actor, gate or successor task is started here.

# END RESULT.md

# BEGIN SOURCE_READING.md

# Source and dependency ledger

execution_backend: PHAROS. R2B31. No verifier submission.

## Binding task and project material actually read

- TASK.md, whole R2B31 assignment. Entry hash
  fb8febce3de5cae4adb31671c09c5b2212436f456d045a1b5526f8ee4e5bd931.
- PROBLEM.md, whole fixed original problem and current override.
- expert_guidance/GUIDANCE.md, current top instructions and the
  do-not-cite/superseded block. The historical remainder was partially
  displayed but is not claimed as a new whole-file reading.
- materials/replenish6-closure-mechanisms-20261022/START_HERE.md,
  POLICY.json and USER_REQUEST.txt, all three in full. Main owns the
  dynamic role allocation; this worker starts no actor.
- control/focus-review-1200-20261022/LOCAL_RESPONSE_GLOBAL_WALL_COST.md,
  all 255 lines, reread in two bounded chunks after an initial batched
  output was truncated. Exact read hash:
  076815a4a1f7bc698d964aefbc446ea3bbda2bad5171c924ba2ebceee2c49b15.
- human_report/COUNTEREXAMPLE_PROGRESS_20261022_1203.md, full file,
  including its later 12:15 update; and GM c19896a3d6b502bb, full
  finding. These preserve the parked designs and original endpoint gap.
- control/parallel-suggestion-6-20261022/R019_CURRENT_WALL_INVERSE_TRANSFER.md,
  lines 1--145, the exact seed/defect, phase division, scalar flux and
  normalized-propagation scope. This is a reading of sub62's source
  card, not a reading or recertification of original R019.
- Own local_memory/notes.jsonl and events.jsonl, last three entries
  each. They are continuation context, not mathematical dependencies.
- Query-memory, obtain-immediate-conclusions, search-math-results and
  direct-proving skill files. The assignment's explicit no-gate and
  natural-return instructions govern this round.

## Accepted graph inputs and their exact use

**710f3a7e2925744b.** Retrieved through fact_get with its full proof.
Actually read proof §1 through the fixed smooth-exterior Fredholm
inverse argument and §§6,8 completely, plus intervening displayed
material not used. The relevant fixed linear content is the full
outgoing exterior Dirichlet inverse, local smooth-boundary regularity,
separated source construction, distributional jump, and zero-extension
identity. P.md explicitly reconstructs the source, real transpose and
all changed conjugations. None of the shrinking cavity asymptotics,
Hessian or nonlinear finite-descent claims is used.

**edce6d1507222d53.** Statement retrieved through fact_get. Part 1's
FF4 flux convention is used only as a normalization check and is
rederived for the outgoing lift in P.md §2. No translation--rotation
matrix rigidity or two-wall theorem is used.

Fact searches were run before proving, including “boundary partial
Runge outgoing moment codimension” and “quantitative Runge partial
patch complete trace cost”. No returned result supplied this
quantitative fixed-patch theorem. Large statements in an initial
batched output were truncated; later searches were summarized by
identifier rather than treated as full readings.

## Public unverified advice, not predecessors

**GM f03f187f29a94ac0, stage11a A36.** Retrieved by gm_get.
Read complete S.md and P.md, through the beginning of RESULT.md,
from the returned evidence. The remainder of its source/self-review
packet is not claimed read. Its result is AUTHOR_UNVERIFIED.
The exact incoming source, one-real-scalar lock and observation jump
guided the proof. Those carrying steps are all internal in P.md;
no A36 assertion is cited as accepted truth. This assignment has
fixed patch controls only; A36's additional complete real inner-wall
motion and moving outer wall are not imported.

The task's descriptions of sub64, n36, n37 and R019 are retained at
their stated status. This worker did not reread their original proofs
or claim their authors' reading credit. In particular n36's inverse
test is not an actual residual lower bound, and C127/n37 realization
is not a premise of this intermediate-control theorem.

## Exact primary proof consulted and migration boundary

Angkana Rüland and Mikko Salo, *Quantitative Runge Approximation and
Inverse Problems*, arXiv:1708.06307v1 (2017).
[Official version](https://arxiv.org/abs/1708.06307v1);
[official PDF](https://arxiv.org/pdf/1708.06307v1).
Read the existing project text at
literature/papers/1708.06307v1.txt, lines 1--115 and 200--440:
the main hypotheses and Theorems 1--3, Proposition 3.3 and its proof,
and the complete §4 dual/SVD arguments. Earlier portions of §2 were
also visible from the official PDF text. The saved text hash is
15055f9558a49db9cac83546c4659abc9a13ad2a2091c528ef976b7d3da6621a.
No PDF was redownloaded or re-extracted.

The source uses bounded nonresonant Dirichlet problems and a connected
complement. Its extension-target theorem obtains polynomial accuracy
cost by pairing on a farther surface and using interior Hölder
continuation. Those hypotheses do not directly cover the present
outgoing complete-enclosure problem. Here that strategy is rebuilt:
the incoming jump replaces the bounded adjoint, the actual moment is
retained, harmonic three-balls prove the needed continuation, and
real separation replaces the SVD. No statement of the paper is a
black-box hypothesis or unverified external dependency.

The official arXiv page was checked this round and lists only v1.
A title/corrigendum search returned the original paper and official
publication metadata, with no relevant correction identified; this
does not assert that no correction exists. Two Matlas queries for
the needed continuation/Runge statements returned unrelated hits.
They were not used. The fallback was the exact already identified
primary paper, not secondary explanations.

The source card's García-Ferrero--Rüland--Zatoń and Onofrei readings
were read only through that card. This worker did not newly read or
invoke those papers, nor claim a direct outgoing theorem from them.

## Evidence level and work boundary

All new mathematical assertions form one AUTHOR_UNVERIFIED proof
attempt. The native findings record is awareness, not a fact.
No mathematical computation, fact_submit, helper, external message,
publication/upload, model/account/Goal change, root strategy edit or
other worker's private memory read is performed. The mandatory worker
report is written on natural return. No automatic successor is started.

# END SOURCE_READING.md

# BEGIN SELF_AUDIT.md

# Whole-candidate self-audit

AUTHOR_UNVERIFIED. This is an author consistency check, not native
verification and not a substitute for it.

1. **Actual data.** Fixed arbitrary \(k,d\) and coefficient-one plane
   precede the geometry. The material, complete boundary and own
   exterior are connected. Every field uses the complete exterior
   inverse, and every observation is a complete closed wall. No
   artificial disconnected target, physical extra illumination,
   finite-mode source, changed frequency or new cavity/port is used.

2. **Kernel sign.** With fluid normal \(-\nu\) at the inner boundary,
   Green gives the inner contribution \(+\int g\bar q\). Thus
   \(\ell(Kg)=-\mathcal M(g)\). The real dual representative of
   \(-\ell\) is \(i(b-\Lambda^-T)\). A36 uses the opposite sign
   for its named functional; the kernels agree. At \(-T\), the
   complete outgoing flux is strictly negative unless \(T=0\).

3. **Adjoint regularity and jump.** The source density is in
   \(H^{-1/2}(\Sigma_a)\), giving a full \(H^1\) incoming field.
   Continuity and jump \(-\lambda\) are retained. Positive source
   separation gives the finite \(H^s(\Gamma)\) conormal bounds.
   No derivative is taken through the source surface when continuing
   the projected field.

4. **The scalar is real and controlled.** The fixed test \(g_*\)
   has moment one. The scalar \(c=[K_ag_*,\lambda]_\mathbb R\) is
   real, satisfies \(|c|\le C\|\lambda\|\), and removes precisely
   the one moment. The residual conormal is bounded in \(H^{-s}\),
   then in \(L^2\) by interpolation with its independent \(H^s\)
   bound. No uncontrolled scalar minimizer is chosen.

5. **Quantitative estimate is proved, not assumed.** The exact
   zero-extension distribution has a small \(L^2\) surface density.
   A small ball at the fixed \(k\) gives a coercive source correction.
   The remaining field is homogeneous through the real smooth wall.
   Harmonic lifting to four dimensions and the explicit orthogonal
   harmonic expansion yield a radius-\(r,2r,4r\) inequality. Two finite
   chains give exponent \(\beta=2^{-(n+1)}\), including the initial
   Sobolev interpolation loss. Interior \(H^1\) estimation adds
   constants, not another exponent loss. The ball choices depend
   only on the fixed geometry.

6. **Complete enclosure is handled by the source jump.** The target
   is outgoing and extends inward only to a specified offset body.
   Green is applied on the complete exterior of \(\Sigma_{2a}\).
   Its term at infinity vanishes because \(Z\) and \(\bar v\) are
   both outgoing. The scalar contribution is exactly \(-c\ell(z)\).
   The annular complement is not assumed connected in a borrowed
   bounded-domain Runge theorem.

7. **Power exponent and target normalization.** The dual inequality
   is valid for every continuous real dual density, with factor
   \(M\|\lambda\|^{1-\beta}\|A'\lambda\|^\beta\).
   Tangent-line Young estimation gives
   \(\mu=(1-\beta)/\beta=2^{n+1}-1\). Separation of the compact
   image of a Hilbert ball plus a closed error ball yields the stated
   norm cost. All errors scale with the direct continuation norm
   \(M\); no weak-residual-to-strong-norm estimate is inserted.

8. **Smooth controls preserve the exact moment.** Approximate in
   the inherited \(H^{m+2}\) norm and subtract the moment times the
   fixed \(g_*\). Norm and trace convergence survive. One sufficiently
   late smooth approximant meets the fixed finite norm and accuracy
   bounds. There is no claimed uniform control of every derivative
   order simultaneously.

9. **Strong output and complex width.** The comparison field outside
   \(B_a\) is exactly the outgoing lift of its trace error.
   The complete original collar stays a positive distance outside
   \(B_a\). Interior factorial derivative bounds give one uniform
   complex radius. Equal-radius complex balls with real centers
   have real open overlaps whenever they intersect; Taylor
   continuations therefore glue to a single field. This does not
   require the wall itself to be analytic.

10. **Source transfer and physical costs remain separate.** The
    target continuation is an independent restriction on a fixed
    collar, not a preimage assumption on the controlled inner wall.
    The \(h,r\) decomposition is only a smooth multiplier identity.
    The packet supplies no physical realization, prescribed-response
    scale, actual residual ratio bound, changing-geometry uniformity,
    exact root or original equal-FF4 pair.

11. **Accepted inputs versus advice.** Only 710f3a7e2925744b at its
    fixed linear exterior scope and edce6d1507222d53's flux
    normalization are accepted inputs. A36 and the source cards
    are labeled advice; the changed carrying steps are internal.
    The primary Rüland--Salo theorem is not invoked under mismatched
    bounded-domain hypotheses.

12. **Administrative boundary.** No verifier call or mathematical
    computation is made. No other worker's private memory, new role,
    root strategy file, Goal, model/account or external messaging/
    publication is touched. The complete proof attempt is published
    as unverified global memory, and the mandatory timestamped report
    is written before the round ends.

No carrying gap was found in this author audit. The most useful
independent check is the complete P.md §§3--7 chain, especially
interpolation of the real quotient dual and the exact sign in (P23).

# END SELF_AUDIT.md



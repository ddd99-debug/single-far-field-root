started_at_utc: 2026-10-22T04:52:40.987904+00:00
command: /home/ddd/src/Pharos/runtime/venv/bin/codex exec --model gpt-6-astra --config 'model_reasoning_effort="max"' -C /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier --skip-git-repo-check -c 'mcp_servers.pharos={command="python3",args=["-m","pharos.gateway"],env={PHAROS_ROLE="verifier"}}' --dangerously-bypass-approvals-and-sandbox -

OpenAI Codex v0.153.4
--------
workdir: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
model: gpt-6-astra
provider: openai
approval: never
sandbox: danger-full-access
reasoning effort: max
reasoning summaries: none
session id: 01a161f4-49c1-7e52-b4dd-3304b9b69540
--------
user
Run_id: 20261022T045240Z_6555fb79e754. Statement: # Complete-wall range closure for the prescribed balanced phase controls

Worker stage11a, round36 / A36. execution_backend: PHAROS.
Status: **AUTHOR_UNVERIFIED**. This is one complete candidate proposition.
No native verification gate is assigned or invoked. All assertions below
are conclusions of the accompanying author proof, not newly accepted facts.

## Fixed actual objects and pairing

Fix \(k>0\) and \(d\in\mathbb S^2\) before choosing geometry, and retain
the coefficient-one plane \(p(x)=\exp(ikd\cdot x)\). A legal CB material
is a nonempty bounded path-connected open subset of \(\mathbb R^3\) with
compact, connected, smooth, embedded, one-sided complete boundary and
connected complete own exterior. Let \(D\) be such an actual material,
\(\Gamma=\partial D\), and \(G_D=\mathbb R^3\setminus\overline D\).
Its actual sound-soft field is \(U=p+s_D\), where
\((\Delta+k^2)U=0\) on all \(G_D\), \(U|_\Gamma=0\), and \(s_D\)
is outgoing. The normal \(\nu\) points from \(D\) into \(G_D\), and
\(q=\partial_\nu U\).

Let \(B\) be any legal CB material with \(\overline D\Subset B\), put
\(\Sigma=\partial B\), and assume the entire shell
\(\Omega=B\setminus\overline D\) is connected. Its boundary normals are
\(-\nu\) on \(\Gamma\) and \(N\) on \(\Sigma\), with \(N\) pointing
out of \(B\). Set
\[
T=U|_\Sigma,\qquad Q=\partial_NU|_\Sigma.
\]
The wall \(\Sigma\) is an observation surface; it is not inserted into
the scattering problem defining \(U\). All surfaces and surface measures
are complete physical surfaces. No second matched body is hypothesized.

Choose any nonempty relatively compact open subset \(O\) of \(\Gamma\)
on which \(q\) never vanishes. It need not be connected. Define
\[
\mathcal R_O=\{r\in C_c^\infty(O;\mathbb R):\int_\Gamma r\,dS=0\}.
\]
Extend \(r/\bar q\) by zero off \(O\); its support is compact inside
\(O\), so this is smooth on the whole \(\Gamma\). Every zero of \(q\)
outside \(O\) remains in the problem.

Write \(E_D^+g\) for the unique outgoing exterior Dirichlet solution
with trace \(g\) on \(\Gamma\), and
\(E_D^-g=\overline{E_D^+\bar g}\) for its incoming counterpart.
Use \(E_B^\pm\) analogously on \(G_B=\mathbb R^3\setminus\overline B\),
and define the complete DtN maps
\[
\Lambda^\pm f=\partial_NE_B^\pm f|_\Sigma,
\qquad \Lambda^-f=\overline{\Lambda^+\bar f}.
\]
They map \(H^{1/2}(\Sigma)\) to \(H^{-1/2}(\Sigma)\). Incoming means
the conjugate of an outgoing field. The FF4 convention for any outgoing
field \(w\) is
\[
w(R\theta)=\frac{e^{ikR}}{4\pi R}F_w(\theta)+O(R^{-2}).
\]

The target is the complete real Hilbert space
\(Y=H^{1/2}(\Sigma;\mathbb C)_{\mathbb R}\). Surface Sobolev norms use
the weights \((1+\lambda_j)^s\) of the area-orthonormal eigenbasis of
\(-\Delta_\Sigma\). Identify its real dual with
\(H^{-1/2}(\Sigma;\mathbb C)\) by
\[
[f,\lambda]_{\mathbb R}
 =\operatorname{Re}\langle f,\bar\lambda\rangle_\Sigma,
\]
where the bracket on the right extends the **bilinear** area integral.
For smooth data this is \(\operatorname{Re}\int_\Sigma f\bar\lambda\).

For real smooth \(h\) on the complete \(\Gamma\), \(r\in\mathcal R_O\),
and real smooth \(\sigma\) on the complete \(\Sigma\), define
\[
K(h,r)=\gamma_\Sigma E_D^+[-qh+i r/\bar q],\qquad
L(h,r,\sigma)=K(h,r)+Q\sigma.                         \tag{1}
\]
The \(r\) variable is the specified enlarged mathematical control
space. Its physical nonlinear realization is not a premise or a conclusion.

## Exact adjoint and the single candidate annihilator

For \(\lambda\in H^{-1/2}(\Sigma)\), let \(v_\lambda\) be the incoming
surface-source solution on \(G_D\) satisfying
\[
(\Delta+k^2)v_\lambda=-\lambda\delta_\Sigma,\qquad
v_\lambda|_\Gamma=0.
\]
It is locally \(H^1\), is homogeneous on each side of \(\Sigma\), and
has same-normal jumps
\[
[v_\lambda]_{\rm out-in}=0,\qquad
[\partial_Nv_\lambda]_{\rm out-in}=-\lambda.           \tag{2}
\]
Set \(a_\lambda=\partial_\nu v_\lambda|_\Gamma\), a smooth function
because the source and \(\Gamma\) are separated. The exact real transpose is
\[
\begin{split}
[L(h,r,\sigma),\lambda]_{\mathbb R}
={}&-\int_\Gamma h\operatorname{Re}(q\bar a_\lambda)
 +\int_O r\operatorname{Im}(a_\lambda/q)\\
 &+\operatorname{Re}\langle Q\sigma,\bar\lambda\rangle_\Sigma.
\end{split}                                                       \tag{3}
\]

Define the actual smooth functions and real functional
\[
\lambda_* = i(Q-\Lambda^-T),\qquad
\ell_*(f)=[f,\lambda_*]_{\mathbb R},\qquad
\delta_* =\operatorname{Im}(\bar Q\Lambda^-T)
          =-\operatorname{Im}(Q\Lambda^+\bar T).         \tag{4}
\]
Then \(\lambda_*\ne0\). The complete annihilators are exactly
\[
\operatorname{Ann}_{\mathbb R}\operatorname{Ran}K
       =\mathbb R\lambda_*,                             \tag{5}
\]
\[
\operatorname{Ann}_{\mathbb R}\operatorname{Ran}L
 =\begin{cases}
   \mathbb R\lambda_*,&\delta_*\equiv0\text{ on all }\Sigma,\\
   \{0\},&\delta_*\not\equiv0.
  \end{cases}                                          \tag{6}
\]
In particular, no additional continuous annihilator comes from any
conormal zero, wall handle, shell resonance, or unused part of either wall.
This refers to the stated complete topology and control space.

More explicitly, every annihilator of \(K\) has a single real constant
\(c\) such that
\[
a_\lambda=i c q\quad\hbox{on }O,\qquad
v_\lambda=i c U\quad\hbox{throughout }\Omega,\qquad
\lambda=c\lambda_* .                                  \tag{7}
\]
The outgoing bilinear-dual convention is \(z_\lambda=\bar v_\lambda\):
its source is \(-\bar\lambda\delta_\Sigma\), its shell value is
\(-ic\bar U\), and its jump is \(-\bar\lambda\). Continuation of the
locked field stops at \(\Sigma\); (2) determines its exterior extension.

## Complete range closures and the actual correction residual

In \(Y\),
\[
\overline{\operatorname{Ran}K}=\ker\ell_*,\qquad
\overline{\operatorname{Ran}L}
 =\begin{cases}
   \ker\ell_*,&\delta_*\equiv0,\\
   Y,&\delta_*\not\equiv0.
  \end{cases}                                          \tag{8}
\]
The same formulas hold for the closure of these smooth-control ranges in
\(H^t(\Sigma;\mathbb C)_{\mathbb R}\) for every real \(t\le1/2\),
including \(L^2\). No stronger spatial topology is asserted here.

Let
\[
\mathcal P(T)=\operatorname{Im}\int_\Sigma\bar T\Lambda^+T
 =\frac{k}{16\pi^2}\|F_{E_B^+T}\|_{L^2(\mathbb S^2)}^2. \tag{9}
\]
It is strictly positive when \(T\ne0\). The exact off-root identities are
\[
\ell_*(T)=-\mathcal P(T),\qquad
\ell_*(L(h,r,\sigma))=\int_\Sigma\sigma\delta_* .       \tag{10}
\]
Consequently, if \(T\ne0\) and \(\delta_*\equiv0\), the actual Newton
target \(-T\) is outside even the closure of the full range, and
\[
\operatorname{dist}_{Y}(-T,\overline{\operatorname{Ran}L})
 =\frac{\mathcal P(T)}{\|\lambda_*\|_{H^{-1/2}(\Sigma)}}>0. \tag{11}
\]
Every exact solution of \(L(h,r,\sigma)=-T\) would have to obey
\[
\int_\Sigma\sigma\delta_*=\mathcal P(T).                \tag{12}
\]
The same scalar equality holds in the limit for any sequence approximating
\(-T\). If \(\delta_*\not\equiv0\), choose the fixed smooth real
\[
\sigma_0=\mathcal P(T)\delta_*/\int_\Sigma\delta_*^2.
\]
Then \(-T-Q\sigma_0\in\overline{\operatorname{Ran}K}\). This gives
qualitative approximation, with no bound on the inner controls.

The incident-plane work and the whole exterior DtN are explicit. With
\(p_\Sigma=p|_\Sigma\) and
\[
j_p=\partial_Np-\Lambda^+p_\Sigma,
\]
one has
\[
Q=j_p+\Lambda^+T,\quad
\lambda_*=i\{j_p+(\Lambda^+-\Lambda^-)T\},\quad
\operatorname{Im}\int_\Sigma\bar T j_p=-\mathcal P(T).  \tag{13}
\]
Thus the original coefficient-one incident work has not been replaced by
a free density or suppressed by an outgoing assumption on \(U\).

For a fixed-wall output \(W=K(h,r)\), the tempting root density \(iQ\)
has the precise off-root error
\[
[W,iQ]_{\mathbb R}
 =\operatorname{Im}\int_\Sigma\bar T\Lambda^+W
 =\operatorname{Im}\int_\Sigma W\Lambda^+\bar T.         \tag{14}
\]
The correction \(-i\Lambda^-T\) in (4) cancels exactly this term.

At \(T=0\), \(\lambda_*=iQ\ne0\), \(\delta_*=0\), and
\[
\overline{\operatorname{Ran}L}
 =\{f\in Y:\operatorname{Im}\int_\Sigma f\bar Q=0\}.  \tag{15}
\]
This is the one real flux compatibility at an exact root, stated only
conditionally on such a root. No existence of an enclosing zero wall is
asserted.

## Actual-body instantiation and scope

One may freeze any sufficiently small but strictly positive member of the
actual original-plane family of accepted fact **710f3a7e2925744b**, part B.
Around either of its transverse conormal zeros there is a small deleted
chart disk with no other zero; a relatively compact annulus there supplies
\(O\). The argument works for every \(D\) and \(O\) above and does not
require the transverse-zero construction beyond this instantiation.

This determines the continuous compatibility of the specified enlarged
space. It proves no closed range, bounded inverse, analytic-width estimate,
physical realization of all \(r\), summable geometric cost, nonlinear
correction, or original counterpair. The survival condition in (6) is an
exact criterion, not a claim that it always holds or always fails off root.
. Proof:
# Proof of the complete-wall annihilator and off-root defect

AUTHOR_UNVERIFIED, stage11a round36. The notation and complete hypotheses
are those defined before the claims in S.md. This is one candidate proof;
its internal steps are not separately promoted to facts.

## 1. Accepted analytic inputs and the actual full forward problem

Accepted fact **710f3a7e2925744b**, Definitions and proof §6, supplies the
complete smooth-exterior Dirichlet solution, the separated-surface source
construction, the material normal convention, and the full fixed-wall
Green pairing. Its proof §8 gives the smooth-boundary zero-extension
argument and shows explicitly that continuation must stop at the
observation source. These inputs are used at their stated linear analytic
scope. The nonlinear Hessian or finite-descent conclusion is not used.
The FF4 flux convention is also contained in accepted fact
**edce6d1507222d53**, part 1, for arbitrary outgoing fields and their full
wall traces. We reproduce the needed Green calculations below, including
the different source density and conjugations in the present problem.

The geometry is fixed throughout. No uniform inverse as the shell gap
shrinks is needed. Outgoing and incoming Dirichlet problems on a complete
smooth exterior are unique; the incoming one follows by conjugation.
All data used for the forward control problems are smooth. Complete
exterior elliptic regularity makes their restrictions to \(\Sigma\)
smooth. Positive separation from \(\Gamma\) ensures this even for weak
inner data. No inversion of a shell Dirichlet problem occurs, so the
frequency may be a Dirichlet eigenfrequency of the shell.

For clarity, the full incoming fundamental solution is
\(\Phi^-(x)=e^{-ik|x|}/(4\pi|x|)\), with
\((\Delta+k^2)\Phi^-=-\delta_0\). For
\(\lambda\in H^{-1/2}(\Sigma)\), define its incoming single layer
\[
S^-_\Sigma\lambda(x)
 =\langle\Phi^-(x-\cdot),\lambda\rangle_\Sigma
\quad(x\notin\Sigma).
\]
Its local finite-energy extension is continuous across \(\Sigma\), and
its normal derivative has out-minus-in jump \(-\lambda\). This also
follows by testing the distributional equation against a smooth test
function: for a continuous piecewise homogeneous field, the surface
coefficient in \((\Delta+k^2)v\) is precisely the difference of the two
same-normal derivatives. The energy trace mapping can be checked with
the full truncated inverse of fact 710f3a7e2925744b, proof §1, as follows.
Fix an enclosing sphere \(S_R\) outside \(\overline B\), let
\(X_R=\{z\in H^1(B_R\setminus\overline D):z|_\Gamma=0\}\), and impose
the complete incoming sphere DtN \(\Lambda^-_R\). The incoming form is
the conjugate of that fact's Fredholm-invertible outgoing form:
\[
\mathfrak a^-(v,z)=
\int_{B_R\setminus\overline D}(\nabla v\cdot\nabla\bar z-k^2v\bar z)
-\langle\Lambda^-_R\gamma_Rv,\overline{\gamma_Rz}\rangle.
\]
The functional \(z\mapsto\langle\lambda,\overline{\gamma_\Sigma z}\rangle\)
is bounded on \(X_R\) by the interior trace theorem. Solving
\(\mathfrak a^-(v,z)=\langle\lambda,\overline{\gamma_\Sigma z}\rangle\)
and extending through the exact incoming sphere DtN gives
\(\|v\|_{H^1(B_R\setminus\overline D)}
\le C_R\|\lambda\|_{H^{-1/2}(\Sigma)}\).
This solution has distributional source \(-\lambda\delta_\Sigma\).
For smooth densities it is the Dirichlet-corrected layer (P1) below.
Approximation of \(\lambda\) by smooth densities now proves that the
source construction and the weak jump identity extend to all
\(H^{-1/2}\) densities. No layer boundary operator is inverted at an
interior eigenfrequency.

The trace \(b_\lambda=\gamma_\Gamma S^-_\Sigma\lambda\) is smooth,
since the two compact surfaces have positive distance. Define
\[
v_\lambda=S^-_\Sigma\lambda-E_D^-b_\lambda.             \tag{P1}
\]
The correction is homogeneous through \(\Sigma\); it creates no jump
there. Thus (P1) has zero trace on all \(\Gamma\), is incoming at
infinity, is locally \(H^1\), and has exactly source and jumps (2).
The difference of two such solutions is a homogeneous incoming
Dirichlet solution on all \(G_D\), hence vanishes. This proves existence
and uniqueness of the adjoint at the claimed regularity. The conormal
\(a_\lambda\) is smooth on \(\Gamma\) by boundary regularity and the
gap. All of \(\Gamma\), not just the controlled patch, is present in
(P1).

## 2. Derivation of the transpose, with both radiation signs

Let \(w=E_D^+g\), for smooth \(g\) on \(\Gamma\). The conjugate
\(\bar v_\lambda\) is outgoing. Apply the bilinear Green identity to
\(w,\bar v_\lambda\) separately on \(\Omega\) and on the portion of
\(G_B\) inside a large sphere. The combined contribution of the inner
boundary is
\(-\int_\Gamma g\bar a_\lambda\), because the fluid normal there is
\(-\nu\). The two contributions at \(\Sigma\) combine to
\[
-\langle w,[\partial_N\bar v_\lambda]\rangle_\Sigma
 =\langle\gamma_\Sigma w,\bar\lambda\rangle_\Sigma.
\]
The terms containing \(\partial_Nw\) cancel because the adjoint trace
is continuous. The bilinear Wronskian on the large sphere tends to zero:
both \(w\) and \(\bar v_\lambda\) are outgoing. One must not replace
this with a same-sign sesquilinear Wronskian, which generally has a
nonzero radiative limit. Consequently
\[
\langle\gamma_\Sigma E_D^+g,\bar\lambda\rangle_\Sigma
 =\int_\Gamma g\bar a_\lambda.                        \tag{P2}
\]
One can first prove (P2) for smooth \(\lambda\) and pass by continuity
using (P1), so no classical normal trace is incorrectly imposed on an
arbitrary dual density at \(\Sigma\).

For \(g=-qh+i r/\bar q\), take real parts. On \(O\), write
\(z=a_\lambda/q\). Since
\(\operatorname{Re}(i\bar z)=\operatorname{Im}z\), the second term is
\(\int_O r\operatorname{Im}(a_\lambda/q)\). Adding the direct
observation variation gives exactly (3). In the outgoing bilinear
notation \(z_\lambda=\bar v_\lambda\), the same identity is
\(\int_\Sigma w\bar\lambda=\int_\Gamma g\partial_\nu z_\lambda\).
These are two conventions for the same transpose, not two independent
adjoints.

## 3. The phase constraint forces a single constant

Suppose \(\lambda\) annihilates all \(K(h,r)\). The complete real
\(h\) tests imply
\[
\operatorname{Re}(q\bar a_\lambda)=0\quad\hbox{on }\Gamma.
                                                               \tag{P3}
\]
In particular, \(\operatorname{Re}(a_\lambda/q)=0\) on \(O\).
The \(r\) tests say that the smooth real function
\(b=\operatorname{Im}(a_\lambda/q)\) is orthogonal to all compactly
supported smooth tests on \(O\) with total integral zero.

Choose once a real \(\psi\in C_c^\infty(O)\) with integral one. For
each real \(\varphi\in C_c^\infty(O)\), the function
\(r=\varphi-(\int\varphi)\psi\) is allowed. Therefore
\[
\int_O\varphi b=(\int_O\varphi)\int_O\psi b.
\]
The fundamental test-function identity gives \(b=c\) on all \(O\),
where \(c=\int_O\psi b\in\mathbb R\). This also handles disconnected
\(O\): only one total-integral constraint was imposed, so there is one
constant, not a separate constant for each component. Together with
(P3),
\[
a_\lambda=i c q\quad\hbox{on }O.                       \tag{P4}
\]
Division has been used only on \(O\), where it is authorized by the
nonvanishing assumption.

## 4. Cauchy propagation through the entire connected shell

Set \(z=v_\lambda-i c U\) in \(\Omega\). It solves the homogeneous
Helmholtz equation, and its Dirichlet and \(\nu\)-normal data vanish
on \(O\). Choose a smaller nonempty smooth wall patch compactly
contained in \(O\). Extend \(z\) by zero through that patch into a
small material-side neighborhood. Its distributional Helmholtz equation
has no surface value or derivative source, because both Cauchy traces
are zero. The extension is therefore a homogeneous solution through
the patch. Such solutions are analytic in the Euclidean interior: the
lift \(e^{kt}z(x)\) is harmonic in one additional real variable.
It vanishes on an open material-side set and hence throughout a small
connected neighborhood. Interior continuation on the connected
\(\Omega\) now gives
\[
v_\lambda=i c U\quad\hbox{on all }\Omega.               \tag{P5}
\]
No analytic wall, simple eigenvalue, absence of handles, or continuation
through a conormal zero was required. In particular (P5) supplies the
inner Cauchy data on every piece of \(\Gamma\), including every zero
of \(q\). It also shows that the controls off \(O\) introduce no
further annihilator.

## 5. The observation jump determines the density completely

As an \(H^1\) field the adjoint has one trace across \(\Sigma\).
Equation (P5) makes it \(icT\). Its incoming exterior restriction is
therefore \(icE_B^-T\), by the complete exterior Dirichlet uniqueness.
The inner derivative is \(icQ\), and the outer derivative is
\(ic\Lambda^-T\). The actual jump equation, not continuation of
\(icU\) into \(G_B\), gives
\[
-\lambda=ic(\Lambda^-T-Q),\qquad
\lambda=c\lambda_* .                                  \tag{P6}
\]
This proves in particular that any continuous annihilator, initially
only in \(H^{-1/2}\), is smooth.

Conversely define a piecewise field by \(icU\) on \(\Omega\) and
\(icE_B^-T\) on \(G_B\). Its traces coincide, it has zero trace on
all \(\Gamma\), and its derivative jump is \(-c\lambda_*\).
It is an incoming solution of precisely the adjoint problem with that
density, hence is \(v_{c\lambda_*}\). Its inner derivative is
\(icq\), and (3) for the inner controls reduces to
\(c\int_O r=0\). Thus every \(c\lambda_*\) annihilates \(K\).
Nonvanishing of \(\lambda_*\) is checked in §7. This proves (5).

For the observation motion, pointwise calculation gives
\[
\operatorname{Re}(Q\bar\lambda_*)
 =\operatorname{Re}[-i|Q|^2+iQ\Lambda^+\bar T]
 =-\operatorname{Im}(Q\Lambda^+\bar T)=\delta_* .         \tag{P7}
\]
This calculation uses \(\overline{\Lambda^-T}=\Lambda^+\bar T\).
The real \(\sigma\) tests on the complete \(\Sigma\) annihilate
\(c\lambda_*\) exactly when \(c\delta_*=0\) as a smooth real
function. The two alternatives (6) follow. At no point is division by
\(Q\) used; its complete zero set remains allowed.

## 6. Duality gives range closure, without an inverse assertion

Every continuous real-linear functional on \(Y\) has the stated
pairing with a unique \(\lambda\in H^{-1/2}(\Sigma;\mathbb C)\).
The annihilator of a linear subspace equals the annihilator of its
closure. If a vector lies outside a closed linear subspace of a real
Hilbert space, its orthogonal projection onto the orthogonal complement
gives a continuous real functional separating it from that subspace.
Applying this fact to (5) and (6) proves exactly (8).

For \(t\le1/2\), a continuous dual density for \(H^t\) belongs to
\(H^{-t}\subset H^{-1/2}\), so any annihilator in that dual was already
classified above. Conversely \(\lambda_*\), being smooth, belongs
to every such dual. The same real separation argument proves the
claimed \(H^t\) closures. This is an upgrade of the adjoint's regularity
and a compatible family of weaker target topologies; it does not make
a claim in an unexamined stronger or analytic topology.

No statement here bounds control norms. In particular, density says
that each target in the stated closure can be approximated by smooth
controls; it does not assert a convergent control sequence, membership
in the exact range, or a right inverse. Positive-gap smoothing of the
inner propagation is fully consistent with the result.

## 7. Full radiation and the strictly positive off-root compatibility

The bounded-shell energy identity for the actual total field is
\[
\int_\Omega(|\nabla U|^2-k^2|U|^2)
  =\int_\Sigma\bar T Q,
\qquad \operatorname{Im}\int_\Sigma\bar T Q=0.          \tag{P8}
\]
The term on \(\Gamma\) vanishes because the complete Dirichlet trace
of \(U\) is zero. This is a bounded-domain identity. It does not
assume that \(U=p+s_D\) is outgoing.

For smooth \(f,g\) on \(\Sigma\), apply the bilinear Green identity
to \(E_B^+f,E_B^+g\) in the truncated exterior. Its outgoing-outgoing
Wronskian at infinity is zero, so
\[
\int_\Sigma f\Lambda^+g=\int_\Sigma g\Lambda^+f.         \tag{P9}
\]
Together with \(\Lambda^-g=\overline{\Lambda^+\bar g}\), this says
that the sesquilinear adjoint of \(\Lambda^+\), in the natural trace
duality, is exactly \(\Lambda^-\):
\(\int(\Lambda^+f)\bar g=\int f\,\overline{\Lambda^-g}\).
In the sesquilinear energy identity for \(w=E_B^+T\), the imaginary
outer flux equals the imaginary \(\Sigma\) flux. Its FF4 expansion
gives
\[
\operatorname{Im}\int_\Sigma\bar T\Lambda^+T
 =\lim_{R\to\infty}\operatorname{Im}\int_{S_R}\bar w\partial_Rw
 =\frac{k}{16\pi^2}\int_{\mathbb S^2}|F_w|^2.           \tag{P10}
\]
The normalization agrees with accepted fact edce6d1507222d53, part 1.
If the right side is zero, outgoing Rellich uniqueness makes \(w=0\)
in the connected exterior, hence \(T=0\). Therefore (9) is strictly
positive for nonzero \(T\). Bilinear reciprocity (P9) also gives
\(\int T\Lambda^+\bar T=\int\bar T\Lambda^+T\); thus either of
these full quadratic expressions has the same radiation term.

Using (P8), (P9), and the exact definition of \(\lambda_*\),
\[
\begin{split}
\ell_*(T)
 &=\operatorname{Re}\int_\Sigma T[-i\bar Q+i\Lambda^+\bar T]\\
 &=\operatorname{Im}\int_\Sigma T\bar Q
   -\operatorname{Im}\int_\Sigma T\Lambda^+\bar T
 =-\mathcal P(T).                                      \tag{P11}
\end{split}
\]
If \(T\ne0\), this proves \(\lambda_*\ne0\). If \(T=0\) and
\(Q=0\) as well, the same zero-extension and continuation argument
applied at \(\Sigma\) would make \(U=0\) on the connected \(G_D\).
That contradicts \(U=p+s_D\), \(|p|=1\), and \(s_D=O(|x|^{-1})\).
Thus \(T=0\) implies \(Q\not\equiv0\), and
\(\lambda_*=iQ\ne0\). Nonvanishing in (5) is now proved in all cases.

Equations (5) and (P7) give
\(\ell_*(L)=\int\sigma\delta_*\). Combining this with (P11) yields
the exact scalar requirement (12), also for approximation by continuity.
When \(\delta_*=0\) and \(T\ne0\), the distance to the closed
hyperplane \(\ker\ell_*\) is \(|\ell_*(-T)|/\|\ell_*\|_{Y'}\).
The spectral Sobolev duality in S.md gives
\(\|\ell_*\|_{Y'}=\|\lambda_*\|_{H^{-1/2}}\): the real supremum
equals the complex dual supremum by rotating a test vector. This proves
(11). When \(\delta_*\ne0\), the specified \(\sigma_0\) has
\(\int\sigma_0\delta_*=\mathcal P(T)\); hence
\(\ell_*(-T-Q\sigma_0)=0\), proving the stated approximation result.

At \(T=0\), all DtN residual terms vanish, and (6), (8) reduce to
(15). The one real annihilator survives every real outer motion because
\(\operatorname{Re}(Q\overline{iQ})=0\) pointwise. This conditional
root calculation is compatible with any independent obstruction to
the existence of a root in a particular geometric family.

## 8. Original incident work and the naive root-density error

On \(G_B\), the actual scattered field \(s_D\) is outgoing and has
trace \(T-p_\Sigma\). Thus it is \(E_B^+(T-p_\Sigma)\) there. Taking
the complete outward normal derivative gives
\[
Q=\partial_Np+\Lambda^+(T-p_\Sigma)=j_p+\Lambda^+T.
                                                               \tag{P12}
\]
This is an identity for the one fixed field \(U_D\). The expression
\(j_p\) is completely determined by the original plane and the
complete exterior DtN of the chosen test body \(B\). Equivalently it
is the conormal of the ordinary same-plane sound-soft response of
\(B\), whose existence requires no matching assumption. Substitution
in (4) and (P8) proves all three identities in (13). In particular the
incident work \(\operatorname{Im}\int\bar Tj_p\) exactly balances
the positive radiation \(\mathcal P(T)\); neither is discarded.

Finally take \(w=E_D^+[-qh+i r/\bar q]\), \(W=w|_\Sigma\). In the
shell, the bilinear Green identity for \(\bar U,w\), with fluid
normal \(-\nu\) on \(\Gamma\), gives
\[
\int_\Sigma(\bar T\partial_Nw-W\bar Q)
  =-\int_\Gamma(-qh+i r/\bar q)\bar q
  =\int_\Gamma |q|^2h-i\int_Or.                        \tag{P13}
\]
The last term is zero and the remaining right side is real. On the
whole exterior of \(B\), \(w\) is outgoing, so
\(\partial_Nw=\Lambda^+W\). Taking imaginary parts of (P13), and
then using (P9), gives precisely (14). Subtracting the contribution
of \(i\Lambda^-T\) cancels it. This independently checks the
conjugation and orientation in (P6).

## 9. What the result decides

The prescribed local complex freedom modulo its one real integral does
force constant Cauchy locking on the entire connected shell. It leaves
exactly one continuous defect for the fixed observation wall, and either
that one or none after the full real observation motion. The exact
survival test is the full function \(\delta_*\), not just a scalar
integral, and its off-root correction residual is the positive full
radiation \(\mathcal P(T)\).

For the actual 710f3a7e2925744b body one freezes an allowed positive
parameter member. The real inverse function theorem at one of its
rank-two conormal zeros isolates that zero in a smooth chart; choose
any smaller annulus compactly inside the punctured chart for \(O\).
No part of the zero or any other wall is removed from the physical
problem. This supplies the requested actual-body instance without
reconstructing the accepted finite source descent.

The proof is independent of whether the r controls have the C127/n37
nonlinear realization. Establishing that separate arrow, or obtaining
a quantitative inverse and nonlinear budget after it, is not part of
this result. No hypothetical second matched obstacle, prescribed free
source, auxiliary physical incidence, or conclusion of an exact pair
has entered the argument.


Use AGENTS.md to verify the above proof for the statement. Write the verification JSON to this exact path: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T045240Z_6555fb79e754/verification.json.
codex
I’ll use the three required verification skills in order, check the cited facts and the proof’s calculations, and write the verdict to the specified JSON file.
exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/verify-sequential-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
name: verify-sequential-statements
description: Verify a markdown proof in the order it is written. Use when the task is to check local correctness, theorem applicability, and reasoning gaps statement by statement through a paper-style proof.
---

# Verify Sequential Statements

Check each statement and subproof in order and log all local issues.

## Input Contract

Assume:

- `Proof` is markdown text.
- The proof is written in good mathematical order.
- `Statement` contains the target theorem statement and its hypotheses.

Do not split the proof with utility code. Read the markdown in order and use its own structure.

## Procedure

1. Extract the assumptions and hypotheses from `Statement` before checking the proof.
2. Iterate through the statements/subproofs in the order they appear in the markdown.
3. For each item, determine a location key:
   - use the displayed theorem/lemma/claim heading if present,
   - otherwise use a local textual locator such as `proof paragraph 2`.
4. Check local reasoning:
   - Is the inference valid?
   - Are assumptions stated and sufficient?
   - Is each theorem application valid in context?
   - Are there skipped or hand-wavy steps?
5. Pay special attention to assumptions that an object exists or satisfies a property — sometimes such an object has not been constructed, or it exists but has not been proved to satisfy the claimed property.
6. Audit whether the assumptions from `Statement` are actually used in the proof.
7. If some assumptions seem unused, do not assume they are harmless. Reason carefully about whether:
   - the assumption is truly redundant, or
   - the proof is silently omitting a necessary use of it and therefore has a gap or error.
8. Classify findings:
   - `critical_error`: logical contradiction, invalid theorem use, false implication.
   - `gap`: missing derivation, vague justification, unsupported step, or suspiciously unused assumptions whose role is not justified.
9. Also apply the **Hard Prohibitions** defined in the verifier contract (`agents/contracts/verifier.md`, "Hard Prohibitions to enforce"): P1 (citing `problem.md` / `data/<NAME>.md` as a substantive math source), P3 (an unproven conditional premise with no same-paragraph `fact_id` citation), P5 (a vague gesture at a "well-known"/"classical" result without a specific citation), and P6 (a statement that is not self-contained). Do not restate or fork the prohibition wording here — read and apply it from the contract so there is a single source of truth. These prohibitions are strictly additive: they only ever add findings (reject more), never remove them.
10. Keep each checked item in context for the synthesis step. You persist nothing —
   the verifier is stateless; the worker does all writing.

## Output Contract

Produce one record per checked item, kept in context for synthesis:

```json
{
  "location": "Lemma 3",
  "status": "checked",
  "critical_errors": [
    {"location": "Lemma 3", "issue": "Incorrect implication from A to B."}
  ],
  "gaps": [
    {"location": "Lemma 3", "issue": "Missing justification of boundedness."}
  ]
}
```

## Tools

- None — pure reasoning over the proof; findings stay in context.

exec
/bin/bash -lc pwd in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier

exec
/bin/bash -lc 'rg --files -g AGENTS.md -g GUIDANCE.md -g SKILL.md . ../expert_guidance' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
../expert_guidance/GUIDANCE.md

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/check-referenced-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
name: check-referenced-statements
description: Validate externally referenced theorems by querying arXiv theorem search first and Codex's built-in web search second. Use when a markdown proof cites statements from external papers.
---

# Check Referenced Statements

Validate every external-paper reference used in the proof.

## Input Contract

For each cited external theorem/lemma/definition:

- location where it is used,
- the full referenced statement text.

## Procedure

1. Query `search_arxiv_theorems` using the full referenced statement as `query`.
2. Inspect returned results and compare theorem text directly to the referenced statement in reasoning.
3. Expand the definitions and terminology appearing in the cited statement using the cited paper's context before deciding whether the theorem applies.
4. Check whether the same words in the current proof mean the same thing as they do in the cited paper. In mathematics, identical words can carry different definitions in different contexts. Distinguish similar-looking definitions: compare their exact formulas, notation, and quantifiers; do not collapse two just because the names or formulas look close.
5. Accept as matched and applicable only when both are true:
   - the result clearly corresponds to the cited statement,
   - the contextual definitions and hypotheses align with the current problem.
6. If the theorem exists but the current proof uses different definitions, hypotheses, ambient objects, or a subtly different defining formula, record a critical error for incorrect application.
7. If the proof uses the cited statement to derive further conclusions, verify that transition too: a hand-wavy specialization or instantiation is a `gap`; a logically invalid transition is a `critical_error`; if it deduces one property from another, compare their exact defining formulas before accepting.
8. If no match is found, use Codex's built-in web search with the same statement text.
9. If still not found, emit a critical error:
   - location: where the citation is used,
   - issue: referenced theorem appears non-existent or incorrectly cited.
10. When a step cites an internal `fact_id` (16 hex characters) rather than an external paper, apply the verifier contract's P3-supplement **chain check** (`agents/contracts/verifier.md`): read the cited fact from the project fact graph and, if its own statement carries an unproven conditional premise, record the inherited defect as a `critical_error`. Read and apply the wording from the contract; do not fork it here.
11. Keep each reference check in context for the synthesis step (you persist nothing —
   the verifier is stateless).

Do not rely on dedicated comparison utility code; perform comparison through careful reasoning.

## Output Contract

Produce one record per reference check, kept in context for synthesis:

```json
{
  "location": "Lemma 2",
  "referenced_statement": "Exact statement text",
  "context_expansion": "In the cited paper, 'regular' means regular with respect to the valuation topology.",
  "arxiv_match_found": false,
  "web_match_found": false,
  "critical_error": {
    "location": "Lemma 2",
    "issue": "Referenced external theorem was not found in arXiv search or Codex built-in web search."
  }
}
```

## Tools

- `search_arxiv_theorems`
- Codex's built-in web search

(Findings stay in context for synthesis — nothing is persisted.)

exec
/bin/bash -lc 'cat ../expert_guidance/GUIDANCE.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
# 最新执行：及时补充约六实际角色，重点整张零壁闭合新机制

香港2026-10-22 12:08用户逐字：“让三维 main 尽快安排后继任务，尽量维持约6个实际运行的研究角色，允许动态调整；重点探索能突破整张零边界闭合缺口的新机制，充分利用 Rethlas 历史，避免重复研究。” materials/replenish6-closure-mechanisms-20261022三文件全文已读，完整原话/转达已入INSTRUCTIONS。不得只登记计划或等半小时再补；按有用独立问题实际原生启动，main拥有具体选线，约六动态而非凑数。

12:00复盘已完成，见human_report/COUNTEREXAMPLE_PROGRESS_20261022_1203.md和GM c19896a3d6b502bb。保留a35当前完整两端C¹工作；n36环面近似后闭合和r2a12半径曲率设计未付核心输入，停放具体设计。新一轮拟以已接受实际法导零点＋原审C127完整非线性响应的两侧可调性为一个结构首probe，配以原证明成本读取、定量传播来源、正交自由边界机制读取及终点兼容反检验；实际分配由新TASK/回执/STATE确认，派工不算数学成果。

原题全部条件、原单位p、完整辐射、Rethlas信用/阅读范围、单gate、模型账户、原Goal、二维停止均保持。下一原控制04:15:31UTC，宏审06:15:31UTC；12:00集中复盘不因新授权重开或顺延。新任务自然返回/关键失败提前复盘；下一集中整壁机制比较并入既定06:15:31宏审。既有止损继续，不自动增腔/端口/模态，不把自由复源或矩阵替代原题。

---

# 当前生效：三维约六研究角色的动态建议，保留原题反例焦点

2026-10-22香港11:36用户逐字：“加大马力，三维实际运行的研究角色提升到6个（仅建议），允许助手，允许动态变化；把我的watch命令行告诉我”。本项目materials/parallel6-advisory-20261022/START_HERE.md、POLICY.json、USER_REQUEST.txt已全文读，完整指令已追加INSTRUCTIONS。

**旧main＋2研究上限被明确取代。** 目标约六名实际运行研究角色，workers和native pharos sub合计，main/verifier不计其中；六是动态建议，不强制凑数，也不重新实行3C3U。原题反例主攻、Rethlas高可信原审信用与实际阅读边界、原题全部条件、当前模型账号、单在途gate均保持。二维继续暂停停止，禁止恢复。不得为这条运维变更新开审核／上传。

保留a35两端共振完整相对C¹与n36环面原题整壁闭合在途任务；新增角色须各自处理未重复的承重问题和历史反检验，以真实运行计数，不只写计划。具体动态实际分配与未用容量原因在human_report/PARALLEL_SUGGESTION_6_ACK_20261022.md及control/parallel-suggestion-6-20261022/STATE.json。旧当前TASK中的“两份额”元数据由本条覆盖，已有数学问题不打断。

**香港2026-10-22 12:00／04:00UTC复盘、自然交付／失败提前触发、原锚下一04:15:31控制与06:15:31宏审保持，不因扩容顺延。** 只得固定秩代数／绝对误差、未同时支付原载荷／完整辐射／相对误差，或两结构模块结束仍无第二整壁独立闭合输入，仍须停具体设计、综合失败，不自动堆腔／端口／模态。新增可用容量不是解除止损，也不承诺短期部分定理。原Goal持续active。

以下资源集中历史中的“两份额”只保留执行沿革；其原题反例焦点、保存成果、止损和二维停止条款继续有效。

---

# 历史资源集中：RESOURCE_FOCUS_20261022（两份额上限已取代，反例焦点保持）

用户已明确执行：“那就按你的建议执行：当前所有pharos上传github仓库，然后集中三维反例构造，保留 main＋2份研究容量；二维在途审核自然收尾后暂停，保存全部成果。让三维 main 充分利用 Rethlas 历史，避免重复研究，当然也要有自主意识探索新机制，并明确下一次复盘的止损条件。” 本项目START_HERE.md及ARCHIVE_BASELINE.json已全文读，逐字命令入INSTRUCTIONS。

**此命令取代下文旧3C3U及N2/X1配置，也使上一轮“建议未执行”成为历史。** 研究工人／原生助手合计最多2，main之外按需最多1原生verifier；保持模型、reasoning、当前账号与原题。只由main决定本三维数学派工，不操作二维。原Goal保持active，旧Goal文字UNIQUENESS_ONLY不再是有效方向。不能把源零点、一次下降、有限秩代数、小残差或部分定理代替两个不同合法CB体的精确同单位平面波全复FF4反例。

保留原C2真实目标场的源控制在途工作；另一份额主攻两端同时共振的真实连接传输，先核完整相对C0候选，再支付实际归一化、同根调谐、全外反应的相对C1，而非另开多模实例。N/X证明成果和其完整待审包保存并作为反检验，不继续占研究份额；这不是宣告证明路线死亡。详细实际角色、复盘和止损见control/focus-20261022/STATE.json、human_report/RESOURCE_FOCUS_ACK_20261022.md、human_report/NEXT_REVIEW_20261022.md。

准确复用C093—C095双壁实逆、同一原plane有限远照射、联合degree／自洽及其真实拓扑缺口；C043/C137源预算、已证唯一性类及既有反例继续约束新普适断言。原审完整历史高可信，未native登记不是无效；只针对新增承重箭头读取原件／必要gate，不整库重证，不宣称151轮全懂。

下一次复盘须判断两结构模块能否用于合法完整零壁、第一条未付独立箭头和继续／改线理由。只有固定秩代数或绝对误差、未同时支付原载荷／完整辐射／所需相对误差，或两模块结束仍无独立整壁闭合输入，即停放具体设计并综合失败，不自动增腔／端口／模态。允许在两份容量内主动转向经反检验的新机制；不因此自行暂停、complete或blocked原Goal。

**11:23香港执行续记：** n35完整目标近似已自然返回，仍未接受且具体球目标精确根已被c9排除；该具体设计已按止损停放。第二份额原生改派stage11n36，直接探固定实心环面目标的完整实壁联合闭合；仅推广近似到环面不算交付。a35两端共振主线保持，总研究2、无新gate。回执和早复盘已更新，04:00UTC集中review不取消。

全量初始公开研究快照已上传，03:24:24UTC固定ARCHIVE_BASELINE_VERIFIED.json由ops确认全部远端路径/blob/大小和完整manifest相符；本次消息另报告23862逻辑文件恢复哈希检查完成。固定commit5104d4928ce2fa094ce8e9cc91b8fa2e84b1634e。main仅读回执，不重复上传／核验，不为状态消息新增角色或gate。最终交接增量由ops补传。此调整本身不新增数学审核或重跑历史。香港11:34最终回执ARCHIVE_FINAL_VERIFIED.json已读：总索引commit c10ee66e12264f8359048dba765c4e8342eb3464，全部归档及最终交接远端核对通过；ops另报告24396逻辑文件恢复哈希通过。二维已完全停止，禁止恢复；本次消息不增模型、gate、研究任务或重复上传，a35/n36及香港12:00复盘继续。以下均为旧阶段沿革，不能覆盖当前授权。

---

# 历史方向与分工：原题反例3C＋唯一性3U（已被上述授权取代）

**香港2026-10-22 10:35资源咨询，非方向变更：** 用户明确以“原题的完整证明或严格反例，接受阶段性没有新定理”为本次决策评估标准。human_report/RESOURCE_DECISION_20261022_1028.md仅作三维建议；不能凭部分定理或模块数量排序原题成功可能性。用户尚未决定缩减或重排，现行3C3U、Goal、模型及单gate不变；此次咨询不触发额外研究、计算或审核。逐字请求与判据已追加INSTRUCTIONS。

用户原话：“三维和二维都分配一半力量开始找原题反例。” **首次实际3C＋3U为2026-10-21 20:38:10UTC／香港2026-10-22 04:38:10；首C证明工人20:35:13UTC／香港04:35:13。** 截至2026-10-22 02:45UTC／香港10:45，六份额仍3C＋3U、U=N2/X1；实际四研究工人在线，U1/U2已自然完成并吸收，未重分配。main＋至多一审核，总模型不超过8。资源咨询不是低配执行命令，本拍不追加新探索。原UNIQUENESS_ONLY及禁止原题物理构造的human-closed已被明确覆盖。固定k/d、系数一p、全部CB条件、全复FF4、模型账户不变。

**02:45自然终态／运行核对：** C1复核拒绝的具体原因是明确双线性约定下复能量漏共轭，不是源定理结论的反例；整包仍未接受。a33/n34均因模型capacity错误退出，02:42只用原生start恢复原任务到a34/n35，无assign、改模型或重复gate。U1几何接口卡已main全文读；U2完整独立重建556d79b8cf99fcd9及023345Z报告已main读，仍AUTHOR_UNVERIFIED。U3和C3继续原任务。当前四live与六份额分配分别记录，不把自然完成计作live；本次资源咨询建议未执行。


**02:51返回更新（分配未改）：** U3/b20完整独立重建98077ee02c8cb415及024443Z报告已main全读，未见本范围承重缺口、未gate；C3/r2b30完整024657Z报告已main全读，只交d24a21d997b0ac61相对C⁰候选，所求相对C¹未得，精确缺同根调谐／真实泄漏归一化／外反应的参数导数，不用移动正则点代替统一逆。C1/a34完整024801Z恢复报告及全部binding已main读，原审核终态wrong、进程消失，原工具response／自动verification_id缺失明确保留，未重送。C1/C3及全部U任务均已自然完成；当前仅C2/n35原任务在途。六份额原侧别保留，此次咨询未执行缩编或改派、未新开后继探索／gate。RESOURCE_DECISION已据这些真实返回修订，建议仍待人类自己决定。


| 份额 | 当前实际角色 | 具体问题及历史去重 | 实际启动／报告门禁 |
|---|---|---|---|
| C1 | stage11a round34，恢复报告已完成／未运行 | 完整有限multiplet修订的唯一wholegate：全部norm/port/complexwall接口及整个承重证明；一次调用 | 02:23:47UTC／香港10:23:47；a32完整021926Z报告/RESULT/NORM/SOURCE已读，assign/cmp/start；C2实际终态释放后接slot |
| C2 | stage11n round35，PID1519081（原任务恢复） | 固定三模腔、按一个实际原p目标设计外场列：多条真实管道独立内外口、完整被动约束/整墙误差；无gate | 02:24:58UTC／香港10:24:58；n33完整022044Z报告及接受全文已读，原生新TASK已cmp；非重复finite下降 |
| C3 | stage11r2b round30，部分范围自然完成／未运行 | 两端同时共振的真实内连接，在同一两条外泄漏乘积尺度上的相对C¹传输；完整补空间/外反馈/实调谐 | 01:57:10UTC／香港09:57:10；r2b29完整报告已读，sub57来源卡全文已读，原生assign/cmp/start，新C任务生效 |
| U1/N | sub55，已自然完成／未运行 | 凸性到一般CB的真实几何闭合接口：星形/细丝/容量极限，区分响应界与完整弱壁识别；不重复U2整证明 | 02:13:27UTC／香港10:13:27；空间延拓来源卡完整已读，原生同份额续启 |
| U2/N | stage11r2n round13，已自然完成／未运行 | 整个凸实际域闭合＋普通C⁰球壳夹逼消费者独立重建，保全部退化极限/weaktrace/实际原源，无gate | 02:13:27UTC；b19完整020132Z报告/S/RESULT/SCOPE已读，r2n最新完成151818Z报告全读，native报告门禁通过、assign/cmp/start，新round确认，非旧N11恢复 |
| U3/X | stage11b round20，独立检查完成／未运行 | C045实际正宽CB临界圈＋单侧局部零壁刚性的完整独立重建；全参数一致原响应/容量/壁导数/degree | 02:26:59UTC／香港10:26:59；b19及r2a11完整报告/S/RESULT/SOURCE已main读，r2a自然完成后逐个assign/cmp/start |

**最新接受710f3a7e2925744b，共62项。** 实际正h、原单位p、完整合法CB体的横截法导零点及在明确能量条件下的一次全墙残差严格下降已整包接受；没有第二完整零墙或原题pair。run20261022T020411Z_ab44dfab2505，02:17:45UTC correct/0critical/0gap，verificationffc1267b8a610493；完整022044Z自然报告释放slot。此前5548完整实际域/原源/背景/反力约化及两个channel反检验继续保留，不给一般响应界。**C1唯一调用已用于run20261022T023052Z_6641978313f5，终态wrong/1critical/0gaps；a34仅恢复绑定和报告，暂无新gate授权。**

C1 n32修订8ff0b1033bc06564及a32完整独立重建b219a03c618ee327仍未接受，原n31wrong/1critical/2gaps不改写。C2有限下降现有真实接受，但若观察体留在c9已覆盖stronganalyticfamily，distinctstrictnested精确根仍不可能。新C2是main提出的target-adapted receiving columns首probe：维数仍三，允许针对一个实际目标改变几何列像，必须支付独立内外口/曲管/全补/同根/Gram及整体被动修正；当前没有新定理，不用秩三偷换全空间逆。C3两端共振相对传输保持独立，不提前称任意Sym₃或secondwall已得。

X/r2a11新增完整作者ed94f40646303ef3：真实轴对称正宽CB连接、完整原响应参数一致H1/法导C²、旧degree与ratio余量、实际流体侧局部无第二零壁。尚未接受，b20整包独立重建；不把这一单体物理countertest记作C原题反例。

N独立源预算仍以C043/C137正面机制为重点；强解析球/prolate/oblate原接受范围保留，一般CB及普通光滑推广不冒称闭合。X新任务只反检验“CB禁止临界圈”的捷径，并保留C045严格局部零集刚性，不替代真正双壁源选择，也不计入C成果。所有旧parked路线和返回条件留存。

历史信用：C093—C095局部双实壁section、同一plane有限远照射、联合degree；C069完整Cauchy输运；C081 B4完整原plane刚性；C127/C128实际非线性响应/有限下降均保留原范围。完整有原审历史高可信，未登记不等于不成立，只定向核新增承重输入。

阅读账本当前 **98／52／55／53**：指定模块/摘要、助手工人指定原P、实际原审指定范围、仍未知编号。main原承重P仅1指定模块，整C全部理解确认0。新增sub58对C045 phase034指定S17/P626及真实原审/绑定阅读；未重放证书、不转授main。C033别名归C030的纠正和C121作者原件范围继续保留。

02:45:31控制已完成，完整记录control/launch-20261021/CONTROL_BEAT_0245.md；下一control03:15:31UTC、macro06:15:31UTC，原10:15:31锚不重置。Goal持续active，不新建Goal，不操作二维/C158。以下旧时点记录为沿革，不能覆盖当前执行。


02:15宏审最新：b19完整候选a49597edbc8a3010已自然交付，拟对每个固定球、原k/d，普通C⁰ filled-core夹逼内的任意合法known D排除所有不同凸竞争体，无曲率/内球/间隙/复宽附加界。完整证明声称支付convex Mosco全退化、真实全逆及弱墙消费者；这是AUTHOR_UNVERIFIED结构子类，非一般CB。U2现在独立重建整个对象。U1原文来源卡只有条件调和→Helmholtz延拓和带辅助迹前件的平面定量Cauchy机制，没有一般core证书，已转不同几何闭合接口调查。



---

# CURRENT — 2026-10-21 已授权的3维连续攻坚

用户本次已明确要求配置并启动；原话逐字登记在INSTRUCTIONS.md及materials/launch-20261021/USER_AUTHORIZATION.md。本项目的数学目标为固定PROBLEM.md。

**当前明确数学优先级（2026-10-21 15:49 UTC）：N严格嵌套优先，重点吃透并推广C043/C137的独立预算机制；X暴露交线保留实际并行承担者。** 用户原话及完整转达已逐字追加INSTRUCTIONS；材料为materials/n-priority-c043-c137-20261021/USER_REQUEST.txt与HANDOFF.txt。此新命令替代此前15:41只作状态比较、不改变分工的结论；一般三维CB目标、6研究/总8模型/单在途审核、原模型账户及human-closed均不变。保护现有在途有价值工作，在自然边界逐个调整。完整有原审历史继续高可信，不以“重点吃透”为由整轮重证。

C043现已由sub55全文读phase031最终S/P180行及实际原审；main全文读机制卡C043_PLANE_DISTANCE_SOURCE_BUDGET。其容量无关实际平面距离下界与小容量统一resolvent上预算、任意竞争者约束/换锚分别复用。C137原S及P137–370/Lemma3–6已读；16:08 sub56补齐P1–136基础及真实packet002原审/修订绑定，见C137_SOURCE_BUDGET_FOUNDATIONS.md；main仅全文读卡，不冒称原件个人阅读；16:33 sub55补齐Lemma7 P371–457、D全文及真实原审，P458–647仍未读。不重复已有全核两误差等式或将待证距离定义为预算。新增任务必须写清已解、新缺口、独立输入、CB/原p用途、兄弟边界及R019反检验。实际执行回执见N_PRIORITY_C043_C137_ACK_20261021.md，完成回执后持续研究。

17:08接续状态（非新指令）：C043 phase032完整S/P190行及原审已由sub57补读；原mass/mask/双源/非零组件消费者应继续归历史。C139完整B_all/P1/P2原审由sub56恢复，参考球全频任意竞争体原定理不得退回C138内含中心范围。新capacity全源转移为本项目5b96de983e82c56b；新任务只追实际未付接口，6研究配置见ROUTES。

17:32实际读取更新（非新指令）：sub57已补C137固定packet002 P458–647，结合已有1–457，整份固定P的集体读取已齐；主要尾段与原S逐字相同，没有新增未知内体预算。仍不等于C137其它packet/分支全部理解；main仅全文机制卡。准确正面输入是完整参考全核测试、近该单体的完整原p外逆、在双壁受控类中组合成严格源预算；已知外体近参考不能自动代付未知内体的响应。两新N完整候选独立阅读无缺口但未接受，a16实际合成弱参考容量消费者；X独立整包gate由n16承担，具体实时角色见ROUTES。

17:54执行更新（非新用户指令）：N优先落实为b8的C142弱参考接口与n18的完整a16消费者gate，辅以非解析墙片来源/独立阅读/组合审计；X由sub55持续调查已接受ab6之后的单侧观察输入。C137固定P集体读齐不等于一般内体预算已得；两份未知内体架构没有新独立桥。全部实际角色及历史去重见ROUTES顶部；六研究、单审核不变。

18:23宏审计执行更新（非新用户指令）：N弱参考788781237016f43a已接受；C043/C137优先继续为n19单known-side响应/形变拓扑首probe，a18完整C142/NA-patch应用已交，准备自然边界复用继承9777的NA-point更强出口。9777整外壁解析性是旧接受，不报新发现。X b10完整单侧观察已交，b11唯一wholegate准备＋sub57独立读真实并行。sub56读N新连接、sub58核capacity/shape准确范围，三工人三助手六研究。C054真实q物理rank在已加分离小球参考上有效，但不支付原CB实际墙速度；不重开构造或同义rank任务。全解析壁/一般参考源限制未付。下一control18:45:31、macro22:15:31不改原锚。

## 当前入口与连续性

1. 先读materials/launch-20261021/START_HERE.md及materials/rethlas-history-20261021/START_HERE.md。恢复承重数学而非旧排队/时钟。接续本项目原固定PROBLEM、43份原生事实及最新完整检查点；保留原字节与精确范围。优先恢复一般N/X的完整定义、原物理入口和首未证箭头，再比较C135—C158增量。SC或四次体位似结果不替代一般CB。
2. 本次是本项目的连续研究授权，没有新设固定研究截止时刻或固定修复次数。旧GUIDANCE已完整保存在HISTORY_BEFORE_20261021.md；旧LIVE_STAGE/stages/OPERATOR中的阶段期限、actor数、旧Goal操作、上传/watchdog指令及旧“停止/只准备”均只是历史，不支配当前启动。
3. 按原生main合同维护本会话的持续Goal、即时恢复控制、30分钟控制与4小时策略审计；不把审计间隔当停止门槛。真实额度/后端故障须保存断点并如实报告，不切换账户、付费API或重置旧记录。

## 历史使用与适用范围

4. 完整且有原审查的历史成果是高可信研究基线。逐项记录精确陈述、维数、几何/数据/频率、前件、原证明、已知勘误和真实审查范围。明确区分“未在本项目登记”与“数学不成立”；不因缺少本项目fact_id整库降级，不默认整库重证。已固定174个分支；默认main不是全部历史。
5. 新证明实际调用的承重前提若需成为本项目事实，只就该调用做必要的原生gate；新下游证明的正确性仍由本项目verifier把关。未作新承重调用的历史机制/反例可据原范围用于研究综合与候选引理反检验，不以重复登记作为阅读或借鉴门槛。三维原项目未变的既有事实按其准确范围复用，无须形式性重复送审；二维不得继承三维fact_id。怀疑旧结论时必须给出精确疑点及影响范围并定向复查。ops未手改任何事实图或全局/工人私有记忆。
6. 旧接续摘要的二维R017仅有限子类排除与限定重建，不是完整N2[2]/N2/X2/原题；该编号不得与新历史保全包by-id/R017.md（C094证明义务账本）混淆。新增作者附录不继承原检查者自己的PASS；浮点下降不是近根认证。C157仅指定盒的条件数值证书；C158仍在别处运行，不能当完成或重复派同一A158工作。
7. 二维新旧远场归一化有固定非零因子，所有范数/能量/Green常数先核对；三维保留FF4。泛型、小尺寸、局部、特殊对称/位似族、有限频带/模态均按实际范围报告，不升级为一般唯一性。

## 研究方向（采用用户已批准方案的运维摘要，非伪造用户原话）

8. 以原维数下一般唯一性证明为主线，允许反检验候选引理并诚实保留错误/开放桥梁。既有human-closed物理反例构造不因工人空闲重开；旧二维TERMINAL_DUAL_TRACK不自动成为本次目标。不能预先认定主命题必真。
9. main持续做全局数学综合。每条路线有原物理入口、完整承重命题、历史失败机制和通向最终结论的出口；主代理决定具体数学分工。新颖性看是否消去实际缺口，不看文件/事实数量。
10. **2026-10-21 12:02 UTC新授权已替代先前两名研究角色/四个模型角色及“不扩并行”条款。** 本项目研究角色目标且同时最多6名，建议3证明工人＋3原生pharos sub助手，main按独立数学缺口调整组合；连main及最多1个在途verifier，总模型角色同时最多8名。立即实际扩容，不等待下次心跳。保留在途有价值工作/验证；每个新增任务说明准确历史来源、已解决部分、实际新缺口和兄弟边界，单个完整assign/start，禁止整批恢复旧任务、过期deadline或旧roundcap。已有研究角色计入6名。数字来自用户明确接受的ops实施预算，不冒充原话中的数字。完整依据：materials/parallel-expansion-20261021/USER_REQUEST.md、POLICY.json、START_HERE.md。
11. 保持现有gpt-6-astra与桌面当前账户，main为原生ultra，工人按其原角色，验证器沿用现有配置。所有数学计算走pharos compute及共享资源上限。除Pharos原生持续Goal与服务维护外，不创建外部automation/定时任务。
12. 启动后先写LAUNCH_ACK_20261021.md，列明实际本项目Goal、当前读取范围、两条首批具体调查、进程/服务、历史适用范围审计计划。此文档只作运行回执，不是数学结果；随后持续研究，不因完成该回执结束。每次实质报告列出新增精确数学、证据、首未证箭头和下游作用。

## Papers the expert named

指定历史仓库与本项目已固定材料。2026-10-21补充明确指定materials/history-preservation-20261021/README.zh-CN.md、USER_CONTEXT.md，以及其C093—C095完整原件/审查链；本包by-id/R014、R016—R020为准确入口，R019为完整最小修订证明，counterexample-evidence/为原送审与审查绑定。原论文/定理必须按原生prior-work读取和引用；以上是历史稿件，不冒称新发表或新验证。

## 2026-10-21 历史机制接续补充（当前有效）

用户全文逐字保存在INSTRUCTIONS.md的11:18 UTC条目；本节是main执行摘要。用户特别强调Rethlas成果的重要性、高可信度，以及有限分离障碍反例来自历史启发。49项原输入和12份额外原证据的路径/字节保全是来源核对，不是本次重证。

- 优先恢复C093—C095在三维的准确原范围及正面机制：一般局部解析输入的完整双壁逆；有限共同远环面在同一原单位平面波下实现局部照射；联合紧尾/度数闭合原响应自洽根。分别记录对当前N/X的实际使用、启发或具体未满足接口，不能只以“不直接证明CB”结束。
- 既有有限分离材料反例是任何新普适源不可能/核秩/自洽不可能断言的反检验基准。须指出材料与完整边界连通性在哪一步发挥作用，并保留全部共同远材料的真实源；只截取中央壳不能否定历史结果。阅读与逻辑反检验不重开human-closed的物理反例构造。
- 本补充沿用当前Goal与唯一在途验证；其中原“两项研究角色、不扩并行”已由12:02 UTC新明确扩容授权替代为第10条的6名研究角色/总8模型角色。保留在途工作与验证，历史完整原稿/审查机制接续持续进行，不增加外部发布权限。
- 具体接续写入HISTORY_REUSE_ACK_20261021.md、当前ROUTES、全局记忆与下一份策略检查点；源阅读卡区分原fresh、修订审查、本项目事实及探索判断。

## Do not cite / superseded

- 不将旧默认main的早期INITIALIZING当作后续历史总状态。
- 不以相邻命题PASS、作者状态或目标JSON当完成证明；不把旧时间/额度/上传规则作为本次指令。
- 原human-closed数学路线的准确禁令保留，原历史证据与失败不删除。
- 不push、发布、评论、联系其他任务/专家、修改旧Rethlas Goal/控制器或接管当前C158。外部检索只使用公共数学查询，不上传私有稿件。

## 当前 main 已接收启动指令

2026-10-21 主会话明确收到“Read AGENTS.md and begin.”，已记录于 INSTRUCTIONS.md。沿用以上本次连续研究授权；实际启动回执为 LAUNCH_ACK_20261021.md。回执完成不结束持续 Goal。

## 扩容执行门禁核对（2026-10-21 12:15 UTC）

新任务必须native assign成功并回读TASK相同后才start；旧任务误恢复不计新分工。报告门禁拒绝时不绕过、不改私有记忆/事实图；可选另一名已有完整报告的工人，经阅读、成功assign后逐个start。4小时进程硬超时是基础设施保护，不是必须耗尽的研究时长。若确需补旧报告，只收束既有公开成果，不能冒充新数学攻坚。此次main立即停止误恢复的stage11r2a/r2n；改用已读最新报告且成功assign的stage11a/stage11n，三原生助手已并行启动。详PARALLEL_EXPANSION_ACK_20261021.md。

## C001—C151阅读覆盖询问（2026-10-21 14:34 UTC）

这次用户原话是状态询问，不新增数学目标。运维已完成watch持续思考累计计时；main在C001_C151_READ_COVERAGE.md逐C核对实际阅读，分别列main/助手、结论摘要/承重证明/原审查/当前使用/待补读。refs、路径、提及、43个旧事实及后继模块均不等于151轮全部理解；未确认项保留未知。使用现有角色自然补账本，保持现有研究和验证；不额外开角色，不默认整库重读/重证，不把未读或未登记变为历史结果无效。

### 14:54覆盖回执（读取状态，不是新指令）

C001_C151_READ_COVERAGE.md及配套JSON已由main复核发布，每C一行。现有记录确认29个编号中至少一个模块有阅读证据，其中21个有助手原承重证明全文/指定段阅读，19个有原review/实际response全文或指定段；122个仍未确认具体模块阅读。不是29轮全部理解，也不是122轮全未读或无效。main本人摘要/卡阅读与原S/P/review分开，C095仅指定K/ModuleII证明段。C084-R3原件/原fresh已补，C096最终T/P/G/F原稿/两原审已补，C097只指定模块；C020/C029正在定向读取，尚不预计。后续凭实际证据更新，不整库重证。

### 15:34—15:36状态记录（非新数学指令）

阅读账本已由main复核更新为36个ID至少一模块、26个助手原证明、24个原审正文、115个未确认；C043/C066目前仅main原RESULT摘要，不能算原证明。旧main C087不同版本的公开阅读回执另列，不冒称本会话本人读原稿。上述均非整轮理解数，完整有原审历史保持高可信。

用户追问“两大情形是否穷尽”已逐字记INSTRUCTIONS；main回读e069完整statement后公开确认：在原三维CB、同原单位p、全复远场相等且不同障碍下，严格嵌套N与非空有限暴露有理角闭圈X恰一穷尽；未排除N/X本身，不删hidden，不套二维。这只解释既有接受结果，不新增角色、任务、gate或数学方向。

### N/X瓶颈比较问答（15:41，状态说明）

用户问两路卡点及哪条更有希望，逐字已存INSTRUCTIONS。main依据已有结果判断：N工具与独立预算成功先例更充分，近期“可核验推进”弱优先；直接闭合一般CB无法据现有证据排序。两路都缺独立原p源限制，P/filter和X完整像不代付它。C043原P/review尚在补读，不按未读判否定；C066已恢复全场传递闭环。此回答不改变路线配置或human-closed，不创建新任务/角色/Goal。

### 16:18执行回执（非新用户指令）

N两probe已有完整作者稿，尚未验证；当前n13收束、r2b20承担X新local-stability问题，四原生助手分别capacity文献、adjoint文献、signed稿独立阅读、capacity稿独立阅读，均在六研究预算内。详ROUTES与N_PRIORITY_ACK。阅读账本54个至少一模块、31个原P指定范围、30个真实原审、97个未确认；C137基础及原审已补，不代表全151轮理解。

18:30实际执行补记：a19已assign/cmp/start，另存完整NA-point修订；sub57全文X新proof独立读完成无所见gap但非接受，继续一个known-side几何供给独立X预算的架构问题。sub58完成capacity/shape范围并恢复C137只需一阶的单体weakform输入，n19仍独立完整首probe。sub55现stage151阅读账本的新实际reader证据，根账由main采用。当前3工人3原生助手=6（N3、X2、历史接续1），未用容量0；唯一gate仍b11，固定目标/模型账户/human-closed不变。


### 2026-10-21 18:50:56 UTC 18:45控制执行（非新用户指令）

N优先已落实为a20完整reference/response/C1合成及sub58/sub55/sub56三项独立N研究，X由n20新known-reference几何消费者与sub57依赖审计并行。2工人4原生助手=6，N4/X2，未用容量0；所有新任务真实启动，n20 TASK逐字回读，b11报告收束自然完成。8608529be8cf69c6已接受单场X观察/原范围消费者，当前无在途审核；a20尚为完整作者整合。n19完整证明独立读无所见gap不等于接受。C043/C137正面质量/完整外逆机制、C142准确C0–C4、旧9777 NApoint出口按原范围复用；一般W/解析outer原p限制未解。详ROUTES当前表及实际任务。151账本已采用五行读取证据，54/35/32/97不变，不冒称全151轮理解。


## 18:58自然返回：X删减前提建议与N完整稿独立阅读

sub57完整一链依赖审计由main全文读：P553/677–678/695–697所有全局函数均为第一自身场，完整D的包围球足够，B的统一尺寸/先限域和第二链未用；B原合法性、完整两局部侧/壁及真实E/exposure仍必需。此为ADVICE，不改860声明；n20已有同一准确审计问题，继续完整新consumer，不打断。GM ec89e761289e0a92供共享接续。

a20公开RESULT已声明完整作者定理，main全读新S405行/RESULT/CHANGE/SOURCE_SCOPE240行；未读完整P1430行、不预记接受。原生publication/report仍在收束。sub57已原生启动helper_n_integrated_whole_independent_read，读整个新proof与原C142承重输入，前后hash绑定，不借其他reader的全文信用。当前N5/X1六研究、单审核仍空闲；X由n20真实推进。只在整包/独立读完成后考虑单次wholegate，不分拆b8/n19/a19审核。


## 19:04已执行的新独立输入：解析已知侧固定内环带FC

来源与选择：sub58 N_ANALYTIC_REFERENCE_FRONTIER及sub56独立审计完整返回，main全读。普适W足以经788781零容量差关闭原链，不能称它显然较易；一般解析outer的内体排除就是strictN核心。没有从旧谱P/filter/Q或全源余项得到新上界，因此不再派同义预算任务。新选择仅为原N主线下一个首probe，非原目标收窄或路线关闭。

FC准确前沿：固定k,d,a,c,L>a与0<rho<a/2，预先选有限复角宽sigma、复实环带tube宽tau、epsilon及趋零模量；对所有在closureQ_sigma邻域全纯、实S²上实值且sup小的已知径向图f，实际同原p声软响应应单值全纯延到整个固定T_tau(rho<=|x-c|<=L)，解Helmholtz并以原幅度在supnorm趋于精确球延拓。没有未知B、匹配或未知H_f范数前件。新信息是材料内的齐次空间延拓；物理零延拓在材料内为零、外域H1连续、形状参数解析均不代付。强解析拓扑不冒充所有有限C^m小的解析墙。

历史接口：C137固定完整逆/原load为正问题起点，C139 P1/P2给精确球全内侧对象/共零germ，C142全product延拓的quartic阻碍保留，有限tube没有因此自动失败。FC若真，还须三复变量除实际已知墙因子后的共同超曲面稳定与真实可达片消费者；不把两变量共同曲线定理直接搬到C3。小rho分支可能用C043旧绝对容量唯一性，不预设未知体小、不增新几何实例。

实际分工为a21完整FC proofprobe，sub58窄读相关primaryanalyticspace/Rayleigh方法，sub56只核下游复解析稳定source，三者边界清晰；b12+sub57完成a20唯一完整审核流程，n20继续真实X几何消费者。3工人3原生助手N5/X1=6，未用0。a20完整报告185818Z已main全读；GM8e8883bc96a2a49f、Ssha d5d58b9af83d39de4688599b2d699a967cdbe0f3758b1fa5c2f08ab47c61d0dd、Psha2a4031a29308468139702bd2fc578517eaef4a42a032ae2b39403202edb00db2与main读取版相同。无新acceptedfact；FC为untested。

C054剩余原P105–193及原review78–157由sub55补齐，整个指定模块P193/R157通过其分次实读齐。§8是同拓扑NA壁输入，§7强横截稳定与AppendixF固定外逆保留原范围；不提供仅W的开放性或全壁非零collar。新consumer只需W(A0)，故不必另证明W(D)才能用NA出口；不另开密度/泛型证明轮。main只读完成卡。次control19:15:31/macro22:15:31原锚不变。


19:14执行补记：sub56复解析稳定primarysource完成并main全读；其研究份额已转为stage11r2b23的完整fixed-tube严格内壁消费者首probe。r2b最新完整报告172028Z已读，新TASK原生assign/cmp/start成功并确认round23工作，非旧X轮恢复。与a21独立解析延拓FC分工，均无gate；b12 N整包准备、n21/sub57 X整包准备/独立读、sub58 FC来源继续。4工人2助手N4/X2=6，未用0；单审核顺序及所有原约束不变。详情见ROUTES及新TASK。


19:26执行接续：N完整整合定理已原生接受f0504a2b98a31670（run191001Z，19:18:15 correct）。实际响应/材料差及通常C1已知侧入口与精确C142、旧NApoint出口现可在原范围引用；一般W/解析outer仍开放。N新问题为a21实际固定内部解析延拓FC与r2b23条件完整内壁消费者，均未验证；sub58续原joint-analytic来源。X完整独立读无所见gap，n21于19:24:11实际唯一wholegate，sub57续一般局部入口缺口审计。四工人两助手N4/X2六份额，b12仍收束必要报告，结束即接续；不改原用户指令或模型账户，未重开human-closed路线。原C043/C137高可信机制及C093–C095反检验持续使用。19:15控制已完成，次19:45:31/macro22:15:31不重置。


19:30自然接续：a21/b12两完整原生报告main全读，均已stopped；其份额已分别转sub56完整FC独立读及sub55精确reading-delta归并。当前2工人4助手=6，N3/X2/history1，未用0。a21 GMdb2094ecc18027c5完整FC候选不预记接受；r2b23继续条件内壁消费者，sub58继续原解析文献，X n21唯一在途gate及sub57局部入口审计保持。原控制/宏锚不变。


19:42实际接续：X56c5c4b65c66dea4已原生接受，main全S/verdict/terminal/193107Z报告读；一般X入口未解。N FC完整独立读无所见gap仍advice；r2b23完整consumer GM0e7f63208c32edc0/193308Z报告main读，sub59独立读中。a22已原生assign/cmp/start整合一个stronganalytic near-sphere fullfiber候选，无gate。当前1worker5helpers=N4/X2=6，未用0；sub55进展/一般化、sub58精确旧范围、sub59consumer、sub57 q_D形变rank、sub56 primarytransversality。1930七行ledgermain19:39:58采用，54/35/32/97/main原P1/整C0不变，任一reader原P并集36为独立补充口径。所有历史正面基线与human-closed保持，次控制19:45:31/宏22:15:31不改。


19:45控制完成：两N模块完整独立读均无所见gap仍ADVICE；a22整合继续，sub59已续最终whole读准备，sub58旧范围卡完成后续C140实际承重原审恢复；sub55难度审计、sub57/sub56 X形变秩/primary继续，N4/X2六份额无gate。次control20:15:31/macro22:15:31UTC不改。详CONTROL_BEAT_1945及完整新事件checkpoint。


### 19:56实际角色接续与整包边界（非新用户指令）

a22强解析近球full-fiber完整作者GMbc7021a966c5320b及194915Z自然报告已完，main全读S201/RESULT/SOURCE_SCOPE/CHANGE/report。两个原模块完整内联，新globalradialmap/参数次序接f0504；只覆盖每固定球的强复域小扰动，不报一般CB或新颖性。b13完整wholegate准备已nativeassign/cmp/start；当前release=false，必须finalsub59whole卡及main实际放行后才可一次提交。sub59此前亲读FC/consumer完整P，不等于最终整合已读。

X由n22实际新任务推进original-wall conormal rank；sub57完整建议main全读，核实三阶奇性、严格正辐射虚部与有限jet奇偶是新具体待证接口。sub56真实域横截性两primary卡main全读后继续精确DtNkernel来源；不能把实标量/谱多重旧定理当本题rank2。sub55独立N架构审计main全读后以同份额stage新实际历史reader增量；sub58定向C140实际原审继续。当前b13/55/58/59=N4，n22/56=X2=6研究，未用容量0，无在途gate；固定Goal/PROBLEM/模型账户、单审核、人类关闭路线均不变。19:45控制已完，checkpoint1947存在；下一control20:15:31UTC/macro22:15:31UTC保持原锚。


### 20:27实际执行更新（沿用N优先，非新指令）

c9b870abbc056ca4整包已原生接受：每固定球的预选强解析邻域对任意合法CB竞争体唯一。C043/C137/C139旧正面机制、C029特定C3邻域、C140/C142旧非球及条件范围保留。新a23全m加权实际延拓、r2b24焦线小容量核心完整消费者均已nativeassign/cmp/start；不是恢复旧数学报告。sub55具体逆估计反检验完成main全卡读，sub56一般原壁流体零点控制screen真实续启动；N四份。X b14原壁rank+有限参数generic消费者完整author任务真实新启动，sub57独立接口审计续启动；X两份。全部六研究、无在途gate，b13实际accepted201729Z自然报告已main全文读，当前三工人皆author-only。无空置份额，完成任务后按自然边界续有用问题；完整当前表见ROUTES顶部。

主账54指定模块/36helper原proof/33原审正文/97unknown，main原proof1、整C0；不等于151全懂。最新用户问答“新结果相比历史新增什么/一般化卡哪里”仅讨论，报告human_report/STRONG_ANALYTIC_INCREMENT_AND_GENERAL_GAPS_20261022.md，不变更优先级、Goal或原human-closed。下一control20:45:31UTC，macro22:15:31UTC。


20:29自然补位：sub55的CP1–CP5完整卡已main全文读、GM1f8db21b9ae81d7c交共享，旧进程自然结束。同一份额实际原生续启动helper_n_positive_capacity_core_screen.md，核C043phase032的正容量零体积极限能否消费任意未知B缩进核心；不重复两个prolate证明、不默认单调/包含K/唯一极限。当前仍N4/X2=6，无在途gate。后端check-codex实际回答ok；近期日志有既往API错误，但工人/助手持续活动，未把它当数学难度或宣称当前断网。


## 20:35实际首个C工人启动

sub56旧U任务自然完成，main全文读N_ORIGINAL_WALL_FLUID_ZERO_RANK_SCREEN：没有新全域rank，平移/观测点/单角Green零/乘积方程均未付缺口，不重复派同义轮。其PID896250已结束，释放一份额。main再次全文读stage11n22报告200730Z，逐个nativeassign新C_CONNECTED_PAIRED_DONOR_CONSTRUCTION_PROBE.md、cmp当前TASK、start成功；不是旧X任务恢复。当前C1=stage11n新round23待状态确认；3U=a23/r2b24/b14保持；sub55/57旧U卡尚在途、各预留C2/C3，合计仍6，实际3C+3U尚未达成。

C-N首构造路线为全部供体都有不同成对零壁的有限耦合网络＋完整连通解析壁完成，目标原单位p、两个完整CB、exact全FF4。新缺口为全网络实际照射/响应和连接修正，不是重证R019局部section/CFIE或把共壁粘管当完成。C-X独立候选为single-filled-block中的交叉零壁seed及完整物理实现，尚待helper自然交接screen；不以C084交换已有块代替第一对的构造。两方案GM4ee75bad94d85beb/16d7cbaeca007b27，当前授权GMab7fc167fc6c9ff1。

当下新的C计划皆untested，不是数学成果。旧源预算/原壁rank/prolate证明继续保留准确结果；新授权并不撤销任何接受数学，只撤销与原题反例构造冲突的方向禁令。下一控制20:45:31，macro22:15:31UTC仍原锚。当前无在途审核。

Recorded 2026-10-21T20:36:04.494495+00:00

21:48已读完成回执的覆盖账本更新：60个编号的指定模块、41助手proof范围、39实际原审范围、91未知；main原proof1、整C0。未读不否定历史；当前任务不预记。

exec
/bin/bash -lc "rg -n '"'^#|710f3a7e2925744b|edce6d1507222d53|arxiv|arXiv|References|Assume|Suppose|reduc|standard|well.known'"' ../fact_graph/facts/710f3a7e2925744b.md ../fact_graph/facts/edce6d1507222d53.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
../fact_graph/facts/710f3a7e2925744b.md:2:fact_id: 710f3a7e2925744b
../fact_graph/facts/710f3a7e2925744b.md:5:predecessors: [2c98210dc59fde04, edce6d1507222d53, c9b870abbc056ca4]
../fact_graph/facts/710f3a7e2925744b.md:7:external_refs: [{"key": "Gab21-local-factor", "authors": ["Ravil Gabdurakhmanov"], "title": "On the Dirichlet-to-Neumann operator for the Connection Laplacian", "arxiv": "2112.13466v1", "year": 2021, "cited_for": "Propositions 3.2 and 3.4, Corollary 3.5, recursion (3.6)–(3.10); local factorization only, with explicit scalar, zero-order-potential and inward-fluid-normal adaptation in P §5", "source_url": "https://arxiv.org/abs/2112.13466v1", "theorem_id": "Corollary 3.5"}]
../fact_graph/facts/710f3a7e2925744b.md:10:## statement
../fact_graph/facts/710f3a7e2925744b.md:11:# Physical conormal transverse zeros and one complete residual descent
../fact_graph/facts/710f3a7e2925744b.md:20:## Definitions
../fact_graph/facts/710f3a7e2925744b.md:119:## A. Exact physical consumer
../fact_graph/facts/710f3a7e2925744b.md:121:Suppose M>0, EΣ(T)≠0, and g has a real-rank-two zero x* in P.
../fact_graph/facts/710f3a7e2925744b.md:135:## B. A specified one-port realization of A's source hypothesis
../fact_graph/facts/710f3a7e2925744b.md:222:## C. An independently paid non-spherical observation family
../fact_graph/facts/710f3a7e2925744b.md:234:## D. Endpoint scope, including accepted reference uniqueness
../fact_graph/facts/710f3a7e2925744b.md:275:## E. Combined physical conclusion
../fact_graph/facts/710f3a7e2925744b.md:296:## proof
../fact_graph/facts/710f3a7e2925744b.md:297:# Complete physical source and descent proof
../fact_graph/facts/710f3a7e2925744b.md:308:2c98210dc59fde04 part 1, edce6d1507222d53 part 1, and
../fact_graph/facts/710f3a7e2925744b.md:311:## 1. Fixed outgoing problems, notation, and the scalar cavity complement
../fact_graph/facts/710f3a7e2925744b.md:412:## 2. Exact Schur tuning and the same original load
../fact_graph/facts/710f3a7e2925744b.md:475:## 3. Relative transmission, all modes, and tuning stability
../fact_graph/facts/710f3a7e2925744b.md:622:## 4. Complete physical coefficients and actual wall convergence
../fact_graph/facts/710f3a7e2925744b.md:651:fact_id edce6d1507222d53, part 1.
../fact_graph/facts/710f3a7e2925744b.md:682:## 5. The local kernel, source regularity, and two scaled zeros
../fact_graph/facts/710f3a7e2925744b.md:686:Connection Laplacian, arXiv:2112.13466v1 (2021), Propositions 3.2, 3.4,
../fact_graph/facts/710f3a7e2925744b.md:811:min(ε/32,1/(8k)), reduced if necessary, and is disjoint from the
../fact_graph/facts/710f3a7e2925744b.md:815:## 6. Exact variations and the moving adjoint source
../fact_graph/facts/710f3a7e2925744b.md:881:## 7. The real Hessian symbol and division through the actual zero
../fact_graph/facts/710f3a7e2925744b.md:883:Assume the two stationarity equations from (6.4). At a transverse zero use
../fact_graph/facts/710f3a7e2925744b.md:955:## 8. Connected fluid, the entire observation jump, and the contradiction
../fact_graph/facts/710f3a7e2925744b.md:986:The full FF4 flux identity of accepted edce6d1507222d53 part 1 gives
../fact_graph/facts/710f3a7e2925744b.md:997:## 9. A finite legal step and the non-spherical energy margin
../fact_graph/facts/710f3a7e2925744b.md:1063:## 10. Endpoint audit and exact local diagnostic
../fact_graph/facts/710f3a7e2925744b.md:1137:## intuition
../fact_graph/facts/edce6d1507222d53.md:2:fact_id: edce6d1507222d53
../fact_graph/facts/edce6d1507222d53.md:7:external_refs: [{"key": "CWGLS2012", "authors": ["Simon N. Chandler-Wilde", "Ivan G. Graham", "Stephen Langdon", "Euan A. Spence"], "title": "Numerical-asymptotic boundary integral methods in high-frequency acoustic scattering", "year": 2012, "doi": "10.1017/S0962492912000037", "cited_for": "Theorem 2.10 (p.106) with existence proof Theorem 2.27 and Corollary 2.28(i) (pp.126–127); Lemmas 2.5–2.6 (p.105), and Green Theorems 2.20–2.21 (pp.116–117). Complete connected own-exterior, smooth-wall specializations. Rellich zero-far-field step is additionally proved directly.", "grounding": "Native search_arxiv_theorems query returned elastic analogues, which were not used. Exact pre-existing repository source read at the cited locations; DOI is the source identifier, no arXiv identifier asserted.", "url": "https://researchportal.bath.ac.uk/files/9253575/acta_numerica_final.pdf"}, {"key": "Hunter2014", "authors": ["John K. Hunter"], "title": "Notes on Partial Differential Equations", "year": 2014, "cited_for": "Theorems 4.30–4.31 and boundary-flattening/tangential-difference-quotient proof, printed pp.114–116, for zero-trace localized smooth-boundary regularity. Real and imaginary parts treated separately; the entire spectrum is retained.", "grounding": "Exact original author PDF reopened and relevant proof read; no arXiv identifier asserted. Interior analyticity is derived directly from local Green representation.", "url": "https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf", "version": "Revision 18 June 2014"}]
../fact_graph/facts/edce6d1507222d53.md:10:## statement
../fact_graph/facts/edce6d1507222d53.md:11:# Physical source rigidity of the complete translation–rotation radiation matrix
../fact_graph/facts/edce6d1507222d53.md:288:kernels, added illumination, or reduction of general crossing geometry
../fact_graph/facts/edce6d1507222d53.md:292:## proof
../fact_graph/facts/edce6d1507222d53.md:293:# Proof
../fact_graph/facts/edce6d1507222d53.md:300:## 0. Analytic inputs and exact applicability
../fact_graph/facts/edce6d1507222d53.md:402:## 1. Complete objects and scope
../fact_graph/facts/edce6d1507222d53.md:530:## 2. Complete own-exterior Green pairing and original source representation
../fact_graph/facts/edce6d1507222d53.md:659:## 3. Nonaxial torque, its forward term, and center correction
../fact_graph/facts/edce6d1507222d53.md:776:## 4. The complete mixed boundary form, including its source terms
../fact_graph/facts/edce6d1507222d53.md:1019:## 5. A strict comparison with the original forward loss
../fact_graph/facts/edce6d1507222d53.md:1094:## 6. The physical equality case: no nonaxial scattered rotation character
../fact_graph/facts/edce6d1507222d53.md:1271:## 7. A quantified original-wall mismatch in the exact accepted collar
../fact_graph/facts/edce6d1507222d53.md:1478:## 8. A genuine physical-source bound for the rotational norm
../fact_graph/facts/edce6d1507222d53.md:1541:## 9. Use with the complete remainder and the exact first unpaid inequality
../fact_graph/facts/edce6d1507222d53.md:1700:## 10. Exact details for the local expansion and complete finite load
../fact_graph/facts/edce6d1507222d53.md:1795:## intuition

exec
/bin/bash -lc "sed -n '1,310p' ../fact_graph/facts/710f3a7e2925744b.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: 710f3a7e2925744b
problem_id: cb-uniqueness-20261010t153933z
author: stage11n
predecessors: [2c98210dc59fde04, edce6d1507222d53, c9b870abbc056ca4]
glossary_introduces: {}
external_refs: [{"key": "Gab21-local-factor", "authors": ["Ravil Gabdurakhmanov"], "title": "On the Dirichlet-to-Neumann operator for the Connection Laplacian", "arxiv": "2112.13466v1", "year": 2021, "cited_for": "Propositions 3.2 and 3.4, Corollary 3.5, recursion (3.6)–(3.10); local factorization only, with explicit scalar, zero-order-potential and inward-fluid-normal adaptation in P §5", "source_url": "https://arxiv.org/abs/2112.13466v1", "theorem_id": "Corollary 3.5"}]
---

## statement
# Physical conormal transverse zeros and one complete residual descent

Execution backend: PHAROS. Worker stage11n, 2026-10-22.
One complete gate candidate, independently reconstructed by stage11a from
stage11b round18. The scalar physical construction, complete consumer,
non-spherical observation family and endpoint restriction are one object.
Author status remains unverified until the native verifier accepts.
No unaccepted source manuscript is a predecessor.

## Definitions

Fix k>0 and d in S² and p(x)=exp(ik d·x), with coefficient exactly one.
A legal CB material is a nonempty bounded open subset D of R³ with
path-connected material, connected compact embedded one-sided smooth complete
boundary Γ, and connected own fluid G=R³\closure(D). Put L_k=Δ+k².
Its actual total field U_D=p+s_D solves L_k U_D=0 on G, U_D=0 on Γ, and
s_D is outgoing. The full complex FF4 convention is
s_D(rω)=exp(ikr)F_D(ω)/(4πr)+O(r^(-2)).
The material normal n points into G, and g=∂n U_D on Γ.

Let E be another legal CB material with closure(D) compactly contained in E.
Put Σ=∂E, let N point out of E, and set Ω=E\closure(D),
T=U_D|Σ, r=∂N U_D|Σ, M=∫Σ|T|².
Σ is an observation wall for U_D; it is not inserted into that field's
scattering problem. For real smooth normal graphs f on Γ supported in a
fixed open patch P, and σ on the complete Σ, define
K(f,σ)=1/2 ∫Σ |U_(D_f)(x+σ(x)N(x))|² dS_x.
This uses the fixed reference area on Σ.

For a complete legal wall, Λ denotes its full outgoing exterior Dirichlet
to Neumann operator, differentiated from material into its own fluid.
Let v be the outgoing solution on G of
L_k v=-conjugate(T) δΣ, v|Γ=0,
where δΣ is physical surface area as a distribution. Put q=∂n v.
The same-normal jumps are [v]=0 and [∂N v]_(out-in)=-conjugate(T).
Define
EΣ(T)=Re ∫Σ T ΛΣ conjugate(T).


All spatial integrals use Lebesgue volume or induced surface area; angular
integrals on S² use ordinary area of total mass 4π. Fields and Sobolev
spaces are complex unless specified real. The norm on H¹(O) is
[∫O(|u|²+|∇u|²)]^(1/2), and H¹_0(O) is the closure of C∞_c(O).
For integer m≥0, the squared H^m norm is the sum of the squared L²
norms of weak derivatives through order m. H¹_loc up to a smooth wall means H¹ on every bounded
fluid collar including that wall. Actual total fields and homogeneous
outgoing boundary solutions are understood in this class. Surface-source
fields are interpreted distributionally with their stated jumps:
v is locally H¹, while dot v is piecewise H¹ across Σ and may have its
displayed nonzero value jump. Outgoing means
(∂r-ik)s=o(r^(-1)) uniformly in direction at infinity.

For a compact smooth surface S, define H^s(S), s real, by the squared
norm ||u||_(H^s(S))²=Σ_j(1+λ_j(S))^s|u_j|², where λ_j(S) and an area-orthonormal
eigenbasis belong to -Δ_S. The bilinear H^(-1/2),H^(1/2) duality extends
the area integral without conjugation. A conjugated energy test will be
written explicitly. For a normed space V its dual V' consists of
continuous complex-linear functionals, with norm sup_(||v||≤1)|L(v)|.
Every operator norm below is the norm induced by its specified domain
and range. Finite real or complex coefficient vectors have Euclidean
norm; finite-dimensional matrix norms are the corresponding operator
norms. A scalar norm is absolute value. No Frobenius inverse bound is
claimed. For fixed compact wall patches, C^j is the sum of sup norms
of induced covariant derivatives through j; fixed smooth charts give
equivalent norms. C∞_c(P;R) consists of real smooth functions with compact
support in the open patch P. A transverse conormal zero means g(x*)=0
and the real derivative of (Re g,Im g):Γ→R² has rank two at x*.

The homogeneous energy space D^(1,2)(R³) is the completion of
C∞_c(R³) in ||∇u||_2, with its L⁶ representative. A finite complex
measure μ has total variation norm sup Σ_j|μ(E_j)| over finite measurable
partitions; for an L¹ density f this is ∫|f|. Norms denoted L^p use
absolute values and their stated volume or area measures.

Write B_a={x∈R³:|x|<a} and S_a=∂B_a for a>0.
For sufficiently small smooth graphs, D_f and E_σ are the materials
obtained by extending their normal graph maps to compactly supported
ambient diffeomorphisms in fixed disjoint collars. These extensions
agree with x↦x+f(x)n(x) on Γ and x↦x+σ(x)N(x) on Σ.
The resulting materials do not depend on the chosen extension within
this collar isotopy. K'(ρ,η) and K''(ρ,η) denote the first and second
derivatives at t=0 of K(tρ,tη).

For any real ρ∈C∞_c(P) and η∈C∞(Σ), let w be the full homogeneous
outgoing field on G with trace -ρg on Γ and put W=w|Σ. Then
K'(ρ,η)=-∫P ρ Re(gq)+∫Σ η Re(conjugate(T)r).
At joint first stationarity the complete Hessian is
K''(ρ,η)=Q(ρ)+2∫Σ η Bρ+∫Σ cΣ η², where
Q(ρ)=∫Σ|W|²+2Re∫P ρqΛΓ(ρg),
Bρ=Re(conjugate(r)W+conjugate(T)∂N w),
cΣ=|r|²+Re(conjugate(T)∂N²U_D).
All DtN maps act on complete walls, and their natural trace mapping
is H^(1/2)→H^(-1/2).

For the fixed-reference-area objective the adjoint on a deformed
observation wall has physical density conjugate(T_t)/Jsurf_t, where
T_t(x)=U_(D_(tρ))(x+tη(x)N(x)) and Jsurf_t is that graph's area
Jacobian relative to dS_x. Its Eulerian derivative dot v obeys
L_k dot v=-(conjugate(W)+ηconjugate(r))δΣ
                  +div(ηconjugate(T)NδΣ),  dot v|Γ=-ρq,
with [dot v]=ηconjugate(T) and
[∂N dot v]_(out-in)=-conjugate(W)-ηconjugate(r).
Here <δΣ,φ>=∫Σφ and <div(aNδΣ),φ>=-∫Σ a∂Nφ
for compactly supported smooth tests φ. The undeformed and differentiated
fields retain their full material sources; in particular extension
of w by zero into D has source
(∂n w)δΓ+div((w|Γ)nδΓ).

## A. Exact physical consumer

Suppose M>0, EΣ(T)≠0, and g has a real-rank-two zero x* in P.
Then either an allowed real smooth first variation decreases K, or both
first-stationarity equations
Re(gq)=0 on P, Re(conjugate(T)r)=0 on all Σ
hold and a real ρ in C∞_c(P) has the actual material-only Hessian
K''(ρ,0)<0. In either case a fixed direction, followed by every sufficiently
small positive parameter, gives
0<K(f,σ)<K(0,0).
The two complete materials remain legal, strictly nested and distinct.

The conormal zero is an actual original-plane boundary zero, not a freely
chosen source. No sign is assumed for the real part of an arbitrary
surface's outgoing DtN. EΣ(T)≠0 is an independent hypothesis here.

## B. A specified one-port realization of A's source hypothesis

Put R=π/k, L=(π+1)/k. Let V be the actual field for the filled ball B_L,
and let g0=∂r V|S_L. Select y in S_L with
B=g0(y)≠0 and a=d_(S_L) arg g0(y)≠0; existence follows from accepted
fact_id 2c98210dc59fde04, part 1, only at its nonflat-current scope.
Write ξ=y/L. Let P_y be the complete outgoing exterior Poisson kernel
of B_L for physical-area trace δ_y, and let P_y^∞ be its ordinary far
field, so P_y(rω)=exp(ikr)P_y^∞(ω)/r+O(r^(-2)).
Put J=∫S²|P_y^∞|²>0.

Fix a sufficiently small physical length ε>0, before choosing h, and set
aε=-1/(2πε³), zε=B/(aε-ikJ), Wε=V+zεP_y.
All these coefficients use the same original-plane background and port.

Here is the complete finite-h material, with dimensionless h>0.
In z=kx coordinates let
Gin=(|z|²-π²)/(2π), Gout=((π+1)²-|z|²)/(2(π+1)),
Gtube=(|z|²-(z·ξ)²-h²)/(2h)+2(π+1)(1-ζ(z·ξ)).
Choose once a smooth nondecreasing ζ which is zero below π/4 and one above
π/2. Fix an even nonnegative ϱ∈C∞_c((-1,1)) of integral one.
Let mδ be the minimum of three real coordinates convolved with three
copies of δ^(-1)ϱ(·/δ), and put
Dhat_h={m_(h²/100)(Gin,Gout,Gtube)>0}.
Choose once a real smooth χ supported away from zero and in r<R+1/(2k),
equal to one near R. Set Ts(rω)=(r+Rχ(r)s)ω.

The normalized complete closed-cavity kernel is the single ground state
φ(x)=sin(k|x|)/(|x|sqrt(2πR)) on B_R, with its smooth limit at zero,
extended by zero elsewhere. Let q*=φ'(R)<0. On a fixed ball B_Rcut with Rcut>L, set
V_h={u∈H¹(B_Rcut;C):u=0 almost everywhere in k^(-1)Dhat_h},
ℓ(u)=∫B_R φu, and W_h={u∈V_h:ℓ(u)=0}, with their inherited H¹ norms.
The restriction of a bilinear form to W_h is regarded as an operator
W_h→W_h' in these norms.
For the pulled-back full outgoing bilinear form
B_s(u,t)=∫B_Rcut(A_s∇u·∇t-k²J_sut)-〈Λ_(S_Rcut)u,t〉,
J_s=det DTs and A_s=J_s DTs^(-1)DTs^(-T),
let w_s∈φ+W_h satisfy B_s(w_s,t)=0 for all t∈W_h, and put
Z_h(s)=B_s(w_s,w_s). The whole complement is used. Boundary terms in
B_s include the full S_Rcut traces of both arguments.
For real s the physical lift is w_s^phys=w_s∘Ts^(-1), with its complete
outgoing extension beyond S_Rcut. Small complex s are used only in the
holomorphic coefficient family J_s,A_s and its fixed-space inverse;
no complex physical obstacle is asserted.

For the unit disk Dunit, let (λ_j,ψ_j) be all Dirichlet eigenpairs with
ψ_1>0 and ||ψ_1||_2=1; μ=sqrt(λ_1). Here Dunit={z'∈R²:|z'|<1}; all eigenfunctions ψ_j are real and
orthonormal in its physical two-dimensional Lebesgue area, and
0<λ_1<λ_2≤λ_3≤... are counted with multiplicities.
The trace space X=H^(1/2)_(00)(Dunit) is used in this explicit energy
realization: complete C∞_c(Dunit) in the norm
||f||_X²=Σ_j sqrt(λ_j)|∫Dunit fψ_j|²
                +∫R² |ζ| |Fourier(E0 f)(ζ)|² dζ.
E0 is zero extension to R², and the Fourier transform has unitary
normalization (2π)^(-1)∫R² exp(-iζ·z')f(z')dz'.
Let D0 and Λhalf be the continuous maps X→X' obtained by the complex
bilinear extension of, respectively, the two real quadratic energy
forms in this norm. Thus D0=sqrt(-Δ_Dunit) in the full eigenbasis,
and Λhalf is the positive half-space DtN of the zero-extended trace.
An inverse of D0+Λhalf is always the full energy inverse X'→X;
1 and ψ_1 on its right side mean the functionals
f↦∫Dunit f and f↦∫Dunit ψ_1 f. All brackets in the cell formulas are
these bilinear pairings, agreeing with ordinary integrals for functions.
Set
f_in=(D0+Λhalf)^(-1)1, A_in=〈f_in,ψ_1〉>0,
f_out=(D0+Λhalf)^(-1)(2μψ_1), m=-2μ A_in² q*/k³>0,
t_h=h³exp(-μ/h), Aε=m²aε.
For each fixed ε and all sufficiently small h>0 there is a unique small
real s_h=O(h³) satisfying the exact equation Re Z_h(s_h)=t_h²Aε.
Define D_(h,ε)=T_(s_h)(k^(-1)Dhat_h).

This is a legal material with connected genus-zero boundary and connected
own fluid through a positive channel. Its actual field is for the same p.
For every compact K in S_L\{y} and each fixed integer j≥0,
∂n U_(D_(h,ε)) → ∂r Wε in C^j(K), as h→0 with ε fixed.

Here exp_y denotes the Riemannian exponential map of S_L and a^sharp
is the metric-dual tangent vector to the covector a.
Choose an oriented orthonormal tangent frame (e1,e2) at y with
e1=a^sharp/|a|. The limiting conormal has two distinct transverse zeros
x_(ε,±)=exp_y(ε(±e2+o(1))) as ε→0. Its real Jacobian determinants in
these coordinates are |B|² ε^(-1)(∓3|a|+o(1)).
For the already fixed small ε, the actual finite-h conormal has a transverse
zero near each of these for all sufficiently small positive h. Their
patches can be chosen at distance >ε/4 from the whole mouth and rounding.
This asserts at least these two zeros, not a classification of all zeros.

## C. An independently paid non-spherical observation family

Fix one finite-h body from B. Choose a sphere S_ℛ sufficiently large that
|s_D|≤1/2 there. Set T0=U_D|S_ℛ and M0=∫S_ℛ|T0|²>0.
For all sufficiently small nonzero real δ, the full radial surfaces
Σδ={(ℛ+δ[(d·ω)²-1/3])ω:ω∈S²},
with bounded materials Eδ={rω:ω∈S², 0≤r<ℛ+δ[(d·ω)²-1/3]},
enclose D strictly, are legal non-spherical walls, and satisfy
E_(Σδ)(U_D|Σδ)<-M0/(2ℛ).
Thus A applies to this complete family. A remains valid for any other
legal enclosing Σ under its explicitly retained energy hypothesis.

## D. Endpoint scope, including accepted reference uniqueness

A gives one finite decrease with positive residual. It gives no lower
bound on the amount of decrease, no uniform inverse or Taylor remainder,
no summable geometric cost, and no convergent root construction.

Accepted fact_id c9b870abbc056ca4 states that for each fixed k>0,
d∈S², radius a0>0 and center c0∈R³ there are σ*>0 and η*>0
such that the material
{c0+rω:ω∈S², 0≤r<a0+F(ω)}
has singleton full same-p CB fiber among all legal competitors whenever
F is real on S², holomorphic on an open neighborhood in
Q={ω∈C³:ω·ω=1} of the closure of
Q_(σ*)={ω∈Q:|Im ω|<σ*},
and sup_(closure Q_(σ*))|F|<η*. The complex dot product here is bilinear;
vector absolute values use the Hermitian norm. Singleton fiber means
that equality of all complex FF4 values for the fixed coefficient-one
p forces equality of the two materials. We use a0=ℛ,c0=0.
This is a strong analytic norm, not the C∞ shape topology.

The polynomial Fδ(ω)=δ[(d·ω)²-1/3] is entire on that complex quadric and
satisfies sup|Fδ|≤|δ|(4/3+2σ*²). Hence δ in C can additionally be chosen
to place Eδ in this accepted neighborhood. For a fixed such Eδ there is
no distinct legal D compactly contained in Eδ with U_D|Σδ=0: exterior
uniqueness would imply the same full complex FF4 data and the accepted
fact would force D=Eδ. The competitor need not resemble a sphere.

More generally, a proposed convergent descent with legal limit bodies,
positive limiting separation, continuous convergence of the actual
fields at the limiting wall, residual tending to zero, and observation
limit in that covered strong analytic family is impossible. An arbitrary
smooth observation variation need not remain in the strong analytic
family. No claim is made about endpoints outside the accepted range.

On R² with real coordinates (x,y), the separate local diagnostic
functions g=(x²+y²)exp(ix), b=x, q=i b conjugate(g) have
Re(gq)=0 and db=d arg g away from its zero, but nonconstant b and zero
winding index. It is a smooth-function diagnostic only, with no claimed
Helmholtz or original-plane realization. It explains why nonflatness
cannot replace the real-rank-two source hypothesis.

## E. Combined physical conclusion

For every preassigned k>0 and d∈S², the specified construction, with
ε chosen first and h then chosen sufficiently small and strictly
positive, produces a legal actual material for the same unit plane p
whose material conormal has the two transverse zeros in B. For any
one such fixed body, the complete non-spherical observation walls in C
satisfy the independent energy hypothesis in A and have positive residual.
Consequently a fixed real smooth direction and every sufficiently small
positive step give a strict decrease of that full residual, which remains
positive, while both materials remain legal, strictly nested and distinct.
The full physical construction and the one-step consumer are asserted
together; no freely assigned source is a premise of this conclusion.

There is no assertion of an enclosing zero wall, an equal-FF4 pair,
a uniform iteration estimate or a convergent zero-residual construction.
The selected quadrupole family can satisfy the accepted restriction in D,
where a distinct separated exact root is impossible. General smooth
observation motions can leave that family. Endpoints outside the accepted
scope are neither promised nor excluded by this one finite decrease.

## proof
# Complete physical source and descent proof

Execution backend PHAROS. Worker stage11n, 2026-10-22.
One whole gate candidate. The statement is S.md.
The complete independent reconstruction of stage11a is carried internally
in Sections 1–10 below; its immutable original and the b18 original are
preserved separately. Statement-level norms and definitions are those
explicitly specified in this packet's S.md.
Every new assertion below is internal to this one candidate. The n27/n29
and b17/b18 manuscripts are provenance and objects audited, never accepted
predecessors. The native accepted inputs actually used are
2c98210dc59fde04 part 1, edce6d1507222d53 part 1, and
c9b870abbc056ca4 for the endpoint boundary only.


exec
/bin/bash -lc "sed -n '1,300p' ../fact_graph/facts/edce6d1507222d53.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: edce6d1507222d53
problem_id: cb-uniqueness-20261010t153933z
author: max
predecessors: [8648267cb5989c98]
glossary_introduces: {}
external_refs: [{"key": "CWGLS2012", "authors": ["Simon N. Chandler-Wilde", "Ivan G. Graham", "Stephen Langdon", "Euan A. Spence"], "title": "Numerical-asymptotic boundary integral methods in high-frequency acoustic scattering", "year": 2012, "doi": "10.1017/S0962492912000037", "cited_for": "Theorem 2.10 (p.106) with existence proof Theorem 2.27 and Corollary 2.28(i) (pp.126–127); Lemmas 2.5–2.6 (p.105), and Green Theorems 2.20–2.21 (pp.116–117). Complete connected own-exterior, smooth-wall specializations. Rellich zero-far-field step is additionally proved directly.", "grounding": "Native search_arxiv_theorems query returned elastic analogues, which were not used. Exact pre-existing repository source read at the cited locations; DOI is the source identifier, no arXiv identifier asserted.", "url": "https://researchportal.bath.ac.uk/files/9253575/acta_numerica_final.pdf"}, {"key": "Hunter2014", "authors": ["John K. Hunter"], "title": "Notes on Partial Differential Equations", "year": 2014, "cited_for": "Theorems 4.30–4.31 and boundary-flattening/tangential-difference-quotient proof, printed pp.114–116, for zero-trace localized smooth-boundary regularity. Real and imaginary parts treated separately; the entire spectrum is retained.", "grounding": "Exact original author PDF reopened and relevant proof read; no arXiv identifier asserted. Interior analyticity is derived directly from local Green representation.", "url": "https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf", "version": "Revision 18 June 2014"}]
---

## statement
# Physical source rigidity of the complete translation–rotation radiation matrix

Fix k>0 and d in the unit sphere S^2, and keep the coefficient-one plane
p(x)=exp(ik d·x). Let D be a nonempty bounded open subset of R^3 with
complete compact embedded one-sided C-infinity boundary Gamma=boundary D
and connected own exterior G=R^3\closure(D). The normal nu points out of
D into G. Let U=p+s be the actual sound-soft solution of
(Delta+k^2)U=0 in G, U=0 on all Gamma, with s outgoing:
partial_R s-ik s=o(R^-1) uniformly in direction as R tends to infinity.
Solutions are understood in the locally H^1 sense up to the wall; the
proof supplies smoothness there. Write q=partial_nu U. No connectedness
of D or Gamma is required for the one-obstacle assertions below.

Fix a unit vector a and a real point o. Put X(x)=a cross (x-o),
K=X·grad, Dcal=ik-d·grad, b=a cross d, P=Kp, c=exp(ik d·o),
w(omega)=1-d·omega, K_S=(a cross omega)·grad_S2,
gamma=k/(16 pi^2), and beta=2 gamma. Use the full complex FF4 convention
s(R omega)=exp(ikR)F(omega)/(4pi R)+O(R^-2) and its centered version
s(o+R omega)=exp(ikR)F_o(omega)/(4pi R)+O(R^-2), where
F_o(omega)=exp(ik omega·o)F(omega). All sphere norms use ordinary area.

Define the two outgoing fields, their complete wall traces, normal
traces and centered far fields by
v_D=Dcal U=Dcal s,   f_D=-delta q,             A=ik wF_o,
v_K=KU-Kp=Ks,       f_K=kappa q-P,             H=K_S F_o,
g_D=partial_nu v_D, g_K=partial_nu v_K,
where delta=d·nu, kappa=X·nu, d_T=d-delta nu and X_T=X-kappa nu.
For the surface divergence h_Gamma=div_Gamma nu put
j_d=Im(conjugate(q) d_T·grad_Gamma q),
j_K=Im(conjugate(q) X_T·grad_Gamma q),
W_K=integral_Gamma kappa |q|^2,
Q_e=integral_Gamma (e·nu)|q|^2 for any real constant vector e,
J=integral_Gamma(delta j_K+kappa j_d), M_DK=kW_K-J.
These definitions divide by no wall density. Every integral over Gamma
below is over the complete original wall, including all critical zeros.

Set
E_D=gamma||A||_2^2, E_K=gamma||H||_2^2,
Z=gamma integral_S2 H conjugate(A),
Rmat=[[E_D,Z],[conjugate(Z),E_K]],
Fwd=beta k integral_S2 w|F_o|^2.

The following is one source/current rigidity proposition.

1. Complete source and Green convention.
For any outgoing Helmholtz solution v in G with smooth complete wall
trace f, normal trace g and centered far field F_{v,o},
integral_Gamma f conjugate(q)
  =conjugate(c)F_{v,o}(d)-i beta integral_S2 F_{v,o} conjugate(F_o).
With Phi_k(z)=exp(ik|z|)/(4pi|z|), the actual source equations are
s(x)=-integral_Gamma Phi_k(x-y)q(y)dS_y for x in G,
integral_Gamma Phi_k(x-y)q(y)dS_y=p(x) for x in D,
F_o(omega)=-integral_Gamma exp(-ik omega·(y-o))q(y)dS_y.
If U_tilde equals U in G and zero in D, then
(Delta+k^2)U_tilde=q delta_Gamma distributionally, where delta_Gamma is
surface area as a distribution.

For any two such outgoing fields with traces f_l,g_l and f_m,g_m and
centered far fields F_l,F_m,
integral_Gamma(conjugate(f_l)g_m-f_m conjugate(g_l))
  =i beta integral_S2 F_m conjugate(F_l).

2. Full source, force and current entries.
Writing z_K=conjugate(c)(K_S F_o)(d), one has
integral_Gamma P conjugate(q)=conjugate(z_K),
W_K=2 Re z_K-i beta integral_S2 (K_S F_o)conjugate(F_o).
If F_{o,m} is the angular Fourier component of F_o for rotations about
a, so K_S F_{o,m}=im F_{o,m}, this also reads
W_K=2 Re z_K+beta sum_{m in Z} m||F_{o,m}||_2^2.
The sum includes every positive, negative and zero channel.
In original-origin variables,
z_K=(K_S F)(d)-ik(a cross o)·d F(d),
exp(-ik omega·o)K_S F_o=K_S F-ik(a cross o)·omega F.
Moreover
Q_vector:=integral_Gamma nu|q|^2
 =-beta k integral_S2(d-omega)|F|^2,
Im F(d)=gamma||F||_2^2,
W_{K,o}-W_{K,0}=-(a cross o)·Q_vector.
Here W_{K,o} is W_K for the displayed center o and W_{K,0} for center 0.

The complete normal traces are
g_D=ikq-d_T·grad_Gamma q+h_Gamma delta q,
g_K=X_T·grad_Gamma q-h_Gamma kappa q-partial_nu P.
The radiation matrix entries are exactly
E_D=integral_Gamma delta(j_d-k|q|^2),
E_K=integral_Gamma kappa j_K-Im integral_Gamma(K^2p)conjugate(q),
Z=M_DK/2+iQ_b/4.
Equivalently
E_K=integral_Gamma kappa j_K-Im[conjugate(c)(K_S^2F_o)(d)].
For z=x-o the retained sources and their next commutator are
Kp=-ik(b·z)p,
K^2p=[ik{a(a·d)-d}·z-k^2(b·z)^2]p,
Dcal Kp=0,  Dcal K^2p=ik|b|^2p.
In particular cancellation of Kp in the mixed Green form does not delete
the K^2p term or imply cancellation of later rotational derivatives.

3. Strict forward loss and the physical equality classification.
Fwd>0, Q_d=-Fwd, E_D>0, and
E_D=k theta_D Fwd,
theta_D=(integral w^2|F_o|^2)/(2 integral w|F_o|^2) in (0,1).
In particular
Fwd-E_D/k
 =gamma k integral_S2[1-(d·omega)^2]|F_o|^2
 =-(1/k) integral_Gamma delta j_d>0.
The exact matrix inequality is
M_DK^2+Q_b^2/4 <= 4E_DE_K=4 theta_D k Fwd E_K.

Equality holds if and only if d is parallel to a and D is invariant
under every rotation about the line o+R a. In that exceptional case
H=0, E_K=Z=0 and E_D>0; in every other case Rmat is positive definite.
Equivalently, any equality H=zeta A with zeta in C forces zeta=0
and the stated exceptional geometry. More generally, if for some real
point o' and real m the actual scattered field satisfies
[a cross (x-o')]·grad s=im s throughout G, then d is parallel to a,
m=0, and D is invariant under rotations about o'+R a. All real signs
of m are included.

4. A full-wall original-source upper bound.
The complete outgoing Dirichlet-to-Neumann map Lambda_G is defined with
normal nu. The actual density, without inverting an interior layer map, is
q=partial_nu p-Lambda_G(p|Gamma).
It satisfies
E_K <= (k^3/(12pi)) (integral_Gamma |a cross(y-o)|^2 dS_y)
                         ||q||_{L^2(Gamma)}^2.
This bound is at fixed geometry and frequency; no smallness relative to
Fwd or a collar pressure is asserted.

5. Precise two-wall application and quantitative original-wall mismatch.
For this part only, take two original obstacles D_j, j=1,2, each as
above, and assume in addition that each material is path connected and
each complete boundary is connected. Let U_j=p+s_j have equal complete
complex FF4 far fields F. Let E be the unbounded component of G_1 intersect
G_2. Then U_1=U_2=:U on E. Only this common component is identified.

Retain all the following hypotheses of fact 8648267cb5989c98.
Fix R_c>0 and the same o and oriented orthonormal frame (e_x,e_y,a),
and put kappa_c=1/R_c, Theta=R/(2pi Z),
e_r(theta)=cos(theta)e_x+sin(theta)e_y,
e_theta(theta)=-sin(theta)e_x+cos(theta)e_y,
Phi(theta,X_c,Y_c)=o+(R_c-X_c)e_r(theta)+Y_c a.
The circle Phi(Theta,0,0) is in Gamma_1 intersect Gamma_2 intersect
boundary E. Let alpha in {pi/3,2pi/3}, eta=cos(3alpha),
zeta_alpha=sin(alpha), v_1=(1,0), v_2=(cos alpha,sin alpha),
and w_i the positive pi/2 rotation of v_i. For real a_1,a_2,
nonzero real epsilon and positive integer r, the exact original sheet
equations in a tube of the entire circle, with actual material sides, are
Gamma_1: (X_c,Y_c)=t v_1+a_1 t^4 w_1,
Gamma_2: (X_c,Y_c)=t v_2+[a_2 t^4+g(theta)t^5]w_2,
g(theta)=epsilon cos(r theta).
There are no additional unspecified wall terms.
Put D_geo=a_2-eta a_1<0, b_geo=-8D_geo/(kappa_c^3 zeta_alpha)>0,
mu(x)=sqrt(1/4+b_geo(x+1)(x+2)) for x>=0.
An existing n in {3,6,9,...} obeys mu(n) in {1,2,...};
there is delta_0^slope>0 such that mu'(x)>=r/3+delta_0^slope
for every x>=n. The actual common one-sided transverse Taylor jet of
(1-kappa_c X_c)^(1/2)U has zero coefficients in every degree below n.

For z_c=X_c+iY_c put mathfrak F(xi)=xi+i a_1 xi^4 and write its local
inverse as xi=rho exp(i phi). Define
lambda=|mathfrak F'(xi)| and H_c=R_c-Re mathfrak F(xi)>0.
The full Euclidean metric is
lambda^2(d rho^2+rho^2 d phi^2)+H_c^2 d theta^2.
The first wall is the real xi axis. For each selected branch of sign
tau in {+1,-1}, let phi=beta_tau(theta,rho) be the continuous unwrapped
polar angle of
xi_2(theta,t)=mathfrak F^{-1}(exp(i alpha)[t+i a_2 t^4+i g(theta)t^5]).
Define f_1(theta,t)=a_1 t^4, f_2(theta,t)=a_2 t^4+g(theta)t^5, and
varphi_i(theta,X_c,Y_c)=w_i·(X_c,Y_c)-f_i(theta,v_i·(X_c,Y_c)).
Let sigma=+1 if the actual own-fluid side of wall 2 is varphi_2<0,
and sigma=-1 if that side is varphi_2>0. The actual fluid sides of BOTH
walls select an adjacent angular interval I(theta,rho) between a
constant first-wall ray and the second-wall branch beta_tau.
For every sufficiently small rho>0 the corresponding full-circle
sector must lie in E, with no other original wall in that collar.
The assertion applies to either sigma, either tau, and each adjacent
sector when it satisfies these actual-side conditions.

Let Omega_s be this sector with 0<rho<s and theta in Theta,
Sigma_s its cap rho=s, and Gamma_i^s its side wall-i portion.
Let n_i=-nu_i be its outward wall normals. Put
N_tau=[(beta_rho/lambda)^2+(1/(lambda rho))^2
                           +(beta_theta/H_c)^2]^(1/2),
S_tau=[1+rho^2 beta_rho^2+lambda^2 rho^2 beta_theta^2/H_c^2]^(1/2),
V=-sigma rho partial_rho, and a_sigma=1 for sigma=+1, 4 for sigma=-1.
Thus dS_2=lambda H_c S_tau d rho d theta,
kappa_2=X·nu_2=sigma tau beta_theta/N_tau.
Define the stress tensor and the accepted collar quantities
T(U)=2Re(grad U tensor grad conjugate(U))-(|grad U|^2-k^2|U|^2)Id,
P_s=integral_Gamma2^s(-V·n_2)|partial_n2 U|^2 dS,
C(s)=integral_Sigma_s[T(U)V+a_sigma Re(conjugate(U)grad U)]·e_rho dS,
T_K(s)=integral_Sigma_s[T(U)X]·e_rho dS,
M=sup_{theta,0<rho<=s_*}|beta_theta|/(rho^2|beta_rho|),
where s_*>0 is decreased as allowed by fact 8648267cb5989c98.
That fact gives finite M, C(s)>=P_s+(1/2)integral_Omega_s|grad U|^2>0
and |T_K(s)|<=MsP_s.

Let n_*>=n be the actual least nonzero transverse order of U furnished
by that fact. It is a positive multiple of 3, and its actual leading
coefficient A_0(theta), not identically zero, is defined by
U(theta,rho,phi)=rho^{n_*}A_0(theta)sin(n_*phi)+O(rho^{n_*+1}).
Put beta_0=alpha+(1-tau)pi/2,
Q(theta)=-sigma tau n_* cos(n_* beta_0) A_0(theta),
delta_{00}(theta)=-sigma[sin(alpha)d·e_r(theta)+cos(alpha)a·d].
Then q_2=rho^{n_*-1}Q+O(rho^{n_*}), dS_2=R_c(1+O(rho))d rho d theta.
Define from the original derivative wall traces on Gamma_2
B_s=inf_{zeta in C} integral_Gamma2^s |f_{K,2}-zeta f_{D,2}|^2 dS.
For all sufficiently small positive s, with threshold depending on this
fixed actual field and geometry, the following bounds hold:
if b=a cross d is nonzero,
B_s >= [pi k^2 R_c^3/2] [(n_*-1)^2/n_*^2] |b|^2 s>0;
if b=0, put C_K(theta)=sigma tau g'(theta)Q(theta), a nonzero function,
and use ||C_K||_2^2=integral_Theta|C_K(theta)|^2d theta; then
B_s >= [25 R_c||C_K||_2^2/
             {2(2n_*+9)(2n_*+4)^2}] s^{2n_*+9}>0.
These are infima over all complex constants, including constants that
depend on s and become unbounded as s decreases. No division by q_j,
Q or delta_{00} is used. In the nonaxial case f_{K,2} cannot equal a
smooth scalar function times q_2 on a neighborhood of the full circle:
q_2=0 there but f_{K,2}=-Kp is nonzero at some circle points.

Under these full collar hypotheses the common Rmat is positive definite,
so the matrix inequality in part 3 is strict. For a hypothetical equal
pair, W_K, E_D, E_K, Z and Q_e computed on either complete own wall have
the common far-field values in parts 1–3.

6. Complete-wall consumer and the remaining conditional estimate.
Still under all hypotheses of part 5, take a sphere S_R centered at o
enclosing both obstacles, with common traces u=U|S_R and t=partial_R U.
Let Lambda_out be its outgoing exterior Dirichlet-to-Neumann map, with
radial normal, and Lambda_out^* its area adjoint; put
b_p=(partial_R-Lambda_out)(p|S_R). Then t=Lambda_out u+b_p and the full
accepted rotational source pairing is
I_K=integral_S_R[conjugate(u)partial_R(KU)-(Ku)conjugate(t)]dS
   =integral_S_R conjugate(u)(Lambda_out-Lambda_out^*)Ku dS
                     -2Re integral_S_R(Ku)conjugate(b_p)dS
   =-W_K.
Put
W_{K,rest}=integral_{Gamma_2\Gamma_2^s}(X·nu_2)|q_2|^2.
Then W_K=T_K(s)+W_{K,rest} and, with J evaluated on Gamma_2,
|k W_{K,rest}-J|
 <= kMsP_s+sqrt(4 theta_D k Fwd E_K-Q_b^2/4).
The radicand is nonnegative. All its current and source terms are the
complete quantities from parts 2 and 4.

Choose any real smooth multiplier pair (V_tilde,a_tilde) agreeing with
(V,a_sigma) in a neighborhood of the closed collar, and with (d,0)
outside a ball. Define on each G_j
J_tilde(U_j)=T(U_j)V_tilde+a_tilde Re(conjugate(U_j)grad U_j)
                      -(1/2)|U_j|^2 grad a_tilde,
B(U_j)=[2 sym(DV_tilde)-(div V_tilde)Id+a_tilde Id]
                    :Re(grad U_j tensor grad conjugate(U_j))
      +[k^2(div V_tilde-a_tilde)-(1/2)Delta a_tilde]|U_j|^2,
L_j(s)=integral_{(G_j intersect B_R(o))\closure(Omega_s)} B(U_j)dx
             +integral_Gamma_j(V_tilde·nu_j)|q_j|^2dS-P_s,
where B_R(o)={x:|x-o|<R} and R is large enough to contain the deformation region and obstacles.
Here sym(DV)=(DV+DV^T)/2 and A:B=sum_{i,l} A_il B_il.
Then B(U_j)=div J_tilde(U_j), L_j is independent of R and of changes
to the intermediate multiplier extension, and
C(s)+L_j(s)=-Fwd, L_1(s)=L_2(s),
L_j(s)+C(s)+E_D/k=(1/k)integral_Gamma_j delta_j j_{d,j}<0.
Consequently an independently proved two-wall estimate
L_j(s)>=-C(s)-E_D/k for even one such j,s would contradict the original
source equations. This lower estimate, equivalently
integral_Gamma_j delta_j j_{d,j}>=0, is not a conclusion here.

Finally, for arbitrary coefficient columns c_1,c_2 in C^2, the radiation
norm of the difference of the two derivative combinations is exactly
gamma||(c_{D,1}-c_{D,2})A+(c_{K,1}-c_{K,2})H||_2^2
 =(c_1,c_2)^* [[Rmat,-Rmat],[-Rmat,Rmat]] (c_1,c_2).
Since Rmat>0 in part 5, the kernel of this joint form is precisely
{c_1=c_2}, a two-dimensional complex subspace. Thus individual strict
positivity retains the actual diagonal matching derivatives. The
positive wall mismatches above are not asserted to provide a numerical
lower bound for E_K-|Z|^2/E_D without an independent comparison estimate.

All fields in every own-exterior integral remain their original U_j.
No equality on bounded common-fluid components, removal of resonant
kernels, added illumination, or reduction of general crossing geometry
to this collar is made. This proposition does not exclude an original
matching pair and does not establish general N/X/CB/SC uniqueness.

## proof
# Proof

The only fact-graph predecessor is **8648267cb5989c98**, used solely with
all its original two-wall collar hypotheses. The one-obstacle calculations
are proved below. The nested statement of ccec61f8b1a236b2 is not enlarged
or used as a general-exterior premise.

## 0. Analytic inputs and exact applicability

exec
/bin/bash -lc "rg -n -i -C 4 'do not cite|禁止引用|不可引用|不得引用|禁引|retracted|撤稿' ../expert_guidance/GUIDANCE.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
131-- 既有有限分离材料反例是任何新普适源不可能/核秩/自洽不可能断言的反检验基准。须指出材料与完整边界连通性在哪一步发挥作用，并保留全部共同远材料的真实源；只截取中央壳不能否定历史结果。阅读与逻辑反检验不重开human-closed的物理反例构造。
132-- 本补充沿用当前Goal与唯一在途验证；其中原“两项研究角色、不扩并行”已由12:02 UTC新明确扩容授权替代为第10条的6名研究角色/总8模型角色。保留在途工作与验证，历史完整原稿/审查机制接续持续进行，不增加外部发布权限。
133-- 具体接续写入HISTORY_REUSE_ACK_20261021.md、当前ROUTES、全局记忆与下一份策略检查点；源阅读卡区分原fresh、修订审查、本项目事实及探索判断。
134-
135:## Do not cite / superseded
136-
137-- 不将旧默认main的早期INITIALIZING当作后续历史总状态。
138-- 不以相邻命题PASS、作者状态或目标JSON当完成证明；不把旧时间/额度/上传规则作为本次指令。
139-- 原human-closed数学路线的准确禁令保留，原历史证据与失败不删除。

2026-10-22T04:53:12.124845Z ERROR rmcp::transport::worker: worker quit with fatal: Transport channel closed, when Client(HttpRequest(HttpRequest("http/request failed: error sending request for url (https://chatgpt.com/backend-api/ps/mcp)")))
codex
The cited facts cover the analytic inputs and the actual-body example used here. So far, the adjoint pairing and the argument forcing one constant across disconnected control patches check out. I’m checking the range closures, radiation signs, and residual formulas next.
exec
/bin/bash -lc "sed -n '311,412p' ../fact_graph/facts/710f3a7e2925744b.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
## 1. Fixed outgoing problems, notation, and the scalar cavity complement

We use bilinear forms without conjugation when defining the Schur scalar.
When deriving energy estimates we insert a conjugated test. All matrix
norms that might appear are operator norms; the constructed Schur object
is a scalar, so the rejected multidimensional Frobenius estimate is not
used.

For a sphere of radius Rcut the complete outgoing multiplier in degree l is
λ_l=k(h_l^(1))'(kRcut)/h_l^(1)(kRcut).
The j_l,y_l Wronskian gives nonzero denominators and
Im λ_l=1/(k Rcut² |h_l^(1)(kRcut)|²)>0.
The finite outgoing formula
h_l^(1)(z)=(-i)^(l+1)e^(iz)z^(-1)
 Σ_(j=0)^l (l+j)!/[j!(l-j)!](i/(2z))^j
follows by inserting the finite inverse-power ansatz in the radial ODE.
Its large-l expansion at fixed z, with fixed z derivatives, gives
λ_l=-(l+1)/Rcut+O((l+1)^(-1)).
One can obtain the uniform remainder by factoring the highest inverse
power: the remaining finite sum has coefficients (-iz)^m/m! times
Π_(a=0)^(m-1) 2(l-a)/(2l-a), which approach those of exp(-iz), with
O(1/l) error on fixed complex disks. Cauchy's formula gives the fixed
derivative estimates. The reciprocal outgoing denominators have
factorial decay.

Consequently the outgoing-minus-Laplace DtN is compact
H^(1/2)→H^(-1/2). On ambient H¹(B_Rcut),
Q(u)=∫|∇u|²-〈Λ_Lap u,conjugate(u)〉
controls ||u||_(H¹)²: otherwise a normalized sequence has vanishing
gradient and outer trace, and compact L² convergence makes its limit a
constant with zero trace, a contradiction. Mass and the outgoing
DtN correction are compact forms. Restrictions to closed zero-material
subspaces are therefore Fredholm of index zero. The imaginary energy
identity of a homogeneous outgoing zero-wall field sets every exterior
spherical coefficient to zero. Constant-coefficient unique continuation
then makes the field zero on its connected own fluid. This supplies the
fixed full outgoing inverse at every real k, including possible interior
Dirichlet eigenvalues. It also supplies full, untruncated far-field maps.

For the smoothed one-port material, mδ≤min and |mδ-min|≤δ follow from
concavity and the zero mean of the smoothing variables. Its partial
derivatives are nonnegative, sum to one, and involve only coordinates
within 2δ of the minimum. At separated minima the affine averaging leaves
the minimum unchanged. The cutoff part of Gtube prevents an opening at
the negative pole. In its transition zone the transverse squared distance
in the shell is bounded below independently of h, so it cannot be active.
Only one spherical constraint and the cylindrical constraint can be
simultaneously active. At each of their edges the spherical gradient has
a uniformly nonzero axial component and the cylindrical gradient is
transverse. No positive convex combination can vanish. Thus the complete
rounded zero level is a compact smooth embedded one-sided boundary.

For completeness, the unrounded shell is the product of an interval
with a sphere minus one disk. Angular radial changes in a fixed cap chart
make the cap independent of shell radius. This surface-with-boundary is
a disk. In a two-constraint corner chart the two constraint values are
coordinates. Translation along (1,1) increases both the minimum and its
smoothed version at unit speed. Their zero graphs differ by at most δ;
interpolating the translation to the identity outside the corner collar
is a homeomorphism carrying one material to the other. Thus the rounded
material is connected and its boundary double has genus zero. The cavity,
positive cylindrical passage, and infinite exterior remain connected;
rounding enlarges the fluid by these same attached corner collars.

For |s| small, ||DTs-I||<1/2 and the equation x=y-(Ts(x)-x) is a contraction.
This proves global invertibility of the ambient map, with a smooth inverse.
It moves both the inner wall and its junction coherently and is identity
near S_L. All legality statements therefore hold at each positive h.

The function φ in S.md has L² norm one, is positive in B_R, and solves
-Δφ=k²φ with zero boundary. Its value at zero is its smooth limit
k/sqrt(2πR). The identity
∫B_R(|∇u|²-k²|u|²)=∫B_R φ²|∇(u/φ)|²
for compactly supported smooth u establishes the lower spectral bound by
density. Equality has one-dimensional kernel: applying the identity to
interior cutoffs of a zero-energy minimizer, or equivalently testing its
weak equation against φ times cutoffs of u/φ, gives ∇(u/φ)=0 in every
interior compact set. Connectedness gives a multiple of φ. Compact
H¹_0→L² embedding gives a strict gap on the entire orthogonal complement.

At h=0 the ambient zero-material space is the direct sum of H¹_0(B_R)
and the exterior-of-B_L zero-trace space up to S_Rcut. It is contained in
V_h because the rounded material lies inside the closed shell. Every
H¹-bounded sequence in V_h has a weak limit zero throughout the shell:
compact sets away from the single axis are eventually material, and the
axis has measure zero. Ambient H¹ membership enforces the zero traces
on both limiting spheres. Moment-zero sequences have moment-zero limits.

The restriction of B_0 to W_0 is injective. The cavity block has had its
entire one-dimensional kernel removed; a restricted null vector also pairs
to zero with φ by its eigenfunction identity, so it is a full kernel
vector and vanishes. The exterior block vanishes by outgoing uniqueness.
Fredholm index zero gives an inverse. If the W_h inverse norms were
unbounded, take unit approximate null vectors, pass to the just-described
weak limit, and test against every fixed W_0 vector. The limit is zero.
Testing the approximate equation against the conjugated vector then
contradicts coercivity of Q, since its compact mass and boundary terms
converge to zero. This proves a uniform complementary inverse.
A fixed small complex s ball follows by a form-norm Neumann series.
Only the single complete ground-state direction was removed.

## 2. Exact Schur tuning and the same original load

exec
/bin/bash -lc "sed -n '955,997p' ../fact_graph/facts/710f3a7e2925744b.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
## 8. Connected fluid, the entire observation jump, and the contradiction

The whole Ω=E\closure(D) is connected. A point in Ω has a path to infinity
in the connected own fluid of D. Stop it at the first crossing of Σ;
the part before crossing lies in Ω and reaches its interior collar.
The collar of the complete connected Σ is connected and disjoint from
D, because the separation is positive. Every component of Ω meets that
same collar. This includes the cavity and the full positive passage.

If q=i c conjugate(g) on the open zero patch, set z=v-i c conjugate(U)
in Ω. It has zero Dirichlet and conormal data there on Γ. Zero extension
through a smaller smooth patch produces a distributionally homogeneous
Helmholtz solution, since both interface distributions vanish. Interior
elliptic analyticity and connected continuation yield z=0 on all Ω.
For example analyticity follows locally by lifting a Helmholtz solution
u(x) to the harmonic function exp(kt)u(x) in one extra variable.

Continuation stops at Σ. Its exterior outgoing trace is
v|Σ=i c conjugate(T), while its inner derivative is
i c conjugate(r). The full source jump therefore gives
i c(ΛΣ conjugate(T)-conjugate(r))=-conjugate(T).             (8.1)
Green's identity for U on the whole Ω gives
Im∫Σ conjugate(T)r=0; the whole-Σ stationarity equation gives the
real part zero. Multiplication of (8.1) by T and full-wall integration
gives
i c AΣ=-M, AΣ=∫Σ TΛΣ conjugate(T).                          (8.2)
If c=0 then (8.1) would give M=0. Otherwise AΣ=iM/c, so Re AΣ=0.
This contradicts the independent EΣ(T)≠0.

As a normalization check, the homogeneous outgoing field with trace
conjugate(T) on Σ has nonzero far field when T≠0, by uniqueness.
The full FF4 flux identity of accepted edce6d1507222d53 part 1 gives
Im AΣ=k||F_(EΣ conjugate(T))||²/(16π²)>0,
and (8.2) also implies c>0. This sign is compatible but is not needed
for the real-energy contradiction. Neither a source term nor a
bounded hidden-fluid component was removed.

It follows that joint stationarity under the hypotheses of S.A forces
a negative symbol point in (7.2); otherwise the preceding phase circles
and jump give a contradiction. A finite-frequency real material
direction from (7.3) has Q<0 in the entire Hessian (6.5).

## 9. A finite legal step and the non-spherical energy margin

exec
/bin/bash -lc "sed -n '815,881p' ../fact_graph/facts/710f3a7e2925744b.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
## 6. Exact variations and the moving adjoint source

Fix one finite-h body, or more generally any fixed legal D and Σ in S.A.
The complete truncated outgoing weak problem on the fixed fluid domain
has an inverse by §1. Pulling a fixed smooth graph curve back to this
domain gives C² coefficient and boundary-load families. A norm-small
inverse perturbation proves C² dependence in H¹; local boundary elliptic
estimates in fixed smooth charts give all traces needed below.
The same argument with lifted Dirichlet data gives continuity of the
full outgoing DtN H^(1/2)→H^(-1/2) under a fixed smooth graph family.
All constants may depend on this fixed positive-h geometry.

The adjoint is S_Σ conjugate(T) minus its full outgoing Γ-Dirichlet
correction. It satisfies L_k v=-conjugate(T)δΣ and the jumps in S.md.
For an outgoing homogeneous w with trace f on Γ, split the bilinear
Green identity at Σ. The fluid-outward inner normal is -n and the
outgoing/outgoing infinity Wronskian vanishes, giving
∫Σ conjugate(T)w=∫Γ f q.                                   (6.1)

Take graph curves f(t)=tρ+t²α/2 and σ(t)=tη+t²β/2, with real smooth
ρ,α supported in P and η,β on the whole Σ. Let w be the Eulerian first
physical field derivative and a2 the second. Since the original plane
is fixed, w and a2 are outgoing. Twice differentiating the actual
zero trace at the material wall gives
w|Γ=-ρg,
a2|Γ=2ρΛΓ(ρg)+HΓρ²g-αg, HΓ=div_Γ n.                        (6.2)
Here ∂n²U=-HΓg follows from the Helmholtz equation and zero tangential
trace. Let W=w|Σ. The observation trace derivatives are
dot T=W+ηr,
ddot T=a2|Σ+2η∂N w+η²∂N²U+βr.                              (6.3)
Thus the complete reference-area first variation is
K'=-∫P ρ Re(gq)+∫Σ η Re(conjugate(T)r).                      (6.4)

Before stationarity the second derivative includes the curvature and
acceleration pairings from (6.2)–(6.3). At joint stationarity these
pairings vanish, and only then the full joint Hessian becomes
K''(ρ,η)=Q(ρ)+2∫Σ η Bρ+∫Σ cΣ η²,
Q(ρ)=||W||²_(L²(Σ))+2Re∫P ρqΛΓ(ρg),
Bρ=Re(conjugate(r)W+conjugate(T)∂N w),
cΣ=|r|²+Re(conjugate(T)∂N²U).                               (6.5)
No response norm, mixed term, radiating mode, or part of the induced
complete source is omitted.

The distributional source derivative provides a separate check of
the reference-area convention. At the moving Σ its physical density
is conjugate(T_t)/J_t, with J_t the surface Jacobian. Testing its
pushforward against φ gives
∫Σ conjugate(T_t(x))φ(x+σ(t,x)N(x))dS_x.
Differentiation yields
L_k dot v=-(conjugate(W)+ηconjugate(r))δΣ
                  +div(ηconjugate(T)NδΣ),
dot v|Γ=-ρq.                                               (6.6)
The jumps are [dot v]=ηconjugate(T) and
[∂N dot v]=-conjugate(W)-ηconjugate(r).
Indeed for a piecewise homogeneous u,
L_k u=div([u]NδΣ)+[∂N u]δΣ at the interface.
If jumps are instead differentiated geometrically, the HΣηconjugate(T)
term from the reciprocal area factor cancels the shifted second normal
derivative term. No extra curvature source survives in this objective.

All original-wall sources are retained as well: for extension by zero
inside D, L_k(1_G w)=(∂n w)δΓ+div((w|Γ)nδΓ).
Having zero Dirichlet trace outside P does not erase its induced
conormal on the rest of Γ.


## 7. The real Hessian symbol and division through the actual zero

exec
/bin/bash -lc "sed -n '135,145p' ../expert_guidance/GUIDANCE.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
## Do not cite / superseded

- 不将旧默认main的早期INITIALIZING当作后续历史总状态。
- 不以相邻命题PASS、作者状态或目标JSON当完成证明；不把旧时间/额度/上传规则作为本次指令。
- 原human-closed数学路线的准确禁令保留，原历史证据与失败不删除。
- 不push、发布、评论、联系其他任务/专家、修改旧Rethlas Goal/控制器或接管当前C158。外部检索只使用公共数学查询，不上传私有稿件。

## 当前 main 已接收启动指令

2026-10-21 主会话明确收到“Read AGENTS.md and begin.”，已记录于 INSTRUCTIONS.md。沿用以上本次连续研究授权；实际启动回执为 LAUNCH_ACK_20261021.md。回执完成不结束持续 Goal。


exec
/bin/bash -lc "sed -n '300,460p' ../fact_graph/facts/edce6d1507222d53.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
## 0. Analytic inputs and exact applicability

Two external sources are used, with their actual locations and statements
specified here. Neither is a real-frequency interior inverse.

**CWGLS2012:** S. N. Chandler-Wilde, I. G. Graham, S. Langdon and
E. A. Spence, *Numerical-asymptotic boundary integral methods in
high-frequency acoustic scattering*, Acta Numerica 21 (2012), 89–305,
DOI 10.1017/S0962492912000037; original repository PDF
https://researchportal.bath.ac.uk/files/9253575/acta_numerica_final.pdf.
In (2.9), pp.104–105, outgoing means
partial_r v-ikv=o(r^{-(N-1)/2}) uniformly, in dimension N.
For a bounded Lipschitz open material with connected Lipschitz exterior,
Theorem 2.10, p.106, gives, for every k>0 and f in H^{1/2} of its complete
boundary, a unique exterior solution in C^2 and locally H^1 up to that
boundary, with trace f and this radiation condition. Its existence proof
is Theorem 2.27 and Corollary 2.28(i), pp.126–127. Lemmas 2.5–2.6,
p.105, give a smooth far field and limiting flux; in dimension three the
paper's far field is F/(4pi) in our convention. Theorems 2.20–2.21,
pp.116–117, give the interior/exterior Green representations, with
normal pointing from material to fluid. They state respectively
S(partial_n u)-D(u)=u in the material and zero in its exterior,
and D(f)-S(g)=v in the exterior and zero in the material.
Here S and D use exp(ik|x-y|)/(4pi|x-y|) and its material-normal
y derivative. These definitions and the full normal orientation agree
with the present statement. The paper's "open set" need not be connected;
its "domain" is connected. Our complete smooth compact walls and
connected G satisfy these assumptions, including for disconnected D.

**Hunter2014:** John K. Hunter, *Notes on Partial Differential Equations*,
revision 18 June 2014, original author PDF
https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf.
Theorems 4.30–4.31, printed pp.115–116, state this boundary regularity:
if O is bounded with C^{j+2} boundary, the real symmetric leading
matrix a is C^{j+1} and uniformly positive, F is in H^j(O), and
z in H_0^1(O) solves -div(a grad z)=F, then z is in H^{j+2}(O),
with norm bounded by C(||F||_{H^j}+||z||_{L^2}), for integers j>=0.
The flattening and tangential-difference-quotient proof, pp.114–116,
recovers the final normal derivative from positivity of a_nn.

Here is the application, so no regularity at a wall is silently assumed.
Take a smooth cutoff equal to one near every original wall and zero near
an enclosing sphere. Its product with U has zero Dirichlet trace on the
complete bounded truncation. Its negative Laplacian is k^2 times that
product plus cutoff commutators supported strictly inside fluid, where
interior smoothness holds. Hunter's estimates with a=Id bootstrap this
function through every Sobolev order. Smooth outgoing data for a general
v are handled by subtracting their smooth normal collar extension before
the same cutoff. The Fourier Cauchy–Schwarz inequality
int |xi|^{2l}(1+|xi|^2)^{-t}d xi<infinity for t>l+3/2 proves
the needed local C^l embeddings; boundary charts give the same conclusion
up to the wall. Thus all complete traces and tangential derivatives below
are smooth. Resonance is irrelevant to these regularity estimates.

Interior analyticity and continuation can also be supplied directly.
For a C^2 Helmholtz solution on a ball, Green representation against
Phi_k on that ball expresses its values on a smaller concentric ball as
integrals of kernels analytic in x and separated from their singularities.
The square-root and exponential power series of those kernels converge
uniformly on a sufficiently small complex neighborhood of each interior
point, uniformly in the boundary integration variable. Integration
preserves their convergent series. The solution is therefore real analytic.
This also supplies every interior derivative used in the bootstrap.
For an analytic solution in a connected open set, the set on which its
full Taylor jet vanishes is relatively closed by continuity and relatively
open by convergence of the Taylor series. If the solution vanishes on
one nonempty open subset, that set of jets is the whole connected set.

For precision, zero-far-field uniqueness used below has a short direct
argument from the same representation. Fix an enclosing sphere S_0.
An outgoing solution outside it equals its double-minus-single layer on
S_0. For x=R omega with R sufficiently large, put t=1/R. Each kernel,
after taking out e^{ikR}/R, is analytic in t near 0, uniformly for omega
in S^2 and y in S_0. Indeed
|R omega-y|=R sqrt(1-2t omega·y+t^2|y|^2),
and [sqrt(1-2t omega·y+t^2|y|^2)-1]/t has a removable singularity
and a convergent power series at t=0. Normal y derivatives have this
property as well. Thus there is a genuinely convergent expansion
v(R omega)=e^{ikR} sum_{n>=0} R^{-n-1} a_n(omega)
for R sufficiently large, with all angular derivatives; a_0=F_v/(4pi).
Substitution into the polar Helmholtz equation gives, for n>=0,
2ik(n+1)a_{n+1}=[Delta_S2+n(n+1)]a_n.
If F_v=0, induction sets every a_n to zero. Convergence proves v=0
outside a sphere, and the interior analyticity argument proves v=0
throughout its connected domain of definition. This reasoning also
works on the unbounded common component E: only a full outer sphere
and then interior continuation in E are used, not regularity of boundary E.
For zero Dirichlet trace in a complete own exterior, the imaginary part
of Green's identity gives
k||F_v||_2^2/(16pi^2)=Im int_Gamma conjugate(v)partial_nu v=0,
so the same argument gives outgoing Dirichlet uniqueness.

The existence of Lambda_G on smooth data follows from CWGLS2012
Theorem 2.10 and the regularity just checked; its normal is exactly nu.
No layer trace at a real interior eigenfrequency is inverted in this
proof. The representation formulas in the next section can equally be
obtained by Green on a large truncation with a small ball around x
removed. The small ball supplies the delta singularity, and the large
outgoing-outgoing flux tends to zero by the Sommerfeld condition.
All later far-field differentiations are of fixed compact-surface
integrals, not an assumed derivative of a merely pointwise asymptotic.

## 1. Complete objects and scope

Fix $k>0$, $d\in S^2$, and the coefficient-one incident field

\[
p(x)=e^{ikd\cdot x}.
\]

Let $D\subset\mathbb R^3$ be a nonempty bounded open obstacle with complete
smooth embedded one-sided boundary $\Gamma$ and connected own exterior

\[
G=\mathbb R^3\setminus\overline D.
\]

Its actual sound-soft field is $U=p+s$, with $U=0$ on all of $\Gamma$,

\[
(\Delta+k^2)U=0\quad\hbox{in }G,
\]

and $s$ outgoing. The material-outward unit normal is $\nu$, and

\[
q=\partial_\nu U.
\]

The complete boundary is always used. In a two-obstacle application every
formula in Sections 2–7 is applied separately in each original own exterior

\[
(D_j,G_j,\Gamma_j,U_j,q_j),\qquad j=1,2.
\]

Equal far fields identify the fields only in the unbounded common component

\[
E\subset G_1\cap G_2.
\]

No equality on any hidden bounded common-fluid component is used. The CB
material and boundary connectedness assumptions are retained when this is
applied to the original project, but the one-exterior calculations require
only the hypotheses explicitly stated above. No real-frequency kernel is
removed and no interior layer operator is inverted.

Choose a unit rotation axis $a\in S^2$ and a center $o\in\mathbb R^3$.
Define

\[
X(x)=a\times(x-o),\qquad K=X\cdot\nabla,
\qquad \mathcal D=ik-d\cdot\nabla,
\]

and use the centered FF4 convention

\[
s(o+R\omega)=\frac{e^{ikR}}{4\pi R}F_o(\omega)+O(R^{-2}),
\qquad F_o(\omega)=e^{ik\omega\cdot o}F(\omega).

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/synthesize-verification-report/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
name: synthesize-verification-report
description: Aggregate all detected errors and gaps into the final verification report, apply strict accept/reject logic, and produce repair hints when rejected.
---

# Synthesize Verification Report

Produce the final verification output JSON and verdict.

## Input Contract

Aggregate all findings you produced earlier in this verification session — the
per-item records from the sequential check and the reference check, held in
context. Each issue must include `location` and `issue`.

## Procedure

1. Collect all critical errors and all gaps from previous checks.
2. Build a complete `verification_report` object with:
   - `summary`
   - `critical_errors`
   - `gaps`
3. Apply strict verdict rule:
   - `correct` iff `critical_errors=[]` and `gaps=[]`.
   - otherwise `wrong`.
4. If verdict is `wrong`, produce concrete non-empty `repair_hints`.
5. Self-check the JSON against its schema before emitting — do this by reasoning, not by calling a tool:
   - `verdict` is exactly `"correct"` or `"wrong"`,
   - `repair_hints` is non-empty **iff** `verdict == "wrong"` (empty string when `"correct"`),
   - every entry of `critical_errors` and `gaps` has both `location` and `issue`,
   - the verdict is consistent with the rule in step 3 (any critical error or gap forces `"wrong"`).
   If the self-check fails, correct the object before continuing.
6. Write the final JSON to the run's result file and emit it as your final message.
   Use the exact absolute output path supplied in the launch prompt
   (by default `runs/{run_id}/verification.json` in the verifier home).
   The verify service reads this file
   back and returns it verbatim as the HTTP `/verify` response; you invoke no MCP
   tool to persist it. Stop only after the file is written and the same JSON is
   your final message.

## Output Contract

Final output JSON:

```json
{
  "verification_report": {
    "summary": "string",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
```

If there is any error or gap, verdict must be `"wrong"` and `repair_hints` must be non-empty.

## Tools

- None — you build, self-check, and write the report by reasoning. The final JSON
  is written to the output path supplied in the launch prompt; the verify service returns it
  as the `/verify` response.

(The verdict is the verifier's only output — no memory is written; the worker does
all writing to global memory and the fact graph.)

codex
The checks are complete, with no critical errors or gaps found. The jump signs, flux normalization, weaker Sobolev closures, and residual identities agree. The cited statements also pass the required chain checks. I’m writing the verification report now.
apply patch
patch: completed
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T045240Z_6555fb79e754/verification.json
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T045240Z_6555fb79e754/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T045240Z_6555fb79e754/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..592ebf3238b7ad4151d8d541079ea11ff52eb9e3
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T045240Z_6555fb79e754/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The statement and proof were checked sequentially, including the complete control spaces, real dual pairing, and all claimed identities. No critical errors or gaps were found.\n\nSection 1 correctly constructs the incoming surface-source adjoint for H^{-1/2} densities using the complete exterior inverse and the bounded interior trace functional. Positive surface separation supplies smooth inner conormal data, and no shell or interior layer inverse is assumed. Section 2 gives the correct Green pairing: conjugating the incoming adjoint produces two outgoing fields, whose bilinear Wronskian vanishes at infinity. The jump and inner-normal signs yield exactly (3).\n\nSection 3 correctly derives a single real phase constant even when O is disconnected: the one total-integral constraint allows tests transferring mass between components. Section 4 propagates the resulting zero Cauchy data through the connected shell by zero extension and interior analyticity. Section 5 then determines the density from the observation jump, proves the converse inclusion, and correctly obtains the pointwise survival condition delta_*. This also rules out additional annihilators supported at conormal zeros or arising from shell topology or resonance.\n\nSection 6 correctly applies real Hilbert-space separation to obtain the range closures. For every t <= 1/2, the inclusion H^{-t} into H^{-1/2}, together with smoothness of lambda_*, justifies the same classification in H^t. Section 7 correctly combines bounded-shell energy, bilinear DtN reciprocity, and the FF4 flux factor k/(16 pi^2). These establish strict positivity for nonzero T, nonvanishing of lambda_* in both cases T != 0 and T = 0, ell_*(T) = -P(T), the exact distance formula, and the scalar compatibility for exact and approximate corrections. Section 8 preserves the original incident-plane contribution and independently verifies the off-root correction and its sign. Section 9 correctly obtains an admissible annulus from a transverse conormal zero without asserting nonlinear realization or an exact second body.\n\nThe statements of cited facts 710f3a7e2925744b and edce6d1507222d53, and their relevant analytic proof sections, were read and match the uses made here. Neither cited statement contains a prohibited residual-narrowing premise. The candidate cites no external paper directly. Its hypotheses and notation are self-contained, and no P1, P3, P5, or P6 violation was found. The retained material and boundary connectedness assumptions are compatible restrictions; connectedness of the shell and the own exteriors supplies the continuation and uniqueness actually used.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T045240Z_6555fb79e754/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T045240Z_6555fb79e754/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..592ebf3238b7ad4151d8d541079ea11ff52eb9e3
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T045240Z_6555fb79e754/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The statement and proof were checked sequentially, including the complete control spaces, real dual pairing, and all claimed identities. No critical errors or gaps were found.\n\nSection 1 correctly constructs the incoming surface-source adjoint for H^{-1/2} densities using the complete exterior inverse and the bounded interior trace functional. Positive surface separation supplies smooth inner conormal data, and no shell or interior layer inverse is assumed. Section 2 gives the correct Green pairing: conjugating the incoming adjoint produces two outgoing fields, whose bilinear Wronskian vanishes at infinity. The jump and inner-normal signs yield exactly (3).\n\nSection 3 correctly derives a single real phase constant even when O is disconnected: the one total-integral constraint allows tests transferring mass between components. Section 4 propagates the resulting zero Cauchy data through the connected shell by zero extension and interior analyticity. Section 5 then determines the density from the observation jump, proves the converse inclusion, and correctly obtains the pointwise survival condition delta_*. This also rules out additional annihilators supported at conormal zeros or arising from shell topology or resonance.\n\nSection 6 correctly applies real Hilbert-space separation to obtain the range closures. For every t <= 1/2, the inclusion H^{-t} into H^{-1/2}, together with smoothness of lambda_*, justifies the same classification in H^t. Section 7 correctly combines bounded-shell energy, bilinear DtN reciprocity, and the FF4 flux factor k/(16 pi^2). These establish strict positivity for nonzero T, nonvanishing of lambda_* in both cases T != 0 and T = 0, ell_*(T) = -P(T), the exact distance formula, and the scalar compatibility for exact and approximate corrections. Section 8 preserves the original incident-plane contribution and independently verifies the off-root correction and its sign. Section 9 correctly obtains an admissible annulus from a transverse conormal zero without asserting nonlinear realization or an exact second body.\n\nThe statements of cited facts 710f3a7e2925744b and edce6d1507222d53, and their relevant analytic proof sections, were read and match the uses made here. Neither cited statement contains a prohibited residual-narrowing premise. The candidate cites no external paper directly. Its hypotheses and notation are self-contained, and no P1, P3, P5, or P6 violation was found. The retained material and boundary connectedness assumptions are compatible restrictions; connectedness of the shell and the own exteriors supplies the continuation and uniqueness actually used.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T045240Z_6555fb79e754/verification.json' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
{
  "verification_report": {
    "summary": "The statement and proof were checked sequentially, including the complete control spaces, real dual pairing, and all claimed identities. No critical errors or gaps were found.\n\nSection 1 correctly constructs the incoming surface-source adjoint for H^{-1/2} densities using the complete exterior inverse and the bounded interior trace functional. Positive surface separation supplies smooth inner conormal data, and no shell or interior layer inverse is assumed. Section 2 gives the correct Green pairing: conjugating the incoming adjoint produces two outgoing fields, whose bilinear Wronskian vanishes at infinity. The jump and inner-normal signs yield exactly (3).\n\nSection 3 correctly derives a single real phase constant even when O is disconnected: the one total-integral constraint allows tests transferring mass between components. Section 4 propagates the resulting zero Cauchy data through the connected shell by zero extension and interior analyticity. Section 5 then determines the density from the observation jump, proves the converse inclusion, and correctly obtains the pointwise survival condition delta_*. This also rules out additional annihilators supported at conormal zeros or arising from shell topology or resonance.\n\nSection 6 correctly applies real Hilbert-space separation to obtain the range closures. For every t <= 1/2, the inclusion H^{-t} into H^{-1/2}, together with smoothness of lambda_*, justifies the same classification in H^t. Section 7 correctly combines bounded-shell energy, bilinear DtN reciprocity, and the FF4 flux factor k/(16 pi^2). These establish strict positivity for nonzero T, nonvanishing of lambda_* in both cases T != 0 and T = 0, ell_*(T) = -P(T), the exact distance formula, and the scalar compatibility for exact and approximate corrections. Section 8 preserves the original incident-plane contribution and independently verifies the off-root correction and its sign. Section 9 correctly obtains an admissible annulus from a transverse conormal zero without asserting nonlinear realization or an exact second body.\n\nThe statements of cited facts 710f3a7e2925744b and edce6d1507222d53, and their relevant analytic proof sections, were read and match the uses made here. Neither cited statement contains a prohibited residual-narrowing premise. The candidate cites no external paper directly. Its hypotheses and notation are self-contained, and no P1, P3, P5, or P6 violation was found. The retained material and boundary connectedness assumptions are compatible restrictions; connectedness of the shell and the own exteriors supplies the continuation and uniqueness actually used.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T045240Z_6555fb79e754/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T045240Z_6555fb79e754/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..592ebf3238b7ad4151d8d541079ea11ff52eb9e3
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T045240Z_6555fb79e754/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The statement and proof were checked sequentially, including the complete control spaces, real dual pairing, and all claimed identities. No critical errors or gaps were found.\n\nSection 1 correctly constructs the incoming surface-source adjoint for H^{-1/2} densities using the complete exterior inverse and the bounded interior trace functional. Positive surface separation supplies smooth inner conormal data, and no shell or interior layer inverse is assumed. Section 2 gives the correct Green pairing: conjugating the incoming adjoint produces two outgoing fields, whose bilinear Wronskian vanishes at infinity. The jump and inner-normal signs yield exactly (3).\n\nSection 3 correctly derives a single real phase constant even when O is disconnected: the one total-integral constraint allows tests transferring mass between components. Section 4 propagates the resulting zero Cauchy data through the connected shell by zero extension and interior analyticity. Section 5 then determines the density from the observation jump, proves the converse inclusion, and correctly obtains the pointwise survival condition delta_*. This also rules out additional annihilators supported at conormal zeros or arising from shell topology or resonance.\n\nSection 6 correctly applies real Hilbert-space separation to obtain the range closures. For every t <= 1/2, the inclusion H^{-t} into H^{-1/2}, together with smoothness of lambda_*, justifies the same classification in H^t. Section 7 correctly combines bounded-shell energy, bilinear DtN reciprocity, and the FF4 flux factor k/(16 pi^2). These establish strict positivity for nonzero T, nonvanishing of lambda_* in both cases T != 0 and T = 0, ell_*(T) = -P(T), the exact distance formula, and the scalar compatibility for exact and approximate corrections. Section 8 preserves the original incident-plane contribution and independently verifies the off-root correction and its sign. Section 9 correctly obtains an admissible annulus from a transverse conormal zero without asserting nonlinear realization or an exact second body.\n\nThe statements of cited facts 710f3a7e2925744b and edce6d1507222d53, and their relevant analytic proof sections, were read and match the uses made here. Neither cited statement contains a prohibited residual-narrowing premise. The candidate cites no external paper directly. Its hypotheses and notation are self-contained, and no P1, P3, P5, or P6 violation was found. The retained material and boundary connectedness assumptions are compatible restrictions; connectedness of the shell and the own exteriors supplies the continuation and uniqueness actually used.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

codex
{
  "verification_report": {
    "summary": "The statement and proof were checked sequentially, including the complete control spaces, real dual pairing, and all claimed identities. No critical errors or gaps were found.\n\nSection 1 correctly constructs the incoming surface-source adjoint for H^{-1/2} densities using the complete exterior inverse and the bounded interior trace functional. Positive surface separation supplies smooth inner conormal data, and no shell or interior layer inverse is assumed. Section 2 gives the correct Green pairing: conjugating the incoming adjoint produces two outgoing fields, whose bilinear Wronskian vanishes at infinity. The jump and inner-normal signs yield exactly (3).\n\nSection 3 correctly derives a single real phase constant even when O is disconnected: the one total-integral constraint allows tests transferring mass between components. Section 4 propagates the resulting zero Cauchy data through the connected shell by zero extension and interior analyticity. Section 5 then determines the density from the observation jump, proves the converse inclusion, and correctly obtains the pointwise survival condition delta_*. This also rules out additional annihilators supported at conormal zeros or arising from shell topology or resonance.\n\nSection 6 correctly applies real Hilbert-space separation to obtain the range closures. For every t <= 1/2, the inclusion H^{-t} into H^{-1/2}, together with smoothness of lambda_*, justifies the same classification in H^t. Section 7 correctly combines bounded-shell energy, bilinear DtN reciprocity, and the FF4 flux factor k/(16 pi^2). These establish strict positivity for nonzero T, nonvanishing of lambda_* in both cases T != 0 and T = 0, ell_*(T) = -P(T), the exact distance formula, and the scalar compatibility for exact and approximate corrections. Section 8 preserves the original incident-plane contribution and independently verifies the off-root correction and its sign. Section 9 correctly obtains an admissible annulus from a transverse conormal zero without asserting nonlinear realization or an exact second body.\n\nThe statements of cited facts 710f3a7e2925744b and edce6d1507222d53, and their relevant analytic proof sections, were read and match the uses made here. Neither cited statement contains a prohibited residual-narrowing premise. The candidate cites no external paper directly. Its hypotheses and notation are self-contained, and no P1, P3, P5, or P6 violation was found. The retained material and boundary connectedness assumptions are compatible restrictions; connectedness of the shell and the own exteriors supplies the continuation and uniqueness actually used.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T045240Z_6555fb79e754/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T045240Z_6555fb79e754/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..592ebf3238b7ad4151d8d541079ea11ff52eb9e3
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T045240Z_6555fb79e754/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The statement and proof were checked sequentially, including the complete control spaces, real dual pairing, and all claimed identities. No critical errors or gaps were found.\n\nSection 1 correctly constructs the incoming surface-source adjoint for H^{-1/2} densities using the complete exterior inverse and the bounded interior trace functional. Positive surface separation supplies smooth inner conormal data, and no shell or interior layer inverse is assumed. Section 2 gives the correct Green pairing: conjugating the incoming adjoint produces two outgoing fields, whose bilinear Wronskian vanishes at infinity. The jump and inner-normal signs yield exactly (3).\n\nSection 3 correctly derives a single real phase constant even when O is disconnected: the one total-integral constraint allows tests transferring mass between components. Section 4 propagates the resulting zero Cauchy data through the connected shell by zero extension and interior analyticity. Section 5 then determines the density from the observation jump, proves the converse inclusion, and correctly obtains the pointwise survival condition delta_*. This also rules out additional annihilators supported at conormal zeros or arising from shell topology or resonance.\n\nSection 6 correctly applies real Hilbert-space separation to obtain the range closures. For every t <= 1/2, the inclusion H^{-t} into H^{-1/2}, together with smoothness of lambda_*, justifies the same classification in H^t. Section 7 correctly combines bounded-shell energy, bilinear DtN reciprocity, and the FF4 flux factor k/(16 pi^2). These establish strict positivity for nonzero T, nonvanishing of lambda_* in both cases T != 0 and T = 0, ell_*(T) = -P(T), the exact distance formula, and the scalar compatibility for exact and approximate corrections. Section 8 preserves the original incident-plane contribution and independently verifies the off-root correction and its sign. Section 9 correctly obtains an admissible annulus from a transverse conormal zero without asserting nonlinear realization or an exact second body.\n\nThe statements of cited facts 710f3a7e2925744b and edce6d1507222d53, and their relevant analytic proof sections, were read and match the uses made here. Neither cited statement contains a prohibited residual-narrowing premise. The candidate cites no external paper directly. Its hypotheses and notation are self-contained, and no P1, P3, P5, or P6 violation was found. The retained material and boundary connectedness assumptions are compatible restrictions; connectedness of the shell and the own exteriors supplies the continuation and uniqueness actually used.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

tokens used
56,038
{
  "verification_report": {
    "summary": "The statement and proof were checked sequentially, including the complete control spaces, real dual pairing, and all claimed identities. No critical errors or gaps were found.\n\nSection 1 correctly constructs the incoming surface-source adjoint for H^{-1/2} densities using the complete exterior inverse and the bounded interior trace functional. Positive surface separation supplies smooth inner conormal data, and no shell or interior layer inverse is assumed. Section 2 gives the correct Green pairing: conjugating the incoming adjoint produces two outgoing fields, whose bilinear Wronskian vanishes at infinity. The jump and inner-normal signs yield exactly (3).\n\nSection 3 correctly derives a single real phase constant even when O is disconnected: the one total-integral constraint allows tests transferring mass between components. Section 4 propagates the resulting zero Cauchy data through the connected shell by zero extension and interior analyticity. Section 5 then determines the density from the observation jump, proves the converse inclusion, and correctly obtains the pointwise survival condition delta_*. This also rules out additional annihilators supported at conormal zeros or arising from shell topology or resonance.\n\nSection 6 correctly applies real Hilbert-space separation to obtain the range closures. For every t <= 1/2, the inclusion H^{-t} into H^{-1/2}, together with smoothness of lambda_*, justifies the same classification in H^t. Section 7 correctly combines bounded-shell energy, bilinear DtN reciprocity, and the FF4 flux factor k/(16 pi^2). These establish strict positivity for nonzero T, nonvanishing of lambda_* in both cases T != 0 and T = 0, ell_*(T) = -P(T), the exact distance formula, and the scalar compatibility for exact and approximate corrections. Section 8 preserves the original incident-plane contribution and independently verifies the off-root correction and its sign. Section 9 correctly obtains an admissible annulus from a transverse conormal zero without asserting nonlinear realization or an exact second body.\n\nThe statements of cited facts 710f3a7e2925744b and edce6d1507222d53, and their relevant analytic proof sections, were read and match the uses made here. Neither cited statement contains a prohibited residual-narrowing premise. The candidate cites no external paper directly. Its hypotheses and notation are self-contained, and no P1, P3, P5, or P6 violation was found. The retained material and boundary connectedness assumptions are compatible restrictions; connectedness of the shell and the own exteriors supplies the continuation and uniqueness actually used.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}

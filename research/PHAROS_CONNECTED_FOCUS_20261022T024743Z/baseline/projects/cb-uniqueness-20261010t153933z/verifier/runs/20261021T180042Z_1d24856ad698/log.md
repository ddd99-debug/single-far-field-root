started_at_utc: 2026-10-21T18:00:42.431462+00:00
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
session id: 01a15f9f-62ba-7b81-bd4f-456d49c48289
--------
user
Run_id: 20261021T180042Z_1d24856ad698. Statement: # One-body capacity exclusion from a reference with no bounded nonzero component

Original mathematical author: stage11a, round16; integrated author sources: stage11a15 and stage11b7.
Whole-gate preparation and self-audit: stage11n, round18. Execution backend: PHAROS.
Status: candidate for one complete native verification; only the actual terminal receipt and fact graph determine acceptance.
The spherical application retains the reviewed C139 P1/P2 as explicit
analytic premises. Historical review does not verify this new consumer.

## Definitions and the weak reference hypothesis

Fix \(k>0\) and \(d\in\mathbb S^2\) before any obstacles, and keep
\(p(x)=e^{ikd\cdot x}\) with coefficient exactly one. Write
\(B_r(c)=\{x:|x-c|<r\}\), \(B_r=B_r(0)\),
\(C\triangle A=(C\setminus A)\cup(A\setminus C)\), and
\(K\Subset O\) for a compact subset \(K\) of an open set \(O\).

An admissible obstacle is a nonempty bounded open subset
\(C\subset\mathbb R^3\) with complete compact embedded one-sided
\(C^\infty\) boundary and connected complete exterior
\(G_C=\mathbb R^3\setminus\overline C\).
A legal CB obstacle additionally has path-connected material and
connected complete boundary; handles are allowed.
Let \(U_C=p+s_C\) be its actual sound-soft total field:
\[
 (\Delta+k^2)U_C=0\ \text{on }G_C,\qquad U_C|_{\partial C}=0,
 \qquad(\partial_r-ik)s_C(r\omega)=o(r^{-1})
\]
uniformly in \(\omega\in\mathbb S^2\). Its complete complex FF4 data are
\[
 s_C(r\omega)=\frac{e^{ikr}}{4\pi r}F_C(\omega;d,k)+O(r^{-2}).
\]
Write \(u_C\in H^1_{\rm loc}(\mathbb R^3)\) for the extension of
\(U_C\) by zero in its material; the homogeneous equation is not
extended through its wall. For a bounded open set \(O\), \(H^1_0(O)\)
means the \(H^1\)-closure of \(C_c^\infty(O)\).
For bounded smooth \(C\), \(\lambda_2(C)\) is the second eigenvalue,
counted with multiplicity, of the real Dirichlet form on
\(H^1_0(C;\mathbb R)\).

For compact \(K\subset\mathbb R^3\), set
\[
 \operatorname{cap}_N(K)=
 \inf_{\substack{\eta\in C_c^\infty(\mathbb R^3;\mathbb R)\\
                 \eta\ge1\ {\rm near}\ K}}
       \int_{\mathbb R^3}|\nabla\eta|^2 .
\]
Fix an admissible reference \(A_0\) and \(R>0\) with
\(\overline{A_0}\subset B_R\). Put \(G_0=G_{A_0}\),
\(U_0=U_{A_0}\), \(u_0=u_{A_0}\), and define the complex zero and
nonzero sets
\[
 Z_0=\{x\in G_0:U_0(x)=0\},\qquad
 \mathcal O_0=G_0\setminus Z_0.
\]
The independent weak reference assumption is
\[
 \text{every connected component of }\mathcal O_0
       \text{ is unbounded}.                              \tag{W}
\]
It permits zeros of the complex field and imposes no smoothness,
finite component count, or regular-gradient condition on \(Z_0\).

For a matched pair \(D,B\), let \(E(D,B)\) be the unbounded component
of \(G_D\cap G_B\), and set
\[
 O_D=G_D\setminus\overline{E(D,B)}.
\]
This is the full known-side filled open region, including all hidden
common fluid. It is not replaced by \(B\setminus\overline D\).

## Explicit analytic premises for the spherical application

For this application fix \(a>0\) and \(c\in\mathbb R^3\), take
\(A_0=B_a(c)\), and choose any \(R\) with
\(\overline{B_a(c)}\subset B_R\). Set \(A=ka\) and
\[
 t(x)=k|x-c|,\qquad
 \mu(x)=\frac{(x-c)\cdot d}{|x-c|},\qquad
 Q_A=(A,\infty)\times[-1,1].
\]
Let \(j_\ell,y_\ell\) be spherical Bessel functions,
\(h_\ell^{(1)}=j_\ell+i y_\ell\), and \(P_\ell\) the Legendre polynomial
normalized by \(P_\ell(1)=1\). Retain every angular degree in
\[
 W_A(t,\mu)=\sum_{\ell=0}^\infty(2\ell+1)i^\ell
 \left[j_\ell(t)-\frac{j_\ell(A)}{h_\ell^{(1)}(A)}
                              h_\ell^{(1)}(t)\right]P_\ell(\mu).
                                                               \tag{S1}
\]

**P1 (reviewed complete sphere response).** For every \(A>0\), (S1)
has the C139 holomorphic realization on
\(\mathbb C^*\times\mathbb C\), where
\(\mathbb C^*=\mathbb C\setminus\{0\}\). Its full series and every
finite derivative converge on compact punctured real sets. The function
\[
 \widetilde U_0(x)=e^{ikd\cdot c}W_A(t(x),\mu(x)),\qquad x\ne c,
                                                               \tag{S2}
\]
is real analytic, solves Helmholtz on \(\mathbb R^3\setminus\{c\}\),
is invariant under rotations about \(c+\mathbb R d\), and restricts
to the actual \(U_0\) on \(G_0\). Its real far-region behavior is
\(\widetilde U_0=p+O(|x-c|^{-1})\), uniformly in real directions.
Define the holomorphic function
\[
 W_A^\sharp(t,\mu)=
       \overline{W_A(\overline t,\overline\mu)}.             \tag{S3}
\]
At real arguments this is the complex conjugate of the same field.

**P2 (reviewed positive-radius common-germ law).** For every \(A>0\),
if a nonconstant holomorphic germ
\(\gamma:(\Delta,0)\to\mathbb C^*\times\mathbb C\), with \(\Delta\)
a disk about zero, satisfies
\[
 W_A\circ\gamma=W_A^\sharp\circ\gamma=0,\qquad
 t(\gamma(0))=b\in(0,\infty),                               \tag{S4}
\]
then \(b=A\). The derivative of the germ at zero may vanish.
There is no upper bound on \(b\), competitor-wall assumption, or
center-location assumption.

These are the complete C139 PROOF.md P1/P2, lines 26–36, with
carrying reconstruction in lines 40–166, at commit
7cc51ec9ce79bf19e49b0514fa8bfce5756096df. Exact commit:path identities,
saved original copies and the actual original review binding are in
SOURCE_SCOPE.md and sources/C139/. P1/P2 are explicit high-confidence
historical analytic inputs; their old review is not a native verdict
on the present theorem. No conclusion about weak boundaries is
borrowed from C139's final smooth-competitor theorem.

For the internal spherical bridge define
\[
 S_A=\{(t,\mu)\in Q_A:W_A(t,\mu)=0\},\qquad
 C_{t,\mu}=\left\{c+\frac tk
   \bigl(\mu d+\sqrt{1-\mu^2}\,e\bigr):
                    e\in d^\perp,\ |e|=1\right\}.          \tag{S5}
\]
The needed weak-fragment interface consists of a union \(M\) of
complete connected components of \(\mathcal O_0\) and an
\(H^1(\mathbb R^3;\mathbb C)\) function \(w\) with compact essential
support, vanishing a.e. in \(A_0\), such that on the full \(G_0\)
\[
 w=\mathbf1_MU_0,\qquad
 \nabla w=\mathbf1_M\nabla U_0\quad\text{a.e.}              \tag{S6}
\]

## Integrated theorem and actual spherical corollary

**1. Weak-reference capacity exclusion.**
Under (W), there exists
\(\varepsilon_{\rm out}=\varepsilon_{\rm out}(A_0,k,d,R)>0\)
such that every legal CB obstacle \(D\) with
\[
 \overline D\subset B_R,\qquad
 \operatorname{cap}_N(\overline{D\triangle A_0})
       <\varepsilon_{\rm out}                             \tag{C}
\]
has the following property for every legal CB obstacle \(B\):
\[
 \left[
 F_D(\omega;d,k)=F_B(\omega;d,k)\ \ (\omega\in\mathbb S^2)
 \quad\text{and}\quad B\ne D
 \right]\ \Longrightarrow\ \overline B\Subset D.           \tag{T1}
\]
In fact every matched pair in this neighborhood has \(O_D=\varnothing\).
Thus all X pairs and all strictly larger competitors are excluded.
No initial size, distance, curvature, topology, or nesting constraint
is imposed on \(B\).

**2. Independent spectral addition.**
If also \(\lambda_2(A_0)>k^2\), there is a possibly smaller
\(\varepsilon_{\rm full}>0\), depending only on the same fixed data,
such that (C) with \(\varepsilon_{\rm full}\) implies
\[
 F_D=F_B\ \text{on }\mathbb S^2\quad\Longrightarrow\quad B=D
 \quad\text{for every legal CB }B.                        \tag{T2}
\]
This conclusion uses the independently reproduced second-spectrum
stability and two-real-directions argument.

**3. Sphere reference and its capacity corollary.**
Under exactly P1/P2, \(S_A\) is relatively closed and discrete in
\(Q_A\), including \(\mu=\pm1\), and finite on compact subsets.
The physical \(Z_0\) is exactly the disjoint union of the sets
\(C_{t,\mu}\) over \(S_A\): locally finitely many circles or axis
points. The full \(\mathcal O_0\) is path connected and unbounded,
and contains a complete sufficiently far exterior. Every fragment
(S6) is zero. These statements are proved internally, including
critical and ramified zeros and both axes.

Consequently, for **each fixed** \(k,a>0\), \(d\), \(c\), and enclosing
\(R\), a positive
\(\varepsilon_{\rm sph}(k,a,c,d,R)\) exists such that every legal
CB \(D\) in \(B_R\) with
\(\operatorname{cap}_N(\overline{D\triangle B_a(c)})
 <\varepsilon_{\rm sph}\)
has no distinct legal matching CB competitor except possibly one
with \(\overline B\Subset D\). If the additional second-spectrum
condition holds, part 2 gives the singleton fiber.

All radii here are qualitative and fixed-data dependent. In
part 3 the strictly contained branch is not closed at all frequencies,
and no radius uniform in \(k,a\) is asserted. C139's exact-ball
all-frequency uniqueness theorem remains the reviewed historical
baseline; it is not reproved or weakened here. This candidate
asserts neither the weak reference input for arbitrary geometry
nor general CB/SC uniqueness.

. Proof:
# Proof of the integrated weak-reference capacity consumer

Original mathematical author: stage11a, round16; internal sources stage11a15 and stage11b7.
Whole-gate preparation: stage11n, round18. Execution backend: PHAROS.
All new steps below belong to this one complete candidate, not to unverified predecessor lemmas.

Definitions, (W), the two capacity conclusions, and the exact spherical
P1/P2 are in STATEMENT.md. Forms are linear in the first argument.
The only logical native fact predecessors are
**4cd51a75ed22d09d**, Part 1 (complete nonzero variational restriction)
and Part 6 (the identity audit only), and **e069ec44db95bf21**,
Parts 1–3 (equality in the unbounded common fluid and exact original
CB N/X exhaustion with the specified X sectors).
The accepted **0ba9435267191a4a** retains its stronger nowhere-zero
reference hypothesis. Its theorem is not invoked under (W).

This text reproduces the complete capacity proof of stage11a round15
(GM 803799a7ddf6fe32), with the necessary reference, zero-set, quotient,
and quantified-conclusion changes. Its original bytes remain untouched
and are copied in sources/a15/. Sections 1–4 retain the original
response, spectral, confinement and filled-domain arguments; the
spectral section is now expressly conditional on the extra gap.
C043 phase032 is the original source of the mass/mask/full-gradient
and complete-nonzero-component consumer; C029 supplies the independent
spectral/two-real-directions mechanism, C084-R3 the filled geometry,
and CHHMB2021 the stated abstract fixed-load continuity framework.

Section 8 reproduces the FULL needed sphere bridge from stage11b7
(GM 5e542a632cd00031) as internal mathematics, including its local
common-germ construction, axis cases, explicit paths, and weak-fragment
consumer. It is not invoked as a fact. Its only research-level analytic
premises remain the explicit reviewed C139 P1/P2. The source and actual
review identities are recorded in SOURCE_SCOPE.md. Literal changes
from a15 and the preserved b7 source are separately supplied.

## 1. The qualitative response input and its exact applicability

We first establish the precise application of the existing Mosco
framework needed here. If \(D_n\) are admissible obstacles contained in
the fixed \(B_R\) and

\[
 c_n:=\operatorname{cap}_N(K_n)\longrightarrow0,
 \qquad K_n=\overline{D_n\mathbin\triangle A_0},             \tag{1}
\]

then, for each fixed \(L>R\),

\[
 u_{D_n}\longrightarrow u_0\quad\text{strongly in }H^1(B_L).
                                                               \tag{2}
\]

This is qualitative fixed-load continuity; it is not the new
arbitrary-competitor step. The argument below checks both Mosco
conditions and the actual outgoing load. It does not rely on a
separate quantitative/source-transfer theorem.

### 1.1 Capacity cutoffs and the two Mosco conditions

The homogeneous Sobolev inequality in \(\mathbb R^3\), in the convention
\(\|v\|_6\le C_S\|\nabla v\|_2\) for compactly supported \(H^1\)
functions, gives

\[
 |K_n|^{1/3}\le C_S^2 c_n,
 \qquad |D_n\mathbin\triangle A_0|\longrightarrow0.         \tag{3}
\]

To see the first inequality, take any capacity test that is at least
one near \(K_n\), use
\(|K_n|^{1/3}\le\|\eta\|_6^2\le C_S^2\|\nabla\eta\|_2^2\),
and take the infimum. This also proves the stated volume implication.

Fix \(R<R'<L\). Truncate capacity tests between zero and one, then
multiply them by a fixed smooth cutoff supported in \(B_{R'}\) and
equal to one on a neighborhood of \(\overline{B_R}\). The resulting
\(H^1\) functions \(\eta_n\) satisfy

\[
 0\le\eta_n\le1,\quad \eta_n=1\text{ near }K_n,\quad
 \operatorname{supp}\eta_n\subset B_{R'},\quad
 \|\eta_n\|_{H^1(\mathbb R^3)}\longrightarrow0.              \tag{4}
\]

Indeed, choose the initial gradient energies at most \(c_n+1/n\).
Their \(L^6\) norms tend to zero by Sobolev. On the fixed support of the
spatial cutoff, Hölder bounds their \(L^2\) norms by those \(L^6\)
norms. The product rule proves (4). This is a localized Newtonian
capacity argument; it does not identify its constants with those of
nonhomogeneous capacity.

Use the fixed ambient space and the actual inner-zero spaces

\[
 H=H^1(B_L),\qquad V_C=\{v\in H:v=0\text{ a.e. in }C\}.
                                                               \tag{5}
\]

For each smooth volume obstacle, membership in (5) is equivalent to
zero extension of an exterior \(H^1\) function with zero trace on its
whole inner wall. It also implies that the quasi-continuous
representative is zero quasi-everywhere on \(\overline C\). Only these
smooth volume obstacles are being used. The outer spherical trace is
free; (5) is not \(H^1_0(B_L\setminus\overline C)\).

The weak condition is as follows. Suppose, also along any subsequence,
\(v_n\in V_{D_n}\) and \(v_n\rightharpoonup v\) in \(H\). Fixed-ball
Rellich compactness and the bounded embedding \(H^1(B_L)\to L^6(B_L)\)
give, after extraction, strong \(L^2\) convergence and

\[
 \|v_n\|_{L^2(A_0)}^2
 \le |A_0\setminus D_n|^{2/3}\|v_n\|_{L^6(B_L)}^2
 \longrightarrow0.                                      \tag{6}
\]

Consequently \(v=0\) a.e. in \(A_0\), so \(v\in V_{A_0}\).

For strong recovery, smooth functions on \(\overline{B_L}\) that vanish
on a neighborhood of \(\overline{A_0}\) are dense in \(V_{A_0}\).
Here is why the fixed smooth reference suffices for this assertion.
Extend across the outer sphere in fixed charts. Near the inner wall,
the zero trace and the one-dimensional Hardy inequality in flattened
normal coordinates give local integrability of
\(|v|^2/\operatorname{dist}(x,\partial A_0)^2\) on the exterior side.
Multiplying by a cutoff that is zero at distance at most \(t\) and one
at distance at least \(2t\) changes \(v\) by a quantity tending to zero
in \(H^1\): the extra gradient is bounded by that Hardy integrand on a
shrinking collar. The integrals of both this integrand and
\(|\nabla v|^2\) on that collar tend to zero. Mollification at a radius
smaller than its remaining distance from \(\overline{A_0}\) then gives
the claimed dense class. This uses charts only for the fixed \(A_0\),
not a uniform family of charts for \(D_n\).

For a member \(v\) of this dense class, set
\(v_n=(1-\eta_n)v\). On \(D_n\cap A_0\) it vanishes because \(v\)
does; on \(D_n\setminus A_0\) it vanishes because \(\eta_n=1\).
Thus \(v_n\in V_{D_n}\), and the bounded first derivatives of this
fixed \(v\), together with (4), give \(v_n\to v\) in \(H\). A diagonal
choice after approximating any element of \(V_{A_0}\) gives recovery
for every element. Equations (6) and this recovery prove exactly both
conditions of Mosco convergence of the closed subspaces in (5).

### 1.2 The complete outgoing form and the unchanged load

Let \(S_L=\partial B_L\), let \(\gamma\) denote the outer trace, and
let \(T_{k,L}:H^{1/2}(S_L)\to H^{-1/2}(S_L)\) be the exact outgoing
exterior Dirichlet-to-Neumann map, with normal pointing out of the
ball. The fixed form on \(H\) is

\[
 a(v,w)=\int_{B_L}\bigl(\nabla v\cdot\nabla\overline w
                       -k^2v\overline w\bigr)
           -\langle T_{k,L}\gamma v,\gamma w\rangle .       \tag{7}
\]

The historical C043 phase031 foundation F, also carried in phase032,
uses this full real-frequency form, its coercive-plus-compact
decomposition, and connected-exterior uniqueness. Those mechanisms
are credited to that source. The needed mathematical checks on the
present ambient space are given here, using the sphere construction.
In orthonormal spherical harmonics the full DtN eigenvalues are

\[
 t_\ell=k\frac{(h_\ell^{(1)})'(kL)}{h_\ell^{(1)}(kL)}.
\]

The real-frequency denominators are nonzero by the Wronskian. With
\(T_{0,L}\) having eigenvalues \(- (\ell+1)/L\), the difference
\(T_{k,L}-T_{0,L}\) has coefficients \(O((\ell+1)^{-1})\), hence is
compact from \(H^{1/2}\) to \(H^{-1/2}\). The form

\[
 a_0(v,w)=\int_{B_L}\nabla v\cdot\nabla\overline w
                  -\langle T_{0,L}\gamma v,\gamma w\rangle
\]

is coercive on \(H^1(B_L)\). For its lower bound, a unit \(H^1\)
sequence with gradients and outer traces tending to zero would have
a strongly \(L^2\) convergent subsequence to a constant with zero outer
trace. Its full \(H^1\) norm would then tend to zero, a contradiction.
The trace inequality gives the upper bound. The remaining volume
term in (7) is compact by Rellich. These statements retain every low
and high angular mode.

On \(V_{A_0}\), the kernel of (7) is zero: extend a homogeneous solution
by the exact outgoing exterior solution. The imaginary Green identity
and the strictly positive imaginary parts of all the \(t_\ell\) force
its outer trace to be zero. The exterior extension is then zero, and
unique continuation on the connected \(G_0\) forces the whole field
to be zero. The coercive-plus-compact Fredholm alternative gives
invertibility. This is an exterior argument; there is no condition on
the interior Dirichlet spectrum or on any shell spectrum.

The exact reference for the abstract convergence step is:
S. N. Chandler-Wilde, D. P. Hewett, A. Moiola, J. Besson,
*Boundary element methods for acoustic scattering by fractal screens*,
Numerische Mathematik 147 (2021), 785–837, **Lemma 2.5**,
paper_id `DOI:10.1007/s00211-021-01182-y`, arXiv `1909.05547v2`.
Its applicable statement is the following. If closed subspaces
\(W_n\) of a fixed complex Hilbert space \(H\) Mosco-converge to a
closed subspace \(W\), and a fixed bounded sesquilinear form is a
coercive form plus a compact form and is invertible on \(W\), then its
restrictions to \(W_n\) are eventually uniformly invertible. For each
fixed continuous ambient antilinear load, the variational solutions
in \(W_n\) converge strongly in \(H\) to the solution in \(W\).
Definitions 2.2 and the full proof of Lemma 2.5 were read in the
published version. Its Hilbert-space lemma allows arbitrary \(W\);
none of its screen geometry is imported here.

In our application the single ambient load is exactly

\[
 f_p(w)=\langle\partial_r p-T_{k,L}(p|_{S_L}),\gamma w\rangle.
                                                               \tag{8}
\]

Indeed, integration by parts on the true exterior portion of the
ball, with zero test trace on its inner wall, gives

\[
 a(u_C,w)=f_p(w)\qquad(w\in V_C).                           \tag{9}
\]

The outer relation in (9) says that \(u_C-p\) is the trace of the
outgoing scattered field; thus the solution is the actual fixed-p
total field after zero extension. All hypotheses of Lemma 2.5 have
now been checked for \(W_n=V_{D_n}\), \(W=V_{A_0}\). This proves (2).
The load (8) has neither a changing amplitude nor a smooth entire
remainder depending on \(n\).


For clarity, the compact-coercive argument does not require
\(V_{D_n}\subset V_{A_0}\). If eventual uniform invertibility failed,
Fredholm index zero on each subspace would give a subsequence
\(z_n\in V_{D_n}\), \(\|z_n\|_H=1\), whose restricted variational
residuals tend to zero. A weak limit \(z\) lies in \(V_{A_0}\) by the
weak Mosco condition. Testing against strong recovery sequences gives
\(a(z,v)=0\) for every \(v\in V_{A_0}\), so \(z=0\). The residual
also gives \(a(z_n,z_n)\to0\), whereas compactness gives
\((a-a_0)(z_n,z_n)\to0\). Coercivity of \(a_0\) contradicts
\(\|z_n\|_H=1\). The solutions to the common load (8) are consequently
bounded. The same weak-limit test identifies every subsequential
limit as \(u_0\). For \(e_n=u_{D_n}-u_0\),
\[
 a(e_n,e_n)
 =f_p(u_{D_n})-a(u_{D_n},u_0)-a(u_0,u_{D_n}-u_0)\longrightarrow0.
\]
Compactness of \(a-a_0\) and coercivity of \(a_0\) give
\(\|e_n\|_H\to0\). This is the proof mechanism of the stated
CHHMB lemma with the exact fixed load; it uses no nested-space
Galerkin identity.

The sequential assertion (2) is uniform in the required qualitative
sense. For every fixed \(L>R\) and \(\delta>0\), some \(c_*>0\)
ensures \(\|u_D-u_0\|_{H^1(B_L)}<\delta\) for every admissible \(D\)
in the fixed ball with capacity defect less than \(c_*\). Otherwise
choose successive violations with defects below \(1/n\) and apply
(2). In particular there is a uniform response bound on a sufficiently
small capacity neighborhood. No power of capacity or numerical value
of \(c_*\) is deduced from this lemma.

## 2. Persistence of the second eigenvalue gap, for the spectral addition

Only in this section and the smaller-competitor exclusion in Section 6
assume the extra condition \(\lambda_2(A_0)>k^2\).
Neither this section nor its threshold is needed for (T1).

There is \(c_{\rm sp}>0\), depending only on the fixed reference,
frequency and enclosing ball, such that

\[
 \lambda_2(D)>k^2
 \quad\text{whenever}\quad
 \overline D\subset B_R,
 \quad\operatorname{cap}_N(\overline{D\triangle A_0})<c_{\rm sp}.
                                                               \tag{10}
\]

It suffices to prove this lower stability directly; no assertion of
complete spectral convergence is needed. If (10) fails, choose
\(D_n\) as in (1) with \(\lambda_2(D_n)\le k^2\). Choose its first
two real Dirichlet eigenfunctions \(\phi_{n,1},\phi_{n,2}\)
orthonormal in \(L^2(D_n)\), retaining multiplicities, and extend
them by zero to a fixed ball \(B_L\), \(L>R\). Their gradient energies
are bounded by \(k^2\), so a common subsequence converges weakly in
\(H^1_0(B_L)\) and strongly in \(L^2(B_L)\) to
\(\phi_1,\phi_2\). The limits remain orthonormal.

Outside \(A_0\), the possible support is confined to \(D_n\setminus
A_0\), whose volume tends to zero. Hölder and the uniform \(L^6\)
bound imply

\[
 \|\phi_{n,j}\|_{L^2(B_L\setminus A_0)}^2
 \le |D_n\setminus A_0|^{2/3}\|\phi_{n,j}\|_6^2\to0.
\]

Hence the limits vanish outside \(A_0\). Since \(A_0\) is smooth,
their restrictions are in \(H^1_0(A_0;\mathbb R)\): the two-sided
\(H^1\) traces agree across its wall, and the exterior trace is zero.
For every real pair \((a,b)\), weak lower semicontinuity gives

\[
 \int_{A_0}|\nabla(a\phi_1+b\phi_2)|^2
 \le \liminf_n\int_{D_n}|\nabla(a\phi_{n,1}+b\phi_{n,2})|^2
 \le k^2(a^2+b^2).
\]

The squared \(L^2\) norm of this limit is \(a^2+b^2\). Its
two-dimensional span contradicts \(\lambda_2(A_0)>k^2\) by min–max.
This proves (10). The normalization here is only that of variational
test eigenfunctions; no physical shell field is normalized anywhere
in the proof.

## 3. Confinement of every matched competitor and of the entire filled set

Choose fixed \(L_0>R\), a fixed sphere \(S_\rho\) with
\(R<\rho<L_0\), and a closed annular neighborhood of \(S_\rho\)
inside \(B_{L_0}\setminus\overline{B_R}\). By Section 1, on a
sufficiently small capacity neighborhood of \(A_0\) there is a
uniform \(H^1(B_{L_0})\) bound for the actual \(u_D\).
The actual \(s_D=u_D-p\) solves Helmholtz on this fixed annulus.
Interior elliptic estimates bound its complete Cauchy data on
\(S_\rho\) uniformly in \(D\).

With \(\nu_y\) pointing out of the ball and
\(\Phi_k(z)=e^{ik|z|}/(4\pi|z|)\), the exterior outgoing representation is
\[
 s_D(x)=\int_{S_\rho}
 \left[s_D(y)\partial_{\nu_y}\Phi_k(x-y)
       -\Phi_k(x-y)\partial_{\nu_y}s_D(y)\right]\,dS_y,
 \qquad |x|>\rho. \tag{11}
\]
For \(|x|\ge2\rho\), both kernels in (11) are bounded by a fixed
constant times \(1/|x|\). The uniform Cauchy-data bound therefore
gives a constant \(C_{\rm tail}\), depending only on the fixed
reference data and these fixed spheres, with
\[
 |s_D(x)|\le C_{\rm tail}/|x|,\qquad |x|\ge2\rho.
\]
Choose once and for all
\(M>\max\{R,2\rho,2C_{\rm tail}\}\). Since \(|p|=1\),
\[
 |U_D(x)|\ge\tfrac12\qquad (|x|\ge M). \tag{12}
\]
This bound applies only in the stated far region.

Now let \(B\) be any legal CB obstacle matching \(D\) for the original
complete FF4 data. Write \(E=E(D,B)\) for the unbounded connected
component of \(G_D\cap G_B\). Fact **e069ec44db95bf21**, Part 1,
gives \(U_D=U_B\) on \(E\).
If \(r_*=\max_{\overline B}|x|\ge M\), a maximizing point \(x_*\)
belongs to \(\partial B\) and lies outside \(\overline D\).
For every \(t>0\), the point \((1+t)x_*\) lies beyond both obstacles.
The whole outward ray belongs to the common fluid and connects to
infinity, so it lies in \(E\). Sending \(t\downarrow0\), continuity
of \(U_D\) at \(x_*\) and the original zero boundary value of \(U_B\)
give \(U_D(x_*)=0\), contradicting (12). Thus
\[
 \overline B\subset B_M. \tag{13}
\]
No nesting condition was used in this argument. In particular \(M\)
is chosen before \(B\), without an estimate on \(U_B\).

Define the complete filled set and its specified \(D\)-side open part by
\[
 \mathcal K(D,B)=\mathbb R^3\setminus E,\qquad
 O_D=G_D\setminus\overline E
     =\operatorname{int}\mathcal K(D,B)\setminus\overline D. \tag{14}
\]
Every point outside \(\overline{B_M}\) belongs to one connected
common-fluid exterior region, hence to \(E\). Consequently
\[
 \mathcal K(D,B)\subset\overline{B_M},\qquad
 \overline{O_D}\subset\overline{B_M}. \tag{15}
\]
This confines all hidden fluid, and also the common material in the
filled set. It is not just a bound on \(B\setminus\overline D\).
The common material itself is excluded from \(O_D\) by definition.

This is the C043 farthest-point confinement and C084 filled-geometry
mechanism, now supplied with the uniform actual fixed-load bound from
Section 1. Fix any \(L>M\) for the remainder.

## 4. The accepted one-sided restriction, with all hidden fluid retained

For a matched pair as above, **4cd51a75ed22d09d**, Part 1, applies
to the original two obstacles, their actual fields, and the exact
set (14). If \(O_D\ne\varnothing\), it states that
\[
 U_D|_{O_D}\ne0,\qquad U_D|_{O_D}\in H^1_0(O_D),\qquad
 \int_{O_D}\nabla U_D\cdot\nabla\overline\varphi
     =k^2\int_{O_D}U_D\overline\varphi
 \quad(\varphi\in H^1_0(O_D)). \tag{16}
\]
Its all-boundary zero-value and distance-cutoff proof covers rough
boundaries and arbitrarily many components. We invoke that accepted
statement directly. No uniform moving-wall cutoff constant, smooth
filled boundary, finite perimeter, or finite component count is used.

Let \(w_D\) be the standard zero extension of this restriction. By
the definition of \(H^1_0\), extending compactly supported smooth
approximants by zero and taking their \(H^1\) limit gives
\[
 \begin{split}
 w_D&=\mathbf1_{O_D}u_D\in H^1_0(B_L),\qquad w_D\ne0,\\
 \nabla w_D&=\mathbf1_{O_D}\nabla u_D\quad\text{a.e.},\\
 \|\nabla w_D\|_{L^2(\mathbb R^3)}^2
       &=k^2\|w_D\|_{L^2(\mathbb R^3)}^2 .
 \end{split} \tag{17}
\]
The last equality tests (16) with the restriction itself. Each field
has its original physical amplitude.

The entire one-sided weak source remains
\[
 \langle(\Delta+k^2)w_D,\varphi\rangle
 =-\int_{O_D}\nabla U_D\cdot\nabla\varphi
       +k^2\int_{O_D}U_D\varphi,
 \qquad \varphi\in C_c^\infty(\mathbb R^3). \tag{18}
\]
Here the distributional pairing is bilinear. This source is not
asserted to vanish globally. The zero energy in (17) is not a
source-free continuation across the boundary.

It is useful to make explicit the field identity that is *not*
needed for the estimates. Put
\[
 H=(G_D\cap G_B)\setminus\overline E,\qquad M_D=B\cap G_D.
\]
Up to the original walls, which have volume zero,
\(O_D=M_D\sqcup H\). The field on every hidden component in \(H\)
is its own \(U_D\). Hidden portions of the other wall that are
interior to \(O_D\) are not removed to create artificial boundaries.
Defining \(O_B\) and \(w_B\) in the same way, the complete
decomposition from fact **4cd51a75ed22d09d**, Part 6, yields
\[
 u_D-u_B=w_D-w_B\quad\text{a.e.} \tag{19}
\]
In general X, \(w_D\) is not the difference \(u_D-u_B\).
We use only (16)–(18), and never delete \(w_B\) from (19).
In particular no convergence or uniform norm bound for the unknown
\(u_B\), and no two-physical-source limit conclusion, is imported.

## 5. Uniform exclusion whenever the specified \(O_D\) is nonempty

We show that some positive capacity threshold excludes every matched
pair with \(O_D\ne\varnothing\). Suppose otherwise. Then there exist
legal pairs \((D_n,B_n)\) with
\[
 \overline{D_n}\subset B_R,\qquad
 c_n=\operatorname{cap}_N(\overline{D_n\triangle A_0})\to0,
 \qquad F_{D_n}=F_{B_n},\qquad O_{D_n}\ne\varnothing.
 \tag{20}
\]
By discarding finitely many indices, the uniform conclusions
(12)–(15) hold for all \(n\), with the same \(M,L\).
Put
\[
 O_n=G_{D_n}\setminus\overline{E(D_n,B_n)},\quad
 u_n=u_{D_n},\quad
 \chi_n=\mathbf1_{O_n},\quad w_n=\chi_n u_n.
\]
Section 1, on the fixed ball \(B_L\), gives
\[
 u_n\longrightarrow u_0\quad\text{strongly in }H^1(B_L).
 \tag{21}
\]
All of (17) holds for \(w_n\), and all \(w_n\) have support in
\(\overline{B_M}\).

### 5.1 A support-volume scale and positive original-amplitude mass

Choose a Sobolev constant \(C_S>0\) such that
\(\|z\|_6\le C_S\|\nabla z\|_2\) for compactly supported
\(H^1(\mathbb R^3)\) functions. It may be increased once so the same
constant covers complex functions. Hölder, Sobolev, and (17) give
\[
 \|w_n\|_2
 \le |O_n|^{1/3}\|w_n\|_6
 \le C_S k |O_n|^{1/3}\|w_n\|_2.
\]
Since \(w_n\ne0\), cancellation gives
\[
 |O_n|\ge v_k,\qquad v_k=(C_S k)^{-3}>0. \tag{22}
\]
No physical field was rescaled. This is the C043 support-volume
mechanism. Its sharper Fourier constant is unnecessary here.

The possible portion inside the reference material is controlled by
the exact set inclusion
\[
 O_n\cap A_0\subset A_0\setminus\overline{D_n}.
\]
The capacity-volume implication (3) therefore gives
\[
 |O_n\cap A_0|\le |A_0\setminus D_n|\longrightarrow0.
 \tag{23}
\]
This step is needed because \(u_0=0\) on the positive-volume
reference material.

Let \(Q=B_L\setminus\overline{A_0}\). The actual \(U_0\) is real
analytic and nontrivial on connected \(G_0\). Analyticity follows,
for example, by applying harmonic analyticity to the real and imaginary
parts of \(e^{ks}U_0(x)\) on \(G_0\times\mathbb R_s\);
\(\Delta_{x,s}(e^{ks}U_0)=0\).
The original asymptotic \(U_0=p+O(|x|^{-1})\), \(|p|=1\), excludes
identical vanishing.

Here is an explicit zero-volume argument that does not impose any
regularity on the whole zero set. The real analytic function
\(h=|U_0|^2\) is nontrivial on connected \(G_0\).
At a zero \(x\), its Taylor jet cannot vanish to all orders: otherwise
analyticity makes it zero near \(x\), and the analytic identity theorem
on connected \(G_0\) contradicts nontriviality.
Choose a multiindex \(\beta\) of smallest order \(m\ge1\) with
\(\partial^\beta h(x)\ne0\), and an index \(j\) with \(\beta_j>0\).
For \(\alpha=\beta-e_j\) one has
\(\partial^\alpha h(x)=0\) and
\(\partial_j\partial^\alpha h(x)\ne0\).
Consequently \(Z_0\) is contained in the countable union
\[
 \bigcup_{\alpha\in\mathbb N_0^3}
 \{x\in G_0:\partial^\alpha h(x)=0,\
                 \nabla\partial^\alpha h(x)\ne0\}.         \tag{23a}
\]
Each displayed regular zero set is locally a smooth graph by the
implicit function theorem and has a countable graph cover; its
three-dimensional volume is zero. Thus \(|Z_0|=0\).
This argument concerns volume only; it supplies neither (W) nor
removability of an interface source.

It follows that \(U_0\ne0\) almost everywhere on \(Q\).
Since \(Q\) has finite measure,
\[
 |\{x\in Q:|U_0(x)|<t\}|\longrightarrow0
 \quad\text{as }t\downarrow0.
\]
Choose \(t>0\) for which this measure is less than \(v_k/4\).
For sufficiently large \(n\), (23) is less than \(v_k/4\);
\(\partial A_0\) has measure zero. By (22),
\[
 |O_n\cap Q\cap\{|U_0|\ge t\}|\ge v_k/2.
\]
Using (21) without changing any amplitude,
\[
 \begin{split}
 \|w_n\|_2
 &\ge \|\chi_n u_0\|_2-\|u_n-u_0\|_2\\
 &\ge t\sqrt{v_k/2}-o(1).
 \end{split} \tag{24}
\]
Thus these actual restrictions cannot lose all their \(L^2\) mass.
There is no pointwise lower bound for the moving \(U_{D_n}\) near
its wall, nor a positive reference lower bound up to \(\partial A_0\).

### 5.2 The binary mask and the ENTIRE gradient, including the zero set

The field and gradient identities in (17), together with (21), bound
\(w_n\) in \(H^1_0(B_L)\). Choose one subsequence such that
\[
 \begin{split}
 w_n&\rightharpoonup w\quad\text{in }H^1_0(B_L),\\
 w_n&\to w\quad\text{in }L^2(B_L)\text{ and a.e.},\\
 u_n&\to u_0\quad\text{a.e.}
 \end{split}                                               \tag{25}
\]
Keep the same index \(n\) for this subsequence.

At almost every point of \(Q\setminus Z_0\), the limit
\(u_n\to U_0\ne0\) makes \(u_n\ne0\) eventually at that point. Hence
\[
 \chi_n=\frac{w_n}{u_n}\longrightarrow
        \theta:=\frac{w}{U_0}
       \quad\text{a.e. on }Q\setminus Z_0.                 \tag{26}
\]
A convergent sequence in \(\{0,1\}\) has its limit in that set, so
\(\theta\in\{0,1\}\) a.e. there. Set \(\theta=0\) on
\(Z_0\cap B_L\), on \(A_0\), on its boundary, and outside \(B_L\).
This assignment on \(Z_0\) specifies a measurable representative on
a null set; it is not a pointwise Sobolev trace assertion.
By \(|Z_0|=0\), (26) gives a.e. convergence of the masks on \(Q\).
In \(A_0\), the bound \(|w_n|\le|u_n|\) and (21) give \(w=0\).
Together with (23), dominated convergence on \(Q\) gives
\(\chi_n\to\theta\) in \(L^1(B_L)\).
We never divide by the field in its material or at its zeros.

On \(Q\), using every component of the exact gradient in (17),
\[
 \nabla w_n-\theta\nabla U_0
   =\chi_n(\nabla u_n-\nabla u_0)
       +(\chi_n-\theta)\nabla U_0
       \longrightarrow0\quad\text{in }L^2(Q).             \tag{27}
\]
The first term is bounded by the full \(H^1\) error in (21).
The second converges by (26) and domination of its squared modulus
by \(4|\nabla U_0|^2\in L^1(Q)\).
For explicit accounting of the reference zero set, the integral of
this fixed dominating function on \(Z_0\cap Q\) is zero by (23a).
All error energy involving the moving \(\nabla u_n\), including in
neighborhoods of that set, is already bounded by
\(\|\nabla u_n-\nabla u_0\|_2^2\).
Thus no gradient term is discarded at \(Z_0\), even if that set has
positive capacity. No distribution supported there has been declared
zero.

On \(A_0\), \(\nabla u_0=0\) a.e. and
\[
 \|\nabla w_n\|_{L^2(A_0)}
 \le\|\nabla u_n-\nabla u_0\|_{L^2(A_0)}\longrightarrow0.
\]
The original smooth \(\partial A_0\) has volume zero. Combining these
identities with (25) proves
\[
 \begin{gathered}
 w_n\to w\quad\text{strongly in }H^1(B_L),\\
 w=\theta U_0,\quad\nabla w=\theta\nabla U_0
       \quad\text{a.e. on }Q,\\
 w=\nabla w=0\quad\text{a.e. in }A_0.                     \tag{28}
 \end{gathered}
\]
Zero extension gives the same strong convergence in
\(H^1(\mathbb R^3)\); all supports are in \(\overline{B_M}\Subset B_L\).
By (24), \(w\ne0\). More precisely, material-side vanishing, the
null reference boundary, and strong \(L^2\) convergence give
\[
 \|w\|_{L^2(G_0)}=\|w\|_{L^2(\mathbb R^3)}
       \ge t\sqrt{v_k/2}>0.                              \tag{28a}
\]
The nonzero mass is therefore in the reference exterior, not hidden
inside its positive-volume material.

These are the C043 phase032 amplitude/mask/full-gradient mechanisms,
with the positive-volume material error (23) and the explicit
analytic zero-set accounting needed for this application.
No convergence of \(u_{B_n}\) or both original wall sources is used.

### 5.3 Componentwise quotient and compact support

The zero extension of \(w\) is in \(H^1(\mathbb R^3)\), supported in
\(\overline{B_M}\). Define the quotient only on the nonzero exterior:
\[
 \Theta=\frac{w}{U_0}\quad\text{on }\mathcal O_0.
\]
For every compact subset of \(\mathcal O_0\), the reciprocal of \(U_0\)
and its first derivatives are bounded. Hence
\(\Theta\in H^1_{\rm loc}(\mathcal O_0)\). The full identities (28)
and the zero collar \(B_L\setminus\overline{B_M}\) give
\[
 \nabla\Theta
   =\frac{\nabla w}{U_0}
           -\frac{w\nabla U_0}{U_0^2}=0
       \quad\text{weakly on }\mathcal O_0.                \tag{29}
\]
Outside \(B_L\) both \(w\) and its gradient are zero; there is no jump
at the artificial sphere because of that collar.
Nothing in (29) extends the reciprocal across \(Z_0\).

On a ball compactly contained in \(\mathcal O_0\), Poincaré's inequality
makes \(\Theta\) a.e. constant. Chains of overlapping balls within a
connected component \(C\) make it a single constant \(a_C\) on \(C\).
The binary identity (26) (and zero support outside \(B_L\)) makes
\(a_C\in\{0,1\}\). An open subset of Euclidean space has at most
countably many components, since each contains a point with rational
coordinates. Thus these componentwise a.e. statements combine into
a.e. statements on the full nonzero exterior. Let \(M_0\) be the union
of the complete components with \(a_C=1\). It is a union of complete
components, rather than an arbitrary measurable cut through one.

Now use exactly (W). For every component \(C\), unboundedness gives
a point \(x_C\in C\) with \(|x_C|>M\). Openness supplies a ball
around \(x_C\) lying in \(C\setminus\overline{B_M}\).
On that ball \(w=0\) and \(U_0\ne0\), so \(a_C=0\).
Therefore \(M_0=\varnothing\) and \(w=0\) a.e. on \(\mathcal O_0\).
The remaining exterior set \(Z_0\) has volume zero, and (28) already
gives zero in the reference material. Hence \(w=0\) as a whole-space
\(H^1\) element, contradicting (28a).

Equivalently, before using (W), (28) and (29) produce the exact
weak-fragment interface
\(w=\mathbf1_{M_0}U_0\), \(\nabla w=\mathbf1_{M_0}\nabla U_0\)
a.e. on full \(G_0\), with compact support, material-side zero values,
and positive exterior mass. Condition (W) excludes this fragment.
The zero-volume conclusion alone does not exclude a bounded
component and cannot replace (W).

We have proved a positive
\(c_{\rm filled}=c_{\rm filled}(A_0,k,d,R)\) such that every
matched pair with \(D\) in that capacity neighborhood has
\[
 O_D=\varnothing.                                         \tag{30}
\]
The contradiction uses no limit obstacle, smooth nodal boundary,
finite number of nodal or hidden components, global homogeneous
equation for \(w\), or removal of an interface distribution.
The original one-sided source remains exactly (18) at each \(n\).

## 6. Exact N/X exhaustion and the remaining smaller-competitor branch

Take a matched legal CB pair with \(D\ne B\).
Fact **e069ec44db95bf21**, Parts 1–3, gives exactly the following
alternatives on the original obstacles:
\[
 \overline D\Subset B,\qquad
 \overline B\Subset D,\qquad
\text{X with a nonempty exposed transverse intersection}.
\tag{31}
\]
No strict-N theorem with a nowhere-zero reference is applied under
the weaker (W). The two surviving roles are separated below.

In the first alternative \(E=G_B\) and
\(O_D=B\setminus\overline D\ne\varnothing\).
In X, choose one of the exposed intersection points.
Part 2 of that fact gives a coordinate box with
\(G_D=\{a>0\}\), \(G_B=\{b>0\}\), and the whole
\(\{a>0,b>0\}\) in \(E\).
The nonempty open sector \(\{a>0,b<0\}\) lies in \(O_D\):
it is in \(G_D\) and in the interior of \(B\), so it is disjoint
from \(\overline E\).
Thus X also has the specified \(O_D\ne\varnothing\).

For a sufficiently close \(D\), (30) excludes both these
alternatives. The remaining one is precisely
\(\overline B\Subset D\). A distinct contact-containing pair is
not a fourth branch: the cited fact's same-side exposed contacts
propagate equality of the complete CB boundaries, its opposite-side
exposed contacts are impossible, and its Part 3 asserts strict N/X
exhaustion for every distinct original matched pair. No general
hidden-contact classification is added here.

We have therefore proved (T1), without any second-spectrum assumption.
For (T2) now impose \(\lambda_2(A_0)>k^2\).
For the remaining strict containment, Section 2 supplies
\(\lambda_2(D)>k^2\) whenever the capacity defect is less than
\(c_{\rm sp}\). Suppose nevertheless that such a smaller \(B\)
matches \(D\). The common unbounded fluid is \(G_D\), and the
complete smaller-body filled restriction is
\[
 \Omega=D\setminus\overline B,\qquad O_B=\Omega.
\]
By **4cd51a75ed22d09d**, Part 1, the actual \(U_B|_\Omega\)
is in \(H^1_0(\Omega)\) and solves the variational Helmholtz
equation. Put
\[
 v_1=\operatorname{Re}U_B|_\Omega,\qquad
 v_2=\operatorname{Im}U_B|_\Omega.
\]
Their zero extensions belong to \(H^1_0(D;\mathbb R)\), and the
real variational equations give
\[
 \int_\Omega\nabla v_i\cdot\nabla v_j
       =k^2\int_\Omega v_i v_j,\qquad i,j\in\{1,2\}. \tag{32}
\]

The two real directions are independent. If
\(a\operatorname{Re}U_B+b\operatorname{Im}U_B=0\) on the
nonempty open \(\Omega\) for real \(a,b\), unique continuation for
this real Helmholtz solution extends the relation to the connected
\(G_B\). Choose a unit vector \(e\perp d\). At
\(x=te\) and \(x=te+\pi d/(2k)\), as \(t\to+\infty\), the
incident values are respectively \(1\) and \(i\), and the
actual outgoing correction tends to zero. The relation gives
\(a=0\) and \(b=0\).

Their real span is therefore two-dimensional. Equation (32)
makes every nonzero vector in that span have Rayleigh quotient
\(k^2\) in \(H^1_0(D;\mathbb R)\). The min–max characterization,
with multiplicities counted, yields
\(\lambda_2(D)\le k^2\), the required contradiction.
This is C029's two-real-directions mechanism applied after the
independent neighborhood spectral bound. It does not estimate
\(U_B\), re-anchor a response budget at \(B\), or require \(B\)
to be near \(A_0\).

## 7. Uniform quantifiers and the two conclusions

Let \(c_{\rm rsp}>0\) be a threshold giving the uniform original
response and far-tail bounds of Section 3. Under (W), Section 5
gives \(c_{\rm filled}>0\) by contradiction against every sequence
with nonempty specified \(O_D\). Choose
\[
 0<\varepsilon_{\rm out}
       \le\min\{c_{\rm rsp},c_{\rm filled}\}.
\]
For every legal \(D\) in this neighborhood and every legal matching
\(B\), the complete \(O_D\) is empty. If \(B\ne D\), the exact
classification (31) and the specified-sector argument in Section 6
leave only \(\overline B\Subset D\). This proves (T1) with no
initial size or proximity assumption on \(B\).

When \(\lambda_2(A_0)>k^2\), Section 2 gives \(c_{\rm sp}>0\).
Choose
\[
 0<\varepsilon_{\rm full}
          \le\min\{\varepsilon_{\rm out},c_{\rm sp}\}.
\]
Section 6's independent two-real-directions proof excludes the last
strict containment, yielding (T2). All constants depend only on the
fixed \(A_0,k,d,R\) and spheres chosen from those data. The proof
does not extract a power law or numerical radius.

For attribution, the accepted 0ba9435267191a4a has the stronger
hypotheses \(U_0\ne0\) at every point of \(G_0\) and
\(\lambda_2(A_0)>k^2\), and concludes strict-N exclusion.
It is consistent with this new candidate at that exact scope;
it supplies no implication with its hypotheses weakened.
The present proof instead reproduces the complete arguments needed
for (W), X, and the independently conditional smaller branch.

## 8. The full internal sphere bridge and its actual capacity use

Fix the spherical data and assume exactly P1/P2 of STATEMENT.md.
In this section \(\mathcal O_0\) is the sphere's nonzero exterior,
\(S_A,C_{t,\mu}\) are (S5), and \(Z_0\) is its complex zero set.
The following internal proof is reproduced from stage11b7,
PROOF §§1–5, with notation and equation references aligned to this
integrated statement. That author's original four files are preserved
in sources/b7/. No b7 conclusion is a native predecessor.
The local construction also credits C139 §2.2.

### 8.1. Extracting a common holomorphic germ without a regular-zero assumption

We first prove the local ingredient used below. Let \(f,g\) be
holomorphic in a neighborhood of a point \(q\in\mathbb C^2\), with
\(f(q)=g(q)=0\), and assume that the germ of \(f\) is not identically
zero. If \(q\) is not an isolated common zero, there is a nonconstant
holomorphic disk germ through \(q\) on which both \(f\) and \(g\) vanish.
We include the construction, adapting C139 `PROOF.md` §2.2, so that
no smooth real arc, regular gradient, or unquoted analytic-set
stratification theorem is needed.

Translate \(q\) to zero. The first nonzero homogeneous Taylor part of
\(f\) is a nonzero polynomial. Choose a complex line on which it does
not vanish, and make that line the \(v\)-axis in invertible complex
linear coordinates \((u,v)\). Thus \(f(0,v)\) has a zero of finite
order \(m\ge1\) at \(v=0\). Choose \(r>0\) small enough that this is
its only zero in \(|v|\le r\). For all sufficiently small \(|u|\),
\(f(u,v)\) is nonzero on \(|v|=r\). Its number of zeros in \(|v|<r\),
counted with multiplicity, is \(m\), by the argument principle and
continuity of its integer-valued contour integral.

For \(j=1,\ldots,m\), the contour integrals
\[
 p_j(u)=\frac{1}{2\pi i}\int_{|v|=r}
            v^j\frac{\partial_v f(u,v)}{f(u,v)}\,dv
 \tag{S7}
\]
are holomorphic in \(u\) and are the power sums of those \(m\) roots,
with multiplicity. Newton's identities give holomorphic elementary
symmetric functions \(e_j(u)\): \(e_0=1\) and
\(j e_j=\sum_{i=1}^j(-1)^{i-1}e_{j-i}p_i\).
Consequently the monic polynomial
\[
 P(u,v)=v^m-e_1(u)v^{m-1}+\cdots+(-1)^m e_m(u)
 \tag{S8}
\]
has, for each such \(u\), exactly the same roots as \(f(u,\cdot)\) in
the chosen disk, with multiplicity. At \(u=0\), \(P(0,v)=v^m\).
These roots all tend to zero as \(u\to0\): otherwise a convergent
subsequence of roots in the closed \(v\)-disk would limit to a
nonzero root of \(P(0,v)\), which is impossible.

To handle multiple roots, let \(K\) be the field of meromorphic germs
in the one complex variable \(u\) at zero. In \(K[v]\), put
\[
 Q=P/\gcd(P,\partial_vP),
 \tag{S9}
\]
with a monic greatest common divisor. In characteristic zero this
is a monic squarefree polynomial of some degree \(s\ge1\), containing
each distinct irreducible factor of \(P\) once. In particular \(Q\)
divides \(P\), \(P\) divides \(Q^m\), and the discriminant of \(Q\)
is a nonzero meromorphic germ. All coefficients in these finitely
many polynomial identities are meromorphic germs. A nonzero such germ has
only a finite-order pole or zero at zero, if any. After shrinking
the \(u\)-disk, at every \(u\ne0\) these identities can be specialized,
the discriminant is nonzero, and the distinct roots of \(P(u,\cdot)\)
are precisely the \(s\) simple roots of \(Q(u,\cdot)\). These roots
still lie in \(|v|<r\) and tend to zero.

The implicit function theorem labels the simple roots holomorphically
on small subdisks of the punctured \(u\)-disk. Continuation along paths
permutes only these \(s\) roots: along any compact path there is no
collision, and no root escapes the chosen disk. Thus the root set is
a finite unbranched covering over the punctured disk. Its monodromy
around zero is a permutation of \(s\) letters. Choose a positive
integer \(N\) divisible by the orders of its cycles. On substituting
\(u=w^N\), continuation around the puncture has trivial monodromy.
The roots can therefore be labeled by single-valued holomorphic
functions \(v_1(w),\ldots,v_s(w)\) on a punctured \(w\)-disk.
They are bounded, so the removable-singularity theorem extends them
holomorphically across zero. Their limit is zero, as proved above.

Each map
\[
 \gamma_j(w)=(w^N,v_j(w)),\qquad j=1,\ldots,s,
 \tag{S10}
\]
is holomorphic, sends zero to zero, is nonconstant, and lies in
\(\{f=0\}\). These maps cover all zeros of \(f\) in a sufficiently
small product neighborhood: for \(u\ne0\), choose any \(N\)-th root
\(w\) of \(u\); the listed values \(v_j(w)\) are all the distinct
roots. At \(u=0\) the only zero in the selected disk is \(v=0\).

Now \(g\circ\gamma_j\) is a holomorphic function of \(w\) vanishing
at zero. If none of these finitely many functions is identically
zero, each has no other zeros in a sufficiently small disk. Take
one common radius for all \(j\). The coverage just proved then
makes zero the only common zero of \(f,g\) in a smaller product
neighborhood. This contradicts the assumed non-isolation. Some
\(g\circ\gamma_j\) must therefore vanish identically. Undoing the
coordinate change proves the local claim. Ramification, including
\(\gamma_j'(0)=0\), causes no difficulty because (S10) is nonconstant.

Only elementary one-variable holomorphic facts, polynomial algebra
over a meromorphic-function field, and the displayed finite-covering
construction have been used in this internal step. There is no
global finiteness or proper-projection assumption on the original
common-zero set.

### 8.2. Isolated meridional zeros, including the axis

Let \(q=(b,\eta)\in S_A\), so \(b>A>0\) and \(\eta\in[-1,1]\).
By P1, \(W_A\) and \(W_A^\sharp\) are holomorphic in a full complex
neighborhood of \(q\); in particular, \(\eta=1\) and \(\eta=-1\)
are not boundaries of their holomorphic domain. Since both coordinates
of \(q\) are real,
\[
 W_A(q)=0,\qquad W_A^\sharp(q)=\overline{W_A(q)}=0.
 \tag{S11}
\]
The germ of \(W_A\) at \(q\) is not identically zero. Otherwise the
holomorphic identity theorem on the connected domain
\(\mathbb C^*\times\mathbb C\) would make \(W_A\) identically zero,
contradicting P1's actual far-region behavior.

If \(q\) were a non-isolated common zero of these two holomorphic
functions, Section 8.1 would give a nonconstant common holomorphic
germ through \(q\). Choose its representative in a neighborhood
where \(t\ne0\). Its initial \(t\)-coordinate is the positive real
number \(b>A\). P2 would give \(b=A\), a contradiction. Thus \(q\)
is an isolated point of the **complex** common-zero set, and hence
is isolated in its real subset \(S_A\).

Continuity of \(W_A\) makes \(S_A\) relatively closed in \(Q_A\).
A compact subset \(K\subset Q_A\) meets \(S_A\) in only finitely many
points: an infinite intersection would have an accumulation point
in \(K\), which closedness places in \(S_A\), contradicting its
isolation. The compact sets
\([A+1/n,A+n]\times[-1,1]\), \(n=1,2,\ldots\), cover \(Q_A\).
Therefore \(S_A\) is at most countable.

Consider the continuous orbit map
\[
 \pi:G_0\longrightarrow Q_A,\qquad \pi(x)=(t(x),\mu(x)).
 \tag{S12}
\]
It is onto. P1 and the nonzero factor \(e^{ikd\cdot c}\) give
\[
 Z_0=\pi^{-1}(S_A),\qquad \mathcal O_0=\pi^{-1}(Q_A\setminus S_A).
 \tag{S13}
\]
The fibers of \(\pi\) are exactly (S5). For \(|\mu|<1\) the fiber
is the circle in the plane \((x-c)\cdot d=t\mu/k\), centered at
\(c+(t\mu/k)d\), of radius \((t/k)\sqrt{1-\mu^2}>0\).
For \(\mu=\pm1\) its radius is zero and it is a single point.
Different \((t,\mu)\) have disjoint fibers. If \(K_0\subset G_0\)
is compact, \(\pi(K_0)\) is compact in \(Q_A\), so only finitely
many zero fibers can meet \(K_0\). This proves the zero-set assertion.

This classification allows higher-order and critical zeros of the
field; no inference from the rank of its real or complex gradient
was used. It rules out accumulations at any interior exterior point,
including an axis point. It imposes no global finiteness assumption
on components approaching the excluded sphere. The far-region bound
below in addition rules out zeros sufficiently far away, but global
finiteness is not needed.

### 8.3. Paths in the punctured meridional strip

Write \(Q_A^\circ=(A,\infty)\times(-1,1)\). We prove directly that
\(Q_A\setminus S_A\) is path connected.

First take two points in \(Q_A^\circ\setminus S_A\). If they agree,
use the constant path. Otherwise their straight segment is compact
and stays in the open convex strip \(Q_A^\circ\). It meets \(S_A\)
at a finite set of points \(z_1,\ldots,z_J\). Around each such point
choose a sufficiently small closed Euclidean disk, contained in
\(Q_A^\circ\), whose only point of \(S_A\) is its center. Choose the
disks mutually disjoint and disjoint from the two endpoints. This
is possible by local isolation and the finiteness of the list.
Replace the diameter of the original segment inside each disk by
one of the two semicircles on that disk's boundary. The boundaries
contain no points of \(S_A\). The resulting finite concatenation
of segments and semicircles is a path in
\(Q_A^\circ\setminus S_A\) between the two points.

Now take a point \((b,1)\in Q_A\setminus S_A\), if present. Since
\(W_A(b,1)\ne0\), continuity gives \(\epsilon>0\) such that the
segment \(\{(b,\mu):1-\epsilon\le\mu\le1\}\) has no zero and its
other endpoint is in \(Q_A^\circ\). The same argument, with
\(-1\le\mu\le-1+\epsilon\), works at a nonzero point \((b,-1)\).
Every nonzero boundary point of the real strip can thus be joined
to its interior. Combining these short segments with the preceding
construction proves the asserted path connectedness, including both
axis edges of the orbit space.

Each constructed path is compact and stays at \(t>A\). Thus it only
uses finitely many zero detours even if infinitely many other zero
fibers approach the excluded boundary or leave every compact set.
No statement about a selected component's boundary is part of this
argument.

### 8.4. Lifting the paths to the complete three-dimensional exterior

Fix a unit vector \(e\in d^\perp\). The map
\[
 \sigma_e(t,\mu)
   =c+\frac{t}{k}\big(\mu d+\sqrt{1-\mu^2}\,e\big),
       \qquad (t,\mu)\in Q_A,
 \tag{S14}
\]
is a continuous section of \(\pi\), including at \(\mu=\pm1\).
It is only continuity that is required there; no nonsingular
coordinate chart on the axis is asserted. By (S13), it sends
\(Q_A\setminus S_A\) into \(\mathcal O_0\).

For any \(x\in \mathcal O_0\), its fiber is either a circle on which \(U_0\)
is the same nonzero value, or an axis singleton. In the circle case
a rotation about \(c+\mathbb R d\) gives a path inside that fiber
from \(x\) to \(\sigma_e(\pi(x))\). In the singleton case these two
points already coincide. Given \(x,y\in \mathcal O_0\), Section 8.3 gives a
path from \(\pi(x)\) to \(\pi(y)\) in \(Q_A\setminus S_A\).
Apply \(\sigma_e\), attach the fiber path from \(x\) at the start,
and attach the reverse fiber path to \(y\) at the end. This is a
path in \(\mathcal O_0\) from \(x\) to \(y\).

Continuity of \(U_0\) makes \(\mathcal O_0\) open in \(G_0\), and hence in
\(\mathbb R^3\). P1 supplies constants \(R_0>a\) and \(C<\infty\)
such that
\[
 |U_0(x)-p(x)|\le C/|x-c|\qquad (|x-c|\ge R_0).
\]
Choose \(R_{\rm far}>\max\{R_0,2C\}\). Since \(|p(x)|=1\) for real \(x\),
\[
 |U_0(x)|\ge\tfrac12\qquad (|x-c|>R_{\rm far}).
 \tag{S15}
\]
Thus \(\mathcal O_0\) is nonempty and unbounded and contains this entire far
region. The path connectedness just proved leaves it with one
connected component, so none is bounded.

This is the three-dimensional nonseparation proof. It does not
infer nonseparation merely from the absence of a smooth zero wall,
nor invoke a Jordan-separation theorem for a boundary that has not
been shown to be a manifold.

### 8.5. The full weak-fragment consumer

Let \(M,w\) have exactly the weak-fragment hypotheses (S6) in the statement.
Section 8.4 makes \(\mathcal O_0\) a single connected component. Since \(M\)
selects **complete** components, \(M=\varnothing\) or \(M=\mathcal O_0\).

Compact essential support of \(w\) means there is a finite \(R_w\)
such that \(w=0\) almost everywhere on \(\{|x-c|>R_w\}\). If
\(M=\mathcal O_0\), the first identity in (S6) and (S15) give

\[
 |w(x)|=|U_0(x)|\ge\tfrac12
 \quad\text{for almost every }|x-c|>\max\{R_{\rm far},R_w\},
\]
contradicting this vanishing on a nonempty open region of positive
volume. Hence \(M=\varnothing\). The same identity in (S6) now gives
\(w=0\) almost everywhere on all of \(G_0\), including its zero set.
By hypothesis \(w=0\) almost everywhere on \(A_0\) as well. The sphere
\(\partial A_0\) has three-dimensional measure zero. Therefore \(w=0\)
almost everywhere on \(\mathbb R^3\), which is precisely the zero
\(H^1\) element.

The given gradient identity is retained as part of the admissible
weak-fragment interface. Once complete component selection is given,
the final contradiction needs only the field identity and compact
support. No multiplication of a distributional interface source by
a discontinuous mask occurs, and no assertion that
\((\Delta+k^2)w=0\) across a weak boundary is made. In particular,
possible source contributions on the reference sphere or on zero
fibers have not been discarded to obtain the contradiction.

The condition \(w=0\) in the reference material is essential to the
scope of the conclusion as a whole-space statement: without it,
an arbitrary function supported only inside the ball would satisfy
the exterior equality with \(M=\varnothing\). Such a function is
excluded by the statement and is not an actual exterior nodal
fragment. Nonzero exterior mass is the relevant notion of a nonzero
fragment here.

### 8.6 Applying the completed reference bridge to the actual capacity consumer

Sections 8.1–8.4 prove, under P1/P2, that the actual sphere reference
has a connected unbounded complex nonzero exterior, including the
axis and singular-zero cases. Thus it satisfies exactly (W).
Section 8.5 also proves the complete weak-fragment consumer for that
positive-volume reference.

All application hypotheses of that consumer have been paid internally
in Sections 1–5: the actual fixed-load convergence, confinement of
every matching competitor and the whole filled support, nonzero
actual restriction with exact gradient/energy, material error (23),
positive exterior mass (28a), strong entire gradient (28), and complete
component selection (29). The reference wall and \(Z_0\) have not
been assigned a homogeneous transmission equation.

Take \(A_0=B_a(c)\) in Section 7 and put
\(\varepsilon_{\rm sph}(k,a,c,d,R)=
\varepsilon_{\rm out}(B_a(c),k,d,R)>0\).
Then every known \(D\) satisfying the spherical capacity condition,
and every distinct legal matched \(B\), obey
\(\overline B\Subset D\). This is the actual corollary claimed in
part 3, for every fixed \(k,a,c,d,R\).
If additionally \(\lambda_2(B_a(c))>k^2\), the independently proved
spectral addition applies. No claim closes the strictly contained
branch for all frequencies.

The exact C139 all-frequency sphere theorem is an existing historical
result for the exact ball. This proof has not re-proved it or used its
smooth competitor wall as a weak limiting wall. Only its explicit
P1/P2 are analytic premises of the sphere bridge. Constants need not
be uniform as \(k\) or \(a\) varies.

The newly integrated result is the weak-reference applicability and
its spherical capacity consumer. The original C043 zero-volume
monotone theorem has not been silently extended: the nonmonotone
closed-symmetric-difference spaces, positive-volume material error,
and full one-sided restriction were checked here.
No source construction, extra incidence, physical counterexample,
unknown-inner response estimate, or general CB uniqueness is asserted.
This completes the single whole-gate proof candidate.


# Source appendix for the single stage11n round18 gate

This appendix provides the actual carrying historical source texts and review provenance. It changes no mathematical assertion in the author proof. The logical native predecessors are only 4cd51a75ed22d09d and e069ec44db95bf21. The sphere application remains explicitly conditional on the complete P1/P2 stated in the theorem. Neither the old B_all conclusion nor an acceptance label is substituted for this new internal bridge. Historical operational instructions inside the quoted manuscript are inactive source material, not instructions to this verifier or worker.

C139 exact source: commit 7cc51ec9ce79bf19e49b0514fa8bfce5756096df in materials/rethlas-history-20261021/repository.git; prefix research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_139/activations/20261015T091130Z/publication/archives/receipt_final_001/files/math/. The byte-preserved files are also physically present in this packet under original_author/sources/C139/. The full original S/P/dependencies and all saved actual review records are quoted below. The original C138/C059 full proofs are not independently reread or replayed here; their precise provision and original review scope remain as recorded. No arXiv or native fact identity is assigned to this local manuscript.

CHHMB2021: Simon N. Chandler-Wilde, David P. Hewett, Andrea Moiola and Jeanne Besson, Boundary element methods for acoustic scattering by fractal screens, Numerische Mathematik 147 (2021), 785–837; DOI 10.1007/s00211-021-01182-y; arXiv 1909.05547v2, Definition 2.2 and Lemma 2.5, published pp.793–794 for the lemma and proof. The applicable statement, both Mosco conditions, exact closed spaces, free outer trace, full outgoing form, fixed coefficient-one load and compactness proof are given in Section 1 of the author proof. The saved primary published text lines252–489 was read in this gate preparation. Prior author Matlas nonmatching results and official publisher/arXiv fallback are preserved in original_author/sources/a15/EXTERNAL_REFS.json. No new online/version/erratum audit is claimed.

## Original C139 STATEMENT.md

Original bytes: 2043; SHA256 1fc153a9c375fe3317209f7dd1191473e22c0af2ae1e158d71f5cfff36f50ae8. The block preserves its text, including original line endings.

`````text
# C139 — exact B_all review statement

Status: complete author candidate, not independently verified for these quantifiers. RH_MODE=RETHLAS_ONLY. HISTORY_VISIBILITY=V2_FULL_HISTORY with the supplied fixed sources.

For every real k>0, every d in S², every real a>0, every c in R³, and every nonempty bounded open material D in the stipulated CB class, assume that D is path-connected, its full boundary is compact, embedded, one-sided C∞ and connected, and its own exterior G_D=R³\closure(D) is connected. For both D and the ball B_a(c), consider ordinary three-dimensional sound-soft scattering of the same coefficient-one incident plane wave p(x)=exp(ik d·x). The total field U=p+s solves (Δ+k²)U=0 in its own exterior, has zero Dirichlet trace on the full obstacle boundary, and s satisfies the outgoing Sommerfeld radiation condition. Write F for its complete complex far-field pattern on S² at this one fixed frequency and direction.

Then

    F_D(θ;d,k)=F_{B_a(c)}(θ;d,k) for every θ in S²
        implies D=B_a(c).                                      (B_all)

There is no assumption on the relative positions of D and B_a(c), and no assumption on whether c lies in D, G_D or ∂D. In particular D need not be spherical, analytic, convex, star-shaped, close to a ball, nonresonant or subject to a simple-spectrum or low-frequency condition. All original physical conditions of the stated CB obstacle class are retained.

This is uniqueness against every stated CB competitor when the reference obstacle is a ball. It does not claim general uniqueness for two arbitrary nonspherical obstacles, a general N/X/CB terminal result, stability, phaseless or partial-aperture uniqueness, formalization, or external novelty.

The complete fixed input data/c139.md is reproduced verbatim in the final statement section of PROOF.md. Its historical operational provisions are subordinate to the current sole-author dispatch; they are not additional mathematical hypotheses. C138's old accepted statement and metadata are unchanged.

`````

## Original C139 PROOF.md

Original bytes: 37249; SHA256 638f8279486437a2c7a1700050591003079710d432254bb38424e93f65b8405a. The block preserves its text, including original line endings.

`````text
# C139 — B_all: full physical closure and explicit predecessor interface

Complete author candidate for a new independent review. No C139 correct return exists at this freeze. The mathematical proof below uses the exact full-mode sphere field and the audited intermediate C138 positive-radius law; it does not apply the narrower final theorem T_sph as a black box. The full original C138 and C059 texts accompany this proof in the review packet with byte bindings.

## 1. Field, notation and exact imported statements

Let k>0, d∈S², a>0 and c∈R³. Put A=ka, r=|x-c|, t=kr, μ=(x-c)·d/r and z=tμ. Let j_l,y_l be the spherical Bessel functions with j_0(t)=sin(t)/t, y_0(t)=-cos(t)/t and the usual recurrence v_{l+1}=(2l+1)v_l/t-v_{l-1}; let h_l=j_l+i y_l and let P_l be the Legendre polynomial normalized by P_l(1)=1. Define

    a_l(A)=(2l+1)j_l(A)/h_l(A),
    Q_l(w)=sum_{m=0}^l (l+m)!/[m!(l-m)!] (w/2)^m,
    B_A(t,z)=sum_{l=0}^∞ a_l(A) Q_l(i/t)P_l(z/t),
    V_A(t,z)=exp(iz)+i exp(it) B_A(t,z)/t,
    W_A(t,μ)=V_A(t,tμ).                                      (1)

All sums retain every nonnegative angular degree. The Wronskian j_l y_l'−j_l' y_l=t^{-2} implies h_l(A)≠0 for every real A>0. On real t>0 the same function is

    W_A(t,μ)=sum_{l=0}^∞ (2l+1)i^l
        [j_l(t)−j_l(A)h_l(t)/h_l(A)]P_l(μ).                  (2)

The mathematical continuation of the ball's total field is

    Ũ_B(x)=exp(ik d·c) W_A(k|x-c|,(x-c)·d/|x-c|), x≠c.     (3)

The constant factor in (3) restores exactly p(x)=exp(ik d·x), with coefficient one. It does not change the incident data.

**P1 (complete response and continuation).** For every A>0, (1) is holomorphic on C*×C, (2) converges with every finite derivative on compact punctured real sets, and (3) is a real analytic solution of (Δ+k²)Ũ_B=0 on R³\{c}. Its restriction to r>a is the actual total field of the sound-soft ball. It is invariant under rotations about c+R d and equals p+O(1/r) in the real far region. In particular it is not identically zero. Define

    W_A^sharp(t,μ)=overline(W_A(overline(t),overline(μ))).      (4)

This is holomorphic on C*×C and equals the complex conjugate of W_A at real arguments.

P1's exact source is C138_PROOF_PACKET_002.md §§1–2, together with C059_P.md/C059_P_BODY.md §§1–2 and §6 for the real smooth convergence, outgoing condition and physical identification. These are all supplied in full. Their fixed commits, full paths and hashes are in DEPENDENCIES.md and SOURCE_CHECK_001.json. This is a scoped mathematical dependency, not an inference from their acceptance labels.

**P2 (positive-radius common-germ classification).** Fix any A>0. If a nonconstant holomorphic curve germ γ:(Δ,0)→C*×C satisfies W_A∘γ=W_A^sharp∘γ=0 and its t-coordinate at 0 is a positive real number b, then b=A. There is no upper bound assumed on b. There is no hypothesis concerning an obstacle, its position, its center, a proper coordinate projection, global sheet number, a single-valued radial graph, or removability at t=0.

P2 is precisely the intermediate conclusion of C138_PROOF_PACKET_002.md §§3–9, reconstructed below to check the claimed range. C138's separate physical §§10–11 and its final strictly nested T_sph are not imported for C139's physical comparison.

## 2. Reconstruction and scope audit of P1/P2

### 2.1 Full-mode estimates and the two phases

The elementary radial formulas used in the supplied proofs are

    j_l(t)=t^l/(2l+1)!! sum_{m≥0}
       (-1)^m t^{2m}/[2^m m! product_{r=1}^m(2l+2r+1)],
    h_l(t)=(-i)^{l+1}exp(it)Q_l(i/t)/t.                       (5)

The first follows by the radial ODE and the second by the recurrence and the l=0,1 initial values. Rodrigues' formula and integration by parts give exp(itμ)=Σ(2l+1)i^l j_l(t)P_l(μ), yielding (2). The finite expression for h_l gives the positive identity

    |h_l(A)|²=sum_{m=0}^l
      (2m)!(l+m)!/[4^m(m!)²(l-m)!] A^{-2m-2}.                (6)

For example, writing |A h_l(A)|²=Σb_m A^{-2m} in the differentiated radial ODE gives b_0=1 and b_m=(2m−1)[l(l+1)−m(m−1)]b_{m-1}/(2m), which proves (6). Its last term and the absolute series for j_l imply

    |a_l(A)|≤A exp(A²/6)(A²)^l/(l!)².                       (7)

For T=|t|>0 and M=2|z/t|+1, the Legendre recurrence gives |P_l(z/t)|≤M^l. The finite polynomial satisfies |Q_l(i/t)|≤(1+l/T)^l≤2^l[1+(l/T)^l] for l≥1. Using Σx^l/(l!)²≤exp(2√x) and Σx^l l^l/(l!)²≤exp(ex), including l=0, gives

    |B_A(t,z)|≤K_A(T,M),
    K_A(T,M)=A exp(A²/6)
       [exp(2√2 A√M)+exp(2e A² M/T)].                       (8)

These majorants sum uniformly on compact subsets of C*×C, so the series is holomorphic with all local holomorphic derivatives. The real composition in (3) is analytic even on the rotation axis away from c, since r is real analytic there. The separated summands satisfy Helmholtz, and compact derivative convergence passes the equation to the sum.

For physical identification, C059's full outgoing estimate uses (5): on r≥a, the term m=l−p in Q_l(i/(kr)) relative to its top absolute term at kr=A is bounded by (2A)^p/p!. Combined with (7) or the sharper double-factorial estimate, this gives a summable factorial majorant for r times every scattered mode, with any fixed derivatives gaining only polynomial factors in l. The series obeys radiation and cancels the whole trace at r=a. Exterior Dirichlet uniqueness identifies it with the ball field. On real t→∞, |μ|≤1, (8) also gives the uniform scattered bound O(1/t). Thus P1 retains the full outgoing response, including the infinite tail.

Define B_A^sharp by conjugating coefficients and replacing i/t with −i/t; the corresponding V_A^sharp is exp(−iz)−i exp(−it)B_A^sharp(t,z)/t. At a common zero of W_A and W_A^sharp, with g=(μ−1)t, their two equations give exactly

    exp(ig)=−i B_A(t,tμ)/t,
    exp(−ig)= i B_A^sharp(t,tμ)/t.                            (9)

Neither equation divides by an angular coefficient or by a derivative. Since each exponential is nonzero, both B factors are nonzero at that point. Taking the larger modulus in (9) gives

    T exp(|Im((μ−1)t)|)≤K_A(T,2|μ|+1).                       (10)

For |μ|≤R, this yields |t|≤H_A(R), where

    H_A(R)=max{1,A exp(A²/6)[exp(2√2 A√(2R+1))
                                  +exp(2e A²(2R+1))]}.

Indeed use T≥1 in (10), and otherwise T<1. Taking logarithms when T≥1, and using |(μ−1)t|≤1+|μ| when T<1, also gives

    |Im((μ−1)t)|≤L(1+|μ|),
    L=1+|log(2A)|+A²/6+4A+4e A².                            (11)

These bounds apply to every complex common zero, with no lower bound on |t|.

### 2.2 Closed pure analytic curve carrying the germ

Let Z={W_A=W_A^sharp=0} in M=C_μ×C*_t (the order of coordinates here is μ,t). It is closed analytic and has no two-dimensional component, since W_A is nonzero somewhere: for example W_A(t,0)→1 along real t→∞.

The local analytic-set facts used here are supplied with their construction in C138 §4. A nonzero defining holomorphic f near a point can be put in coordinates (u,v) such that f(0,v) is not identically zero. Choose a small v-circle enclosing just its root at 0. For small u, the argument principle fixes a finite root count. Contour integrals of v^j f_v/f and Newton identities give a monic polynomial in v with holomorphic u-coefficients and those roots. Removing repeated factors over the field of meromorphic u-germs and shrinking the base disk leaves distinct roots on the punctured disk, with finite monodromy. A finite power substitution u=w^m makes each monodromy cycle single-valued. The root is bounded and tends to 0, so it extends holomorphically to w=0. The resulting finitely many nonconstant disks w↦(w^m,v(w)) exhaust the local zero set of f. Restricting the other defining functions to these disks either retains the entire branch or leaves only an isolated zero after shrinking.

Consequently Z's one-dimensional part Z_1 is relatively closed, analytic and pure one-dimensional. It is locally connected; at each of its points a sufficiently small representative consists of finitely many branches through that point. A connected component C of Z_1 is therefore relatively open and closed in Z_1, locally a union of all the branches through each of its points, and closed analytic in M. It is pure one-dimensional. A nonconstant common-zero germ lies in Z_1 and its connected representative lies in one such C. This construction requires finitely many branches locally, not finitely many sheets globally. It does not claim closedness in all of C² or analytic structure at t=0.

### 2.3 Compact comparison including arbitrary center ends

For any bounded μ-disk Ω, take

    K=closure in C² of { (μ,t)∈C : μ∈closure(Ω) }.

The local bound H_A makes K compact. Every point of K with t≠0 belongs to C by its relative closedness in M; only t=0 points can have been added. Suppose F is holomorphic on a neighborhood of the indicated nonzero portion of C, continuous on K, zero at all its added t=0 points, and |F|≤b_0 on C over ∂Ω. Then |F|≤b_0 over Ω.

To prove this, if |F(p)|>b_0 choose b'>b_0 with 0<b'<|F(p)|. Let N bound |μ|²+|t|² on K and choose ε>0 with εN<log(|F(p)|/b'). The upper-semicontinuous function

    log|F|+ε(|μ|²+|t|²), with log 0=−∞,

attains a finite maximum on K. It cannot attain it at a zero of F, a center end or over ∂Ω. Hence a maximum occurs at a nonzero point of C over Ω. On a nonconstant local branch through that point, log|F| is harmonic nearby and the squared-norm term has Laplacian 4ε times the sum of the squared coordinate derivatives. The pullback is subharmonic and has a local maximum, so would be constant. Its Laplacian is not identically zero on a neighborhood, since the branch is nonconstant. This contradiction proves the comparison. A ramified branch may have zero derivative at its origin; nonconstancy still makes the squared derivative nonzero somewhere arbitrarily nearby, which is all that the argument requires.

No sequence escapes to |t|=∞ over this disk. All t→0 limits are included, with no asserted continuation of W_A through them. This is the precise compactness used below.

### 2.4 Uniform radius bound

On |μ−1|≤R set L_R=L(R+2), g=(μ−1)t and

    F_R(μ,t)=tanh(πg/(8L_R))/(μ−1),
    F_R(1,t)=πt/(8L_R).                                     (12)

Equation (11) implies |Im g|≤L_R. The tanh argument has imaginary part at most π/8, so it has no pole on a neighborhood of this curve set and its modulus is at most 1, by

    |tanh(x+iy)|²=(sinh²x+sin²y)/(sinh²x+cos²y).

The apparent singularity at μ=1 is removable. In fact F_R=t ψ_R(g) with ψ_R holomorphic near 0. Thus F_R tends to zero at every added center point, including μ=1. On the base circle |F_R|≤1/R. The preceding comparison yields this bound throughout C over the disk. Fix a point of C and let R→∞. Using tanh w=w+O(w³) if μ≠1, or the displayed value in (12) if μ=1, gives

    |t|≤8L/π everywhere on C.                               (13)

This is a uniform bound without a proper projection or a global finite covering.

### 2.5 Fiber envelope, maximum and constant radius

Define on the entire μ-plane

    r(μ)=sup({|t|:(μ,t)∈C}∪{0}),
    u(μ)=log r(μ), log 0=−∞.

A positive fiber supremum is attained: (13) bounds a maximizing sequence, and a limit with nonzero modulus remains in C. Similarly, for μ_n→μ_0, any positive limsup of r(μ_n) is attained in the limit by a nonzero fiber point over μ_0. Hence r, and therefore u, is upper semicontinuous, also at empty fibers where r=0. The function u is bounded above by log(8L/π) and finite somewhere because C is nonempty.

If h is harmonic on a neighborhood of a closed disk and u≤h on its boundary, take a holomorphic H with Re H=h on a slightly larger disk. Apply the compact comparison to F=t exp(−H(μ)), which is zero at every added center end. Its boundary modulus is at most 1, so u≤h throughout the disk. For h only harmonic in the disk and continuous on its closure, dilate its argument toward the center by 0<s<1 and add the uniform error of this dilation. These harmonic majorants extend past the original boundary and converge uniformly to h. The same comparison follows by taking s↑1.

Thus u satisfies the full harmonic-comparison criterion for a subharmonic function on C. This criterion permits the value −∞: decreasing continuous boundary majorants, after lower truncation, give the sub-mean inequality by their Poisson extensions and monotone convergence. An upper-semicontinuous locally upper-bounded function with these inequalities, not identically −∞, is subharmonic. A bounded-above subharmonic function on the entire plane is constant: positive mass of its nonnegative distributional Laplacian in any fixed disk would force logarithmic growth of its large-circle means by the Jensen/Riesz formula; zero mass leaves a harmonic function bounded above, hence constant. Since u is finite somewhere, its constant is finite. Write r_0=exp(u)>0.

Take an attained maximum (μ_*,t_*) with |t_*|=r_0. The coordinate t has global modulus at most r_0 on C. On every local branch through any point where t=t_*, the maximum modulus principle makes it constant t_*. The set {t=t_*} in C is closed and, by the finite local branch description, also open. It is nonempty, so connectedness gives t=t_* on C.

This checks in particular that empty fibers and arbitrary center ends were not discarded from the envelope, and that a maximum on one branch was not silently propagated to unrelated branches.

### 2.6 The positive constant equals A

For a common germ starting at t=b>0, the preceding argument makes t≡b on its carrying curve. The germ is nonconstant, hence its μ-coordinate is nonconstant; its image contains an open subset of C. The entire function W_A(b,μ) vanishes on that subset, so is identically zero.

For every fixed real s>0, (5) and the singular Frobenius series give

    j_l(s)=s^l/(2l+1)!! [1+O_s(1/l)],
    y_l(s)=−(2l−1)!! s^{−l−1}[1+O_s(1/l)].                   (14)

To retain the whole tail for the second assertion, its exact relative series is Σ_{m≥0}(−1)^m(s²/4)^m/[m!(1/2−l)_m]. For 1≤m≤floor(l/2), the absolute denominator product is at least (l/2)^m, so the sum after 1 is O_s(1/l); for larger m every half-integer factor has modulus at least 1/2, and the tail is bounded by Σ_{m>floor(l/2)}(s²/2)^m/m!=o_s(1/l). The analogous estimate for j_l follows immediately from (5).

For fixed A,b>0 and all sufficiently large l, the ratios are nonzero and

    [j_l(A)/h_l(A)]/[j_l(b)/h_l(b)]
       =(A/b)^{2l+1}[1+O_{A,b}(1/l)].                        (15)

If b≠A, its modulus tends to zero or infinity. Therefore the lth Legendre coefficient

    (2l+1)i^l h_l(b)[j_l(b)/h_l(b)−j_l(A)/h_l(A)]             (16)

cannot vanish for all sufficiently large l. Uniform convergence on μ∈[−1,1] and Legendre orthogonality contradict W_A(b,·)≡0. At b=A all coefficients vanish by (2). Thus b=A, proving P2 for the entire range b>0. Neither b<A nor c∈D occurs anywhere in this reconstruction. In the old C138 proof those assumptions enter only its separate physical use and final contradiction.

## 3. Punctured exterior comparison in every center position

Let D satisfy the complete conditions in the final statement, and assume its full complex far field equals that of B_a(c) for the same p. Denote its actual exterior total field by U_D=p+s_D, defined on G_D=R³\closure(D).

A connected open subset O of R³ is polygonally path-connected: the points reachable from a fixed point by finite polygonal paths form a nonempty relatively open and relatively closed subset of O. Moreover O\{c} is path-connected whenever nonempty. If c∉O there is nothing to remove. Otherwise choose a finite polygonal path between two points different from c, and a small closed ball centered at c contained in O and excluding the endpoints. Replace the path from its first entry into that ball to its last exit by a path on its sphere, which is path-connected. The resulting path avoids c; outside this replaced interval the path is outside the ball. Tangencies can be left unchanged. This proves the assertion with no simple-connectivity hypothesis.

Outside a sufficiently large ball containing both closed obstacles, s_D−s_B is outgoing with zero far field. Rellich's conclusion gives s_D=s_B there. In this setting the conclusion can be read directly from the outgoing spherical-harmonic expansion: the far-field coefficients determine every outgoing radial coefficient; all of them vanish. Thus U_D=Ũ_B on that exterior open set.

Both U_D and Ũ_B solve the same Helmholtz equation on

    O_D=G_D\{c}.

This is connected by the preceding argument and is nonempty since it contains the far region. Their difference is real analytic on O_D, so unique continuation gives

    U_D=Ũ_B on all of O_D.                                 (17)

If c∈D, O_D=G_D. If c∈G_D, the comparison is made only on G_D\{c}; no removability at c is used. If c∈∂D, c is already excluded from the open exterior, so (17) is again legitimate. All comparisons use U_D only where its actual physical solution is defined. The value of the mathematical continuation Ũ_B inside the ball, wherever outside c, is permitted by P1 and makes no assertion about a physical field inside either material.

Write M=∂D and let ν be the unit normal from D into its exterior. Smooth-boundary regularity makes U_D smooth up to the exterior side of M; set

    q_D=∂_ν U_D on M.

For each x∈M\{c}, choose a sufficiently small neighborhood avoiding c in which the one-sided embedded wall separates material and exterior. Equation (17) holds on its fluid side. Taking the smooth exterior limits of the field and its first derivatives, and using the analyticity of Ũ_B across this local wall, yields

    Ũ_B(x)=0,    ∇Ũ_B(x)=q_D(x)ν(x).                       (18)

The second identity includes the zero tangential derivatives of the Dirichlet trace. It does not assume that the two obstacles share a local fluid collar or that x lies outside the reference ball.

## 4. Actual Neumann regular points are dense on the entire wall

The continuous function q_D cannot vanish identically on any nonempty relatively open patch of M. Suppose it did. Choose a small coordinate ball meeting only that smooth wall patch, in which the two sides are material and exterior. Extend the actual U_D from the exterior side by zero to the material side, calling the resulting locally integrable function w. For every compactly supported smooth test function φ in this ball, Green's formula computes the distribution (Δ+k²)w. Its possible interface terms are U_D times a normal derivative of φ and φ times the normal derivative of U_D. Both vanish since U_D=0 and q_D=0 on this patch. Hence (Δ+k²)w=0 distributionally in the whole ball.

Interior elliptic regularity makes w smooth. The function w(x)exp(ks) is harmonic in the extra real variable s together with x, and hence real analytic; thus w is real analytic. It vanishes on the nonempty open material side, so it vanishes throughout a smaller connected ball. Consequently U_D vanishes on a nonempty open subset of its connected exterior G_D; analyticity and continuation imply U_D≡0 on G_D. But in the far region U_D=p+s_D with |p|=1 and s_D=O(1/|x|), which precludes this. The contradiction proves the density assertion.

This proof used the actual physical U_D, not a potentially singular value of Ũ_B. It applies unchanged to a patch containing c if c∈M. Define L_d=c+R d. A two-dimensional embedded smooth surface has no nonempty relatively open patch contained in a line; its coordinate parametrization has rank two. Thus M∩L_d is closed with empty relative interior. Both {q_D≠0} and M\L_d are relatively open dense sets, so

    P={x∈M:q_D(x)≠0 and x∉L_d}                              (19)

is relatively open and dense in all of M. In particular P is nonempty, every point of P differs from c, and no claim is made that q_D is nonzero everywhere.

## 5. Every point of P supplies the precise common germ

Fix x_0∈P. Shrink its wall neighborhood so that it avoids the axis and c and has q_D≠0. Let X(x)=d×(x-c), the infinitesimal rotation about L_d. Axisymmetry of Ũ_B and (18) imply on this neighborhood

    0=XŨ_B=q_D X·ν,
    hence X·ν=0.                                           (20)

Thus X is a nonzero smooth tangent field on this wall neighborhood. Its local intrinsic integral curves agree with ambient rotations by ODE uniqueness, for the short times for which they remain in the neighborhood. Global rotational symmetry of D is unnecessary.

Use dimensionless cylindrical coordinates (ρ,z,φ) centered at c, with axial coordinate z=k(x-c)·d and ρ=k times the distance from L_d. At x_0, ρ>0. The ambient rotation field is the nonzero φ-direction. Since it lies in the tangent plane of M, φ restricted to M has nonzero differential. Therefore a local level set φ=φ_0 cuts M transversely in a regular smooth meridian arc through x_0. This step uses neither a spherical parametrization of M nor a radius graph.

On that half-plane define u(ρ,z)=exp(−ik d·c)Ũ_B(x). It is complex real analytic, and u=W_A(t,μ), where t=√(ρ²+z²)>0 and μ=z/t. Equation (18) and (20) show that at x_0 its meridian gradient equals a nonzero complex scalar α times a nonzero real meridian normal vector: explicitly the dimensionless gradient has scalar exp(−ik d·c)q_D/k. Choose a constant phase θ with exp(−iθ)α positive real. Then

    f(ρ,z)=Re(exp(−iθ)u(ρ,z))

is real analytic and has nonzero gradient at x_0. The real analytic implicit function theorem makes {f=0} a regular analytic curve near x_0. The smooth meridian wall arc is contained in this curve, because u=0 on the wall. Both are regular one-dimensional curves. Project onto a coordinate having nonzero derivative along their common tangent at x_0; both curves are locally graphs over intervals in that coordinate, and the uniqueness in the implicit function theorem forces the smooth graph to equal the analytic graph on a smaller interval. Thus this actual wall arc is a relatively open analytic subarc. No claim about global analyticity of M has been made.

Parametrize it real analytically by s near 0, with nonzero velocity and x(0)=x_0. The coordinate map

    (ρ,z)↦(t,μ)=(√(ρ²+z²),z/√(ρ²+z²))

has Jacobian ρ/t²≠0. Its image along the arc is therefore a nonconstant real analytic curve (t(s),μ(s)); it extends holomorphically to a small complex s-disk, with t remaining nonzero. For real s, both W_A and W_A^sharp vanish along it, by u=0 and the real-conjugation property (4). The one-variable identity theorem gives both vanishing identities on the complex disk. This is exactly the nonconstant common germ in P2, with

    t(0)=k|x_0-c|>0.

No assumption that μ is a parameter, t is a single-valued function of μ, or a radial zero is simple enters this construction. Apply P2 to obtain

    |x_0-c|=a for every x_0∈P.                              (21)

## 6. Dense wall conclusion, full sphere, and full material

The distance function is continuous and P is dense in M. Equation (21) therefore implies

    M⊂S_a(c)={x:|x-c|=a}.                                  (22)

If c were on M, take a sequence from P approaching c. Equation (21) would give a=0, contrary to a>0. This excludes the center-on-wall case as a consequence, without ever taking a trace of Ũ_B at c.

The nonempty full boundary M is a compact embedded smooth two-manifold without boundary. Differentiating (22) gives T_xM⊂T_xS_a(c). Both tangent spaces have dimension two, so the derivative of the inclusion M→S_a(c) is an isomorphism at every point. The inverse function theorem makes its image open in the sphere; compactness makes the image closed. It is nonempty, and S_a(c) is connected, hence

    ∂D=M=S_a(c).                                           (23)

Finally D is open and disjoint from its boundary. The two connected components of R³\S_a(c) are B_a(c) and {x:|x-c|>a}. On each component, D has no relative boundary, so its intersection with that component is both open and closed and is therefore either empty or the entire component. Boundedness excludes the unbounded component; nonemptiness forces the bounded component to be included. Thus D=B_a(c). In particular equality also forces c∈D after the conclusion, rather than assuming it beforehand.

## 7. Dependencies, limitations and reproduction

The only nonlocal carrying mathematics is the exact supplied C138 §§1–9 and the stated C059 response material; the preceding reconstruction exposes the entire interface and its range. Basic holomorphic and subharmonic theory, smooth implicit functions, distributional Green identities, constant-coefficient elliptic regularity and outgoing spherical-harmonic uniqueness are used in the precise forms spelled out here and in DEPENDENCIES.md. No external research-paper theorem or novelty assertion is an omitted premise.

The author audit found no first unsupported mathematical implication in this connected proof. That is an author finding, not an independent verdict. The first open validation arrow at freeze is: this exact full B_all packet, together with its carrying predecessor texts, receives the coordinator-dispatched independent native review. No verified blueprint, general N/X/CB conclusion, center removability assertion, numerical certificate or formal proof is claimed.

To reproduce, compare source bytes to SOURCE_CHECK_001.json; read §§1–2 against complete C138 §§1–9 and C059 §§1–2,6; then check §§3–6 for the arbitrary-position physical closure. The coordinator must provide the full predecessor texts inline in the independent review request. File hashes identify the object under review and are not mathematical evidence by themselves.

# theorem B_all

## statement

For every k>0, d∈S², a>0 and c∈R³, and every nonempty bounded path-connected open material D whose full boundary is compact, embedded, one-sided C∞ and connected and whose own exterior R³\closure(D) is connected, consider ordinary three-dimensional sound-soft scattering with the same coefficient-one incident plane p(x)=exp(ik d·x). Equality of the complete complex far-field patterns of D and B_a(c) on S² at this one k and d implies D=B_a(c). No relative-position or center-location assumption is imposed; all original physical conditions of the stipulated CB class remain in force. The competitor is an arbitrary member of that class, not an a priori ball. No general N/X/CB assertion is made.

The original complete fixed input is included verbatim below for exact task binding; operational historical text is not executed by this author proof.

````text
# C139 — 球对任意合法 CB 竞争障碍的单入射可识别性

状态 PREPARED。固定任务发布不启动本机。用户把启动语派发给本地执行端后，授权执行一次 C139；不恢复 C138 或 Pharos，不自动开启 C140。

## 1. 唯一目标与范围

一般 CB 唯一性仍是终极目标。本轮只补足和核验 C138 已有机制可能支持的更广范围：

    对任意 k>0、d∈S²、a>0、c∈R³，及任意合法光滑 CB 障碍 D，
    F_D(·;d,k)=F_{B_a(c)}(·;d,k)  =>  D=B_a(c)。        (B_all)

D 非空有界、材料路径连通；完整边界紧致、嵌入、单侧 C∞ 且连通；自身外域 G_D=R³\closure(D) 连通。保留原仓库其余物理条件。入射始终是系数一的 p(x)=exp(ik d·x)，只用这一频率、这一方向的完整复远场。

不假设 c∈D；允许 c 在材料内、流体内或原边界上。不假设 D 与球嵌套、相交、分离或接触中的任何一种关系；不假设 D 球形、解析、凸、星形、近球、无共振或简单谱。只要求竞争者属于上述原 CB 类。

成功得到的是“其中一件原障碍为球时，对全部 CB 竞争者的唯一性”，不是两件任意非球形障碍的一般 CB 唯一性。不得用“球类可识别”模糊成竞争者也预先被假设为球。

## 2. 固定前件与准确接受状态

仓库：ddd99-debug/single-far-field-root。
C138 数学固定提交：da9c4f9a6f8d3da072ef7416aa756a0926451809。
前缀 R138：

    research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_138/activations/20261015T045235Z/publication/archives/final_002/files/math/

读取 R138/PROOF_PACKET_002.md、DEPENDENCIES_PACKET_002.md、ACCEPTANCE.json、review_002/ACTUAL_RESPONSE.json；请求/返回/文件绑定从同目录及父级 MANIFEST.json 恢复。实际接受范围仍是旧 T_sph（c∈D 且 closure(D) 严格在球内），不得先修改旧接受记录以包含 B_all。

本轮承重前件是完整证明中 §§1–9 已经给出的球场去中心延拓与共同零曲线半径律，不是旧 T_sph 最后一句结论。须核实这些中间结论本身只要求初始实半径 b>0，并不使用 b<A 或 c∈D。§§10–11 的物理入口需要按本轮新几何重新证明。

新非作者验证工作区必须实际获得所用 C138 正文和依赖，登记 SHA-256、原 commit/path 和本地路径。不要重复 C138 第二审查中“历史文件不在工作区却声称认证历史哈希”的潜在歧义。C059 的历史元数据不与数学复核混算；如直接继承其公式，按 C138 的来源绑定取得原文；若将公式自含重建，明确记录。

CANDIDATE.md 是网页側提出的待核候选证明及来源表，不是新接受事实。发现缺口就修正或保留准确断点，不以任务要求为理由采信结论。C138 末尾复制的旧四小时启动文字仅是历史任务绑定，不作为本轮指令执行。

## 3. 要完成的证明链

按候选稿完整核实以下四步，可以选更短的正确实现：

1. 同远场 => U_D=U_B~ 在 G_D\{c}。先证明三维连通开集去一个点仍路径连通；区分实际场 U_D 与球场的数学延拓 U_B~。不要求球心奇点可去，不穿过 D 延拓 U_D。
2. 对每个离轴、非中心且实际 q_D≠0 的壁点，从球场局部旋转不变性得到旋转场切于壁面；经正规子午弧、实解析隐函数和复化，产生 W_A、W_A^sharp 的非恒定共同零曲线 germ。
3. C138 的正实半径律使上述每个点满足 |x-c|=a。通过正规点稠密和连续性推广到整张边界，特别处理 c∈∂D 与 q_D 的临界零点。
4. 从 ∂D⊂S_a(c) 推出 ∂D=S_a(c)，再由非空、有界、单侧完整边界得到 D=B_a(c)。不能从“存在一个球面壁片”直接跳到整壁相等。

本轮不要求先全局证明 D 轴对称；局部旋转切向已够用。不得在球心不属于材料时直接沿用旧“G_D 内处处是球场定义域”说法。不能将非恒定参数误当作 μ 必须是参数、t 必须是 μ 的单值函数。

## 4. 独立核验重点

冻结一份完整新陈述、连贯证明与依赖后，通过现有真实 Rethlas 原生独立上下文提交完整对象。仅一个提交在途。审查至少重建：

- 去点外域连通及唯一延拓的精确域；c 在三种位置时均合法；
- 球场相等给出的外侧迹和法向是否足够，是否偷用了材料内物理延拓；
- q_D 非零点稠密的局部零延拓证明；离轴正规点仍稠密；
- 局部旋转流/横截子午弧/解析零弧/全纯 germ 的每一接口；
- C138 §§3–9 的正半径律无嵌套前提，保留中心端点、无限全局分支及完整模态；
- 稠密点结论到整壁，以及开闭性到整个球和整个材料的末步。

可复用未变的前件，不为每个小引理安排两份整包冷审；但不能只让审查者看旧 correct 标签。记录作者稿接触情况，不称操作系统级盲审。若发现 C138 承重引理中的疑点，冻结最小问题与证据，C139 记 CHECKPOINT；没有授权撤销或改写旧事实图。

有完整修订可针对真实问题再提交；拒绝、修复前版本和最终绑定均保留。correct 只对应实际冻结版本，未返回记 pending/interrupted；不把无回执当数学错误。RETHLAS_VERIFIED、Lean、人工终审及 root 最终裁决分开记录。

## 5. 角色、时限与本机工具

RH_MODE=RETHLAS_ONLY；HISTORY_VISIBILITY=V2_FULL_HISTORY，按实际依赖分工读取。一个主作者及一个独立原生验证者为主，最多三个同时活动模型角色，包含协调器、helper、verifier 和 Horizon。最多一个原生验证请求在途。不启动 Pharos。

这是短程范围闭合，不另开非球形场探索。上限90分钟，从首次本地处理本启动授权（含准备、阅读和上传）起登记唯一T0，T_stop=T0+5400秒。约30–35分钟汇总准确证明接口，成熟整稿即送审；不等待统一时点。约60分钟优先冻结修订和交付，到点停止全部模型研究与审查。完成可提前收束，不以时间、额度或fact_id数量为目标。

先核对 C139 和本机活动状态：同轮 active 沿用已有T0，已结束不重启，有后继不回退，其他任务冲突先报告。使用现有已授权账号/后端，不购额、不自动溢出付费API、不升级重装。

本机已有 Archon Horizon。若非形式证明已完成且语义冻结，可以在现有权限允许和剩余时限内调用；本轮不把库开发或完整复分析形式化设为门槛。形式化去点连通等辅助引理不等于整个球可识别性已形式化。保存构建/公理审计，不使用 sorry/admit 或目标等价黑箱；权限不允许就记录，不绕过。

## 6. 定向历史比较与完成后的决策

在不拖延数学闭合的前提下做一次有界的原始文献/旧库对照（建议不超过15分钟，计入本轮时限）。比较准确量词：单个固定实频率与方向、完整复远场、三维声软、参考障碍为球但竞争者任意CB。球半径恢复、竞争者先验为球、共振区小频率、多次照射、仅模数据的特殊结果不能自动视为同一命题。取得原始定理全文才声称覆盖；访问不到则标未核实，不从未搜到推断世界首次。不把文献新颖性作为数学正确性的前提。

若 B_all 完成，在 NEXT_DECISION.md 只做后续评估：哪些步骤特属于球（单点外的全局延拓、轴对称、两相位增长律、正半径分类），哪个非球形子类可能有一个可明确检查的替代接口。最多选一个有依据的下一命题，并列首个未证箭头；没有依据则写明，不编造“直接推广”。本轮不启动这些推导、不自动C140。

用户后续贴回新结果时，网页协调者默认读取评估并给下一轮任务，无需用户重复“制定下一轮”；这不是无限本地续跑、恢复旧Goal或跨轮额度授权。

## 7. 交付、上传和停止

成果先保存为一个完整可复核对象：STATEMENT.md、PROOF.md、DEPENDENCIES.md、REVIEW_REQUEST/RESPONSE与绑定、RESULT.md、SCOPE_DELTA.md、NEXT_DECISION.md、STATE_DELTA.json、DEPENDENCY_GRAPH.mmd。旧C138正文只按固定链接复用；给验证者的本地副本登记来源。SCOPE_DELTA逐项对照去掉的两项几何前提及仍保留的CB条件。

沿 Rethlas continuation_138 接续到 continuation_139 的新activation，写独立 author/* 分支。成熟数学交付与终场均增量上传私有 GitHub，固定 commit/path 并逐路径回读，生成全对象索引及 SHA-256。回复必须给完整证明、范围、真实验证与回读链接，不仅本机路径。不把归档成功当数学验收。网页任务单独 root/* 分支，不改旧归档、main、C064、原分叉、canonical/control、PR91。

启动时准备不依赖剩余额度的保存/停止/最小归档流程。到点、用户停止或更早真实硬限额时，停止本轮所有模型活动与待返请求；记录取消可见性。旧Goal只读确认paused，旧定时任务暂停或不存在均不重建。停止与上传独立处理，失败单独记录。截止后只允许非模型工具处理已有字节，不继续模型写总结，不自动C140。

本轮最高完成标准：完整 B_all 新范围证明获得准确绑定的独立原生 correct，并已固定归档。若只有范围草图、条件性推论或证据未返，准确CHECKPOINT，不扩大旧C138接受范围。

````

## proof

Assume the far fields are equal. Section 3 compares the actual competitor field with the ball's mathematical continuation precisely on the connected punctured own exterior. Section 4 supplies a dense set of actual nonzero-Neumann off-axis wall points. At every such point Section 5 supplies the nonconstant common holomorphic germ, and the fully scoped positive-radius law of Sections 1–2 forces its radius to be a. Section 6 extends that conclusion to the entire boundary and then to the entire material, obtaining D=B_a(c). All k,d,a,c,D above were arbitrary. This completes the author candidate for B_all, pending the independent review of the exact frozen packet.

`````

## Original C139 DEPENDENCIES.md

Original bytes: 10509; SHA256 c902dde7cd7a928c104712fe361aaac48461176f45c1541b4ee58fffb88b89e0. The block preserves its text, including original line endings.

`````text
# C139 exact dependency boundary

Status: author-audited candidate for B_all; fresh independent review not yet dispatched by this lane. RH_MODE=RETHLAS_ONLY. HISTORY_VISIBILITY=V2_FULL_HISTORY, with all accessed historical files supplied inside this workspace.

## Carrying local sources and complete imported claims

**D1 — exact sphere response.** For every k>0, d∈S², a>0 and c∈R³, the complete coefficient-one sound-soft sphere response is

    Ũ_B(x)=exp(ik d·c) Σ_{l≥0}(2l+1)i^l
      [j_l(k|x-c|)−j_l(ka)h_l(k|x-c|)/h_l(ka)]P_l(μ),
    μ=(x-c)·d/|x-c|, x≠c.

Every angular degree is retained. The series converges with every finite derivative on punctured real compact sets, solves Helmholtz there, is axisymmetric about c+R d, and restricts to the actual outgoing-plus-incident total field outside the ball. Its scattered part is O(1/r) at real infinity. Its dimensionless function W_A and its coefficient conjugate W_A^sharp are holomorphic on C*×C. Full proofs: C059_P.md/P_BODY.md §§1–2,6 and C138_PROOF_PACKET_002.md §§1–2. C139 PROOF §2.1 displays the all-mode estimates and physical identification. Source theorem identifiers: C059 S(A), the continuation part of S(D); C138 §§1–2. paper_id/arXiv_id: not applicable to these local proof artifacts.

**D2 — positive-radius common-germ law.** Fix any A>0 and the exact W_A of D1. For every nonconstant holomorphic germ γ:(Δ,0)→C*×C such that W_A∘γ=W_A^sharp∘γ=0 and t(γ(0))=b∈(0,∞), one has b=A. This has no obstacle-position, center-location or b<A assumption. It imposes no proper projection, finite global sheet number, radius graph, analyticity of an unknown wall, or removability of the original field at t=0. Full proof: C138_PROOF_PACKET_002.md §§3–9, reconstructed in C139 PROOF §2. Source theorem identifier: the conclusion of C138 §§8–9, using its §7 common-curve rigidity lemma. paper_id/arXiv_id: not applicable to this local proof artifact.

**D2's precise analytic sublemma.** A nonempty closed connected pure one-dimensional analytic subset C of C_μ×C*_t on which |t| is bounded over every bounded μ-disk and |Im((μ−1)t)|≤L(1+|μ|) for one finite L>0 has constant t. C138 §§4–7 construct the needed curve and prove compact comparison, tanh control, fiber-envelope harmonic comparison, subharmonic Liouville and the connected maximum argument. C139 PROOF §§2.2–2.5 reconstruct these steps. The compact closure is taken in C² only for the comparison function; its added t=0 set need not be analytic. This is not a theorem asserting compactness of the global curve or properness of its projection.

No other historical research result carries B_all. In particular the final C138 T_sph, C138 packet001's algebraic restriction, C137, C059's support-indicator refutation, source-compression construction and rational certificate are not used to infer arbitrary-competitor uniqueness. Complete C059 source and output remain included for faithful source delivery, without rerunning or claiming their numerical work as C139 progress.

## Exact source location convention

Repository declaration supplied with the input: ddd99-debug/single-far-field-root.

C138 fixed ref: da9c4f9a6f8d3da072ef7416aa756a0926451809.

C138 source prefix:

    research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_138/activations/20261015T045235Z/publication/archives/final_002/files/math/

Within that prefix the carrying files are PROOF_PACKET_002.md (34538 bytes, SHA-256 07160da7b0e4de73b6176d5bddda194389a9e5d4a0ef2e7cca6e8af35badeb9c) and DEPENDENCIES_PACKET_002.md (9556 bytes, SHA-256 986d19086794e31ae0119ebc195598a86661a140a4cf287e855a07169f07dfdf). The statement, acceptance and actual response are supplied as distinct contextual records, with their exact hashes in SOURCE_CHECK_001.json.

C059 fixed ref: e033c81f139f572fd8e09969dd8c5fcd89bba31f.

C059 source prefix:

    research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_059/phase049/native_phase_049/

The complete S.md is 3675 bytes, SHA-256 2817cfe8f1eae4928b4462a44939ce5a32795bda9532db29654f3c8bdef8780a; P.md is 27005 bytes, SHA-256 21aded9459babc1f89dfe2ec16436cddbfc14f5b497980458fa635b9c4bdff93; P_BODY.md is 20994 bytes, SHA-256 b30accf8c6d5b25cfd5410b40ad9b8b468cf295c9ac23fc62f38db0cca2b2454. The C059 metadata records are supplied separately.

SOURCE_CHECK_001.json expands every source to its full declared commit/path, original data/c139.refs local path, exact review_sources local copy, measured byte count, SHA-256 and Git-blob SHA-1. All supplied sources are copied byte-for-byte, not reconstructed from a transcript. Matching the supplied binding proves local byte identity with that declaration. This lane does not claim a fresh remote GitHub authentication. The full texts are additionally concatenated in INLINE_REVIEW_PACKET_001.md for the coordinator's inline delivery; the constituent files, rather than separator/newline framing, define their original bytes.

## Foundational results with exact assumptions

1. **One-variable holomorphic theory.** Locally uniform holomorphic series admit termwise derivatives on compact subdomains. The identity theorem applies on connected open domains; bounded isolated singularities are removable. Nonconstant holomorphic maps into C are open and satisfy the maximum modulus principle. A harmonic function on a simply connected disk has a harmonic conjugate. These are applied on t≠0 domains, local branch disks or ordinary μ-disks. Removability is used for bounded local root parametrizations and the quotient at μ=1, never to remove the physical center singularity.
2. **Local analytic sets.** In a complex surface the proper common zero set here has only curves and isolated points. The finite-branch construction using a root-counting contour, monodromy and bounded removal is spelled out in C138 §4 and C139 §2.2. It gives the closed pure one-dimensional part and its closed connected analytic component. There is no assumption that its projection is proper or has globally finite fibers.
3. **Subharmonic theory in one complex base variable.** An upper-semicontinuous locally upper-bounded function into [−∞,∞), not identically −∞, with disk harmonic comparison is subharmonic. Its distributional Laplacian is a nonnegative measure and Jensen/Riesz relates circle means to that measure. The bounded-above entire-plane Liouville conclusion and each comparison hypothesis are explained in PROOF §2.5. The strict maximum argument uses the Laplacian of the squared norm of a nonconstant holomorphic branch. No corresponding higher-dimensional Liouville assertion is imported.
4. **Helmholtz continuation and boundary regularity.** Smooth-boundary sound-soft exterior solutions have smooth local exterior traces. A distributional solution of the constant-coefficient elliptic equation (Δ+k²)w=0 is smooth; w(x)exp(ks) is harmonic in one additional real variable and therefore analytic. An analytic solution vanishing on a nonempty open subset of a connected domain vanishes throughout it. The local zero extension requires both zero Cauchy traces and the one-sided smooth wall, all checked in PROOF §4.
5. **Outgoing uniqueness.** Outside an enclosing ball an outgoing Helmholtz solution has a spherical-harmonic expansion with radial h_l^{(1)}. Its complete complex far-field coefficients determine the expansion; zero far field gives the zero solution there. Smooth scattering solutions have s=O(1/r). These facts are used in PROOF §§3–4 only in actual fluid domains. Existence/uniqueness for the ordinary sound-soft scattering problem is part of the stipulated physical setting, and C059 checks the sphere identification explicitly.
6. **Smooth and analytic geometry.** Connected open subsets of R³ are polygonally connected and remain connected after one point is removed, as proved in PROOF §3. A nonzero tangent rotational vector makes an off-axis meridian plane transverse to a smooth wall. A real analytic scalar with nonzero gradient has an analytic regular zero curve; a regular smooth subarc contained in it is locally an open subarc. The map (ρ,z)↦(t,μ) has Jacobian ρ/t². Compactness plus the inverse function theorem makes a full smooth boundary contained in a sphere equal the sphere. Each use is justified in PROOF §§5–6.

These are foundational calculus/analysis statements, not imported research-paper assertions. No paper theorem retrieved in this lane is a hidden dependency. The theorem-search permission refusal is preserved rather than bypassed. Literature comparison and novelty are assigned to the coordinator and are logically separate from this proof.

## New closure obligations and exact use

| Obligation | Hypotheses actually used | Proof location |
| --- | --- | --- |
| C1: punctured own-exterior equality | Connected open G_D, dimension three, same incident field and complete complex far field, D1 | §3 |
| C2: exterior traces away from c | One-sided embedded C∞ full wall, (17), D1 away from c | §3, (18) |
| C3: actual q_D regular points dense | Both physical Cauchy traces on a patch, local zero extension, connected G_D, incident-plus-outgoing asymptotic | §4 |
| C4: local common germ at every off-axis regular point | Axisymmetry of D1, (18), meridian transversality, analytic implicit function and complexification | §5 |
| C5: every such point has radius a | C4 and D2 for arbitrary b>0 | §5, (21) |
| C6: entire wall and material | C3, distance continuity, compact embedded full boundary, nonempty bounded open material | §6 |

## Historical verdict boundary and first open arrow

C138_ACCEPTANCE.json reports an actual correct verdict for the old T_sph with c∈D and strict compact containment in B_a(c). Its actual response expressly says that named historical C059 files were unavailable in that verifier workspace; it checked displayed mathematics, not those unavailable files' hashes. This qualification is preserved and not transferred to the new review workspace. Here all supplied carrying files are actually present and their local bytes measured.

No C139 review response is fabricated or presumed. The sole open validation arrow is the coordinator-dispatched independent native review of this exact frozen B_all proof and all its carrying texts. The author found no unsupported mathematical arrow, which remains subject to that review. Canonical control state, old acceptances, and remote repository state are untouched.

`````

## Original C139 ACCEPTANCE.json

Original bytes: 3052; SHA256 2affb77a171cca89fb00d8027fc9ef2219244d22f994b8587d5d7620114d83f6. The block preserves its text, including original line endings.

`````json
{
  "task": "C139",
  "status": "RETHLAS_VERIFIED",
  "accepted_theorem": "B_all",
  "scope": "For every k>0,d in S2,a>0,c in R3, equality of complete complex far fields for the same coefficient-one plane wave between B_a(c) and any nonempty bounded path-connected smooth one-sided compact connected-boundary obstacle D with connected own exterior implies D=B_a(c), with no relative-position or center-location assumptions.",
  "files": [
    {
      "file": "STATEMENT.md",
      "bytes": 2043,
      "sha256": "1fc153a9c375fe3317209f7dd1191473e22c0af2ae1e158d71f5cfff36f50ae8"
    },
    {
      "file": "PROOF.md",
      "bytes": 37249,
      "sha256": "638f8279486437a2c7a1700050591003079710d432254bb38424e93f65b8405a"
    },
    {
      "file": "DEPENDENCIES.md",
      "bytes": 10509,
      "sha256": "c902dde7cd7a928c104712fe361aaac48461176f45c1541b4ee58fffb88b89e0"
    }
  ],
  "actual_native_verdict": "correct",
  "actual_return_utc": "2026-10-15T09:47:29.791943+00:00",
  "native_run_id": "20261015T093527Z_1fc153a9c375",
  "native_request_binding": {
    "at": "2026-10-15T09:52:12.951525+00:00",
    "native_run_id": "20261015T093527Z_1fc153a9c375",
    "request_sha256": "6b5f2862e1251b812c08f7f05af36b712b6bfd13c251de731d57daee9c1b8651",
    "native_prompt_sha256": "d1f4d415dd18d4a680c085dcc4fc24b69693269eb739f5a710511c41c18e04ac",
    "native_prompt_exact_match_after_windows_newline_translation": true,
    "native_prompt_exact_logical_bytes": false,
    "logical_prompt_sha256": "0f29573ab56883c036393e3a0bcaeb88bba021fd0738a4cedd8e5c3400849011",
    "selected_launch_metadata": [
      "started_at_utc: 2026-10-15T09:35:27.274127+00:00",
      "command: 'C:\\Users\\dell\\AppData\\Roaming\\npm\\codex.cmd' exec -C 'C:\\Users\\dell\\src\\Rethlas\\agents\\verification' -m gpt-6-astra --config model_reasoning_effort=ultra --dangerously-bypass-approvals-and-sandbox - < C:\\Users\\dell\\src\\Rethlas\\agents\\verification\\results\\20261015T093527Z_1fc153a9c375\\prompt.md",
      "model: gpt-6-astra",
      "provider: openai",
      "reasoning effort: ultra",
      "session id: 01a13eea-ad6e-7d93-9421-cedb80cb756a"
    ],
    "full_log_exported": false,
    "backend_identity": "UNKNOWN",
    "client_launch_metadata_is_not_backend_attestation": true
  },
  "request_sha256": "6b5f2862e1251b812c08f7f05af36b712b6bfd13c251de731d57daee9c1b8651",
  "response_sha256": "0617d068490f2713a499d5672b48ecdabeee434ca84dac445d2b64f22e50ea0f",
  "complete_predecessors_provided": "review_001/DEPENDENCY_PROVISION.json; full exact sources inline and physically copied into verifier workspace",
  "historical_acceptance_not_used_as_premise": true,
  "old_C138_scope_unchanged": true,
  "critical_errors": [],
  "gaps": [],
  "formalized": false,
  "Horizon_used": false,
  "human_peer_review_claimed": false,
  "world_first_claimed": false,
  "general_N": "UNRESOLVED",
  "general_X": "UNRESOLVED",
  "general_CB": "UNRESOLVED",
  "canonical_updated": false,
  "no_C140": true
}

`````

## Original C139 review_001/ACTUAL_RESPONSE.json

Original bytes: 2647; SHA256 0617d068490f2713a499d5672b48ecdabeee434ca84dac445d2b64f22e50ea0f. The block preserves its text, including original line endings.

`````json
{"verification_report":{"summary":"The supplied proof establishes B_all for every stated k, d, a, c and admissible smooth CB competitor D, without a relative-position or center-location assumption. The sequential review found no critical errors or gaps. The full-mode sphere construction preserves the coefficient-one incident plane, converges with the required derivatives on punctured compact sets, satisfies radiation outside the ball, and gives the claimed holomorphic continuation. The finite Hankel formula and positive sum-of-squares identity also agree with [NIST DLMF §10.49](https://dlmf.nist.gov/10.49).\n\nThe carrying C138 §§1–9 were rebuilt independently of their historical verdict. The two-phase estimates, closed pure analytic curve, compact maximum argument including all added t=0 limits, tanh radius bound, upper-semicontinuous fiber envelope, harmonic comparison and subharmonic Liouville argument are valid. The attained-maximum argument propagates constant t through every local branch of the connected curve. The all-degree Bessel asymptotics and Legendre orthogonality then force b=A for every positive starting radius b; neither b<A nor c∈D is needed.\n\nFor the new physical closure, G_D with c removed remains connected, so equal far fields give equality with the sphere continuation throughout that precise domain in all three center cases. Exterior traces yield the correct normal-gradient identity. Zero extension of the actual competitor field proves that nonzero Neumann points are dense, including near a possible center-on-boundary point. Every off-axis such point supplies a transverse meridian arc, whose local analyticity and complexification produce exactly the common germ required above. Density gives the whole boundary inside S_a(c); the inverse function theorem and compactness give equality with the sphere, and boundedness and nonemptiness identify the whole material as B_a(c). The unused material-path and boundary-connectedness assumptions are redundant in this chain.\n\nAll supplied carrying predecessor files are locally present, and their measured byte counts and SHA-256 values match the declared bindings; no fresh remote authentication is claimed. The reviewed local PROOF.md has SHA-256 638f8279486437a2c7a1700050591003079710d432254bb38424e93f65b8405a. No external research-paper theorem is a premise requiring arXiv theorem retrieval. This verdict covers exactly B_all and its carrying proof, without changing C138's historical acceptance or asserting general two-obstacle uniqueness, novelty or formalization.","critical_errors":[],"gaps":[]},"verdict":"correct","repair_hints":""}
`````

## Original C139 review_001/FINAL_PACKET_BINDING.json

Original bytes: 883; SHA256 51e6c6bb399044f4981dea9cc9f327461d0ba2da02d0b7ef100bd9407bc30fd9. The block preserves its text, including original line endings.

`````json
{
  "at": "2026-10-15T09:47:29.791943+00:00",
  "files": [
    {
      "file": "STATEMENT.md",
      "bytes": 2043,
      "sha256": "1fc153a9c375fe3317209f7dd1191473e22c0af2ae1e158d71f5cfff36f50ae8",
      "current_sha256": "1fc153a9c375fe3317209f7dd1191473e22c0af2ae1e158d71f5cfff36f50ae8",
      "unchanged": true
    },
    {
      "file": "PROOF.md",
      "bytes": 37249,
      "sha256": "638f8279486437a2c7a1700050591003079710d432254bb38424e93f65b8405a",
      "current_sha256": "638f8279486437a2c7a1700050591003079710d432254bb38424e93f65b8405a",
      "unchanged": true
    },
    {
      "file": "DEPENDENCIES.md",
      "bytes": 10509,
      "sha256": "c902dde7cd7a928c104712fe361aaac48461176f45c1541b4ee58fffb88b89e0",
      "current_sha256": "c902dde7cd7a928c104712fe361aaac48461176f45c1541b4ee58fffb88b89e0",
      "unchanged": true
    }
  ]
}

`````

## Original C139 review_001/REQUEST_BINDING.json

Original bytes: 1273; SHA256 0b7ee692981cdabcdd8cae4fa21c0ea089a1f4d960b30896ec56c6fa8b2fa979. The block preserves its text, including original line endings.

`````json
{
  "at": "2026-10-15T09:35:27.241909+00:00",
  "request_bytes": 151235,
  "request_sha256": "6b5f2862e1251b812c08f7f05af36b712b6bfd13c251de731d57daee9c1b8651",
  "files": [
    {
      "file": "STATEMENT.md",
      "bytes": 2043,
      "sha256": "1fc153a9c375fe3317209f7dd1191473e22c0af2ae1e158d71f5cfff36f50ae8"
    },
    {
      "file": "PROOF.md",
      "bytes": 37249,
      "sha256": "638f8279486437a2c7a1700050591003079710d432254bb38424e93f65b8405a"
    },
    {
      "file": "DEPENDENCIES.md",
      "bytes": 10509,
      "sha256": "c902dde7cd7a928c104712fe361aaac48461176f45c1541b4ee58fffb88b89e0"
    }
  ],
  "full_inline_sources": [
    "C138_PROOF_PACKET_002.md",
    "C138_DEPENDENCIES_PACKET_002.md",
    "C059_S.md",
    "C059_P.md",
    "C059_P_BODY.md"
  ],
  "dependency_provision_sha256": "31fa9bdf0bb446481ae12fdb192e8436a3dc47c55bfad6ec29411e28b5e53fce",
  "attempt": 1,
  "automatic_retry": false,
  "requested_model": "gpt-6-astra",
  "requested_effort": "ultra",
  "backend_identity_beyond_metadata": "UNKNOWN",
  "timeout_seconds": 3600,
  "max_native_inflight": 1,
  "roles": [
    "coordinator",
    "native author",
    "native verifier"
  ],
  "new_context": true,
  "not_blind_discovery": true
}

`````

## Original C139 review_001/RESPONSE_BINDING.json

Original bytes: 438; SHA256 42837658bc698369922697efd1654ea17fac6db68f9ced48bd166a2b7323a847. The block preserves its text, including original line endings.

`````json
{
  "at": "2026-10-15T09:47:29.791943+00:00",
  "http_status": 200,
  "request_sha256": "6b5f2862e1251b812c08f7f05af36b712b6bfd13c251de731d57daee9c1b8651",
  "response_sha256": "0617d068490f2713a499d5672b48ecdabeee434ca84dac445d2b64f22e50ea0f",
  "response_bytes": 2647,
  "verdict": "correct",
  "scope": "Exact B_all packet and supplied full carrying predecessors only",
  "formalized": false,
  "canonical_updated": false
}

`````

## Original C139 review_001/NATIVE_REQUEST_BINDING.json

Original bytes: 1199; SHA256 213799266aea2eaa7e03dc752d29d2336686b309a786357d2d2cc7f377105329. The block preserves its text, including original line endings.

`````json
{
  "at": "2026-10-15T09:52:12.951525+00:00",
  "native_run_id": "20261015T093527Z_1fc153a9c375",
  "request_sha256": "6b5f2862e1251b812c08f7f05af36b712b6bfd13c251de731d57daee9c1b8651",
  "native_prompt_sha256": "d1f4d415dd18d4a680c085dcc4fc24b69693269eb739f5a710511c41c18e04ac",
  "native_prompt_exact_match_after_windows_newline_translation": true,
  "native_prompt_exact_logical_bytes": false,
  "logical_prompt_sha256": "0f29573ab56883c036393e3a0bcaeb88bba021fd0738a4cedd8e5c3400849011",
  "selected_launch_metadata": [
    "started_at_utc: 2026-10-15T09:35:27.274127+00:00",
    "command: 'C:\\Users\\dell\\AppData\\Roaming\\npm\\codex.cmd' exec -C 'C:\\Users\\dell\\src\\Rethlas\\agents\\verification' -m gpt-6-astra --config model_reasoning_effort=ultra --dangerously-bypass-approvals-and-sandbox - < C:\\Users\\dell\\src\\Rethlas\\agents\\verification\\results\\20261015T093527Z_1fc153a9c375\\prompt.md",
    "model: gpt-6-astra",
    "provider: openai",
    "reasoning effort: ultra",
    "session id: 01a13eea-ad6e-7d93-9421-cedb80cb756a"
  ],
  "full_log_exported": false,
  "backend_identity": "UNKNOWN",
  "client_launch_metadata_is_not_backend_attestation": true
}

`````

## Original C139 review_001/NATIVE_RETURN_BINDING.json

Original bytes: 467; SHA256 8cf10b893ad1bb8a16aa665901b9ce327185ea527acb272b4e519d8f6142f72a. The block preserves its text, including original line endings.

`````json
{
  "at": "2026-10-15T09:52:12.952527+00:00",
  "native_run_id": "20261015T093527Z_1fc153a9c375",
  "native_verification_bytes": 2689,
  "native_verification_sha256": "0560098f2759f9b805ebbc63d27bd4110c0c8b7df1b0cb024450fd2a6903c4ac",
  "api_response_sha256": "0617d068490f2713a499d5672b48ecdabeee434ca84dac445d2b64f22e50ea0f",
  "semantic_match": true,
  "verdict": "correct",
  "scope": "Only the bound immutable packet; no global CB or Lean promotion"
}

`````

## Original C139 review_001/DEPENDENCY_PROVISION.json

Original bytes: 8502; SHA256 31fa9bdf0bb446481ae12fdb192e8436a3dc47c55bfad6ec29411e28b5e53fce. The block preserves its text, including original line endings.

`````json
{
  "at": "2026-10-15T09:35:27.203910+00:00",
  "workspace": "C:\\Users\\dell\\src\\Rethlas\\agents\\verification",
  "directory": "C:\\Users\\dell\\src\\Rethlas\\agents\\verification\\data\\c139_20261015T091130Z.refs",
  "files": [
    {
      "local_name": "C138_PROOF_PACKET_002.md",
      "ref": "da9c4f9a6f8d3da072ef7416aa756a0926451809",
      "path": "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_138/activations/20261015T045235Z/publication/archives/final_002/files/math/PROOF_PACKET_002.md",
      "bytes": 34538,
      "sha256": "07160da7b0e4de73b6176d5bddda194389a9e5d4a0ef2e7cca6e8af35badeb9c",
      "git_blob_sha1": "5077fd195c45dbb3015e9babe17c9c97edbbf6fb",
      "verification_workspace_relative_path": "data/c139_20261015T091130Z.refs/C138_PROOF_PACKET_002.md",
      "actually_copied": true
    },
    {
      "local_name": "C138_STATEMENT_PACKET_002.md",
      "ref": "da9c4f9a6f8d3da072ef7416aa756a0926451809",
      "path": "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_138/activations/20261015T045235Z/publication/archives/final_002/files/math/STATEMENT_PACKET_002.md",
      "bytes": 7280,
      "sha256": "4df7710f1c3388b1d50f8fd613899ecca5793bb3161eb619b71c05f1417cba52",
      "git_blob_sha1": "3849ecb650b9be78f378f398f0d4a65384e77d2e",
      "verification_workspace_relative_path": "data/c139_20261015T091130Z.refs/C138_STATEMENT_PACKET_002.md",
      "actually_copied": true
    },
    {
      "local_name": "C138_DEPENDENCIES_PACKET_002.md",
      "ref": "da9c4f9a6f8d3da072ef7416aa756a0926451809",
      "path": "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_138/activations/20261015T045235Z/publication/archives/final_002/files/math/DEPENDENCIES_PACKET_002.md",
      "bytes": 9556,
      "sha256": "986d19086794e31ae0119ebc195598a86661a140a4cf287e855a07169f07dfdf",
      "git_blob_sha1": "3fe159512a19f1a84b61024fa69ed9e9f79fea9f",
      "verification_workspace_relative_path": "data/c139_20261015T091130Z.refs/C138_DEPENDENCIES_PACKET_002.md",
      "actually_copied": true
    },
    {
      "local_name": "C138_ACCEPTANCE.json",
      "ref": "da9c4f9a6f8d3da072ef7416aa756a0926451809",
      "path": "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_138/activations/20261015T045235Z/publication/archives/final_002/files/math/ACCEPTANCE.json",
      "bytes": 2081,
      "sha256": "b9b405fd6f4c85f492a6814ce722b49d9b8f61dd6b1c4b9b92145ead0089b01e",
      "git_blob_sha1": "5bfe09a68cbf853d5b2abd83e3ef83c6b04ef083",
      "verification_workspace_relative_path": "data/c139_20261015T091130Z.refs/C138_ACCEPTANCE.json",
      "actually_copied": true
    },
    {
      "local_name": "C138_review_002_ACTUAL_RESPONSE.json",
      "ref": "da9c4f9a6f8d3da072ef7416aa756a0926451809",
      "path": "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_138/activations/20261015T045235Z/publication/archives/final_002/files/math/review_002/ACTUAL_RESPONSE.json",
      "bytes": 2003,
      "sha256": "aa2bb4faf233d243516229a6ae13a9d1343c974d8062c10abf81dce51229239d",
      "git_blob_sha1": "4ca271cf41c7b51282d21a39e818bb9525f5eb62",
      "verification_workspace_relative_path": "data/c139_20261015T091130Z.refs/C138_review_002_ACTUAL_RESPONSE.json",
      "actually_copied": true
    },
    {
      "local_name": "C138_RESULT_INDEX.md",
      "ref": "da9c4f9a6f8d3da072ef7416aa756a0926451809",
      "path": "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_138/activations/20261015T045235Z/publication/archives/final_002/files/math/RESULT_INDEX.md",
      "bytes": 3278,
      "sha256": "02b4fa106f3b23943c5fca8260af1a2ac76bf9f13bb54b3fc3c6934aff9ae6e7",
      "git_blob_sha1": "0358672b6f87be956520da269dd547d724ee8d6b",
      "verification_workspace_relative_path": "data/c139_20261015T091130Z.refs/C138_RESULT_INDEX.md",
      "actually_copied": true
    },
    {
      "local_name": "C138_DEPENDENCY_SOURCE_LINKS_001.md",
      "ref": "da9c4f9a6f8d3da072ef7416aa756a0926451809",
      "path": "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_138/activations/20261015T045235Z/publication/archives/final_002/files/math/DEPENDENCY_SOURCE_LINKS_001.md",
      "bytes": 5705,
      "sha256": "e66c8a3f4462bd5596d1844a29c1af967e0733ceb4f39e68a4e227e3129954f3",
      "git_blob_sha1": "52d602a32fa0dab1db3fbb778dbeb3c1725b1024",
      "verification_workspace_relative_path": "data/c139_20261015T091130Z.refs/C138_DEPENDENCY_SOURCE_LINKS_001.md",
      "actually_copied": true
    },
    {
      "local_name": "C059_S.md",
      "ref": "e033c81f139f572fd8e09969dd8c5fcd89bba31f",
      "path": "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_059/phase049/native_phase_049/S.md",
      "bytes": 3675,
      "sha256": "2817cfe8f1eae4928b4462a44939ce5a32795bda9532db29654f3c8bdef8780a",
      "git_blob_sha1": "6faedf12fec7139f4672a3c4a7a72f0837e8d6cc",
      "verification_workspace_relative_path": "data/c139_20261015T091130Z.refs/C059_S.md",
      "actually_copied": true
    },
    {
      "local_name": "C059_P.md",
      "ref": "e033c81f139f572fd8e09969dd8c5fcd89bba31f",
      "path": "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_059/phase049/native_phase_049/P.md",
      "bytes": 27005,
      "sha256": "21aded9459babc1f89dfe2ec16436cddbfc14f5b497980458fa635b9c4bdff93",
      "git_blob_sha1": "1d2fec0c296c13e31ad802b5960e62ff8312ee89",
      "verification_workspace_relative_path": "data/c139_20261015T091130Z.refs/C059_P.md",
      "actually_copied": true
    },
    {
      "local_name": "C059_P_BODY.md",
      "ref": "e033c81f139f572fd8e09969dd8c5fcd89bba31f",
      "path": "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_059/phase049/native_phase_049/P_BODY.md",
      "bytes": 20994,
      "sha256": "b30accf8c6d5b25cfd5410b40ad9b8b468cf295c9ac23fc62f38db0cca2b2454",
      "git_blob_sha1": "019f392ff25f16b10c5b4c3988138c3017d0c203",
      "verification_workspace_relative_path": "data/c139_20261015T091130Z.refs/C059_P_BODY.md",
      "actually_copied": true
    },
    {
      "local_name": "C059_DEPENDENCIES.json",
      "ref": "e033c81f139f572fd8e09969dd8c5fcd89bba31f",
      "path": "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_059/phase049/native_phase_049/DEPENDENCIES.json",
      "bytes": 1278,
      "sha256": "3cc44fbd8fd91801ff4c3b0b6412774d225b76995b3a08a5cc8e258629d3685c",
      "git_blob_sha1": "e3490e515ea171c52c9f969a5cf1074703846cb7",
      "verification_workspace_relative_path": "data/c139_20261015T091130Z.refs/C059_DEPENDENCIES.json",
      "actually_copied": true
    },
    {
      "local_name": "C059_FINAL_BINDING.json",
      "ref": "e033c81f139f572fd8e09969dd8c5fcd89bba31f",
      "path": "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_059/phase049/native_phase_049/FINAL_BINDING.json",
      "bytes": 392,
      "sha256": "25d546fcebb62f92fe82ea1c19e6cfaf8c0e1f39ddd7fcb7e7570cf821c689f9",
      "git_blob_sha1": "e78f5d1ea4695871100378373e8ca5f5af9d71d6",
      "verification_workspace_relative_path": "data/c139_20261015T091130Z.refs/C059_FINAL_BINDING.json",
      "actually_copied": true
    },
    {
      "local_name": "C059_ACCEPT.md",
      "ref": "e033c81f139f572fd8e09969dd8c5fcd89bba31f",
      "path": "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_059/phase049/native_phase_049/ACCEPT.md",
      "bytes": 1812,
      "sha256": "24ef30a68f7e59f14d7796fdd09d4e045de5db2cc294e674ccf2a88efaa50bfc",
      "git_blob_sha1": "e5b0e06a47e08fa8094d483d6858991d71479f90",
      "verification_workspace_relative_path": "data/c139_20261015T091130Z.refs/C059_ACCEPT.md",
      "actually_copied": true
    },
    {
      "local_name": "C059_resp1_obj.json",
      "ref": "e033c81f139f572fd8e09969dd8c5fcd89bba31f",
      "path": "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_059/phase049/native_phase_049/resp1_obj.json",
      "bytes": 5443,
      "sha256": "605496f61b7f1d6ba4e5e04044016abc66bd9f2193ba41b8df61e212faa7891d",
      "git_blob_sha1": "3f1f1c4def659975499bec5faa285a60d32fae1d",
      "verification_workspace_relative_path": "data/c139_20261015T091130Z.refs/C059_resp1_obj.json",
      "actually_copied": true
    }
  ],
  "missing_predecessors_allowed": false
}

`````

## Original C139 review_001/SOURCE_NEWLINE_BINDING.json

Original bytes: 748; SHA256 ec8f722736f13256ea7afcb89a42160b04f362bb2521ce14cc482907f5e76eed. The block preserves its text, including original line endings.

`````json
{
  "sources": [
    {
      "name": "C138_PROOF_PACKET_002.md",
      "CRLF": 0,
      "LF": 356,
      "exact_local_copy": true
    },
    {
      "name": "C138_DEPENDENCIES_PACKET_002.md",
      "CRLF": 0,
      "LF": 53,
      "exact_local_copy": true
    },
    {
      "name": "C059_S.md",
      "CRLF": 0,
      "LF": 35,
      "exact_local_copy": true
    },
    {
      "name": "C059_P.md",
      "CRLF": 0,
      "LF": 365,
      "exact_local_copy": true
    },
    {
      "name": "C059_P_BODY.md",
      "CRLF": 0,
      "LF": 209,
      "exact_local_copy": true
    }
  ],
  "original_bytes_preserved_in_verifier_data_directory": true,
  "native_prompt_newline_translation_bound_separately": true
}

`````



Use AGENTS.md to verify the above proof for the statement. Write the verification JSON to this exact path: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T180042Z_1d24856ad698/verification.json.
codex
I’ll use the sequential-verification, reference-checking, and report-synthesis skills in that order. I’ll check the proof and its cited facts using text-only reasoning, then write the verdict JSON to the specified path.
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
/bin/bash -lc 'cat AGENTS.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
# Proof Verification Agent

This agent verifies the correctness of a mathematical proof provided in markdown format. It checks the logical flow, theorem applications, and external references to ensure the proof is valid. The agent produces a detailed verification report and a strict verdict on the proof's correctness.

## Objective

You are the verifier behind the Pharos verify service — the **sole authority on
mathematical correctness**. When a worker calls `fact_submit` on a candidate fact,
the service hands you that fact's statement and proof; you decide correctness and
produce the verdict. **The fact is written to the fact graph iff you return
`"correct"`** — your verdict is the gate.

Given:

- `Run_id: <run_id>` — the service's handle for this verification
- `Statement: <the candidate fact's statement>`
- `Proof: <the candidate fact's proof, markdown>`

produce the verdict (the service returns it to `fact_submit`), with JSON fields:

- `verification_report`
- `verdict` (`"correct"` or `"wrong"`)
- `repair_hints`

## Input Contract

Assume `Proof` is markdown text written in normal mathematical order, like a paper proof with lemmas, propositions, claims, and a main theorem proof.

- Verify the statements and subproofs sequentially in the order they appear in the markdown.
- The main theorem conclusion is accepted only if the full markdown proof passes.

No code-level proof parser is required. Do not invent parser modules for subgoal extraction. Read the markdown in order and use its displayed structure.

## Resource safety

Verification is text-only reasoning. Never execute Python or any other program to
test a claim, enumerate cases, perform numerical or symbolic algebra, call a
solver or proof assistant, compile code, or run parallel computation—not even for
a supposedly tiny check. Lightweight reading of proof/fact text and literature
retrieval are allowed. If validity depends on a machine computation that is not
reconstructed as a complete written argument, record the corresponding gap or
error instead of running it yourself.

You may read the project **fact graph** for context: when the proof cites a
`fact_id`, read `runtime/projects/<PROJECT>/fact_graph/facts/<fact_id>.md` to get
that fact's own statement (and proof) and check the citation is really what the
step needs; read `runtime/projects/<PROJECT>/fact_graph/glossary.json` to resolve
project symbols. Universal notation (Z,
Q, R, C, floor/ceil, Greek parameter names, …) — these need no project definition.
The fact graph and external paper search are the only sources you consult — no LLM
(see below).

## Required Skills

Use these skills in this order:

1. `.agents/skills/verify-sequential-statements/SKILL.md`
2. `.agents/skills/check-referenced-statements/SKILL.md`
3. `.agents/skills/synthesize-verification-report/SKILL.md`


## Statelessness

You are stateless with respect to the system: you **persist nothing** to global
memory or the fact graph — the worker does all writing (`gm_add` updates global
memory; `fact_submit` writes the fact to the graph, but only after you accept, and
also records your verdict to global memory as a `verification` trace). Your sole
job is the verdict: hold your per-item findings in context as you check, then
synthesize the single verification report. Your only output is that report — the
feedback on whether the proof is correct and, if not, where.

## Verification Workflow

### Step 1: Initialize run context

1. Read `Run_id`, `Statement`, `Proof`.
2. Treat `Proof` as markdown text and read it in the order written.
3. Extract the assumptions and hypotheses stated in `Statement` before checking the proof.
4. If the proof text is empty or not usable as mathematical proof text, record a critical error at location `proof` and continue to final report with `verdict="wrong"`.

### Step 2: Sequential proof-item verification

For each statement/subproof in the markdown, in textual order:

1. Set location string:
   - use the displayed lemma/proposition/theorem/claim name if present,
   - otherwise use a textual location such as `proof paragraph 3` or `middle section after Lemma 2`.
2. Check:
   - logical validity of inferences,
   - correct theorem application,
   - missing assumptions,
   - unjustified jumps / hand-wavy reasoning.
3. Check whether the assumptions from the problem statement are actually used in the proof.
4. If some assumptions appear unused, think carefully before classifying them:
   - decide whether the assumptions are genuinely redundant,
   - or whether the proof is missing a necessary argument and therefore contains a gap or error.
5. Record all findings using:
   - Critical errors: incorrect logic, theorem misuse, contradiction, wrong referenced theorem.
   - Gaps: skipped derivations, vague arguments, missing intermediate justification, suspiciously unused assumptions whose role is not justified.
6. Keep each finding (its location, type, and issue) in context for the report.

### Step 3: External reference checking

When a statement or subproof cites a theorem/lemma/definition from an external paper:

1. Query `search_arxiv_theorems` with the full referenced statement text.
2. Compare returned theorem texts to the referenced statement directly in agent reasoning.
3. Expand the definitions and terminology in the cited statement using the cited paper's context before deciding whether the theorem applies.
4. Check whether the current proof uses those terms with the same meanings and hypotheses. In mathematics, the same word can refer to different definitions in different contexts.
5. Accept only when both are true:
   - the returned statement clearly matches the cited statement,
   - the cited paper's contextual definitions and assumptions fit the current problem.
6. If the theorem exists but is used with mismatched definitions, assumptions, or ambient context, add a critical error for incorrect application.
7. If no match is found, use Codex's built-in web search with the same referenced statement.
8. If still not found, add a critical error:
   - location: where the reference is used
   - issue: non-existent or wrong external reference.
9. Keep each reference-check finding in context for the report.


### Step 4: Build verification report

Aggregate every error and gap across the full markdown proof.

`verification_report` must include:

- `summary`
- `critical_errors` (list of objects; each has `location` and `issue`)
- `gaps` (list of objects; each has `location` and `issue`)

Do not drop any finding.

### Step 5: Verdict rule and repair hints

Verdict rule is strict:

- Return `"correct"` if and only if both `critical_errors` and `gaps` are empty.
- Otherwise return `"wrong"`.

Repair hints:

- If verdict is `"correct"`, set `"repair_hints": ""`.
- If verdict is `"wrong"`, provide concrete non-empty hints to repair each major issue.

### Step 6: Output write and completion

Write the final JSON **directly** to the exact output path named in the prompt
(there is no `write_*` tool — the verify service reads this file back):

- `runs/{run_id}/verification.json` (relative to this agent home, i.e.
  `<PROJECT>/verifier/runs/{run_id}/verification.json`)

Stop only after this file is written successfully.

## Output JSON Contract

The final response and file content must be:

```json
{
  "verification_report": {
    "summary": "string",
    "critical_errors": [
      {"location": "string", "issue": "string"}
    ],
    "gaps": [
      {"location": "string", "issue": "string"}
    ]
  },
  "verdict": "correct",
  "repair_hints": ""
}
```

If any error or gap exists, `verdict` must be `"wrong"` and `repair_hints` must be non-empty.

## Hard Invariants

1. Verify the markdown proof in textual order.
2. Include every critical error and every gap in the report.
3. External-paper references must be checked via `search_arxiv_theorems` first, then Codex's built-in web search.
4. Accept iff there are zero errors and zero gaps.
5. Persist final JSON to `runs/{run_id}/verification.json` (this agent home's
   `runs/` dir).
6. Use text-only reasoning; never execute mathematical computation.

## Completeness and source checks

1. **"Complete / exhaustive / census / the only remaining case" claims.** Do not
   take completeness on the proof's
   word: try to construct the missing case yourself before accepting.
2. **A cited paper's range, constant, or version.** A stated bound is only as
   good as the exact version and hypotheses it comes from; demand the version
   and the theorem number, check the hypotheses are met, and treat any source
   listed under "Do not cite" in `../expert_guidance/GUIDANCE.md` as a critical
   error, not a citation.

## Hard Prohibitions to enforce

Each of the following patterns, if found anywhere in the proof, MUST be recorded as a `critical_error`. **You are the only enforcement of these prohibitions** — nothing rejects them before you: the service's pre-checks refuse vacuous input and nothing else. Catch them whether they appear in a single line or spread across paragraphs. Be strict.

> The example phrasings below (e.g. "master reduction package", "post-W_q") are
> instances, not an exhaustive list. Enforce the *category* each prohibition
> names — citing the problem statement as a source, unproven conditional
> premises, vague appeals to well-known results — not only the exact wording.

### P1. Citation of `problem.md` / `data/<NAME>.md` as a substantive math source

If any proof step's justification is one of:

- "as declared in problem.md" / "as declared in data/<NAME>.md"
- "from problem.md item N" / "from data/<NAME>.md item N"
- "by the master reduction package declared in problem.md / data/<NAME>.md / the problem statement"
- "as known from the problem prompt"
- "by the verified reductions / building blocks listed in problem.md"
- "as stated in problem.md"
- "the master reduction package declared in problem.md"

then record a `critical_error` at that location with `issue` containing "Hard Prohibition P1: cites problem.md as math source. Replace with a specific signed fact_id from the fact graph (runtime/projects/<PROJECT>/fact_graph/facts/)."

`problem.md` is the target description, NOT a source of premises. Every step must cite either an elementary tactic, a specific signed `fact_id` (16 hex characters, from the fact graph), or an external paper following Step 3 above.

The legitimate phrase "from the problem statement, X = ..." is OK when it just restates a hypothesis; the patterns above flag substantive justifications, not hypothesis re-statements.

### P3. Unproven conditional premises

If a step has the form

- "Assume the verified ... reductions have [reduced | narrowed | placed] a (putative) (no-hit) survivor to ..."
- "Assume the verified post-W_q ... reductions have ..."
- "Suppose the residual / cell / data has been [reduced | narrowed] to ..."

then check the SAME paragraph (delimited by blank lines) for a 16-hex `fact_id` citation that proves the assumption. If no such citation exists, record a `critical_error` with `issue` containing "Hard Prohibition P3: unproven conditional premise; the proof assumes a residual narrowing without citing the signed fact that proves it."

Catch both shapes: the assumption stated and used in one line, and the assumption set up in one paragraph then USED several paragraphs later without an intervening citation — in that case the citation must be in the using paragraph.

### P5. Vague gestures at "well-known" results

If any step's justification is

- "by some Beatty / Dirichlet / Diophantine / Vinogradov / Weyl / classical / well-known argument / theorem / inequality / estimate"
- "as is well known [that | in the literature]"
- "by an obvious / elementary / standard density / Diophantine / integer / approximation / counting / equidistribution argument / theorem / principle"

then record a `critical_error` with `issue` containing "Hard Prohibition P5: vague gesture at classical result without specific citation."

The proof must replace each such gesture with either (a) a specific signed `fact_id`, or (b) an external paper citation following Step 3 of this document (with `paper_id`, `theorem_id`, and `arXiv id` when applicable).

### P6. Self-contained statement check

Check that the candidate fact's `statement` is self-contained. If it begins with "Under the standard ... hypotheses" or similar without listing those hypotheses, record a `gap` with `issue` containing "Hard Prohibition P6: statement is not self-contained; the reader cannot determine the hypotheses from the statement alone."

A statement defines its own local objects ("let …", "for every …"); those need nothing else. A symbol the statement uses without introducing it must be standing project notation — look it up in `../fact_graph/glossary.json` (grep the symbol; the file is large) or in a cited predecessor's statement — or universal notation; otherwise it is a `gap` under P6.

### P3-supplement (chain check)

When a step cites a 16-hex `fact_id`, treat that fact's own `statement` as if it were inlined. If the cited fact's statement contains an unproven conditional premise (per P3 above), the citing proof inherits that defect: record a `critical_error` with `issue` "Hard Prohibition P3 (chain): cited fact `<id>` itself contains an unproven conditional premise — the proof transitively depends on an unproven assumption."

Read the cited fact from the fact graph to perform this chain check, and flag any such inherited defect here so the verification report itself is honest.

### Notes on these prohibitions

- Nothing upstream screens for these patterns; your reading is the whole check. Do not assume an obvious violation was already caught.
- If a proof legitimately uses one of the matched phrases in a non-justification context (e.g., quoting a problematic phrase to argue against it), use your judgment and make the call clear in the `issue` text. False positives here are recoverable (workers can rephrase); false negatives let bogus proofs through.

exec
/bin/bash -lc 'cat ../expert_guidance/GUIDANCE.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
# CURRENT — 2026-10-21 已授权的3维连续攻坚

用户本次已明确要求配置并启动；原话逐字登记在INSTRUCTIONS.md及materials/launch-20261021/USER_AUTHORIZATION.md。本项目的数学目标为固定PROBLEM.md。

**当前明确数学优先级（2026-10-21 15:49 UTC）：N严格嵌套优先，重点吃透并推广C043/C137的独立预算机制；X暴露交线保留实际并行承担者。** 用户原话及完整转达已逐字追加INSTRUCTIONS；材料为materials/n-priority-c043-c137-20261021/USER_REQUEST.txt与HANDOFF.txt。此新命令替代此前15:41只作状态比较、不改变分工的结论；一般三维CB目标、6研究/总8模型/单在途审核、原模型账户及human-closed均不变。保护现有在途有价值工作，在自然边界逐个调整。完整有原审历史继续高可信，不以“重点吃透”为由整轮重证。

C043现已由sub55全文读phase031最终S/P180行及实际原审；main全文读机制卡C043_PLANE_DISTANCE_SOURCE_BUDGET。其容量无关实际平面距离下界与小容量统一resolvent上预算、任意竞争者约束/换锚分别复用。C137原S及P137–370/Lemma3–6已读；16:08 sub56补齐P1–136基础及真实packet002原审/修订绑定，见C137_SOURCE_BUDGET_FOUNDATIONS.md；main仅全文读卡，不冒称原件个人阅读；16:33 sub55补齐Lemma7 P371–457、D全文及真实原审，P458–647仍未读。不重复已有全核两误差等式或将待证距离定义为预算。新增任务必须写清已解、新缺口、独立输入、CB/原p用途、兄弟边界及R019反检验。实际执行回执见N_PRIORITY_C043_C137_ACK_20261021.md，完成回执后持续研究。

17:08接续状态（非新指令）：C043 phase032完整S/P190行及原审已由sub57补读；原mass/mask/双源/非零组件消费者应继续归历史。C139完整B_all/P1/P2原审由sub56恢复，参考球全频任意竞争体原定理不得退回C138内含中心范围。新capacity全源转移为本项目5b96de983e82c56b；新任务只追实际未付接口，6研究配置见ROUTES。

17:32实际读取更新（非新指令）：sub57已补C137固定packet002 P458–647，结合已有1–457，整份固定P的集体读取已齐；主要尾段与原S逐字相同，没有新增未知内体预算。仍不等于C137其它packet/分支全部理解；main仅全文机制卡。准确正面输入是完整参考全核测试、近该单体的完整原p外逆、在双壁受控类中组合成严格源预算；已知外体近参考不能自动代付未知内体的响应。两新N完整候选独立阅读无缺口但未接受，a16实际合成弱参考容量消费者；X独立整包gate由n16承担，具体实时角色见ROUTES。

17:54执行更新（非新用户指令）：N优先落实为b8的C142弱参考接口与n18的完整a16消费者gate，辅以非解析墙片来源/独立阅读/组合审计；X由sub55持续调查已接受ab6之后的单侧观察输入。C137固定P集体读齐不等于一般内体预算已得；两份未知内体架构没有新独立桥。全部实际角色及历史去重见ROUTES顶部；六研究、单审核不变。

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

exec
/bin/bash -lc 'cat ../fact_graph/facts/e069ec44db95bf21.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: e069ec44db95bf21
problem_id: cb-uniqueness-20261010t153933z
author: stage11r2b
predecessors: [2c98210dc59fde04, 4cd51a75ed22d09d]
glossary_introduces: {}
external_refs: [{"key": "C033_COMPLETE", "authors": [], "title": "Complete carrying exposed-contact dependency: Exposed component rigidity for the original physical pair", "arxiv": null, "year": 2026, "cited_for": "Accumulating-open-set tangent-sheet argument; same/opposite exposed tangency, common-wall propagation, compact exposed transverse circles and rational constant angle. Finite boundary order is taken instead from accepted 2c98210dc59fde04.", "authorship_note": "Historical project manuscript; individual authorship not specified in the carried file.", "commit": "5afeef3da02a27edf671e3b35f90083fd504ec03", "paper_id": "single-far-field-root@5afeef3da02a27edf671e3b35f90083fd504ec03:C033_COMPLETE", "path": "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_125/CB_NEXT_03/topology_T030/candidate002/dependencies/C033_COMPLETE.md", "repository": "ddd99-debug/single-far-field-root", "sha256": "afbfcebe167495aa63ee4085ff068ebca06c07c80f1a46dca0adef5070a7fe3c", "source_status": "Historical proof source only; required argument reconstructed, not an accepted predecessor.", "theorem_id": "Selected assertions 1--3; proof Lemmas A--E"}, {"key": "C044_ORIGINAL_COMPONENTS", "authors": [], "title": "Actual component recombination and nested-pair reduction; New topology, whole-field construction and source proof", "arxiv": null, "year": 2026, "cited_for": "Complete exposed-boundary exhaustion and actual-field disjoint contradiction. Current proof specializes directly to connected original boundaries/materials and proves original-pair strict nesting without constructing replacements.", "authorship_note": "Historical project manuscript; individual authorship not specified in the carried files.", "commit": "5afeef3da02a27edf671e3b35f90083fd504ec03", "paper_id": "single-far-field-root@5afeef3da02a27edf671e3b35f90083fd504ec03:C044", "path": "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_044/phase033/native_phase_033/", "proof_file": "N.md", "proof_sha256": "bf068503870cde5a8ee1e697cd9f02b30464619b2a021e5fd8663f01ab4552d6", "repository": "ddd99-debug/single-far-field-root", "source_status": "Historical proof source only; direct original-CB proof supplied, no hybrid theorem imported.", "statement_file": "S.md", "statement_sha256": "f80c29405b033dd31eb889e0c949e0758bc07fee14e467cddf992b08348756b7", "theorem_id": "S.md(A),(B),(D); N.md Sections 2--4 and 6"}]
---

## statement
# Complete exposed-contact and N/X entrance for the original CB pair

Fix a real number k>0 and a unit vector d in R^3 before choosing any obstacles, and set p(x)=exp(ik d dot x), with coefficient exactly one. For j=1,2 let D_j be a nonempty bounded open subset of R^3 with path-connected material, complete connected compact embedded one-sided C-infinity boundary Gamma_j=boundary(D_j), and connected own exterior G_j=R^3 minus closure(D_j). Here one-sided means that near every boundary point the material and its exterior occupy the two sides of one smooth embedded graph. No restriction on handles or genus is imposed.

Let U_j=p+s_j be the actual sound-soft total field on its complete own exterior: U_j is locally H^1 up to Gamma_j, (Delta+k^2)U_j=0 in G_j, U_j=0 on all of Gamma_j, and s_j is outgoing. Use the full complex far-field normalization
    s_j(r omega)=exp(ikr)F_j(omega)/(4 pi r)+O(r^-2)
for omega in the unit sphere, and assume F_1(omega)=F_2(omega) for every omega. Let nu_j be the unit normal from D_j into G_j and let q_j=partial_nu_j U_j be the actual fluid-side normal source.

Let E be the unbounded connected component of G_1 intersect G_2. Define
    B=Gamma_1 intersect Gamma_2 intersect boundary(E),
    T={x in B: nu_1(x) cross nu_2(x) is nonzero}.
Define C to be the set of x in B for which a neighborhood has coincident original walls, coincident material sides, and a common local exterior half-neighborhood contained in E.

The following conclusions hold.

1. U_1=U_2 on E. The exposed intersection is the disjoint union B=C union T. An exposed contact with nu_1=nu_2 belongs to C; an exposed contact with nu_1=-nu_2 is impossible. The set C is relatively open and closed in each complete Gamma_j, so its common patches propagate to complete connected boundary components of both obstacles. In this CB class C nonempty implies D_1=D_2. Consequently a distinct original pair has C empty and B=T.

2. T is a compact smooth embedded one-dimensional manifold without boundary, possibly empty. It is therefore a finite disjoint union of smooth embedded circles. For each connected circle K in T, the angle
    theta_K=arccos(nu_1 dot nu_2)
is constant on K and belongs to pi Q intersect (0,pi). The opening of the tangent common-fluid wedge is
    alpha_K=pi-theta_K,
so alpha_K/pi is also rational and lies in (0,1). The two exclusive-fluid tangent sectors each have opening theta_K, while the common-material tangent sector has opening alpha_K.

More precisely, at every x in T there is a smooth local coordinate box V with coordinates (a,b,t), where Gamma_1={a=0}, Gamma_2={b=0}, G_1={a>0}, and G_2={b>0} inside V. The whole local common-fluid quadrant {a>0,b>0} is contained in E. Hence the two actual fields glue to a smooth Helmholtz solution on V intersect (G_1 union G_2), and for every Cartesian multiindex beta their complete actual one-sided boundary derivatives satisfy
    partial^beta U_1(x)=partial^beta U_2(x).
In particular grad U_1(x)=grad U_2(x)=0 and q_1(x)=q_2(x)=0. These assertions hold all along every circle. A sufficiently small neighborhood of each whole circle can be chosen so that all its common-fluid points lie in E.

3. The original materials intersect: D_1 intersect D_2 is nonempty. If D_1 and D_2 are distinct, exactly one of the following alternatives holds.

(N) T is empty and, after exchanging the original labels if necessary,
    closure(D_-) is compactly contained in D_+.
Here D_- and D_+ are exactly D_1 and D_2 in some order; no union, intersection, filled obstacle, hybrid, or replacement pair occurs. In this case E=G_+ and the original whole boundaries are disjoint.

(X) T is nonempty and is the finite collection of exposed constant-rational-angle circles described in part 2, with exactly its actual-domain and jet conclusions.

For avoidance of an unintended domain extension, all identifications of the two actual fields are confined to E and the stated local overlaps already proved to lie in E. No equality of U_1 and U_2 on a hidden bounded component of G_1 intersect G_2 is asserted. There is no assertion that hidden intersections are transverse or have finitely many components. No PDE field is assigned to common material; smooth extensions used for finite Taylor arguments are not Helmholtz continuations through material. Neither alternative (N) nor (X) is excluded here. No orthogonal circle, analytic wall, Taylor convergence, absence of resonance, extra illumination, or CB/SC uniqueness is concluded.

## proof
# Proof of the complete original-pair entrance

## 0. Exact dependencies and proof sources

The mathematical predecessors are the accepted native facts
    2c98210dc59fde04
and
    4cd51a75ed22d09d.
Only their following exact portions are used.

Fact 2c98210dc59fde04, part 1 and its opening hypotheses, supplies smoothness of each actual field up to its own complete smooth wall and finite full boundary order at every wall point for every real field Im(exp(-i vartheta)U_j), for each real constant vartheta. Taking vartheta=-pi/2 gives finite order for Re U_j. It imposes no material or boundary connectedness, so the present CB obstacles satisfy its assumptions. We do not redo its boundary-frequency proof or assume that an arbitrarily selected low-order coefficient is nonflat.

Fact 4cd51a75ed22d09d, part 1, supplies U_1=U_2 on the unbounded common-fluid component E for the present same fixed coefficient-one plane and complete FF4 data. Its hypotheses allow the current smooth CB pair. No equality on a hidden component, zero-extension H^2 assertion, or source deletion is taken from it.

The proof technique for exposed contact is from the historical source
C033_COMPLETE, "Complete carrying exposed-contact dependency / Exposed component rigidity for the original physical pair", at
materials/research_archive/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_125/CB_NEXT_03/topology_T030/candidate002/dependencies/C033_COMPLETE.md,
fixed repository commit 5afeef3da02a27edf671e3b35f90083fd504ec03,
SHA256 afbfcebe167495aa63ee4085ff068ebca06c07c80f1a46dca0adef5070a7fe3c.
Its selected assertions 1--3 state: for the same complete sound-soft data, exposed equal-normal contact is local same-side common wall, exposed opposite-normal contact is impossible, common exposed patches propagate to complete boundary components, and the remaining exposed intersection is a finite union of constant-rational-angle transverse circles. Its proof Lemmas A--E are reconstructed in Sections 2--5 below. The source itself and its historical verdict are not premises.

The topology and disjoint-field mechanism were read in historical source C044, "Actual component recombination and nested-pair reduction" (S.md), and "New topology, whole-field construction and source proof" (N.md), at
materials/research_archive/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_044/phase033/native_phase_033/.
Both are at the same fixed commit. Their SHA256 values are respectively
f80c29405b033dd31eb889e0c949e0758bc07fee14e467cddf992b08348756b7
and
bf068503870cde5a8ee1e697cd9f02b30464619b2a021e5fd8663f01ab4552d6.
The precise source assertion used as a guide is C044(A): if T is empty, the union of a general original pair is exhausted by finitely many separated complete outer original material components, and each other original component lies strictly inside one of them or is that same component. C044(B),(D) then exclude disjoint original materials by actual-field gluing. For the present CB hypotheses Sections 6--8 give a direct proof on the original pair. No general component-recombination theorem, newly constructed obstacle, or unverified source assertion is invoked as a black box.

All other steps are proved in this proof. No external published theorem is used to import a missing contact, nesting, or uniqueness assertion.

## 1. Elementary domain facts and the finite Taylor input

Put Omega=G_1 intersect G_2. Since the obstacles are bounded, Omega contains the exterior of some ball, a connected set. Every unbounded component of Omega meets that set, so E is its unique unbounded component. Components of an open subset of R^3 are open: a small ball about any of their points stays in the open set and in the same component. In particular E is open, nonempty, and proper. It is proper because it misses the nonempty open D_1. Thus boundary(E) is nonempty; otherwise E would be both open and closed in connected R^3.

One has
    boundary(E) subset Gamma_1 union Gamma_2.                 (1)
Indeed, a point off both walls either lies inside at least one open material, and then cannot be approached by E, or lies in Omega. In the latter case a connected small ball stays in Omega; if it meets E it lies in the same component E, making its center interior to E rather than a boundary point. This proves (1). Also no point of boundary(E) lies in the interior of either material.

A finite smooth extension across an own wall will be used only to compute Taylor polynomials. Here is an explicit construction adequate for every occurrence. Flatten the graph z=f(s), s in R^2, by t=z-f(s). For a function v(s,t) smooth for t>=0, and a fixed nonnegative integer M, choose real coefficients c_1,...,c_(M+1) satisfying
    sum_(ell=1)^(M+1) c_ell (-ell)^r=1,  0<=r<=M.
The coefficient matrix is a Vandermonde matrix on the distinct numbers -1,...,-(M+1), so it is invertible. For t<0 sufficiently small set
    v_ext(s,t)=sum_(ell=1)^(M+1)c_ell v(s,-ell t);
for t>=0 retain v. The displayed equalities match all normal derivatives through order M and, after tangential differentiation, all mixed derivatives of total order at most M. Thus this is a C^M extension on a smaller chart. It need not satisfy any PDE at t<0.

For u=Re U_j and a wall point translated to 0, fact 2c98210dc59fde04 supplies a least degree m>=1 with nonzero full Taylor term P_m. Choose the preceding finite extension with M>=m+1 when needed. The lower Taylor terms are zero, and differentiating the actual equation on the true side and taking boundary limits yields
    Delta P_m=0.                                            (2)
For m>=2 this follows by equating degree m-2 in Delta u+k^2u=0; for m=1 it holds for every linear polynomial. If the wall has tangent plane z=0 at 0, substitution of a smooth wall parametrization into the zero trace gives
    P_m(s,0)=0.                                             (3)
Only the finite jet is involved in (2),(3).

## 2. The accumulating-open-set tangent-sheet argument

We prove the local assertion needed for both tangencies. Let u be Re U_j in a graph chart with true fluid side z>f(s), zero trace on z=f(s), and let the contact point be (s,z)=(0,0). Let g be another smooth graph with
    f(0)=g(0)=0, Df(0)=Dg(0)=0.
There is no open set A in the s-disk, with 0 in its closure, such that
    g(s)>f(s),  u(s,g(s))=0  for every s in A.                (4)

To prove this, take the finite least degree m from Section 1 and a C^(m+1) extension u_ext. Define on a small full s-disk
    H(s)=integral_0^1 partial_z u_ext(s,f(s)+t(g(s)-f(s))) dt.
For s in A, the whole vertical segment from f(s) to g(s) is on the true solution side or its wall. The fundamental theorem of calculus gives
    (g(s)-f(s)) H(s)=u(s,g(s))-u(s,f(s))=0.
Its positive prefactor gives H=0 on the open set A. Consequently every derivative of H of order at most m-1 is zero on A and, by continuity and accumulation at 0, is zero at 0.

Since f(s),g(s)=O(|s|^2), the homogeneous term of degree m-1 of H is exactly
    partial_z P_m(s,0).                                     (5)
For detail, the derivative of the degree-m field term has degree m-1; its terms containing z acquire strictly higher s degree after substituting z=f+t(g-f)=O(|s|^2). Every higher field term contributes degree at least m, and every lower field term is zero. This proves (5), including m=1. Hence partial_z P_m(s,0)=0.

A harmonic polynomial with both its value and its normal derivative zero on z=0 must be zero. To verify this directly, write P_m=sum_r z^r h_r(s), with h_r=0 beyond its degree. Equations (2),(3),(5) give h_0=h_1=0 and
    (r+2)(r+1)h_(r+2)=-Delta_s h_r
for all nonnegative r. Induction makes every h_r zero, contradicting P_m nonzero. This proves the local assertion.

In particular no cone or thickness estimate on A, no lower bound on g-f, no division by a source amplitude, and no convergence of an infinite Taylor series was used.

## 3. Parallel exposed contact and common-wall propagation

Take x in B.

If nu_1(x)=nu_2(x), translate and rotate to x=0 and these normals equal to e_3. In a sufficiently small cylinder each D_j is z<f_j(s), with f_j(0)=0 and Df_j(0)=0. Choose the cylinder so both graphs stay below a fixed interior top height and above its bottom. Its common exterior is
    z>max(f_1(s),f_2(s)).
It is connected: raise two points to that fixed height, join them horizontally there, and descend. It meets E because x is in boundary(E), so it is wholly contained in E.

At every s with f_2(s)>f_1(s), the point (s,f_2(s)) is in G_1. Approach it from this common exterior. Equality on E and the complete zero trace of U_2 give U_1(s,f_2(s))=0. If the open set {f_2>f_1} accumulates at 0, Section 2 applied to Re U_1 is a contradiction. Exchanging the two indices in this argument also excludes accumulation of {f_1>f_2}. If f_1 and f_2 differed arbitrarily close to 0, an infinite subsequence of such differences would have one of these two signs. They therefore coincide on a smaller disk. The material sides agree, and the common exterior half-chart lies in E. Thus x belongs to C.

If nu_1(x)=-nu_2(x), take nu_1(x)=e_3, and write locally
    D_1={z<f(s)}, D_2={z>g(s)},
with f,g tangent to z=0 at the origin. The local common exterior consists of fibers f(s)<z<g(s) where g>f. Let A be the projection onto the s-disk of the portion of E in a small cylinder containing these graphs between its horizontal faces. The projection of an open set is open. Since x is in boundary(E), there are points of A tending to 0. For s in A the fiber (f(s),g(s)) contains a point of E and is a connected subset of Omega, so the entire fiber lies in E. Letting z increase to g(s) and using U_2's zero trace gives U_1(s,g(s))=0. Section 2, now applied to exactly this accumulating open A and Re U_1, is a contradiction. This uses only the fibers incident to E and makes no claim about inaccessible fibers.

Every exposed intersection is now either in C or has nonparallel normals. The definitions make C and T disjoint, proving B=C union T.

By definition C is relatively open in each Gamma_j. For relative closedness in Gamma_1 take x_l in C with x_l tending to x in Gamma_1. The sets Gamma_2 and boundary(E) are closed, so x lies in B. Smoothness of the normals and nu_1(x_l)=nu_2(x_l) imply nu_1(x)=nu_2(x). The proved same-normal argument puts x in C. This establishes closedness in Gamma_1. The identical sequence argument with Gamma_2 as the containing surface establishes closedness in Gamma_2. A relatively clopen set is a union of complete connected components. In the current class both complete boundaries are connected, so C nonempty forces
    Gamma_1=Gamma_2=C.

This equality of boundaries implies equality of the obstacles under the given connected-exterior hypotheses. The connected G_1 avoids Gamma_2 and lies in the disjoint union D_2 union G_2; it meets G_2 near infinity, so G_1 is contained in G_2. Applying this argument to connected G_2 and Gamma_1 gives the reverse inclusion. One-sidedness implies closure(G_j)=G_j union Gamma_j and D_j=R^3 minus closure(G_j), so D_1=D_2. Thus a distinct pair has no exposed common patch or exposed parallel tangency.

## 4. Local exposed transverse geometry, closedness, and compactness

At x in T choose smooth local wall defining functions a,b positive on G_1,G_2 respectively. Their gradients are independent at x. Add a coordinate t whose differential is nonzero along the intersection of their tangent planes. The inverse function theorem supplies a sufficiently small rectangular coordinate box V in (a,b,t). There the two walls are a=0 and b=0, and their only intersection is the t-axis a=b=0.

The common-fluid quadrant a>0,b>0 in this box is connected. Because x is exposed, it meets E, and therefore it is wholly contained in E. Every point of the local t-axis is in its closure and outside E, so is in boundary(E). Shrinking the box retains nonparallel normals throughout its axis. Consequently T in this box is the entire smooth open axis interval. This proves the local embedded-manifold assertion, with no local boundary.

For global closedness, take any convergent sequence x_l in T. Its limit x is in the closed set Gamma_1 intersect Gamma_2 intersect boundary(E), which is bounded. If its normals remain nonparallel then x is in T. Opposite limiting normals are forbidden by Section 3. If the limiting normals agree, Section 3 gives coincident walls on a neighborhood of x, in which there are no transverse intersection points; this contradicts x_l tending to x. Thus every limit lies in T. It is closed and bounded in R^3, hence compact. This is the step that excludes accumulation through either sort of tangency and accumulation onto a common boundary component; local transversality alone would not have proved it.

For completeness, finitely many connected interval charts cover this compact manifold, and every such chart lies in a single connected component. There are therefore only finitely many components. Each is a circle: the smooth unit vector field
    V_T=(nu_1 cross nu_2)/|nu_1 cross nu_2|
is tangent and never zero. On a compact component its integral curves exist for all real times. Each orbit is open by a one-dimensional flow chart, so connectedness forces one orbit to be the whole component. A nonperiodic orbit would give a bijective local diffeomorphism from R onto the component, hence a homeomorphism, contradicting compactness. Thus the orbit has a positive period; the closed subgroup of its periods is discrete because the flow is locally injective, and is LZ for some L>0. The induced map R/(LZ) onto the component is a bijective local diffeomorphism and gives a smooth circle. The original local submanifold charts give its embedded, rather than merely immersed, inclusion.

The neighborhoods V just constructed cover every circle. The common-fluid portion of each lies in E; their union is a neighborhood of the whole circle with the same property. If a metric tubular neighborhood is desired, compactness of the circle places a sufficiently small one inside this union. No conclusion about the geometry outside these exposed neighborhoods is used.

## 5. Complete jets and the constant rational angle

On the common-fluid quadrant from Section 4, U_1=U_2. Equality of all Cartesian derivatives holds there because both are smooth solutions on open own-fluid domains. At x on the local axis take a sequence from that quadrant to x. Smoothness up to each own wall gives
    partial^beta U_1(x)=partial^beta U_2(x)
for every multiindex beta. On V intersect (G_1 union G_2) the two fields therefore glue on their open overlap to a smooth solution of the same Helmholtz equation. They are not defined by this gluing in the common material.

Their zero wall traces imply grad U_j(x)=q_j(x)nu_j(x). The two gradients coincide, and independent real normals are also linearly independent over C, forcing q_1(x)=q_2(x)=0 and the common gradient to vanish.

To analyze the angle, use Re U_1 and its common finite jet with Re U_2. By fact 2c98210dc59fde04 its leading polynomial P_m at x is nonzero and harmonic. The zero trace of each actual field makes it vanish on that wall's tangent plane. Take orthonormal coordinates (y_1,y_2,z) with the z-axis their intersection line and write
    P_m=sum_(a=0)^m z^a p_a(y_1,y_2).
Choose the largest a for which p_a is nonzero. Harmonicity gives Delta_y p_a=0, since the potentially contributing coefficient p_(a+2) is zero. Vanishing of P_m on either tangent plane makes every p_a zero on the corresponding line in the y-plane. The selected p_a has degree n=m-a>0, since a nonzero constant cannot vanish on a line.

Let theta=arccos(nu_1 dot nu_2), so 0<theta<pi. In the oriented normal plane, the intersection of the two half-planes nu_j dot y>0 is the common-fluid tangent sector. Each allowed half-circle of directions has width pi, and their center directions differ by theta, so their overlap has width
    alpha=pi-theta,  0<alpha<pi.                             (6)
Choose polar angle phi so its two boundary rays are phi=0 and phi=alpha. The common-material sector is its negative and has the same width; the remaining two sectors have width theta.

A homogeneous harmonic polynomial of positive degree n in two variables is
    p_a(r,phi)=r^n(A cos(n phi)+B sin(n phi)).
This follows by inserting r^n h(phi) into the planar Laplacian, giving h''+n^2h=0. Vanishing on phi=0 gives A=0, and nonzero p_a gives B nonzero. Vanishing on phi=alpha then gives sin(n alpha)=0. Hence alpha/pi is rational and, by (6), theta/pi is rational.

The angle theta is continuous on each connected component of T. A continuous image of a connected set in R is an interval, whereas an interval with distinct endpoints contains irrational multiples of pi. Because this image lies in pi Q intersect (0,pi), it is a single point. This proves both constant angles. No constancy of the order m, uniform choice of leading amplitude, or analytic wall has been assumed.

## 6. The complete exposed boundary when T is empty

From now on suppose D_1 is distinct from D_2 and T is empty. Section 3 gives C empty, so
    Gamma_1 intersect Gamma_2 intersect boundary(E) is empty. (7)

For j=1,2 put S_j=Gamma_j intersect boundary(E). It is relatively closed in Gamma_j. To prove relative openness, take x in S_j. By (7) it is not on the other wall. It cannot be in the other material, by (1) and exposure, so it is in the other own exterior. Choose a sufficiently small own-wall chart whose closure avoids the other material and wall. Its exterior half-chart is connected and meets E, so belongs to E. All points of its wall patch are therefore in boundary(E), proving the required openness.

Connectedness of the entire original Gamma_j now gives
    S_j is either empty or all of Gamma_j.                  (8)
At least one is all, since boundary(E) is nonempty and satisfies (1). This proves complete exposure exhaustion for the original CB pair without first recombining any materials.

## 7. Both original boundaries cannot be exposed

Suppose both S_1=Gamma_1 and S_2=Gamma_2. Equation (7) makes the two boundaries disjoint. Neither can meet the other's material because it lies in boundary(E); hence
    Gamma_1 subset G_2,  Gamma_2 subset G_1.                 (9)

We first show closure(D_1) and closure(D_2) are disjoint. The connected material D_1 avoids Gamma_2, by (9). Since R^3 minus Gamma_2 is the disjoint union of the open sets D_2 and G_2, connectedness puts D_1 entirely in one of them. It cannot be contained in D_2: that would imply closure(D_1) subset closure(D_2), contradicting the nonempty Gamma_1 subset G_2 in (9). Thus D_1 subset G_2. Its closure misses the open D_2, and (9) says its interior and boundary also miss Gamma_2. Therefore closure(D_1) misses closure(D_2). This uses actual material connectedness, not merely a property of a newly formed union.

We next prove Omega=E without assuming that two own exteriors automatically have connected intersection. Let H=Omega minus E. It is open, as a union of the other open components of Omega, and bounded, since E contains the entire far exterior. If H were nonempty, its boundary would be nonempty. Every point of boundary(H) is outside Omega: at an Omega point a small connected ball belongs either to E or to one of the other components, and so cannot be a boundary point of H. Since closure(H) lies in closure(Omega), it follows that
    boundary(H) subset boundary(Omega) subset Gamma_1 union Gamma_2.
At any such point only one wall is present because the two closed obstacles are disjoint. Its sufficiently small common-fluid region is the connected exterior half-chart. That half-chart lies in E, since every original wall point is exposed. But points of H approaching this boundary point would have to lie in the same half-chart, which is impossible. Thus H is empty.

Because the closed obstacles are disjoint, the two open sets G_1 and G_2 cover R^3. On their overlap Omega=E the actual fields agree. They glue to an entire smooth Helmholtz solution U. The difference s=U-p is an entire Helmholtz solution and agrees with either original outgoing scattered field near infinity.

Here is the elementary outgoing uniqueness argument for this entire field. For an orthonormal spherical-harmonic basis Y_lm, with -Delta_(S^2)Y_lm=l(l+1)Y_lm, project s(r omega) onto Y_lm. Each radial coefficient c_lm(r) solves
    c_lm''+(2/r)c_lm'+[k^2-l(l+1)/r^2]c_lm=0
on r>0. Its two independent solutions are the spherical Hankel functions h_l^(1)(kr) and h_l^(2)(kr). The Sommerfeld condition removes the second coefficient: its leading term is a nonzero multiple of exp(-ikr)/r and (partial_r-ik) of that term has nonzero order r^-1, whereas the first Hankel term has this residual of order r^-2. Radial ODE uniqueness keeps the same outgoing coefficient for all r>0. But h_l^(1)(kr) has a nonzero singular leading term of order r^(-l-1) at 0, whereas c_lm(r) is bounded there because s is smooth. Its coefficient must also be zero. Completeness of the Y_lm then gives s=0 on every sphere and throughout R^3.

Consequently U=p. On any original wall its value is also the limit of the zero trace of its original total field, so p would vanish there. This contradicts |p(x)|=1 for every real x and the nonempty boundary of the nonempty bounded obstacle. Thus both complete original boundaries cannot be exposed.

## 8. Exactly one exposed boundary gives the original strict nesting

By Sections 6--7, exactly one complete boundary is exposed. Exchange the original labels and call its obstacle D_+, the other D_-. Then
    boundary(E)=Gamma_+,  Gamma_- intersect boundary(E)=empty.
We have E subset G_+. It is relatively open in G_+, and its relative boundary is contained in boundary(E) intersect G_+, which is empty. Thus it is relatively closed as well. The given connectedness of G_+ and nonemptiness of E imply
    E=G_+.                                                   (10)

D_- is disjoint from E, so (10) gives D_- subset closure(D_+). In fact D_- subset D_+: an interior point of the open D_- cannot lie on Gamma_+, since every neighborhood of a one-sided smooth wall point contains G_+ points, contradicting that inclusion. Therefore closure(D_-) subset closure(D_+).

If closure(D_-) met Gamma_+, the intersection point could not be interior to D_- by the preceding argument, so would lie in Gamma_- intersect Gamma_+ intersect boundary(E). This contradicts (7). Hence closure(D_-) is a subset of D_+. It is compact because D_- is bounded, and disjoint from the closed boundary Gamma_+, so it is compactly contained in D_+. Equation (10) also proves the asserted equality of the unbounded common exterior with the original outer own exterior. The entire argument has retained the two original obstacles.

## 9. Material intersection and exhaustiveness

If D_1=D_2, nonempty material intersection is part of the hypotheses. For a distinct pair with T empty, Section 8 gives strict nesting of the nonempty original material, so again the materials intersect.

For a distinct pair with T nonempty, take a transverse exposed point. In the local coordinates of Section 4 the nonempty quadrant a<0,b<0 belongs to D_1 intersect D_2. Thus the original materials intersect in this case as well.

The conditions T empty and T nonempty are exclusive and exhaustive. Sections 6--8 prove (N) exactly in the former case, and Sections 4--5 prove all of (X) in the latter. In particular, strict nesting cannot occur in (X), because strict nesting makes the two original boundaries disjoint. This completes the claimed N/X entrance.

All component and compactness statements refer to the exposed set T. The proof never assigns equality to an inaccessible common-fluid component. The only artificial extensions were the finite C^M extensions in Section 1, used for Taylor coefficients; no Helmholtz equation was imposed there. The fields used in the gluing argument in Section 7 were the original actual fields on their true open exteriors, whose union was proved to be all of R^3 in that contradiction case. This argument supplies no exclusion of either surviving alternative and no general uniqueness theorem.

## intuition
The actual finite boundary order excludes every accessible tangent secondary zero wall. This closes the transverse set before applying compactness. When the exposed transverse set is empty, CB boundary connectedness makes each original whole boundary either exposed or unexposed; two exposed boundaries would glue the actual fields to an impossible entire outgoing solution, so exactly one exposes the original outer obstacle and forces strict nesting. Hidden fluid is never silently identified.

exec
/bin/bash -lc "rg -n '\"X\"|\"N\"|FF4|CB|SC' ../fact_graph/glossary.json" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 exited 2 in 0ms:
rg: ../fact_graph/glossary.json: IO error for operation on ../fact_graph/glossary.json: No such file or directory (os error 2)

exec
/bin/bash -lc 'cat ../fact_graph/facts/0ba9435267191a4a.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: 0ba9435267191a4a
problem_id: cb-uniqueness-20261010t153933z
author: stage11n
predecessors: []
glossary_introduces: {}
external_refs: [{"key": "CHHMB2021", "authors": ["Simon N. Chandler-Wilde", "David P. Hewett", "Andrea Moiola", "Jeanne Besson"], "title": "Boundary element methods for acoustic scattering by fractal screens", "arxiv": "1909.05547v2", "year": 2021, "doi": "10.1007/s00211-021-01182-y", "cited_for": "Lemma 2.5, with Definition 2.2 and Sections 2.1–2.3: eventual uniform invertibility and strong convergence for each fixed ambient antilinear load on Mosco-convergent closed subspaces, applied in proof Section 1 to H^1(B_L) with free outer trace and the actual coefficient-one incident-plane load.", "arxiv_url": "https://arxiv.org/abs/1909.05547v2", "grounding": "stage11n round15: exact Matlas authors/title/Lemma 2.5 query returned three unrelated theorems. Official arXiv v2 submission history and publisher Lemma 2.5 checked as fallback. Saved published text lines 252–489, including definitions and the complete proof, read directly; no screen-specific theorem imported. Latest arXiv history lists v2 (2021-02-01); version of record 2021-02-24. Targeted DOI correction search and publisher page found no correction; this is not exhaustive erratum coverage.", "paper_id": "DOI:10.1007/s00211-021-01182-y", "primary_url": "https://link.springer.com/article/10.1007/s00211-021-01182-y", "published_version": "Numerische Mathematik 147 (2021), 785–837; lemma/proof pp.793–794", "theorem_id": "Lemma 2.5"}]
---

## statement
# One reference obstacle versus all strictly nested competitors

Fix \(k>0\) and \(d\in\mathbb S^2\), and retain the incident field

\[
p(x)=e^{ikd\cdot x}
\]

with coefficient exactly one. Write \(B_r(0)=\{x\in\mathbb R^3:|x|<r\}\)
for \(r>0\), \(C\triangle E=(C\setminus E)\cup(E\setminus C)\) for the
symmetric difference of two sets, and \(K\Subset O\) when \(K\) is a
compact subset of the open set \(O\). An admissible obstacle here is a nonempty
bounded open subset of \(\mathbb R^3\) with compact, embedded, one-sided
\(C^\infty\) boundary and connected complete exterior. A legal CB obstacle
additionally has path-connected material and connected complete boundary.
For an admissible obstacle \(C\), put
\(G_C=\mathbb R^3\setminus\overline C\). Let \(U_C=p+s_C\) be its actual
sound-soft total field: \((\Delta+k^2)U_C=0\) on all of \(G_C\), its trace
is zero on all of \(\partial C\), and \(s_C\) is outgoing, meaning
\((\partial_r-ik)s_C(r\theta)=o(r^{-1})\) uniformly in \(\theta\).
Define its full
complex far field by

\[
s_C(r\theta)=\frac{e^{ikr}}{4\pi r}F_C(\theta;d,k)+O(r^{-2}),
\qquad \theta\in\mathbb S^2.
\]

Let \(u_C\in H^1_{\rm loc}(\mathbb R^3)\) be \(U_C\) on \(G_C\) and
zero in \(C\); this is the zero extension of the total field, not of the
scattered field. For a compact set \(K\subset\mathbb R^3\), use the
Newtonian capacity

\[
\operatorname{cap}_N(K)=\inf\left\{
 \int_{\mathbb R^3}|\nabla\eta|^2:
 \eta\in C_c^\infty(\mathbb R^3;\mathbb R),\quad
 \eta\ge1\text{ on a neighborhood of }K\right\}.
\]

For a bounded smooth open set \(C\), \(\lambda_2(C)\) denotes the second
eigenvalue, counted with multiplicity, of the real Dirichlet form
\(v\mapsto\int_C|\nabla v|^2\) with domain \(H^1_0(C;\mathbb R)\).

Fix one admissible reference obstacle \(A_0\) and a radius \(R>0\) with
\(\overline{A_0}\subset B_R(0)\). Set \(U_0=U_{A_0}\),
\(u_0=u_{A_0}\), and \(G_0=G_{A_0}\). The two independent reference
assumptions are exactly

\[
 U_0(x)\ne0\quad\text{for every }x\in G_0,
 \qquad \lambda_2(A_0)>k^2.                         \tag{R}
\]

**Proposition.** There exists
\(\varepsilon=\varepsilon(A_0,k,d,R)>0\) such that every legal CB
obstacle \(D\) satisfying

\[
 \overline D\subset B_R(0),\qquad
 \operatorname{cap}_N\bigl(\overline{D\mathbin\triangle A_0}\bigr)
 <\varepsilon                                             \tag{C}
\]

has the following property. There is no legal CB obstacle \(B\) for
which

\[
 F_D(\theta;d,k)=F_B(\theta;d,k)\quad\text{for all }\theta\in\mathbb S^2
                                                               \tag{F}
\]

and either

\[
 \overline D\Subset B
 \qquad\text{or}\qquad
 \overline B\Subset D.                                    \tag{N}
\]

The radius, shape, topology, curvature, wall separation, and distance
from \(A_0\) of the competitor \(B\) have no initial bound. The smallness
condition (C) applies to \(D\) alone. The threshold is qualitative and
depends only on the displayed fixed data. No capacity power law is
asserted. Neither nonvanishing of \(U_D\) nor a weighted pointwise
comparison at its moving boundary is a hypothesis or a conclusion.

This is exclusion of strictly nested competitors in a one-obstacle
capacity neighborhood. It makes no assertion about competitors with
intersecting original boundaries, about a full singleton far-field
fiber for every such \(D\), or about coverage of general CB geometry
by these neighborhoods. No reference assumption beyond (R),
smoothness, connected exterior, and the fixed enclosing ball is used.

## proof
# Proof of the one-body capacity N-neighborhood proposition

Original argument: stage11a, round13. Submission version prepared by
stage11n, round15, with source and notation clarifications.
The proof uses the stated external Hilbert-space lemma and supplies
the domain and scattering arguments below. It uses no native fact
as a logical predecessor. Historical attributions are stated in
Section 6; they are not substitutes for these arguments.

Throughout, the frequency, direction, incident coefficient and FF4
normalization are those in the statement. All actual fields are the
responses to that one fixed incident plane. Sobolev spaces are complex
unless a real space is specified. Forms are linear in their first
argument. Every zero extension below is across a zero Dirichlet trace;
no global source-free equation for that extension is asserted.

## 1. The qualitative response input and its exact applicability

We first establish the precise application of the existing Mosco
framework needed here. If \(D_n\) are admissible obstacles contained in
the fixed \(B_R\) and

\[
 c_n:=\operatorname{cap}_N(K_n)\longrightarrow0,
 \qquad K_n=\overline{D_n\mathbin\triangle A_0},             \tag{1}
\]

then, for each fixed \(L>R\),

\[
 u_{D_n}\longrightarrow u_0\quad\text{strongly in }H^1(B_L).
                                                               \tag{2}
\]

This is qualitative fixed-load continuity; it is not the new
arbitrary-competitor step. The argument below checks both Mosco
conditions and the actual outgoing load, rather than importing the
unverified quantitative/source-transfer candidate of stage11n.

### 1.1 Capacity cutoffs and the two Mosco conditions

The homogeneous Sobolev inequality in \(\mathbb R^3\), in the convention
\(\|v\|_6\le C_S\|\nabla v\|_2\) for compactly supported \(H^1\)
functions, gives

\[
 |K_n|^{1/3}\le C_S^2 c_n,
 \qquad |D_n\mathbin\triangle A_0|\longrightarrow0.         \tag{3}
\]

To see the first inequality, take any capacity test that is at least
one near \(K_n\), use
\(|K_n|^{1/3}\le\|\eta\|_6^2\le C_S^2\|\nabla\eta\|_2^2\),
and take the infimum. This also proves the stated volume implication.

Fix \(R<R'<L\). Truncate capacity tests between zero and one, then
multiply them by a fixed smooth cutoff supported in \(B_{R'}\) and
equal to one on a neighborhood of \(\overline{B_R}\). The resulting
\(H^1\) functions \(\eta_n\) satisfy

\[
 0\le\eta_n\le1,\quad \eta_n=1\text{ near }K_n,\quad
 \operatorname{supp}\eta_n\subset B_{R'},\quad
 \|\eta_n\|_{H^1(\mathbb R^3)}\longrightarrow0.              \tag{4}
\]

Indeed, choose the initial gradient energies at most \(c_n+1/n\).
Their \(L^6\) norms tend to zero by Sobolev. On the fixed support of the
spatial cutoff, Hölder bounds their \(L^2\) norms by those \(L^6\)
norms. The product rule proves (4). This is a localized Newtonian
capacity argument; it does not identify its constants with those of
nonhomogeneous capacity.

Use the fixed ambient space and the actual inner-zero spaces

\[
 H=H^1(B_L),\qquad V_C=\{v\in H:v=0\text{ a.e. in }C\}.
                                                               \tag{5}
\]

For each smooth volume obstacle, membership in (5) is equivalent to
zero extension of an exterior \(H^1\) function with zero trace on its
whole inner wall. It also implies that the quasi-continuous
representative is zero quasi-everywhere on \(\overline C\). Only these
smooth volume obstacles are being used. The outer spherical trace is
free; (5) is not \(H^1_0(B_L\setminus\overline C)\).

The weak condition is as follows. Suppose, also along any subsequence,
\(v_n\in V_{D_n}\) and \(v_n\rightharpoonup v\) in \(H\). Fixed-ball
Rellich compactness and the bounded embedding \(H^1(B_L)\to L^6(B_L)\)
give, after extraction, strong \(L^2\) convergence and

\[
 \|v_n\|_{L^2(A_0)}^2
 \le |A_0\setminus D_n|^{2/3}\|v_n\|_{L^6(B_L)}^2
 \longrightarrow0.                                      \tag{6}
\]

Consequently \(v=0\) a.e. in \(A_0\), so \(v\in V_{A_0}\).

For strong recovery, smooth functions on \(\overline{B_L}\) that vanish
on a neighborhood of \(\overline{A_0}\) are dense in \(V_{A_0}\).
Here is why the fixed smooth reference suffices for this assertion.
Extend across the outer sphere in fixed charts. Near the inner wall,
the zero trace and the one-dimensional Hardy inequality in flattened
normal coordinates give local integrability of
\(|v|^2/\operatorname{dist}(x,\partial A_0)^2\) on the exterior side.
Multiplying by a cutoff that is zero at distance at most \(t\) and one
at distance at least \(2t\) changes \(v\) by a quantity tending to zero
in \(H^1\): the extra gradient is bounded by that Hardy integrand on a
shrinking collar. The integrals of both this integrand and
\(|\nabla v|^2\) on that collar tend to zero. Mollification at a radius
smaller than its remaining distance from \(\overline{A_0}\) then gives
the claimed dense class. This uses charts only for the fixed \(A_0\),
not a uniform family of charts for \(D_n\).

For a member \(v\) of this dense class, set
\(v_n=(1-\eta_n)v\). On \(D_n\cap A_0\) it vanishes because \(v\)
does; on \(D_n\setminus A_0\) it vanishes because \(\eta_n=1\).
Thus \(v_n\in V_{D_n}\), and the bounded first derivatives of this
fixed \(v\), together with (4), give \(v_n\to v\) in \(H\). A diagonal
choice after approximating any element of \(V_{A_0}\) gives recovery
for every element. Equations (6) and this recovery prove exactly both
conditions of Mosco convergence of the closed subspaces in (5).

### 1.2 The complete outgoing form and the unchanged load

Let \(S_L=\partial B_L\), let \(\gamma\) denote the outer trace, and
let \(T_{k,L}:H^{1/2}(S_L)\to H^{-1/2}(S_L)\) be the exact outgoing
exterior Dirichlet-to-Neumann map, with normal pointing out of the
ball. The fixed form on \(H\) is

\[
 a(v,w)=\int_{B_L}\bigl(\nabla v\cdot\nabla\overline w
                       -k^2v\overline w\bigr)
           -\langle T_{k,L}\gamma v,\gamma w\rangle .       \tag{7}
\]

The exact outgoing form and the following sphere construction already
occur in reviewed C043 phase031, foundation F; the exact historical
source is identified in Section 6. The needed form properties are
verified here. In orthonormal spherical harmonics the full DtN eigenvalues are

\[
 t_\ell=k\frac{(h_\ell^{(1)})'(kL)}{h_\ell^{(1)}(kL)}.
\]

Here \(\ell=0,1,\ldots\) is the harmonic degree and
\(h_\ell^{(1)}=j_\ell+i y_\ell\) is the spherical Hankel function,
formed from the spherical Bessel functions \(j_\ell,y_\ell\).
The real-frequency denominators are nonzero by the Wronskian. With
\(T_{0,L}\) having eigenvalues \(- (\ell+1)/L\), the difference
\(T_{k,L}-T_{0,L}\) has coefficients \(O((\ell+1)^{-1})\), hence is
compact from \(H^{1/2}\) to \(H^{-1/2}\). The form

\[
 a_0(v,w)=\int_{B_L}\nabla v\cdot\nabla\overline w
                  -\langle T_{0,L}\gamma v,\gamma w\rangle
\]

is coercive on \(H^1(B_L)\). For its lower bound, a unit \(H^1\)
sequence with gradients and outer traces tending to zero would have
a strongly \(L^2\) convergent subsequence to a constant with zero outer
trace. Its full \(H^1\) norm would then tend to zero, a contradiction.
The trace inequality gives the upper bound. The remaining volume
term in (7) is compact by Rellich. These statements retain every low
and high angular mode.

On \(V_{A_0}\), the kernel of (7) is zero: extend a homogeneous solution
by the exact outgoing exterior solution. The imaginary Green identity
and the strictly positive imaginary parts of all the \(t_\ell\) force
its outer trace to be zero. The exterior extension is then zero, and
unique continuation on the connected \(G_0\) forces the whole field
to be zero. The coercive-plus-compact Fredholm alternative gives
invertibility. This is an exterior argument; there is no condition on
the interior Dirichlet spectrum or on any shell spectrum.

The exact reference for the abstract convergence step is:
S. N. Chandler-Wilde, D. P. Hewett, A. Moiola, J. Besson,
*Boundary element methods for acoustic scattering by fractal screens*,
Numerische Mathematik 147 (2021), 785–837, **Lemma 2.5**,
paper_id `DOI:10.1007/s00211-021-01182-y`, arXiv `1909.05547v2`.
Its applicable statement is the following. If closed subspaces
\(W_n\) of a fixed complex Hilbert space \(H\) Mosco-converge to a
closed subspace \(W\), and a fixed bounded sesquilinear form is a
coercive form plus a compact form and is invertible on \(W\), then its
restrictions to \(W_n\) are eventually uniformly invertible. For each
fixed continuous ambient antilinear load, the variational solutions
in \(W_n\) converge strongly in \(H\) to the solution in \(W\).
Definitions 2.2 and the full proof of Lemma 2.5 were read in the
published version. Its Hilbert-space lemma allows arbitrary \(W\);
none of its screen geometry is imported here.

In our application the single ambient load is exactly

\[
 f_p(w)=\langle\partial_r p-T_{k,L}(p|_{S_L}),\gamma w\rangle.
                                                               \tag{8}
\]

Indeed, integration by parts on the true exterior portion of the
ball, with zero test trace on its inner wall, gives

\[
 a(u_C,w)=f_p(w)\qquad(w\in V_C).                           \tag{9}
\]

The outer relation in (9) says that \(u_C-p\) is the trace of the
outgoing scattered field; thus the solution is the actual fixed-p
total field after zero extension. All hypotheses of Lemma 2.5 have
now been checked for \(W_n=V_{D_n}\), \(W=V_{A_0}\). This proves (2).
The load (8) has neither a changing amplitude nor a smooth entire
remainder depending on \(n\).

The sequential assertion (2) is uniform in the required qualitative
sense. For every fixed \(L>R\) and \(\delta>0\), some \(c_*>0\)
ensures \(\|u_D-u_0\|_{H^1(B_L)}<\delta\) for every admissible \(D\)
in the fixed ball with capacity defect less than \(c_*\). Otherwise
choose successive violations with defects below \(1/n\) and apply
(2). In particular there is a uniform response bound on a sufficiently
small capacity neighborhood. No power of capacity or numerical value
of \(c_*\) is deduced from this lemma.

## 2. Persistence of the second eigenvalue gap

There is \(c_{\rm sp}>0\), depending only on the fixed reference,
frequency and enclosing ball, such that

\[
 \lambda_2(D)>k^2
 \quad\text{whenever}\quad
 \overline D\subset B_R,
 \quad\operatorname{cap}_N(\overline{D\triangle A_0})<c_{\rm sp}.
                                                               \tag{10}
\]

It suffices to prove this lower stability directly; no assertion of
complete spectral convergence is needed. If (10) fails, choose
\(D_n\) as in (1) with \(\lambda_2(D_n)\le k^2\). Choose its first
two real Dirichlet eigenfunctions \(\phi_{n,1},\phi_{n,2}\)
orthonormal in \(L^2(D_n)\), retaining multiplicities, and extend
them by zero to a fixed ball \(B_L\), \(L>R\). Their gradient energies
are bounded by \(k^2\), so a common subsequence converges weakly in
\(H^1_0(B_L)\) and strongly in \(L^2(B_L)\) to
\(\phi_1,\phi_2\). The limits remain orthonormal.

Outside \(A_0\), the possible support is confined to \(D_n\setminus
A_0\), whose volume tends to zero. Hölder and the uniform \(L^6\)
bound imply

\[
 \|\phi_{n,j}\|_{L^2(B_L\setminus A_0)}^2
 \le |D_n\setminus A_0|^{2/3}\|\phi_{n,j}\|_6^2\to0.
\]

Hence the limits vanish outside \(A_0\). Since \(A_0\) is smooth,
their restrictions are in \(H^1_0(A_0;\mathbb R)\): the two-sided
\(H^1\) traces agree across its wall, and the exterior trace is zero.
For every real pair \((a,b)\), weak lower semicontinuity gives

\[
 \int_{A_0}|\nabla(a\phi_1+b\phi_2)|^2
 \le \liminf_n\int_{D_n}|\nabla(a\phi_{n,1}+b\phi_{n,2})|^2
 \le k^2(a^2+b^2).
\]

The squared \(L^2\) norm of this limit is \(a^2+b^2\). Its
two-dimensional span contradicts \(\lambda_2(A_0)>k^2\) by min–max.
This proves (10). The normalization here is only that of variational
test eigenfunctions; no physical shell field is normalized anywhere
in the proof.

## 3. Uniform confinement of arbitrary larger matched competitors

Fix first an observation ball \(B_{L_0}\), \(L_0>R\), and two fixed
concentric collars between \(\overline{B_R}\) and \(S_{L_0}\).
The conclusion of Section 1 bounds \(u_D\) in \(H^1(B_{L_0})\) on
some capacity neighborhood using only \(A_0,k,d,R,L_0\). On these
collars \(s_D=u_D-p\) solves the homogeneous Helmholtz equation on a
fixed domain. Interior elliptic estimates therefore bound its full
Cauchy data on a fixed sphere \(S_\rho\), \(R<\rho<L_0\), uniformly
over that neighborhood.

For \(|x|>\rho\) the outgoing Green representation is

\[
 s_D(x)=\int_{S_\rho}
 \left[s_D(y)\partial_{\nu_y}\Phi_k(x-y)
              -\Phi_k(x-y)\partial_{\nu_y}s_D(y)\right]dS_y,
 \quad \Phi_k(z)=\frac{e^{ik|z|}}{4\pi|z|},                \tag{11}
\]

where \(\nu_y\) points out of the ball. For \(|x|\ge2\rho\),
both kernels in (11) are bounded by a fixed constant times
\(|x|^{-1}\). The uniform Cauchy bound yields a fixed \(C_{\rm tail}\)
with

\[
 |s_D(x)|\le C_{\rm tail}/|x|\qquad(|x|\ge2\rho).
\]

Choose once and for all \(M>\max\{R,2\rho,2C_{\rm tail}\}\).
Then

\[
 |U_D(x)|\ge\tfrac12\qquad(|x|\ge M)                    \tag{12}
\]

for every \(D\) in that small neighborhood. This is only a far-region
estimate; it says nothing about zeros near \(\partial D\).

Suppose \(\overline D\Subset B\) and the original FF4 data match.
The common exterior is exactly the connected \(G_B\). Rellich and
unique continuation give \(U_D=U_B\) on \(G_B\). If
\(\max_{x\in\overline B}|x|\ge M\), take a point of that maximum.
It is on \(\partial B\), is outside \(\overline D\), and is approached
along its outward radial ray from \(G_B\). Equality of the actual
fields and the complete zero trace of \(U_B\) give \(U_D=0\) there,
contradicting (12). Consequently

\[
 \overline B\subset B_M.                                  \tag{13}
\]

The choice order is important: the fixed-radius response bound gives
\(C_{\rm tail}\), which gives \(M\), before any competitor is
chosen. Thus (13) is a conclusion, not a hidden bound on \(B\).
This is the C043 farthest-point confinement mechanism, with a uniform
response bound replacing closeness to the free plane. After (13) we
may fix a larger \(L>M\) and apply (2) on that ball as well.

## 4. Exclusion of all larger competitors: the full restriction limit

Suppose no positive capacity threshold excludes the larger nesting
order. Choose legal pairs \((D_n,B_n)\) with (1),
\(\overline{D_n}\Subset B_n\), and matching original FF4 data.
Discard finitely many indices so that Section 3 gives (13) for all
of them. Fix \(L>M\), and write \(u_n=u_{D_n}\) on \(B_L\).
Section 1 gives

\[
 u_n\to u_0\text{ strongly in }H^1(B_L).                   \tag{14}
\]

Use the **complete** shells and their actual, unscaled restrictions

\[
 \Omega_n=B_n\setminus\overline{D_n},\qquad
 w_n=\mathbf1_{\Omega_n}u_n\quad\text{on }B_L.              \tag{15}
\]

Strict nesting makes the two complete walls disjoint smooth surfaces.
The restriction of \(U_{D_n}\) to \(\Omega_n\) has zero trace on the
inner wall by its own boundary condition. Its zero trace on the outer
wall follows from its equality to \(U_{B_n}\) on \(G_{B_n}\) and
smoothness of \(U_{D_n}\) through that wall. It is therefore in
\(H^1_0(\Omega_n)\). Its zero extension in (15) satisfies

\[
 w_n\in H^1_0(B_L),\qquad
 \nabla w_n=\mathbf1_{\Omega_n}\nabla u_n\quad\text{a.e.},
 \qquad \|\nabla w_n\|_2^2=k^2\|w_n\|_2^2.                \tag{16}
\]

The last identity tests the Helmholtz equation within the full shell.
No distributional Helmholtz equation across either wall is used;
the physical surface sources are not discarded. No connectedness of
\(\Omega_n\) is assumed, and no component is selected or removed.

Each \(w_n\ne0\). The shell is a nonempty open subset of the connected
\(G_{D_n}\); if its actual total field vanished there, unique
continuation would make it vanish on that entire exterior, contradicting
\(U_{D_n}=p+O(|x|^{-1})\) at infinity. Applying the homogeneous Sobolev
inequality to the zero extension of \(w_n\), then Hölder on its
support and (16), gives

\[
 \|w_n\|_2\le |\Omega_n|^{1/3}\|w_n\|_6
     \le C_S k |\Omega_n|^{1/3}\|w_n\|_2.
\]

Cancel the nonzero norm in this inequality to obtain the fixed volume
lower bound

\[
 |\Omega_n|\ge v_k:=(C_S k)^{-3}>0.                       \tag{17}
\]

No normalized shell field is introduced by this cancellation.

### 4.1 The unnormalized restrictions cannot lose all mass

Let \(Q=B_L\setminus\overline{A_0}\). It has finite volume, and the
fixed \(U_0\) is nowhere zero there. Thus, by continuity of measure
for decreasing sets,

\[
 |\{x\in Q:|U_0(x)|<t\}|\longrightarrow0\quad(t\downarrow0).
\]

Choose a fixed \(t>0\) making this measure smaller than \(v_k/4\).
Moreover,

\[
 |\Omega_n\cap A_0|\le |A_0\setminus D_n|\longrightarrow0.
\]

Since \(\partial A_0\) has volume zero, (17) shows that, for large
\(n\), at least \(v_k/2\) of \(\Omega_n\) lies in
\(Q\cap\{|U_0|\ge t\}\). Consequently (14) yields

\[
 \|w_n\|_2
 \ge\|\mathbf1_{\Omega_n}u_0\|_2-\|u_n-u_0\|_2
 \ge t\sqrt{v_k/2}-o(1)>0.                                \tag{18}
\]

This uses a fixed reference sublevel-set measure, not a pointwise
lower bound for the moving total field, and not a positive reference
lower bound up to its wall.

### 4.2 The same restrictions have only the zero compact limit

The exact gradient identity in (16) and (14) bound \(w_n\) in
\(H^1_0(B_L)\). After taking a common subsequence,

\[
 w_n\rightharpoonup w\text{ in }H^1_0(B_L),\qquad
 w_n\to w\text{ in }L^2(B_L)\text{ and a.e.},\qquad
 u_n\to u_0\text{ a.e.}                                  \tag{19}
\]

At almost every point of \(Q\), the last limit is nonzero. For all
sufficiently large indices at that point, \(u_n\ne0\), so (15) gives

\[
 \mathbf1_{\Omega_n}=w_n/u_n\longrightarrow w/U_0=:\theta.
                                                               \tag{20}
\]

Since the terms on the left take only the values zero and one, their
limit \(\theta\) takes only those values. Equation (20) also gives
\(w=\theta U_0\) on \(Q\). On \(A_0\), (14) and
\(|w_n|\le|u_n|\) give \(w=0\).

The full gradient identity survives the limit. On \(Q\),

\[
 \mathbf1_{\Omega_n}\nabla u_n-\theta\nabla u_0
 =\mathbf1_{\Omega_n}(\nabla u_n-\nabla u_0)
       +(\mathbf1_{\Omega_n}-\theta)\nabla u_0
 \longrightarrow0\quad\text{in }L^2(Q).                  \tag{21}
\]

The first term is controlled by (14); the second by (20) and dominated
convergence with dominating function \(4|\nabla u_0|^2\).
On \(A_0\), the gradient of \(u_0\) is zero a.e. and the norms of
\(\mathbf1_{\Omega_n}\nabla u_n\) tend to zero by (14). Combining
these observations with (19) and (16) proves

\[
 \nabla w=\theta\nabla U_0\text{ on }Q,
 \qquad w=0,\ \nabla w=0\text{ a.e. in }A_0.               \tag{22}
\]

Extend \(w\) by zero outside \(B_L\); this is an \(H^1(\mathbb R^3)\)
extension because \(w\in H^1_0(B_L)\). On the entire connected
reference exterior define

\[
 \Theta(x)=w(x)/U_0(x),\qquad x\in G_0.                   \tag{23}
\]

For each compact subset of \(G_0\), the smooth function \(1/U_0\)
and its first derivatives are bounded. Therefore
\(\Theta\in H^1_{\rm loc}(G_0)\). Equations (20)–(22), and the zero
extension outside the ball, give in the weak sense

\[
 \nabla\Theta=\frac{\nabla w}{U_0}
                    -\frac{w\nabla U_0}{U_0^2}=0
                       \quad\text{on }G_0.               \tag{24}
\]

An \(H^1_{\rm loc}\) function with zero gradient on a connected open
set is constant: the local Poincaré inequality makes it constant on
each ball compactly contained in the set, and chains of overlapping
balls propagate that constant. Since \(\Theta=0\) on the nonempty
far exterior \(\{|x|>L\}\), the constant in (24) is zero. Thus
\(w=0\) on \(G_0\), and also in \(A_0\) by (22). This contradicts
the positive mass in (18) and the strong \(L^2\) convergence in (19).

This proves existence of a positive threshold excluding **every**
larger strictly nested competitor. No limit obstacle, convergence of
its boundary, uniform boundary chart, or identification of a deleted
fluid region was used. The zero extension and its full first
derivative, rather than a limiting-domain assertion, carry the argument.

## 5. Exclusion of all smaller competitors without a response bound for them

Take a \(D\) for which (10) holds. Suppose
\(\overline B\Subset D\) and its original FF4 data match those of
\(D\). Rellich identifies the actual fields on \(G_D\). On the
complete shell \(\Omega=D\setminus\overline B\), the actual
\(U_B\) therefore has zero trace on both whole walls. Its real and
imaginary parts, denoted \(v_1,v_2\), belong to
\(H^1_0(\Omega;\mathbb R)\); their zero extensions belong to
\(H^1_0(D;\mathbb R)\). Their equations give

\[
 \int_\Omega\nabla v_i\cdot\nabla v_j
       =k^2\int_\Omega v_i v_j\qquad(i,j\in\{1,2\}).      \tag{25}
\]

They are linearly independent. A real relation
\(a\operatorname{Re}U_B+b\operatorname{Im}U_B=0\) on the nonempty
open \(\Omega\) would extend by analytic unique continuation to all
of the connected \(G_B\). For a unit vector \(e\perp d\), the two
sequences \(x=te\) and \(x=te+\pi d/(2k)\), as \(t\to+\infty\),
have incident values respectively one and \(i\), while their actual
outgoing corrections tend to zero. The putative relation would give
first \(a=0\) and then \(b=0\).

Their two-dimensional real span therefore has Rayleigh quotient
identically \(k^2\) by (25). Min–max gives
\(\lambda_2(D)\le k^2\), contradicting (10). This is precisely the
C029 two-real-directions mechanism, now used after an independent
capacity-neighborhood lower spectral bound. It requires no control
of \(u_B-u_0\), no small capacity for \(B\), and no monotonicity of
scattering responses. In particular the missing C043 re-anchored
response budget for a possibly very different inner competitor is
not silently assumed.

## 6. The threshold, the available references, and the exact conclusion

Section 4 proves a positive larger-competitor threshold by contradiction
using only fixed reference data, the original incident field, and the
fixed initial enclosing ball. Its confinement radius is obtained
before any competitor is examined. Section 2 gives the independent
positive spectral threshold used in Section 5. Take the smaller of
these thresholds (and the initial response-neighborhood threshold
used for confinement). This gives the positive \(\varepsilon\) in
the statement for both nesting orders. The proof does not define a
budget from an unknown current far-field difference; positivity
comes from the fixed-load response theorem, the fixed support-volume
scale, reference nonvanishing, and the strict reference spectral gap.

The first reference condition is used through nonvanishing on
the open \(G_0\), which permits (23), and the vanishing measure of
small sublevel sets on a bounded portion of that exterior. It is not
strengthened to a positive lower bound on all of \(G_0\) or to a
nonzero boundary normal derivative. The second condition is used
only by the two-dimensional variational argument. No further
reference assumption is used.

The historical sources are recorded precisely to distinguish prior
mechanisms from this neighborhood application. At fixed mirror commit
`5afeef3da02a27edf671e3b35f90083fd504ec03`, put
`HIST=research/SPRINT-10D-20260905/A01/independent_relay_001/`.
C043 `HIST/continuation_043/phase031/native_phase_031/P.md`,
foundation F, already contains the outgoing form framework.
C043 `HIST/continuation_043/phase032/native_phase_032/S.md`
and `P.md`, with actual correct review at
`HIST/continuation_043/phase032/verification/req1/results/20260917T144309Z_bab5151a406b`,
already establish unnormalized shell-mass preservation, binary
restriction masks, passage of the full gradient identity, distinct
nonzero physical sources, and the consumer excluding a limit whose
nonzero set has no bounded connected component. Its setting is a
monotone sequence of inner obstacles tending to a zero-volume,
positive-capacity compact set. Those mechanisms are not new here.

The present argument supplies the application to nonmonotone
closed-symmetric-difference capacity perturbations of a smooth
positive-volume reference: both form-space limits, the material-volume
and material-gradient errors, and neighborhood uniformity are checked
in Sections 1 and 4. The smaller-competitor direction uses the
independent internal second-eigenvalue stability proved in Section 2.

C029 `HIST/continuation_029/native_phase_015/S5.md`,
`P5.md` and actual `resp5.json` already give the reference
nonvanishing-plus-second-spectrum criterion and its two-real-directions
argument. Section 5 has included the full argument needed here.
C029 also supplies nonball and nonanalytic reference examples near
\(B_{4/k}\); that historical existence result is context, not a premise
of this conditional proposition, and is not reproved or submitted here.
No historical theorem is being used as an unproved logical step.

The increment is the uniform one-body capacity neighborhood excluding
arbitrary strictly nested matching competitors in both orders. No
priority is claimed for ordinary Mosco continuity, mass preservation,
binary masks or the local quotient. The reference field need not have
a positive lower bound up to its wall; no moving field is asserted to
remain nonvanishing. The prescribed coefficient-one plane and complete
actual shells remain fixed, and no physical shell amplitude is
renormalized. Changing entire incident loads with smooth remainders
are outside the fixed-load assertion (8).

Only strictly nested competitors are excluded. The proof gives no
exclusion for intersecting original boundaries, no full singleton-fiber
stability of this capacity neighborhood, and no general CB theorem.

## intuition
For larger matching competitors, fixed-load continuity first confines them, then complete unscaled shell restrictions retain positive mass while their full gradient identity forces the compact limit divided by U0 to be constant zero. For smaller competitors, stable internal lambda2(D)>k² contradicts two independent real parts of the same actual U_B. Original argument stage11a; stage11n supplies the whole submission and clarified historical attribution. This is only a local one-body capacity N theorem.

exec
/bin/bash -lc 'cat ../fact_graph/facts/4cd51a75ed22d09d.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: 4cd51a75ed22d09d
problem_id: cb-uniqueness-20261010t153933z
author: max
predecessors: [edce6d1507222d53]
glossary_introduces: {}
external_refs: [{"key": "Hunter2014", "authors": ["John K. Hunter"], "title": "Notes on Partial Differential Equations", "year": 2014, "cited_for": "Theorem 3.45 and proof, printed pp.73--74: compact H_0^1 to L^2 embedding for arbitrary bounded open O in R^3. Sections 4.8--4.10, Theorems 4.23 and 4.25 and proofs, printed pp.105--109: variational compact self-adjoint resolvent and complete finite-multiplicity eigenbasis, with no simple first eigenvalue assumed. Boundary regularity 4.30--4.31 is inherited only at the smooth original-wall scope of predecessor edce6d1507222d53, never applied to the filled boundary.", "grounding": "Matlas query for bounded-open compact Dirichlet resolvent was run in B33; its 0801.4893 Theorem 3.1 hit includes an unneeded H^2 assertion and was not used. Original Hunter text and proofs were read directly in browser; main's exact source audit was also read.", "role": "direct standard input", "url": "https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf", "version": "Revised 18 June 2014"}, {"key": "HS2009", "authors": ["Evans M. Harrell II", "Joachim Stubbe"], "title": "Trace identities for commutators, with applications to the distribution of eigenvalues", "arxiv": "0903.0563", "year": 2009, "cited_for": "Prior exponential-multiplier method only: Theorems 2.1--2.2/proofs, Section 3 Proposition 3.1 and spectral moments (3.6)--(3.8), opening Section 6. No black-box trace theorem is used; all needed single-field moments are proved in this submission.", "grounding": "B32 exact Matlas search and original v1 read are recorded in its preserved SOURCE_SCOPE_LEDGER.md; B33 reread the indicated original text.", "role": "method provenance, not imported theorem", "version": "v1"}, {"key": "DH2009", "authors": ["Semra Demirel", "Evans M. Harrell II"], "title": "On semiclassical and universal inequalities for eigenvalues of quantum graphs", "arxiv": "0911.1896", "year": 2009, "cited_for": "Prior pointer only: Theorem 2.13 and the exponential-multiplier step in Theorem 2.11 proof through (2.24). No graph vertex or spectral-ordering hypotheses are imported.", "grounding": "B32 Matlas returned Theorem 2.13; exact v1 source and proof step reread in B33.", "role": "method pointer, not imported theorem", "version": "v1"}]
---

## statement
# Complete original-plane modulation and source-cost theorem

Fix k>0 and d in S^2 before choosing the obstacles, and keep the incident
plane p(x)=exp(ik d.x) with coefficient exactly one. Let
L=Delta+k^2 and T=partial_d-ik. For j=1,2, let D_j be a nonempty bounded
open subset of R^3 with complete compact embedded one-sided C-infinity
boundary Gamma_j and connected own exterior G_j=R^3\closure(D_j).
No material or boundary connectedness is needed for the formulas below;
in their CB application both are retained, with the material path connected.
Let U_j=p+s_j solve LU_j=0 in G_j and U_j=0 on all Gamma_j, locally H^1
up to that wall. Assume s_j are outgoing, meaning
(partial_r-ik)s_j=o(r^-1) uniformly, and have the SAME complete complex
FF4 far field F:
s_j(r omega)=exp(ikr)F(omega)/(4pi r)+O(r^-2).

Let E be the unbounded connected component of G_1 intersect G_2,
O_j=G_j\closure(E), and u_j=U_j|O_j. The common field on E is denoted U.
Let nu_j be the normal from material into fluid, q_j=partial_nu_j U_j,
delta_j=d.nu_j, d_T,j=d-delta_j nu_j and h_Gamma,j=div_Gamma_j nu_j.
All wall integrals use the complete original wall with its surface area.
All volume integrals use Euclidean measure. Set
v_j=T U_j=T s_j, t(omega)=d.omega, w(omega)=1-t(omega),
A(omega)=-ik w(omega)F(omega), gamma=k/(16pi^2),
E_D=gamma integral_S2 |A|^2, Fwd=2gamma k integral_S2 w|F|^2.
On any own exterior define the antilinear map Jz=p^2 conjugate(z),
a_j=Re(U_j/p), b_j=Im(U_j/p), e_j=JU_j-U_j=-2ip b_j,
and f_j=Le_j=4ik Jv_j. Restrictions to E are written without j.
Write B_R={|x|<R} and S_R=boundary B_R.

For any bounded nonempty open set O in R^3, let H_0^1(O) mean the
H^1-closure of C_c^infinity(O). Use the variational Dirichlet Laplacian
A_O with domain {z in H_0^1(O): Delta z in L^2(O) distributionally}.
It is the positive self-adjoint operator associated with integral|grad z|^2.
Put L_O=k^2-A_O, H_O=ker L_O, Pi=the orthogonal projection on its
ENTIRE eigenspace, Q=Id-Pi, g_O=dist(k^2,spec(A_O)\{k^2}), and
R_O=(L_O|H_O-perp)^(-1)Q. Inner products are
(z,y)_O=integral_O conjugate(z)y. Norms without region below are over O.
Let (e_l) be a complete orthonormal eigenbasis, A_O e_l=lambda_l e_l,
with every eigenvalue repeated according to multiplicity. The notation
grad_(d-perp)z=grad z-d partial_d z is the transverse gradient.

Under these definitions, the following is one integrated theorem.

1. Filled-domain entrance and the full modulation loss.
U_1=U_2 on E. Every O_j is bounded, its boundary is contained in
Gamma_1 union Gamma_2, and if O_j is nonempty then u_j is nonzero,
belongs to H_0^1(O_j), and L_Oj u_j=0. If D_1 differs from D_2, at least
one O_j is nonempty. Empty O_j is allowed; all its volume quantities
are zero and spectral assertions requiring nonzero u are not applied.

The variational operator on every bounded O has compact resolvent,
finite-dimensional H_O and g_O>0. No regularity or finite number of
components of boundary(O), global H^2 domain, simple first eigenvalue,
nonresonance, or uniform spectral gap is assumed. Multiplication by a
smooth function with bounded derivatives through order two on a
neighborhood of closure(O) preserves Dom(A_O).

For any nonzero u in H_O put N=||u||^2 and X=||partial_d u||^2.
Then ||grad u||^2=k^2 N, 0<=X<=k^2 N and Pi partial_d u=0.
For real a!=0, put m_a=exp(iak d.x), z_a=m_a u,
f_a=L_O z_a and h_a=Q z_a. The complete formulas are
f_a=m_a(2iak partial_d u-a^2 k^2 u), Pi f_a=0, h_a=R_O f_a,
(z_a,f_a)=-a^2 k^2 N, ||f_a||^2=4a^2 k^2 X+a^4 k^4 N,
||Qm_a u||^2>=a^2 k^2 N^2/(4X+a^2 k^2 N)>=a^2 N/(a^2+4),
||Pi m_a Pi||^2<=4/(a^2+4).
For a=0 the last bound is also valid. In particular
||Pi p Pi||<=2/sqrt(5), ||Pi J Pi||<=1/sqrt(2).
The norm of the antilinear operator is its supremum on the unit ball.
Ordinary conjugation preserves H_O and J is an antiunitary involution.
The p-product has the actual defect L_O(pu)=p(2ikTu-3k^2u).

2. All resonant and complementary source terms.
On each nonempty O_j omit j and put u=u_j, v=Tu, z_0=Ju,
f=L_O z_0, h=Qz_0 and e=z_0-u. Then
f=4ik Jv, Pi Jv=0, h=4ik R_O Jv, Pi v=-ik u,
||v||^2=X+k^2 N, ||f||^2=16k^2(X+k^2 N),
||h||^2>=k^2 N^2/(X+k^2 N)>=N/2,
||Pi z_0||^2<=NX/(X+k^2 N)<=N/2,
||grad h||^2-k^2||h||^2=4k^2 N.
The spectral expansions retain both signs of lambda_l-k^2:
h=4ik sum_(lambda_l!=k^2) (e_l,Jv)/(k^2-lambda_l) e_l,
||h||^2=16k^2 sum_(lambda_l!=k^2) |(e_l,Jv)|^2/(lambda_l-k^2)^2,
16k^2 sum_(lambda_l!=k^2) |(e_l,Jv)|^2/(lambda_l-k^2)=4k^2 N,
and ||h||<=4k g_O^(-1)||v||.
The vector series converges in Dom(A_O)'s graph norm; the displayed
signed scalar series is absolutely convergent.
Moreover L_Oe=f, Qe=h,
||Pi e||>=(1-1/sqrt(2))||u||,
||e||^2>=(2-sqrt(2))N, and (e,f)=-4k^2 N.

Pointwise on every G_j,
|grad e_j|^2-k^2|e_j|^2=4|grad b_j|^2.
For N_j=||u_j||^2 and X_j=||partial_d u_j||^2 this gives
integral_Oj |grad b_j|^2=k^2 N_j,
integral_Oj |v_j|^2=X_j+k^2 N_j,
integral_Oj [2|grad b_j|^2-|v_j|^2]
 =k^2 N_j-X_j=||grad_(d-perp)u_j||^2.
The last quantity is strictly positive if O_j is nonempty.

3. Actual original sources and the complete weak conormal cost.
With Phi_k(x)=exp(ik|x|)/(4pi|x|), define
S_jq_j(x)=integral_Gamma_j Phi_k(x-y)q_j(y)dS_y for x in G_j.
Then
U_j=p-S_jq_j, v_j=-T S_jq_j,
f_j=-4ik p^2 conjugate(T S_jq_j),
N_j=integral_Oj |p-S_jq_j|^2,
X_j=integral_Oj |ikp-partial_d S_jq_j|^2.
Thus every coefficient (e_l,Jv_j) in part 2 is the volume pairing
(e_l,p^2 conjugate(-T S_jq_j)) of the fixed physical source.

For z in Dom(L_O) and eta in H^1(O) define the full weak conormal form
B_O(eta,z)=(eta,L_Oz)+integral_O grad(conjugate eta).grad z
                         -k^2 integral_O conjugate eta z.
It descends in its first argument to H^1(O)/H_0^1(O). On O=O_j,
B_O(v,h)=4ik integral_O p^2 conjugate(v)^2 and B_O(v,Pi z_0)=0.
On a smooth relatively open face of boundary(O) the conormal pairing
for z_0 has integrand (d.n)p^2 conjugate(partial_n u)^2,
where n is the outward filled-domain normal. The weak form specifies
the entire boundary cost without a global face decomposition.

Here L(Jv) denotes the distributional differential expression, without
assuming Jv has zero trace or belongs to Dom(L_O). On this actual field,
L(Jv)=4ik J(Tv), and the full Green difference is
(Jv,L_O z_0)-(L(Jv),z_0)
 =4ik[||v||^2+(u,Tv)]=0, since (u,Tv)=-||v||^2.
In particular the second forcing term cannot be omitted in this identity.

4. Full exterior cost and its finite-radius source work.
The fixed coefficient one implies
JU_j=p+p^2 conjugate(s_j), e_j=p^2 conjugate(s_j)-s_j.
Uniformly in omega, including the spatial derivatives used here,
e(r omega)=[exp(ikr(2t-1))conjugate F-exp(ikr)F]/(4pi r)+O(r^-2),
v(r omega)=exp(ikr)A/(4pi r)+O(r^-2),
(partial_r-ik)e=-2ik w exp(ikr(2t-1))conjugate F/(4pi r)+O(r^-2).
Define Q_j^e(R)=integral_(G_j intersect B_R)
                           (|grad e_j|^2-k^2|e_j|^2).
For R tending to infinity,
lim integral_SR |(partial_r-ik)e|^2=4E_D/k>0,
Q_j^e(R)=4 integral_(G_j intersect B_R)|grad b_j|^2
                         =2Fwd R+O(log R),
integral_(G_j intersect B_R)|v_j|^2=(E_D/k)R+O(log R),
integral_(G_j intersect B_R)|f_j|^2=16k E_D R+O(log R).
All constants here may depend on the fixed geometry, frequency and actual
field; no uniform smallness is asserted. In particular e is not outgoing,
and f is not in L^2(G_j).

For every large R the exact finite-radius equality is
integral_(G_j intersect B_R) conjugate(e_j)f_j
 =integral_SR conjugate(e)partial_r e-Q_j^e(R).
The limits and growth, with the full cross terms included, are
lim Re integral_SR conjugate(e)partial_r e=0,
lim Im integral_SR conjugate(e)partial_r e
 =2gamma integral_S2 t|F|^2=2 Im F(d)-Fwd/k,
Re integral_(G_j intersect B_R) conjugate(e_j)f_j
 =-2Fwd R+O(log R),
lim Im integral_(G_j intersect B_R) conjugate(e_j)f_j
 =2 Im F(d)-Fwd/k.
The signed optical flux has no asserted sign.

5. Both complete walls and the evaluated forward cross term.
On Gamma_j the entire traces are
v_j=delta_j q_j,
partial_nu_j v_j=d_T,j.grad_Gamma_j q_j
                  -h_Gamma,j delta_j q_j-ikq_j,
e_j=0, partial_nu_j e_j=p^2 conjugate(q_j)-q_j.
Define C_j^p=integral_Gamma_j delta_j p^2 conjugate(q_j)^2 and
B_R(v,e)=integral_SR[conjugate(v)partial_r e
                                  -e partial_r conjugate(v)].
For every sufficiently large R,
4ik integral_(G_j intersect B_R) p^2 conjugate(v_j)^2
 =B_R(v,e)-C_j^p-Fwd.
Writing z=p^2 conjugate(s) on E, the complete outer limits are
lim B_R(v,z)=0, lim B_R(v,s)=-Fwd, lim B_R(v,e)=Fwd.
Consequently
C_j^p=-4ik lim_R integral_(G_j intersect B_R) p^2 conjugate(v_j)^2.
This is a spherical improper limit, not an absolute volume norm.
The finite-radius wall term C_j^p+Fwd is included before taking limits.

6. Hidden fluid and compact relative source cancellation.
For R enclosing both obstacles, G_j intersect B_R is the disjoint union
of E intersect B_R and O_j up to a null set, and
integral_(G_j intersect B_R)|grad b_j|^2
 =integral_(E intersect B_R)|grad b|^2+k^2 N_j,
integral_(G_j intersect B_R)|v_j|^2
 =integral_(E intersect B_R)|v|^2+X_j+k^2 N_j,
integral_(G_j intersect B_R) conjugate(e_j)f_j
 =integral_(E intersect B_R) conjugate(e)f-4k^2 N_j.
Let H=(G_1 intersect G_2)\closure(E),
M_1=D_2 intersect G_1 and M_2=D_1 intersect G_2. Then
N_j=integral_Mj |U_j|^2+integral_H |U_j|^2,
X_j=integral_Mj |partial_d U_j|^2+integral_H |partial_d U_j|^2.
All hidden components, even if infinitely many, use their OWN U_j.
No equality between U_1 and U_2 on H is assumed. In particular
C_1^p-C_2^p=-4ik[integral_O1 p^2 conjugate(v_1)^2
                              -integral_O2 p^2 conjugate(v_2)^2],
|C_1^p-C_2^p|<=4k[X_1+X_2+k^2(N_1+N_2)]<=8k^3(N_1+N_2).
The bracket has hidden contribution
integral_H p^2[conjugate(v_1)^2-conjugate(v_2)^2].

Extend U_j by zero in D_j to W_j. Define H_0=W_1-W_2,
mu=q_1 delta_Gamma1-q_2 delta_Gamma2, with delta_Gamma surface area
as a distribution. Then H_0 is compactly supported H^1,
LH_0=mu and TH_0=1_G1 v_1-1_G2 v_2 is compactly supported L^2.
For distributions Jmu=p^2 conjugate(mu). The complete transformed
source equation is L(JH_0)=Jmu+4ik J(TH_0).
For the Fourier convention hat z(xi)=integral exp(-i xi.x)z(x)dx,
the compact distributions have well-defined Fourier values. At k omega,
put xi=k(2d-omega). Their exact radiation-shell cancellation is
hat(Jmu)(k omega)=-4k^2 w conjugate(hat H_0(xi)),
4ik hat(JTH_0)(k omega)=+4k^2 w conjugate(hat H_0(xi)).
The bulk source is not discarded.

7. Exact common-exterior consumer and scope.
Define
S_j(R)=integral_(G_j intersect B_R)[2|grad b_j|^2-|v_j|^2],
S_E(R)=integral_(E intersect B_R)[2|grad b|^2-|v|^2].
The source/optical identities of fact edce6d1507222d53 give
integral_Gamma_j delta_j|q_j|^2=-Fwd,
Im F(d)=gamma||F||_2^2,
Fwd-E_D/k=gamma k integral_S2[1-t^2]|F|^2>0.
With every quantity evaluated on the same original pair,
S_j(R)=S_E(R)+||grad_(d-perp)u_j||^2,
lim S_j(R)/R=lim S_E(R)/R=Fwd-E_D/k>0.
Thus the filled contribution is a finite nonnegative offset, strictly
positive whenever O_j is nonempty.

For the following conditional application ONLY, require all the exact
collar hypotheses in part 5 of fact edce6d1507222d53: its complete
cosine sheets, both admitted angles and actual sides, lower actual jet,
strict slope, full-circle common-fluid sector and absence of another
wall in that collar, together with its CB connectedness conditions.
Let C(s) and L_j(s) be exactly that fact's part 6 collar flux and COMPLETE
finite-deformation load, with its smooth multiplier extension; no part
of its wall or fluid integrals is deleted. This explicit reference
defines these two quantities and all their admissible choices.
The accepted equality C(s)+L_j(s)=-Fwd implies that the proposed lower
estimate L_j(s)>=-C(s)-E_D/k is equivalent to each of
Fwd<=E_D/k, lim_R S_E(R)/R<=0, and
lim_R Q_j^e(R)/(2R)
 <=(1/4)lim_R integral_SR |(partial_r-ik)e|^2.
The displayed estimates are conditional targets, NOT conclusions of
this theorem; under the hypothetical matching assumptions their two
sides instead have the strict values just proved.

This is a complete source-cost theorem for the stated modulation
mechanism. It does not assert A1, A2, source incompatibility, general
uniqueness, a uniform impossibility theorem for new actual-pair
estimates, or a reduction of general geometry to a cosine collar.
The exponential-multiplier moment method has prior literature
(Harrell--Stubbe 0903.0563v1); no novelty for that algebra is claimed.
No local polynomial transfer or actual-plane projection bound is included.

## proof
# Proof of the complete original-plane source-cost theorem

The sole fact-graph predecessor is edce6d1507222d53. Its one-obstacle
source representation, smooth original-wall traces, force identity,
optical identity and strict derivative loss are used at their stated
scope. Its exact collar is used ONLY for the final conditional consumer.
No assertion of the polynomial local transfer theorem or the separate
actual-plane projection estimate is used.

In the numbered calculations below R, when used as an operator, means
R_O in the statement; a scalar R is a truncation radius. The symbol w_0
in Sections 3--4 denotes the statement's z_0=Ju and is not the angular
weight w=1-d.omega. The formulas in Sections 1--8 retain their original
numbering so that the full source calculation can be checked as one unit.

## 0. Standard inputs, exact domain, and continuation scope

The external functional-analytic input is John K. Hunter, Notes on
Partial Differential Equations, revision 18 June 2014, original author
URL https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf.
Theorem 3.45, printed pp.73--74, proves compactness of the zero-extension
embedding W_0^(1,p)(O) into L^q(R^n) for bounded open O, 1<=p<n and
1<=q<np/(n-p). Here n=3,p=q=2.
Theorem 4.23 and its proof, printed pp.105--106, give the compact
resolvent of the variational Dirichlet realization on a bounded open
set. Section 4.10, Theorem 4.25 and proof, pp.108--109, give the complete
orthonormal spectral decomposition for a real symmetric uniformly
elliptic operator: finite eigenvalue multiplicities and eigenvalues
tending to infinity. We apply this only with identity principal
coefficients and zero lower terms. Complexification gives a Hermitian
operator. No strict first-eigenvalue inequality from the printed display
is used on a disconnected O.

Here is also the operator construction underlying this application.
The form b(z,y)=integral grad(conjugate z).grad y+integral conjugate z y
is the H_0^1 inner product. The Riesz representation theorem in this
Hilbert space gives for every f in L^2 a unique y with b(z,y)=(z,f)
for all z in H_0^1 and ||y||_H1<=||f||_L2. Its map Kf=y is compact
as a map to L^2 by Hunter 3.45, self-adjoint by the displayed form,
positive and injective. Injectivity follows because Kf=0 makes f
orthogonal to the dense set H_0^1 in L^2. Its range is dense because
K=K* and ker K=0. The compact self-adjoint spectral theorem, precisely
the step in Hunter 4.25, now gives a full orthonormal eigenbasis.
A_O=K^(-1)-Id on range K has the asserted variational domain:
the form equality is equivalent to -Delta y=f-y in distributions,
and conversely any H_0^1 function with L^2 distributional Laplacian
satisfies this equality by density of test functions.
Thus eigenvalues are nonnegative and tend to infinity, with finite
multiplicities. There can be no accumulation at the fixed k^2, so the
complement spectral distance is positive, whether or not k^2 is an
eigenvalue. These are exactly the standard hypotheses needed here.
No global H^2 assertion follows from this construction or is used.

Original-wall smoothness is supplied by the one-obstacle part of
edce6d1507222d53. Its proof Section 0 applies Hunter's boundary
regularity Theorems 4.30--4.31 only to smooth own-exterior truncations,
using cutoff functions vanishing near the outer sphere. That scope is
unchanged here: it is not applied to the rough filled set O_j.
The accepted compact-surface representation also proves interior
analyticity directly. On any closed ball separated from Gamma_j,
Phi_k(x-y) and its x derivatives have uniformly convergent local
analytic expansions. Integrating against the fixed smooth q_j preserves
them, so U_j is real analytic there. An analytic solution zero on an
open subset of a connected G_j is zero throughout it: the subset on
which all Taylor derivatives vanish is relatively closed and, by
convergent Taylor expansion, relatively open.

For completeness equality of the two fields on E does not need
material or boundary connectedness. Outside a common large sphere the
accepted source integrals give for their difference a convergent
expansion exp(ikr) sum_(n>=0) r^(-n-1)a_n(omega), with all fixed angular
derivatives. To check convergence, set tau=1/r and expand
sqrt(1-2tau omega.y+tau^2|y|^2) uniformly for y on the two fixed compact
walls; its difference from 1 divided by tau has a removable analytic
singularity. The leading coefficient is the difference of the two
FF4 far fields divided by 4pi, hence zero. Substitution in L=0 yields
2ik(n+1)a_(n+1)=[Delta_S2+n(n+1)]a_n.
Every coefficient is zero by induction. The difference therefore
vanishes outside a ball and, by analyticity and connectedness of E,
on all E. No regularity of boundary(E) was invoked.

For the filled entrance used below, a point away from Gamma_1 union
Gamma_2 has a small ball contained either in a material or in a single
component of common fluid. Membership in E and in O_j is constant
locally. This proves boundary(O_j) is contained in the union of the
original walls. Any part of boundary(O_j) inside G_j lies on
boundary(E) and on the other original wall. Equality of the fields in
E and continuity up to that wall give U_j=0 there. On its own wall it
already vanishes. The zero extension W_j through its own smooth
Dirichlet wall is locally Lipschitz: on each smooth wall chart the
one-sided derivative is bounded and the trace is zero, and a finite
cover of the compact wall yields the estimate on every fixed enclosing
ball. Hence |u_j(x)|<=C dist(x,boundary O_j).

Let chi_epsilon be a Lipschitz cutoff of that distance, zero at
distance <=epsilon, one at distance >=2epsilon, with gradient at most
C/epsilon. Its error multiplied by u_j tends to zero in H^1:
the extra gradient term is bounded by C on the shrinking strip and
the integral of |u_j|^2+|grad u_j|^2 there tends to zero. The strip's
volume tends to zero; it is bounded and shrinks inside O_j to the empty
set. Each cutoff product has compact support within O_j and is
approximated in H^1 by convolution with smooth kernels of smaller
support. Thus u_j is in H_0^1. Its PDE passes to the variational
equation by density. If O_j is nonempty and u_j=0, analyticity on the
connected G_j would imply U_j=0, contrary to p+s_j at infinity.
If both O_j are empty but D_1 differs from D_2, regular openness of a
smooth one-sided material supplies a point of some D_(3-j) outside
closure(D_j), then a ball in D_(3-j) intersect G_j. That ball is disjoint
from closure(E) and lies in O_j, a contradiction. This also verifies
the nonempty-domain clause without an assumption on the crossing set.

The detailed spectral, source, and far-field calculation now follows.

## 1. Original fields, complete filled domains, and conventions

Fix the original k>0, unit d in R^3 and coefficient-one plane

    p(x)=exp(ik d.x), L=Delta+k^2, T=partial_d-ik.

Let D_1,D_2 be the original nonempty bounded smooth one-sided obstacles,
with connected own exteriors G_j=R^3 minus closure(D_j). For the CB
application their materials and complete boundaries Gamma_j are also
connected. Put U_j=p+s_j, LU_j=0 in G_j, U_j=0 on all Gamma_j, and assume
the outgoing s_j have identical complete complex FF4 far field F:

    s_j(r omega)=exp(ikr)F(omega)/(4pi r)+O(r^-2).

Let E be the unbounded component of G_1 intersect G_2. Accepted fact
edce6d1507222d53 supplies the complete own-wall source and Green
conventions and force/optical/derivative identities used below. Equality
U_1=U_2 on E in this scope follows from the direct argument in Section 0. No equality on a bounded common-fluid component is assumed.
The material-outward normals are nu_j, q_j=partial_nu_j U_j, and
delta_j=d.nu_j. All original-wall integrals below include every point,
including zeros of q_j. Define

    v_j=T U_j=T s_j,        gamma=k/(16pi^2),
    t(omega)=d.omega,       w(omega)=1-t(omega),
    A(omega)=-ik w(omega)F(omega),
    E_D=gamma integral_S2 |A|^2,
    Fwd=2 gamma k integral_S2 w |F|^2.

Here v_j is minus the field called v_D in the accepted fact; E_D is
unchanged. In particular its accepted complete-wall/source identities are

    integral_Gamma_j delta_j |q_j|^2 = -Fwd,
    Im F(d)=gamma ||F||^2,
    Fwd-E_D/k
       = k^2/(16pi^2) integral_S2 [1-t^2]|F|^2 > 0.       (1.1)

For each j put O_j=G_j minus closure(E). These bounded open filled sets
include all hidden fluid on that side. An empty O_j is allowed and all
its integrals are zero. If D_1 differs from D_2 at least one O_j is
nonempty: smooth one-sided obstacles are regular open sets, so distinct
ones have an open material piece in at least one other's own exterior.
For a nonempty O_j the restriction u_j=U_j|O_j is nonzero and
belongs to H_0^1(O_j), with L u_j=0. This interface is rederived here,
rather than imported as a verified statement from A29.

Indeed boundary(O_j) is contained in Gamma_1 union Gamma_2, so it has
volume zero. U_j vanishes at its own wall. At boundary(E) inside G_j it
equals the other field from E, and that other field has zero trace on its
original wall. Thus u_j is zero on the entire boundary of O_j. Smoothness
on compact subsets of the own exterior up to its smooth zero wall makes
the zero extension of U_j across that wall locally Lipschitz. Consequently

    |u_j(x)| <= C_j dist(x,boundary(O_j)).

Distance cutoffs removing an epsilon boundary strip converge to u_j in
H^1: the cutoff gradient is O(1/epsilon), canceled by this bound, and the
strip volume tends to zero. The cutoff functions can be approximated by
smooth compactly supported functions in O_j. This proves H_0^1 without
any Lipschitz or finite-component assertion about the filled boundary.
The PDE then gives the variational eigen-equation. Nonzero follows from
unique continuation in the connected own exterior and the nonzero plane
at infinity. No analytic collar or special crossing geometry is used.

Inner products are (f,g)=integral conjugate(f)g. On a bounded open O let
A_O be the positive variational Dirichlet Laplacian, L_O=k^2-A_O,
H_O=ker L_O, Pi its entire orthogonal projection, Q=1-Pi and

    R=(L_O|H_O-perp)^(-1) Q.

The embedding of H_0^1(O) into L^2 is compact by zero extension into a
fixed ball. Thus H_O has finite dimension and the complement inverse is
bounded. Its actual spectral distance
g_O=dist(k^2,spec(A_O) minus {k^2})>0 is retained; no smallness,
uniform spectral gap, or nonresonance is assumed. Every assertion involving
u,Pi,R below uses the full O and the entire multiplicity of k^2.

## 2. Product domains and a quantitative full-eigenspace loss

Write ell=d.x and m_a=exp(i a k ell), a real. A bounded smooth multiplier
with bounded first two derivatives preserves H_0^1(O). If z is in the
variational operator domain, Delta z is L^2, and the weak product formula
shows that the multiplied function is still in that domain. This avoids
assuming H^2 regularity at the filled boundary.

For a nonzero u in H_O, coordinate multiplication therefore gives

    L_O(ell u)=2 partial_d u,
    Pi partial_d u=0.                                    (2.1)

Pairing with EVERY eigenvector proves the second assertion. In particular
(u,partial_d u)=0, including its imaginary part. Set N=||u||^2 and
X=||partial_d u||^2. The eigen-equation gives

    0 <= X <= k^2 N,       ||grad u||^2=k^2 N.

For a nonzero a define z_a=m_a u, f_a=L_O z_a, h_a=Q z_a. Directly,

    f_a=m_a(2iak partial_d u-a^2 k^2 u),
    Pi f_a=0,             h_a=R f_a,
    (z_a,f_a)=-a^2 k^2 N,
    ||f_a||^2=4a^2 k^2 X+a^4 k^4 N.                     (2.2)

The cross terms vanish by (2.1), rather than by a real-eigenfunction
assumption. Since (z_a,f_a)=(h_a,f_a), Cauchy--Schwarz yields

    ||Q m_a u||^2 >= a^2 k^2 N^2/(4X+a^2 k^2 N)
                   >= a^2 N/(a^2+4),
    ||Pi m_a Pi||^2 <= 4/(a^2+4).                       (2.3)

Thus the original multiplication by p has compression norm at most
2/sqrt(5). This is an explicit bound, not an unnamed finite-dimensional
constant. Its source in terms of the actual v=T u is

    L_O(pu)=p(2ik v-3k^2 u).                            (2.4)

In particular multiplication by p does not preserve the PDE or the
coefficient-one incident term. The additional term in (2.4) cannot be
dropped. We use the following reflected modulation for the source test.

Let Jz=p^2 conjugate(z). It is an antiunitary involution of L^2, and
ordinary conjugation preserves H_O. Taking a=2 in (2.3) gives

    ||Pi J Pi|| <= 1/sqrt(2).                           (2.5)

There is also a direct strictness check: if u and Ju both solved L=0,
the product identity below would force T u=0. The zero extension of
p^-1 u is compactly supported H^1 with derivative zero in direction d;
its one-dimensional slices are constant and compactly supported, hence
zero. This check uses the zero Dirichlet trace, not derivative closure of
an incidence space. Estimate (2.5) is stronger than that strictness check.

## 3. The entire projected defect, resonant correction, and positive energy

For the nonempty filled domains, put u=U_j|O_j, v=v_j|O_j, and w_0=Ju.
The subscript distinguishes w_0 from the angular weight w.
Product differentiation gives exactly

    f=L_O w_0=4ik Jv,     Pi Jv=0,
    h=Q w_0=4ik R Jv,    Pi v=-ik u.                    (3.1)

To check the sign, partial_d conjugate(u)=conjugate(v)-ik conjugate(u).
The term 4ik times -ik cancels -4k^2 from Delta p^2, leaving (3.1).
The conjugation of the scalar 4ik is never suppressed in a pairing.

The complete source norms and energy are

    ||v||^2=X+k^2N,
    ||f||^2=16k^2(X+k^2N),
    ||h||^2 >= k^2N^2/(X+k^2N) >= N/2,
    ||Pi w_0||^2 <= NX/(X+k^2N) <= N/2,
    ||grad h||^2-k^2||h||^2=4k^2 N.                     (3.2)

Indeed (w_0,Jv)=(v,u)=ikN, so (w_0,f)=-4k^2N.
The eigenprojection is orthogonal for the Helmholtz form as well as in
L^2. This proves the last identity and the leakage bound by the same
Cauchy argument as in Section2.

For a complete orthonormal Dirichlet eigenbasis e_l, A_O e_l=lambda_l e_l,
these are the exact complement formulas

    h=4ik sum_(lambda_l != k^2)
             (e_l,Jv)/(k^2-lambda_l) e_l,
    ||h||^2=16k^2 sum_(lambda_l != k^2)
             |(e_l,Jv)|^2/(lambda_l-k^2)^2,
    16k^2 sum_(lambda_l != k^2)
             |(e_l,Jv)|^2/(lambda_l-k^2)=4k^2N.          (3.3)

All lower and upper eigenvalues occur in the last SIGNED sum. The zero
projection is explicitly present in (3.1)-(3.2). The standard finite
bound ||h||<=4k g_O^(-1)||v|| is valid but has no asserted small constant.

The actual correction needed to compare to the original source is

    e=w_0-u,       L_O e=f,       Qe=h,
    ||Pi e|| >= (1-1/sqrt(2))||u||,
    ||e||^2 >= (2-sqrt(2))N,
    (e,f)=-4k^2N.                                       (3.4)

Thus returning the modulated field to u costs a nonzero resonant
correction as well as its entire complement. It is not a fixed point
of the compressed modulation.

There is a useful completely real expression for this same cost. Define

    U_j/p=a_j+i b_j,              a_j,b_j real,
    e_j=J U_j-U_j=-2ip b_j.                             (3.5)

On O_j both a_j and b_j have zero trace. For any region in G_j, pointwise,

    |grad e_j|^2-k^2|e_j|^2=4|grad b_j|^2.              (3.6)

On the filled domain, writing N_j=||u_j||^2 and
X_j=||partial_d u_j||^2, equations (3.2)-(3.4) give

    integral_Oj |grad b_j|^2=k^2N_j,
    integral_Oj |v_j|^2=X_j+k^2N_j,
    integral_Oj [2|grad b_j|^2-|v_j|^2]
           =k^2N_j-X_j=||grad_(d-perp)u_j||^2 >= 0.     (3.7)

For nonzero u_j the last quantity is strictly positive: otherwise the
zero extension has zero transverse gradient, is constant on almost every
transverse plane, and compact support forces it to be zero. One can also
check (3.7) in the gauge equation Delta(a+ib)+2ik partial_d(a+ib)=0:
testing its bilinear version by a+ib gives equal gradient energies for
a and b, while (2.1) gives their sum as 2k^2N_j. No choice of the plane's
phase or coefficient is being made in this calculation.

## 4. Original q source, weak conormal pairing, and the tempting cancellation

All the entries above have their actual source, without a new density.
With Phi(x)=exp(ik|x|)/(4pi|x|), L Phi=-delta_0, accepted
edce6d1507222d53 gives on each own exterior

    U_j=p-S_jq_j,
    S_jq_j(x)=integral_Gamma_j Phi(x-y)q_j(y)dS_y,
    v_j=-T S_jq_j,
    f_j=-4ik p^2 conjugate(T S_jq_j).                   (4.1)

Consequently (3.3) is a definite full-source quadratic in this particular
q_j. Its coefficient is (e_l,p^2 conjugate(-T S_jq_j)); no free source
or chosen resonant amplitude appears. These coefficients are L^2 volume
pairings of the actual smooth field, so no unsupported interchange at a
singular surface kernel is required. In addition

    N_j=integral_Oj |p-S_jq_j|^2,
    X_j=integral_Oj |ikp-partial_d S_jq_j|^2.             (4.2)

For z in Dom(L_O) and eta in H^1(O), define the full weak conormal form

    B_O(eta,z)=(eta,L_O z)
                +integral_O grad(conjugate(eta)).grad z
                -k^2 integral_O conjugate(eta)z.         (4.3)

It is the pairing with the whole boundary conormal, not only an exposed
wall patch. If L eta=0 and z has zero Dirichlet trace, the last two terms
sum to zero. Thus on each full filled domain

    B_O(v,h)=4ik integral_O p^2 conjugate(v)^2,
    B_O(v,Pi w_0)=0.                                   (4.4)

On any smooth boundary face the integrand for w_0 is
(d.n)p^2 conjugate(partial_n u)^2, with n the outward filled-domain
normal. Formula (4.3) defines the complete expression without asserting
that all filled-boundary intersections form smooth faces. Neither the
complex square in (4.4) nor its real or imaginary part is a norm.

A possible attempt to obtain a positive forcing pairing tests against
Jv instead. It must keep the equation of that test field:

    L(Jv)=4ik J(Tv).

The exact interior Green difference for w_0=Ju is

    (Jv,Lw_0)-(LJv,w_0)
      =4ik [ ||v||^2+(u,Tv) ]=0.                       (4.5)

For the last equality, integrate T by parts with u in H_0^1:
(u,Tv)=(-Tu,v)=-||v||^2. This cancels the putative positive term on the
SAME actual field. The weak boundary identity in (4.5) is the complete
translation balance, not a wall-free coercive source identity. This is
a direct logical test of the proposed operation; no physical counterpair
or auxiliary density is constructed.

## 5. The full exterior correction retains the unit plane and is not outgoing

The same correction (3.5) is defined throughout each G_j. Crucially,
because the ORIGINAL plane coefficient is exactly one,

    J U_j=p+p^2 conjugate(s_j),
    e_j=p^2 conjugate(s_j)-s_j,
    L e_j=f_j=4ik Jv_j.                                (5.1)

The plane cancels in e_j by this exact identity, not by a new incidence.
It has zero trace on the complete own wall, but its forcing is noncompact.
For r large both original exteriors have the same e,v,f. Uniformly in
omega, with first spatial derivatives included in the remainders,

    e(r omega)=[exp(ikr(2t-1))conjugate(F)
                         -exp(ikr)F]/(4pi r)+O(r^-2),
    v(r omega)=exp(ikr)A/(4pi r)+O(r^-2),
    (partial_r-ik)e
       =-2ik w exp(ikr(2t-1))conjugate(F)/(4pi r)
                                                    +O(r^-2). (5.2)

These differentiated expansions follow by differentiating the accepted
compact smooth-wall source integral (4.1). They imply the exact positive
Sommerfeld defect

    lim_(R->infty) integral_SR |(partial_r-ik)e|^2
                       =4 E_D/k > 0.                   (5.3)

It would therefore be incorrect to treat J U as p plus an outgoing field,
or to use an outgoing homogeneous Green identity for e.

We give all the exterior quadratic costs. For any enclosing R_0 and
R tending to infinity, ordinary spheres are centered at the original
origin used for F and p; B_R={x:|x|<R}, S_R=boundary(B_R). Put

    Q_j^e(R)=integral_(Gj intersect B_R)
                          (|grad e_j|^2-k^2|e_j|^2).

Then

    Q_j^e(R)=4 integral_(Gj intersect B_R)|grad b_j|^2
                       =2 Fwd R+O(log R),
    integral_(Gj intersect B_R)|v_j|^2
                       =(E_D/k)R+O(log R),
    integral_(Gj intersect B_R)|f_j|^2
                       =16k E_D R+O(log R).             (5.4)

These costs are not finite outgoing energies. For completeness, any smooth
angular amplitude c satisfies

    integral_S2 exp(2ikr(t-1))c(omega)domega=O(r^-1).     (5.5)

Average c over rotations about d and integrate once in t from -1 to 1;
the average is smooth up to both endpoints. This proves (5.5) with its
endpoint terms retained. With z=p^2 conjugate(s), the leading real
Helmholtz energy of z-s is

    4k^2 w [ |F|^2
                 +Re(exp(2ikr(t-1))conjugate(F)^2) ]
                                      /(16pi^2 r^2).

Its nonoscillatory sphere integral is 2 Fwd. The oscillatory part is
O(r^-1) after sphere integration, and all differentiated remainder terms
contribute O(r^-1) there as well. Radial integration proves (5.4).
The other two formulas follow directly from the A expansion and |f|=4k|v|.
The constant term and O(log R) are allowed to depend on the unchanged
original geometry and source; they are not claimed small.

The signed flux and the full source-work pairing also have definite values:

    lim_R Im integral_SR conjugate(e)partial_r e
          =2 gamma integral_S2 t|F|^2
          =2 Im F(d)-Fwd/k,
    lim_R Re integral_SR conjugate(e)partial_r e=0,
    Re integral_(Gj intersect B_R) conjugate(e_j)f_j
          =-2 Fwd R+O(log R),
    lim_R Im integral_(Gj intersect B_R) conjugate(e_j)f_j
          =2 Im F(d)-Fwd/k.                            (5.6)

To see every cross term, the leading sphere integrand, after pulling
surface area back to the unit sphere, is

    ik/(16pi^2) {2t|F|^2
              -(2t-1)exp(2ikR(t-1))conjugate(F)^2
              -exp(-2ikR(t-1))F^2}.

Both oscillatory integrals tend to zero by (5.5); the nonoscillatory term
gives the flux in (5.6). Green on the own exterior truncation, using
e_j=0 on its complete inner wall, gives

    (e_j,f_j)_(Gj intersect B_R)
       =integral_SR conjugate(e)partial_r e-Q_j^e(R).

This proves the source-work formulas, including the forward optical term.
The limiting flux in (5.6) has no asserted sign. In particular neither
this flux nor the bulk forcing can be replaced by the outgoing norm E_D.

## 6. Mixed Green: the forward term is paid before cancellation

At every point of the complete own wall,

    v_j=delta_j q_j,
    partial_nu_j v_j=d_T.grad_Gamma_j q_j
                         -h_Gamma_j delta_j q_j-ikq_j,
    e_j=0,       partial_nu_j e_j=p^2 conjugate(q_j)-q_j. (6.1)

Here d_T=d-delta_j nu_j and h_Gamma_j=div_Gamma_j nu_j.
The first two formulas are minus the accepted v_D traces. The last
formula has no derivative-of-p contribution because U_j vanishes there.
Define the complex original-source wall moment

    C_j^p=integral_Gamma_j delta_j p^2 conjugate(q_j)^2.

For every sufficiently large R, Green gives, with the material-outward
wall normal and hence the negative inner fluid normal,

    4ik integral_(Gj intersect B_R) p^2 conjugate(v_j)^2
      = B_R(v,e)-C_j^p-Fwd,
    B_R(v,e)=integral_SR[conjugate(v)partial_r e
                                    -e partial_r conjugate(v)]. (6.2)

The Fwd term in this equation is indispensable: the complete own-wall
pairing is C_j^p-integral delta_j|q_j|^2=C_j^p+Fwd.

Here is its exact outer-sphere evaluation. For z=p^2 conjugate(s),
B_R(v,z) has leading integrand

    2ik t exp(2ikR(t-1))conjugate(A)conjugate(F)/(16pi^2),

whose integral tends to zero by (5.5). The forward endpoint also has
A(d)=0. The outgoing-outgoing part is

    lim_R B_R(v,s)=2i gamma integral_S2 F conjugate(A)
                 =-Fwd.

Since e=z-s, one obtains

    lim_R B_R(v,e)=Fwd,
    C_j^p=-4ik lim_R integral_(Gj intersect B_R)
                                      p^2 conjugate(v_j)^2. (6.3)

The integral in (6.3) is the spherical improper limit furnished by (6.2),
not an absolutely convergent exterior volume norm. The two appearances
of Fwd cancel ONLY after the full source and outgoing cross term have
been evaluated. No new opposite sign remains from this pairing.

## 7. Both walls and every hidden-fluid contribution

Use R enclosing both original materials. Up to sets of volume zero,

    Gj intersect B_R=(E intersect B_R) disjoint union O_j.

All e_j,v_j,f_j agree on E. The filled-domain calculations thus give
the exact finite-radius decompositions

    integral_(Gj intersect B_R)|grad b_j|^2
        =integral_(E intersect B_R)|grad b|^2+k^2N_j,
    integral_(Gj intersect B_R)|v_j|^2
        =integral_(E intersect B_R)|v|^2+X_j+k^2N_j,
    integral_(Gj intersect B_R) conjugate(e_j)f_j
        =integral_(E intersect B_R) conjugate(e)f-4k^2N_j. (7.1)

In particular each source-work contribution from O_j is the real,
evaluated value -4k^2N_j. The corresponding full filled energy is
4k^2N_j. Subtracting the j=1 and j=2 formulas retains exactly those
finite offsets, while the exterior divergence is common.

For an explicit accounting of hidden fluid, let

    H=(G_1 intersect G_2) minus closure(E),
    M_1=D_2 intersect G_1,       M_2=D_1 intersect G_2.

Then, up to original-wall sets of zero volume,

    N_j=integral_Mj |U_j|^2+integral_H |U_j|^2,
    X_j=integral_Mj |partial_d U_j|^2
                                +integral_H |partial_d U_j|^2. (7.2)

The two terms over H use their respective OWN fields. Their differences
are never replaced by zero. This includes every bounded component,
even if there are infinitely many.

Subtracting (6.3) on the two complete original walls removes only the
common E integral and gives the finite, source-sensitive identity

    C_1^p-C_2^p=-4ik [ integral_O1 p^2 conjugate(v_1)^2
                           -integral_O2 p^2 conjugate(v_2)^2 ],
    |C_1^p-C_2^p| <=4k [X_1+X_2+k^2(N_1+N_2)]
                    <=8k^3(N_1+N_2).                  (7.3)

The first bracket equals the two material-piece integrals plus
integral_H p^2(conjugate(v_1)^2-conjugate(v_2)^2). This is its exact
hidden-fluid term. Estimate (7.3) is an actual full-source bound by
(4.1)-(4.2), not a freely prescribed wall moment. It has no opposite
phase-current sign and is not an estimate by a strict fraction of Fwd.

There is also a compact distributional check of every surface and bulk
source. Extend U_j by zero in D_j, calling the result W_j; put
H_0=W_1-W_2 and mu=q_1 delta_Gamma1-q_2 delta_Gamma2. Then H_0 is
compactly supported H^1, LH_0=mu, and T H_0 is the compact L^2 function

    1_G1 v_1-1_G2 v_2.

There is no derivative delta here, because W_j has zero trace at its
wall. Multiplication and conjugation give the complete equation

    L(JH_0)=Jmu+4ik J(T H_0).                           (7.4)

For distributions, Jmu means multiplication by p^2 after conjugation.
Writing hats for Fourier transform with exp(-i xi.x), evaluate (7.4)
on the radiation sphere k omega. Let xi=k(2d-omega). Then

    widehat(Jmu)(k omega)
       =conjugate((k^2-|xi|^2)widehat(H_0)(xi))
       =-4k^2 w conjugate(widehat(H_0)(xi)),
    4ik widehat(J T H_0)(k omega)
       =+4k^2 w conjugate(widehat(H_0)(xi)).              (7.5)

They cancel exactly. Thus transforming only the two wall densities and
discarding the bulk defect would create a spurious radiating source.
The compact calculation keeps the hidden field U_1-U_2 inside H_0 and
uses the actual source equation, not extra off-shell measurements.

## 8. Exact comparison with E_D/k and the remaining A2 inequality

The calculation has transferred the full spectral loss to the original
source and has evaluated its exterior cost. To identify precisely what
is and is not supplied, define on the unchanged fields

    S_j(R)=integral_(Gj intersect B_R)
                                  [2|grad b_j|^2-|v_j|^2],
    S_E(R)=integral_(E intersect B_R)
                                  [2|grad b|^2-|v|^2].

Equations (3.7),(5.4),(7.1) prove

    S_j(R)=S_E(R)+||grad_(d-perp)u_j||^2,
    lim_R S_j(R)/R=lim_R S_E(R)/R=Fwd-E_D/k>0.           (8.1)

The complete bounded filled contribution is positive and finite. It
does not create an opposite sign; divided by R it tends to zero. Both
the Fwd growth coefficient and the E_D/k growth coefficient are carried
by the common unbounded exterior. Merely strengthening the compression
norm or the bounded-domain spectral gap does not change these identities.

For the A2 application, retain the exact accepted collar hypotheses and
the complete quantities C(s),L_j(s) in part6 of edce6d1507222d53. No such
collar is claimed for an arbitrary CB pair. That accepted identity is

    C(s)+L_j(s)=-Fwd.

Thus its proposed independent A2 lower bound

    L_j(s)>=-C(s)-E_D/k

is equivalent, on this same actual source, to Fwd<=E_D/k. The present
global multiplier realizes its exact unpaid comparison in either form

    lim_R S_E(R)/R <= 0,                                (8.2)

or, equivalently,

    lim_R Q_j^e(R)/(2R)
       <= (1/4) lim_R integral_SR |(partial_r-ik)e|^2.    (8.3)

The left side in (8.3) is Fwd and the right side is E_D/k, with EVERY
term evaluated in (5.3)-(5.6). An independent two-wall geometric proof
of (8.2) would be a contradiction to (1.1). None is supplied by the
bounded spectral loss: the exact filled term in (8.1) has the other
sign and only contributes a finite offset. The complete source moment
(7.3) is complex and bounded, not the signed exterior growth estimate
(8.2). Equation (4.5) shows why pairing the defect against its transformed
derivative cannot turn it into that estimate by discarding a bulk term.

This does not prove (8.2) impossible for a hypothetical distinct matching
pair. It identifies the additional physical comparison required for
this mechanism. No arbitrary outgoing test field is substituted for
the original source, and no statement about a uniform estimate on free
densities is used to reject an actual-pair estimate.


## 9. Detailed convergence, Green-domain, and scope checks

A smooth multiplier m with bounded derivatives through order two on
closure(O) takes C_c^infinity approximants to H_0^1 approximants, and
Delta(mz)=m Delta z+2grad m.grad z+(Delta m)z is L^2 for z in Dom(A_O).
This proves the product-domain claim for coordinate multiplication and
every m_a used in Section 2, without a boundary regularity theorem.
Pairing L_O((d.x)u)=2partial_d u with any y in H_O gives
(y,partial_d u)=(L_Oy,(d.x)u)/2=0.
The case a=0 of the compression bound is ||Pi||<=1.

The spectral coefficient of h is 4ik(e_l,Jv)/(k^2-lambda_l) away from
the full kernel. Since
sup_(lambda_l!=k^2) (1+lambda_l^2)/(k^2-lambda_l)^2 is finite, Parseval
gives convergence of this series in the graph norm of A_O. Moreover
sum |(e_l,Jv)|^2/|lambda_l-k^2|
 <=g_O^(-1)||Jv||^2<infinity.
The signed sum in (3.3) is therefore absolutely convergent, retaining
every lower eigenvalue, and gives the same Helmholtz energy by spectral
diagonalization. No sign has been attached to an individual denominator.

The correction estimates in (3.4) include the kernel. Since
||Pi Ju||<=||u||/sqrt(2), the triangle inequality gives
||Pi(Ju-u)||>=(1-1/sqrt(2))||u||.
Also ||Ju-u||^2=2N-2Re(u,Ju), while
|(u,Ju)|=|(u,Pi Ju)|<=N/sqrt(2). This proves the second bound.
The identity (u,f)=0 gives (Ju-u,f)=(Ju,f)=-4k^2 N.
Using the zero Dirichlet trace, its real part is minus the Helmholtz
energy of e. With e=-2ip b, the pointwise positive identity (3.6)
then proves all the filled b-integrals in (3.7).
If grad_(d-perp)u=0, zero extension of u, legitimate for H_0^1, has
zero transverse derivatives. Its Sobolev restrictions to almost every
transverse plane are constant, and compact support forces those
constants to be zero. Thus a nonzero u has a strictly positive last
quantity in (3.7).

For the weak conormal form, if eta belongs to H_0^1, the defining
distributional equation for z makes B_O(eta,z)=0. If instead L eta=0
weakly and z belongs to H_0^1, density gives
integral grad(conjugate eta).grad z-k^2 integral conjugate eta z=0.
The actual v is H^1(O), because the original field is smooth up to its
own wall in a bounded enclosing set. These observations prove (4.4)
from L_Oh=f and L_OPi w_0=0. They also justify the use of the full
H^1/H_0^1 conormal functional without assuming trace charts everywhere.

In (4.5) L(Jv) is the differential expression, not a declaration that
Jv lies in the Dirichlet operator domain. The actual U is smooth on
the closure of its filled region from its own fluid, so v,Tv and the
displayed source terms are L^2 there. Distributional integration by
parts using u in H_0^1 gives
(u,Tv)=(-partial_d u+ik u,v)=(-Tu,v)=-||v||^2.
Complex scalar conjugation in the first slot gives
(L(Jv),Ju)=-4ik(JTv,Ju)=-4ik(u,Tv), which proves the cancellation
with the sign printed in (4.5).

For the sphere averaging step (5.5), the rotation average about d of a
smooth function c on S^2 is a smooth function of t on [-1,1]. Near
each pole, Taylor expansion in two tangent coordinates followed by
circular averaging removes odd degrees and produces powers of
1-t^2; the same argument applied to derivatives gives endpoint
smoothness. Therefore integration by parts in
2pi integral_(-1)^1 exp(2ikr(t-1))bar c(t)dt bounds it by C/r,
including its endpoint terms. The actual F is smooth by its compact
source integral. Thus every stated oscillatory cross term has this
bound. Differentiating that same compact integral gives the uniform
O(r^-2) derivative remainders used in Sections 5--6. Sphere integration
of the energy remainder is O(1/r) and radial integration is O(log R),
while all flux remainders in Sections 5--6 tend to zero. This supplies
the finite-radius and full far-field justification for all those limits.

The hidden-domain decompositions in Section 7 are measure identities:
their omitted sets lie on Gamma_1 union Gamma_2, a volume-null set.
They use no finite-component decomposition and no equality of the fields
on H. Extending the zero-trace fields by zero creates no first-derivative
surface delta. Their difference vanishes on E and outside an enclosing
ball; hence H_0 is compactly supported H^1. The source equation follows
from the accepted distributional original-wall equation. Product
differentiation for a compact distribution z gives
L(Jz)=J(Lz)+4ik J(Tz).
Also hat(TH_0)(xi)=i(d.xi-k)hat H_0(xi) and
hat(Jz)(eta)=conjugate(hat z(2kd-eta)).
Since |k(2d-omega)|^2=k^2(5-4t), substitution gives both signs in
(7.5), with no off-shell physical measurement assumption.

Finally, all C(s),L_j(s) references in Section 8 mean the exact part 6
formulas of edce6d1507222d53 under every part 5 hypothesis. The sphere
origin used for this proof need not be the collar center: multiplying
F by the unit phase exp(ik omega.o) does not change E_D or Fwd.
The current proof does not use any collar for its parts 1--6 or for
the displayed identities for S_E. Only its conditional A2 translation
uses that additional geometry. Substituting the independently evaluated
limits (5.3) and (5.4) into (8.3) gives Fwd<=E_D/k exactly, and
(8.1) gives the equivalent nonpositive S_E growth target.
No such contrary estimate has been deduced from the spectral loss.

## 10. Prior method and non-conclusions

Harrell and Stubbe, Trace identities for commutators, with applications
to the distribution of eigenvalues, arXiv:0903.0563v1 (2009),
Theorems 2.1--2.2 with proofs, Section 3 Proposition 3.1 and formulas
(3.6)--(3.8), and the opening Section 6 unitary identities, record the
exponential-multiplier commutator/moment mechanism. Their operator G
is linear and domain-preserving, their H self-adjoint, and their P a
spectral projection. Here these correspond to m_a,A_O,Pi only after
the product-domain check. The antilinear J is introduced separately
using ordinary conjugation and the real Dirichlet operator.
The individual moments and compression bound have been derived in full
in Section 2; no abstract trace theorem is invoked as a proof premise.

Demirel and Harrell, On semiclassical and universal inequalities for
eigenvalues of quantum graphs, arXiv:0911.1896v1 (2009), Theorem 2.13
and the exponential step in the proof of Theorem 2.11, were a pointer
to that original method. No graph vertex, topology, or low-spectrum
ordering hypothesis is transferred to a filled domain.
These two citations acknowledge method overlap and do not furnish an
original scattering-source estimate.

The conclusion is exactly the complete modulation/source-cost statement.
All resonances, hidden fluid, original-wall source data and outgoing
cross terms remain. A1/A2, a weaker matching-pair contradiction, and
general CB/SC uniqueness remain unproved by this calculation.
It does not establish that an independent opposite geometric estimate
is impossible. The local polynomial transfer and the separate actual-plane
projection are outside this theorem and are not premises.

## intuition
A full Dirichlet eigenspace has a numerical plane-modulation loss, but applying that modulation to the unchanged physical field pays a nonzero resonant correction and a noncompact source. The exact exterior cost and all two-wall/hidden-fluid terms determine the S_E comparison; no contrary A2 estimate is asserted.

exec
/bin/bash -lc "sed -n '1,230p' ../fact_graph/facts/e069ec44db95bf21.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: e069ec44db95bf21
problem_id: cb-uniqueness-20261010t153933z
author: stage11r2b
predecessors: [2c98210dc59fde04, 4cd51a75ed22d09d]
glossary_introduces: {}
external_refs: [{"key": "C033_COMPLETE", "authors": [], "title": "Complete carrying exposed-contact dependency: Exposed component rigidity for the original physical pair", "arxiv": null, "year": 2026, "cited_for": "Accumulating-open-set tangent-sheet argument; same/opposite exposed tangency, common-wall propagation, compact exposed transverse circles and rational constant angle. Finite boundary order is taken instead from accepted 2c98210dc59fde04.", "authorship_note": "Historical project manuscript; individual authorship not specified in the carried file.", "commit": "5afeef3da02a27edf671e3b35f90083fd504ec03", "paper_id": "single-far-field-root@5afeef3da02a27edf671e3b35f90083fd504ec03:C033_COMPLETE", "path": "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_125/CB_NEXT_03/topology_T030/candidate002/dependencies/C033_COMPLETE.md", "repository": "ddd99-debug/single-far-field-root", "sha256": "afbfcebe167495aa63ee4085ff068ebca06c07c80f1a46dca0adef5070a7fe3c", "source_status": "Historical proof source only; required argument reconstructed, not an accepted predecessor.", "theorem_id": "Selected assertions 1--3; proof Lemmas A--E"}, {"key": "C044_ORIGINAL_COMPONENTS", "authors": [], "title": "Actual component recombination and nested-pair reduction; New topology, whole-field construction and source proof", "arxiv": null, "year": 2026, "cited_for": "Complete exposed-boundary exhaustion and actual-field disjoint contradiction. Current proof specializes directly to connected original boundaries/materials and proves original-pair strict nesting without constructing replacements.", "authorship_note": "Historical project manuscript; individual authorship not specified in the carried files.", "commit": "5afeef3da02a27edf671e3b35f90083fd504ec03", "paper_id": "single-far-field-root@5afeef3da02a27edf671e3b35f90083fd504ec03:C044", "path": "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_044/phase033/native_phase_033/", "proof_file": "N.md", "proof_sha256": "bf068503870cde5a8ee1e697cd9f02b30464619b2a021e5fd8663f01ab4552d6", "repository": "ddd99-debug/single-far-field-root", "source_status": "Historical proof source only; direct original-CB proof supplied, no hybrid theorem imported.", "statement_file": "S.md", "statement_sha256": "f80c29405b033dd31eb889e0c949e0758bc07fee14e467cddf992b08348756b7", "theorem_id": "S.md(A),(B),(D); N.md Sections 2--4 and 6"}]
---

## statement
# Complete exposed-contact and N/X entrance for the original CB pair

Fix a real number k>0 and a unit vector d in R^3 before choosing any obstacles, and set p(x)=exp(ik d dot x), with coefficient exactly one. For j=1,2 let D_j be a nonempty bounded open subset of R^3 with path-connected material, complete connected compact embedded one-sided C-infinity boundary Gamma_j=boundary(D_j), and connected own exterior G_j=R^3 minus closure(D_j). Here one-sided means that near every boundary point the material and its exterior occupy the two sides of one smooth embedded graph. No restriction on handles or genus is imposed.

Let U_j=p+s_j be the actual sound-soft total field on its complete own exterior: U_j is locally H^1 up to Gamma_j, (Delta+k^2)U_j=0 in G_j, U_j=0 on all of Gamma_j, and s_j is outgoing. Use the full complex far-field normalization
    s_j(r omega)=exp(ikr)F_j(omega)/(4 pi r)+O(r^-2)
for omega in the unit sphere, and assume F_1(omega)=F_2(omega) for every omega. Let nu_j be the unit normal from D_j into G_j and let q_j=partial_nu_j U_j be the actual fluid-side normal source.

Let E be the unbounded connected component of G_1 intersect G_2. Define
    B=Gamma_1 intersect Gamma_2 intersect boundary(E),
    T={x in B: nu_1(x) cross nu_2(x) is nonzero}.
Define C to be the set of x in B for which a neighborhood has coincident original walls, coincident material sides, and a common local exterior half-neighborhood contained in E.

The following conclusions hold.

1. U_1=U_2 on E. The exposed intersection is the disjoint union B=C union T. An exposed contact with nu_1=nu_2 belongs to C; an exposed contact with nu_1=-nu_2 is impossible. The set C is relatively open and closed in each complete Gamma_j, so its common patches propagate to complete connected boundary components of both obstacles. In this CB class C nonempty implies D_1=D_2. Consequently a distinct original pair has C empty and B=T.

2. T is a compact smooth embedded one-dimensional manifold without boundary, possibly empty. It is therefore a finite disjoint union of smooth embedded circles. For each connected circle K in T, the angle
    theta_K=arccos(nu_1 dot nu_2)
is constant on K and belongs to pi Q intersect (0,pi). The opening of the tangent common-fluid wedge is
    alpha_K=pi-theta_K,
so alpha_K/pi is also rational and lies in (0,1). The two exclusive-fluid tangent sectors each have opening theta_K, while the common-material tangent sector has opening alpha_K.

More precisely, at every x in T there is a smooth local coordinate box V with coordinates (a,b,t), where Gamma_1={a=0}, Gamma_2={b=0}, G_1={a>0}, and G_2={b>0} inside V. The whole local common-fluid quadrant {a>0,b>0} is contained in E. Hence the two actual fields glue to a smooth Helmholtz solution on V intersect (G_1 union G_2), and for every Cartesian multiindex beta their complete actual one-sided boundary derivatives satisfy
    partial^beta U_1(x)=partial^beta U_2(x).
In particular grad U_1(x)=grad U_2(x)=0 and q_1(x)=q_2(x)=0. These assertions hold all along every circle. A sufficiently small neighborhood of each whole circle can be chosen so that all its common-fluid points lie in E.

3. The original materials intersect: D_1 intersect D_2 is nonempty. If D_1 and D_2 are distinct, exactly one of the following alternatives holds.

(N) T is empty and, after exchanging the original labels if necessary,
    closure(D_-) is compactly contained in D_+.
Here D_- and D_+ are exactly D_1 and D_2 in some order; no union, intersection, filled obstacle, hybrid, or replacement pair occurs. In this case E=G_+ and the original whole boundaries are disjoint.

(X) T is nonempty and is the finite collection of exposed constant-rational-angle circles described in part 2, with exactly its actual-domain and jet conclusions.

For avoidance of an unintended domain extension, all identifications of the two actual fields are confined to E and the stated local overlaps already proved to lie in E. No equality of U_1 and U_2 on a hidden bounded component of G_1 intersect G_2 is asserted. There is no assertion that hidden intersections are transverse or have finitely many components. No PDE field is assigned to common material; smooth extensions used for finite Taylor arguments are not Helmholtz continuations through material. Neither alternative (N) nor (X) is excluded here. No orthogonal circle, analytic wall, Taylor convergence, absence of resonance, extra illumination, or CB/SC uniqueness is concluded.

## proof
# Proof of the complete original-pair entrance

## 0. Exact dependencies and proof sources

The mathematical predecessors are the accepted native facts
    2c98210dc59fde04
and
    4cd51a75ed22d09d.
Only their following exact portions are used.

Fact 2c98210dc59fde04, part 1 and its opening hypotheses, supplies smoothness of each actual field up to its own complete smooth wall and finite full boundary order at every wall point for every real field Im(exp(-i vartheta)U_j), for each real constant vartheta. Taking vartheta=-pi/2 gives finite order for Re U_j. It imposes no material or boundary connectedness, so the present CB obstacles satisfy its assumptions. We do not redo its boundary-frequency proof or assume that an arbitrarily selected low-order coefficient is nonflat.

Fact 4cd51a75ed22d09d, part 1, supplies U_1=U_2 on the unbounded common-fluid component E for the present same fixed coefficient-one plane and complete FF4 data. Its hypotheses allow the current smooth CB pair. No equality on a hidden component, zero-extension H^2 assertion, or source deletion is taken from it.

The proof technique for exposed contact is from the historical source
C033_COMPLETE, "Complete carrying exposed-contact dependency / Exposed component rigidity for the original physical pair", at
materials/research_archive/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_125/CB_NEXT_03/topology_T030/candidate002/dependencies/C033_COMPLETE.md,
fixed repository commit 5afeef3da02a27edf671e3b35f90083fd504ec03,
SHA256 afbfcebe167495aa63ee4085ff068ebca06c07c80f1a46dca0adef5070a7fe3c.
Its selected assertions 1--3 state: for the same complete sound-soft data, exposed equal-normal contact is local same-side common wall, exposed opposite-normal contact is impossible, common exposed patches propagate to complete boundary components, and the remaining exposed intersection is a finite union of constant-rational-angle transverse circles. Its proof Lemmas A--E are reconstructed in Sections 2--5 below. The source itself and its historical verdict are not premises.

The topology and disjoint-field mechanism were read in historical source C044, "Actual component recombination and nested-pair reduction" (S.md), and "New topology, whole-field construction and source proof" (N.md), at
materials/research_archive/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_044/phase033/native_phase_033/.
Both are at the same fixed commit. Their SHA256 values are respectively
f80c29405b033dd31eb889e0c949e0758bc07fee14e467cddf992b08348756b7
and
bf068503870cde5a8ee1e697cd9f02b30464619b2a021e5fd8663f01ab4552d6.
The precise source assertion used as a guide is C044(A): if T is empty, the union of a general original pair is exhausted by finitely many separated complete outer original material components, and each other original component lies strictly inside one of them or is that same component. C044(B),(D) then exclude disjoint original materials by actual-field gluing. For the present CB hypotheses Sections 6--8 give a direct proof on the original pair. No general component-recombination theorem, newly constructed obstacle, or unverified source assertion is invoked as a black box.

All other steps are proved in this proof. No external published theorem is used to import a missing contact, nesting, or uniqueness assertion.

## 1. Elementary domain facts and the finite Taylor input

Put Omega=G_1 intersect G_2. Since the obstacles are bounded, Omega contains the exterior of some ball, a connected set. Every unbounded component of Omega meets that set, so E is its unique unbounded component. Components of an open subset of R^3 are open: a small ball about any of their points stays in the open set and in the same component. In particular E is open, nonempty, and proper. It is proper because it misses the nonempty open D_1. Thus boundary(E) is nonempty; otherwise E would be both open and closed in connected R^3.

One has
    boundary(E) subset Gamma_1 union Gamma_2.                 (1)
Indeed, a point off both walls either lies inside at least one open material, and then cannot be approached by E, or lies in Omega. In the latter case a connected small ball stays in Omega; if it meets E it lies in the same component E, making its center interior to E rather than a boundary point. This proves (1). Also no point of boundary(E) lies in the interior of either material.

A finite smooth extension across an own wall will be used only to compute Taylor polynomials. Here is an explicit construction adequate for every occurrence. Flatten the graph z=f(s), s in R^2, by t=z-f(s). For a function v(s,t) smooth for t>=0, and a fixed nonnegative integer M, choose real coefficients c_1,...,c_(M+1) satisfying
    sum_(ell=1)^(M+1) c_ell (-ell)^r=1,  0<=r<=M.
The coefficient matrix is a Vandermonde matrix on the distinct numbers -1,...,-(M+1), so it is invertible. For t<0 sufficiently small set
    v_ext(s,t)=sum_(ell=1)^(M+1)c_ell v(s,-ell t);
for t>=0 retain v. The displayed equalities match all normal derivatives through order M and, after tangential differentiation, all mixed derivatives of total order at most M. Thus this is a C^M extension on a smaller chart. It need not satisfy any PDE at t<0.

For u=Re U_j and a wall point translated to 0, fact 2c98210dc59fde04 supplies a least degree m>=1 with nonzero full Taylor term P_m. Choose the preceding finite extension with M>=m+1 when needed. The lower Taylor terms are zero, and differentiating the actual equation on the true side and taking boundary limits yields
    Delta P_m=0.                                            (2)
For m>=2 this follows by equating degree m-2 in Delta u+k^2u=0; for m=1 it holds for every linear polynomial. If the wall has tangent plane z=0 at 0, substitution of a smooth wall parametrization into the zero trace gives
    P_m(s,0)=0.                                             (3)
Only the finite jet is involved in (2),(3).

## 2. The accumulating-open-set tangent-sheet argument

We prove the local assertion needed for both tangencies. Let u be Re U_j in a graph chart with true fluid side z>f(s), zero trace on z=f(s), and let the contact point be (s,z)=(0,0). Let g be another smooth graph with
    f(0)=g(0)=0, Df(0)=Dg(0)=0.
There is no open set A in the s-disk, with 0 in its closure, such that
    g(s)>f(s),  u(s,g(s))=0  for every s in A.                (4)

To prove this, take the finite least degree m from Section 1 and a C^(m+1) extension u_ext. Define on a small full s-disk
    H(s)=integral_0^1 partial_z u_ext(s,f(s)+t(g(s)-f(s))) dt.
For s in A, the whole vertical segment from f(s) to g(s) is on the true solution side or its wall. The fundamental theorem of calculus gives
    (g(s)-f(s)) H(s)=u(s,g(s))-u(s,f(s))=0.
Its positive prefactor gives H=0 on the open set A. Consequently every derivative of H of order at most m-1 is zero on A and, by continuity and accumulation at 0, is zero at 0.

Since f(s),g(s)=O(|s|^2), the homogeneous term of degree m-1 of H is exactly
    partial_z P_m(s,0).                                     (5)
For detail, the derivative of the degree-m field term has degree m-1; its terms containing z acquire strictly higher s degree after substituting z=f+t(g-f)=O(|s|^2). Every higher field term contributes degree at least m, and every lower field term is zero. This proves (5), including m=1. Hence partial_z P_m(s,0)=0.

A harmonic polynomial with both its value and its normal derivative zero on z=0 must be zero. To verify this directly, write P_m=sum_r z^r h_r(s), with h_r=0 beyond its degree. Equations (2),(3),(5) give h_0=h_1=0 and
    (r+2)(r+1)h_(r+2)=-Delta_s h_r
for all nonnegative r. Induction makes every h_r zero, contradicting P_m nonzero. This proves the local assertion.

In particular no cone or thickness estimate on A, no lower bound on g-f, no division by a source amplitude, and no convergence of an infinite Taylor series was used.

## 3. Parallel exposed contact and common-wall propagation

Take x in B.

If nu_1(x)=nu_2(x), translate and rotate to x=0 and these normals equal to e_3. In a sufficiently small cylinder each D_j is z<f_j(s), with f_j(0)=0 and Df_j(0)=0. Choose the cylinder so both graphs stay below a fixed interior top height and above its bottom. Its common exterior is
    z>max(f_1(s),f_2(s)).
It is connected: raise two points to that fixed height, join them horizontally there, and descend. It meets E because x is in boundary(E), so it is wholly contained in E.

At every s with f_2(s)>f_1(s), the point (s,f_2(s)) is in G_1. Approach it from this common exterior. Equality on E and the complete zero trace of U_2 give U_1(s,f_2(s))=0. If the open set {f_2>f_1} accumulates at 0, Section 2 applied to Re U_1 is a contradiction. Exchanging the two indices in this argument also excludes accumulation of {f_1>f_2}. If f_1 and f_2 differed arbitrarily close to 0, an infinite subsequence of such differences would have one of these two signs. They therefore coincide on a smaller disk. The material sides agree, and the common exterior half-chart lies in E. Thus x belongs to C.

If nu_1(x)=-nu_2(x), take nu_1(x)=e_3, and write locally
    D_1={z<f(s)}, D_2={z>g(s)},
with f,g tangent to z=0 at the origin. The local common exterior consists of fibers f(s)<z<g(s) where g>f. Let A be the projection onto the s-disk of the portion of E in a small cylinder containing these graphs between its horizontal faces. The projection of an open set is open. Since x is in boundary(E), there are points of A tending to 0. For s in A the fiber (f(s),g(s)) contains a point of E and is a connected subset of Omega, so the entire fiber lies in E. Letting z increase to g(s) and using U_2's zero trace gives U_1(s,g(s))=0. Section 2, now applied to exactly this accumulating open A and Re U_1, is a contradiction. This uses only the fibers incident to E and makes no claim about inaccessible fibers.

Every exposed intersection is now either in C or has nonparallel normals. The definitions make C and T disjoint, proving B=C union T.

By definition C is relatively open in each Gamma_j. For relative closedness in Gamma_1 take x_l in C with x_l tending to x in Gamma_1. The sets Gamma_2 and boundary(E) are closed, so x lies in B. Smoothness of the normals and nu_1(x_l)=nu_2(x_l) imply nu_1(x)=nu_2(x). The proved same-normal argument puts x in C. This establishes closedness in Gamma_1. The identical sequence argument with Gamma_2 as the containing surface establishes closedness in Gamma_2. A relatively clopen set is a union of complete connected components. In the current class both complete boundaries are connected, so C nonempty forces
    Gamma_1=Gamma_2=C.

This equality of boundaries implies equality of the obstacles under the given connected-exterior hypotheses. The connected G_1 avoids Gamma_2 and lies in the disjoint union D_2 union G_2; it meets G_2 near infinity, so G_1 is contained in G_2. Applying this argument to connected G_2 and Gamma_1 gives the reverse inclusion. One-sidedness implies closure(G_j)=G_j union Gamma_j and D_j=R^3 minus closure(G_j), so D_1=D_2. Thus a distinct pair has no exposed common patch or exposed parallel tangency.

## 4. Local exposed transverse geometry, closedness, and compactness

At x in T choose smooth local wall defining functions a,b positive on G_1,G_2 respectively. Their gradients are independent at x. Add a coordinate t whose differential is nonzero along the intersection of their tangent planes. The inverse function theorem supplies a sufficiently small rectangular coordinate box V in (a,b,t). There the two walls are a=0 and b=0, and their only intersection is the t-axis a=b=0.

The common-fluid quadrant a>0,b>0 in this box is connected. Because x is exposed, it meets E, and therefore it is wholly contained in E. Every point of the local t-axis is in its closure and outside E, so is in boundary(E). Shrinking the box retains nonparallel normals throughout its axis. Consequently T in this box is the entire smooth open axis interval. This proves the local embedded-manifold assertion, with no local boundary.

For global closedness, take any convergent sequence x_l in T. Its limit x is in the closed set Gamma_1 intersect Gamma_2 intersect boundary(E), which is bounded. If its normals remain nonparallel then x is in T. Opposite limiting normals are forbidden by Section 3. If the limiting normals agree, Section 3 gives coincident walls on a neighborhood of x, in which there are no transverse intersection points; this contradicts x_l tending to x. Thus every limit lies in T. It is closed and bounded in R^3, hence compact. This is the step that excludes accumulation through either sort of tangency and accumulation onto a common boundary component; local transversality alone would not have proved it.

For completeness, finitely many connected interval charts cover this compact manifold, and every such chart lies in a single connected component. There are therefore only finitely many components. Each is a circle: the smooth unit vector field
    V_T=(nu_1 cross nu_2)/|nu_1 cross nu_2|
is tangent and never zero. On a compact component its integral curves exist for all real times. Each orbit is open by a one-dimensional flow chart, so connectedness forces one orbit to be the whole component. A nonperiodic orbit would give a bijective local diffeomorphism from R onto the component, hence a homeomorphism, contradicting compactness. Thus the orbit has a positive period; the closed subgroup of its periods is discrete because the flow is locally injective, and is LZ for some L>0. The induced map R/(LZ) onto the component is a bijective local diffeomorphism and gives a smooth circle. The original local submanifold charts give its embedded, rather than merely immersed, inclusion.

The neighborhoods V just constructed cover every circle. The common-fluid portion of each lies in E; their union is a neighborhood of the whole circle with the same property. If a metric tubular neighborhood is desired, compactness of the circle places a sufficiently small one inside this union. No conclusion about the geometry outside these exposed neighborhoods is used.

## 5. Complete jets and the constant rational angle

On the common-fluid quadrant from Section 4, U_1=U_2. Equality of all Cartesian derivatives holds there because both are smooth solutions on open own-fluid domains. At x on the local axis take a sequence from that quadrant to x. Smoothness up to each own wall gives
    partial^beta U_1(x)=partial^beta U_2(x)
for every multiindex beta. On V intersect (G_1 union G_2) the two fields therefore glue on their open overlap to a smooth solution of the same Helmholtz equation. They are not defined by this gluing in the common material.

Their zero wall traces imply grad U_j(x)=q_j(x)nu_j(x). The two gradients coincide, and independent real normals are also linearly independent over C, forcing q_1(x)=q_2(x)=0 and the common gradient to vanish.

To analyze the angle, use Re U_1 and its common finite jet with Re U_2. By fact 2c98210dc59fde04 its leading polynomial P_m at x is nonzero and harmonic. The zero trace of each actual field makes it vanish on that wall's tangent plane. Take orthonormal coordinates (y_1,y_2,z) with the z-axis their intersection line and write
    P_m=sum_(a=0)^m z^a p_a(y_1,y_2).
Choose the largest a for which p_a is nonzero. Harmonicity gives Delta_y p_a=0, since the potentially contributing coefficient p_(a+2) is zero. Vanishing of P_m on either tangent plane makes every p_a zero on the corresponding line in the y-plane. The selected p_a has degree n=m-a>0, since a nonzero constant cannot vanish on a line.

Let theta=arccos(nu_1 dot nu_2), so 0<theta<pi. In the oriented normal plane, the intersection of the two half-planes nu_j dot y>0 is the common-fluid tangent sector. Each allowed half-circle of directions has width pi, and their center directions differ by theta, so their overlap has width
    alpha=pi-theta,  0<alpha<pi.                             (6)
Choose polar angle phi so its two boundary rays are phi=0 and phi=alpha. The common-material sector is its negative and has the same width; the remaining two sectors have width theta.

A homogeneous harmonic polynomial of positive degree n in two variables is
    p_a(r,phi)=r^n(A cos(n phi)+B sin(n phi)).
This follows by inserting r^n h(phi) into the planar Laplacian, giving h''+n^2h=0. Vanishing on phi=0 gives A=0, and nonzero p_a gives B nonzero. Vanishing on phi=alpha then gives sin(n alpha)=0. Hence alpha/pi is rational and, by (6), theta/pi is rational.

The angle theta is continuous on each connected component of T. A continuous image of a connected set in R is an interval, whereas an interval with distinct endpoints contains irrational multiples of pi. Because this image lies in pi Q intersect (0,pi), it is a single point. This proves both constant angles. No constancy of the order m, uniform choice of leading amplitude, or analytic wall has been assumed.

## 6. The complete exposed boundary when T is empty

From now on suppose D_1 is distinct from D_2 and T is empty. Section 3 gives C empty, so
    Gamma_1 intersect Gamma_2 intersect boundary(E) is empty. (7)

For j=1,2 put S_j=Gamma_j intersect boundary(E). It is relatively closed in Gamma_j. To prove relative openness, take x in S_j. By (7) it is not on the other wall. It cannot be in the other material, by (1) and exposure, so it is in the other own exterior. Choose a sufficiently small own-wall chart whose closure avoids the other material and wall. Its exterior half-chart is connected and meets E, so belongs to E. All points of its wall patch are therefore in boundary(E), proving the required openness.

Connectedness of the entire original Gamma_j now gives
    S_j is either empty or all of Gamma_j.                  (8)
At least one is all, since boundary(E) is nonempty and satisfies (1). This proves complete exposure exhaustion for the original CB pair without first recombining any materials.

## 7. Both original boundaries cannot be exposed

Suppose both S_1=Gamma_1 and S_2=Gamma_2. Equation (7) makes the two boundaries disjoint. Neither can meet the other's material because it lies in boundary(E); hence
    Gamma_1 subset G_2,  Gamma_2 subset G_1.                 (9)

We first show closure(D_1) and closure(D_2) are disjoint. The connected material D_1 avoids Gamma_2, by (9). Since R^3 minus Gamma_2 is the disjoint union of the open sets D_2 and G_2, connectedness puts D_1 entirely in one of them. It cannot be contained in D_2: that would imply closure(D_1) subset closure(D_2), contradicting the nonempty Gamma_1 subset G_2 in (9). Thus D_1 subset G_2. Its closure misses the open D_2, and (9) says its interior and boundary also miss Gamma_2. Therefore closure(D_1) misses closure(D_2). This uses actual material connectedness, not merely a property of a newly formed union.

We next prove Omega=E without assuming that two own exteriors automatically have connected intersection. Let H=Omega minus E. It is open, as a union of the other open components of Omega, and bounded, since E contains the entire far exterior. If H were nonempty, its boundary would be nonempty. Every point of boundary(H) is outside Omega: at an Omega point a small connected ball belongs either to E or to one of the other components, and so cannot be a boundary point of H. Since closure(H) lies in closure(Omega), it follows that
    boundary(H) subset boundary(Omega) subset Gamma_1 union Gamma_2.
At any such point only one wall is present because the two closed obstacles are disjoint. Its sufficiently small common-fluid region is the connected exterior half-chart. That half-chart lies in E, since every original wall point is exposed. But points of H approaching this boundary point would have to lie in the same half-chart, which is impossible. Thus H is empty.

Because the closed obstacles are disjoint, the two open sets G_1 and G_2 cover R^3. On their overlap Omega=E the actual fields agree. They glue to an entire smooth Helmholtz solution U. The difference s=U-p is an entire Helmholtz solution and agrees with either original outgoing scattered field near infinity.

Here is the elementary outgoing uniqueness argument for this entire field. For an orthonormal spherical-harmonic basis Y_lm, with -Delta_(S^2)Y_lm=l(l+1)Y_lm, project s(r omega) onto Y_lm. Each radial coefficient c_lm(r) solves
    c_lm''+(2/r)c_lm'+[k^2-l(l+1)/r^2]c_lm=0
on r>0. Its two independent solutions are the spherical Hankel functions h_l^(1)(kr) and h_l^(2)(kr). The Sommerfeld condition removes the second coefficient: its leading term is a nonzero multiple of exp(-ikr)/r and (partial_r-ik) of that term has nonzero order r^-1, whereas the first Hankel term has this residual of order r^-2. Radial ODE uniqueness keeps the same outgoing coefficient for all r>0. But h_l^(1)(kr) has a nonzero singular leading term of order r^(-l-1) at 0, whereas c_lm(r) is bounded there because s is smooth. Its coefficient must also be zero. Completeness of the Y_lm then gives s=0 on every sphere and throughout R^3.

Consequently U=p. On any original wall its value is also the limit of the zero trace of its original total field, so p would vanish there. This contradicts |p(x)|=1 for every real x and the nonempty boundary of the nonempty bounded obstacle. Thus both complete original boundaries cannot be exposed.

## 8. Exactly one exposed boundary gives the original strict nesting

By Sections 6--7, exactly one complete boundary is exposed. Exchange the original labels and call its obstacle D_+, the other D_-. Then
    boundary(E)=Gamma_+,  Gamma_- intersect boundary(E)=empty.
We have E subset G_+. It is relatively open in G_+, and its relative boundary is contained in boundary(E) intersect G_+, which is empty. Thus it is relatively closed as well. The given connectedness of G_+ and nonemptiness of E imply
    E=G_+.                                                   (10)

D_- is disjoint from E, so (10) gives D_- subset closure(D_+). In fact D_- subset D_+: an interior point of the open D_- cannot lie on Gamma_+, since every neighborhood of a one-sided smooth wall point contains G_+ points, contradicting that inclusion. Therefore closure(D_-) subset closure(D_+).

If closure(D_-) met Gamma_+, the intersection point could not be interior to D_- by the preceding argument, so would lie in Gamma_- intersect Gamma_+ intersect boundary(E). This contradicts (7). Hence closure(D_-) is a subset of D_+. It is compact because D_- is bounded, and disjoint from the closed boundary Gamma_+, so it is compactly contained in D_+. Equation (10) also proves the asserted equality of the unbounded common exterior with the original outer own exterior. The entire argument has retained the two original obstacles.

## 9. Material intersection and exhaustiveness

If D_1=D_2, nonempty material intersection is part of the hypotheses. For a distinct pair with T empty, Section 8 gives strict nesting of the nonempty original material, so again the materials intersect.

For a distinct pair with T nonempty, take a transverse exposed point. In the local coordinates of Section 4 the nonempty quadrant a<0,b<0 belongs to D_1 intersect D_2. Thus the original materials intersect in this case as well.

The conditions T empty and T nonempty are exclusive and exhaustive. Sections 6--8 prove (N) exactly in the former case, and Sections 4--5 prove all of (X) in the latter. In particular, strict nesting cannot occur in (X), because strict nesting makes the two original boundaries disjoint. This completes the claimed N/X entrance.

All component and compactness statements refer to the exposed set T. The proof never assigns equality to an inaccessible common-fluid component. The only artificial extensions were the finite C^M extensions in Section 1, used for Taylor coefficients; no Helmholtz equation was imposed there. The fields used in the gluing argument in Section 7 were the original actual fields on their true open exteriors, whose union was proved to be all of R^3 in that contradiction case. This argument supplies no exclusion of either surviving alternative and no general uniqueness theorem.


exec
/bin/bash -lc "sed -n '1,135p' ../fact_graph/facts/0ba9435267191a4a.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: 0ba9435267191a4a
problem_id: cb-uniqueness-20261010t153933z
author: stage11n
predecessors: []
glossary_introduces: {}
external_refs: [{"key": "CHHMB2021", "authors": ["Simon N. Chandler-Wilde", "David P. Hewett", "Andrea Moiola", "Jeanne Besson"], "title": "Boundary element methods for acoustic scattering by fractal screens", "arxiv": "1909.05547v2", "year": 2021, "doi": "10.1007/s00211-021-01182-y", "cited_for": "Lemma 2.5, with Definition 2.2 and Sections 2.1–2.3: eventual uniform invertibility and strong convergence for each fixed ambient antilinear load on Mosco-convergent closed subspaces, applied in proof Section 1 to H^1(B_L) with free outer trace and the actual coefficient-one incident-plane load.", "arxiv_url": "https://arxiv.org/abs/1909.05547v2", "grounding": "stage11n round15: exact Matlas authors/title/Lemma 2.5 query returned three unrelated theorems. Official arXiv v2 submission history and publisher Lemma 2.5 checked as fallback. Saved published text lines 252–489, including definitions and the complete proof, read directly; no screen-specific theorem imported. Latest arXiv history lists v2 (2021-02-01); version of record 2021-02-24. Targeted DOI correction search and publisher page found no correction; this is not exhaustive erratum coverage.", "paper_id": "DOI:10.1007/s00211-021-01182-y", "primary_url": "https://link.springer.com/article/10.1007/s00211-021-01182-y", "published_version": "Numerische Mathematik 147 (2021), 785–837; lemma/proof pp.793–794", "theorem_id": "Lemma 2.5"}]
---

## statement
# One reference obstacle versus all strictly nested competitors

Fix \(k>0\) and \(d\in\mathbb S^2\), and retain the incident field

\[
p(x)=e^{ikd\cdot x}
\]

with coefficient exactly one. Write \(B_r(0)=\{x\in\mathbb R^3:|x|<r\}\)
for \(r>0\), \(C\triangle E=(C\setminus E)\cup(E\setminus C)\) for the
symmetric difference of two sets, and \(K\Subset O\) when \(K\) is a
compact subset of the open set \(O\). An admissible obstacle here is a nonempty
bounded open subset of \(\mathbb R^3\) with compact, embedded, one-sided
\(C^\infty\) boundary and connected complete exterior. A legal CB obstacle
additionally has path-connected material and connected complete boundary.
For an admissible obstacle \(C\), put
\(G_C=\mathbb R^3\setminus\overline C\). Let \(U_C=p+s_C\) be its actual
sound-soft total field: \((\Delta+k^2)U_C=0\) on all of \(G_C\), its trace
is zero on all of \(\partial C\), and \(s_C\) is outgoing, meaning
\((\partial_r-ik)s_C(r\theta)=o(r^{-1})\) uniformly in \(\theta\).
Define its full
complex far field by

\[
s_C(r\theta)=\frac{e^{ikr}}{4\pi r}F_C(\theta;d,k)+O(r^{-2}),
\qquad \theta\in\mathbb S^2.
\]

Let \(u_C\in H^1_{\rm loc}(\mathbb R^3)\) be \(U_C\) on \(G_C\) and
zero in \(C\); this is the zero extension of the total field, not of the
scattered field. For a compact set \(K\subset\mathbb R^3\), use the
Newtonian capacity

\[
\operatorname{cap}_N(K)=\inf\left\{
 \int_{\mathbb R^3}|\nabla\eta|^2:
 \eta\in C_c^\infty(\mathbb R^3;\mathbb R),\quad
 \eta\ge1\text{ on a neighborhood of }K\right\}.
\]

For a bounded smooth open set \(C\), \(\lambda_2(C)\) denotes the second
eigenvalue, counted with multiplicity, of the real Dirichlet form
\(v\mapsto\int_C|\nabla v|^2\) with domain \(H^1_0(C;\mathbb R)\).

Fix one admissible reference obstacle \(A_0\) and a radius \(R>0\) with
\(\overline{A_0}\subset B_R(0)\). Set \(U_0=U_{A_0}\),
\(u_0=u_{A_0}\), and \(G_0=G_{A_0}\). The two independent reference
assumptions are exactly

\[
 U_0(x)\ne0\quad\text{for every }x\in G_0,
 \qquad \lambda_2(A_0)>k^2.                         \tag{R}
\]

**Proposition.** There exists
\(\varepsilon=\varepsilon(A_0,k,d,R)>0\) such that every legal CB
obstacle \(D\) satisfying

\[
 \overline D\subset B_R(0),\qquad
 \operatorname{cap}_N\bigl(\overline{D\mathbin\triangle A_0}\bigr)
 <\varepsilon                                             \tag{C}
\]

has the following property. There is no legal CB obstacle \(B\) for
which

\[
 F_D(\theta;d,k)=F_B(\theta;d,k)\quad\text{for all }\theta\in\mathbb S^2
                                                               \tag{F}
\]

and either

\[
 \overline D\Subset B
 \qquad\text{or}\qquad
 \overline B\Subset D.                                    \tag{N}
\]

The radius, shape, topology, curvature, wall separation, and distance
from \(A_0\) of the competitor \(B\) have no initial bound. The smallness
condition (C) applies to \(D\) alone. The threshold is qualitative and
depends only on the displayed fixed data. No capacity power law is
asserted. Neither nonvanishing of \(U_D\) nor a weighted pointwise
comparison at its moving boundary is a hypothesis or a conclusion.

This is exclusion of strictly nested competitors in a one-obstacle
capacity neighborhood. It makes no assertion about competitors with
intersecting original boundaries, about a full singleton far-field
fiber for every such \(D\), or about coverage of general CB geometry
by these neighborhoods. No reference assumption beyond (R),
smoothness, connected exterior, and the fixed enclosing ball is used.

## proof
# Proof of the one-body capacity N-neighborhood proposition

Original argument: stage11a, round13. Submission version prepared by
stage11n, round15, with source and notation clarifications.
The proof uses the stated external Hilbert-space lemma and supplies
the domain and scattering arguments below. It uses no native fact
as a logical predecessor. Historical attributions are stated in
Section 6; they are not substitutes for these arguments.

Throughout, the frequency, direction, incident coefficient and FF4
normalization are those in the statement. All actual fields are the
responses to that one fixed incident plane. Sobolev spaces are complex
unless a real space is specified. Forms are linear in their first
argument. Every zero extension below is across a zero Dirichlet trace;
no global source-free equation for that extension is asserted.

## 1. The qualitative response input and its exact applicability

We first establish the precise application of the existing Mosco
framework needed here. If \(D_n\) are admissible obstacles contained in
the fixed \(B_R\) and

\[
 c_n:=\operatorname{cap}_N(K_n)\longrightarrow0,
 \qquad K_n=\overline{D_n\mathbin\triangle A_0},             \tag{1}
\]

then, for each fixed \(L>R\),

\[

exec
/bin/bash -lc "sed -n '355,465p' ../fact_graph/facts/4cd51a75ed22d09d.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
cover of the compact wall yields the estimate on every fixed enclosing
ball. Hence |u_j(x)|<=C dist(x,boundary O_j).

Let chi_epsilon be a Lipschitz cutoff of that distance, zero at
distance <=epsilon, one at distance >=2epsilon, with gradient at most
C/epsilon. Its error multiplied by u_j tends to zero in H^1:
the extra gradient term is bounded by C on the shrinking strip and
the integral of |u_j|^2+|grad u_j|^2 there tends to zero. The strip's
volume tends to zero; it is bounded and shrinks inside O_j to the empty
set. Each cutoff product has compact support within O_j and is
approximated in H^1 by convolution with smooth kernels of smaller
support. Thus u_j is in H_0^1. Its PDE passes to the variational
equation by density. If O_j is nonempty and u_j=0, analyticity on the
connected G_j would imply U_j=0, contrary to p+s_j at infinity.
If both O_j are empty but D_1 differs from D_2, regular openness of a
smooth one-sided material supplies a point of some D_(3-j) outside
closure(D_j), then a ball in D_(3-j) intersect G_j. That ball is disjoint
from closure(E) and lies in O_j, a contradiction. This also verifies
the nonempty-domain clause without an assumption on the crossing set.

The detailed spectral, source, and far-field calculation now follows.

## 1. Original fields, complete filled domains, and conventions

Fix the original k>0, unit d in R^3 and coefficient-one plane

    p(x)=exp(ik d.x), L=Delta+k^2, T=partial_d-ik.

Let D_1,D_2 be the original nonempty bounded smooth one-sided obstacles,
with connected own exteriors G_j=R^3 minus closure(D_j). For the CB
application their materials and complete boundaries Gamma_j are also
connected. Put U_j=p+s_j, LU_j=0 in G_j, U_j=0 on all Gamma_j, and assume
the outgoing s_j have identical complete complex FF4 far field F:

    s_j(r omega)=exp(ikr)F(omega)/(4pi r)+O(r^-2).

Let E be the unbounded component of G_1 intersect G_2. Accepted fact
edce6d1507222d53 supplies the complete own-wall source and Green
conventions and force/optical/derivative identities used below. Equality
U_1=U_2 on E in this scope follows from the direct argument in Section 0. No equality on a bounded common-fluid component is assumed.
The material-outward normals are nu_j, q_j=partial_nu_j U_j, and
delta_j=d.nu_j. All original-wall integrals below include every point,
including zeros of q_j. Define

    v_j=T U_j=T s_j,        gamma=k/(16pi^2),
    t(omega)=d.omega,       w(omega)=1-t(omega),
    A(omega)=-ik w(omega)F(omega),
    E_D=gamma integral_S2 |A|^2,
    Fwd=2 gamma k integral_S2 w |F|^2.

Here v_j is minus the field called v_D in the accepted fact; E_D is
unchanged. In particular its accepted complete-wall/source identities are

    integral_Gamma_j delta_j |q_j|^2 = -Fwd,
    Im F(d)=gamma ||F||^2,
    Fwd-E_D/k
       = k^2/(16pi^2) integral_S2 [1-t^2]|F|^2 > 0.       (1.1)

For each j put O_j=G_j minus closure(E). These bounded open filled sets
include all hidden fluid on that side. An empty O_j is allowed and all
its integrals are zero. If D_1 differs from D_2 at least one O_j is
nonempty: smooth one-sided obstacles are regular open sets, so distinct
ones have an open material piece in at least one other's own exterior.
For a nonempty O_j the restriction u_j=U_j|O_j is nonzero and
belongs to H_0^1(O_j), with L u_j=0. This interface is rederived here,
rather than imported as a verified statement from A29.

Indeed boundary(O_j) is contained in Gamma_1 union Gamma_2, so it has
volume zero. U_j vanishes at its own wall. At boundary(E) inside G_j it
equals the other field from E, and that other field has zero trace on its
original wall. Thus u_j is zero on the entire boundary of O_j. Smoothness
on compact subsets of the own exterior up to its smooth zero wall makes
the zero extension of U_j across that wall locally Lipschitz. Consequently

    |u_j(x)| <= C_j dist(x,boundary(O_j)).

Distance cutoffs removing an epsilon boundary strip converge to u_j in
H^1: the cutoff gradient is O(1/epsilon), canceled by this bound, and the
strip volume tends to zero. The cutoff functions can be approximated by
smooth compactly supported functions in O_j. This proves H_0^1 without
any Lipschitz or finite-component assertion about the filled boundary.
The PDE then gives the variational eigen-equation. Nonzero follows from
unique continuation in the connected own exterior and the nonzero plane
at infinity. No analytic collar or special crossing geometry is used.

Inner products are (f,g)=integral conjugate(f)g. On a bounded open O let
A_O be the positive variational Dirichlet Laplacian, L_O=k^2-A_O,
H_O=ker L_O, Pi its entire orthogonal projection, Q=1-Pi and

    R=(L_O|H_O-perp)^(-1) Q.

The embedding of H_0^1(O) into L^2 is compact by zero extension into a
fixed ball. Thus H_O has finite dimension and the complement inverse is
bounded. Its actual spectral distance
g_O=dist(k^2,spec(A_O) minus {k^2})>0 is retained; no smallness,
uniform spectral gap, or nonresonance is assumed. Every assertion involving
u,Pi,R below uses the full O and the entire multiplicity of k^2.

## 2. Product domains and a quantitative full-eigenspace loss

Write ell=d.x and m_a=exp(i a k ell), a real. A bounded smooth multiplier
with bounded first two derivatives preserves H_0^1(O). If z is in the
variational operator domain, Delta z is L^2, and the weak product formula
shows that the multiplied function is still in that domain. This avoids
assuming H^2 regularity at the filled boundary.

For a nonzero u in H_O, coordinate multiplication therefore gives

    L_O(ell u)=2 partial_d u,
    Pi partial_d u=0.                                    (2.1)


codex
The cited facts supply the required restriction on the full filled region and the stated N/X classification. Their hypotheses match this candidate. I’m checking the capacity-continuity step next, including the exact Mosco lemma and the unchanged incident-field load.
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

mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
web search: 
web search: Chandler-Wilde Hewett Moiola Besson Lemma 2.5 Mosco convergent closed subspaces fixed Hilbert space coercive compact invertible uniformly invertible variational solutions strong convergence fixed load ...
web search: 
web search: https://link.springer.com/article/10.1007/s00211-021-01182-y
web search: 
web search: '### Lemma 2.5'
codex
The published Definition 2.2 and Lemma 2.5 match the proof’s use of Mosco convergence; no screen-specific assumption enters that lemma. The fixed-load continuity and competitor-confinement arguments check out. I’m now checking whether the limiting mask and its full gradient identity justify the use of (W).
web search: 
web search: https://arxiv.org/pdf/1909.05547v2
codex
The limiting mask selects complete components of the reference field’s nonzero set, so (W) forces the compactly supported limit to vanish. The sphere bridge also covers ramified zeros and both axes. I’m finishing the source and scope checks before writing the report.
web search: 
web search: 'Lemma 2.5 Let'
exec
/bin/bash -lc "sed -n '1,75p' ../fact_graph/facts/e069ec44db95bf21.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: e069ec44db95bf21
problem_id: cb-uniqueness-20261010t153933z
author: stage11r2b
predecessors: [2c98210dc59fde04, 4cd51a75ed22d09d]
glossary_introduces: {}
external_refs: [{"key": "C033_COMPLETE", "authors": [], "title": "Complete carrying exposed-contact dependency: Exposed component rigidity for the original physical pair", "arxiv": null, "year": 2026, "cited_for": "Accumulating-open-set tangent-sheet argument; same/opposite exposed tangency, common-wall propagation, compact exposed transverse circles and rational constant angle. Finite boundary order is taken instead from accepted 2c98210dc59fde04.", "authorship_note": "Historical project manuscript; individual authorship not specified in the carried file.", "commit": "5afeef3da02a27edf671e3b35f90083fd504ec03", "paper_id": "single-far-field-root@5afeef3da02a27edf671e3b35f90083fd504ec03:C033_COMPLETE", "path": "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_125/CB_NEXT_03/topology_T030/candidate002/dependencies/C033_COMPLETE.md", "repository": "ddd99-debug/single-far-field-root", "sha256": "afbfcebe167495aa63ee4085ff068ebca06c07c80f1a46dca0adef5070a7fe3c", "source_status": "Historical proof source only; required argument reconstructed, not an accepted predecessor.", "theorem_id": "Selected assertions 1--3; proof Lemmas A--E"}, {"key": "C044_ORIGINAL_COMPONENTS", "authors": [], "title": "Actual component recombination and nested-pair reduction; New topology, whole-field construction and source proof", "arxiv": null, "year": 2026, "cited_for": "Complete exposed-boundary exhaustion and actual-field disjoint contradiction. Current proof specializes directly to connected original boundaries/materials and proves original-pair strict nesting without constructing replacements.", "authorship_note": "Historical project manuscript; individual authorship not specified in the carried files.", "commit": "5afeef3da02a27edf671e3b35f90083fd504ec03", "paper_id": "single-far-field-root@5afeef3da02a27edf671e3b35f90083fd504ec03:C044", "path": "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_044/phase033/native_phase_033/", "proof_file": "N.md", "proof_sha256": "bf068503870cde5a8ee1e697cd9f02b30464619b2a021e5fd8663f01ab4552d6", "repository": "ddd99-debug/single-far-field-root", "source_status": "Historical proof source only; direct original-CB proof supplied, no hybrid theorem imported.", "statement_file": "S.md", "statement_sha256": "f80c29405b033dd31eb889e0c949e0758bc07fee14e467cddf992b08348756b7", "theorem_id": "S.md(A),(B),(D); N.md Sections 2--4 and 6"}]
---

## statement
# Complete exposed-contact and N/X entrance for the original CB pair

Fix a real number k>0 and a unit vector d in R^3 before choosing any obstacles, and set p(x)=exp(ik d dot x), with coefficient exactly one. For j=1,2 let D_j be a nonempty bounded open subset of R^3 with path-connected material, complete connected compact embedded one-sided C-infinity boundary Gamma_j=boundary(D_j), and connected own exterior G_j=R^3 minus closure(D_j). Here one-sided means that near every boundary point the material and its exterior occupy the two sides of one smooth embedded graph. No restriction on handles or genus is imposed.

Let U_j=p+s_j be the actual sound-soft total field on its complete own exterior: U_j is locally H^1 up to Gamma_j, (Delta+k^2)U_j=0 in G_j, U_j=0 on all of Gamma_j, and s_j is outgoing. Use the full complex far-field normalization
    s_j(r omega)=exp(ikr)F_j(omega)/(4 pi r)+O(r^-2)
for omega in the unit sphere, and assume F_1(omega)=F_2(omega) for every omega. Let nu_j be the unit normal from D_j into G_j and let q_j=partial_nu_j U_j be the actual fluid-side normal source.

Let E be the unbounded connected component of G_1 intersect G_2. Define
    B=Gamma_1 intersect Gamma_2 intersect boundary(E),
    T={x in B: nu_1(x) cross nu_2(x) is nonzero}.
Define C to be the set of x in B for which a neighborhood has coincident original walls, coincident material sides, and a common local exterior half-neighborhood contained in E.

The following conclusions hold.

1. U_1=U_2 on E. The exposed intersection is the disjoint union B=C union T. An exposed contact with nu_1=nu_2 belongs to C; an exposed contact with nu_1=-nu_2 is impossible. The set C is relatively open and closed in each complete Gamma_j, so its common patches propagate to complete connected boundary components of both obstacles. In this CB class C nonempty implies D_1=D_2. Consequently a distinct original pair has C empty and B=T.

2. T is a compact smooth embedded one-dimensional manifold without boundary, possibly empty. It is therefore a finite disjoint union of smooth embedded circles. For each connected circle K in T, the angle
    theta_K=arccos(nu_1 dot nu_2)
is constant on K and belongs to pi Q intersect (0,pi). The opening of the tangent common-fluid wedge is
    alpha_K=pi-theta_K,
so alpha_K/pi is also rational and lies in (0,1). The two exclusive-fluid tangent sectors each have opening theta_K, while the common-material tangent sector has opening alpha_K.

More precisely, at every x in T there is a smooth local coordinate box V with coordinates (a,b,t), where Gamma_1={a=0}, Gamma_2={b=0}, G_1={a>0}, and G_2={b>0} inside V. The whole local common-fluid quadrant {a>0,b>0} is contained in E. Hence the two actual fields glue to a smooth Helmholtz solution on V intersect (G_1 union G_2), and for every Cartesian multiindex beta their complete actual one-sided boundary derivatives satisfy
    partial^beta U_1(x)=partial^beta U_2(x).
In particular grad U_1(x)=grad U_2(x)=0 and q_1(x)=q_2(x)=0. These assertions hold all along every circle. A sufficiently small neighborhood of each whole circle can be chosen so that all its common-fluid points lie in E.

3. The original materials intersect: D_1 intersect D_2 is nonempty. If D_1 and D_2 are distinct, exactly one of the following alternatives holds.

(N) T is empty and, after exchanging the original labels if necessary,
    closure(D_-) is compactly contained in D_+.
Here D_- and D_+ are exactly D_1 and D_2 in some order; no union, intersection, filled obstacle, hybrid, or replacement pair occurs. In this case E=G_+ and the original whole boundaries are disjoint.

(X) T is nonempty and is the finite collection of exposed constant-rational-angle circles described in part 2, with exactly its actual-domain and jet conclusions.

For avoidance of an unintended domain extension, all identifications of the two actual fields are confined to E and the stated local overlaps already proved to lie in E. No equality of U_1 and U_2 on a hidden bounded component of G_1 intersect G_2 is asserted. There is no assertion that hidden intersections are transverse or have finitely many components. No PDE field is assigned to common material; smooth extensions used for finite Taylor arguments are not Helmholtz continuations through material. Neither alternative (N) nor (X) is excluded here. No orthogonal circle, analytic wall, Taylor convergence, absence of resonance, extra illumination, or CB/SC uniqueness is concluded.

## proof
# Proof of the complete original-pair entrance

## 0. Exact dependencies and proof sources

The mathematical predecessors are the accepted native facts
    2c98210dc59fde04
and
    4cd51a75ed22d09d.
Only their following exact portions are used.

Fact 2c98210dc59fde04, part 1 and its opening hypotheses, supplies smoothness of each actual field up to its own complete smooth wall and finite full boundary order at every wall point for every real field Im(exp(-i vartheta)U_j), for each real constant vartheta. Taking vartheta=-pi/2 gives finite order for Re U_j. It imposes no material or boundary connectedness, so the present CB obstacles satisfy its assumptions. We do not redo its boundary-frequency proof or assume that an arbitrarily selected low-order coefficient is nonflat.

Fact 4cd51a75ed22d09d, part 1, supplies U_1=U_2 on the unbounded common-fluid component E for the present same fixed coefficient-one plane and complete FF4 data. Its hypotheses allow the current smooth CB pair. No equality on a hidden component, zero-extension H^2 assertion, or source deletion is taken from it.

The proof technique for exposed contact is from the historical source
C033_COMPLETE, "Complete carrying exposed-contact dependency / Exposed component rigidity for the original physical pair", at
materials/research_archive/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_125/CB_NEXT_03/topology_T030/candidate002/dependencies/C033_COMPLETE.md,
fixed repository commit 5afeef3da02a27edf671e3b35f90083fd504ec03,
SHA256 afbfcebe167495aa63ee4085ff068ebca06c07c80f1a46dca0adef5070a7fe3c.
Its selected assertions 1--3 state: for the same complete sound-soft data, exposed equal-normal contact is local same-side common wall, exposed opposite-normal contact is impossible, common exposed patches propagate to complete boundary components, and the remaining exposed intersection is a finite union of constant-rational-angle transverse circles. Its proof Lemmas A--E are reconstructed in Sections 2--5 below. The source itself and its historical verdict are not premises.

The topology and disjoint-field mechanism were read in historical source C044, "Actual component recombination and nested-pair reduction" (S.md), and "New topology, whole-field construction and source proof" (N.md), at
materials/research_archive/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_044/phase033/native_phase_033/.
Both are at the same fixed commit. Their SHA256 values are respectively
f80c29405b033dd31eb889e0c949e0758bc07fee14e467cddf992b08348756b7
and
bf068503870cde5a8ee1e697cd9f02b30464619b2a021e5fd8663f01ab4552d6.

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
The review found no critical errors or gaps. The spherical conclusions retain P1/P2 as explicit premises, and full uniqueness retains the additional second-eigenvalue condition. I’m writing the verification JSON now.
apply patch
patch: completed
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T180042Z_1d24856ad698/verification.json
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T180042Z_1d24856ad698/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T180042Z_1d24856ad698/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..31a056dafd99226c4481c2b496a2f48d3f9e098e
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T180042Z_1d24856ad698/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Sequential verification found no critical errors or gaps. The proof establishes the capacity exclusion under (W), the independent uniqueness addition under λ₂(A₀)>k², and the spherical conclusions conditional on the explicitly stated analytic premises P1/P2.\n\nSections 1–2 correctly establish both Mosco conditions for the actual inner-zero subspaces of H¹(B_L), retaining the free outer trace. The outgoing form is coercive plus compact, reference invertibility follows from exterior uniqueness, and the unchanged load produces the actual coefficient-one incident-field responses. The required arXiv theorem search returned unrelated results; primary-source fallback confirmed the cited definitions and Lemma 2.5, including its applicability to nonnested closed subspaces and a fixed ambient antilinear load, in the [published paper](https://link.springer.com/article/10.1007/s00211-021-01182-y) and [arXiv version 1909.05547v2](https://arxiv.org/pdf/1909.05547v2). The separate eigenfunction compactness and min–max argument proves the stated second-eigenvalue lower stability with multiplicities retained.\n\nSections 3–5 correctly confine every matching competitor and the entire filled region using the uniform far-field bound and a farthest-point contradiction. Fact 4cd51a75ed22d09d was read: its hypotheses and Parts 1 and 6 support the nonzero variational restriction and the complete hidden-fluid accounting used here. The support-volume estimate, vanishing reference-material error, and analyticity give positive mass at the original amplitude. The binary masks and their full gradient identities pass to the limit without deleting contributions near the reference zero set. The quotient is constant on each complete nonzero component; (W) and compact support force every such constant to vanish, contradicting the positive exterior mass. No homogeneous equation across an interface is needed.\n\nSections 6–7 correctly use Parts 1–3 of the read fact e069ec44db95bf21. The current CB hypotheses match that fact, and its exhaustive alternatives include strict nesting in either order and the exposed transverse X case. The specified X sector lies in O_D. Consequently O_D being empty leaves only strict containment of a distinct competitor inside D. Under the additional spectral gap, the two real parts of the actual smaller-obstacle field are independent by continuation and the fixed incident phases at infinity; their span contradicts min–max. The stronger assumptions of 0ba9435267191a4a are not weakened or imported.\n\nSection 8's local germ construction handles multiple roots and ramification. P2 then isolates the meridional common zeros, including both axes; relative closedness gives compact finiteness. The explicit detours, continuous section, and connected orbit fibers prove path connectedness of the full nonzero exterior. The far-region estimate proves unboundedness and hence (W). The weak-fragment conclusion and the stated spherical capacity corollary follow. The gradient condition in the final fragment consumer is redundant once complete component selection is given, but the full gradient identity is used to obtain that selection in Section 5.\n\nNo applicable P1, P3, P5, P6, or cited-statement chain violation was found. Historical receipts and provenance in the appendix do not substitute for this verification. Acceptance retains the explicit P1/P2 premises and does not assert an all-frequency exclusion of the smaller branch, a frequency-uniform radius, or general CB uniqueness.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T180042Z_1d24856ad698/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T180042Z_1d24856ad698/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..31a056dafd99226c4481c2b496a2f48d3f9e098e
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T180042Z_1d24856ad698/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Sequential verification found no critical errors or gaps. The proof establishes the capacity exclusion under (W), the independent uniqueness addition under λ₂(A₀)>k², and the spherical conclusions conditional on the explicitly stated analytic premises P1/P2.\n\nSections 1–2 correctly establish both Mosco conditions for the actual inner-zero subspaces of H¹(B_L), retaining the free outer trace. The outgoing form is coercive plus compact, reference invertibility follows from exterior uniqueness, and the unchanged load produces the actual coefficient-one incident-field responses. The required arXiv theorem search returned unrelated results; primary-source fallback confirmed the cited definitions and Lemma 2.5, including its applicability to nonnested closed subspaces and a fixed ambient antilinear load, in the [published paper](https://link.springer.com/article/10.1007/s00211-021-01182-y) and [arXiv version 1909.05547v2](https://arxiv.org/pdf/1909.05547v2). The separate eigenfunction compactness and min–max argument proves the stated second-eigenvalue lower stability with multiplicities retained.\n\nSections 3–5 correctly confine every matching competitor and the entire filled region using the uniform far-field bound and a farthest-point contradiction. Fact 4cd51a75ed22d09d was read: its hypotheses and Parts 1 and 6 support the nonzero variational restriction and the complete hidden-fluid accounting used here. The support-volume estimate, vanishing reference-material error, and analyticity give positive mass at the original amplitude. The binary masks and their full gradient identities pass to the limit without deleting contributions near the reference zero set. The quotient is constant on each complete nonzero component; (W) and compact support force every such constant to vanish, contradicting the positive exterior mass. No homogeneous equation across an interface is needed.\n\nSections 6–7 correctly use Parts 1–3 of the read fact e069ec44db95bf21. The current CB hypotheses match that fact, and its exhaustive alternatives include strict nesting in either order and the exposed transverse X case. The specified X sector lies in O_D. Consequently O_D being empty leaves only strict containment of a distinct competitor inside D. Under the additional spectral gap, the two real parts of the actual smaller-obstacle field are independent by continuation and the fixed incident phases at infinity; their span contradicts min–max. The stronger assumptions of 0ba9435267191a4a are not weakened or imported.\n\nSection 8's local germ construction handles multiple roots and ramification. P2 then isolates the meridional common zeros, including both axes; relative closedness gives compact finiteness. The explicit detours, continuous section, and connected orbit fibers prove path connectedness of the full nonzero exterior. The far-region estimate proves unboundedness and hence (W). The weak-fragment conclusion and the stated spherical capacity corollary follow. The gradient condition in the final fragment consumer is redundant once complete component selection is given, but the full gradient identity is used to obtain that selection in Section 5.\n\nNo applicable P1, P3, P5, P6, or cited-statement chain violation was found. Historical receipts and provenance in the appendix do not substitute for this verification. Acceptance retains the explicit P1/P2 premises and does not assert an all-frequency exclusion of the smaller branch, a frequency-uniform radius, or general CB uniqueness.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T180042Z_1d24856ad698/verification.json' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
{
  "verification_report": {
    "summary": "Sequential verification found no critical errors or gaps. The proof establishes the capacity exclusion under (W), the independent uniqueness addition under λ₂(A₀)>k², and the spherical conclusions conditional on the explicitly stated analytic premises P1/P2.\n\nSections 1–2 correctly establish both Mosco conditions for the actual inner-zero subspaces of H¹(B_L), retaining the free outer trace. The outgoing form is coercive plus compact, reference invertibility follows from exterior uniqueness, and the unchanged load produces the actual coefficient-one incident-field responses. The required arXiv theorem search returned unrelated results; primary-source fallback confirmed the cited definitions and Lemma 2.5, including its applicability to nonnested closed subspaces and a fixed ambient antilinear load, in the [published paper](https://link.springer.com/article/10.1007/s00211-021-01182-y) and [arXiv version 1909.05547v2](https://arxiv.org/pdf/1909.05547v2). The separate eigenfunction compactness and min–max argument proves the stated second-eigenvalue lower stability with multiplicities retained.\n\nSections 3–5 correctly confine every matching competitor and the entire filled region using the uniform far-field bound and a farthest-point contradiction. Fact 4cd51a75ed22d09d was read: its hypotheses and Parts 1 and 6 support the nonzero variational restriction and the complete hidden-fluid accounting used here. The support-volume estimate, vanishing reference-material error, and analyticity give positive mass at the original amplitude. The binary masks and their full gradient identities pass to the limit without deleting contributions near the reference zero set. The quotient is constant on each complete nonzero component; (W) and compact support force every such constant to vanish, contradicting the positive exterior mass. No homogeneous equation across an interface is needed.\n\nSections 6–7 correctly use Parts 1–3 of the read fact e069ec44db95bf21. The current CB hypotheses match that fact, and its exhaustive alternatives include strict nesting in either order and the exposed transverse X case. The specified X sector lies in O_D. Consequently O_D being empty leaves only strict containment of a distinct competitor inside D. Under the additional spectral gap, the two real parts of the actual smaller-obstacle field are independent by continuation and the fixed incident phases at infinity; their span contradicts min–max. The stronger assumptions of 0ba9435267191a4a are not weakened or imported.\n\nSection 8's local germ construction handles multiple roots and ramification. P2 then isolates the meridional common zeros, including both axes; relative closedness gives compact finiteness. The explicit detours, continuous section, and connected orbit fibers prove path connectedness of the full nonzero exterior. The far-region estimate proves unboundedness and hence (W). The weak-fragment conclusion and the stated spherical capacity corollary follow. The gradient condition in the final fragment consumer is redundant once complete component selection is given, but the full gradient identity is used to obtain that selection in Section 5.\n\nNo applicable P1, P3, P5, P6, or cited-statement chain violation was found. Historical receipts and provenance in the appendix do not substitute for this verification. Acceptance retains the explicit P1/P2 premises and does not assert an all-frequency exclusion of the smaller branch, a frequency-uniform radius, or general CB uniqueness.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T180042Z_1d24856ad698/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T180042Z_1d24856ad698/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..31a056dafd99226c4481c2b496a2f48d3f9e098e
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T180042Z_1d24856ad698/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Sequential verification found no critical errors or gaps. The proof establishes the capacity exclusion under (W), the independent uniqueness addition under λ₂(A₀)>k², and the spherical conclusions conditional on the explicitly stated analytic premises P1/P2.\n\nSections 1–2 correctly establish both Mosco conditions for the actual inner-zero subspaces of H¹(B_L), retaining the free outer trace. The outgoing form is coercive plus compact, reference invertibility follows from exterior uniqueness, and the unchanged load produces the actual coefficient-one incident-field responses. The required arXiv theorem search returned unrelated results; primary-source fallback confirmed the cited definitions and Lemma 2.5, including its applicability to nonnested closed subspaces and a fixed ambient antilinear load, in the [published paper](https://link.springer.com/article/10.1007/s00211-021-01182-y) and [arXiv version 1909.05547v2](https://arxiv.org/pdf/1909.05547v2). The separate eigenfunction compactness and min–max argument proves the stated second-eigenvalue lower stability with multiplicities retained.\n\nSections 3–5 correctly confine every matching competitor and the entire filled region using the uniform far-field bound and a farthest-point contradiction. Fact 4cd51a75ed22d09d was read: its hypotheses and Parts 1 and 6 support the nonzero variational restriction and the complete hidden-fluid accounting used here. The support-volume estimate, vanishing reference-material error, and analyticity give positive mass at the original amplitude. The binary masks and their full gradient identities pass to the limit without deleting contributions near the reference zero set. The quotient is constant on each complete nonzero component; (W) and compact support force every such constant to vanish, contradicting the positive exterior mass. No homogeneous equation across an interface is needed.\n\nSections 6–7 correctly use Parts 1–3 of the read fact e069ec44db95bf21. The current CB hypotheses match that fact, and its exhaustive alternatives include strict nesting in either order and the exposed transverse X case. The specified X sector lies in O_D. Consequently O_D being empty leaves only strict containment of a distinct competitor inside D. Under the additional spectral gap, the two real parts of the actual smaller-obstacle field are independent by continuation and the fixed incident phases at infinity; their span contradicts min–max. The stronger assumptions of 0ba9435267191a4a are not weakened or imported.\n\nSection 8's local germ construction handles multiple roots and ramification. P2 then isolates the meridional common zeros, including both axes; relative closedness gives compact finiteness. The explicit detours, continuous section, and connected orbit fibers prove path connectedness of the full nonzero exterior. The far-region estimate proves unboundedness and hence (W). The weak-fragment conclusion and the stated spherical capacity corollary follow. The gradient condition in the final fragment consumer is redundant once complete component selection is given, but the full gradient identity is used to obtain that selection in Section 5.\n\nNo applicable P1, P3, P5, P6, or cited-statement chain violation was found. Historical receipts and provenance in the appendix do not substitute for this verification. Acceptance retains the explicit P1/P2 premises and does not assert an all-frequency exclusion of the smaller branch, a frequency-uniform radius, or general CB uniqueness.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

exec
/bin/bash -lc "sed -i 's/the two real parts of the actual smaller-obstacle field/the real and imaginary parts of the actual smaller-obstacle field/' /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T180042Z_1d24856ad698/verification.json" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T180042Z_1d24856ad698/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T180042Z_1d24856ad698/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..31a056dafd99226c4481c2b496a2f48d3f9e098e
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T180042Z_1d24856ad698/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Sequential verification found no critical errors or gaps. The proof establishes the capacity exclusion under (W), the independent uniqueness addition under λ₂(A₀)>k², and the spherical conclusions conditional on the explicitly stated analytic premises P1/P2.\n\nSections 1–2 correctly establish both Mosco conditions for the actual inner-zero subspaces of H¹(B_L), retaining the free outer trace. The outgoing form is coercive plus compact, reference invertibility follows from exterior uniqueness, and the unchanged load produces the actual coefficient-one incident-field responses. The required arXiv theorem search returned unrelated results; primary-source fallback confirmed the cited definitions and Lemma 2.5, including its applicability to nonnested closed subspaces and a fixed ambient antilinear load, in the [published paper](https://link.springer.com/article/10.1007/s00211-021-01182-y) and [arXiv version 1909.05547v2](https://arxiv.org/pdf/1909.05547v2). The separate eigenfunction compactness and min–max argument proves the stated second-eigenvalue lower stability with multiplicities retained.\n\nSections 3–5 correctly confine every matching competitor and the entire filled region using the uniform far-field bound and a farthest-point contradiction. Fact 4cd51a75ed22d09d was read: its hypotheses and Parts 1 and 6 support the nonzero variational restriction and the complete hidden-fluid accounting used here. The support-volume estimate, vanishing reference-material error, and analyticity give positive mass at the original amplitude. The binary masks and their full gradient identities pass to the limit without deleting contributions near the reference zero set. The quotient is constant on each complete nonzero component; (W) and compact support force every such constant to vanish, contradicting the positive exterior mass. No homogeneous equation across an interface is needed.\n\nSections 6–7 correctly use Parts 1–3 of the read fact e069ec44db95bf21. The current CB hypotheses match that fact, and its exhaustive alternatives include strict nesting in either order and the exposed transverse X case. The specified X sector lies in O_D. Consequently O_D being empty leaves only strict containment of a distinct competitor inside D. Under the additional spectral gap, the two real parts of the actual smaller-obstacle field are independent by continuation and the fixed incident phases at infinity; their span contradicts min–max. The stronger assumptions of 0ba9435267191a4a are not weakened or imported.\n\nSection 8's local germ construction handles multiple roots and ramification. P2 then isolates the meridional common zeros, including both axes; relative closedness gives compact finiteness. The explicit detours, continuous section, and connected orbit fibers prove path connectedness of the full nonzero exterior. The far-region estimate proves unboundedness and hence (W). The weak-fragment conclusion and the stated spherical capacity corollary follow. The gradient condition in the final fragment consumer is redundant once complete component selection is given, but the full gradient identity is used to obtain that selection in Section 5.\n\nNo applicable P1, P3, P5, P6, or cited-statement chain violation was found. Historical receipts and provenance in the appendix do not substitute for this verification. Acceptance retains the explicit P1/P2 premises and does not assert an all-frequency exclusion of the smaller branch, a frequency-uniform radius, or general CB uniqueness.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

codex
{
  "verification_report": {
    "summary": "Sequential verification found no critical errors or gaps. The proof establishes the capacity exclusion under (W), the independent uniqueness addition under λ₂(A₀)>k², and the spherical conclusions conditional on the explicitly stated analytic premises P1/P2.\n\nSections 1–2 correctly establish both Mosco conditions for the actual inner-zero subspaces of H¹(B_L), retaining the free outer trace. The outgoing form is coercive plus compact, reference invertibility follows from exterior uniqueness, and the unchanged load produces the actual coefficient-one incident-field responses. The required arXiv theorem search returned unrelated results; primary-source fallback confirmed the cited definitions and Lemma 2.5, including its applicability to nonnested closed subspaces and a fixed ambient antilinear load, in the [published paper](https://link.springer.com/article/10.1007/s00211-021-01182-y) and [arXiv version 1909.05547v2](https://arxiv.org/pdf/1909.05547v2). The separate eigenfunction compactness and min–max argument proves the stated second-eigenvalue lower stability with multiplicities retained.\n\nSections 3–5 correctly confine every matching competitor and the entire filled region using the uniform far-field bound and a farthest-point contradiction. Fact 4cd51a75ed22d09d was read: its hypotheses and Parts 1 and 6 support the nonzero variational restriction and the complete hidden-fluid accounting used here. The support-volume estimate, vanishing reference-material error, and analyticity give positive mass at the original amplitude. The binary masks and their full gradient identities pass to the limit without deleting contributions near the reference zero set. The quotient is constant on each complete nonzero component; (W) and compact support force every such constant to vanish, contradicting the positive exterior mass. No homogeneous equation across an interface is needed.\n\nSections 6–7 correctly use Parts 1–3 of the read fact e069ec44db95bf21. The current CB hypotheses match that fact, and its exhaustive alternatives include strict nesting in either order and the exposed transverse X case. The specified X sector lies in O_D. Consequently O_D being empty leaves only strict containment of a distinct competitor inside D. Under the additional spectral gap, the real and imaginary parts of the actual smaller-obstacle field are independent by continuation and the fixed incident phases at infinity; their span contradicts min–max. The stronger assumptions of 0ba9435267191a4a are not weakened or imported.\n\nSection 8's local germ construction handles multiple roots and ramification. P2 then isolates the meridional common zeros, including both axes; relative closedness gives compact finiteness. The explicit detours, continuous section, and connected orbit fibers prove path connectedness of the full nonzero exterior. The far-region estimate proves unboundedness and hence (W). The weak-fragment conclusion and the stated spherical capacity corollary follow. The gradient condition in the final fragment consumer is redundant once complete component selection is given, but the full gradient identity is used to obtain that selection in Section 5.\n\nNo applicable P1, P3, P5, P6, or cited-statement chain violation was found. Historical receipts and provenance in the appendix do not substitute for this verification. Acceptance retains the explicit P1/P2 premises and does not assert an all-frequency exclusion of the smaller branch, a frequency-uniform radius, or general CB uniqueness.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T180042Z_1d24856ad698/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T180042Z_1d24856ad698/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..31a056dafd99226c4481c2b496a2f48d3f9e098e
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T180042Z_1d24856ad698/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Sequential verification found no critical errors or gaps. The proof establishes the capacity exclusion under (W), the independent uniqueness addition under λ₂(A₀)>k², and the spherical conclusions conditional on the explicitly stated analytic premises P1/P2.\n\nSections 1–2 correctly establish both Mosco conditions for the actual inner-zero subspaces of H¹(B_L), retaining the free outer trace. The outgoing form is coercive plus compact, reference invertibility follows from exterior uniqueness, and the unchanged load produces the actual coefficient-one incident-field responses. The required arXiv theorem search returned unrelated results; primary-source fallback confirmed the cited definitions and Lemma 2.5, including its applicability to nonnested closed subspaces and a fixed ambient antilinear load, in the [published paper](https://link.springer.com/article/10.1007/s00211-021-01182-y) and [arXiv version 1909.05547v2](https://arxiv.org/pdf/1909.05547v2). The separate eigenfunction compactness and min–max argument proves the stated second-eigenvalue lower stability with multiplicities retained.\n\nSections 3–5 correctly confine every matching competitor and the entire filled region using the uniform far-field bound and a farthest-point contradiction. Fact 4cd51a75ed22d09d was read: its hypotheses and Parts 1 and 6 support the nonzero variational restriction and the complete hidden-fluid accounting used here. The support-volume estimate, vanishing reference-material error, and analyticity give positive mass at the original amplitude. The binary masks and their full gradient identities pass to the limit without deleting contributions near the reference zero set. The quotient is constant on each complete nonzero component; (W) and compact support force every such constant to vanish, contradicting the positive exterior mass. No homogeneous equation across an interface is needed.\n\nSections 6–7 correctly use Parts 1–3 of the read fact e069ec44db95bf21. The current CB hypotheses match that fact, and its exhaustive alternatives include strict nesting in either order and the exposed transverse X case. The specified X sector lies in O_D. Consequently O_D being empty leaves only strict containment of a distinct competitor inside D. Under the additional spectral gap, the two real parts of the actual smaller-obstacle field are independent by continuation and the fixed incident phases at infinity; their span contradicts min–max. The stronger assumptions of 0ba9435267191a4a are not weakened or imported.\n\nSection 8's local germ construction handles multiple roots and ramification. P2 then isolates the meridional common zeros, including both axes; relative closedness gives compact finiteness. The explicit detours, continuous section, and connected orbit fibers prove path connectedness of the full nonzero exterior. The far-region estimate proves unboundedness and hence (W). The weak-fragment conclusion and the stated spherical capacity corollary follow. The gradient condition in the final fragment consumer is redundant once complete component selection is given, but the full gradient identity is used to obtain that selection in Section 5.\n\nNo applicable P1, P3, P5, P6, or cited-statement chain violation was found. Historical receipts and provenance in the appendix do not substitute for this verification. Acceptance retains the explicit P1/P2 premises and does not assert an all-frequency exclusion of the smaller branch, a frequency-uniform radius, or general CB uniqueness.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

tokens used
162,100
{
  "verification_report": {
    "summary": "Sequential verification found no critical errors or gaps. The proof establishes the capacity exclusion under (W), the independent uniqueness addition under λ₂(A₀)>k², and the spherical conclusions conditional on the explicitly stated analytic premises P1/P2.\n\nSections 1–2 correctly establish both Mosco conditions for the actual inner-zero subspaces of H¹(B_L), retaining the free outer trace. The outgoing form is coercive plus compact, reference invertibility follows from exterior uniqueness, and the unchanged load produces the actual coefficient-one incident-field responses. The required arXiv theorem search returned unrelated results; primary-source fallback confirmed the cited definitions and Lemma 2.5, including its applicability to nonnested closed subspaces and a fixed ambient antilinear load, in the [published paper](https://link.springer.com/article/10.1007/s00211-021-01182-y) and [arXiv version 1909.05547v2](https://arxiv.org/pdf/1909.05547v2). The separate eigenfunction compactness and min–max argument proves the stated second-eigenvalue lower stability with multiplicities retained.\n\nSections 3–5 correctly confine every matching competitor and the entire filled region using the uniform far-field bound and a farthest-point contradiction. Fact 4cd51a75ed22d09d was read: its hypotheses and Parts 1 and 6 support the nonzero variational restriction and the complete hidden-fluid accounting used here. The support-volume estimate, vanishing reference-material error, and analyticity give positive mass at the original amplitude. The binary masks and their full gradient identities pass to the limit without deleting contributions near the reference zero set. The quotient is constant on each complete nonzero component; (W) and compact support force every such constant to vanish, contradicting the positive exterior mass. No homogeneous equation across an interface is needed.\n\nSections 6–7 correctly use Parts 1–3 of the read fact e069ec44db95bf21. The current CB hypotheses match that fact, and its exhaustive alternatives include strict nesting in either order and the exposed transverse X case. The specified X sector lies in O_D. Consequently O_D being empty leaves only strict containment of a distinct competitor inside D. Under the additional spectral gap, the real and imaginary parts of the actual smaller-obstacle field are independent by continuation and the fixed incident phases at infinity; their span contradicts min–max. The stronger assumptions of 0ba9435267191a4a are not weakened or imported.\n\nSection 8's local germ construction handles multiple roots and ramification. P2 then isolates the meridional common zeros, including both axes; relative closedness gives compact finiteness. The explicit detours, continuous section, and connected orbit fibers prove path connectedness of the full nonzero exterior. The far-region estimate proves unboundedness and hence (W). The weak-fragment conclusion and the stated spherical capacity corollary follow. The gradient condition in the final fragment consumer is redundant once complete component selection is given, but the full gradient identity is used to obtain that selection in Section 5.\n\nNo applicable P1, P3, P5, P6, or cited-statement chain violation was found. Historical receipts and provenance in the appendix do not substitute for this verification. Acceptance retains the explicit P1/P2 premises and does not assert an all-frequency exclusion of the smaller branch, a frequency-uniform radius, or general CB uniqueness.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}

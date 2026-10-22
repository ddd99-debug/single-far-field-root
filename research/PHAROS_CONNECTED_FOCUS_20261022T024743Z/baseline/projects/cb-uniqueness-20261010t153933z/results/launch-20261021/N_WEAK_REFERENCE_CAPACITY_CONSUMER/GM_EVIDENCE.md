# Integrated AUTHOR_UNVERIFIED weak-reference capacity consumer

Execution backend: PHAROS. Stage11a round16. No native gate in this round.

---

## Exact STATEMENT.md

# One-body capacity exclusion from a reference with no bounded nonzero component

Worker stage11a, continuation round16. Execution backend: PHAROS.
Status: **AUTHOR_UNVERIFIED — one complete integrated candidate.**
No native verification submission is authorized or made in this round.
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


---

## Exact PROOF.md

# Proof of the integrated weak-reference capacity consumer

Worker stage11a, continuation round16. Execution backend: PHAROS.
**AUTHOR_UNVERIFIED.** All new steps below belong to this one
complete candidate, not to unverified predecessor lemmas.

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
This completes the single AUTHOR_UNVERIFIED proof candidate.

---

## Exact RESULT.md

# Result of the weak-reference capacity assignment

Worker stage11a, continuation round16. Execution backend: PHAROS.
**AUTHOR_UNVERIFIED — complete integrated candidate.**
Native fact_submit calls: 0. New fact IDs: none.

The assigned implication has a complete affirmative author proof in
STATEMENT.md and PROOF.md. No carrying obstruction was identified
during this author's check; native verification remains outstanding.

For a fixed smooth nonempty reference with connected full exterior,
assume every connected component of its actual complex nonzero
exterior is unbounded. A positive qualitative one-body capacity
radius then excludes every distinct matching legal CB competitor
except \(\overline B\Subset D\). The known \(D\) alone is close
to the reference and lies in the fixed ambient ball; the competitor
has no initial size, shape, proximity or nesting constraint.

With the additional independent \(\lambda_2(A_0)>k^2\), the complete
second-spectrum/two-real-directions proof excludes that last branch
and gives a singleton full FF4 fiber.

The sphere corollary is concrete: under exactly the reviewed C139
P1/P2, every fixed \(k,a>0,c,d,R\) has such a positive capacity radius
about \(B_a(c)\). The complete b7 local-germ, singular-zero, axis,
path-lifting and weak-fragment proof is reproduced internally.
The strictly contained branch is not claimed closed at all frequencies;
there is no uniform radius across \(k,a\).
C139's historical exact-ball B_all remains intact and is not reproved.

The newly required details are explicit:
- Actual analyticity gives zero volume of the complex zero set.
- The material error \(O_{D_n}\cap A_0\subset A_0\setminus\overline{D_n}\)
  pays the positive-volume reference issue before asserting mass.
- The original, unnormalized restriction retains positive exterior mass.
- Mask and ENTIRE first-gradient convergence include the null zero set
  and all moving-field error energy.
- The quotient is local only where \(U_0\ne0\), constant on each complete
  nonzero component, and killed by that component's unboundedness.
- The whole filled domain, all hidden fluid, and the actual weak source
  are retained. In X, \(w_D\) is not \(u_D-u_B\).

Native dependencies are only 4cd51a75ed22d09d and e069ec44db95bf21,
at their stated interfaces. Accepted 0ba9435267191a4a is not used
with weakened hypotheses. Neither a15 nor b7 is an accepted predecessor;
their complete mathematics is integrated into the new candidate.

The original a15 bytes and GM803799a7ddf6fe32 are preserved, with exact
copies of the packet. Source copies, C139's actual original review
binding, and a literal diff/change note are supplied.
C043 owns the mass/mask/component mechanism, C029 the spectral criterion,
and CHHMB the abstract continuity framework; these are not new claims.

Route worth continuing: **yes**.
Recommended next step: main's complete reading and selection of one later
whole N gate. This result subsumes the intended weak-reference consumer
and its needed sphere bridge at author scope. No separate bridge gate,
automatic extra round, inner-competitor probe, or general CB conclusion
was initiated.


---

## Exact SOURCE_SCOPE.md

# Source scope, reading record, and exact logical status

Worker stage11a, continuation round16. Execution backend: PHAROS.
**AUTHOR_UNVERIFIED.** This is a scope record for one complete
STATEMENT/PROOF object. No native verification is claimed or called.

## Exact increment and its limits

The reference hypothesis is now (W): every component of the complex
nonzero exterior of the actual original unit-plane field is unbounded.
The reference remains smooth, nonempty, with connected full exterior,
and the known obstacle remains in a fixed ambient ball. The metric is
Newtonian capacity of the CLOSED symmetric difference.

The first conclusion excludes every different matching legal CB
competitor except the strict smaller branch
\(\overline B\Subset D\). The second conclusion closes that branch
only with the independent extra condition \(\lambda_2(A_0)>k^2\).
The third is an actual fixed-sphere capacity corollary under the
precise reviewed P1/P2, at every fixed \(k,a,c,d,R\). It does not
close the remaining smaller branch for all frequencies.

The new applicability is explicitly checked in PROOF §5:
analytic zero volume supports the sublevel mass and binary-mask
steps, and its null contribution is accounted for in the entire
gradient limit. The quotient is only in
\(H^1_{\rm loc}(\{U_0\ne0\})\); constants are componentwise.
The no-bounded-component premise, not zero volume, forces each
constant to vanish. The positive-volume material error, actual
amplitude, complete hidden fluid, and exterior nonzero mass remain.
PROOF §8 contains the needed full sphere bridge as internal proof.

This is a conditional local-reference result, not general CB/SC.
No quantitative radius, rate, uniformity across \(k,a\), or
moving-field nonvanishing is asserted. Small capacity of the closed
symmetric difference is not claimed to be weaker than every small
\(C^4\) shape deformation; a thin layer over a fixed wall patch may
retain positive capacity.

## Native fact predecessors

1. **4cd51a75ed22d09d**, Complete original-plane modulation and
source-cost theorem. Only Part 1's full nonzero
\(U_D|_{O_D}\in H^1_0(O_D)\) and its variational Helmholtz equation
carry the proof; Part 6 supplies the field-decomposition audit.
Here \(O_D=G_D\setminus\overline E\), with every hidden region retained.
Its own-wall/exposed-wall entrance needs neither a smooth filled
boundary nor a finite component count. Standard \(H^1_0\) zero
extension and the full variational energy are written internally.
No uniform distance-cutoff constant is needed.

2. **e069ec44db95bf21**, Complete exposed-contact and N/X entrance
for the original CB pair, Parts 1–3. The complete statement was read:
same incident field and FF4 give equality on \(E\); the actual legal
CB pair is either equal, strictly nested in one order, or X. In X
both specified exclusive-fluid sectors exist, so the known-side
\(O_D\) is nonempty. Exposed contacts are handled by this accepted
classification, without a new hidden-contact assertion.

The native statements were retrieved with fact_get. The complete
e069 and 0ba statements and the carrying 4cd Parts 1/6 were read
directly; the full 4cd statement was also present in the retrieved
verification record. No full native proof rereading is claimed.

**0ba9435267191a4a is not a logical predecessor of the weaker theorem.**
Its complete statement still requires \(U_0\ne0\) at every point
of \(G_0\) AND \(\lambda_2(A_0)>k^2\), and excludes the two strict-N
orders. Its scope is recorded for comparison in PROOF §7, never
silently weakened. The spectral addition here uses the entire
internal stability/two-real-directions proof, not a stronger
unstated sublemma extracted from 0ba's conclusion.

No author finding, independent advice, or current sibling result is
used as an accepted predecessor.

## Complete reuse of the author packets

The entire a15 STATEMENT, PROOF, RESULT, SOURCE_SCOPE and natural report
were read. GM 803799a7ddf6fe32 identifies its complete author packet;
its existing publication and original files are unchanged.

Original project-public directory:
results/launch-20261021/N_ONE_BODY_CAPACITY_FULL_FIBER/

Eight exact files are copied into sources/a15/: STATEMENT.md,
PROOF.md, RESULT.md, SOURCE_SCOPE.md, EXTERNAL_REFS.json,
GM_EVIDENCE.md, SHA256SUMS, PUBLICATION.json. The original proof hash is
acc8584c2e0f5dc8559275bcbfee0a0f631428f19130021cd7dd4f43eb0a31c2.
The source statement hash is
d51a8c645153dae6de4121a1c35c6ec44a507dab92405c40ac636e05594d2f77.
Reproducing its argument as internal text supplies no acceptance
by inheritance. CHANGE_NOTE.md and the literal EXACT_DIFF.patch
identify the actual changes, including removal of the strong-reference
strict-N invocation.

The complete stage11b7 STATEMENT/PROOF/RESULT/SOURCE_SCOPE were read at:
results/launch-20261021/N_SPHERE_WEAK_NODAL_BRIDGE/
GM 5e542a632cd00031 remains AUTHOR_UNVERIFIED.
The four unchanged files are copied into sources/b7/.
Original hashes:
- STATEMENT: 1a2df3782912cb48e9de711584dca6945cca175311ca9b8414ed6fd74c5c2994.
- PROOF: 8646d7a33c96827b5feb2e3316b0df41a77dbe8c85d6c68f9f9629787d7f8e1c.
- RESULT: 8e01f7115751de1cf7622cfdb1f88a9097d8d2cf3e0662a86add903353aabb11.
- SOURCE_SCOPE: 3a70f64454993f75e2309c39d61c6c38314c1d32ab19e0ae81ebe94434eca584.

PROOF §8 reproduces b7 §§1–5 in full, with local section/equation
references, \(\mathcal O_0,A_0\), and the far radius renamed to
\(R_{\rm far}\) so the fixed ambient \(R\) is not rebound.
Its former §6 future-interface discussion is replaced by the
actual completed application in current §8.6.
This is internal mathematics, not a citation of b7 as a theorem.

Both complete independent cards were read:
control/launch-20261021/N_FULL_FIBER_INDEPENDENT_REVIEW.md and
control/launch-20261021/N_SPHERE_WEAK_NODAL_INDEPENDENT_REVIEW.md.
Their no-gap opinions are advice, not verifier outcomes and not
new logical premises.

## Exact C139 P1/P2 source and actual original binding

The only sphere research inputs are the full P1/P2 in STATEMENT.
They are explicit hypotheses, with the original historical confidence
and accurate review scope preserved. The exact immutable identity is:

    Mirror: materials/rethlas-history-20261021/repository.git
    Commit: 7cc51ec9ce79bf19e49b0514fa8bfce5756096df
    Prefix:
    research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_139/activations/20261015T091130Z/publication/archives/receipt_final_001/files/math/

Append each filename below for its full commit:path.
This round used the saved original source copies in the b7 packet;
the exact known files are now also copied to sources/C139/.
No new source construction, historical replay, or repository-wide
search was made.

| Original file | Actual reading and use |
|---|---|
| STATEMENT.md | Full 1–16. C139 B_all already has every positive frequency/radius and arbitrary legal competitor position, with no center condition. This historical exact-ball theorem is not reproved or used as a weak-boundary theorem. |
| PROOF.md | Full 1–166, including original P1/P2 at 26–36, their carrying reconstruction at 40–166, and the local branch mechanism at 88–94. Lines 167 onward were not read or rebuilt in this round. |
| DEPENDENCIES.md | Full 1–69. D1/D2, their definitions and local-source identities, foundational scope, and original review boundary. |
| ACCEPTANCE.json | Full original acceptance and packet/run identity. |
| review_001/ACTUAL_RESPONSE.json | Full actual response, including the explicit audit that P2 applies to every positive starting radius, with no \(b<A\) or \(c\in D\) assumption. |
| review_001/FINAL_PACKET_BINDING.json | Full S/P/D unchanged binding. |
| review_001/REQUEST_BINDING.json and RESPONSE_BINDING.json | Both full; precise requested S/P/D and supplied predecessor list, actual return identity and scope. |
| review_001/NATIVE_REQUEST_BINDING.json and NATIVE_RETURN_BINDING.json | Both full; native run, Windows newline translation, logical byte difference, and API/native semantic correspondence. |
| review_001/DEPENDENCY_PROVISION.json and SOURCE_NEWLINE_BINDING.json | Both full; record that complete C138/C059 originals were delivered to the original verifier, and original source bytes versus prompt newline translation. |
| review_001/REQUEST.json | Not read or duplicated here; its bound identity is retained in the original binding records. No reading credit is claimed for the combined predecessors. |

The original actual run is 20261015T093527Z_1fc153a9c375.
Its actual return time is 2026-10-15T09:47:29.791943+00:00,
verdict correct, critical_errors=[], gaps=[].
Source hashes are:
- C139 STATEMENT.md: 1fc153a9c375fe3317209f7dd1191473e22c0af2ae1e158d71f5cfff36f50ae8.
- C139 PROOF.md: 638f8279486437a2c7a1700050591003079710d432254bb38424e93f65b8405a.
- C139 DEPENDENCIES.md: c902dde7cd7a928c104712fe361aaac48461176f45c1541b4ee58fffb88b89e0.
- ACTUAL_RESPONSE.json: 0617d068490f2713a499d5672b48ecdabeee434ca84dac445d2b64f22e50ea0f.
- Original bound request (not reread): 6b5f2862e1251b812c08f7f05af36b712b6bfd13c251de731d57daee9c1b8651.

The original request prompt matches after its recorded Windows
newline translation, not as exact logical bytes. The record itself
distinguishes client launch metadata from unavailable backend
attestation; this packet makes no stronger identity claim.
The source's frozen candidate/pending wording precedes the actual
bound correct return and does not reverse it.
That return covers B_all and its carrying proof, not b7 or the
present capacity theorem.

P1 identifies the complete actual coefficient-one sphere response,
all angular modes, real continuation, and holomorphic functions.
P2 forbids any nonconstant common germ beginning at any positive
real \(b\ne A\). The internal finite-root/monodromy proof allows
ramified germs and critical zeros, so P2's precise hypotheses match.
At \(\mu=\pm1\) the holomorphic functions still have full complex
neighborhoods. Explicit real paths and their three-dimensional
lifts establish nonseparation; no general dimension-theory theorem
or assumed smooth nodal boundary is imported.
The conjugate function is a mathematical equation of the same
actual field, not additional measured illumination.

C139 is a local historical manuscript, not an arXiv paper; no
paper_id/arXiv id is invented. Its own C138/C059 identities remain
exactly as recorded in the read DEPENDENCIES and review provision.
Those older full proofs were not independently reread in this round.

## Published external input: CHHMB2021, unchanged scope

S. N. Chandler-Wilde, D. P. Hewett, A. Moiola, J. Besson,
Boundary element methods for acoustic scattering by fractal screens,
Numerische Mathematik 147 (2021), 785–837.
Paper ID DOI:10.1007/s00211-021-01182-y; arXiv 1909.05547v2;
Lemma 2.5 with Definition 2.2, printed pp.793–794.

The exact applicable statement is given in PROOF §1.2:
Mosco-convergent closed subspaces of one fixed complex Hilbert space,
a fixed compactly perturbed coercive form invertible on the limit,
and a fixed ambient antilinear load imply eventual uniform restricted
invertibility and strong solution convergence. Both Mosco conditions,
the free outer trace, full outgoing form, and original unit-plane
load are all checked. The proof of the compactness step is also
included internally. Screen-specific scattering hypotheses are not used.

This round reread the saved primary published text
literature/papers/ChandlerWilde_Hewett_Moiola_Besson_2021.txt,
lines 252–489, in full, including dual conventions, definitions,
lemma and proof. The prior a15 Matlas query and official fallback
source identification are retained as prior provenance; no fresh
online search or correction audit is claimed.
EXTERNAL_REFS.json supplies the same precise research citation and
updates the reading boundary. The source is fully supplied and read.

Standard Sobolev, Rellich, smooth-boundary trace/density, harmonic
analyticity, implicit-function, unique-continuation and min–max
arguments have their necessary hypotheses exposed inside the proof.
No withdrawn domain-convergence assertion is used.

## Historical mechanism attribution and current reading boundary

| Source | Mechanism retained | Current read boundary |
|---|---|---|
| C043 phase031 foundation F and phase032 carrying F | Complete outgoing form, fixed original load, far-tail confinement and support-volume lower bound | Complete current C043 interface card and complete a15 proof; no historical full proof/review reread. |
| C043 phase032, commit 5afeef3da02a27edf671e3b35f90083fd504ec03, continuation_043/phase032/native_phase_032/S.md:28 and P.md:110–128,151–157 under the common historical root research/SPRINT-10D-20260905/A01/independent_relay_001/ | Actual mass, binary mask, full gradient, componentwise quotient and no-bounded-component consumer | C043_POSITIVE_CAPACITY_LIMIT_INTERFACE.md completely read in segments, retaining its auditor's original proof/review coverage. |
| C029 native_phase_015 S5/P5, especially P5:64–91 | Independent reference criterion and two real directions | Accurate a15 ledger and fully reproduced internal argument; no reference construction or certificate replay. |
| C084-R3 | Complete filled geometry and hidden-fluid preservation | Complete CAPACITY_FILLED_DOMAIN_INTERFACE.md; direct native single-side entrance is 4cd, not a claim extracted from a difference-field theorem. |
| C139 P1/P2 and stage11b7 | Full analytic sphere input and the needed internal nonzero-exterior bridge | Source/review and full b7 reading detailed above. |

The complete N_CAPACITY_PROGRESS_ASSESSMENT.md was also read.
It preserves the distinction between this applicability step and
the general independent-reference/source-budget obstacle.
The exact current PROBLEM and expert_guidance/GUIDANCE were read.
Initial long combined outputs that were truncated were repaired by
targeted reads of the missing segments.

## Source, domain, and status audit

The full identity in X remains \(u_D-u_B=w_D-w_B\).
No estimate of the unknown \(u_B\), hidden equality, or convergence
of both original physical wall sources is inferred.
Equation (18) keeps the actual one-sided interface distribution.
Volume zero of \(Z_0\) is used only in Lebesgue/Sobolev limits,
never as a capacity-removability assertion or a global homogeneous PDE.

All new arguments remain internal to this AUTHOR_UNVERIFIED object.
One integrated GM proof_attempt and the required native round report
are the handoff. No fact_submit, helper, Goal, mathematical computation,
certificate, new geometry, physical construction, private memory
access, root control edit, model/account change, or outward publication
was performed. Main retains the decision on one later complete N gate.


---

## Exact CHANGE_NOTE.md

# Literal change note from the preserved a15 packet

Worker stage11a, round16. Status AUTHOR_UNVERIFIED.
Baseline: GM 803799a7ddf6fe32 and
results/launch-20261021/N_ONE_BODY_CAPACITY_FULL_FIBER/.
The original packet is unchanged. Exact copies of all eight published
files are in sources/a15/. EXACT_DIFF.patch is the literal unified diff
of old versus new STATEMENT.md and PROOF.md; it is not a mathematical
verification.

1. STATEMENT replaces everywhere nonvanishing of \(U_0\) by (W):
every connected component of \(\{U_0\ne0\}\subset G_0\) is unbounded.
The second eigenvalue condition is separated into an optional addition.
The first conclusion leaves precisely \(\overline B\Subset D\);
the second gives the singleton fiber when the gap is supplied.

2. PROOF §1, the response/capacity spaces and full outgoing load, and
§§3–4, all-competitor confinement and full one-sided restriction, are
reproduced unchanged. §2's original complete spectral proof is unchanged
except for an explicit sentence restricting it to the extra gap.

3. §5.1 replaces pointwise reference nonvanishing by a fully written
real-analytic zero-volume argument. The original support-volume,
material-error and unnormalized mass inequalities remain.
This zero-volume argument is not a topology or source-removability claim.

4. §5.2 identifies the binary mask on \(Q\setminus Z_0\), assigns a
representative on \(Z_0\), and explicitly accounts for the ENTIRE
gradient in \(L^2\). Material-side field/gradient zero and positive
exterior mass are made explicit. Neither a gradient defect nor a
distributional source is removed.

5. §5.3 defines \(w/U_0\) only on the nonzero exterior, proves
componentwise constants and complete component selection, and uses
each component's unboundedness plus compact support. It never
propagates a reciprocal through a zero. Countability of open
components closes the a.e. conclusion.

6. §§6–7 remove the invocation and threshold of accepted
0ba9435267191a4a under the now weaker assumption. Its stronger
statement remains accurately attributed for comparison.
The full independent smaller-competitor proof is retained and
explicitly conditional on the second-spectrum gap. Both conclusions
have their own quantified positive radius.

7. STATEMENT appends the exact complete C139 P1/P2 premises and a
fixed-sphere capacity corollary. PROOF §8 incorporates b7 §§1–5
in full as internal mathematics. Section/equation references are
renumbered; \(O_0\) becomes \(\mathcal O_0\), the reference ball is
\(A_0\), and the local far radius becomes \(R_{\rm far}\) to avoid
rebinding the fixed ambient \(R\). The previous b7 §6 prospective
interface discussion is replaced by the completed actual application
in §8.6. The original four b7 files remain exact in sources/b7/.

8. RESULT and SOURCE_SCOPE are rewritten around this completed
integrated object, its two native dependencies, exact source/read
boundaries, and actual C139 review binding. EXTERNAL_REFS preserves
the CHHMB identity and distinguishes this round's primary-text reading
from a15's earlier search. No historical statement, proof, review,
GM entry or fact is edited.

The change does not claim all-frequency control of the smaller branch,
a uniform spherical radius, moving-field nonvanishing, general CB,
or a new reference geometry/certificate.


---

## Exact EXTERNAL_REFS.json

[
  {
    "key": "CHHMB2021",
    "authors": [
      "Simon N. Chandler-Wilde",
      "David P. Hewett",
      "Andrea Moiola",
      "Jeanne Besson"
    ],
    "title": "Boundary element methods for acoustic scattering by fractal screens",
    "arxiv": "1909.05547v2",
    "year": 2021,
    "cited_for": "Lemma 2.5 and Definition 2.2: compact-coercive stability and fixed-load strong convergence on Mosco-convergent closed Hilbert subspaces; PROOF §1 checks both capacity-to-space conditions, full outgoing form and exact coefficient-one plane-wave load, and reproduces the compactness argument.",
    "paper_id": "DOI:10.1007/s00211-021-01182-y",
    "theorem_id": "Lemma 2.5",
    "doi": "10.1007/s00211-021-01182-y",
    "published_version": "Numerische Mathematik 147 (2021), 785–837; lemma/proof pp.793–794",
    "primary_url": "https://link.springer.com/article/10.1007/s00211-021-01182-y",
    "arxiv_url": "https://arxiv.org/abs/1909.05547v2",
    "grounding": "Prior a15 exact Matlas search returned nonmatching results and used official publisher/arXiv fallback; preserved in sources/a15/EXTERNAL_REFS.json. Round16 reread saved primary published text lines252–489 in full, definitions and complete Lemma 2.5/proof; no fresh online search or version/erratum audit.",
    "not_submitted": true
  }
]



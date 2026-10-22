# Exact complete stage11n round18 whole-gate candidate

Original mathematical author stage11a round16; internal author sources stage11a15 and stage11b7. Original GM53471789832f313b remains unchanged. Native verification is pending.

## Exact submitted statement

# One-body capacity exclusion from a reference with no bounded nonzero component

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


## Exact submitted proof and source appendix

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


## Gate self-audit (not a correctness premise)

# Stage11n round18 whole-gate self-audit

Execution backend: PHAROS. Original mathematical author: stage11a round16,
integrating the preserved stage11a15 capacity proof and stage11b7 sphere bridge.
This is preparation for the one authorized native submission. It is not an
acceptance claim. No mathematical change to the complete candidate was made.

The current TASK, fixed PROBLEM and current expert guidance were read. The task
is a single bounded whole-object gate; no other theorem, actor, Goal, physical
construction or mathematical computation was started. The previous X fact
ab6f20c968358530 is complete and is not resubmitted.

## Exact object and source preservation

The complete current STATEMENT (209 lines), PROOF (1141 lines), RESULT,
SOURCE_SCOPE, CHANGE_NOTE, EXTERNAL_REFS and literal EXACT_DIFF were read.
The natural author report 20261021T174424Z was read in full. All 34 files in
the public author directory were copied byte for byte to original_author/;
the original eight a15 and four b7 files and twelve C139 source/review files
remain intact. The full author GM 53471789832f313b was retrieved and its
evidence compared exactly to the author's GM_EVIDENCE.md. It remains the
author's unverified original record. No original file or finding was edited.

Original S SHA256: 55542e3f24bad57b96b92d2f2f8b97c4b8ace01efb41d23e380997010f4b537a.
Original P SHA256: d35d22198ea716179de5ce330cc51d435d9a277034c645e17bc9f851919e3ff9.

AUTHOR_TO_GATE_METADATA_DIFF.patch contains the entire body difference:
author/status headers and the terminal status sentence only. The current
PROOF.md is that unchanged mathematical body plus SOURCE_APPENDIX.md.
The statement's mathematical text is unchanged. The appendix supplies the
complete original C139 S/P/dependencies, original actual response, acceptance
and all eight saved binding/provision records. Historical operational text
inside the quoted original manuscript is inactive source material.

## Native and external dependency audit

The full current statements of 4cd51a75ed22d09d and e069ec44db95bf21 were
retrieved and read. These are the only logical native predecessors. The first
provides the actual nonzero full H1_0(O_D) restriction and weak equation in
Part 1, and the hidden-fluid decomposition used only as an audit in Part 6.
The second supplies equality on E, original strict N/X exhaustion, and the
specified known-side exposed sector. Neither requires the candidate to
assume regular filled boundaries, finite hidden components, or equality of
the actual fields on hidden common fluid. Their full upstream proofs were
not reread in this round; native accepted statements are used at exact scope.

0ba9435267191a4a and 5b96de983e82c56b are not logical predecessors. In
particular the nowhere-zero assumption of 0ba is not dropped in an invocation.
The smaller-competitor proof is complete internal mathematics with its own
explicit second-eigenvalue premise.

The saved CHHMB2021 published primary text lines252–489 was read, including
dual conventions, compact coercivity, Definition 2.2 and the entire Lemma 2.5
and proof. Both Mosco conditions, free outer spherical trace, full exact DtN
form, limit invertibility and the unchanged coefficient-one plane-wave load
are checked in the candidate. The proof also writes out the compactness
argument. The prior a15 Matlas miss and official publisher/arXiv fallback are
preserved; no fresh online search or version/erratum audit is claimed.

The exact C139 S, all 359 lines of P, dependencies, acceptance and all saved
actual review/binding files were read. Only P1/P2, with carrying reconstruction
at P40–166, enter the spherical application, as explicit premises. P2 covers
every positive starting radius and nonconstant ramified germs, with no
b<A, center-location, smooth-wall or regular-zero premise. P1 supplies the
actual full sphere response and original translation phase. C139's actual
run 20261015T093527Z_1fc153a9c375 returned correct/0/0 for its original B_all
and supplied carrying texts; it did not review a16 or b7. The original
Windows-newline/native-prompt distinction and unknown backend attestation
are preserved. The full original C138/C059 proofs were not independently
reread or replayed. C139 has no invented arXiv or native fact identifier.

The original b7 S/P/RESULT/SOURCE_SCOPE were read, including local branch
construction, both axes, detours and the continuous physical section.
Current references S7–S15 and Sections8.1/8.3/8.4 are consistent with that
proof; the far radius R_far does not rebind the fixed ambient R. The full
C043_POSITIVE_CAPACITY_LIMIT_INTERFACE source card was read and its prior
reading boundary retained. No new original-library rereading is claimed
for C043/C029/C084. The current proof contains their needed mathematics
internally, with appropriate attribution.

## Carrying checks on the complete candidate

1. Closed symmetric-difference capacity gives localized small H1 cutoffs
and volume convergence. Smoothness is used only for each actual volume
obstacle and the fixed reference's trace/density. The spaces are closed
inner-zero subspaces of H1(B_L), with free outer trace. No nested-space
Galerkin equality is used. The response estimate is uniform in the small
capacity neighborhood by sequential contradiction and uses the original p.

2. The uniform outgoing tail of the known field is obtained first. Only
then the arbitrary competitor's farthest wall point and outward ray confine
it. Equality is used on E alone. The resulting fixed ball contains the entire
filled set and hidden fluid, before the compactness limit is taken.

3. The complete one-sided restriction has its original amplitude, exact
full gradient and zero variational energy. Sobolev yields a support-volume
lower bound without normalizing a physical field. The actual inclusion
O_n intersect A0 subset A0 minus closure(D_n) controls reference-material
volume, so the mass lower bound survives in G0 rather than inside material.

4. Actual analytic nontriviality gives zero volume of the complex zero set
through a countable regular-derivative graph cover. This is used only for
mass/mask and Lebesgue gradient limits. The fixed reference gradient over
that null set contributes zero; all moving-gradient error is bounded by
the full strong H1 error. No positive-capacity source set is removed and
no global homogeneous equation for the compact limit is asserted.

5. The binary mask is identified only where U0 is nonzero. Material-side
field and gradient vanish separately. The complete gradient converges,
and the limit has positive exterior mass and one fixed compact support.
The quotient w/U0 is H1 locally only on the nonzero exterior. Poincare and
ball chains make it constant on each complete component; countability
combines the a.e. identities. W supplies an open ball outside the support
in every component, forcing every constant to vanish. Zero volume alone
is never substituted for W.

6. In X, the specified sector is inside G_D and the interior of B, hence
outside closure(E). It makes the known-side O_D nonempty. No unknown-B
convergence, source truncation or hidden equality is used. The exact identity
is u_D-u_B=w_D-w_B. The one-sided weak interface source remains explicit.

7. Strict smaller B is excluded only with the additional second-spectrum
gap. Two orthonormal real eigenfunctions give lower stability by fixed-ball
Rellich and min-max. In the actual shell the real and imaginary parts of U_B
are independent: a real relation would extend to connected G_B and contradict
the original plane's values 1 and i along two far sequences. Complete cross
energies yield a two-dimensional Rayleigh span. No estimate of U_B is needed.

8. The sphere bridge constructs a nonconstant local common germ even at
multiple/critical zeros using the finite root polynomial, squarefree
meromorphic factorization, finite monodromy and bounded removal. P2 then
makes real exterior zeros isolated in the meridional strip, including both
axes. Compact finiteness supports explicit finite path detours; the
continuous section and orbit paths lift these to the full nonzero exterior.
This proves W internally under precisely P1/P2. All weak-fragment hypotheses
used by its application have already been obtained in Sections1–5.

## Required independent integration reading

The completed sub58 report
control/launch-20261021/N_WEAK_CONSUMER_INDEPENDENT_REVIEW.md was read in full
before any submission. It binds exactly the author's S/P hashes above and
reports no carrying gap found in its stated scope. It explicitly reuses the
completed a15 independent reading and sub60's completed b7 reading, checks
the unchanged blocks and every integration change, and identifies no
incomplete essential reading. This is the authorized reuse of earlier
complete review, not a claim that sub58 freshly reread every unchanged line.
The report is advice only and is neither a predecessor nor a native verdict.

The audit found no carrying error requiring a changed theorem. The single
whole-object native submission may proceed. A rejection is to be preserved
and reported; no automatic second call, fragment or weaker substitute is
authorized. The fixed-data nature of every radius, the still-open high-frequency
smaller-competitor branch, absence of general reference coverage, and open
general N/X/CB/SC conclusions remain explicit.

## Structured external references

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
    "grounding": "Prior a15 exact Matlas search returned nonmatching results and used official publisher/arXiv fallback; preserved in sources/a15/EXTERNAL_REFS.json. Round16 reread saved primary published text lines252–489 in full, definitions and complete Lemma 2.5/proof; no fresh online search or version/erratum audit. Stage11n round18 reread the saved primary published text lines252–489, including complete definitions and Lemma 2.5 proof; prior exact search/fallback provenance reused, with no new online/version audit."
  },
  {
    "key": "C139_P1_P2",
    "authors": [],
    "title": "C139 — B_all: full physical closure and explicit predecessor interface",
    "year": 2026,
    "source_type": "local historical manuscript; not an arXiv paper or native fact",
    "cited_for": "Exact explicit analytic premises P1/P2: full actual coefficient-one sphere response and positive-radius common-germ law for every b>0, including ramified nonconstant germs. Entire needed zero-topology and weak-fragment bridge is internal in Section 8.",
    "commit": "7cc51ec9ce79bf19e49b0514fa8bfce5756096df",
    "source_prefix": "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_139/activations/20261015T091130Z/publication/archives/receipt_final_001/files/math/",
    "theorem_id": "PROOF.md P1/P2, lines26–36; carrying reconstruction lines40–166",
    "proof_sha256": "638f8279486437a2c7a1700050591003079710d432254bb38424e93f65b8405a",
    "original_run_id": "20261015T093527Z_1fc153a9c375",
    "original_response_sha256": "0617d068490f2713a499d5672b48ecdabeee434ca84dac445d2b64f22e50ea0f",
    "review_scope": "Original correct/0/0 review of B_all and its supplied carrying texts. Does not review this new capacity consumer. P1/P2 remain explicit theorem premises.",
    "source_delivery": "Full original S/P/dependencies and actual saved review bindings in the proof appendix; byte-preserved local copies under original_author/sources/C139/."
  }
]

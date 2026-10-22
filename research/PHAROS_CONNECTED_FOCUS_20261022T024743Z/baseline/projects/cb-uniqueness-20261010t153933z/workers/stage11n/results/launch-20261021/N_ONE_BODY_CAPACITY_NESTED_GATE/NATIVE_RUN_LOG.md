started_at_utc: 2026-10-21T17:02:51.447543+00:00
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
session id: 01a15f6a-6e00-7941-9275-f84c0dffef3f
--------
user
Run_id: 20261021T170251Z_c53eac78d798. Statement: # One reference obstacle versus all strictly nested competitors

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
. Proof:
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


Use AGENTS.md to verify the above proof for the statement. Write the verification JSON to this exact path: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T170251Z_c53eac78d798/verification.json.
codex
I’ll use the three required verification skills to check the proof in order, verify the cited lemma, and write the verdict to the requested JSON file.

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/check-referenced-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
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

exec
/bin/bash -lc 'cat AGENTS.md ../expert_guidance/GUIDANCE.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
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
# CURRENT — 2026-10-21 已授权的3维连续攻坚

用户本次已明确要求配置并启动；原话逐字登记在INSTRUCTIONS.md及materials/launch-20261021/USER_AUTHORIZATION.md。本项目的数学目标为固定PROBLEM.md。

**当前明确数学优先级（2026-10-21 15:49 UTC）：N严格嵌套优先，重点吃透并推广C043/C137的独立预算机制；X暴露交线保留实际并行承担者。** 用户原话及完整转达已逐字追加INSTRUCTIONS；材料为materials/n-priority-c043-c137-20261021/USER_REQUEST.txt与HANDOFF.txt。此新命令替代此前15:41只作状态比较、不改变分工的结论；一般三维CB目标、6研究/总8模型/单在途审核、原模型账户及human-closed均不变。保护现有在途有价值工作，在自然边界逐个调整。完整有原审历史继续高可信，不以“重点吃透”为由整轮重证。

C043现已由sub55全文读phase031最终S/P180行及实际原审；main全文读机制卡C043_PLANE_DISTANCE_SOURCE_BUDGET。其容量无关实际平面距离下界与小容量统一resolvent上预算、任意竞争者约束/换锚分别复用。C137原S及P137–370/Lemma3–6已读；16:08 sub56补齐P1–136基础及真实packet002原审/修订绑定，见C137_SOURCE_BUDGET_FOUNDATIONS.md；main仅全文读卡，不冒称原件个人阅读；16:33 sub55补齐Lemma7 P371–457、D全文及真实原审，P458–647仍未读。不重复已有全核两误差等式或将待证距离定义为预算。新增任务必须写清已解、新缺口、独立输入、CB/原p用途、兄弟边界及R019反检验。实际执行回执见N_PRIORITY_C043_C137_ACK_20261021.md，完成回执后持续研究。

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

mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
web search: 
web search: "Boundary element methods for acoustic scattering by fractal screens" "Lemma 2.5" ...
web search: 
web search: If closed subspaces W_n of a fixed complex Hilbert space H Mosco-converge to a closed subspace W, and a fixed bounded sesquilinear form is a coercive form plus a compact form and is invertible on W, then its restrictions to W_n are eventually uniformly invertible. For each fixed continuous ambient antilinear load, the variational solutions in W_n converge strongly in H to the solution in W.
web search: 
web search: '2.1 Abstract'
codex
The capacity cutoff argument establishes both Mosco conditions. I also located the cited Lemma 2.5; its statement matches the convergence result used here. I’m checking the outgoing form and fixed load before moving to the two nesting arguments.

web search: 
web search: 
codex
The fixed load and outgoing form satisfy the lemma’s hypotheses, and the eigenvalue gap persists by the stated compactness argument. The confinement step also checks out: it derives a uniform radius for larger competitors from the response bound. I’m now checking the shell limit and the smaller-competitor argument.

codex
Both nesting arguments check out. In the larger case, the shell restriction keeps positive mass, while the gradient limit and reference nonvanishing force its limit to be zero. In the smaller case, the real and imaginary parts give two independent Dirichlet test functions, contradicting the second-eigenvalue gap. I’m completing the source and prohibition audit before writing the report.

apply patch
patch: completed
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T170251Z_c53eac78d798/verification.json
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T170251Z_c53eac78d798/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T170251Z_c53eac78d798/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..71dce2b2b1a615690ee26b9339ed36926bd42f76
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T170251Z_c53eac78d798/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof is correct. The statement is self-contained, and all six sections pass sequential verification. Section 1 establishes both Mosco conditions for the actual inner-zero subspaces of H^1(B_L), verifies the coercive-plus-compact outgoing form and its reference invertibility, and identifies the unchanged incident-field load. The arXiv theorem search was performed first; subsequent inspection confirmed the cited Lemma 2.5 and its contextual definitions in both [arXiv 1909.05547v2](https://arxiv.org/pdf/1909.05547v2) and the [published paper](https://link.springer.com/article/10.1007/s00211-021-01182-y). The lemma applies to these arbitrary closed Hilbert subspaces without importing screen geometry. Section 2 correctly proves persistence of the second-eigenvalue gap by compactness and the real min-max principle. Section 3 obtains a uniform scattering tail and confines every larger matched competitor using its farthest boundary point, without assuming an initial competitor bound. Section 4 uses the complete shells: their nonzero actual restrictions have a fixed volume lower bound and retain positive mass, while the full gradient identity and reference nonvanishing force every compact limit to vanish. Zero extension across the outer observation sphere is justified by H^1_0 membership. Section 5 correctly proves independence of the real and imaginary shell fields using the two incident phases at infinity, contradicting the second-eigenvalue gap for smaller competitors. Section 6 combines positive thresholds depending only on the fixed data. Both reference assumptions are used as stated. The additional CB material and boundary connectedness restrictions are harmlessly redundant in this argument. Historical attributions supply no unproved mathematical premises. No hard-prohibition violation, incorrect reference application, or reasoning gap was found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T170251Z_c53eac78d798/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T170251Z_c53eac78d798/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..71dce2b2b1a615690ee26b9339ed36926bd42f76
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T170251Z_c53eac78d798/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof is correct. The statement is self-contained, and all six sections pass sequential verification. Section 1 establishes both Mosco conditions for the actual inner-zero subspaces of H^1(B_L), verifies the coercive-plus-compact outgoing form and its reference invertibility, and identifies the unchanged incident-field load. The arXiv theorem search was performed first; subsequent inspection confirmed the cited Lemma 2.5 and its contextual definitions in both [arXiv 1909.05547v2](https://arxiv.org/pdf/1909.05547v2) and the [published paper](https://link.springer.com/article/10.1007/s00211-021-01182-y). The lemma applies to these arbitrary closed Hilbert subspaces without importing screen geometry. Section 2 correctly proves persistence of the second-eigenvalue gap by compactness and the real min-max principle. Section 3 obtains a uniform scattering tail and confines every larger matched competitor using its farthest boundary point, without assuming an initial competitor bound. Section 4 uses the complete shells: their nonzero actual restrictions have a fixed volume lower bound and retain positive mass, while the full gradient identity and reference nonvanishing force every compact limit to vanish. Zero extension across the outer observation sphere is justified by H^1_0 membership. Section 5 correctly proves independence of the real and imaginary shell fields using the two incident phases at infinity, contradicting the second-eigenvalue gap for smaller competitors. Section 6 combines positive thresholds depending only on the fixed data. Both reference assumptions are used as stated. The additional CB material and boundary connectedness restrictions are harmlessly redundant in this argument. Historical attributions supply no unproved mathematical premises. No hard-prohibition violation, incorrect reference application, or reasoning gap was found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T170251Z_c53eac78d798/verification.json' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
{
  "verification_report": {
    "summary": "The proof is correct. The statement is self-contained, and all six sections pass sequential verification. Section 1 establishes both Mosco conditions for the actual inner-zero subspaces of H^1(B_L), verifies the coercive-plus-compact outgoing form and its reference invertibility, and identifies the unchanged incident-field load. The arXiv theorem search was performed first; subsequent inspection confirmed the cited Lemma 2.5 and its contextual definitions in both [arXiv 1909.05547v2](https://arxiv.org/pdf/1909.05547v2) and the [published paper](https://link.springer.com/article/10.1007/s00211-021-01182-y). The lemma applies to these arbitrary closed Hilbert subspaces without importing screen geometry. Section 2 correctly proves persistence of the second-eigenvalue gap by compactness and the real min-max principle. Section 3 obtains a uniform scattering tail and confines every larger matched competitor using its farthest boundary point, without assuming an initial competitor bound. Section 4 uses the complete shells: their nonzero actual restrictions have a fixed volume lower bound and retain positive mass, while the full gradient identity and reference nonvanishing force every compact limit to vanish. Zero extension across the outer observation sphere is justified by H^1_0 membership. Section 5 correctly proves independence of the real and imaginary shell fields using the two incident phases at infinity, contradicting the second-eigenvalue gap for smaller competitors. Section 6 combines positive thresholds depending only on the fixed data. Both reference assumptions are used as stated. The additional CB material and boundary connectedness restrictions are harmlessly redundant in this argument. Historical attributions supply no unproved mathematical premises. No hard-prohibition violation, incorrect reference application, or reasoning gap was found.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T170251Z_c53eac78d798/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T170251Z_c53eac78d798/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..71dce2b2b1a615690ee26b9339ed36926bd42f76
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T170251Z_c53eac78d798/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof is correct. The statement is self-contained, and all six sections pass sequential verification. Section 1 establishes both Mosco conditions for the actual inner-zero subspaces of H^1(B_L), verifies the coercive-plus-compact outgoing form and its reference invertibility, and identifies the unchanged incident-field load. The arXiv theorem search was performed first; subsequent inspection confirmed the cited Lemma 2.5 and its contextual definitions in both [arXiv 1909.05547v2](https://arxiv.org/pdf/1909.05547v2) and the [published paper](https://link.springer.com/article/10.1007/s00211-021-01182-y). The lemma applies to these arbitrary closed Hilbert subspaces without importing screen geometry. Section 2 correctly proves persistence of the second-eigenvalue gap by compactness and the real min-max principle. Section 3 obtains a uniform scattering tail and confines every larger matched competitor using its farthest boundary point, without assuming an initial competitor bound. Section 4 uses the complete shells: their nonzero actual restrictions have a fixed volume lower bound and retain positive mass, while the full gradient identity and reference nonvanishing force every compact limit to vanish. Zero extension across the outer observation sphere is justified by H^1_0 membership. Section 5 correctly proves independence of the real and imaginary shell fields using the two incident phases at infinity, contradicting the second-eigenvalue gap for smaller competitors. Section 6 combines positive thresholds depending only on the fixed data. Both reference assumptions are used as stated. The additional CB material and boundary connectedness restrictions are harmlessly redundant in this argument. Historical attributions supply no unproved mathematical premises. No hard-prohibition violation, incorrect reference application, or reasoning gap was found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

codex
{
  "verification_report": {
    "summary": "The proof is correct. The statement is self-contained, and all six sections pass sequential verification. Section 1 establishes both Mosco conditions for the actual inner-zero subspaces of H^1(B_L), verifies the coercive-plus-compact outgoing form and its reference invertibility, and identifies the unchanged incident-field load. The arXiv theorem search was performed first; subsequent inspection confirmed the cited Lemma 2.5 and its contextual definitions in both [arXiv 1909.05547v2](https://arxiv.org/pdf/1909.05547v2) and the [published paper](https://link.springer.com/article/10.1007/s00211-021-01182-y). The lemma applies to these arbitrary closed Hilbert subspaces without importing screen geometry. Section 2 correctly proves persistence of the second-eigenvalue gap by compactness and the real min-max principle. Section 3 obtains a uniform scattering tail and confines every larger matched competitor using its farthest boundary point, without assuming an initial competitor bound. Section 4 uses the complete shells: their nonzero actual restrictions have a fixed volume lower bound and retain positive mass, while the full gradient identity and reference nonvanishing force every compact limit to vanish. Zero extension across the outer observation sphere is justified by H^1_0 membership. Section 5 correctly proves independence of the real and imaginary shell fields using the two incident phases at infinity, contradicting the second-eigenvalue gap for smaller competitors. Section 6 combines positive thresholds depending only on the fixed data. Both reference assumptions are used as stated. The additional CB material and boundary connectedness restrictions are harmlessly redundant in this argument. Historical attributions supply no unproved mathematical premises. No hard-prohibition violation, incorrect reference application, or reasoning gap was found.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T170251Z_c53eac78d798/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T170251Z_c53eac78d798/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..71dce2b2b1a615690ee26b9339ed36926bd42f76
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T170251Z_c53eac78d798/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof is correct. The statement is self-contained, and all six sections pass sequential verification. Section 1 establishes both Mosco conditions for the actual inner-zero subspaces of H^1(B_L), verifies the coercive-plus-compact outgoing form and its reference invertibility, and identifies the unchanged incident-field load. The arXiv theorem search was performed first; subsequent inspection confirmed the cited Lemma 2.5 and its contextual definitions in both [arXiv 1909.05547v2](https://arxiv.org/pdf/1909.05547v2) and the [published paper](https://link.springer.com/article/10.1007/s00211-021-01182-y). The lemma applies to these arbitrary closed Hilbert subspaces without importing screen geometry. Section 2 correctly proves persistence of the second-eigenvalue gap by compactness and the real min-max principle. Section 3 obtains a uniform scattering tail and confines every larger matched competitor using its farthest boundary point, without assuming an initial competitor bound. Section 4 uses the complete shells: their nonzero actual restrictions have a fixed volume lower bound and retain positive mass, while the full gradient identity and reference nonvanishing force every compact limit to vanish. Zero extension across the outer observation sphere is justified by H^1_0 membership. Section 5 correctly proves independence of the real and imaginary shell fields using the two incident phases at infinity, contradicting the second-eigenvalue gap for smaller competitors. Section 6 combines positive thresholds depending only on the fixed data. Both reference assumptions are used as stated. The additional CB material and boundary connectedness restrictions are harmlessly redundant in this argument. Historical attributions supply no unproved mathematical premises. No hard-prohibition violation, incorrect reference application, or reasoning gap was found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

tokens used
85,501
{
  "verification_report": {
    "summary": "The proof is correct. The statement is self-contained, and all six sections pass sequential verification. Section 1 establishes both Mosco conditions for the actual inner-zero subspaces of H^1(B_L), verifies the coercive-plus-compact outgoing form and its reference invertibility, and identifies the unchanged incident-field load. The arXiv theorem search was performed first; subsequent inspection confirmed the cited Lemma 2.5 and its contextual definitions in both [arXiv 1909.05547v2](https://arxiv.org/pdf/1909.05547v2) and the [published paper](https://link.springer.com/article/10.1007/s00211-021-01182-y). The lemma applies to these arbitrary closed Hilbert subspaces without importing screen geometry. Section 2 correctly proves persistence of the second-eigenvalue gap by compactness and the real min-max principle. Section 3 obtains a uniform scattering tail and confines every larger matched competitor using its farthest boundary point, without assuming an initial competitor bound. Section 4 uses the complete shells: their nonzero actual restrictions have a fixed volume lower bound and retain positive mass, while the full gradient identity and reference nonvanishing force every compact limit to vanish. Zero extension across the outer observation sphere is justified by H^1_0 membership. Section 5 correctly proves independence of the real and imaginary shell fields using the two incident phases at infinity, contradicting the second-eigenvalue gap for smaller competitors. Section 6 combines positive thresholds depending only on the fixed data. Both reference assumptions are used as stated. The additional CB material and boundary connectedness restrictions are harmlessly redundant in this argument. Historical attributions supply no unproved mathematical premises. No hard-prohibition violation, incorrect reference application, or reasoning gap was found.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}

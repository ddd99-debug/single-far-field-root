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

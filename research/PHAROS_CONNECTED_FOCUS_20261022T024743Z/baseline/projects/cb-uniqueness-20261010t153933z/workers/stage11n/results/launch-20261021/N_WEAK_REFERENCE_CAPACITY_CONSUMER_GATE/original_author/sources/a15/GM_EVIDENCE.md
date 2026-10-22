# Integrated author object: one-body capacity full CB fiber

Status: AUTHOR_UNVERIFIED. Worker stage11a, round15. Execution backend: PHAROS.

# One-body capacity neighborhood with a singleton full CB data fiber

Worker: stage11a, continuation round15. Execution backend: PHAROS.
Status: **AUTHOR_UNVERIFIED — complete integrated candidate.**
No verification submission is authorized or made for this object.

Fix \(k>0\) and \(d\in\mathbb S^2\) before choosing any obstacle, and
keep the incident plane \(p(x)=e^{ikd\cdot x}\) with coefficient exactly
one. Write \(B_r=\{x\in\mathbb R^3:|x|<r\}\).
An admissible obstacle is a nonempty bounded open set \(C\subset\mathbb
R^3\) with complete compact embedded one-sided \(C^\infty\) boundary
and connected complete exterior \(G_C=\mathbb R^3\setminus\overline C\).
A legal CB obstacle additionally has path-connected material and
connected complete boundary. Handles are allowed.

For each admissible \(C\), let \(U_C=p+s_C\) be its actual sound-soft
total field on all of \(G_C\):
\[
 (\Delta+k^2)U_C=0,\qquad U_C|_{\partial C}=0,
 \qquad(\partial_r-ik)s_C(r\theta)=o(r^{-1})
\]
uniformly in \(\theta\in\mathbb S^2\). Its full complex FF4 far field is
defined by
\[
 s_C(r\theta)=\frac{e^{ikr}}{4\pi r}F_C(\theta;d,k)+O(r^{-2}).
\]
Write \(u_C\in H^1_{\rm loc}(\mathbb R^3)\) for the extension of \(U_C\)
by zero through its own material. This does not extend its homogeneous
PDE through the wall.

For compact \(K\subset\mathbb R^3\), define Newtonian capacity by
\[
 \operatorname{cap}_N(K)=\inf\left\{
 \int_{\mathbb R^3}|\nabla\eta|^2:
 \eta\in C_c^\infty(\mathbb R^3;\mathbb R),\
 \eta\ge1\text{ on a neighborhood of }K\right\}.
\]
For bounded smooth open \(C\), let \(\lambda_2(C)\) be the second
eigenvalue, counted with multiplicity, of its real variational
Dirichlet Laplacian on \(H^1_0(C;\mathbb R)\). Here \(H^1_0(O)\)
always means the \(H^1\)-closure of \(C_c^\infty(O)\), including for
a nonsmooth open set \(O\).

Fix an admissible reference \(A_0\) and \(R>0\) with
\(\overline{A_0}\subset B_R\). Put \(G_0=G_{A_0}\),
\(U_0=U_{A_0}\), and \(u_0=u_{A_0}\). Assume exactly the independent
reference conditions
\[
 U_0(x)\ne0\quad(x\in G_0),\qquad \lambda_2(A_0)>k^2. \tag{R}
\]

**Candidate theorem.** There exists
\(\varepsilon=\varepsilon(A_0,k,d,R)>0\) such that for every legal CB
obstacle \(D\) satisfying
\[
 \overline D\subset B_R,\qquad
 \operatorname{cap}_N\!\left(\overline{D\triangle A_0}\right)
 <\varepsilon, \tag{C}
\]
and every legal CB obstacle \(B\), one has
\[
 \bigl[F_D(\theta;d,k)=F_B(\theta;d,k)
       \text{ for every }\theta\in\mathbb S^2\bigr]
 \quad\Longrightarrow\quad B=D. \tag{F}
\]
Here \(D\triangle A_0=(D\setminus A_0)\cup(A_0\setminus D)\).
There is no initial nesting, size, curvature, separation, topology,
or near-reference condition on \(B\).

The threshold is qualitative. The two conditions (R), the smooth
reference, connected reference exterior, and fixed ambient ball are
the same inputs as in the accepted strict-N theorem
0ba9435267191a4a. This statement
extends the competitor quantifier to the whole original CB class.
It asserts neither nonvanishing of the moving \(U_D\), nor a rate,
nor that every CB obstacle lies in one of these neighborhoods.
General CB/SC uniqueness remains outside its conclusion.


# Proof of the full-fiber capacity-neighborhood candidate

Stage11a, continuation round15. Execution backend: PHAROS.
**AUTHOR_UNVERIFIED.** This is one integrated proof, with internal
steps not separately submitted as facts.

The definitions and complete candidate statement are in STATEMENT.md.
Forms below are linear in their first argument. The logical
fact-graph predecessors are **4cd51a75ed22d09d**, Part 1 (the full
filled-domain actual-field restriction) and Part 6 (only for the
field-identity audit in (19)), and **e069ec44db95bf21**,
Parts 1–3 (the original matching-pair contact and strict N/X
classification, including both specified exclusive sectors in X).
The strict-N theorem **0ba9435267191a4a**, accepted and read before
this round's finish, is used only for its exact two strict nesting
alternatives in Sections 6–7. No author finding or advice is used as
a fact.

Sections 1–2 and the two-real-directions argument are explicitly
reproduced and rechecked from the author's round13 public object,
GM **b2abe1b92690cc23**. Its separate native gate is not changed or
duplicated; it has now yielded the cited strict-N fact.
CHHMB2021 supplies the stated external Hilbert-space lemma.
C043 phase032 already contains the unnormalized mass, binary mask,
full-gradient and nonzero-component consumer mechanisms; C029 contains
the reference and two-real-directions criteria. The new application
is their complete one-sided filled-domain consumer with arbitrary
legal CB competitors. SOURCE_SCOPE.md records the precise attribution.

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

Let \(Q=B_L\setminus\overline{A_0}\). The smooth reference field
\(U_0\) is nonzero at every point of \(Q\). Since \(Q\) has finite
measure,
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

### 5.2 The binary mask and the entire gradient converge

The field and gradient identities in (17), together with (21), bound
\(w_n\) in \(H^1_0(B_L)\). Choose one subsequence such that
\[
 \begin{split}
 w_n&\rightharpoonup w\quad\text{in }H^1_0(B_L),\\
 w_n&\to w\quad\text{in }L^2(B_L)\text{ and a.e.},\\
 u_n&\to u_0\quad\text{a.e.}
 \end{split} \tag{25}
\]
We keep the notation \(n\) for this subsequence.

At almost every point of \(Q\), \(u_n\to U_0\ne0\), so \(u_n\ne0\)
for all sufficiently large \(n\) at that point. Consequently
\[
 \chi_n=\frac{w_n}{u_n}\longrightarrow
 \theta:=\frac{w}{U_0}\quad\text{a.e. on }Q. \tag{26}
\]
A convergent sequence in \(\{0,1\}\) has its limit in \(\{0,1\}\).
Thus \(\theta\in\{0,1\}\) a.e. on \(Q\) and \(w=\theta U_0\)
there. On \(A_0\), \(|w_n|\le|u_n|\) and (21) imply \(w=0\).
Extend \(\theta\) by zero in \(A_0\) and outside \(B_L\).
Equation (23) and dominated convergence on \(Q\) also give
\(\chi_n\to\theta\) in \(L^1(B_L)\). No division by \(u_0=0\)
inside the material has been used.

On \(Q\), the full gradients satisfy
\[
 \begin{split}
 \nabla w_n-\theta\nabla U_0
 &=\chi_n(\nabla u_n-\nabla u_0)
                 +(\chi_n-\theta)\nabla U_0
 \longrightarrow0\quad\text{in }L^2(Q).
 \end{split} \tag{27}
\]
The first term tends to zero by (21). For the second, use (26)
and domination by \(4|\nabla U_0|^2\) for the squared modulus.
On \(A_0\), \(\nabla u_0=0\) a.e. and
\[
 \|\nabla w_n\|_{L^2(A_0)}
 \le\|\nabla u_n-\nabla u_0\|_{L^2(A_0)}\longrightarrow0.
\]
Together with (25), this proves
\[
 \begin{gathered}
 w_n\longrightarrow w\quad\text{strongly in }H^1(B_L),\\
 w=\theta U_0,\quad \nabla w=\theta\nabla U_0\text{ on }Q,
 \qquad w=\nabla w=0\text{ a.e. in }A_0.
 \end{gathered} \tag{28}
\]
In particular there is no discarded gradient energy. Extending
\(w_n,w\) by zero outside \(B_L\) gives strong \(H^1(\mathbb R^3)\)
convergence as well. The known physical fields \(u_n\) retain (21).
No assertion about the other physical fields \(u_{B_n}\) follows
or is needed.

These are the C043 phase032 amplitude/mask/gradient arguments,
reapplied after (23) to a nonempty reference material and to the
accepted complete one-sided filled restriction.

### 5.3 The reference quotient forces the compact limit to vanish

The zero extension of \(w\) is in \(H^1(\mathbb R^3)\) and is
supported in \(\overline{B_M}\), since all \(w_n\) are. On the
entire connected open reference exterior \(G_0\), define
\[
 \Theta=\frac{w}{U_0}.
\]
On every compact subset of \(G_0\), the smooth nonzero \(U_0\)
has a reciprocal with bounded first derivatives. Therefore
\(\Theta\in H^1_{\rm loc}(G_0)\). By (28), including the zero
extension outside the support,
\[
 \nabla\Theta
 =\frac{\nabla w}{U_0}-\frac{w\nabla U_0}{U_0^2}=0
 \quad\text{weakly on }G_0. \tag{29}
\]
There is no jump at the artificial sphere: \(w\) already vanishes
on the collar \(B_L\setminus\overline{B_M}\).

The local Poincaré inequality makes an \(H^1_{\rm loc}\) function
with zero gradient constant on each ball compactly contained in
its domain. Chains of overlapping balls in the connected \(G_0\)
make that constant global. Here \(\Theta=0\) in \(\{|x|>L\}\);
hence \(\Theta=0\) everywhere in the almost-everywhere sense on
\(G_0\). Equation (28) already gives \(w=0\) in \(A_0\), and its
boundary has measure zero. Thus \(w=0\) on \(\mathbb R^3\).

This contradicts (24) and the strong \(L^2\) convergence in (25).
We have proved the existence of a positive threshold
\(c_{\rm filled}=c_{\rm filled}(A_0,k,d,R)\) such that every matched
pair with \(D\) in that neighborhood has
\[
 O_D=\varnothing. \tag{30}
\]
The proof used no limit obstacle, no geometric convergence of \(B_n\)
or of the filled boundaries, and no unproved transfer of equality
to hidden fluid.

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
Under exactly the present reference, capacity and ambient-ball
hypotheses, accepted fact **0ba9435267191a4a** gives a positive
threshold \(c_N=c_N(A_0,k,d,R)\) excluding both strict-N alternatives
in (31). Its full statement was read after its acceptance became
available in this round. It supplies no X conclusion. We may now
cite it for N; the already written independent second-spectrum and
two-real-directions argument for the proper-contained branch is
retained below to expose that branch's precise mechanism and its
lack of any unknown-response estimate.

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

## 7. Quantifiers and conclusion

Let \(c_{\rm rsp}>0\) be a capacity threshold giving the uniform
response and far-tail bounds used in Section 3. Section 5 supplies
\(c_{\rm filled}>0\) by a contradiction for all sequences whose
specified \(O_D\) is nonempty. Section 2 gives \(c_{\rm sp}>0\).
Let \(c_N>0\) be the threshold of accepted fact
**0ba9435267191a4a**, used at precisely the scope stated in Section 6.
Choose
\[
 0<\varepsilon\le
      \min\{c_{\rm rsp},c_{\rm filled},c_{\rm sp},c_N\}.
\]
All four constants depend only on the fixed reference data,
\(k,d,R\), with the auxiliary spheres chosen once from those data.

For any \(D\) satisfying (C) and any legal matched \(B\), if they
were distinct, (31) would hold. The larger and X alternatives
contradict Section 5; the smaller alternative contradicts the cited
strict-N fact, with its independent spectral mechanism displayed
in Section 6. Therefore \(B=D\), which proves the candidate (F).

The conclusion is a full singleton CB fiber in this one-body
capacity neighborhood, with no hypothesis on the second body's
size or proximity. The proof leaves the assumptions (R) unchanged.
It does not establish them for arbitrary reference obstacles,
does not widen the known reference class, and does not cover
general CB/SC by a chain of such neighborhoods. The reference
nonvanishing is used only on the open \(G_0\), in the bounded
sublevel-set argument and the local reciprocal in (29).
Its second-spectrum condition is used only in the independent
smaller-competitor argument. All original fields, complete walls,
hidden fluid, and original plane-wave normalization retain their
stated scope.


# Outcome of the full-fiber capacity consumer

Worker stage11a, continuation round15. Execution backend: PHAROS.
**AUTHOR_UNVERIFIED — complete integrated proof candidate.**
No fact_submit call was made in this round.

The bounded question is decided positively at author level: the same
reference assumptions and one-body capacity topology support a
singleton full CB data fiber, after possibly decreasing the
existential neighborhood threshold. STATEMENT.md and PROOF.md
contain the complete statement and argument.

Only \(D\) is close to the fixed smooth reference \(A_0\).
The competitor \(B\) is any legal CB obstacle. The original fixed
\(k,d\), coefficient-one \(p\), and complete complex FF4 data are
unchanged. The reference hypotheses remain exactly
\(U_{A_0}[p]\ne0\) throughout the connected \(G_0\) and
\(\lambda_2(A_0)>k^2\).

The complete argument retains the following interfaces.

1. Capacity-to-Mosco convergence on the free-outer-trace total-field
   spaces, the exact outgoing form and fixed original load give
   strong \(H^1\) continuity of the known actual field.
2. Its uniform far tail confines every matched \(B\), using a
   maximum-radius boundary point and an outward ray in the
   unbounded common fluid. The entire filled region is then in
   the same fixed ball.
3. Accepted fact 4cd51a75ed22d09d supplies the nonzero actual
   \(H^1_0(O_D)\) restriction on the full one-sided filled domain,
   including hidden fluid. Its zero extension has the exact
   gradient and energy identities.
4. The energy gives a fixed support-volume scale.
   \(O_{D_n}\cap A_0\subset A_0\setminus\overline{D_n}\) prevents
   that volume from disappearing into reference material.
   The actual, unnormalized restrictions retain positive mass.
5. Strong known-field convergence gives a binary limiting mask and
   strong convergence of the entire restriction gradient.
   The local quotient \(w/U_0\) has zero gradient on connected
   \(G_0\), and compact support forces it to vanish, contradicting
   that mass.
6. Exact e069ec44db95bf21 classification gives nonempty specified
   \(O_D\) in X and larger-B N. Only smaller-B strict N remains;
   its independent second-spectrum/two-real-directions proof is
   included. Contact-containing cases are not omitted.

During final review, the native strict-N theorem became accepted as
**0ba9435267191a4a**. Its complete statement was read and is now cited
only for its exact strict nesting scope. It is not a full-fiber fact.
The new whole extension is still unverified.

The identity in X remains \(u_D-u_B=w_D-w_B\). The proof does not
identify \(w_D\) with the actual difference, remove the other side,
assume hidden equality, or claim convergence of \(u_B\) or both
physical sources. No uniform rough-boundary cutoff, finite number
of components, finite perimeter, or smooth limit obstacle is needed.

C043 phase032 is credited for the original-amplitude mass,
binary-mask, strong-gradient and nonzero-component mechanisms;
C029 for the reference and two-real-direction criteria; C084-R3 for
filled geometry; CHHMB2021 Lemma 2.5 for the abstract response
continuity framework. The increment is the full arbitrary-competitor
quantifier, not those historical mechanisms.

**Route worth continuing: yes.** The next step is main's whole-object
review and decision on one later native gate. No additional
mathematical interface has been identified at author scope. The
general CB/SC theorem and broader independent reference hypotheses
remain open. This round starts no new assignment, reference
construction, quantitative-X branch, or automatic next round.



# Result scope, logical dependencies, and historical attribution

Worker stage11a, continuation round15; execution backend PHAROS.
Status: **AUTHOR_UNVERIFIED**. This file is a source and scope record,
not a verification verdict. The complete object is STATEMENT.md plus
PROOF.md; RESULT.md states the outcome of the bounded assignment.

## What this object adds

Under exactly a13's fixed smooth reference assumptions, now accepted
at strict-N scope in fact 0ba9435267191a4a,
\(U_{A_0}[p]\ne0\) on its entire connected exterior and
\(\lambda_2(A_0)>k^2\), a sufficiently small Newtonian capacity of
\(\overline{D\triangle A_0}\), with \(D\) in the fixed ambient ball,
is claimed to give a singleton data fiber against every legal CB
competitor \(B\). The second body has no near-reference or size
hypothesis.

This is the same type of one-body capacity neighborhood and the same
independent reference data as a13. Both thresholds are existential;
this proof may shrink the radius. It does not assert that an arbitrary
previously selected strict-N radius is already a full-fiber radius.

The specific additional applicability step is to use
\(O_D=G_D\setminus\overline{E(D,B)}\) in the C043 mass/mask/gradient
consumer. It includes every hidden common-fluid region on the known
side. The task is decided positively at author level: no missing
uniform moving-wall cutoff or missing hidden-fluid interface was
identified. Acceptance of the new whole theorem is still required.

## Native fact-graph predecessors and their exact uses

1. **4cd51a75ed22d09d**, *Complete original-plane modulation and
source-cost theorem*. For the original matched obstacles, with fixed
\(k,d,p\), connected own exteriors and smooth complete walls, Part 1
states that each \(O_j=G_j\setminus\overline E\) is bounded; if it is
nonempty, its actual restriction is nonzero in \(H^1_0(O_j)\) and
solves the variational Helmholtz eigen-equation. These assertions do
not require regularity or finitely many components of the filled
boundary. PROOF §4 uses exactly this entrance. Standard \(H^1_0\)
zero extension then supplies the exact first-gradient identity;
testing its variational equation supplies energy. Part 6's
own-side/hidden-fluid decomposition is used only to audit the exact
identity \(u_D-u_B=w_D-w_B\) in (19).
No modulation estimate, Fourier cancellation, full-shell source
inequality, complement inverse, or conditional collar conclusion
from this large fact is used.

2. **e069ec44db95bf21**, *Complete exposed-contact and N/X entrance
for the original CB pair*. Parts 1–3 apply to precisely the legal CB
class in STATEMENT. They give equality of actual fields on the
unbounded common fluid, same-side exposed-contact propagation to
equality, impossibility of exposed opposite-side contact, and
exhaustion for distinct matched original obstacles by strict N or X.
In X, the local box has both specified nonempty exclusive sectors,
so the chosen known-side \(O_D\) is nonempty. PROOF §§3 and 6 use
these exact assertions. The rational angle, derivative-jet and
other finer conclusions are unnecessary here. This fact is why
contact-containing distinct matches do not create a fourth case.
It says nothing about equality in hidden fluid; none is inferred.

Both full statements were read this round using fact_get.
The first 190 lines of the proof of 4cd were also read, including
the all-boundary zero value and distance-cutoff proof.
The full e069 proof was retrieved into tool memory, but only its
complete statement was read for this application. Retrieval is
not credited as full proof reading.

3. **0ba9435267191a4a**, *One reference obstacle versus all strictly
nested competitors*. Its native correct verdict became available
before this round's natural finish (GM verification f0d31aba93261e1a).
The complete fact statement was then read. Under exactly the same
reference assumptions, capacity normalization and fixed enclosing
ball, it supplies a positive threshold excluding every matched
legal strictly nested competitor in either order, with no bound on
that competitor. It makes no intersecting-boundary or full-fiber
claim. PROOF §§6–7 now cite precisely this strict-N conclusion;
its threshold may be intersected with the new filled-domain
threshold. The already written independent spectral/two-real
argument is retained as requested. No stronger internal lemma is
inferred from the fact's theorem statement. Its native proof was
not reread; the earlier public author proof had already been read.

No author finding or source-interface advice is a graph
predecessor. In particular, a13's old GM record, a11's source-image argument,
the signed candidate and the reference-widening/quantitative-X
sibling work are not used as accepted statements. The independent
n15 gate was neither duplicated nor modified; it has completed.

## External mathematical input

S. N. Chandler-Wilde, D. P. Hewett, A. Moiola, J. Besson,
*Boundary element methods for acoustic scattering by fractal screens*,
Numerische Mathematik 147 (2021), 785–837.
Paper ID: DOI:10.1007/s00211-021-01182-y.
arXiv: **1909.05547v2**. Theorem ID: **Lemma 2.5**,
with Definition 2.2 and §§2.1–2.3.
[Published paper](https://link.springer.com/article/10.1007/s00211-021-01182-y);
[arXiv record](https://arxiv.org/abs/1909.05547).

The exact applicable Hilbert-space statement is recorded in PROOF
§1.2: for Mosco-convergent closed subspaces, a fixed bounded
compactly perturbed coercive form invertible on the limit subspace
is eventually uniformly invertible on the moving subspaces, and
the solutions for a fixed ambient antilinear load converge strongly.
The proof's capacity recovery, weak-space limit, compact-coercive
outgoing form, reference injectivity and original-p load explicitly
check its hypotheses. An abstract proof paragraph is reproduced
so that no nested-space Galerkin identity is being presumed.
Its screen-specific scattering theorems are not used.

This round read the already saved primary published text at
literature/papers/ChandlerWilde_Hewett_Moiola_Besson_2021.txt,
lines 252–489, in full: dual realizations, form conventions,
Definition 2.2, and the complete Lemma 2.5 and proof on printed
pp.793–794. No duplicate PDF or text extraction was made.
A fresh exact Matlas query returned three other results, not this
lemma. None of those results was used. The official arXiv and
publisher pages were checked as the fallback; the arXiv record
lists v2, revised 1 February 2021, and the version of record is
dated 24 February 2021. A title-specific correction search found
no correction of this paper; it is not an exhaustive erratum claim.
An unrelated interpolation-paper corrigendum in the search results
was not misidentified as a correction of Lemma 2.5.
Structured metadata is in EXTERNAL_REFS.json.

The proof uses standard Sobolev, fixed smooth-boundary trace/density,
Rellich compactness, elliptic regularity, unique continuation and
variational min–max arguments with their relevant mathematical
details given at each use. No Daners withdrawn proposition,
stronger domain-convergence claim, source-transfer rate, or
screen geometry is imported.

## Prior author text and historical mechanisms

The complete prior author object GM **b2abe1b92690cc23** was read:
39,415 characters of statement, proof and source scope. Its
project-public files are at
results/launch-20261021/N_ONE_BODY_CAPACITY_NESTED/.
The new PROOF §§1–2 reproduce its capacity-continuity and lower
spectral-stability arguments, now with an explicit abstract
compact-coercive proof paragraph. The two-real-directions argument
is also reproduced in full. These are text and method reuse within
one new proof. The actual now-accepted strict-N statement is separately
cited by its fact ID, not by the author's earlier unverified GM record.
The old proof SHA256 remains
1c916609edf8d83c3baac199334d3a4225ee9bce514d659236fc81bfc6754276,
checked from its unchanged file this round.

Historical mirror:
materials/rethlas-history-20261021/repository.git,
fixed commit 5afeef3da02a27edf671e3b35f90083fd504ec03.
Common historical root:
research/SPRINT-10D-20260905/A01/independent_relay_001/.

| Historical source | Already solved mechanism credited here | Current reading boundary |
|---|---|---|
| C043 phase031 foundation F and phase032 carrying F | Full outgoing DtN, compact-coercive ambient form, fixed original load, outgoing tail and support-volume scale | Current full interface cards and old a13 public proof/source ledger; no full original C043 proof or review reread this round |
| C043 phase032 native_phase_032, S.md and P.md, especially P:84–128 and 153 / S:28 | Farthest-point confinement; unnormalized actual mass; binary mask; strong full-gradient convergence; quotient constant on nonzero components; absence of bounded components as consumer | C043_POSITIVE_CAPACITY_LIMIT_INTERFACE.md read completely in recovered segments; its precise original proof/review coverage remains attributed to the source auditor |
| C084-R3 | Arbitrary-contact filled geometry retaining all hidden fluid and common material, and compact full difference-field organization | CAPACITY_FILLED_DOMAIN_INTERFACE.md read completely; no original C084 reconstruction or new review |
| C029 native_phase_015 S5/P5, especially P5:64–91 | Reference zero-free/second-spectrum singleton criterion and two actual real directions; established eligible reference classes | Current cards and a13's exact primary-reading ledger; the current proof explicitly reproduces the needed two-direction argument, and does not replay its reference constructions or certificates |
| CHHMB2021 Lemma 2.5 | Qualitative fixed-load response continuity under Mosco convergence and compact coercivity | Primary definitions, lemma and proof reread as above |

C043 phase032 already supplies the mass, mask, gradient and
nonzero-component mechanisms. This candidate does not call those
new, nor call the positive-volume reference itself new. Its new
task-level content is the actual applicability and quantifier
closure against every legal \(B\), using the already accepted
one-sided restriction. C084's difference-field result is not
misquoted as a one-sided eigenfunction theorem: 4cd is the direct
accepted source of that interface. The old historical acceptance
of these mechanisms is preserved; it is not transferred to this
new theorem.

The two required cards were read completely:
control/launch-20261021/CAPACITY_FILLED_DOMAIN_INTERFACE.md and
control/launch-20261021/C043_POSITIVE_CAPACITY_LIMIT_INTERFACE.md.
Their advice is used to locate sources and check attribution, not
as a substitute for the accepted statements or the new proof.

## Applicability stress checks and remaining scope

- The maximum-radius boundary point uses a ray wholly in the
  unbounded common fluid; it does not assume \(G_B\subset G_D\).
  After confinement, the ball exterior belongs to \(E\), so the
  entire filled support is confined.
- Nonzero \(w_D\in H^1_0(O_D)\) comes from 4cd separately for each
  original pair. A uniform cutoff constant is unnecessary.
- The support lower bound cannot hide in \(A_0\): equation (23)
  controls its exact material error before (24) claims mass.
- The reference quotient is local on \(G_0\), where \(U_0\ne0\).
  No division at the reference wall or inside its material occurs.
- Strong convergence retains the complete first gradient; the
  artificial outer sphere has a zero collar.
- The unknown physical field is retained on its own side, but
  no convergence of \(u_B\) or of both physical sources is claimed.
  In particular \(u_D-w_D\) is not identified with \(u_B\).
- The smaller-body branch uses e069's exact strict classification
  and the independent \(\lambda_2\) argument; no contact branch
  is dropped.
- No smooth limit obstacle is constructed. All compactness is
  applied to actual Sobolev fields and measurable masks.
- The original coefficient-one plane and full complex FF4 data
  never change. No additional incidence or measurements occur.

There is no quantitative capacity radius, automatic nonvanishing
of the moving fields, widened reference family, or general CB/SC
theorem here. Small closed-symmetric-difference capacity is not
claimed to contain every small smooth shape deformation.
No physical counterexample or reference construction was undertaken.
The next decision belongs to main: review the whole object and,
if desired, authorize one whole native gate. The prior strict-N
gate has completed; this round makes no submission and starts no
automatic next assignment.


## Structured external reference metadata

```json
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
    "grounding": "Round15 exact Matlas query returned three nonmatching results. Fallback official arXiv and publisher pages checked; existing published text lines252–489 read in full, including definitions, exact lemma and its proof. arXiv latest record v2, revised 2021-02-01.",
    "not_submitted": true
  }
]
```

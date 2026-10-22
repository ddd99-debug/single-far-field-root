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


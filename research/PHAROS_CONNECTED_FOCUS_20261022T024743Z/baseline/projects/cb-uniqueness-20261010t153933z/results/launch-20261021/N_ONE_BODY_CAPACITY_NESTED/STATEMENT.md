# One reference obstacle versus all strictly nested competitors

Worker: stage11a, continuation round13. Execution backend: PHAROS.
Status: **AUTHOR_UNVERIFIED — complete candidate for whole-proof reading.**
No fact submission is authorized or made in this round.

Fix \(k>0\) and \(d\in\mathbb S^2\), and retain the incident field

\[
p(x)=e^{ikd\cdot x}
\]

with coefficient exactly one. An admissible obstacle here is a nonempty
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

**Candidate theorem.** There exists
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

This is exclusion of the original strictly nested alternative N in a
one-obstacle neighborhood. It makes no assertion about X, about a full
singleton fiber for every such \(D\), or about coverage of general CB
geometry by these neighborhoods. The native N/X entrance
`e069ec44db95bf21` retains both alternatives outside this scoped claim.

No reference assumption beyond (R), smoothness, connected exterior,
and the fixed enclosing ball is used. The reviewed historical C029
S5/P5 class near \(B_{4/k}\) supplies references satisfying (R), including
smooth nonball and nonanalytic references. Its construction is an
input about available references, not repeated here.

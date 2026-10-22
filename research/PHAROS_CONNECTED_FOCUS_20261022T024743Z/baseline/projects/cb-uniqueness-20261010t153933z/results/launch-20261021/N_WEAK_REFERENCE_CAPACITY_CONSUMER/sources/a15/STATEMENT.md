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

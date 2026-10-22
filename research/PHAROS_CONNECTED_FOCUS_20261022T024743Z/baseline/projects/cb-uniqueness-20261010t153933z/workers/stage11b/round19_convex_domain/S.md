# Convex domain closure and a C0 sphere neighborhood against convex competitors

Worker stage11b, continuation round19; execution_backend: PHAROS.
**AUTHOR_UNVERIFIED.** One integrated author theorem. TASK.md prohibits a
gate this round; no fact_submit or verifier call is made. The native inputs
are f0504a2b98a31670 and the precise C139 source interface carried by
c9b870abbc056ca4. Their frozen author-status headings do not undo acceptance.

## Definitions and unchanged experiment

Fix \(k>0\) and \(d\in\mathbb S^2\) before any obstacles, and keep exactly
\[
                         p(x)=e^{ikd\cdot x}.
\]
A legal CB obstacle is a nonempty bounded open material with path-connected
material, complete compact connected embedded one-sided \(C^\infty\)
boundary, and connected complete exterior. For such an obstacle \(C\),
\[
G_C=\mathbb R^3\setminus\overline C,\qquad U_C=p+s_C,\qquad
(\Delta+k^2)U_C=0\text{ in }G_C,\qquad U_C|_{\partial C}=0,
\]
where \(s_C\) is the actual outgoing scattered field. Write \(u_C\) for
the whole-space material-zero \(H^1_{\rm loc}\) extension of \(U_C\).
The data are the complete complex far field in the convention
\[
s_C(r\theta)=\frac{e^{ikr}}{4\pi r}F_C(\theta;d,k)+O(r^{-2}).
\]
Equality below is for every \(\theta\in\mathbb S^2\), at this same fixed
\(k,d,p\), with coefficient one. The unknown competitor is called convex
when its open material is convex; no strict convexity is imposed.

Fix \(0<R<L\), \(Q=B_L(0)\), and \(H=H^1(Q;\mathbb C)\), with its whole
volume norm. For compact \(K\subset\overline{B_R(0)}\), define first
the real closed space
\[
V_{\mathbb R}(K)=
\overline{\{v\in C^\infty(\overline Q;\mathbb R):
           v=0\text{ on a neighborhood of }K\}}^{H^1(Q)},\qquad
V(K)=V_{\mathbb R}(K)+iV_{\mathbb R}(K).
\tag{D1}
\]
Smooth on \(\overline Q\) means smooth on an open neighborhood of that
closed ball. There is no zero condition on \(\partial Q\). For a smooth
open body \(B\Subset Q\), also write
\[
V(B)=\{v\in H:v=0\text{ a.e. on }B\}=V(\overline B).
\tag{D2}
\]
Quasi-everywhere refers to Sobolev \(H^1\) capacity, or equivalently its
null sets for Newtonian capacity in this compact interior region.
The Newtonian normalization is
\[
\operatorname{cap}_N(E)=
\inf\left\{\int_{\mathbb R^3}|\nabla\eta|^2:
 \eta\in C_c^\infty(\mathbb R^3;\mathbb R),\
 \eta\ge1\text{ near }E\right\}.
\]

Let \(\gamma\) be the trace on \(S_L=\partial Q\), and let
\(Y_{\ell m}\) be an orthonormal spherical-harmonic basis on \(S_L\).
Write \(h_\ell^{(1)}=j_\ell+i y_\ell\), where \(j_\ell,y_\ell\) are
the spherical Bessel functions. The full outgoing DtN operator has
multipliers
\[
\tau_\ell=k\frac{(h_\ell^{(1)})'(kL)}{h_\ell^{(1)}(kL)},\qquad
\Lambda_k\sum g_{\ell m}Y_{\ell m}
     =\sum\tau_\ell g_{\ell m}Y_{\ell m}.
\]
Every \(\ell\ge0\) and every multiplicity \(m\) is retained. Set
\[
a(u,v)=\int_Q(\nabla u\cdot\nabla\overline v-k^2u\overline v)
        -\langle\Lambda_k\gamma u,\gamma v\rangle,\qquad
\ell_p(v)=\langle(\partial_r-\Lambda_k)p,\gamma v\rangle.
\tag{D3}
\]
The anti-dual of a complex space is denoted by a prime.
For any compact convex \(K\subset\overline{B_R}\), the theorem defines
\(u_K\in V(K)\) by \(a(u_K,v)=\ell_p(v)\) for all \(v\in V(K)\).
Its whole-space extension is \(p\) plus the full outgoing extension
of \(\gamma u_K-\gamma p\) outside \(Q\).
This is a capacitary sound-soft field for \(K\), not a claim that a
screen, line or point is a legal open CB obstacle. Define its complete
ambient distributional source by
\[
                         T_K=(\Delta+k^2)u_K.
\tag{D4}
\]
For smooth \(B\), \(T_B=(\partial_{\nu_B}U_B)\,dS_{\partial B}\), where
\(\nu_B\) points from material into fluid. No measure representation
is required at a nonsmooth or screen limit.

## Integrated theorem

**A. Actual convex domain closure, including every degeneration.**
Let \(B_j\) be arbitrary nonempty bounded smooth convex open bodies with
\(\overline{B_j}\subset B_R\), whose closures converge in Hausdorff
distance to nonempty compact convex \(K\subset\overline{B_R}\).
Then \(V_{\mathbb R}(\overline{B_j})\) Mosco-converges in
\(H^1(Q;\mathbb R)\) to \(V_{\mathbb R}(K)\), and the complexifications
also Mosco-converge. Mosco means both strong recovery of every limit
vector and inclusion of every subsequential weak limit in the limit
space. Moreover
\[
 V(K)=\{v\in H:\widetilde v=0
                    \text{ quasi-everywhere on }K\}.
\tag{A1}
\]
For affine dimension three this is zero a.e. in the interior, with
the corresponding zero boundary trace. For affine dimension two it is
zero planar trace on the relative interior, from **both** faces;
the edge has zero capacity. For affine dimension at most one, \(V(K)=H\).

The limiting form \(a:V(K)\to V(K)'\) is invertible at every \(k>0\).
There is \(C=C(k,R,L)<\infty\), independent of smooth convex
\(B\Subset B_R\), such that
\[
 \|(a|_{V(B)})^{-1}\|_{V(B)'\to V(B)}\le C.
\tag{A2}
\]
In particular the actual original-plane fields and entire sources obey
\[
 u_{B_j}\to u_K\text{ strongly in }H^1(Q),\qquad
 T_{B_j}\to T_K\text{ strongly in }H^{-1}(\mathbb R^3).
\tag{A3}
\]
The inverse concerns the full anti-dual, not only the selected wave.
For any \(F_j\to F\) strongly in \(H'\), solutions with restricted loads
\(F_j|_{V(B_j)}\) converge strongly to the solution with load
\(F|_{V(K)}\). Whole-space outgoing/source assertions in (A3) concern
the physical load \(\ell_p\); arbitrary ambient forcing need not be
supported on the obstacle.

**B. Complete consumer in a response-and-volume neighborhood.**
Fix \(a_*>0,c\in\mathbb R^3\) and the reference open ball
\(A=B_{a_*}(c)\), with \(\overline A\subset B_R\).
For this fixed sphere and fixed \(k,d,R,L\), there are
\(\varepsilon_H,\varepsilon_V>0\) such that every legal CB \(D\) with
\[
 \overline D\subset B_R,\qquad
 \|u_D-u_A\|_{H^1(Q)}<\varepsilon_H,\qquad
 |D\triangle A|<\varepsilon_V
\tag{B1}
\]
has this property: every **convex** legal CB \(B\) with \(F_B=F_D\)
equals \(D\). The competitor has no initial size, inradius, curvature,
wall gap, response bound or proximity assumption. The thresholds precede
\(D,B\). If \(D\) is nonconvex, the conclusion means that it has no
convex member in its full-data fiber.

**C. Ordinary C0 geometric neighborhood.**
For every fixed \(k,d,a_*,c\), there is \(\delta\in(0,a_*/2)\) such
that every legal CB known obstacle \(D\) satisfying
\[
             B_{a_*-\delta}(c)\subset D
                        \subset B_{a_*+\delta}(c)
\tag{C1}
\]
is uniquely determined against every convex legal CB competitor by the
original complete complex FF4 data. There is no derivative bound on the
known wall. This includes all smooth radial graphs
\[
 D_f=\{c+r\omega:\omega\in\mathbb S^2,\ 0\le r<a_*+f(\omega)\},
 \qquad f\in C^\infty(\mathbb S^2;\mathbb R),\quad
 \|f\|_{C^0}<\delta,
\tag{C2}
\]
and all images \(D=\Phi(A)\) under smooth ambient diffeomorphisms with
\(\sup_x|\Phi(x)-x|<\delta\).
Thus the ordinary topology is relative \(C^0\) in the smooth radial-graph
class, or uniform ambient displacement in the ambient-diffeomorphism
class. The filled-core squeeze (C1) also permits other legal CB geometry.
No common complex-analytic width is imposed on either obstacle.

This is a structural subcase of the unchanged project problem, not
general CB uniqueness or a theorem for arbitrary convex known obstacles
away from this neighborhood. No new physical experiment is used, and
no uniform neighborhood in frequency or radius is asserted.

# A known-reference C1 neighborhood excludes the prescribed exposed X geometry

Worker stage11n, continuation round20. Execution backend: PHAROS.
**AUTHOR_UNVERIFIED. This assignment authorizes a complete author proof only.
No fact_submit is made and no new fact is claimed.**

The asserted result is one complete geometric consumer, with constants fixed
before either actual obstacle. Its local input is the local proposition of
accepted fact 8608529be8cf69c6. Its changed physical consumer is proved
internally; neither that fact's physical statement nor ab6f20c968358530's
two-field statement is invoked with weakened assumptions.

## 1. Original physical setting

Fix \(k>0\) and \(d\in\mathbb S^2\), and retain exactly
\[
p(x)=e^{ikd\cdot x}.
\tag{S1}
\]
A legal CB obstacle \(C\) is a nonempty bounded open subset of
\(\mathbb R^3\) whose material is path connected, whose complete boundary
\(\Gamma_C=\partial C\) is compact, connected, embedded, one-sided and
\(C^\infty\), and whose complete exterior
\(G_C=\mathbb R^3\setminus\overline C\) is connected. Handles are allowed.

Write \(U_C=U_C[p]=p+s_C\) for its actual sound-soft total field:
it belongs locally to \(H^1\) up to the whole boundary, solves
\((\Delta+k^2)U_C=0\) in \(G_C\), and has zero trace on \(\Gamma_C\).
The scattered field \(s_C\) is outgoing: for \(\ell=|x|\),
\(s_C=O(\ell^{-1})\) and
\((\partial_\ell-ik)s_C=o(\ell^{-1})\), uniformly in direction.
The complete complex FF4 is
defined by
\[
s_C(t\theta)=\frac{e^{ikt}}{4\pi t}F_C(\theta;d,k)+O(t^{-2}),
\qquad\theta\in\mathbb S^2,\quad t\longrightarrow\infty .
\tag{S2}
\]
For an open set \(V\), the norm convention is
\(\|v\|_{H^1(V)}^2=\int_V(|v|^2+|\nabla v|^2)\,dx\).

## 2. Entire fixed local reference

Fix \(R_{\rm ref}>0\), \(o\in\mathbb R^3\), a unit vector \(a\), and a
positively oriented orthonormal frame \((e_1,e_2,a)\). Set
\[
x=o+\varrho(\cos\phi\,e_1+\sin\phi\,e_2)+za,\quad
\phi\in\mathbb R/(2\pi\mathbb Z),
\]
\[
c_1^0=o+\sqrt3 R_{\rm ref}a/2,\quad
c_2^0=o-\sqrt3 R_{\rm ref}a/2,\quad
b_j(x)=|x-c_j^0|^2-R_{\rm ref}^2,\quad
\Gamma^0=\{\varrho=R_{\rm ref}/2,\ z=0\}.
\]
For \(t>0\), let
\[
T_t=\{(\varrho-R_{\rm ref}/2)^2+z^2<t^2\}.
\]
Choose the same fixed \(0<t_0<t_b<R_{\rm ref}/16\) permitted in
the local proposition of fact 8608529be8cf69c6, and fix either sign
\(\sigma_j\in\{-1,1\}\) for each \(j=1,2\). Put
\[
\Omega_j^t=T_t\cap\{\sigma_j b_j>0\},\quad
\Sigma_j^t=T_t\cap\{b_j=0\},\quad
\mathcal O^t=\Omega_1^t\cap\Omega_2^t.
\tag{S3}
\]
These are the full-circle tube, whole bands and whole own sides;
their meridian sides and overlap are connected. Fix a nonempty
bounded Lipschitz open set \(W\) with
\(\overline W\subset\mathcal O^{t_0}\). This is the original fixed
physical observation set, not a set transported with the obstacle.

Retain the complete fixed operators
\[
K=(kR_{\rm ref})^2,\qquad
F_K=\{m\in\mathbb Z:K=3m^2+6n^2+36n+165/4
                       \text{ for some }n\in3\mathbb N_{>0}\},
\]
\[
Z=[a\times(x-o)]\cdot\nabla_x,\quad
P(t)=\prod_{m\in F_K}(t-im),\quad
Q(t)=\prod_{\substack{m>0\\m\in F_K}}\frac{t^2+m^2}{m^2}.
\tag{S4}
\]
The finite symmetric set \(F_K\), empty products, zero mode, and every
exceptional incidence are retained; \(P,Q\) are real and \(Q(0)=1\).
These operators always act in physical coordinates.

## 3. Fixed known body and independent moving maps

Fix one legal CB reference \(A_0\) compatible with the entire first
reference side and wall:
\[
\Omega_1^{t_b}\subset G_{A_0},\qquad
\Sigma_1^{t_b}\subset\partial A_0,
\tag{S5}
\]
with the displayed side its actual fluid side. Fix \(R_s>0\) such that
\(B_{R_s}(o)=\{x:|x-o|<R_s\}\) contains a neighborhood of
\(\overline{A_0}\cup\overline{T_{t_b}}\).

An ambient map \(\Psi:\mathbb R^3\to\mathbb R^3\) is a global smooth
diffeomorphism equal to the identity outside \(B_{R_s}(o)\). Its size is
\[
t_{\rm amb}(\Psi)=
 \sup_{\mathbb R^3}|\Psi-I|
 +\sup_{\mathbb R^3}\|D\Psi-I\|_{\rm op}.
\tag{S6}
\]
Set \(D=\Psi(A_0)\). A competitor \(B\) is any legal CB obstacle.

A separate common local map \(\Phi\) is a smooth diffeomorphism on a
neighborhood of \(\overline{T_{t_b}}\) onto its image. Its size is
\[
d_1(\Phi)=t_b^{-1}\sup_{\overline{T_{t_b}}}|\Phi-I|
                 +\sup_{\overline{T_{t_b}}}\|D\Phi-I\|_{\rm op}.
\tag{S7}
\]
It must carry both full local sides and bands into the actual pair:
\[
\Phi(\Omega_1^{t_b})\subset G_D,\quad
\Phi(\Sigma_1^{t_b})\subset\partial D,\qquad
\Phi(\Omega_2^{t_b})\subset G_B,\quad
\Phi(\Sigma_2^{t_b})\subset\partial B,
\tag{S8}
\]
with both displayed sides the corresponding actual fluid sides. If
\(E(D,B)\) denotes the unbounded connected component of \(G_D\cap G_B\),
require the genuine exposure condition
\[
\Phi(\mathcal O^{t_b})\cap E(D,B)\ne\varnothing .
\tag{S9}
\]
No relation \(\Phi=\Psi|_{T_{t_b}}\) is required.

## 4. Proposed theorem and scope

There exist \(\varepsilon_{\rm amb}>0\) and \(\delta_X>0\), depending
only on \(A_0\) and all the fixed data in Sections 1–3, such that every
choice of \(\Psi,B,\Phi\) satisfying (S6)–(S9) and
\[
t_{\rm amb}(\Psi)\le\varepsilon_{\rm amb},\qquad
d_1(\Phi)\le\delta_X
\tag{S10}
\]
obeys
\[
F_D(\,\cdot\,;d,k)\ne F_B(\,\cdot\,;d,k).
\tag{S11}
\]
This is inequality of the complete complex functions, not a claimed
difference in every observation direction.

In particular, the hypotheses contain no uniform norm, size,
reference proximity, curvature or corridor bound for \(B\). The proof
does not first confine a hypothetical matching \(B\). Its fixed
enclosing sphere contains all of \(D\); it can intersect or fail to
contain \(B\). All quantitative continuation, Green representation,
outgoing tails and comparison with the unit plane use \(U_D\) on
\(G_D\) only. The second field is used locally, with its individual
whole-side \(H^1\) membership and full zero trace.

The first physical \(H^1\) budget and the first buffered chain are
outputs of the fixed known-reference geometry, established before
the actual pair is selected. Neither is an additional norm hypothesis.
No condition on the components of \(\{U_{A_0}\ne0\}\), nonanalytic
wall point, spectral gap, absence of resonance or nonvanishing field
is imposed. Each obstacle and each map remains smooth; only the
neighborhood sizes are measured in \(C^1\).

This is a conditional exclusion for the prescribed full near-C046
exposed local configuration. It does not provide that local
configuration for arbitrary X, does not exclude all competitors
without (S8)–(S9), and does not prove general X, N, CB or SC uniqueness.

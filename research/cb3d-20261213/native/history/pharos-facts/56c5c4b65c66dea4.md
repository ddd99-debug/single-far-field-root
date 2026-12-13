---
fact_id: 56c5c4b65c66dea4
problem_id: cb-uniqueness-20261010t153933z
author: stage11n
predecessors: [8608529be8cf69c6, ab6f20c968358530, e069ec44db95bf21]
glossary_introduces: {}
external_refs: []
---

## statement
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

## proof
# Complete author proof: one known geometry, one chain, no confinement of the competitor

Worker stage11n, continuation round20. Execution backend: PHAROS.
**AUTHOR_UNVERIFIED. No native verification is authorized or made.**

Notation is that of STATEMENT.md. The proof below establishes the proposed
statement internally, subject to the native facts cited at their exact scope.
It is not an application of a previously accepted physical theorem after
deleting its hypotheses.

The only substantive native inputs are:
8608529be8cf69c6, its local proposition (6), (OS-P), (OS-Q);
ab6f20c968358530, the individual-field interior/propagation, full-kernel
and spherical DtN identities in its embedded G.P;
and e069ec44db95bf21, only equality on the unbounded common exterior.
Their physical exclusion statements retain their original hypotheses.

The independent forward argument in Section 2 reuses the completed
stage11n round19 proof, GM 0980325b7ca3aa84, Sections 6.1–6.3.
That author object is not a fact predecessor. Its exact text is included
as Appendix A, and the needed uniform-bound argument is given below with
its Wref-free hypotheses explicitly checked. The original method is the
fixed outgoing weak form and original-load perturbation of historical
C137, not a new claim about the whole C137 two-wall theorem.

## 1. Fix all physical geometry using the reference alone

Obtain \(\delta_{\rm loc}<1/4\) and the nondecreasing local moduli
\(\eta_P,\eta_Q\), tending to zero at zero, from the local proposition
of fact 8608529be8cf69c6 for exactly the local data in (S3)–(S4).
No actual field or competitor is involved in this choice.

Choose \(c_*\in W\), a unit vector \(e\), and a number \(b>R_s\).
Put \(c_b=o+be\). By (S5), \(c_*\in G_{A_0}\); also \(c_b\in G_{A_0}\).
A connected open subset of Euclidean space is polygonally connected:
the points reachable from \(c_*\) by a finite polygonal path form
a nonempty relatively open and relatively closed subset, since each
point has a ball contained in the open set. Thus choose one such
path \(\gamma:[0,1]\to G_{A_0}\) from \(c_*\) to \(c_b\). Its image
is compact, so
\[
h=\operatorname{dist}(\gamma([0,1]),\overline{A_0})>0.
\tag{1}
\]
Fix \(r>0\) sufficiently small that
\[
\overline{B_r(c_*)}\subset W,\qquad 34r<h,\qquad64r<b-R_s.
\tag{2}
\]
Choose a finite partition of this one fixed path such that its successive
image points \(c_0=c_*,c_1,\ldots,c_N=c_b\) have distances at most \(r\).
All these choices are made before \(D,B,\Psi,\Phi\).

Let \(R_T=\max_{\overline{T_{t_b}}}|x-o|\). Fix
\[
S>\max\{b,\ R_T+t_b,\ \max_{x\in\gamma([0,1])}|x-o|\},
\qquad L_1>S+32r.
\tag{3}
\]
Choose \(L_1\) with a positive margin, so its whole outer collar is
outside \(B_{R_s}(o)\). If \(d_1(\Phi)\le\delta_{\rm loc}<1/4\), the
entire \(\Phi(\Omega_1^{t_b})\) lies in \(B_S(o)\), regardless of the
relation between the two maps.

For any ambient \(\Psi\) with displacement at most \(h/2\), and every
fixed center \(c_l\),
\[
\operatorname{dist}(c_l,\overline{\Psi(A_0)})
 \ge \operatorname{dist}(c_l,\overline{A_0})
                       -\sup|\Psi-I|
 \ge h/2>17r.
\tag{4}
\]
Here \(\overline{\Psi(A_0)}=\Psi(\overline{A_0})\) since the map is a
homeomorphism; taking the infimum over this full compact set proves
the displayed distance estimate. These are fixed physical centers,
not centers transported with \(\Psi\) or \(\Phi\).

A global diffeomorphism equal to the identity outside \(B_{R_s}(o)\)
maps that ball to itself. If an interior point mapped to its complement,
the image point, already fixed, would have two preimages; apply the
same argument to the inverse for the other inclusion. Consequently
\[
\overline D=\Psi(\overline{A_0})\subset B_{R_s}(o)
\tag{5}
\]
for every permitted \(\Psi\). Smoothness, embedded one-sidedness,
material and boundary connectedness, and connected full exterior
are preserved by this ambient map.

Define the entire first norm region and baseline annulus by
\[
\mathcal K_1(D)=G_D\cap B_{S+32r}(o),\qquad
\mathcal C_b=\{b-32r<|x-o|<b+32r\}.
\tag{6}
\]
Equations (2)–(5), and the assumed first inclusion in (S8), give
\[
\Phi(\Omega_1^{t_b})\ \cup\ \mathcal C_b\
 \cup\bigcup_{l=0}^N B_{16r}(c_l)\subset\mathcal K_1(D).
\tag{7}
\]
In particular, the whole annulus lies outside all of \(D\). This
proof makes no claim that any set in (6)–(7) is fluid for \(B\).

## 2. Pay the first actual response budget with no reference nodal condition

This is the precise part of the round19 forward argument needed here;
Eulerian response differences, material-volume errors and its nodal-mask
consumer are not needed. The entire fixed first-body inverse is retained.

Use the reference exterior portion
\(O_0=B_{L_1}(o)\setminus\overline{A_0}\) and
\[
V_0^{\rm ext}=\{v\in H^1(O_0;\mathbb C):
                         \operatorname{Tr}_{\partial A_0}v=0\}.
\]
Its zero extension identifies it isometrically with the closed subspace
\[
V_0=\{v\in H^1(B_{L_1}(o);\mathbb C):v=0\text{ a.e. in }A_0\}.
\tag{8}
\]
The identification follows by equality of the two \(H^1\) traces at
a smooth interface and, conversely, zero extension of an exterior
zero-trace function in boundary charts. The outer trace
\(\gamma_{L_1}:V_0\to H^{1/2}(S_{L_1}(o))\) is free.

Let \(T=T_{k,L_1}\) be the exact outgoing exterior DtN map. In spherical
harmonics orthonormal for area on \(S_{L_1}(o)\), it has every multiplier
\[
t_\ell=k\frac{(h_\ell^{(1)})'(kL_1)}{h_\ell^{(1)}(kL_1)},
\qquad \ell=0,1,\ldots .
\tag{9}
\]
The all-mode calculation in fact ab6f20c968358530, G.P (44)–(49),
applies at any positive sphere radius. It proves boundedness
\(H^{1/2}\to H^{-1/2}\), \(\operatorname{Re}t_\ell<0\), and
\(\operatorname{Im}t_\ell>0\), with no uniform positive lower bound
on the imaginary parts asserted. For explicit scope, its finite radial
formula is
\[
h_\ell^{(1)}(t)=(-i)^{\ell+1}\frac{e^{it}}t
 \sum_{q=0}^{\ell}\frac{i^q(\ell+q)!}{q!(\ell-q)!(2t)^q}.
\]
Writing \(|t h_\ell^{(1)}(t)|^2=\sum_{q=0}^{\ell}c_{\ell q}t^{-2q}\),
one has \(c_{\ell0}=1\) and
\[
c_{\ell,q+1}
=\frac{(2q+1)(\ell-q)(\ell+q+1)}{2(q+1)}c_{\ell q}>0
\quad(q<\ell).
\]
The radial current is one, giving
\(\operatorname{Im}(h'/h)=1/|th|^2>0\) and
\(\operatorname{Re}(h'/h)\in[-(\ell+1)/t,-1/t]\).
Thus no radial denominator or angular mode is lost.

On (8) define the form and the unchanged physical load
\[
\begin{split}
a_0(v,w)&=\int_{B_{L_1}(o)}
      (\nabla v\cdot\nabla\overline w-k^2v\overline w)
       -\langle T\gamma_{L_1}v,\gamma_{L_1}w\rangle,\\
f_p(w)&=\langle(\partial_{\rm rad}-T)p,\gamma_{L_1}w\rangle .
\end{split}
\tag{10}
\]
The pairing is linear in its first argument and antilinear in its
second, so \(f_p\) lies in the continuous antidual \(V_0'\).
It is a fixed finite-norm functional.

For completeness the fixed inverse requires only the actual reference
geometry and connected exterior. Add \((k^2+1)\int v\overline w\) to
\(a_0\). By \(\operatorname{Re}t_\ell\le0\), the resulting bounded
form has real quadratic part at least \(\|v\|_{H^1}^2\), so it is
coercive and its operator is an isomorphism by the Hilbert-space
coercive-form theorem. Subtracting the mass term is a compact
perturbation, by the compact \(H^1(B_{L_1})\to L^2(B_{L_1})\)
embedding. Thus the operator \(\mathcal A_0:V_0\to V_0'\) of \(a_0\)
has Fredholm index zero. This coercive mass shift is an equivalent
version of the static-DtN decomposition written in round19 §6.1.

If \(a_0(v,w)=0\) for all \(w\in V_0\), set \(w=v\) and take imaginary
parts. The convergent sum with weights \(\operatorname{Im}t_\ell>0\)
forces \(\gamma_{L_1}v=0\). The weak equation also gives zero exterior
normal derivative there. Extend \(v\) by zero outside the sphere.
The matching traces and conormal traces make the extension a weak
homogeneous Helmholtz solution across the sphere on all \(G_{A_0}\).
Unique continuation from the exterior open set, on this connected
exterior, gives \(v=0\) there; it is zero in \(A_0\) by (8).
The kernel is zero and consequently
\[
M_0=\|\mathcal A_0^{-1}\|_{V_0'\to V_0}<\infty.
\tag{11}
\]
No information about zeros of \(U_{A_0}\), or about any interior
Dirichlet eigenvalue, entered this argument.

Let \(t=t_{\rm amb}(\Psi)\le1/2\), write
\(J=D\Psi\), \(j=\det J\), and \(A_\Psi=jJ^{-1}J^{-T}\).
The map preserves \(B_{L_1}(o)\) and is the identity on its whole
outer collar. The actual total field, extended by zero inside \(D\),
is denoted \(u_D\). The pullback \(v_\Psi=u_D\circ\Psi\) belongs to
the fixed space \(V_0\). Green's identity for the physical field,
with the inner test trace zero, and then change of variables give
\[
a_\Psi(v_\Psi,w)=f_p(w)\quad(w\in V_0),
\tag{12}
\]
\[
a_\Psi(v,w)=\int_{B_{L_1}(o)}
 (A_\Psi\nabla v\cdot\nabla\overline w-k^2jv\overline w)
       -\langle T\gamma_{L_1}v,\gamma_{L_1}w\rangle.
\tag{13}
\]
Indeed \(\nabla u_D(\Psi x)=J^{-T}\nabla v_\Psi(x)\), and the
physical test is \(w\circ\Psi^{-1}\). The outer collar is fixed, so
neither the outer measure, the DtN map nor \(f_p\) changes.
The relation is
\((\partial_{\rm rad}-T)U_D=(\partial_{\rm rad}-T)p\);
only \(U_D-p\) is outgoing. Thus (12) is the original coefficient-one
scattering problem, not a modified incident wave.

The determinant polynomial and
\(\|J^{-1}\|\le(1-t)^{-1}\),
\(\|J^{-1}-I\|\le t/(1-t)\) give a fixed \(C_a\ge1\) such that
\[
\|\mathcal A_\Psi-\mathcal A_0\|_{V_0\to V_0'}\le C_a t.
\tag{14}
\]
Only first derivatives of the map occur; no coefficient is
differentiated. If \(t\le(2M_0C_a)^{-1}\), the inverse Neumann
series on this fixed space yields
\[
\|\mathcal A_\Psi^{-1}\|\le2M_0,\qquad
\|v_\Psi\|_{H^1(B_{L_1})}\le2M_0\|f_p\|_{V_0'}.
\tag{15}
\]
This estimates actual responses for the whole ambient neighborhood
without assuming matching and without mentioning \(B\).

Finally \(u_D=v_\Psi\circ\Psi^{-1}\). For any \(f\in H^1(B_{L_1})\),
change of variables and the Sobolev chain rule give
\[
\|f\circ\Psi^{-1}\|_2^2\le(1+t)^3\|f\|_2^2,\qquad
\|\nabla(f\circ\Psi^{-1})\|_2^2
 \le(1-t)^{-2}(1+t)^3\|\nabla f\|_2^2.
\tag{16}
\]
For \(t\le1/2\) the composition norm is less than \(4\).
These are uniform boundedness estimates, with no assertion of
operator-norm convergence of composition to the identity.

Fix, now and before the pair,
\[
\varepsilon_{\rm amb}
=\min\{1/4,\ h/2,\ (2M_0C_a)^{-1}\}>0,\qquad
A_1=\max\{1,\ 8M_0\|f_p\|_{V_0'}\}.
\tag{17}
\]
For every permitted ambient map the first complete physical budget is
\[
\|U_D[p]\|_{H^1(\mathcal K_1(D))}
 \le\|u_D\|_{H^1(B_{L_1}(o))}\le A_1.
\tag{18}
\]
Equations (4), (7), (18) are independent outputs from the given
geometry. \(A_1\) is not defined as a supremum of unknown responses.
The only inverse norm in (17) belongs to the one fixed reference
problem, and its finiteness was proved in (11).

## 3. Equal data would enter exactly the accepted local proposition

Temporarily suppose \(F_D=F_B\) as complete complex functions.
Fact e069ec44db95bf21, Part 1, gives \(U_D=U_B\) on \(E(D,B)\).
The open set \(\Phi(\mathcal O^{t_b})\) is connected, lies in
\(G_D\cap G_B\), and meets that component by (S9). It therefore lies
entirely in \(E(D,B)\). Equality holds on the full mapped overlap,
and no hidden common-fluid component is used for this identification.

Each restricted field
\[
u_1=U_D|_{\Phi(\Omega_1^{t_b})},\qquad
u_2=U_B|_{\Phi(\Omega_2^{t_b})}
\]
belongs individually to \(H^1\) on its entire own side. For \(u_1\)
this follows from (7), (18). For \(u_2\), the closure of the bounded
mapped side is a compact subset of \(\overline{G_B}\). A finite
cover by interior regularity patches and actual smooth-boundary
\(H^1\) patches gives a finite integral. No constant from that
finite cover is used in any uniform estimate. Both fields solve
Euclidean Helmholtz on their full own sides and have their complete
zero-band traces by (S8).

For \(d_1(\Phi)\le\delta_{\rm loc}<1/4\), the coarser singular-value
bounds \([1/2,3/2]\) give
\[
\begin{split}
N_1^2&:=\|u_1\circ\Phi\|_{H^1(\Omega_1^{t_b})}^2\\
&=\int_{\Phi(\Omega_1^{t_b})}
 \frac{|u_1(y)|^2+
 |D\Phi(\Phi^{-1}y)^T\nabla u_1(y)|^2}
 {\det D\Phi(\Phi^{-1}y)}\,dy\\
&\le8\|u_1\|_2^2+18\|\nabla u_1\|_2^2
 \le18A_1^2.
\end{split}
\tag{19}
\]
The exact local proposition of fact 8608529be8cf69c6 applies. In
particular \(\overline W\) is in the physical overlap and
\[
\|P(Z)U_D\|_{H^1(W)}
 \le\sqrt{18}A_1\eta_P(d_1(\Phi)),
\tag{20}
\]
and one constant phase \(\beta\in\mathbb R/(\pi\mathbb Z)\) attains
\[
\|\operatorname{Im}(e^{-i\beta}Q(Z)U_D)\|_{H^1(W)}
 \le\sqrt{18}A_1\eta_Q(d_1(\Phi)).
\tag{21}
\]
The accepted local assertion includes \(N_1=0\), zero limiting
fields, all modes and both signs. Its normalization is restored
to the actual coefficient-one physical field in (19).
No normalization of \(p\) has occurred.

## 4. Quantitative tools and constants on the first exterior

We now prove the needed physical consumer on \(G_D\) only. The
individual estimates below are those in accepted ab6f20c968358530,
G.P (29), (35), (41)–(49). They are not its two-field exclusion
statement. Their domain and norm requirements are checked explicitly.

For \(z\in\mathbb R^4\), \(\zeta\in\mathbb S^3\), and a
three-dimensional multiindex \(\alpha\), set
\[
\mathcal P_1(z,\zeta)=\frac{1-|z|^2}{|\mathbb S^3||z-\zeta|^4},
\quad
c_\alpha=\sqrt{2|\mathbb S^3|}\,2^{|\alpha|+3/2}
 \max_{\zeta\in\mathbb S^3}
 |\partial_z^{(\alpha,0)}\mathcal P_1(0,\zeta)|,
\]
\[
E_q(k,t)=\sqrt2e^{kt}\sum_{|\alpha|\le q}
 c_\alpha t^{-|\alpha|-3/2},\quad
H=(2e^{8kr})^{3/2},\quad V_8=|B_{8r}(0)|.
\tag{22}
\]
For a Helmholtz solution \(v\) on a ball the interior estimate is
\[
\sum_{|\alpha|\le q}|\partial^\alpha v(c)|
 \le E_q(k,t)\|v\|_{L^2(B_t(c))}.
\tag{23}
\]
It follows by the harmonic lift \(e^{kz}v(x)\) in four dimensions,
the Poisson formula on a radius between \(t/2\) and \(t\), and
Cauchy–Schwarz; this is precisely G.P (27)–(29).

For a chain of centers with steps at most \(r\), suppose \(v\) solves
Helmholtz near every closed \(B_{8r}(c_l)\), its \(L^2\) norm there
is at most \(M\), and its initial \(B_r\) norm is at most \(M\tau\),
\(0\le\tau\le1\). Then
\[
\|v\|_{L^2(B_r(c_m))}\le HM\tau^{3^{-m}}.
\tag{24}
\]
To specify the full propagation used, the harmonic lift has squared
ball norm \(\sum_{n\ge0}a_ns^{2n+4}\), \(a_n\ge0\). Log convexity,
followed by the cylinder comparisons in the lift, gives
\(\|v\|_{B_{2r}}\le2e^{8kr}\|v\|_{B_r}^{1/3}\|v\|_{B_{8r}}^{2/3}\).
Since \(B_r(c_{l+1})\subset B_{2r}(c_l)\), iteration gives (24),
including \(\tau=0\) and \(m=0\). For at most \(J\) steps one can
replace \(3^{-m}\) by \(3^{-J}\). All harmonic degrees are retained.

For \(T=P,Q\), put \(m_T=\deg T\) and expand in physical derivatives
\[
T(Z)=\sum_{|\alpha|\le m_T}a_{T,\alpha}(x)\partial^\alpha,\qquad
A_T(B')=\sum_{|\alpha|\le m_T}\max_{|x-o|\le B'}|a_{T,\alpha}(x)|,
\]
\[
D_T=\max\{1,V_8^{1/2}A_T(S+8r)E_{m_T}(k,4r)\}.
\tag{25}
\]
The antisymmetric derivative matrix of \(a\times(x-o)\) gives
\([\Delta,Z]=0\); its coefficients have zero Laplacian. Thus
\(T(Z)U_D\) solves Helmholtz throughout \(G_D\). This is a local
differential identity and does not require an entire rotation
orbit to stay in the fluid.

For any original chain center or any center on \(S_b(o)\), every
\(B_{4r}(x)\), \(x\in B_{8r}(c)\), lies inside its \(B_{16r}\)
buffer. In the sphere case that buffer lies in \(\mathcal C_b\).
Applying (23) and (18) gives
\[
\|T(Z)U_D\|_{L^2(B_{8r}(c))}\le D_T A_1.
\tag{26}
\]
The same bound holds for its real or imaginary part after one
constant rotation in phase.

For the full first scattered Cauchy data use
\[
\rho=b-24r,\qquad r_*=b-16r,\qquad
C_{\rm cau}=2(4\pi\rho^2)^{1/2}[E_1(k,4r)+1+k].
\tag{27}
\]
Every \(B_{4r}(y)\), \(y\in S_\rho(o)\), lies in the baseline
annulus. Subtract \(p\) in (23), using \(|p|=1\), \(|\nabla p|=k\)
and \(A_1\ge1\), to obtain, with the outward radial normal \(\nu_y\),
\[
f=s_D|_{S_\rho},\quad g=\partial_{\nu_y}s_D|_{S_\rho},\qquad
\|f\|_2+\|g\|_2\le C_{\rm cau}A_1.
\tag{28}
\]
The normal derivative is paid by the interior PDE estimate,
not by an unsupported normal-trace estimate for arbitrary \(H^1\) data.

Crucially \(\rho>R_s\), so \(S_\rho\) encloses every part of \(D\).
The actual \(s_D\) solves Helmholtz in the entire region exterior
to that sphere even if this region intersects material of \(B\).
Green's identity for this one outgoing field yields the full formula
\[
s_D(x)=\int_{S_\rho(o)}
 [f(y)\partial_{\nu_y}\mathcal G_k(x-y)
       -g(y)\mathcal G_k(x-y)]\,dS_y,\qquad
\mathcal G_k(z)=\frac{e^{ik|z|}}{4\pi|z|}.
\tag{29}
\]
On an outer sphere of radius \(M\) the paired integrand is
\(s_D(\partial_M-ik)\mathcal G_k
-\mathcal G_k(\partial_M-ik)s_D
=O(M^{-3})+o(M^{-2})\), whose integral tends to zero.
Both full Cauchy densities are retained; no local patch replaces
the field or its original sources.

For \(\xi=y-o\), \(\theta\in\mathbb S^2\),
\(0\le t\le r_*^{-1}\), define the known kernel
\[
g_*(t,\theta,y)=(1-2t\theta\cdot\xi+t^2|\xi|^2)^{1/2},\quad
\mathcal A(t,\theta,y)=\frac1{4\pi g_*}
 \exp\!\left(ik\frac{-2\theta\cdot\xi+t|\xi|^2}{g_*+1}\right).
\]
Let \(Z_y=[a\times(y-o)]\cdot\nabla_y\), extend \(\nu_y\) radially
near \(S_\rho\), and set
\[
G_T=\max_{\substack{0\le t\le r_*^{-1}\\\theta\in\mathbb S^2}}
 \left(\|T(-Z_y)\mathcal A(t,\theta,\cdot)\|_{L^2(S_\rho)}
 +\|T(-Z_y)\partial_{\nu_y}\mathcal A(t,\theta,\cdot)\|_{L^2(S_\rho)}
 \right),\qquad T_T=C_{\rm cau}G_T.
\tag{30}
\]
Here \(g_*\ge1-\rho/r_*>0\), so these maxima, including \(t=0\),
are finite and depend on fixed kernels only. Simultaneous rotations
give \(Z_x\mathcal G_k=-Z_y\mathcal G_k\), and \(Z_y\) commutes with
the radial derivative. Rationalizing the distance gives
\(\ell e^{-ik\ell}\mathcal G_k(o+\ell\theta-y)
=\mathcal A(\ell^{-1},\theta,y)\).
Differentiate (29) on its kernel and apply (28):
\[
|T(Z)s_D(x)|\le\frac{T_T A_1}{|x-o|}
                    \quad(|x-o|\ge r_*).
\tag{31}
\]
The same formula gives \(T(Z)s_D=e^{ik\ell}\ell^{-1}
a_T(\ell^{-1},\theta)\) with smooth \(a_T\) down to zero, hence
\((\partial_\ell-ik)T(Z)s_D=O(\ell^{-2})\).
Thus (31) supplies full outgoing behavior as well as the tail.
No enlarged forward norm region is required.

On \(S_b(o)\), use the complete outgoing DtN operator
\(\Lambda_b^{\rm out}\), with every multiplier
\[
\lambda_\ell=k\frac{(h_\ell^{(1)})'(kb)}{h_\ell^{(1)}(kb)}.
\]
If the harmonics are orthonormal for area, the trace norms are
\[
\|f\|_{H^s(S_b)}^2=
 \sum_{\ell,m}(1+\ell(\ell+1)/b^2)^s|f_{\ell m}|^2.
\tag{32}
\]
The calculation already recalled in (9) gives
\[
\operatorname{Im}\lambda_\ell>0,\qquad
|\lambda_\ell|\le(k+1+b^{-1})
       \sqrt{1+\ell(\ell+1)/b^2},\qquad
C_\Lambda:=k+1+b^{-1}.
\tag{33}
\]
For every smooth outgoing field outside the sphere its full normal
trace equals \(\Lambda_b^{\rm out}\) applied to its trace:
the full angular expansion has outgoing Hankel radial factors,
and Sommerfeld excludes the incoming factor in every degree.
Equation (31) paid exactly this outgoing requirement for \(T(Z)s_D\).

## 5. The P branch with the single fixed chain

If \(d\not\parallel a\), write \(Zp=\ell_1p\), where
\(\ell_1=ik[a\times(x-o)]\cdot d\) is a nonzero linear polynomial.
For \(Z^qp=R_qp\), the recursion
\(R_{q+1}=ZR_q+\ell_1R_q\) shows that the highest homogeneous
term in the variable \(x-o\) is \(\ell_1^q\). Since \(P\) is monic,
\(P(Z)p\ne0\).
This includes \(P=1\). If \(d\parallel a\), then \(Zp=0\),
so \(P(Z)p=P(0)p\), nonzero exactly when \(0\notin F_K\);
also \(Q(Z)p=p\).

In every case \(P(Z)p\ne0\), define
\[
\mathcal B_bv=\partial_{\rm rad}v|_{S_b}
                    -\Lambda_b^{\rm out}(v|_{S_b}),\qquad
b_P=\|\mathcal B_b(P(Z)p)\|_{H^{-1/2}(S_b)}.
\tag{34}
\]
One has \(b_P>0\). Otherwise the entire regular Helmholtz field
\(P(Z)p\) has Dirichlet and Neumann data \(f_{\rm inc},g_{\rm inc}\) with
\(g_{\rm inc}=\Lambda_b^{\rm out}f_{\rm inc}\). Interior Green's identity
makes \(\langle g_{\rm inc},f_{\rm inc}\rangle\) real, whereas (33) makes
its imaginary part a sum of strictly positive weights times
\(|(f_{\rm inc})_{\ell m}|^2\).
Thus all coefficients vanish and both Cauchy data vanish. Interior
Green representation then makes this entire field zero in the ball,
and hence everywhere, a contradiction. This uses strict positivity
mode by mode and no nonexistent uniform positive spectral lower bound.

Set
\[
N_0=N+\lceil\pi b/r\rceil+2,\quad\theta_0=3^{-N_0},\qquad
C_P=\max\{1,(4\pi b^2)^{1/2}
                (1+C_\Lambda)E_1(k,r)HD_P\}.
\tag{35}
\]
Suppose \(w=P(Z)U_D\) has \(\|w\|_{H^1(W)}\le\varepsilon_P\)
and put \(\tau_P=\min\{\varepsilon_P/A_1,1\}\).
Its initial \(B_r(c_*)\) norm is at most \(D_PA_1\tau_P\),
using the observation when \(\varepsilon_P\le A_1\), and (26)
otherwise.

For any \(x\in S_b(o)\), append to the fixed first chain a shorter
great-circle arc from \(c_b\) to \(x\), divided into steps at most
\(r\). There are at most \(N_0\) steps in all. All added buffers
lie in the complete baseline annulus, so (26) applies to them.
Equations (24), (23) yield
\[
|w(x)|+|\nabla w(x)|
 \le E_1(k,r)HD_PA_1\tau_P^{\theta_0}.
\tag{36}
\]
The full trace inequalities
\(\|f\|_{H^{1/2}}\le\|f\|_{H^1}\) and
\(\|g\|_{H^{-1/2}}\le\|g\|_2\), together with the surface
gradient bounded by the Cartesian gradient and (33), give
\[
\|\mathcal B_bw\|_{H^{-1/2}(S_b)}
 \le C_PA_1\tau_P^{\theta_0}.
\tag{37}
\]
The complete \(P(Z)s_D\) is outgoing by (31), so
\[
0<b_P=\|\mathcal B_bw\|_{H^{-1/2}}
                  \le C_PA_1\tau_P^{\theta_0}.
\tag{38}
\]
No value or derivative of \(U_B\) on this sphere has been used.

Fix
\[
\varepsilon_P^*
=A_1\min\left\{1,
             \left(\frac{b_P}{2C_PA_1}\right)^{1/\theta_0}\right\}>0.
\tag{39}
\]
If \(\varepsilon_P\le\varepsilon_P^*\), the upper bound in (38)
is at most \(b_P/2\). When the minimum equals one, this follows
from \(b_P\ge2C_PA_1\); otherwise it follows by substitution.
Both possibilities contradict (38), including zero observation.

## 6. The exceptional axial Q branch with the same phase everywhere

The remaining case is \(d\parallel a\) and \(0\in F_K\).
Choose the one attained phase \(\beta\) from (21), and on all \(G_D\)
set
\[
h_D=\operatorname{Im}(e^{-i\beta}Q(Z)U_D).
\tag{40}
\]
Because \(k,Q\) are real and \(\beta\) is a spatial constant,
\(h_D\) solves real Helmholtz on this whole first exterior.

For a center \(c\) with \(|c-o|\ge b\) and \(y\in B_{8r}(c)\),
one has \(|y-o|\ge b-8r>r_*\). Since \(Q(Z)p=p\), (31) gives
\[
|h_D(y)|\le1+|Q(Z)s_D(y)|
        \le \left(1+\frac{T_Q}{b-8r}\right)A_1.
\tag{41}
\]
All such balls and their \(16r\) buffers lie outside \(D\).
Define
\[
D_Q^{\rm ext}=V_8^{1/2}\left(1+\frac{T_Q}{b-8r}\right),\quad
M_Q=\max\{D_Q,D_Q^{\rm ext},1\},\quad
C_Q=\max\{1,E_0(k,r)HM_Q\}.
\tag{42}
\]
Then \(M_QA_1\) bounds the \(B_{8r}\) norm of \(h_D\) on the original
chain and on every added center outside \(S_b\), independent of its
radius. This is the paid exterior extension of the first budget,
not a new actual-field norm assumption.

For \(L\ge2b\) set
\[
\mathcal A_L=\{L<|x-o|<2L\},\quad
N_L=N_0+\lceil(2L-b)/r\rceil+2,\quad\theta_L=3^{-N_L}.
\tag{43}
\]
For \(x=o+\ell\theta\in\mathcal A_L\), append the shorter sphere
arc to \(o+b\theta\) and then the radial segment to \(x\).
Their lengths are at most \(\pi b\) and \(2L-b\), so the total
chain has at most \(N_L\) steps. All appended \(16r\) balls lie
outside \(B_{b-16r}(o)\), which contains \(D\), regardless of \(B\).

If \(\|h_D\|_{H^1(W)}\le\varepsilon_Q\), put
\(\tau_Q=\min\{\varepsilon_Q/A_1,1\}\).
The initial norm is at most \(M_QA_1\tau_Q\). By (24), (23),
\[
|h_D(x)|\le C_QA_1\tau_Q^{\theta_L}
                              \quad(x\in\mathcal A_L).
\tag{44}
\]
Write \(\|v\|_{{\rm av},\mathcal A_L}
=|\mathcal A_L|^{-1/2}\|v\|_{L^2(\mathcal A_L)}\).
The identical upper bound holds in this average norm.

For the same \(\beta\) as at \(W\), the actual unit plane gives
\[
h_D(x)=\sin(kd\cdot x-\beta)
             +\operatorname{Im}(e^{-i\beta}Q(Z)s_D(x)).
\tag{45}
\]
Using the complete tail (31) and the triangle inequality therefore gives
\[
b_{\rm ph}(L):=\min_{\gamma\bmod\pi}
 \|\sin(kd\cdot x-\gamma)\|_{{\rm av},\mathcal A_L}
 \le C_QA_1\tau_Q^{\theta_L}+\frac{T_QA_1}{L}.
\tag{46}
\]
The imaginary part of the scattered term is not asserted to be outgoing;
no DtN cancellation is applied to it.

The complete unit-plane lower bound is retained. Direct angular and
radial integration over the annulus of volume \(28\pi L^3/3\) gives
\[
|\mathcal A_L|^{-1}\int_{\mathcal A_L}e^{2ikd\cdot x}\,dx
=e^{2ikd\cdot o}J(2kL),\quad
J(t)=\frac{3[\sin(2t)-2t\cos(2t)-\sin t+t\cos t]}{7t^3}.
\]
Minimizing the sine-square identity over a constant phase gives
\(b_{\rm ph}(L)^2=(1-|J(2kL)|)/2\).
For \(t\ge2\),
\[
|J(t)|\le(6+9t)/(7t^3)\le3/7<1/2.
\]
In particular
\[
b_{\rm ph}(L)\ge1/2\qquad(L\ge k^{-1}).
\tag{47}
\]
The translation phase \(e^{2ikd\cdot o}\) disappears only after
taking its modulus; the original incident phase has not been changed.

Fix, in this order,
\[
L_*=\max\{2b,k^{-1},8T_QA_1\},\quad
\theta_*=3^{-N_{L_*}},\quad
\varepsilon_Q^*=A_1(4C_QA_1)^{-1/\theta_*}>0.
\tag{48}
\]
The tail term of (46) is at most \(1/8\). If
\(\varepsilon_Q\le\varepsilon_Q^*\), its first term is at most
\(1/4\). Equations (46)–(47) would give \(1/2\le3/8\), a contradiction.
The original \(\beta\) is kept from (21) to (45). The use of
arbitrarily distant first-field balls in this argument was fully
paid by (31), (41), not by increasing the forward norm in (18).

## 7. Final threshold and the absence of competitor confinement

All geometry in (1)–(7), the ambient neighborhood and first response
budget in (17), and the constants in Sections 4–6 depend only on
the fixed data. They were selected before the actual \(D,B\).

In the \(P\) branch choose \(0<\delta_X\le\delta_{\rm loc}\) so that
\[
\sqrt{18}A_1\eta_P(\delta_X)\le\varepsilon_P^*.
\tag{49}
\]
In the exceptional axial branch first fix (48), and only then choose
\(0<\delta_X\le\delta_{\rm loc}\) so that
\[
\sqrt{18}A_1\eta_Q(\delta_X)\le\varepsilon_Q^*.
\tag{50}
\]
The convergence of the accepted local moduli makes these choices
possible. Their monotonicity covers every \(d_1(\Phi)\le\delta_X\).
Under equal data, Section 3 supplies the corresponding observation;
Section 5 or Section 6 contradicts it. This proves the proposed (S11)
at author level.

Here is the precise audit of every place a support bound might enter.

| Step | Actual object and domain | Support needed |
|---|---|---|
| Equality from complete FF4 | \(U_D=U_B\) on \(E(D,B)\), from e069 Part 1 | Only each obstacle's original boundedness. A qualitative sphere outside their union may depend on the pair; no constant from that proof is used here. |
| Local trace and observation | Both entire mapped sides and bands, equality on the genuinely exposed overlap | The fixed local map and the individual finite \(H^1\) membership of \(U_B\); no global ball or norm for \(B\). |
| First buffered chain | \(T(Z)U_D\), or \(h_D\), on \(G_D\) | Clearance from \(\overline D\) only, supplied by (4). |
| Fixed forward inverse | The entire original \(U_D[p]\) on \(G_D\cap B_{L_1}(o)\) | \(D\subset B_{R_s}(o)\) and a fixed outer collar. \(B\) is absent. |
| Full Green formula | \(s_D\) outside \(S_\rho(o)\) | Every part of \(D\) inside \(S_\rho(o)\). |
| Full outgoing DtN | \(P(Z)s_D\) outside \(S_b(o)\) | \(D\) inside the source sphere, and (31); no \(U_B\) trace is evaluated. |
| Axial tail and appended balls | \(Q(Z)s_D\) and \(h_D\) on the first exterior | All of \(D\) below radius \(b-16r\). The balls may pass through material of \(B\). |
| Original-plane comparison | The first field at \(\mathcal A_{L_*}\) | No additional support hypothesis. |

In the entries concerning possible material of \(B\), the field is the
actual \(U_D\), physically defined there because that point is in \(G_D\).
No \(U_B\) is assigned to material, and no equality is extended into
hidden common fluid. Thus no confinement theorem or farthest-point
argument is used, and no coarse-tail radius for \(B\) is needed.
A single fixed final forward sphere suffices; the architecture card's
two-stage construction is needed only if a separate competitor-bound
consumer is used.

All sources of \(D\), including any common far material within it,
are included in its full inverse and in (29). No original wall,
actual hidden fluid or resonance mode is removed. The second original
wall remains in the complete local trace constraint; the proof never
substitutes freely prescribed densities for its field.

The ambient neighborhood fixes a reference topology. The local
near-C046 two-wall hypothesis is an independent geometric restriction
and is not produced by ambient closeness. The proof offers no
universal entry into that local class and no general CB uniqueness.

## Appendix A. Exact completed round19 forward text, internal provenance

The following block is verbatim PROOF.md lines 425–654 from
stage11n's completed N_ONE_SIDED_RESPONSE_TOPOLOGY author packet
(GM 0980325b7ca3aa84), full original proof SHA256
3b87b530be19786cf03fba96d5bc24b97ee044516dec96079f1e6879f8592423.
It is proof text, not an unverified theorem cited as a predecessor.
Its original equation numbers and references are scoped to that
original packet. In its notation, the ambient map \(\Phi\) is our
\(\Psi\), its \(\Psi\) is our \(\Psi^{-1}\), and its fixed outer
radius \(L\) is our \(L_1\), after translating the center to \(o\).
It has no use of Wref. The needed bounded-composition estimate,
fixed inverse and unchanged-load perturbation are reconstructed
under exactly the present hypotheses in Section 2 above; its
strong Eulerian convergence conclusion is not needed here.

<!-- BEGIN EXACT N19 FORWARD -->

### 6.1 The full fixed outgoing problem

On the prescribed ball let
\[
 H=H^1(B_L;\mathbb C),\qquad
 V_0=\{v\in H:v=0\text{ a.e. in }A_0\}.                   \tag{29}
\]
This is a closed subspace. For this smooth volume obstacle it is
exactly the space of zero extensions of exterior \(H^1\) functions
with zero trace on the complete inner wall. To check the correspondence,
the two traces of a whole-ball \(H^1\) function agree across a smooth
wall, so a material-side zero value gives the exterior zero trace.
Conversely a zero exterior trace allows zero extension across the
wall in local smooth charts, with the weak gradient extended by zero.
The outer trace \(\gamma:H\to H^{1/2}(S_L)\) is free; (29) is not
\(H^1_0(B_L\setminus\overline{A_0})\).

Let \(T_{k,L}:H^{1/2}(S_L)\to H^{-1/2}(S_L)\) be the exact outgoing
Dirichlet-to-Neumann map for the exterior of the ball, with normal
pointing out of the ball. The fixed form and original load are
\[
 \begin{split}
 a_{\rm id}(v,w)
 &=\int_{B_L}\left(\nabla v\cdot\nabla\overline w
                              -k^2v\overline w\right)
          -\langle T_{k,L}\gamma v,\gamma w\rangle,\\
 f_p(w)&=\langle\partial_r p-T_{k,L}(p|_{S_L}),\gamma w\rangle.
 \end{split}                                               \tag{30}
\]
The boundary pairing is linear in its first argument and antilinear
in its second. Thus \(f_p\) belongs to the continuous antidual \(V_0'\).

We recall the complete fixed-sphere facts used to prove invertibility,
also supplied in 788781237016f43a, proof Section 1.2, independently of
its capacity argument. In all spherical harmonic degrees
\(\ell=0,1,\ldots\) and all their orders, the DtN multiplier is
\[
 t_\ell=k\frac{(h_\ell^{(1)})'(kL)}{h_\ell^{(1)}(kL)}.
\]
Writing \(h_\ell^{(1)}=j_\ell+i y_\ell\), the real Wronskian
\(j_\ell y_\ell'-j_\ell' y_\ell=(kL)^{-2}\) at the argument \(kL\)
shows that no denominator vanishes and
\(\operatorname{Im}t_\ell=1/(kL^2|h_\ell^{(1)}(kL)|^2)>0\).
The fixed-argument large-degree expansion is
\(t_\ell=-(\ell+1)/L+O((\ell+1)^{-1})\).
It implies boundedness on the stated trace spaces. With \(T_{0,L}\)
having multipliers \(-(\ell+1)/L\), it also implies compactness of
\(T_{k,L}-T_{0,L}:H^{1/2}\to H^{-1/2}\), by truncating its diagonal
in the weighted harmonic norms. Every low mode is retained.

The form
\[
 b(v,w)=\int_{B_L}(\nabla v\cdot\nabla\overline w+v\overline w)
                    -\langle T_{0,L}\gamma v,\gamma w\rangle
\]
is bounded and coercive on \(H\), hence on \(V_0\), because the
boundary term has nonnegative real quadratic form. The difference
\(a_{\rm id}-b\) is compact: its volume term uses the compact
embedding into \(L^2(B_L)\), and its boundary term uses the compact
operator just described. Thus the operator
\(\mathcal A_{\rm id}:V_0\to V_0'\) of \(a_{\rm id}\) is Fredholm of
index zero.

If \(a_{\rm id}(v,w)=0\) for every \(w\in V_0\), taking \(w=v\) and
imaginary parts shows \(\operatorname{Im}\langle
T_{k,L}\gamma v,\gamma v\rangle=0\). The convergent harmonic sum has
strictly positive coefficients in each degree, so \(\gamma v=0\).
Its exact outgoing exterior extension is zero. The variational
identity gives the matching conormal on \(S_L\); extending by that
outgoing solution gives a weak homogeneous Helmholtz solution on
all connected \(G_0\). Unique continuation from the exterior of
the ball makes it zero on \(G_0\). Membership in \(V_0\) makes it
zero in \(A_0\), too. Hence the kernel is zero, and
\[
 \mathcal A_{\rm id}\text{ is invertible},\qquad
 M_0:=\|\mathcal A_{\rm id}^{-1}\|_{V_0'\to V_0}<\infty.    \tag{31}
\]
No interior or shell nonresonance enters this exterior argument.
There is no asserted positive lower bound uniform in \(\ell\) for
the imaginary DtN coefficients.

Green's identity for the actual reference field gives
\[
 a_{\rm id}(u_0,w)=f_p(w)\quad(w\in V_0).                  \tag{32}
\]
The same identity holds on the corresponding inner-zero space for
each admissible obstacle in \(B_R\). Its outer boundary relation is
\(\partial_r U-T_{k,L}\gamma U=\partial_r p-T_{k,L}\gamma p\).
It is \(U-p\) that extends outgoing. This exact relation identifies
the variational field with the actual total field for the unchanged
coefficient-one incident wave.

### 6.2 Pullback and uniform coefficient perturbation

Let \(\Phi\) be as in the statement, write \(\Psi=\Phi^{-1}\), and
temporarily suppose \(t=t(\Phi)<1/2\). Define, on the fixed ball,
\[
 J(x)=D\Phi(x),\qquad j(x)=\det J(x),\qquad
 A(x)=j(x)J(x)^{-1}J(x)^{-T}.                             \tag{33}
\]
The derivative closeness makes \(j>0\). Invertibility and identity
outside \(B_S\) imply \(\Phi(B_L)=B_L\): an interior point could not
map outside the ball, where its image is already its own preimage.
The map is the identity on an entire neighborhood of \(S_L\).

For small enough \(t\), the displacement bound and the positive
distance from \(\overline{A_0}\) to \(\mathbb R^3\setminus B_R\)
give \(\overline{\Phi(A_0)}\subset B_R\). The image \(D=\Phi(A_0)\)
is admissible. Smooth one-sided embedded walls and connected full
exteriors are preserved by a global diffeomorphism.

Set \(v_\Phi=u_D\circ\Phi\) on \(B_L\). This composition includes
the material zero extension, so \(v_\Phi\in V_0\).
Changing variables \(y=\Phi(x)\) in the full physical variational
identity gives
\[
 a_\Phi(v_\Phi,w)=f_p(w)\quad(w\in V_0),                   \tag{34}
\]
where
\[
 a_\Phi(v,w)
 =\int_{B_L}\bigl(A\nabla v\cdot\nabla\overline w
                         -k^2jv\overline w\bigr)
       -\langle T_{k,L}\gamma v,\gamma w\rangle.           \tag{35}
\]
Indeed \(\nabla_y u_D(\Phi x)=J^{-T}\nabla_x v_\Phi\).
The transformed test is \(w\circ\Psi\); on the outer collar it equals
\(w\). Thus neither the complete outer DtN operator, the surface
measure, nor \(f_p\) changes. There is no replacement by a load for
a freely chosen or rescaled incident field.

The finite-dimensional matrix inverse and determinant on
\(\|J-I\|_{\rm op}<1/2\) satisfy
\[
 \|A-I\|_\infty+\|j-1\|_\infty\le C t.
\]
For example, \(\|J^{-1}\|\le(1-t)^{-1}\) and
\(\|J^{-1}-I\|\le t/(1-t)\); the determinant polynomial and the
product in (33) give the displayed bound. Therefore
\[
 \|\mathcal A_\Phi-\mathcal A_{\rm id}\|_{V_0\to V_0'}
                  \le C_a t,                            \tag{36}
\]
with \(C_a\) fixed by \(k\) and the chosen norms. Only first
derivatives of \(\Phi\) occur. No coefficient is differentiated.

For \(M_0C_at<1\), the Neumann inverse on this one fixed space gives
\[
 \|\mathcal A_\Phi^{-1}\|
       \le \frac{M_0}{1-M_0C_at}.
\]
Subtracting (32) from (34) gives the exact equation
\(\mathcal A_\Phi(v_\Phi-u_0)
       =(\mathcal A_{\rm id}-\mathcal A_\Phi)u_0\), hence
\[
 \|v_\Phi-u_0\|_{H^1(B_L)}
 \le \frac{M_0C_a t}{1-M_0C_at}\|u_0\|_{H^1(B_L)}.        \tag{37}
\]
The right side is fixed-reference data times a prescribed map norm.
It is independent of any matching hypothesis or competitor.
This proves response continuity on the fixed reference domain, with
the actual physical outer condition retained.


### 6.3 Return to the physical coordinates, including the zero extension

Estimate (37) is not yet the Eulerian norm required in (1).
We provide that step explicitly. The inverse map obeys
\[
 \|\Psi-\mathrm{id}\|_\infty\le t,\qquad
 \|D\Psi-I\|_\infty\le t/(1-t).                            \tag{38}
\]
For the first inequality write \(x=\Phi(y)\), so
\(\Psi(x)-x=y-\Phi(y)\); the second follows from the inverse
matrix bound at \(y=\Psi(x)\).

Composition by \(\Psi\) is uniformly bounded on \(H^1(B_L)\) for
\(t<1/2\). In fact, change of variables and the Sobolev chain rule give
\[
 \begin{split}
 \|f\circ\Psi\|_2^2
    &=\int_{B_L}|f(y)|^2j(y)\,dy
       \le(1+t)^3\|f\|_2^2,\\
 \|\nabla(f\circ\Psi)\|_2^2
    &\le (1-t)^{-2}(1+t)^3\|\nabla f\|_2^2.
 \end{split}
\]
Thus one fixed \(C_{\rm comp}\) bounds the composition norms for all
these maps. The chain rule follows first for smooth functions and
then by approximation and these same estimates.

For each fixed \(f\in H^1(B_L)\), the compositions also converge
strongly to \(f\), uniformly over maps with \(t(\Phi)\to0\).
Here is the needed uniform argument. Take any smooth \(g\) on a
neighborhood of \(\overline{B_L}\). Such functions are dense in
\(H^1(B_L)\). For this fixed \(g\), the mean value theorem applied
to \(g\) and \(\nabla g\), followed by (38) and the chain rule, gives
\[
 \|g\circ\Psi-g\|_{H^1(B_L)}\le C_g t.
\]
The constant uses only this fixed smooth approximant and the ball;
it puts no bound on a second derivative of the map. Consequently
\[
 \|f\circ\Psi-f\|_{H^1(B_L)}
 \le(C_{\rm comp}+1)\|f-g\|_{H^1(B_L)}+C_g t.              \tag{39}
\]
First choose \(g\) so that the first term is small, then choose \(t\)
so that the second is small. This is fixed-vector strong continuity,
not convergence in operator norm of composition to the identity.

Apply (39) to the fixed zero-extended reference \(f=u_0\). Since
\(u_D=v_\Phi\circ\Psi\) on the entire ball, including \(D\),
\[
 \begin{split}
 \|u_D-u_0\|_{H^1(B_L)}
 &\le C_{\rm comp}\|v_\Phi-u_0\|_{H^1(B_L)}
                    +\|u_0\circ\Psi-u_0\|_{H^1(B_L)}\\
 &\le
 C_{\rm comp}\frac{M_0C_a t}{1-M_0C_at}\|u_0\|_{H^1(B_L)}
 +(C_{\rm comp}+1)\|u_0-g\|_{H^1(B_L)}+C_g t.             \tag{40}
 \end{split}
\]
All quantities on the last line are fixed-reference objects or
prescribed map bounds. For every \(\eta_H>0\), choose \(g\) and then
a positive \(t\)-threshold making this bound less than \(\eta_H\).
This proves exactly the field assertion in (4), uniformly over all
smooth maps satisfying that C1 threshold. Smoothness of the zero
extension across the reference wall was never assumed. The proof
does not claim an Eulerian Lipschitz rate from (37).


<!-- END EXACT N19 FORWARD -->

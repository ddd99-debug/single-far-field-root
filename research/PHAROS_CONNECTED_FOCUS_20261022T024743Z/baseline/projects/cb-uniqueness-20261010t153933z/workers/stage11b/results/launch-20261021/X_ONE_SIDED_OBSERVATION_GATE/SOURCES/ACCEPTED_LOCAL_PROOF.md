# Proof of the uniform local observation proposition

Worker stage11r2b; execution_backend: PHAROS.
**AUTHOR_UNVERIFIED.** This is the complete new author argument, not a
native verifier verdict. All notation and quantified assumptions are in
STATEMENT.md. The sole specialized mathematical input is the original
accepted C046/phase035 S(B), stated precisely in Section 1 below. We do not
re-prove its resonance calculation or use its global scattering conclusion.

## 1. The exact historical local input

C046/phase035 S(B) concerns the two spheres and a full rotation-invariant
tube from STATEMENT.md. For either choice of each one-sided region, it
assumes two complex Helmholtz solutions that are smooth up to their own
whole spherical bands, vanish on those bands, and have equal one-sided
ambient jets of EVERY order at EVERY point of the intersection circle.
It does not assume an incident field or radiation.

For each integer \(m\), take the actual full-circle Fourier coefficient
\[
f_{j,m}(\rho,z)=\frac1{2\pi}\int_0^{2\pi}
v_j(\rho,z,\phi)e^{-im\phi}\,d\phi .
\tag{6}
\]
The theorem says that \(f_{j,m}=0\) on the connected meridian side if
\(m\notin F_K\). Every nonzero allowed coefficient is a constant complex
multiple of a real function on that side. The fields are actual finite
Fourier sums. The set \(F_K\) and its all-positive-multiples-of-three
quantifier are exactly those in STATEMENT.md, not an approximate cutoff.

The source is the fixed historical commit
5afeef3da02a27edf671e3b35f90083fd504ec03,
research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_046/phase035/
native_phase_035/S.md, blob 25cfd8512a57e8899fa74316149257eeae89f856.
Its carrying proof is P.md, blob
87467922c2000da5f7e9c4e5d86c05cae75f31fc, in particular the boundary
finite-order lemma and Sections 1--4. The actual original response
3287677617ca12e199b6360f8fe6d8c2b86ae463 reports correct, zero critical
errors, and zero gaps for S(A)--(C). Section 6 of that proof identifies
the polynomials \(P,Q\). The original review run is
20260917T170524Z_e73f5c11d6f8.

The convergence proof below will establish each local hypothesis of S(B)
for its limiting pair. In particular we will not replace the all-order
jet condition by a claim about unsmoothed weak solutions.

## 2. Fixed-domain analytic ingredients and why they apply

We record the elementary Sobolev and elliptic facts used in the argument,
including their local proof mechanisms and the required domain hypotheses.
They are internal analytic steps, not additional proposed facts.

**Fixed-domain compactness and traces.** On a fixed bounded Lipschitz
domain, an \(H^1\)-bounded sequence has a weakly \(H^1\), strongly \(L^2\)
convergent subsequence. To obtain the strong assertion, cover the boundary
by finitely many Lipschitz graph charts, reflect through each graph, and
use a partition of unity. The graph reflection
\((y',y_3)\mapsto(y',2f(y')-y_3)\) and its inverse have bounded first
derivatives almost everywhere. The change-of-variables and chain-rule
estimates therefore give a bounded extension into \(H^1(\mathbb R^3)\),
with support in a common bounded set after a cutoff. Approximate each
extended function by its averages on cubes of side \(h\) in a fixed
enclosing cube. The cube Poincare estimate bounds the \(L^2\) error by
\(C h\) times the \(H^1\) bound. For each fixed \(h\) the averages lie in a
bounded subset of a finite-dimensional space. Taking subsequences at
\(h=2^{-l}\) proves the claimed compactness. Weak \(H^1\) subsequences
follow from the Hilbert-space bound.

On a smooth boundary patch there is a bounded linear trace map from
the local \(H^1\) space to \(L^2\) of the patch. Flattening the patch
reduces its estimate to the one-dimensional fundamental theorem and
Cauchy--Schwarz in the normal variable, integrated over the tangential
variables. Approximation defines the map on \(H^1\). Its kernel is a
closed linear subspace and hence is weakly closed. These observations
also show that a smooth diffeomorphism carries zero Sobolev trace on
one patch to zero trace on its preimage. One can exhaust an open wall
band by relatively compact patches; no condition at an artificial edge
is needed.

The fixed domains \(\Omega_j^{t_b}\) are bounded Lipschitz domains of
exactly this type. Indeed, in the meridian variables
\(s=\rho-R/2,z\), their wall equations are
\[
s^2+z^2+R(s\mp\sqrt3 z)=0.
\tag{7}
\]
For a sufficiently small disk centered at zero each is one smooth arc
through zero, and the two arcs meet transversely only at zero. On
\(s^2+z^2=t_b^2\), tangency of a wall arc to the disk circle would force
the vector \((R,\mp\sqrt3 R)\), of length \(2R\), to be parallel to
\((s,z)\). Its scalar product with \((s,z)\) is \(-t_b^2\) by (7);
this would give \(t_b=2R\), which is excluded. Thus the artificial
edges are transverse. The corresponding sides are connected and their
intersection is one connected meridian sector. Rotation through the
whole circle preserves these properties; \(\rho\) stays positive.

**Smoothness at a limiting zero wall.** Suppose an \(H^1\) function solves
\((\Delta+k^2)v=0\) on one side of a smooth wall and has zero trace
there. On any smaller chart away from other boundaries it is smooth up
to the wall. Here is the regularity mechanism used. Flattening the
smooth wall produces a uniformly elliptic divergence-form equation in
a half-box, with smooth coefficients and zero trace on its flat face.
Tangential difference quotients, tested against the corresponding
backward difference quotient of the cutoff times the forward
difference quotient, give all second derivatives with at least one
tangential derivative in \(L^2\). The elliptic coefficient of the
second normal derivative is bounded below; solving the equation for
that derivative supplies the remaining second derivative. The
commutators contain bounded derivatives of the fixed smooth
coefficients and lower derivatives already controlled. Repeating this
argument for tangential derivatives, then using the equation for the
successive normal derivatives, gives every finite \(H^s\) norm on
smaller half-boxes. Sobolev embedding gives one-sided \(C^\infty\)
regularity. Tests touching the flat face are legitimate by density of
zero-trace tests supported away from the other faces.

We use this argument only for the LIMITING spherical walls. Constants
for high derivatives of the perturbed walls are neither needed nor
asserted.

**Interior estimates in fixed physical coordinates.** If
\(\overline V\subset V'\) are fixed bounded interior regions and
\((\Delta+k^2)h=0\) on a neighborhood of \(\overline{V'}\), then for
every fixed integer \(q\ge0\),
\[
\|h\|_{H^q(V)}\le C_{q,V,V',k}\|h\|_{L^2(V')}.
\tag{8}
\]
The same statement holds when \(V'\) is an open interior region and
the buffer between \(\overline V\) and its complement is positive.
To see the estimate, testing the weak equation against
\(\eta^2\overline h\), taking real parts, and absorbing the cross term
gives
\[
\|\eta\nabla h\|_2^2
\le C_{k,\eta}\|h\|_{L^2(\operatorname{supp}\eta)}^2.
\tag{9}
\]
For nested cutoffs the identity
\[
(1-\Delta)(\chi h)
=(1+k^2)\chi h-2\nabla\chi\cdot\nabla h-(\Delta\chi)h
\tag{10}
\]
and the Fourier multiplier \((1+|\xi|^2)^{-1}\) give two derivatives
from the regularity of the right-hand side. Starting with (9), and
using successively smaller cutoffs, proves (8) for every finite \(q\).
Extension by zero of the cutoff expression is legitimate because its
support is interior. Sobolev embedding, or the Cauchy--Schwarz estimate
for the Fourier integral of its derivatives, also gives
\[
\|h\|_{C^l(\overline V)}
\le C_{l,V,V',k}\|h\|_{L^2(V')}
\quad(l=0,1,\ldots).
\tag{11}
\]
For example \(H^{l+2}\) controls the bounded continuous derivatives
through order \(l\) in dimension three. These constants concern only
fixed physical interior buffers. They contain no derivatives of a
moving wall or moving map.

## 3. Uniform geometry, legitimate pullback, and physical buffers

Take \(\delta_*<1/4\), decreasing it below as required by the fixed
observation buffers. For \(d_1(\Phi)\le\delta_*\), every singular value
of \(D\Phi\) lies between \(1-\delta_*\) and \(1+\delta_*\). Its
determinant \(J_\Phi\) is positive. Both \(J_\Phi\) and its inverse
are uniformly bounded, as are \(D\Phi\) and its inverse.

For \(v_j=u_j\circ\Phi\), the chain rule and change of variables give
\[
\nabla_xv_j=D\Phi(x)^T(\nabla_yu_j)(\Phi(x)),
\tag{12}
\]
and hence a constant \(C_0\), independent of the permitted map, such that
\[
C_0^{-1}\|v_j\|_{H^1(\Omega_j^{t_b})}
\le \|u_j\|_{H^1(\Omega_{j,\Phi})}
\le C_0\|v_j\|_{H^1(\Omega_j^{t_b})}.
\tag{13}
\]
The constants need only the first derivative and determinant bounds.

The EXACT pullback equation is
\[
\int_{\Omega_j^{t_b}}
A_\Phi\nabla v_j\cdot\nabla\overline\psi
-k^2J_\Phi v_j\overline\psi=0,
\quad \psi\in C_c^\infty(\Omega_j^{t_b}),
\tag{14}
\]
where
\[
A_\Phi=J_\Phi D\Phi^{-1}D\Phi^{-T}.
\tag{15}
\]
The inverses in (15) are matrix inverses of \(D\Phi(x)\) at the same
reference point \(x\). Equation (14) follows by using
\(\psi\circ\Phi^{-1}\) as the physical test. It is not the Euclidean
Helmholtz equation for \(v_j\). If \(d_1(\Phi_\nu)\to0\), then
\[
\|A_{\Phi_\nu}-I\|_\infty+
\|J_{\Phi_\nu}-1\|_\infty\longrightarrow0.
\tag{16}
\]

Choose fixed open sets with positive buffers,
\[
\overline W\subset V_0,\quad
\overline{V_0}\subset V_1,\quad
\overline{V_1}\subset V_2,\quad
\overline{V_2}\subset\mathcal O^{t_0}.
\tag{17}
\]
They can, for instance, be finite unions of small balls with further
open neighborhoods between the displayed compact sets. All are bounded.
Their definition is made once for the fixed reference, not for a field.

For every sufficiently small \(\delta_*\), all of
\(\overline{V_2}\) lies in each ACTUAL domain
\(\Phi(\Omega_j^{t_b})\). A direct proof avoids any unproved set
identification. Write \(\Phi=I+h\), let \(y\in\overline{V_2}\), and
let \(b=\|h\|_\infty\le t_b\delta_*\). The closed ball
\(\overline{B(y,2b)}\) lies in both reference sides when \(b>0\) and
\(2b\) is smaller than their fixed distance from \(\overline{V_2}\).
The map \(x\mapsto y-h(x)\) maps this ball into itself and is a
contraction, since \(\|Dh\|<1/4\) and the whole segment between two
points stays in this ball. Its fixed point satisfies \(\Phi(x)=y\)
and belongs to both reference sides. If \(b=0\), inclusion is the
identity-map assertion. This proves the inclusion uniformly.

By further reducing \(\delta_*\), also
\(\Phi(\overline{V_0})\subset V_1\), and the segment from each
\(x\in\overline{V_0}\) to \(\Phi(x)\) lies in \(V_1\). Only displacement
and fixed buffer distances enter this reduction.

The map is common and injective, so
\[
\Phi(\Omega_1^{t_b})\cap\Phi(\Omega_2^{t_b})
=\Phi(\mathcal O^{t_b})
\tag{18}
\]
exactly. Consequently
\[
v_1=v_2\text{ on }\mathcal O^{t_b},\qquad
\operatorname{Tr}_{\Sigma_j^{t_b}}v_j=0.
\tag{19}
\]
No field is pulled across its own wall or into common material. The
first identity is a statement about the whole pulled-back overlap.

## 4. Compactness of the entire normalized pair and its boundary limit

Consider any sequence of permitted maps and complete pairs with
\[
d_1(\Phi_\nu)\longrightarrow0,\qquad
\|v_{1,\nu}\|_{H^1(\Omega_1^{t_b})}
+\|v_{2,\nu}\|_{H^1(\Omega_2^{t_b})}\le1,
\quad v_{j,\nu}=u_{j,\nu}\circ\Phi_\nu.
\tag{20}
\]
Apply the fixed-domain compactness from Section 2 to both sequences
and take a common subsequence. There are \(v_j\in H^1(\Omega_j^{t_b})\)
such that
\[
v_{j,\nu}\rightharpoonup v_j\text{ in }H^1,\qquad
v_{j,\nu}\longrightarrow v_j\text{ in }L^2.
\tag{21}
\]
Weak lower semicontinuity gives
\(\|v_1\|_{H^1}+\|v_2\|_{H^1}\le1\). There is no positive lower bound
on either limiting norm.

Use (16) and (21) in (14). For a fixed test function, the contribution
of \(A_{\Phi_\nu}-I\) tends to zero by the uniform \(H^1\) bound, the
remaining gradient term passes by weak convergence, and the mass term
passes by strong \(L^2\) convergence and \(J_{\Phi_\nu}\to1\).
Thus
\[
(\Delta+k^2)v_j=0\text{ on }\Omega_j^{t_b}.
\tag{22}
\]

Each \(v_{j,\nu}\) has zero trace on the same reference band by (19).
The weak closedness of the zero-trace subspace, applied on every
relatively compact wall patch, gives
\[
\operatorname{Tr}_{\Sigma_j^{t_b}}v_j=0.
\tag{23}
\]
By (19), the difference \(v_{1,\nu}-v_{2,\nu}\) is zero on
\(\mathcal O^{t_b}\). Restricting the two strong \(L^2\) convergences
in (21) proves
\[
v_1=v_2\quad\text{on }\mathcal O^{t_b}.
\tag{24}
\]
These steps use both full-side norms and both full-band zero traces.
No agreement on only a shrinking overlap is being substituted.

The boundary regularity argument of Section 2 applied to (22)--(23)
makes \(v_j\) smooth up to \(\Sigma_j^{t_0}\); the artificial edges
are a positive distance away. Its interior representative is smooth
as well. The common overlap in (24) approaches EVERY point of
\(\Gamma\): the two reference wall arcs are transverse, and each
chosen pair of strict sides contains a meridian sector with vertex
at their intersection. For a point \(x_0\in\Gamma\) and any Cartesian
multiindex \(\alpha\), take a sequence in this open overlap tending
to \(x_0\). Interior equality gives equality of the \(\alpha\)-th
derivatives along the sequence. Continuity of the respective
one-sided derivatives up to the walls gives
\[
\partial^\alpha v_1(x_0)=\partial^\alpha v_2(x_0).
\tag{25}
\]
This proves the full ambient-jet hypothesis, for all orders and the
whole circle. It is derived for the limit, not assumed to converge
from high boundary derivatives of the perturbed fields.

## 5. Exact observations of the limiting pair

Equations (22)--(25), smoothness, both bands, and the complete circle
verify all hypotheses of the historical local theorem in Section 1.
It gives the actual finite sum
\[
v_j(\rho,z,\phi)=\sum_{m\in F_K}f_{j,m}(\rho,z)e^{im\phi}.
\tag{26}
\]
Here \(Z=\partial_\phi\) on the reference tube. The all-mode statement
(26), rather than a truncated approximation, implies
\[
P(Z)v_j=0\quad\text{on }\Omega_j^{t_0}.
\tag{27}
\]
Also
\[
Q(Z)v_j=
\begin{cases}
f_{j,0},&0\in F_K,\\
0,&0\notin F_K.
\end{cases}
\tag{28}
\]
The allowed \(m=0\) coefficient, if nonzero, has a spatially constant
complex phase by the same local theorem. Therefore on \(W\) there
exists a constant \(\beta_0\in\mathbb R/(\pi\mathbb Z)\) for which
\[
\operatorname{Im}(e^{-i\beta_0}Q(Z)v_j)=0,\qquad j=1,2.
\tag{29}
\]
To use the SAME phase for both \(j\), observe that (24) and interior
smoothness give \(Q(Z)v_1=Q(Z)v_2\) on \(W\). A phase supplied for
the first field therefore works for the second there. If this common
function is zero, take \(\beta_0=0\).

When \(F_K=\varnothing\), (26) says both fields vanish, and \(P=Q=1\);
all of (27)--(29) hold. When \(0\notin F_K\), (28) vanishes even if
there are nonzero allowed modes, and again any phase works. No
division by a field, a mode amplitude, or a limiting norm occurs.
Different nonzero modes in (26) are allowed different phases: (29)
is a conclusion about \(Q(Z)v_j\), not about the entire unfiltered
field \(v_j\).

## 6. Strong convergence of the fixed high-order physical observations

The physical functions \(u_{j,\nu}\) are all defined on \(V_2\) for
large \(\nu\), by Section 3. Their physical \(H^1(V_2)\) norms are
uniformly bounded by (13) and (20). They solve the SAME constant
coefficient Helmholtz equation there. Thus (8)--(11) give, in
particular,
\[
\sup_{\nu,j}\|\nabla u_{j,\nu}\|_{L^\infty(V_1)}<\infty.
\tag{30}
\]
Every segment joining \(x\in V_0\) to \(\Phi_\nu(x)\) stays in \(V_1\).
Since \(v_{j,\nu}(x)=u_{j,\nu}(\Phi_\nu(x))\), the fundamental theorem
along that segment proves
\[
\|u_{j,\nu}-v_{j,\nu}\|_{L^2(V_0)}
\le |V_0|^{1/2}
 \|\nabla u_{j,\nu}\|_{L^\infty(V_1)}
 \|\Phi_\nu-I\|_{L^\infty(T_{t_b})}
\longrightarrow0.
\tag{31}
\]
Combine (21) and (31) to get \(u_{j,\nu}\to v_j\) in \(L^2(V_0)\).
Both terms now solve Euclidean Helmholtz on the fixed set \(V_0\).
Apply (8) to their difference and to the fixed buffer
\(\overline W\subset V_0\). It yields
\[
\|u_{j,\nu}-v_j\|_{H^D(W)}
\le C_D\|u_{j,\nu}-v_j\|_{L^2(V_0)}
\longrightarrow0.
\tag{32}
\]
This argument works for each prescribed finite derivative order.
It does not differentiate a pullback \(D\) times or assume a
uniform analytic radius near the moving walls.

A polynomial \(T(Z)\) of degree \(M\) is a differential operator of
order at most \(M\) whose coefficients are fixed smooth polynomials
in \(x-o\). The product rule on the bounded set \(W\) gives
\[
\|T(Z)h\|_{H^1(W)}\le C_{T,W}\|h\|_{H^{M+1}(W)}.
\tag{33}
\]
Taking \(T=P,Q\) in (33) and using (32) proves
\[
P(Z)u_{j,\nu}\to P(Z)v_j,\qquad
Q(Z)u_{j,\nu}\to Q(Z)v_j
\quad\text{strongly in }H^1(W).
\tag{34}
\]
The first limits vanish by (27). For the second use the ONE fixed
phase \(\beta_0\) of the limiting pair in (29). Taking imaginary
parts is a contraction on the underlying real \(H^1\) space, so
\[
\max_j\|\operatorname{Im}
(e^{-i\beta_0}Q(Z)u_{j,\nu})\|_{H^1(W)}\longrightarrow0.
\tag{35}
\]
This conclusion remains valid if the limiting pair, or just its
filtered component, is zero.

This is the reason \(r=1\) suffices for the stated observations:
first derivatives of the map control the weak equation and norm,
while all high-order estimates are made on fixed physical interior
sets for the original Euclidean PDE.

## 7. Uniform moduli, their convergence, and arbitrary amplitudes

For \(0\le\delta\le\delta_*\), let \(\mathcal A_\delta\) be the class
of ALL permitted maps and pairs with \(d_1(\Phi)\le\delta\) and
\(\mathcal N_\Phi\le1\). No mode or phase restriction is added.
For a member of this class set
\[
E_P=\max_j\|P(Z)u_j\|_{H^1(W)},\qquad
E_Q=\min_{\beta\in\mathbb R/(\pi\mathbb Z)}
\max_j\|\operatorname{Im}(e^{-i\beta}Q(Z)u_j)\|_{H^1(W)}.
\tag{36}
\]
The phase function is continuous and its norm has period \(\pi\);
minimization on the compact interval \([0,\pi]\) proves attainment.
The physical fields agree on a neighborhood of \(W\), so their
filtered observations agree there too; keeping the maximum makes
the pair formulation explicit.

The interior estimates (8), (13), and (33) give a common finite upper
bound for \(E_P,E_Q\), independent of the member of
\(\mathcal A_{\delta_*}\). Define
\[
\omega_P(\delta)=\sup_{\mathcal A_\delta}E_P,\qquad
\omega_Q(\delta)=\sup_{\mathcal A_\delta}E_Q.
\tag{37}
\]
The classes contain at least the zero pair for the identity map.
The functions are finite and nondecreasing. At \(\delta=0\) the
map is the identity on the tube. Boundary regularity, matching on
the overlap, and the argument of Sections 4--5 apply directly,
so both suprema are zero.

Here is the essential convergence proof. If
\(\omega_P(\delta)\not\to0\), there are an \(\epsilon>0\), a
sequence \(\delta_\nu\downarrow0\), and members of
\(\mathcal A_{\delta_\nu}\) with \(E_P\ge\epsilon\), after decreasing
\(\epsilon\) to accommodate approximation of the supremum.
Sections 4--6 furnish a subsequence with \(E_P\to0\), a
contradiction. If \(\omega_Q(\delta)\not\to0\), make the same
selection with \(E_Q\ge\epsilon\). For the subsequence, (35) gives
one candidate constant phase with defect tending to zero. The
minimum \(E_Q\) is no larger than that defect, a contradiction.
Thus both limits in (3) are proved. No modulus or positive power
rate was assumed in this contradiction.

For an unnormalized pair with \(N=\mathcal N_\Phi>0\), divide BOTH
fields by the positive real scalar \(N\). All domain, equation,
trace, and matching hypotheses persist and the new size is one.
The errors in (36) are homogeneous under this division, including
the phase minimum. Multiplying the unit estimates by \(N\) proves
(4)--(5). If \(N=0\), both \(H^1\) functions vanish and the same
inequalities hold. This permits all original complex amplitudes;
it does not select a real phase before taking a limit.

## 8. Coordinate and scope checks

The result observes \(P(Z)u_j\) and \(Q(Z)u_j\) at fixed PHYSICAL
points of \(W\). Inclusion of those points was proved by the
contraction argument, so no identification with unavailable
points is hidden. If observations instead need to be recorded as
\([P(Z)u_j]\circ\Phi\) or \([Q(Z)u_j]\circ\Phi\) on \(W\), the same
sequential proof still gives convergence in \(H^1(W)\): apply (32)
on a slightly larger fixed neighborhood and at sufficiently high
finite order to get \(C^2\) convergence of the filtered fields;
composition converges in \(H^1\) by \(\Phi\to I\) in \(C^1\) and
the first-order chain rule. The exact limits remain (27)--(29).
This optional observation convention also admits moduli by Section 7.

In contrast, no estimate for \(P(Z)(u_j\circ\Phi)\) is asserted
under only \(C^1\) control when high derivatives are present.
Those expressions differentiate the map repeatedly. They are
also not the fixed physical commuting operators needed by the
consumer. For the latter, writing \(Z=b(x)\cdot\nabla\), the
matrix \(\nabla b\) is skew symmetric and \(\Delta b=0\); therefore
\[
[\Delta,Z]h
=2\sum_{\ell,r}(\partial_\ell b_r)\partial_{\ell r}h=0.
\tag{38}
\]
Consequently \(P(Z)u_j\) and the real field
\(\operatorname{Im}(e^{-i\beta}Q(Z)u_j)\) solve Helmholtz on their
actual physical domains. A general pushed-forward tangential
operator does not have (38); no such replacement has been made.

Only the limiting pair was Fourier decomposed, on its complete
reference tube. Every perturbed field retained all angular
frequencies, both real components, both full sides, and all
contributions that might have produced that field. Compactness
was not obtained by deleting a tail. The proof imposes no global
bound, incident wave, or absence of resonance. Its exact new
conclusion is the local uniform observation proposition; the
independent original-p budgets are explicitly left in RESULT.md.

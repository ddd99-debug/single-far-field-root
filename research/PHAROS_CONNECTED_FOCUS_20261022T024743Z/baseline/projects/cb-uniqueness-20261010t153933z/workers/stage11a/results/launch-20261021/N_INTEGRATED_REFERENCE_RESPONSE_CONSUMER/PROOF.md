# Complete internal proof of the integrated theorem

Worker stage11a, continuation round20. Execution backend: PHAROS.
**AUTHOR_UNVERIFIED. No fact_submit is authorized or made.**

This proof establishes the theorem in STATEMENT.md as one conditional
object. The n19 response/C1 proposition (GM 0980325b7ca3aa84), b8 C142
bridge (GM 6805d74715ec3663), and a19 consumer (GM bc8c93b4005bab39)
are author-level sources. None is cited as a native predecessor;
the required mathematics is included here.

The direct native inputs are 4cd51a75ed22d09d part 1 and the hidden
decomposition of part 6; e069ec44db95bf21 parts 1–3;
9777c4cd61c4e2fd's first whole-outer-wall assertion in conclusion 1;
and 788781237016f43a at its unchanged T1/T2/T3 interfaces. The
standard static outgoing-form calculation also agrees with the
last fact's proof §1.2; no Mosco/capacity argument is used for part 0.

The proof order makes the logical separation explicit. Part F proves
the pure forward assertion for every admissible reference, with no
(W). Part R separately assumes (W) and proves the complete response
consumer, including confinement from the prescribed input ball,
hidden restrictions, original mass, full gradient, and complete
components. Part C contains all 509 lines of the b8 C142 bridge.
Part A applies these internal arguments and the unchanged accepted
capacity and wall results to the stated neighborhoods.

Equation numbers in Part F are the preserved n19 labels (29)–(42);
those in Part R are its labels (5)–(28). References within either
part are local unless a letter is given. Within the verbatim Part C,
all numbered sections and equations are its own; cite them as C §1,
C (1), and so on. Its local \(W,\Phi,B,S,A,Z,E,O\) retain their
original meanings and do not redefine the integrated theorem's
weak condition (W), ambient map, competitor, support radius, or
common exterior. Sesquilinear forms are linear in the first variable;
pairings stated without a conjugate are bilinear.

## Part F. Pure forward continuity without any nonzero-set hypothesis

Fix any smooth admissible \(A_0\), the actual original-\(p\) field
\(u_0\), and \(R<S<L\) as in part 0. In this part do not assume
(W), a matched pair, C142, sphere P1/P2, nonanalyticity, or any
interior/shell spectral gap. The following full argument is adapted
from n19 §6, whose original statement was inside a (W)-based context.
The present independent statement and proof are new explicit
interfaces, not a claim that n19 was already a W-free accepted theorem.

### F.1 The full fixed outgoing problem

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

### F.2 Pullback and uniform coefficient perturbation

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


### F.3 Return to the physical coordinates, including the zero extension

Estimate (37) is not yet the Eulerian norm required in (F0).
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
This proves exactly the field assertion in (F0), uniformly over all
smooth maps satisfying that C1 threshold. Smoothness of the zero
extension across the reference wall was never assumed. The proof
does not claim an Eulerian Lipschitz rate from (37).

### F.4 The material measure and the final thresholds

Let \(D=\Phi(A_0)\). If \(x\in D\setminus A_0\), write
\(x=\Phi(y)\) with \(y\in A_0\); then \(|x-y|\le t\) and the segment
from \(y\) to \(x\) meets \(\partial A_0\). If \(x\in A_0\setminus D\),
then \(y=\Psi(x)\notin A_0\), \(|x-y|\le t\), and the same segment
argument applies. Thus
\[
 D\triangle A_0
 \subset\{x:\operatorname{dist}(x,\partial A_0)\le t\}.    \tag{41}
\]
The fixed compact smooth wall has a tubular neighborhood. In its
normal coordinates the volume Jacobian is bounded on a sufficiently
small fixed tube; integrating over the wall and a normal interval of
length \(2t\) gives constants \(t_0,C_{A_0}>0\) with
\[
 |D\triangle A_0|\le C_{A_0}t\quad(0<t<t_0).              \tag{42}
\]
Only the fixed reference's tubular neighborhood is used.

Given \(\eta_H,\eta_V>0\), choose one \(\delta>0\) smaller than:
the fixed displacement margin ensuring \(\overline D\subset B_R\);
\(1/2\); \(t_0\); a Neumann margin such as
\(1/(2M_0C_a)\); the threshold supplied by (40) for \(\eta_H\);
and \(\eta_V/C_{A_0}\). Increasing \(C_a\) if necessary makes it
positive. Every map with \(t(\Phi)<\delta\) then satisfies (F0).
This proves the whole geometric continuity assertion, with no
small-capacity step.

### F.5 Audit of the assumptions and the universal forward quantifier

Every step F.1–F.4 has used only the hypotheses of part 0.
The space \(V_0\), its inner zero trace, and zero extension require
only the fixed smooth wall. The DtN calculation uses only \(k,L\)
and retains every spherical harmonic degree and order. The
homogeneous fixed inverse uses the connected *own exterior*
\(G_0\) and unique continuation of a homogeneous test solution;
it makes no assertion about components or zeros of \(U_0\).
The nonhomogeneous load is the same physical \(f_p\), independently
of any matching relation. Coefficient perturbation uses only
\(D\Phi-I\); composition uses only the first derivatives of the map
and a fixed smooth approximant of the single \(H^1\) function \(u_0\).
The volume bound uses the fixed reference wall's tube and displacement.
None of these steps calls (W), the complex zero set, or Part R.

For the prescribed \(\eta_H,\eta_V\), the finite choices in F.4 give
a positive \(\delta\) before \(\Phi\) is chosen. Estimate (40) is
uniform for all smooth maps with that \(C^1\) size: choose its
approximant \(g\) once from the fixed \(u_0,\eta_H\), then choose
the single map threshold. This is why no bound on \(D^2\Phi\)
and no operator-norm continuity of composition is needed.
Admissibility and inclusion in \(B_R\) were proved in F.2.
A global diffeomorphism also preserves path connectedness of the
material and connectedness of the full wall and full exterior.
Therefore legal CB references give legal CB images, with their
ambient diffeomorphism type preserved. This proves all of part 0.

## Part R. Independent weak-reference response consumer

Now add (W), fix \(L>R\), and consider the actual same-\(p\)
responses and material-volume inputs of (R1). Part F is not used
to prove this implication; it later provides a sufficient geometric
way to meet its inputs. All of the following response argument is
internal, adapted from n19 §§1–5. The mass/mask/full-gradient and
complete-component mechanisms belong to C043 phase032, with the
outgoing confinement also in phase031 and their positive-volume,
arbitrary-CB adaptation in accepted 788781. The accepted capacity
conclusion is never applied after a change of premise.

### R.1. Propagation from the prescribed ball and confinement

Choose once and for all radii
\[
 R<r_-<\rho<r_+<L.
\]
All constants in this section depend only on these fixed radii and on
\(k\), unless reference data are explicitly added. If \(C\) is an
admissible obstacle with \(\overline C\subset B_R\), the actual
\(s_C=u_C-p\) solves Helmholtz on the fixed annulus
\(B_L\setminus\overline{B_R}\) and is outgoing outside it.
Interior elliptic estimates on nested fixed annuli, followed by the
three-dimensional Sobolev embedding for an integer order at least
three, give
\[
 \|s_C\|_{C^0(S_\rho)}+\|\nabla s_C\|_{C^0(S_\rho)}
 \le C\|s_C\|_{H^1(B_L\setminus\overline{B_R})},
 \qquad S_\rho=\partial B_\rho.                            \tag{5}
\]
For completeness, localizing with finitely many fixed cutoffs in the
annulus gives the interior estimates
\(\|z\|_{H^{m+2}(A')}\le C_m\|z\|_{H^m(A)}\) for Helmholtz
solutions and fixed \(A'\Subset A\). Iteration starting from \(H^1\)
and restriction of the function and its full ambient gradient to
\(S_\rho\) gives (5), including the normal derivative.
No chart of \(\partial C\)
occurs in this estimate.

With \(\Phi_k(x)=e^{ik|x|}/(4\pi|x|)\) and \(\nu_y\) pointing out
of \(B_\rho\), the complete outgoing representation is
\[
 s_C(x)=\int_{S_\rho}
 \bigl[s_C(y)\partial_{\nu_y}\Phi_k(x-y)
             -\Phi_k(x-y)\partial_{\nu_y}s_C(y)\bigr]\,dS_y,
 \qquad |x|>\rho.                                         \tag{6}
\]
This is the exterior Green identity with the outgoing condition at
infinity; its sign uses the normal out of the ball, opposite to the
inner normal of the exterior integration region.

If \(\|u_C-u_0\|_{H^1(B_L)}<1\), (5) bounds both Cauchy data in (6)
by a number depending only on \(A_0,k,d,R,L\). For \(|x|\ge2\rho\),
both kernels in (6) are bounded by a constant times \(|x|^{-1}\).
Consequently there is one \(C_{\rm tail}<\infty\), chosen for this
whole response neighborhood before \(C\) or any competitor, such that
\[
 |s_C(x)|\le C_{\rm tail}/|x|\quad(|x|\ge2\rho).
\]
Fix
\[
 M>\max\{R,2\rho,2C_{\rm tail}\},\qquad
 T>\max\{L,M\}+1.                                        \tag{7}
\]
The coefficient-one incident field has \(|p|=1\), so
\[
 |U_C(x)|\ge\tfrac12\quad (|x|\ge M).                     \tag{8}
\]

We also need propagation of the error, not just a bound. If
\(z=s_C-s_{A_0}\), then \(z=u_C-u_0\) on the fixed outer annulus,
and \(z\) is an outgoing Helmholtz solution there and beyond. Applying
(5) to \(z\) bounds its full Cauchy data on \(S_\rho\) by
\(C\|u_C-u_0\|_{H^1(B_L)}\). Apply (6) to \(z\). For
\(r_+\le |x|\le T\), the kernels and their first x-derivatives are
uniformly bounded, since \(|x-y|\ge r_+-\rho>0\).
Integration over this fixed region, together with the given error on
\(B_L\), proves
\[
 \|u_C-u_0\|_{H^1(B_T)}
 \le C_T\|u_C-u_0\|_{H^1(B_L)}.                            \tag{9}
\]
The larger ball may contain both materials; its new portion outside
\(B_L\) is entirely fluid, and the smaller-ball norm already includes
the two materials. The same argument works for every fixed finite
\(T\). This is where using the actual outgoing responses, rather than
arbitrary approximating functions in \(H^1(B_L)\), is essential.

Now take any matched legal CB pair \((D,B)\) with
\(\overline D\subset B_R\) and \(\|u_D-u_0\|_{H^1(B_L)}<1\).
Fact e069ec44db95bf21, part 1, gives \(U_D=U_B\) on \(E=E(D,B)\).
Let \(r_*\) be the maximum of \(|x|\) on \(\overline B\).
If \(r_*\ge M\), choose a maximizing point \(x_*\in\partial B\).
The point is on the boundary because an interior ball would permit a
strictly larger radius. Since \(r_*>R\), \(x_*\) is in \(G_D\).
For every \(t>0\), \((1+t)x_*\) lies outside both closed obstacles;
the whole outward ray connects to infinity in their common fluid.
It is therefore in \(E\). Sending \(t\downarrow0\), smooth-wall
continuity and the actual zero trace of \(U_B\) imply
\(U_D(x_*)=0\), contradicting (8). Thus
\[
 \overline B\subset B_M.                                  \tag{10}
\]
The entire connected exterior of \(\overline{B_M}\) belongs to \(E\),
so, with \(\mathcal K=\mathbb R^3\setminus E\),
\[
 \mathcal K\subset\overline{B_M},\qquad
 \overline{O_D}\subset\overline{B_M}\Subset B_T.             \tag{11}
\]
This includes all hidden common fluid and all other filled portions.
There is no norm bound on \(U_B\) in (5)–(11).

### R.2. Complete one-sided restrictions and their original amplitude

If \(O_D\ne\varnothing\), fact 4cd51a75ed22d09d, part 1, gives
\[
 U_D|_{O_D}\ne0,\qquad U_D|_{O_D}\in H^1_0(O_D),\qquad
 \int_{O_D}\nabla U_D\cdot\nabla\overline\varphi
       =k^2\int_{O_D}U_D\overline\varphi
 \quad(\varphi\in H^1_0(O_D)).                             \tag{12}
\]
It applies to this complete filled open set even when its boundary is
rough or it has arbitrarily many components. Extend the restriction
by zero, using the definition of \(H^1_0\). Then
\[
 \begin{split}
 w_D&=\mathbf1_{O_D}u_D\in H^1_0(B_T),\qquad w_D\ne0,\\
 \nabla w_D&=\mathbf1_{O_D}\nabla u_D\quad\hbox{a.e.},\\
 \|\nabla w_D\|_2^2&=k^2\|w_D\|_2^2,
 \qquad\operatorname{supp}w_D\subset\overline{B_M}.
 \end{split}                                               \tag{13}
\]
The last equality tests (12) by the restriction itself. All norms here
are those of its original physical amplitude.

There is still an interface source. For every
\(\varphi\in C_c^\infty(\mathbb R^3)\), its full expression is
\[
 \langle(\Delta+k^2)w_D,\varphi\rangle
 =-\int_{O_D}\nabla U_D\cdot\nabla\varphi
     +k^2\int_{O_D}U_D\varphi.                             \tag{14}
\]
We do not set (14) to zero for unrestricted tests. No distribution at
a nodal set or at a material wall is removed.

To specify the hidden-fluid content, put
\(H=(G_D\cap G_B)\setminus\overline E\) and \(M_D=B\cap G_D\).
Up to null original walls, \(O_D=M_D\sqcup H\); its field on every
hidden component is its own \(U_D\). A portion of \(\partial B\)
interior to \(O_D\) is not excised as an artificial boundary.
If \(O_B\) and \(w_B\) are defined in the same way, equality of
the actual fields on \(E\) and the complete decomposition in
4cd51a75ed22d09d, part 6, imply
\[
 u_D-u_B=w_D-w_B\quad\hbox{a.e.}                           \tag{15}
\]
Indeed on \(E\) both sides vanish; on \(B\cap G_D\) only the
known-side field remains, and on \(D\cap G_B\) only its negative
counterpart remains. On every hidden common-fluid component both
sides are the difference of the two own fields, while on common
material both sides vanish. The remaining original walls are null.
This derives (15) without attributing it as a verbatim displayed
formula in the native statement.
The field used in the proof is \(w_D\), which in X need not be
\(u_D-u_B\). No estimate or convergence of the latter difference, of
\(u_B\), or of both physical wall sources is inferred from (13).

### R.3. Positive exterior mass in a hypothetical failing sequence

We prove that positive joint thresholds exclude \(O_D\ne\varnothing\).
If no such thresholds exist, for each positive integer \(n\) choose a
matched legal pair \((D_n,B_n)\) with
\[
 \overline{D_n}\subset B_R,\quad O_n:=O_{D_n}\ne\varnothing,
 \quad \|u_{D_n}-u_0\|_{H^1(B_L)}<1/n,
 \quad |D_n\triangle A_0|<1/n.                             \tag{16}
\]
After deleting finitely many indices, (7)–(11) give the same \(M,T\)
for all pairs. Set \(u_n=u_{D_n}\), \(\chi_n=\mathbf1_{O_n}\), and
\(w_n=\chi_nu_n\). In particular, (9) gives
\[
 u_n\longrightarrow u_0\quad\hbox{strongly in }H^1(B_T).     \tag{17}
\]

Let \(C_S\) be a fixed Sobolev constant in
\(\|v\|_6\le C_S\|\nabla v\|_2\) for compactly supported complex
\(H^1\) functions on \(\mathbb R^3\). By Hölder and (13),
\[
 \|w_n\|_2\le |O_n|^{1/3}\|w_n\|_6
        \le C_S k |O_n|^{1/3}\|w_n\|_2.
\]
The field is nonzero, so cancellation gives the amplitude-independent
support-volume bound
\[
 |O_n|\ge v_k:=(C_Sk)^{-3}>0.                              \tag{18}
\]
This cancellation does not replace the physical field by a normalized
eigenfunction.

The reference material has positive volume and \(u_0=0\) on it.
The relevant error is paid explicitly by
\[
 O_n\cap A_0\subset A_0\setminus\overline{D_n},\qquad
 |O_n\cap A_0|\le |D_n\triangle A_0|\longrightarrow0.       \tag{19}
\]
Write \(Q=B_T\setminus\overline{A_0}\) and
\(Z_0=\{x\in G_0:U_0(x)=0\}\). The actual \(U_0\) is nontrivial
and real analytic on connected \(G_0\). Nontriviality follows from
\(U_0=p+O(|x|^{-1})\) and \(|p|=1\). Analyticity can be seen by
applying harmonic analyticity to the real and imaginary parts of
\(e^{ks}U_0(x)\) on \(G_0\times\mathbb R_s\), since its
four-dimensional Laplacian is zero.

We record the zero-volume consequence without a regularity hypothesis
on \(Z_0\). The real analytic function \(h=|U_0|^2\) is nontrivial.
At any zero of \(h\), some derivative of positive finite order is
nonzero, since an infinite-order zero would give a zero neighborhood
and then identical vanishing on connected \(G_0\). If
\(\partial^\beta h\ne0\) is of minimal order there, choose
\(j\) with \(\beta_j>0\) and put \(\alpha=\beta-e_j\). Then
\(\partial^\alpha h=0\) and
\(\nabla\partial^\alpha h\ne0\) at that point. It follows that
\[
 Z_0\subset\bigcup_{\alpha\in\mathbb N_0^3}
 \{x\in G_0:\partial^\alpha h(x)=0,
                    \ \nabla\partial^\alpha h(x)\ne0\}.
\]
Every regular zero set on the right has a countable smooth-graph
cover by the implicit function theorem and hence has volume zero.
Thus \(|Z_0|=0\). This does not establish (W) and does not make a
possible interface distribution vanish.

Since \(Q\) has finite measure, there is \(a>0\) with
\[
 |\{x\in Q:|U_0(x)|<a\}|<v_k/4.
\]
By (19), for large \(n\), \(|O_n\cap A_0|<v_k/4\).
The smooth reference boundary has measure zero. From (18),
\[
 |O_n\cap Q\cap\{|U_0|\ge a\}|\ge v_k/2.
\]
Consequently (17) gives the original-amplitude lower bound
\[
 \|w_n\|_2
 \ge\|\chi_nu_0\|_2-\|u_n-u_0\|_{L^2(B_T)}
 \ge a\sqrt{v_k/2}-o(1).                                  \tag{20}
\]
This is positive mass in the reference exterior. No uniform lower
pointwise bound for the moving response near its wall is used.


### R.4. The full binary mask, entire gradient, and complete components

The identities (13) and convergence (17) bound \(w_n\) in \(H^1_0(B_T)\).
After taking one common subsequence, Rellich compactness gives
\[
 \begin{split}
 w_n&\rightharpoonup w\quad\hbox{in }H^1_0(B_T),\\
 w_n&\to w\quad\hbox{in }L^2(B_T)\hbox{ and a.e.},\\
 u_n&\to u_0\quad\hbox{a.e.}
 \end{split}                                               \tag{21}
\]
The supports of \(w_n\), hence of the zero extension of \(w\), lie in
\(\overline{B_M}\).

At almost every \(x\in Q\setminus Z_0\), the nonzero limit
\(u_n(x)\to U_0(x)\) permits division for all sufficiently large \(n\).
Thus
\[
 \chi_n(x)=\frac{w_n(x)}{u_n(x)}
       \longrightarrow \theta(x):=\frac{w(x)}{U_0(x)}
       \in\{0,1\}.                                       \tag{22}
\]
Define \(\theta=0\) on \(A_0\), its boundary, \(Z_0\), and outside
\(B_T\). The assignments on the two null sets are only measurable
representative choices, not trace conditions. In \(A_0\),
\(|w_n|\le |u_n|\) and (17) give \(w=0\). Since \(|Z_0|=0\),
dominated convergence on \(Q\), and then (19) on \(A_0\), prove
\[
 \chi_n\longrightarrow\theta\quad\hbox{in }L^1(B_T).        \tag{23}
\]
No division was performed in the material or on the complex zeros.

On all of \(Q\), the exact identity for the entire gradient is
\[
 \nabla w_n-\theta\nabla U_0
 =\chi_n(\nabla u_n-\nabla u_0)
        +(\chi_n-\theta)\nabla U_0.                        \tag{24}
\]
The first term tends to zero in \(L^2\) by (17). The squared modulus
of the second is dominated by \(4|\nabla U_0|^2\in L^1(Q)\) and
tends to zero almost everywhere by (22), apart from the null
\(Z_0\). It therefore tends to zero in \(L^2\).
In particular the fixed dominating function has zero integral on
\(Z_0\); every moving-field error near that set is already included
in the first term of (24). This uses volume-zero of \(Z_0\), not
capacity-zero or removability of a source supported there.

On \(A_0\), \(\nabla u_0=0\) almost everywhere and
\[
 \|\nabla w_n\|_{L^2(A_0)}
 \le\|\nabla u_n-\nabla u_0\|_{L^2(A_0)}\longrightarrow0.
\]
The smooth reference wall has volume zero. Identifying the weak
gradient in (21) therefore gives
\[
 \begin{gathered}
 w_n\to w\quad\hbox{strongly in }H^1(B_T),\\
 w=\theta U_0,\qquad \nabla w=\theta\nabla U_0
                   \quad\hbox{a.e. on }Q,\\
 w=\nabla w=0\quad\hbox{a.e. in }A_0.                       \tag{25}
 \end{gathered}
\]
The common zero collar outside \(\overline{B_M}\) makes the zero
extensions converge strongly in \(H^1(\mathbb R^3)\) as well.
From (20),
\[
 \|w\|_{L^2(G_0)}
 =\|w\|_{L^2(\mathbb R^3)}
 \ge a\sqrt{v_k/2}>0.                                    \tag{26}
\]
Thus the limiting mass has not migrated into the reference material.

Define \(\Theta=w/U_0\) only on the full nonzero exterior
\(\mathcal O_0\). On every compact subset there, \(U_0^{-1}\) and
its first derivatives are bounded. The Sobolev product rule and
(25) imply \(\Theta\in H^1_{\rm loc}(\mathcal O_0)\) and
\[
 \nabla\Theta=\frac{\nabla w}{U_0}
                    -\frac{w\nabla U_0}{U_0^2}=0.         \tag{27}
\]
For points outside \(B_T\) the quotient is zero; the collar between
\(B_M\) and \(S_T\) ensures that no artificial jump was introduced.
Equation (27) never extends the reciprocal across \(Z_0\).

Poincaré's inequality makes \(\Theta\) almost everywhere constant on
each ball compactly contained in \(\mathcal O_0\). Any two points in
one connected open component can be joined by a finite chain of such
overlapping balls. Consequently \(\Theta\) has one constant value
\(a_C\in\{0,1\}\) almost everywhere on each complete component \(C\).
There are at most countably many components, since each contains a
rational point. These componentwise statements therefore hold
simultaneously almost everywhere on the whole nonzero exterior.

By (W), every \(C\) is unbounded. It contains a point outside
\(\overline{B_M}\), and a small ball there still inside \(C\).
On this ball \(w=0\) and \(U_0\ne0\), forcing \(a_C=0\).
Thus \(w=0\) almost everywhere on \(\mathcal O_0\). It is already
zero in \(A_0\); the remaining reference wall and \(Z_0\) have
measure zero. This contradicts (26).

The contradiction proves that there are \(\varepsilon_H,\varepsilon_V>0\)
excluding nonempty \(O_D\) for every matched pair satisfying (R1).
They can be decreased so that \(\varepsilon_H<1\), as required in
R.1. For example, the impossibility of (16) implies that for
some integer \(n_0\), the joint bounds \(1/n_0\) exclude every such
pair, and both thresholds can be taken to be \(1/n_0\), decreased
if necessary. This is an existence proof of fixed thresholds from
independent response and measure inputs, not a definition of a
budget by the desired contradiction.

### R.5. Original CB branches and the analytic-wall exit

Let \(D\ne B\) be any matched legal CB pair under these thresholds.
Fact e069ec44db95bf21, parts 1–3, exhausts the original pair by
\[
 \overline D\Subset B,\qquad
 \overline B\Subset D,\qquad
 \text{X with a nonempty exposed transverse intersection}. \tag{28}
\]
The first branch has \(E=G_B\) and
\(O_D=B\setminus\overline D\ne\varnothing\).

In X, part 2 of that fact supplies a coordinate box at an exposed
intersection with \(G_D=\{a>0\}\), \(G_B=\{b>0\}\), and the whole
quadrant \(\{a>0,b>0\}\) in \(E\). The nonempty open sector
\(\{a>0,b<0\}\) lies in \(G_D\) and in the interior of \(B\);
it is disjoint from \(\overline E\) and therefore is in \(O_D\).
Thus X also has \(O_D\ne\varnothing\). Both branches are excluded
by R.4. The remaining branch is exactly \(\overline B\Subset D\).

There is no fourth contact branch being suppressed here.
The cited accepted theorem propagates same-side exposed coincident
patches to equality in the CB class, rules out opposite-side exposed
contacts, and asserts strict N/X exhaustion for every distinct
original matched pair. It does not require a classification or
deletion of hidden contacts. This proves part 1 of the statement.

If \(\partial D\) has a genuinely nonanalytic point, the remaining
branch is impossible as well. Apply the first conclusion of
9777c4cd61c4e2fd to the original inner obstacle \(D_-=B\) and
outer obstacle \(D_+=D\). Its smoothness, connected material and
complete wall, connected own exterior, strict nesting, same original
\(k,d,p\), outgoing conditions and equality of complete complex FF4
data are precisely present. It states that the entire outer wall
\(\partial D\) is real analytic. This contradicts the chosen wall
point. The accepted assertion includes critical zeros and does not
require a nonzero outer conormal at that point. Only its first
conclusion is invoked; its shape-lifting and jet-source conclusions
play no role. This proves part 3 for the response neighborhood. The same
strict-pair exit applies in Part A to either geometric neighborhood.

## Part C. Complete internal C142 reference-input proof

Here is the entire 509-line stage11b8 PROOF.md as preserved within
a19 and recovered identically from GM 6805d74715ec3663. Its SHA-256 is
e60d8f5610a4693b5f49971f7ce15e6ca704c9ca20c5d315a90a8d7d74ad7c57.
It is included verbatim. No step relies on an unverified sibling
conclusion instead of this internal proof.

Inside this bounded block, STATEMENT.md means the complete b8
statement preserved at sources/b8/STATEMENT.md; its exact C0–C4
are reproduced in the present statement. \(K=A_0\),
\(U=U_K\), and \(O=O_K\) at the application interface.
Its TASK.md and execution/status sentences are historical local
references, not present instructions. Its holomorphic \(W\) is not
the weak condition (W). The exact reviewed compact-cut and local
complex-surface analytic-set statements are in C §1; their
original source file and bindings are in sources/C142/.
The old sub56 readings remain advice at their original byte scopes,
not acceptance of this proof or the current integrated theorem.

<!-- BEGIN COMPLETE VERBATIM STAGE11B8 PROOF -->
# Proof: the weak zero-set interface for the exact C142 criterion

Execution backend: PHAROS. Author: stage11b, continuation round 8.
Status: **AUTHOR_UNVERIFIED**. All new steps below form one integrated
candidate. No internal step is asserted to be an accepted fact.

Throughout, the physical objects and C0–C4 are exactly those in
STATEMENT.md. Write \(G=G_K\), \(U=U_K\), \(Z=Z_K\), and \(O=O_K\).
The new argument uses no competitor obstacle.

## 1. The exact external analytic input and its legitimate slices

The external reference is the reviewed C142
TRANSFERABLE_CRITERION.md, §2 and §3 through its sliced-germ conclusion
(original lines 55–81). Its fixed identity is:

    Commit: f4788f132341cad3e94de5e98ab789add29b72bb
    Path:
    research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_142/activations/20261015T170717Z/publication/archives/extension_candidate_001/files/math/extension/TRANSFERABLE_CRITERION.md
    SHA-256:
    80638eec15f1434fb76aa5cd9aabb54b2b604cdd35e8451cc582916da14000b7
    paper_id: local-C142
    theorem_id: T_reference_criterion, carrying compact-cut and slice input
    arXiv_id: not applicable
    Original review run: 20261015T183053Z_461eca6eceb8
    Original verdict: correct; critical_errors=[]; gaps=[]

The complete compact-cut statement carried there is the following.
If \(C\) is a closed connected pure one-dimensional complex analytic
subset of
\(\mathbb C_\mu\times(\mathbb C_z\setminus[-1,1])\), its \(z\)-coordinate
is bounded over every bounded \(\mu\)-disk, and
\[
 |\operatorname{Im}(q_*(\mu-1)z)|\le L(1+|\mu|),\qquad
 q_*>0,\quad r_0\ge4,\quad L\ge q_*r_0,                    \tag{1}
\]
then the presence of a point with real \(z>1\) forces \(z\) to be
constant on \(C\). No proper projection, finite global sheet count,
removable cut endpoint, radial graph, or trace on the cut is required.
The same source carries the local analytic-set input: a proper common
holomorphic zero set in a complex surface has a closed pure curve part,
finitely many local parametrized branches, and closed analytic connected
curve components. These are statements about complex surfaces, of
complex dimension two.

The source identifies the carrying proof as C140_PROOF.md,
Lemmas 5.1–5.2, commit c7189317c2cfe897a3077d80c41489dd2d02114f,
SHA-256 9b4775f1e4686342413c0a66ff64f125f1975741fb7b32bdca86d1969252b5c0,
and the local construction as C139_PROOF.md §2.2,
commit 6a5d2a2dc566e78aaf92dfedae0cbd329ba58848,
SHA-256 638f8279486437a2c7a1700050591003079710d432254bb38424e93f65b8405a.
These earlier long carrying arguments are imported through the exact
reviewed C142 input, rather than claimed as newly proved or newly read.

Here is its specialization, with the hypotheses checked for the actual
field. At a common zero \(W=W^\sharp=0\), put \(g_0=\Phi-qz\). The
definitions in C2, with reflection taken on the entire product first, give
\[
 A=e^{ig_0},\qquad A^\sharp=e^{-ig_0}.
\]
Consequently, when \(|z|\ge Z_{\rm C2}\), where \(Z_{\rm C2}\) denotes
the constant called \(Z\) in C2,
\[
 |z|e^{|\operatorname{Im}g_0|}
       \le C e^{B(1+\|\omega\|)}.                         \tag{2}
\]
This bounds \(|z|\) on the common-zero set over every bounded angular
subset, including the part \(|z|<Z_{\rm C2}\). Since
\(Z_{\rm C2}\ge1\), taking logarithms and using C2b yields on the
large-\(|z|\) part
\[
 |\operatorname{Im}(qz(v\cdot\omega-1))|
 \le \log C+(B+C_\Phi)(1+\|\omega\|).
\]
On the remaining part, the direct bound is
\(qZ_{\rm C2}(1+\|\omega\|)\). Thus a finite constant \(L_0\) gives
\[
 |\operatorname{Im}(qz(v\cdot\omega-1))|
       \le L_0(1+\|\omega\|)                              \tag{3}
\]
on the whole common-zero set.

Fix a real \(\omega_0\ne\pm v\), and take either full line of C3.
Its points satisfy \(v\cdot\omega_\pm(\mu)=\mu\) and
\(\|\omega_\pm(\mu)\|\le a_{\rm line}+b_{\rm line}|\mu|\).
Equations (2)–(3) give the bounded-radius and phase conditions of
(1) on that same-line common-zero set.

This common-zero set is proper in
\(\Omega_\sigma\times\mathbb C_\mu\).
Indeed at \(\mu_0=v\cdot\omega_0\) and sufficiently large positive real
\(z\), \(|e^{i\Phi(z,\omega_0)}|=1\), whereas
\[
 |S(z,\omega_0)|=|A(z,\omega_0)|
       \le C e^{2B}/z<1.
\]
So \(W(z,\omega_0)\ne0\). Holomorphic identity on the connected
complex surface excludes an open common-zero subset.

If \(\sigma>0\), rescale \(z\) by \(\sigma\) in (1), use
\(q_*=q\sigma\), and enlarge \(L\) to meet its displayed lower
bound. If \(\sigma=0\) and the germ starts at a real \(b>0\), choose
\(0<h<b\), restrict to
\(\mathbb C_\mu\times(\mathbb C_z\setminus[-h,h])\), take the curve
component containing the germ, and rescale by \(h\). This uses no
trace on the artificial cut. The quoted local analytic-set input
places each nonconstant common-zero germ in a closed connected pure
curve component to which (1) applies.

We have therefore obtained exactly the following sliced consequence:
on either C3 line through a real \(\omega_0\ne\pm v\), every
nonconstant holomorphic common-zero disk germ of \(W,W^\sharp\)
through a point \((b,\omega_0)\), \(b>\sigma\) real, has constant
\(z\)-coordinate. This is a statement on those two-dimensional
complex slices. No assertion about arbitrary common curves in the
three-dimensional complex product \(\Omega_\sigma\times Q\) is used.

## 2. Excluding a regular real zero surface in the physical exterior

Define the coordinate-axis set
\[
 \mathcal L=X\big((\sigma,\infty)\times\{v,-v\}\big).
                                                               \tag{4}
\]
It is a union of two real analytic embedded curves. They may be
noncompact; compact parameter intervals give a countable \(C^1\)
curve cover of all of \(\mathcal L\).

Suppose there were a nonempty embedded real analytic surface patch
\(P\subset G\setminus\mathcal L\) on which \(U=0\), and with
\(dU\ne0\) throughout after shrinking. We show a contradiction.
No closed surface, separating property, Neumann trace, or physical
competitor is assumed.

Take any \(x_0\in P\) and use the real coordinates
\((z,\omega)=X^{-1}(x)\). C0–C3 provide local biholomorphic
complexifications. Since \(U=e^{i\theta_0}W\) on these real points,
\(dW\ne0\) at the coordinate image of \(x_0\).

A real analytic parametrization of \(P\) by two real variables has
a holomorphic complexification with complex rank two. The
restrictions of both \(W\) and \(W^\sharp\) to this complexification
vanish identically: on the real parameter patch \(W=0\), and
\(W^\sharp=\overline W=0\); applying the one-variable identity
theorem successively to the two parameters gives the claimed
holomorphic identities. The holomorphic implicit function theorem
makes \(\{W=0\}\) a smooth complex hypersurface near the point.
The rank-two parametrization is locally open in that hypersurface
by the inverse function theorem. After shrinking, \(W^\sharp\)
therefore vanishes on the whole local hypersurface \(\{W=0\}\).

Write \(\omega_0=\omega(x_0)\) and \(b=z(x_0)>\sigma\).
If \(W_z(b,\omega_0)=0\), then \(dW\ne0\) and the spanning property
of the two C3 directions imply that one of
\(d_\omega W(\ell_+),d_\omega W(\ell_-)\) is nonzero. On that same
line, \(\partial_\mu W\ne0\), since \(v\cdot\ell_\pm\ne0\).
The implicit function theorem gives a curve
\(\mu=\psi(z)\) in \(\{W=0\}\), with \(z\) itself the parameter.
It lies in the local common hypersurface just established, hence
is also zero for \(W^\sharp\). This nonconstant-\(z\) germ
contradicts §1. Thus \(W_z(b,\omega_0)\ne0\).

Each of the two lines now gives a holomorphic graph
\(z=\psi_\pm(\mu)\) in the common hypersurface. By §1 each graph
has constant \(z\). Differentiating its defining equation gives
\(d_\omega W(\ell_+)=d_\omega W(\ell_-)=0\).
Those directions span the complex angular tangent plane, so
\[
 d_\omega W=0,\qquad dW=W_z\,dz,\qquad W_z\ne0            \tag{5}
\]
at the point. This reasoning applies at every point of a sufficiently
small connected patch of \(P\). Since \(dW\) annihilates its real
tangent plane, (5) makes \(dz\) vanish on that plane. Integration
along paths in a connected parameter disk shows that \(z=b\) is
constant on the patch.

The angular projection of this patch is open in \(\mathbb S^2\).
Indeed the tangent derivative of the coordinate map is injective,
its \(z\)-component vanishes, and both the patch and the angular
space have real dimension two. The real inverse function theorem
therefore applies to the angular projection. Hence
\(W(b,\omega)=0\) on an open real angular patch. Its real analytic
restriction to the connected sphere is identically zero:
\[
 \int_{\mathbb S^2}|W(b,\omega)|^2\,d\Omega=0.
\]
C4 forces \(b=b_0\). C0 then puts every point of the patch on
\(\partial K=X(\{b_0\}\times\mathbb S^2)\), contrary to \(P\subset G\).

We have proved that no such regular real analytic zero surface
exists in \(G\setminus\mathcal L\). Only \(b>\sigma\) and
\(b\ne b_0\) were needed for an exterior point; no assumption that
the physical exterior equals the side \(z>b_0\) was inserted.
The two slices were used only after a whole common hypersurface
had been obtained from two real surface parameters.

## 3. A fixed real phase and its entire critical nodal subset

The physical asymptotic \(U=p+O(|x|^{-1})\), \(|p|=1\), supplies
a point \(x_*\in G\) with \(U(x_*)\ne0\). Choose a constant real
\(\alpha\) so that \(e^{-i\alpha}U(x_*)=|U(x_*)|>0\), and set
\[
 f=\operatorname{Re}(e^{-i\alpha}U),\qquad
 h=\operatorname{Im}(e^{-i\alpha}U).                       \tag{6}
\]
Both are real analytic on \(G\), and both solve the real Helmholtz
equation there. This follows from C1 and the real coefficients of
\(\Delta+k^2\). In particular \(f\) is not identically zero.
The operation (6) is an analysis of the same measured field,
not another incident field.

No point of connected \(G\) can be an infinite-order zero of \(f\).
If all Taylor coefficients vanished, analyticity would give zero
on a neighborhood, and real analytic identity on connected \(G\)
would contradict \(f(x_*)>0\).

We prove directly that
\[
 E=\{x\in G:f(x)=0,\ \nabla f(x)=0\}                       \tag{7}
\]
has a countable \(C^1\) curve cover. In particular this covers the
full complex critical nodal set
\(\{U=0,\nabla U=0\}\). All complex critical zeros are retained,
even though \(E\) can be larger than that set.

For each integer \(m\ge2\), let \(E_m\) consist of the points where
all derivatives of \(f\) of total order less than \(m\) vanish,
and at least one derivative of order \(m\) does not vanish.
Then \(E=\bigcup_{m\ge2}E_m\).

Fix \(a\in E_m\). In \(y=x-a\), let \(P_m(y)\) be the nonzero
homogeneous degree-\(m\) term of the Taylor expansion of \(f\).
The degree-\(m-2\) term of
\((\Delta+k^2)f=0\) is just \(\Delta P_m\):
terms of degree less than \(m\) in \(f\) are absent, and \(k^2f\)
has degree at least \(m\). Hence
\[
 \Delta P_m=0.                                           \tag{8}
\]

Consider the real vectors
\(\nabla(\partial^\beta f)(a)\) with \(|\beta|=m-1\).
They span a space of dimension at least two. To prove this,
they cannot all be zero, because some order-\(m\) derivative
is nonzero. If their span were a line, choose orthonormal
coordinates in which that line is the first coordinate axis.
The same rank statement holds for directional derivatives
in the rotated coordinates: the order-\(m\) derivative tensor
transforms multilinearly. Its symmetry implies that every
component containing an index \(2\) or \(3\) vanishes. Indeed
place that index last, so that it is a transverse component
of one of the displayed gradient vectors. Therefore
\(P_m(y)=c\,y_1^m\), with \(c\ne0\). But
\(\Delta P_m=c\,m(m-1)y_1^{m-2}\ne0\), contradicting (8).

Select two multiindices \(\beta,\gamma\) of order \(m-1\) whose
gradients are independent at \(a\). On a sufficiently small
neighborhood \(V_a\subset G\), the simultaneous zero set
\[
 \{\partial^\beta f=0,\ \partial^\gamma f=0\}\cap V_a
                                                               \tag{9}
\]
is an embedded real analytic curve, by the rank-two implicit
function theorem. Every point of \(E_m\cap V_a\) lies in (9),
since its order-\((m-1)\) derivatives vanish. This is a cover
of the order-\(m\) stratum; it does not assert that (9) covers
all orders near \(a\).

The neighborhoods \(V_a\), \(a\in E_m\), form an open cover of
the subspace \(E_m\) of \(\mathbb R^3\). A second-countable space
and each of its subspaces are Lindelöf: from a countable base,
select for each basis element contained in a member of an
open cover one such member. The resulting countable selection
covers. Thus countably many \(V_a\) suffice for each \(m\).
Each curve (9) is locally a graph over an open real interval;
exhausting its parameter interval by countably many compact
subintervals gives a countable cover by \(C^1\) images of compact
intervals. Taking the countable union over \(m\) proves the claim
for \(E\), with every finite multiplicity retained.

This argument supplies the required critical-nodal-set estimate
internally. No real-analytic stratification or external nodal
dimension theorem is being assumed.

## 4. The regular phase surfaces and rank-one common zeros

Consider the regular zero set of the chosen real phase away
from the coordinate axes,
\[
 R_f=\{x\in G\setminus\mathcal L:f(x)=0,\ \nabla f(x)\ne0\}.
                                                               \tag{10}
\]
The implicit function theorem gives it a countable atlas of real
analytic surface graph charts
\(\varphi:V\longrightarrow R_f\), where each \(V\subset\mathbb R^2\)
is a connected open disk. Countability follows by the same
second-countable cover argument used in §3. Shrink each graph
chart inside \(G\setminus\mathcal L\); this is possible because
the inverse coordinate map is continuous and
\(\{v,-v\}\) is closed in the sphere.

On one such chart put \(H=h\circ\varphi\). This is real analytic
on the connected disk \(V\), and it is not identically zero.
If it were, \(f=h=0\) on the whole surface graph, so \(U=0\)
there; moreover \(df\ne0\) gives \(dU\ne0\) there. This would
be the surface patch excluded by §2.

Here is an elementary countable curve cover of \(\{H=0\}\).
Every zero has a finite order \(j\ge1\), by real analyticity and
nontriviality on connected \(V\). Fix the order-\(j\) stratum.
At one of its points \(t\), choose a multiindex \(\delta\) of
length \(j\) with \(\partial^\delta H(t)\ne0\), choose an index
\(i\) with \(\delta_i>0\), and put \(\eta=\delta-e_i\).
Then
\[
 \partial^\eta H(t)=0,\qquad
 \partial_i(\partial^\eta H)(t)=\partial^\delta H(t)\ne0.
                                                               \tag{11}
\]
The zero set of \(\partial^\eta H\) near \(t\) is therefore a
real analytic curve in the parameter plane. It contains all
nearby points of the order-\(j\) stratum, because derivatives
of order \(j-1\) vanish at those points. Use a countable
subcover for this stratum, then take the union over \(j\).
Compact interval exhaustions of the resulting curves and
composition with \(\varphi\) yield a countable \(C^1\) curve
cover of \(\varphi(\{H=0\})\) in physical space.

This includes the rank-one common-zero points at which the
tangential first derivative of \(H\) is zero: equation (11)
uses the first nonzero derivative of whatever finite order
is required. It also covers rank-two common zeros. Points
where \(\nabla f=0\), even if \(\nabla U\ne0\), already lie
in \(E\) and were covered in §3.

Every point of the physical complex zero set \(Z\) is now covered.
If it lies on \(\mathcal L\), use §2's two axis curves. Otherwise,
if \(\nabla f=0\), use §3. In the remaining case it belongs to
a chart in (10) and has \(H=0\), so §4 applies. Thus there
are \(C^1\) maps \(\gamma_\ell:[0,1]\to\mathbb R^3\),
\(\ell\in\mathbb N\), such that
\[
 Z\subset\bigcup_{\ell=1}^{\infty}\gamma_\ell([0,1]).
                                                               \tag{12}
\]
Affine reparametrization of compact intervals gives the displayed
common parameter domain; a singleton may use a constant map.

A \(C^1\) map on a compact interval is Lipschitz. Subdividing
\([0,1]\) into \(N\) equal intervals covers its image by \(N\)
sets of diameter at most \(L/N\), where \(L\) is a fixed Lipschitz
constant. The sum of squared diameters is at most \(L^2/N\).
Taking \(N\to\infty\) proves that each image has zero
two-dimensional Hausdorff measure. Countable subadditivity in
(12) gives \(\mathcal H^2(Z)=0\), and the same covering with
cubes proves zero three-dimensional Lebesgue measure.
Continuity of \(U\) makes \(Z\) relatively closed in \(G\).

There is no assertion that the cover (12) is locally finite,
that its curves lie in \(Z\), or that they have uniformly
bounded lengths. No such assertion will be needed.

## 5. Direct polygonal nonseparation for a countable curve cover

We give the needed topological implication in full. Let
\(B\subset G\) be an open Euclidean ball, and take
\(a,b\in B\setminus Z\). For a fixed \(a\), call \(c\in B\)
bad if the segment \([a,c]\) meets \(Z\). If \(q\) is such an
intersection, then \(q\ne a\) and, by (12),
\(q=\gamma_\ell(t)\) for some \(\ell,t\). Since \(q\) lies on
the segment, there exists a finite \(\lambda\ge1\) such that
\[
 c=a+\lambda(\gamma_\ell(t)-a).                            \tag{13}
\]
For each integer \(n\ge2\), the map
\[
 F_{a,\ell,n}:[0,1]\times[1,n]\longrightarrow\mathbb R^3,
 \qquad F_{a,\ell,n}(t,\lambda)
       =a+\lambda(\gamma_\ell(t)-a)                       \tag{14}
\]
is Lipschitz on its compact rectangle. Its image has zero
three-dimensional Lebesgue measure. For completeness, divide
the rectangle into at most \(C_nN^2\) squares of diameter
at most \(C_n/N\). Lipschitz continuity puts each image
inside a ball of radius at most \(C'_{a,\ell,n}/N\).
The sum of the ball volumes is at most
\(C''_{a,\ell,n}/N\), which tends to zero. This proves
the claimed measure-zero image without a dimension theorem.

Equations (13)–(14) place all bad \(c\) for \(a\) in a countable
union of zero-volume sets. The same is true for \(b\).
Choose \(c\in B\) outside these two unions, possible because
\(B\) has positive volume. Then both \([a,c]\) and \([c,b]\)
avoid \(Z\), and they stay in \(B\) by convexity. Thus any
two points of \(B\setminus Z\) are joined there by a path
of at most two straight segments.

We pass from balls to the arbitrary connected open exterior \(G\).
First, any connected open subset of Euclidean space is polygonally
connected: the points reachable from a fixed point by finite
polygonal paths form a relatively open subset, and its complement
is relatively open too, since a small ball is convex. Connectedness
makes the reachable subset the whole domain.

Take a polygonal path in \(G\) from any \(a\in O\) to any
\(b\in O\). Compactness of its image provides an ordered finite
chain of balls \(B_1,\ldots,B_N\subset G\), containing the
successive path pieces, with \(a\in B_1\), \(b\in B_N\), and
nonempty open consecutive intersections. One can obtain the
chain by a finite subdivision of the parameter interval
subordinate to the pullback of a ball cover; a common subdivision
point belongs to the two consecutive balls.

Because \(Z\) has zero volume, choose
\(a_i\in(B_i\cap B_{i+1})\setminus Z\) for \(1\le i<N\).
Put \(a_0=a\), \(a_N=b\). The local two-segment result joins
\(a_{i-1}\) to \(a_i\) inside \(B_i\setminus Z\).
Concatenating these finitely many paths gives a polygonal path
in \(O\) from \(a\) to \(b\). Thus \(O\) is polygonally path
connected. It is open because \(U\) is continuous and \(G\)
is open.

This proof permits infinitely many curve pieces, unbounded curve
pieces before compact exhaustion, and arbitrarily complicated
accumulation within the cover. The sum of the exceptional
sets in (14) stays countable. No finite number of crossings,
positive lower bound on separations, or compactness of \(Z\)
was assumed. All balls lie inside \(G\); accumulation at the
excluded \(\partial K\) or at \(\Sigma\subset K\) is never
adjoined to \(Z\). This also explains why no limit at the
reference wall, or extra smoothness of a separator, is needed.

Sections 2–5 in particular prove the route formulated in TASK.md
by contraposition: for a nontrivial analytic Helmholtz field,
if its zero set separated this connected three-dimensional
domain, it could not be confined to the critical phase set,
the two coordinate curves, and the zero subsets of nontrivial
analytic restrictions on regular phase surfaces. Hence one
such restriction would have to vanish on a surface patch.
That patch has \(dU\ne0\) and lies off the axes, exactly the
local object consumed by C142.

## 6. Unboundedness and the full compact-\(H^1\) consumer

The actual outgoing asymptotic provides constants \(C_\infty,R_0\)
such that \(K\subset B_{R_0}\) and
\[
 |s_K(x)|\le C_\infty/|x|\quad (|x|\ge R_0).
\]
Choose \(R_1\) large enough that \(R_1\ge R_0\) and
\(C_\infty/R_1\le1/2\). Since the incident coefficient is one,
\[
 |U(x)|\ge |p(x)|-|s_K(x)|\ge\tfrac12
       \quad (|x|\ge R_1).                               \tag{15}
\]
Thus \(O\) contains the entire far exterior. Combined with
§5, it has one connected component, and that component is
unbounded.

Now let \(M,w\) have exactly the properties in part 3 of the
statement, including both full-exterior identities (F).
As \(M\) is a union of complete components of the nonempty
connected \(O\), either \(M=\varnothing\) or \(M=O\).
If \(M=O\), compact essential support gives a radius \(R_2\)
such that \(w=0\) almost everywhere outside \(B_{R_2}\).
The field identity in (F) and (15) instead give
\(|w|\ge1/2\) almost everywhere on, for example, any positive
volume annulus outside \(B_{\max(R_1,R_2)}\).
This is a contradiction. Hence \(M=\varnothing\) and (F)
gives \(w=0\) almost everywhere on all of \(G\).

By hypothesis \(w=0\) almost everywhere in \(K\).
The compact smooth boundary \(\partial K\) has zero
three-dimensional measure: finitely many smooth graph charts
cover it, and each such graph has zero volume. Therefore
\(w=0\) almost everywhere on \(\mathbb R^3\), so it is the
zero \(H^1\) element, with zero weak gradient as well.
The zero extension of an \(H_0^1(B_R)\) element has precisely
the required global \(H^1\) meaning, so the stated variant
follows.

Both field and gradient identities have remained on the full
\(G\), and material-side zero and compact support were explicit
hypotheses. The proof does not obtain these identities from a
weak limit, derive component selection from a formal mask, or
erase a distributional interface source. Those are obligations
of a separate application. No capacity estimate, convergence
argument, or competitor classification occurs in this proof.

## 7. Scope of the result

This completes the author proof of the single conditional
proposition under the exact C0–C4 reference conditions and the
reviewed C142 analytic carrying input. The new content is the
interface from arbitrary actual complex zeros to a regular
patch or a countable curve cover, followed by nonseparation
and the complete compact-fragment conclusion.

It preserves the full complex extension, both full reflections,
all-angle growth, both legitimate rulings, and the independent
C4 certificate. It proves no such input for references outside
the criterion, and does not alter the accepted quartic
small-cut-product-extension obstruction. The original
sphere bridge is not a predecessor and has not been changed.
The general N, X, and CB conclusions remain open.

No fact_submit was called. The original correct review
identifies the imported analytic input; it does not verify
the new argument above.
<!-- END COMPLETE VERBATIM STAGE11B8 PROOF -->

## Part A. Applications to the actual neighborhoods

### A.1 The C1 neighborhood under an independent weak reference

Fix a legal CB reference \(A_0\) satisfying (W) and fixed
\(R<S<L\). Part R has produced \(\varepsilon_H,\varepsilon_V>0\)
depending only on \(A_0,k,d,R,L\). Apply Part F with those two
tolerances. It gives \(\delta_*>0\), depending only on the data in
statement part 2, for all maps in \(\mathfrak D_S\) with
\(t(\Phi)<\delta_*\). Their images are legal CB and lie in \(B_R\),
and their actual zero extensions satisfy (R1).
For every legal CB \(B\) with the same complete FF4 data, Part R
then gives \(O_D=\varnothing\) and, if \(B\ne D\),
\(\overline B\Subset D\).

This composition uses Part F exactly as a forward continuity theorem;
(W) enters through Part R alone. There is no additional condition on
the size, norm, topology, geometry, or location of \(B\).
Only the known \(D\) is an image of the reference. No step asserts
that these maps give small capacity of the closed symmetric difference.

### A.2 The distinct accepted capacity alternative

Fix any admissible \(A_0,k,d,R\) satisfying (W). Apply exactly
part 1 (T1) of native fact 788781237016f43a. Its hypotheses are
the same fixed coefficient-one \(p\), admissible reference with
(W), fixed enclosing \(B_R\), legal known \(D\), and
\[
 \operatorname{cap}_N(\overline{D\triangle A_0})
           <\varepsilon_{\rm out}(A_0,k,d,R).
\]
They are precisely (C2). Its conclusion is (R2), for every
matching legal CB \(B\), with no initial budget on \(B\).
The closure in this capacity premise is retained.
No capacity proof is repeated, and neither response closeness
nor a thin wall layer is substituted for that premise.
This establishes the second alternative in part 2.

### A.3 One NA-point gives the full fiber at either radius

The accepted assertion used in R.5 is the first assertion of
conclusion 1 of fact 9777c4cd61c4e2fd: whenever
\(D_-\Subset D_+\) is an original legal strictly nested CB pair
for the same fixed \(k,d\), coefficient-one \(p\), actual outgoing
sound-soft fields, and equal complete complex FF4 data, the entire
original outer wall \(\partial D_+\) is a real analytic embedded
hypersurface. Its hypotheses include no nonvanishing-gradient
condition on that wall. Critical zeros are included.
Later lifting, divisibility, jet-source, and radiation conclusions
are not invoked.

Take any \(D\) in (R1), its C1 realization, or (C2), and any
\(B\in\mathcal F_{k,d}(D)\). If \(B\ne D\), Part R or A.2 has
already given the original strict pair \(\overline B\Subset D\).
Set \(D_-=B,D_+=D\). Both materials, complete smooth embedded
one-sided walls, and own exteriors have the connectedness required
by the native assertion; material path connectedness is part of
legal CB. The same \(k,d,p\), outgoing fields, and complete FF4
normalization are exactly the native ones. Its entire-outer-wall
conclusion contradicts (NA) on the actual known \(D\).
Thus the fiber is \(\{D\}\).

The point in (NA) need not be fixed in advance, and its location
does not enter any neighborhood threshold. This is the inherited
a19 NA-point interface in the correct inner/outer order.
No HNS, Malgrange proof, unknown-inner response estimate, extra
illumination, or uniform collar has been substituted for the
accepted assertion. Without (NA), R.5 leaves precisely the smaller
branch; it does not close the analytic-known-wall case.

### A.4 C142 pays W and hence both neighborhood conclusions

Fix exactly the legal reference \(K\) and independently certified
C0–C4 in the statement, with the stated reviewed C142 analytic input.
The internal Part C proves the countable compact-curve cover and
\(\mathcal H^2(Z_K)=0\), polygonal path connectedness of \(O_K\),
and the full compact-fragment conclusion (CF). Its outgoing
estimate C (15) shows that \(O_K\) contains a whole far exterior.
Its only connected component is consequently unbounded. This is
precisely (W) for \(A_0=K\), without asserting that the physical
field has no zeros.

Choose any \(R\) with \(\overline K\subset B_R\), any \(L>R\),
and any \(S\in(R,L)\). Apply Part R with \(A_0=K\) to obtain
the response thresholds and conclusion (R2). Apply A.1 to obtain
the ordinary C1 neighborhood with the same conclusion, since \(K\)
is legal CB. Separately apply A.2 with \(A_0=K\) to obtain the
capacity neighborhood. In each of them A.3 proves singleton fiber
for the known members satisfying (NA). These are the quantifiers
of statement part 4, and the radii are chosen before either actual
\(D\) or arbitrary competitor \(B\).

The derivative-stratum, rank-one restriction, axes, and polygonal
steps are fully internal in Part C; its new weak bridge has no
native fact_id. The holomorphic continuation is the actual same-p
field on its complete product; its full reflection is formed before
either ruling restriction; all complex angles, finite
multiplicities, and the independent whole-layer C4 are retained.
No new reference geometry, no weakened product domain, and no
conclusion for a reference lacking these certificates is supplied.
The C142 quartic small-cut whole-product obstruction keeps its
existing precise scope.

### A.5 Sphere supplies W only through accepted part 3

Fix \(k,a>0,c,d,R\) and the entire P1/P2 stated above.
Part 3 of native fact 788781237016f43a states that the actual
sphere's full complex nonzero exterior is path connected,
unbounded, and contains a complete far exterior. It also retains
the critical/ramified meridional zeros and both axes under exactly
P1/P2. This supplies (W) for \(A_0=B_a(c)\).

For every \(L>R\), Part R now gives (R1)–(R2). For every
\(S\in(R,L)\), Part F and A.1 give their C1 realization.
A.2 supplies the separate accepted capacity alternative
(equivalently its sphere T3 corollary), and A.3 supplies the
NA-point exit at those same thresholds.
No sphere-series or meridional-zero proof is repeated.
The reference sphere is analytic; (NA) is imposed on the actual
known \(D\). All choices are fixed-\(k,a,c,d\) choices, with no
frequency/radius uniformity. The exact-ball all-frequency
C139 result remains its existing historical result.

### A.6 The spectral alternative stays at capacity scope

If additionally \(\lambda_2(A_0)>k^2\), invoke only
part 2 (T2) of native fact 788781237016f43a, with its possibly
smaller \(\varepsilon_{\rm full}(A_0,k,d,R)\).
Its original hypotheses and closed-symmetric-difference capacity
condition are the ones in statement part 6. The native conclusion
is the full singleton fiber without (NA). No new spectral
stability or two-real-directions proof is needed or supplied.

Although Parts F and R provide a different geometric entry,
they have not been used to weaken the spectral theorem's premise.
In particular no \(\lambda_2\)-based singleton assertion is made
for every \(D\) satisfying only (R1), nor for every C1-small image.
For a C142 or sphere reference this spectral alternative requires
the same independently supplied second-eigenvalue condition and
the accepted capacity threshold.

## Status, source credit, and exact remaining scope

This completes the one author-level conditional theorem. The pure
forward part needs no W; the inverse response consumer does.
The new weak-reference and topology interfaces do not claim new
ownership of C043's original-amplitude mass, full binary mask,
entire-gradient or complete-component mechanisms; C137's fixed
single-body outgoing weak-form budget and the standard pullback
method also retain their original credit. C029 already supplied a
particular \(C^3\)-near-\(B_{4/k}\) arbitrary-competitor class.
No first-ever nonball/nonanalytic-neighborhood claim is made.

The separate response and capacity alternatives retain the actual
unit input and the complete hidden/source accounting. General W
for an arbitrary reference, analytic-known-wall closure without an
independent exit, density/genericity, uniform radii, and the full
all-CB/SC target remain outside the assertion. Independent n19 and
b8 reviews apply only to their exact versions and are advice;
none is a verdict on this integration. A later whole native
verification, if allocated by main, must read this complete object.

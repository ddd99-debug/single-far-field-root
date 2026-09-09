# Proofs and scope checks for C014 mechanism tests

The elementary Helmholtz, spherical-harmonic and unique-continuation facts used here are stated with proof details in PROOF.md, lemma lem:elementary-background. No numerical residual is used.

# lemma M1

## statement

The exact outgoing-monopole assertion M1 in MECHANISM_TESTS_STATEMENT.md holds.

## proof

The plane wave solves Helmholtz because \(|d|=1\). A radial calculation gives \((\Delta+k^2)(e^{ikr}/r)=0\) for \(r>0\). For
\[
V^s=-R e^{-ikR}\frac{e^{ikr}}r
\]
one has
\[
(\partial_r-ik)V^s=R e^{-ikR}\frac{e^{ikr}}{r^2},
\]
which is the outgoing Sommerfeld condition. The incident coefficient is exactly one; neither \(k\) nor \(d\) has been changed.

If \(V=0\), comparison of absolute values gives \(r=R\). At \(r=R\), the equation is \(e^{ikz}=1\), which gives exactly the stated zero set. It is a finite union of circles, and possibly poles where a circle degenerates to a point.

Take a point \(x_0=R e_1\) on the equatorial circle. A transverse section is
\[
x(s,t)=(R+s)e_1+t d .
\]
Since \(r=R+s+O(s^2+t^2)\), Taylor expansion at \((0,0)\) gives
\[
V(x(s,t))=\frac{s}{R}+ik(t-s)+O(s^2+t^2).
\]
The real-linear derivative from \((s,t)\) to \((\operatorname{Re}V,\operatorname{Im}V)\) is
\[
\begin{pmatrix}1/R&0\\-k&k\end{pmatrix},
\]
with determinant \(k/R>0\). On a sufficiently small circle in the \((s,t)\)-plane the quadratic remainder is smaller than the least singular value of this derivative times the circle radius. The straight homotopy from \(V\) to its linear part then has no zero on that circle. The winding is therefore the winding of an orientation-preserving linear ellipse, namely \(+1\).

The finite union of circles and points found above contains no open patch of a smooth two-dimensional embedded hypersurface. A nonempty smooth obstacle must have such a boundary patch. Thus this exact radiation-compatible vortex field does not satisfy the complete sound-soft boundary condition for any admissible obstacle. It refutes only the attempted implication from plane-wave radiation asymptotics to zero winding.

# lemma M2

## statement

The exact standing-dipole assertion M2 in MECHANISM_TESTS_STATEMENT.md holds.

## proof

The angular factor \((x\cdot e_1+i x\cdot e_2)/r\) is a degree-one spherical harmonic, with angular eigenvalue two. Direct differentiation gives
\[
j_1''(t)+\frac2t j_1'(t)+\left(1-\frac2{t^2}\right)j_1(t)=0.
\]
Separation in polar coordinates proves \((\Delta+k^2)Z=0\) away from the origin. Since \(j_1(kr)/r\) has a convergent power series in \(r^2\) at zero, beginning with \(k/3\), the product with \(x\cdot e_1+i x\cdot e_2\) extends as an entire smooth Helmholtz solution.

The positive roots in question are simple. Indeed simultaneous vanishing of a solution and its derivative at a positive point in this regular second-order ODE would give the zero solution, whereas \(j_1\) is not zero identically. They can equivalently be specified as the roots of \(\tan t=t\) in \((\pi,3\pi/2)\) and \((2\pi,5\pi/2)\); differentiation of \(\tan t-t\) and its endpoint limits show exactly one root in each interval and no intervening positive root. On the shell between them the radial factor is nonzero and has fixed real sign.

Use spherical coordinates about \(d\), so \(x\cdot e_1+i x\cdot e_2=r\sin\vartheta\,e^{i\varphi}\). Then
\[
Z=j_1(kr)\sin\vartheta\,e^{i\varphi}.
\]
Its nonzero set is the shell with the two axis segments removed; it is connected. A latitude circle changes \(\varphi\) by \(2\pi\), so its winding is \(+1\). A direct calculation gives
\[
J_Z=\frac{j_1(kr)^2\sin\vartheta}{r}\,e_\varphi.
\]
It is divergence free, tangent to the spheres, and zero on both boundary spheres. Smoothness on the bounded shell gives finite \(H^1\) energy.

For each fixed \(k\), \(j_1(kr)=O(r^{-1})\), so \(Z=O(r^{-1})\). If \(Z-e^{ikz}\) were an outgoing exterior Helmholtz field, it too would be \(O(r^{-1})\), forcing \(e^{ikz}=O(r^{-1})\), an impossibility. The two balls bounded by the nodal spheres are analytically smooth with connected exteriors, but their incident field in this example is \(Z\), not the target plane wave. No original counterpair is claimed.

# lemma lem:two-real-spheres

## statement

For \(0<a<b\), any real-valued Helmholtz solution \(v\) on \(r>a\), continuous to \(r=a\), that vanishes on both spheres \(r=a,b\), is a finite sum of spherical-harmonic radial modes, each decaying as \(O(r^{-1})\). In particular \(v=O(r^{-1})\) uniformly at infinity.

## proof

Project onto an orthonormal spherical-harmonic basis. A coefficient \(f_{\ell m}(r)\) satisfies
\[
(r^2 f_{\ell m}')'+\bigl(k^2r^2-\ell(\ell+1)\bigr)f_{\ell m}=0,\qquad
f_{\ell m}(a)=f_{\ell m}(b)=0.
\]
Although \(v\) is assumed only continuous at the inner sphere, this scalar regular ODE at \(a>0\) extends its solutions smoothly to \(a\), so integration by parts is legitimate. Multiplication by \(\overline f_{\ell m}\) on \((a,b)\) gives
\[
\int_a^b r^2|f_{\ell m}'|^2\,dr+
\ell(\ell+1)\int_a^b|f_{\ell m}|^2\,dr
=k^2\int_a^b r^2|f_{\ell m}|^2\,dr.
\]
If \(\ell(\ell+1)>k^2b^2\), every term after moving the right side to the left is nonnegative with a strictly positive coefficient of \(|f_{\ell m}|^2\). Hence this coefficient is identically zero on the shell. ODE uniqueness makes it zero for all \(r>a\).

Only finitely many degrees \(\ell\) remain. For each, \(f_{\ell m}\) is a linear combination of \(j_\ell(kr)\) and \(y_\ell(kr)\). The formulas for degree zero and the recurrence show that each fixed-degree function is \(O(r^{-1})\). Completeness of the spherical harmonics shows that the field equals this finite sum on each sphere. A finite sum has the asserted uniform decay. No approximation to an infinite series is involved.

# theorem M3

## statement

M3, including its precisely stated deformation corollary, holds.

## proof

Suppose first that the asserted \(V\) exists. Its imaginary part \(v\) satisfies the hypotheses of lemma lem:two-real-spheres, so \(v=O(r^{-1})\). The assumed asymptotic would then imply \(\sin(kx\cdot d)=O(r^{-1})\). On \(x=t_nd\), \(t_n=(\pi/2+2\pi n)/k\), this is false. This proves the linear assertion.

For the corollary, \(w_0=\sin(kr)/(kr)\), smoothly extended at zero, is real and solves Helmholtz. It vanishes at \(a=\pi/k\) and \(b=2\pi/k\). Thus at \(t=0\) it is the total field for either ball with incident \(w_0\) and zero scattered field.

Let \(V_1,V_2\) be the hypothetical first total-field variations. If \(h_a,h_b\) denote their real normal boundary speeds, differentiation of the entire Dirichlet boundary conditions gives
\[
V_1|_{r=a}=-h_a\,w_0'(a),\qquad
V_2|_{r=b}=-h_b\,w_0'(b).
\]
Both traces are real. Equal far fields for the families give equality of the fields in their common exterior; the assumed differentiability then gives \(V_1=V_2\) for \(r>b\), and continuity gives a real trace for \(V_1\) at \(r=b\). The outgoing first scattered variation supplies
\[
V_1=e^{ikz}-w_0+v_1^s,\qquad v_1^s=O(r^{-1}).
\]
Since \(w_0\) is real, \(\operatorname{Im}V_1=\sin(kz)+O(r^{-1})\). All three properties excluded by the linear part of M3 hold for \(V_1\), a contradiction.

The corollary explicitly assumes the domain-variation properties used in this argument; it is not an assertion that arbitrary paths of sets are differentiable. It cannot exclude an isolated counterpair at the final plane-wave incidence.

# theorem M4

## statement

The real-incident control M4 in MECHANISM_TESTS_STATEMENT.md holds.

## proof

Both \(w_0\) and \(\cos(kx\cdot d)\) are real entire Helmholtz solutions, so the same is true of \(f_t\). For \(r_j\in\{a,b\}\), \(f_0(r_j\omega)=0\) for every \(\omega\in S^2\), while
\[
\left.\partial_r f_0(r\omega)\right|_{r=r_j}
=w_0'(r_j)=\frac{(-1)^j}{r_j}\ne0
\]
when \(r_j=j\pi/k\), \(j=1,2\). The real-analytic implicit-function theorem applied in sphere charts, with compactness of \(S^2\) and uniqueness on overlaps, gives real-analytic positive functions \(r_j(t,\omega)\) solving
\[
f_t(r_j(t,\omega)\omega)=0
\]
for all sufficiently small \(t\), uniformly in \(\omega\). They approach \(a\) and \(b\) uniformly as \(t\to0\), so the two graphs are disjoint and nested.

Define \(D_j(t)=\{r\omega:0\le r<r_j(t,\omega)\}\), including the origin. Each is a bounded open star-shaped set with an embedded analytic boundary and a connected exterior. The entire incident field \(f_t\), with scattered field identically zero, solves the complete sound-soft problem for either obstacle. Zero is outgoing and the two far fields agree exactly.

This application uses only the standard local implicit-function theorem: a real-analytic scalar equation with nonzero derivative in its scalar unknown has a unique local real-analytic solution depending on the remaining parameters. Compactness and uniqueness make the local graph solutions global over the sphere.

The control shows that the obstruction in M3 uses the nondecaying imaginary plane-wave quadrature. It does not result merely from an inability to move two real nodal surfaces.

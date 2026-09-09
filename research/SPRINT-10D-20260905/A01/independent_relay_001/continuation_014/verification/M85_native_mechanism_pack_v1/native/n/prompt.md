Run_id: 20260909T141112Z_1116d7f8acdc. Statement: # C014 native research: complete scoped statement packet

All three author components are reproduced below in full. The every-component phase-winding result independently rederives prior A M8; it is not a new original-goal theorem. Mechanism tests use precisely their auxiliary incidences, and the physical small-sphere bound has its explicit size condition. The original unrestricted alternatives remain unresolved. Scan output is exploratory, not certified.


# Complete author file: STATEMENT.md

# C014: a phase-circulation obstruction for an original counterpair

This is a scoped necessary-condition theorem, not either original terminal alternative. Its proof is in `PROOF.md`. Fresh native verification is owned by the controller and has not been represented as completed here.

Fix the original real number $k>0$ and $d\in S^2$, in $\mathbb R^3$. Let $D_1,D_2$ be distinct bounded open sets with $C^\infty$ boundary and connected individual exteriors $G_j=\mathbb R^3\setminus\overline{D_j}$. Neither obstacles nor their boundaries are required to be connected. For each $j$, let
\[
U_j(x)=e^{ikx\cdot d}+u_j^s(x)
\]
be the physical sound-soft solution with coefficient-one incidence, zero total trace on the entire boundary, and outgoing Sommerfeld scattered field. Suppose their full complex far fields agree at this same $k,d$, in the same normalization.

Relabel the obstacles, if necessary, so that $D_2\setminus\overline{D_1}\ne\varnothing$. Let $H$ be the unbounded connected component of $G_1\cap G_2$, and define
\[
W=G_1\setminus\overline H.
\]
Then $W$ is a nonempty bounded open set, $U_1\in H^1(W)\cap C(\overline W)$, and $U_1=0$ on $\partial W$. Its nonzero set in $W$ is nonempty.

For **every** connected component $Q$ of
\[
\{x\in W:U_1(x)\ne0\},
\]
there exist a closed piecewise $C^1$ curve $\gamma\subset Q$ and an integer $n\ne0$ such that
\[
\frac1{2\pi}\oint_\gamma
\operatorname{Im}\!\left(\frac{\nabla U_1}{U_1}\right)\cdot dx=n.
\]
In particular, no such $Q$ is simply connected, and the map $U_1/|U_1|:Q\to S^1$ has no global continuous real-valued phase lift.

There is no smoothness assumption on $\partial W$ or $\partial Q$, and no hypothesis about spectral multiplicity, normal-derivative nonvanishing, nesting, convexity, size, or obstacle topology.

## Scope and first open arrow

The theorem makes the winding necessary. It does not make winding impossible. The first unresolved implication is:

> The physical coefficient-one incident wave, outgoing condition, and complete admissible zero boundaries exclude the bounded phase-winding discrepancy configuration described above.

No proof of that implication or exact original obstacle counterpair is supplied.


# Complete author file: MECHANISM_TESTS_STATEMENT.md

# C014 mechanism tests: normalized statements

These are auxiliary statements, not an original obstacle counterpair or a proof of original uniqueness. Complete proofs appear in MECHANISM_TESTS_PROOF.md. Fix the original \(k>0\) and \(d\in S^2\). Put \(z=x\cdot d\) and \(r=|x|\).

## M1: radiation does not eliminate phase winding

For every \(R>0\), the field
\[
V(x)=e^{ikz}-\frac Rr e^{ik(r-R)},\qquad r>0,
\]
solves Helmholtz away from the origin and is the exact coefficient-one target plane wave plus an outgoing monopole. Its zero set is exactly
\[
\{r=R,\ z=2\pi n/k,\ n\in\mathbb Z,\ |2\pi n/k|\le R\}.
\]
Every small positively oriented transverse loop linking its equatorial ring \(r=R,z=0\) has phase winding \(+1\). Nevertheless this field cannot be the physical sound-soft field of any nonempty admissible obstacle with the singularity hidden inside it: its zero set contains no two-dimensional boundary patch.

## M2: complete Dirichlet zero spheres do not eliminate phase winding

Choose orthonormal \(e_1,e_2,d\). Let
\[
j_1(t)=\frac{\sin t-t\cos t}{t^2}
\]
and let \(\alpha_1<\alpha_2\) be its first two positive zeros. Set
\[
\Omega=\{\alpha_1/k<r<\alpha_2/k\},\qquad
Z(x)=j_1(kr)\frac{x\cdot e_1+i\,x\cdot e_2}{r}.
\]
The field \(Z\) extends smoothly across the origin as an entire Helmholtz solution, vanishes on both complete analytic boundary spheres of \(\Omega\), and belongs to \(H^1(\Omega)\). Its nonzero set in \(\Omega\) is connected and has phase winding \(+1\) along every positively oriented latitude circle off the axis. Its current is divergence free and vanishes on both boundary spheres. It is not the physical total field for the target plane wave, because \(Z-e^{ikz}\) is not outgoing.

## M3: a precise linear obstruction to deforming the real standing-wave pair

For any \(0<a<b\), there is no
\[
V\in C^2(\{|x|>a\})\cap C(\{|x|\ge a\})
\]
with the following three properties:

1. \((\Delta+k^2)V=0\) for \(r>a\);
2. \(V\) is real-valued on both spheres \(r=a\) and \(r=b\);
3. \(\operatorname{Im}V(x)=\sin(kx\cdot d)+O(r^{-1})\), uniformly in direction as \(r\to\infty\).

In particular set \(a=\pi/k\), \(b=2\pi/k\), \(w_0(x)=\sin(kr)/(kr)\), and \(p_t=(1-t)w_0+t e^{ikz}\). Both balls \(B_a,B_b\) have zero scattered field at \(t=0\) for incident field \(w_0\). There is no family of equal-far-field obstacle pairs through these two balls for incidence \(p_t\) whose first exterior total-field variations exist, have the differentiated Dirichlet traces, agree in the common exterior, and have outgoing scattered variations. These explicit variation properties are, for example, the usual ones required of a smooth domain-differentiable family.

This corollary excludes that differentiable lifting mechanism. It makes no claim about arbitrary incident fields, nondifferentiable families, unrelated starting configurations, or isolated physical counterpairs.

## M4: a real-incident control for the failed lifting mechanism

With the same \(a,b,w_0\), put
\[
f_t=(1-t)w_0+t\cos(kx\cdot d).
\]
For all sufficiently small real \(t\), there exist two distinct bounded real-analytic star-shaped obstacles \(D_a(t),D_b(t)\), with connected individual exteriors and boundaries given by positive radial graphs near the spheres \(r=a,b\), such that \(f_t\) vanishes on their entire boundaries. For the auxiliary incident field \(f_t\), both scattered fields are exactly zero. The two radial graphs vary smoothly in \(t\).

This is an exact counterexample to extending M3 to arbitrary real incident perturbations. It is not alternative B: \(f_t\) is not the target coefficient-one plane wave.


# Complete author file: helper/STATEMENT.md

# Normalized bounded-helper statement

Fix the original \(k>0\), \(d\in S^2\). Let \(R>0\), \(D=B_R(0)\), and let
\(U=e^{ikx\cdot d}+u^s\) be its physical sound-soft field with coefficient-one
incidence and outgoing scattered field. If \(0<kR\le1/4\), then
\[
|\partial_\nu U(R\omega)|\ge \frac4{31R}>0
\quad\text{for every }\omega\in S^2.
\]
The outward normal is radial. PROOF.md contains the full proof, preceding
special-function identities, convergence arguments and diagnostic limitations.
This is a sphere-only bound, not the original uniqueness theorem. It has not
been represented as accepted by a fresh native verifier.
. Proof:
# C014 native research: complete scoped proof packet

All three author components are reproduced below in full. The every-component phase-winding result independently rederives prior A M8; it is not a new original-goal theorem. Mechanism tests use precisely their auxiliary incidences, and the physical small-sphere bound has its explicit size condition. The original unrestricted alternatives remain unresolved. Scan output is exploratory, not certified.


# Complete author file: PROOF.md

# Proof of the C014 phase-circulation obstruction

This manuscript contains a complete derivation of the scoped statement in `STATEMENT.md`. It does not contain a proof of the original uniqueness alternative. Its mathematical status is author-side derivation awaiting the controller's fresh native verification.

# definition def:current-and-phase

## statement

For a complex $C^2$ Helmholtz field $u$, define
\[
J_u=\operatorname{Im}(\overline u\,\nabla u).
\]
On an open set where $u\ne0$, define
\[
\alpha_u=\operatorname{Im}(\nabla u/u)\cdot dx.
\]
A phase lift is a real function $\theta$ with $u/|u|=e^{i\theta}$. Any continuous lift of a smooth nonvanishing field is smooth: locally it differs by a constant integer multiple of $2\pi$ from a smooth argument.

# lemma lem:elementary-background

## statement

The following standard facts are used in their stated scopes.

1. A $C^2$ solution of $(\Delta+k^2)w=0$ on a connected open subset of $\mathbb R^3$ is real analytic and vanishes identically if it vanishes on a nonempty open subset. This holds separately for its real and imaginary parts.
2. If $w$ is outgoing, solves Helmholtz outside a ball, and has zero far field, then $w=0$ outside that ball. Equality then propagates through any connected open region on which the difference solves Helmholtz.
3. A physical sound-soft field for a compact $C^\infty$ boundary and a smooth entire incident field is smooth up to the exterior side of that boundary on bounded sets. In particular its first derivatives are bounded on every compact truncated exterior. Its outgoing scattered field is $O(|x|^{-1})$, uniformly in direction.

## proof and dependency details

For (1), $w(x)e^{kt}$ is harmonic in four real variables wherever it is defined. Local analyticity of harmonic functions (from the local Poisson formula) gives analyticity of $w$. The identity theorem on a connected real-analytic domain gives the continuation assertion.

For (2), expand in the complete orthonormal spherical harmonics $Y_{\ell m}$. Projection onto each harmonic reduces the exterior equation to
\[
f''+2r^{-1}f'+\bigl(k^2-\ell(\ell+1)r^{-2}\bigr)f=0.
\]
Outgoingness removes the incoming radial solution, so $f=a_{\ell m}h_\ell^{(1)}(kr)$. For each fixed $\ell$,
\[
h_\ell^{(1)}(kr)=(-i)^{\ell+1}\frac{e^{ikr}}{kr}+O(r^{-2}).
\]
Projecting the zero far-field limit gives $a_{\ell m}=0$. Completeness gives $w=0$ on every sufficiently large sphere, hence outside the ball. This argument uses individual projections, not an unjustified interchange with an infinite asymptotic series.

The spherical-harmonic facts used here are: restrictions of harmonic homogeneous polynomials of degree $\ell$ are eigenfunctions of $-\Delta_{S^2}$ with eigenvalue $\ell(\ell+1)$; their orthonormal bases over all $\ell\ge0$ span $L^2(S^2)$. The stated fixed-order radial asymptotic follows from $h_0^{(1)}(z)=-ie^{iz}/z$ and the spherical-Bessel recurrence.

For (3), the standard local smooth Dirichlet regularity theorem says that a weak $H^1$ solution of a uniformly elliptic equation with smooth coefficients on the smooth side of a boundary, with smooth Dirichlet data, is smooth up to that boundary locally. Apply it to the physical exterior solution and its zero total trace; compactness gives finitely many charts and bounded derivatives. The scattered-field decay is the outgoing far-field asymptotic, also obtained by exterior sphere representation. This regularity is needed only on the original smooth boundary, never on a discrepancy boundary.

No specialized theorem from a retrieved paper is used as a black box in this proof. These are the explicit elementary PDE background dependencies; `PUBLIC_SOURCES.md` records the research literature separately.

# lemma lem:phase-cutoff

## statement

Let $\Omega\subset\mathbb R^3$ be a bounded connected open set, with no boundary regularity assumption. Suppose
\[
u\in C^2(\Omega)\cap C(\overline\Omega)\cap H^1(\Omega),\quad
(\Delta+k^2)u=0,\quad u|_{\partial\Omega}=0,
\]
and $u(x)\ne0$ for every $x\in\Omega$. If (u/|u|) has a global real phase lift, then that phase is constant on $\Omega$.

## proof

Write $u=\rho e^{i\theta}$, where $\rho=|u|>0$ and the global phase $\theta$ is smooth. Direct differentiation gives
\[
J_u=\rho^2\nabla\theta,\qquad
\operatorname{div}J_u=
\operatorname{Im}(|\nabla u|^2+\overline u\Delta u)=0,
\tag{1}
\]
and
\[
\rho^2|\nabla\theta|^2\le |\nabla u|^2. \tag{2}
\]

Choose $\chi\in C^\infty([0,\infty))$ with $0\le\chi\le1$, $\chi=0$ on $[0,1]$, and $\chi=1$ on $[2,\infty)$. Put $\chi_\varepsilon(x)=\chi(\rho(x)/\varepsilon)$. Because $u$ is continuous on the compact closure and zero on its boundary, $\operatorname{supp}\chi_\varepsilon$ is compactly contained in $\Omega$. The test function $\chi_\varepsilon\arctan\theta$ is thus admissible in (1), regardless of how $\theta$ behaves near the boundary. Integration by parts gives
\[
\int_\Omega \chi_\varepsilon
\frac{\rho^2|\nabla\theta|^2}{1+\theta^2}
=-\int_\Omega (\arctan\theta)J_u\cdot\nabla\chi_\varepsilon. \tag{3}
\]
Here integration by parts takes place only on compact interior support.

On the support of $\nabla\chi_\varepsilon$, one has $\varepsilon<\rho<2\varepsilon$, and
\[
|J_u|\le\rho|\nabla u|,\qquad
|\nabla\chi_\varepsilon|\le\|\chi'\|_\infty\varepsilon^{-1}|\nabla u|.
\]
Consequently the absolute value of the right side of (3) is at most
\[
\pi\|\chi'\|_\infty
\int_{\{\varepsilon<|u|<2\varepsilon\}}|\nabla u|^2\longrightarrow0. \tag{4}
\]
The limit follows by dominated convergence since $\nabla u\in L^2(\Omega)$. On the left of (3), $\chi_\varepsilon\to1$ pointwise and (2) supplies an integrable dominating function. Thus
\[
\int_\Omega\frac{|u|^2|\nabla\theta|^2}{1+\theta^2}=0.
\]
The integrand is continuous, nonnegative, and its coefficient of $|\nabla\theta|^2$ is strictly positive at every interior point. Therefore $\nabla\theta=0$ throughout $\Omega$. Connectedness makes $\theta$ constant.

This proof assumes neither a bounded phase nor a nonzero boundary normal derivative. It invokes no trace theorem on an irregular boundary.

# lemma lem:physical-field-has-no-open-constant-phase-region

## statement

Let $D$ be any original admissible obstacle and $U=e^{ikx\cdot d}+u^s$ its physical total field. No nonempty open subset of its connected exterior can have $e^{-i\beta}U$ real-valued for a constant real $\beta$.

## proof

Otherwise $\operatorname{Im}(e^{-i\beta}U)$ vanishes on a nonempty open set. It solves the real Helmholtz equation, so Lemma `lem:elementary-background` makes it zero throughout the exterior. On the ray $x=td$, for all sufficiently large $t$,
\[
\operatorname{Im}(e^{-i\beta}U(td))=
\sin(kt-\beta)+O(t^{-1}).
\]
For the sequence $t_n=(\beta+\pi/2+2\pi n)/k$ with $n$ sufficiently large, the right side tends to one. This is a contradiction. The same argument excludes $U=0$ on any nonempty exterior open set.

# lemma lem:bounded-discrepancy

## statement

Under the hypotheses in `STATEMENT.md`, the relabeling, set $W$, regularity, boundary zeros, and nonemptiness asserted there hold.

## proof

A smooth open set is regular open: $D_j=\operatorname{int}\overline{D_j}$. If both $D_2\setminus\overline{D_1}$ and $D_1\setminus\overline{D_2}$ were empty, this property and openness would imply $D_1=D_2$. Thus the indicated relabeling is possible.

Choose a ball containing both closures. Its exterior is connected and lies in $G_1\cap G_2$, so it lies in the unique unbounded component $H$. Equal far fields and Lemma `lem:elementary-background` give
\[
U_1=U_2\quad\hbox{in }H. \tag{5}
\]
The set $W=G_1\setminus\overline H$ is open and bounded. It contains $D_2\setminus\overline{D_1}$, hence is nonempty.

Let $x\in\partial W$. Since $\overline W\subset\overline{G_1}$, either $x\in\partial D_1$ or $x\in G_1$. In the first case $U_1(x)=0$. In the second, (x\in\partial H\cap G_1$. Such a point cannot lie in (G_2): a sufficiently small ball would then be in the open intersection (G_1\cap G_2) and meet (H), and hence would belong to its component (H), contradicting (x\in\partial H). Nor can it lie in (D_2), since (x\in\overline H$. Thus (x\in\partial D_2$. Taking a sequence of points of (H) converging to (x) in (5), continuity of both fields from their exterior sides yields
\[
U_1(x)=U_2(x)=0. \tag{6}
\]

The smooth original-boundary regularity in Lemma `lem:elementary-background` gives a continuous $U_1$ on $\overline W$, with bounded value and gradient there, in the exterior sense. Since $W$ is bounded, its restriction is in $H^1(W)$. No smoothness of $\partial W$ has been used. Finally $U_1$ cannot vanish throughout an open component of $W$, by Lemma `lem:physical-field-has-no-open-constant-phase-region`. The nonzero set is therefore nonempty.

# lemma lem:periods-and-lifts

## statement

Let $Q$ be connected and open, and (u\in C^2$Q;\mathbb C$$ be nonvanishing. The periods of $\alpha_u$ on piecewise (C^1) closed curves are integer multiples of (2\pi). If they all vanish, (u/|u|) has a global smooth real phase lift. In particular all periods vanish on a simply connected (Q).

## proof

Locally a smooth argument $\theta$ exists and $\alpha_u=d\theta$. Along a closed curve, successive local arguments can be chosen continuously. Their final value differs from their initial value by $2\pi n$, since their exponentials agree; integration gives that same difference. If all periods are zero, choose a base point $x_0$, an argument $\theta_0$ there, and set
\[
\theta(x)=\theta_0+\int_{x_0}^x\alpha_u.
\]
Connected open subsets of Euclidean space are path connected by piecewise smooth paths. The zero-period condition makes this expression independent of the chosen path. Locally it is a smooth argument, proving the lift assertion. For a simply connected $Q$, homotopy invariance of this integer, or path integration of the locally exact form, makes every loop period zero.

# theorem thm:C014-circulation-obstruction

## statement

Under precisely the original-obstacle hypotheses and definitions in `STATEMENT.md`, every connected component $Q$ of $\{x\in W:U_1(x)\ne0\}$ contains a closed piecewise $C^1$ curve $\gamma$ with
\[
\frac1{2\pi}\oint_\gamma
\operatorname{Im}\!\left(\frac{\nabla U_1}{U_1}\right)\cdot dx
\in\mathbb Z\setminus\{0\}.
\]

## proof

The construction and properties of $W$ follow from Lemma `lem:bounded-discrepancy`. Each $Q$ is nonempty, bounded, connected, and open. The restriction $u=U_1|_Q$ belongs to $C^2(Q)\cap C(\overline Q)\cap H^1(Q)$. It is nonzero throughout $Q$. Its boundary values are zero: a boundary point in $W$ cannot have nonzero $U_1$, because a small connected nonzero neighborhood meeting $Q$ would belong to $Q$; boundary points outside $W$ lie on $\partial W$, where the previous lemma gives zero.

Suppose that every period on $Q$ were zero. Lemma `lem:periods-and-lifts` would give a global phase lift, and Lemma `lem:phase-cutoff` would make it constant. The physical field would then have constant complex phase on the nonempty exterior open set $Q\subset G_1$. Lemma `lem:physical-field-has-no-open-constant-phase-region` excludes that. Some period is therefore nonzero, and it is $2\pi$ times a nonzero integer by Lemma `lem:periods-and-lifts`.

This establishes the scoped necessary condition. The proof does not establish the additional original-class implication that such a winding configuration cannot occur.


# Complete author file: MECHANISM_TESTS_PROOF.md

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


# Complete author file: helper/PROOF.md

# Bounded physical sphere attack

Terminal verdict for this helper assignment: **CHECKPOINT**.

RH_MODE = RETHLAS_ONLY. Allowed history: current input, root task packet,
fresh helper work, and public primary sources. Requested model/effort:
gpt-6-astra / ultra; effective backend unverified. This is author-side research
assistance, not independent verification. No proof verifier was invoked.

The helper read `AGENTS.md` and `data/relay001/continuation_014.md` in full.
No other task's memory, proof, or result was inspected. The initial reference
directory contained no supported reference files.

## Outcome and scope

The physical sound-soft sphere did not produce the requested diagnostic
counterexample. Exact multipole formulas reduce its boundary-zero and
near-boundary current questions to one absolutely convergent Legendre series.
A complete analytic estimate below proves that its normal derivative is
nowhere zero whenever \(0<kR\leq1/4\). No claim is made about all sphere sizes,
all exterior points, or arbitrary smooth obstacles.

Finite double-precision samples found no boundary zero and no negative axial
current. Those samples have no rounding or truncation certificate and provide
neither an exact theorem nor a numerical certificate.

The first unresolved implication for this bounded attack is:

> Does the full physical sphere series, for some \(a>0\), produce either
> \(q_a(\mu)=0\) at a boundary angle, or negative axial current at an exterior
> point?

The boundary-zero branch would require \(a>1/4\) by the theorem below;
the current branch has not been ruled out even for small spheres.
This is a single disjunctive diagnostic task. The original uniqueness versus
exact-counterpair alternative remains wholly unresolved by this report.

## Definitions and hypotheses

Fix the original \(k>0\) and \(d\in S^2\). Let \(D=B_R(0)\), where \(R>0\),
and let \(U=e^{ikx\cdot d}+u^s\) be its physical sound-soft total field.
Set

\[
 a=kR,\qquad s=k|x|,\qquad \mu=\frac{x\cdot d}{|x|}.
\]

The outward obstacle normal is radial. Write

\[
 q(\mu)=\partial_r U(R,\mu),\qquad
 J=\operatorname{Im}(\overline U\nabla U),\qquad J_d=J\cdot d.
\]

The obstacle is bounded, open, real analytic (hence smooth), and has connected
exterior. The incidence has coefficient exactly one. The scattered field
below is outgoing. These are genuine examples in the original physical class;
the smallness condition is explicitly an extra condition for the local bound.
No coordinate transformation or change of incident amplitude is needed.

## Elementary dependencies and public source grounding

The formulas use \(P_n\), the Legendre polynomial with \(P_n(1)=1\), the
spherical Bessel functions \(j_n,y_n\), and the outgoing spherical Hankel
function \(h_n=j_n+i y_n\). All arguments used in estimates are positive real.

Public primary reference: NIST Digital Library of Mathematical Functions,
Chapter 10. This is an online mathematical reference, not an arXiv research
paper: `paper_id = NIST-DLMF`, `arXiv_id = not applicable`.

The exact imported identities are:

1. `theorem_id = equation 10.49.6`, together with 10.49.1:
   \[
   h_n(s)=e^{is}\sum_{m=0}^{n}i^{m-n-1}
       \frac{(n+m)!}{2^m m!(n-m)!s^{m+1}},\qquad n\geq0,
   \]
   for nonzero \(s\). Source: <https://dlmf.nist.gov/10.49.E6>.
2. `theorem_id = equation 10.50.1`:
   \[
   j_n(s)y_n'(s)-j_n'(s)y_n(s)=s^{-2}.
   \]
   Source: <https://dlmf.nist.gov/10.50.E1>. Consequently
   \(j_nh_n'-j_n'h_n=i/s^2\).
3. `theorem_id = equation 10.60.7`:
   \[
   e^{is\mu}=\sum_{n=0}^{\infty}(2n+1)i^n j_n(s)P_n(\mu),
   \qquad s\in\mathbb R,\quad -1\leq\mu\leq1.
   \]
   Source: <https://dlmf.nist.gov/10.60.E7>.

Here a prime on a Bessel function differentiates its scalar argument, not
physical radius. The \(h_n^{(1)}\) convention is outgoing for the problem's
Sommerfeld sign. The finite Hankel formula directly gives that convention.
The Wronskian can also be obtained from the radial ODE, its \(n=0\) values,
and the recurrence. The plane-wave identity follows by projecting onto
Legendre polynomials and using Rodrigues' formula. Thus none of these
identities introduces an obstacle uniqueness theorem or a hidden hypothesis.
The magnitude identity used below is derived here from the radial ODE;
it agrees with DLMF 10.49.17--18 but is not taken on trust from a paper.

The theorem-search query was:
“For a sound-soft spherical obstacle in three dimensions with one incident
plane wave, the total-field normal derivative has a zero or the axial
probability/acoustic current Im\(conjugate(u) partial_z u\) becomes negative.”
Its six results did not settle this diagnostic. In particular, a polyhedral
physical-optics approximation was not substituted for an exact sphere theorem.
The fallback web search located the DLMF identities above. No research-paper
theorem was imported and no literature-download requirement was triggered.

# Lemma: Exact Hankel magnitude bound

## Statement

For every integer \(n\geq0\) and every real \(s>0\), with \((-1)!!=1\),

\[
 |h_n(s)|^2=s^{-2}\sum_{m=0}^{n}
 \frac{(2m)!(n+m)!}{4^m(m!)^2(n-m)!}\,s^{-2m},
 \qquad
 |h_n(s)|\geq\frac{(2n-1)!!}{s^{n+1}}.
 \tag{3}
\]

## Proof

Put \(w(s)=s h_n(s)\) and \(L=n(n+1)\). The radial ODE becomes
\(w''+(1-L/s^2)w=0\). For real \(s>0\), \(v=|w|^2\) satisfies

\[
 v'''+4(1-L/s^2)v'+4L s^{-3}v=0.
\]

The finite Hankel formula implies that \(v\) is a finite polynomial in
\(s^{-2}\), with constant coefficient one. Odd inverse powers cancel
between conjugate terms. Write \(v=\sum_{m=0}^{n}c_m s^{-2m}\).
Equating coefficients in the displayed ODE yields

\[
 c_0=1,\qquad
 c_{m+1}=\frac{(2m+1)(n-m)(n+m+1)}{2(m+1)}c_m.
\]

Induction gives the coefficients in (3). They are nonnegative, and the
highest coefficient is
\(c_n=[(2n)!/(2^n n!)]^2=[(2n-1)!!]^2\).
Keeping that one term gives the lower bound. This calculation is independent
of the scattering series and proves the bound used in its convergence check.

# Lemma: Exact sphere field and normal derivative

## Statement

Under the definitions above,

\[
 U(r,\mu)=\sum_{n=0}^{\infty}(2n+1)i^n
 \left[j_n(kr)-\frac{j_n(a)}{h_n(a)}h_n(kr)\right]P_n(\mu),
 \tag{1}
\]

and

\[
 q(\mu)=-\frac{ik}{a^2}\sum_{n=0}^{\infty}
       \frac{(2n+1)i^n}{h_n(a)}P_n(\mu).
 \tag{2}
\]

The normal-derivative series converges absolutely, uniformly in
\(\mu\in[-1,1]\), together with each fixed angular derivative.

## Proof

The separated radial equation is
\(s^2f''+2sf'+(s^2-n(n+1))f=0\).
The regular incident mode is \(j_n\) and the outgoing scattered mode is
\(h_n\). Since the Wronskian forbids \(j_n(a)=y_n(a)=0\), \(h_n(a)\ne0\).
The Dirichlet boundary value selects the coefficient
\(-j_n(a)/h_n(a)\), giving (1). Each mode vanishes at \(r=R\).
The scattered series is outgoing, and therefore this is the physical
solution by uniqueness of exterior Dirichlet scattering.

For explicit convergence bounds, Rodrigues' formula followed by integration
by parts gives

\[
 j_n(s)=\frac{s^n}{2^{n+1}n!}\int_{-1}^{1}e^{ist}(1-t^2)^n\,dt,
 \qquad |j_n(s)|\leq\frac{s^n}{(2n+1)!!}.
\]

The finite Hankel formula bounds its modulus by
\(e^s(2n-1)!!/s^{n+1}\): after dividing its coefficients by its leading
coefficient, the coefficient \(j\) places below the leading term is at most
(1/j!). Combined with the lower bound for \(|h_n(a)|\) proved in the preceding
lemma, these estimates give normally convergent scattered series, with
derivatives, on each compact annulus \(R\leq r\leq M\).
They also justify the radiation condition: for \(s\geq s_0>a\), bound each
inverse-power polynomial in \(s h_n(s)e^{-is}\) by its value with all
coefficients made positive at \(s_0\). The preceding coefficient estimates
give a summable bound after multiplication by the scattering coefficients,
also after differentiating the inverse-power polynomial. Dominated
convergence then gives the outgoing \(e^{is}/s\) expansion and its derivative.

Differentiating (1) at \(r=R\), the radial factor is

\[
 k\left(j_n'(a)-\frac{j_n(a)h_n'(a)}{h_n(a)}\right)
 =-\frac{ik}{a^2h_n(a)}.
\]

This proves (2). The lower bound in the preceding lemma majorizes the \(n\)th
term by \(k(2n+1)a^{n-1}/(2n-1)!!\). The resulting series converges for
each fixed \(a>0\); any fixed angular derivative only adds a polynomial
factor in \(n\). This proves the stated convergence. The preceding magnitude lemma is independent of this scattering representation.

# Lemma: Boundary current expansion

## Statement

Define \(Q(\mu)=\operatorname{Im}(\overline{q(\mu)}q_\mu(\mu))\).
For fixed \(-1<\mu<1\) and outward radial distance \(t=r-R\downarrow0\),

\[
 J_d(R+t,\mu)=\frac{t^2}{R}(1-\mu^2)Q(\mu)+O(t^3).
 \tag{4}
\]

At either pole \(\mu=\pm1\),

\[
 J_d(R+t,\mu)=\frac{2t^3}{3R^2}Q(\mu)+O(t^4).
 \tag{5}
\]

In particular, a strictly negative value of \(Q\) would rigorously force
negative axial current at nearby exterior points of this physical sphere.

## Proof

Because \(U=0\) on the sphere, its angular derivatives there vanish.
The Helmholtz equation and its radial derivative give

\[
 U_{rr}(R)=-2q/R,\qquad
 U_{rrr}(R)=(6/R^2-k^2)q-R^{-2}\Delta_{S^2}q.
\]

Taylor expansion therefore yields

\[
 \operatorname{Im}(\overline U U_r)
 =-\frac{t^3}{3R^2}\operatorname{Im}(\overline q\Delta_{S^2}q)+O(t^4),
\]

and

\[
 \operatorname{Im}(\overline U\nabla_{S^2}U)
 =t^2\operatorname{Im}(\overline q\nabla_{S^2}q)+O(t^3).
\]

The axial derivative is
\(\partial_d=\mu\partial_r+(1-\mu^2)r^{-1}\partial_\mu\),
which proves (4). At a pole, the second term vanishes and
\(\Delta_{S^2}q=-2\mu q_\mu\), proving (5).
These formulas do not assert that \(Q\geq0\).

# Theorem: Explicit small-sphere normal-derivative lower bound

## Statement

For the coefficient-one incident field \(e^{ikx\cdot d}\), fixed \(k>0\),
and the physical sound-soft obstacle \(B_R(0)\subset\mathbb R^3\), if
\(0<kR\leq1/4\), then

\[
 |\partial_\nu U(R\omega)|\geq\frac{4}{31R}>0
 \qquad\text{for every }\omega\in S^2.
 \tag{6}
\]

## Proof

Put \(a=kR\). The \(n=0\) term of (2) is exactly
\(q_0=k e^{-ia}/a\). Since \(|P_n(\mu)|\leq1\), (3) gives

\[
 \frac{|q-q_0|}{k/a}
 \leq\sum_{n=1}^{\infty}b_n,
 \qquad b_n=\frac{(2n+1)a^n}{(2n-1)!!}.
\]

Here \(b_1=3a\), and for every \(n\geq1\),

\[
 \frac{b_{n+1}}{b_n}
 =a\frac{2n+3}{(2n+1)^2}\leq\frac{5a}{9}.
\]

Consequently

\[
 \sum_{n=1}^{\infty}b_n\leq\frac{3a}{1-5a/9}
 \leq\frac{27}{31}
 \qquad(0<a\leq1/4).
\]

The reverse triangle inequality now gives
\(|q|\geq(k/a)(1-27/31)=4/(31R)\), as claimed.
No floating-point statement enters this proof.

## Computation and reproducibility

The source `helper/sphere_scan.py` uses only Python standard-library
arithmetic, `math`, and `cmath`. It implements upward spherical Hankel
recurrence, a downward recurrence normalized by the elementary \(j_0,j_1\)
values for the incident coefficients, Legendre recurrence and its derivative,
and the exact formulas above truncated at
\(N=\lfloor a+12a^{1/3}+35\rfloor\).

Its boundary scan used \(a=0.2,0.4,\ldots,100\), with
\(\mu=-1,-0.995,\ldots,1\). Its exterior scan used
\(a=0.5,1,\ldots,50\), \(s-a=0.1,0.2,\ldots,10\), and
\(\mu=-1,-0.98,\ldots,1\). It uses dimensionless \(k=1\); for the original
fixed \(k\), the tested sphere has radius (a/k), and axial current is
multiplied by the positive factor \(k\), so this normalization preserves its
sign and coefficient-one incidence.

The boundary samples had positive computed \(Q\); their minimum computed
value was approximately \(4.28059\times10^{-7}\). The smallest sampled
computed \(|q|\) was approximately \(2.14444\times10^{-5}\). The exterior
samples had positive computed axial current, with the smallest approximately
\(5.74016\times10^{-11}\). The latter small value is particularly unsuitable
for interpretation without a rounding analysis. No sample establishes an
infinite-dimensional positivity theorem, and a missed zero or sign change
between samples is not excluded.

Run the two exploratory scans from this workspace in PowerShell:

```powershell
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' results/relay001/continuation_014/helper/sphere_scan.py
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' results/relay001/continuation_014/helper/sphere_scan.py field
```

The actual raw outputs are preserved in
`logs/relay001/continuation_014/helper/sphere_scan.log` and
`logs/relay001/continuation_014/helper/sphere_field_scan.log`.
The attempted imports of `scipy` and `mpmath` failed in the allowed installed
interpreter. No packages, runtimes, or replacement interpreters were installed.
Attempts to download the three DLMF equation TeX files returned HTTP 403.
The formulas were read on their public HTML pages through the web tool;
no unsuccessful download is represented as an available local source.

## Failed attack and handoff limitation

The attempted diagnostic was to force \(Q<0\), which by (4)--(5) would
immediately falsify pointwise axial-current monotonicity for a physical sphere.
The scan did not furnish such a point. A second finite scan directly searched
the exterior current and also failed to furnish one. This is missing
counterexample evidence, not proof that either sign claim holds.

The exact small-sphere theorem only excludes a boundary-zero counterexample
in the stated small subclass. It does not establish a phase lift in an
arbitrary bounded chamber, does not control winding around interior nodal
sets, and does not construct or exclude an isoscattering obstacle pair.
The root has separately reported a phase-lift route that does not require
pointwise current positivity or boundary-normal nonvanishing; that route was
not independently verified by this helper and is not a dependency here.


# Complete author file: PUBLIC_SOURCES.md

# C014 public-source register

Read after the native preliminary judgment. No retained project proof was requested or imported. Sources are primary publications or primary mathematical reference pages.

## Kirsch 1993 — research context, not a dependency of the winding theorem

- paper_id: Kirsch1993
- Title: The domain derivative and two applications in inverse scattering theory
- Journal: Inverse Problems 9 (1993), 81–96
- DOI: https://doi.org/10.1088/0266-5611/9/1/005
- Primary copy: https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf
- theorem_id: Theorem 2.1
- arXiv id: not applicable
- Local PDF/text: data/relay001/continuation_014.refs/downloads/Kirsch1993.pdf and Kirsch1993.txt.

The set-up uses a \(C^2\) boundary \(\Gamma=\partial\Omega\) of a bounded connected obstacle, fixed \(k,d\), and the physical coefficient-one plane-wave exterior Dirichlet solution \(U\in H^1_{\mathrm{loc}}\). For real \(a\in C^2(\Gamma;\mathbb R^3)\), the derivative of its far field under \(\Gamma_\varepsilon=\{x+\varepsilon a(x):x\in\Gamma\}\) exists uniformly in observation direction and is the far field of the outgoing Helmholtz solution with trace \(-(a\cdot\nu)\partial_\nu U\).

Section 2's proof was read through its fixed-domain pullback, exact outer Dirichlet-to-Neumann operator, and differentiated boundary trace. It supports the local deformation calculation. An injective derivative does not establish a unique global fiber. No connected-obstacle restriction from this source is inserted into the winding theorem.

## Ikehata 2012 — diagnostic supersolution method

- paper_id: Ikehata2012
- Title: On uniqueness in the inverse obstacle problem via the positive supersolutions of the Helmholtz equation
- Journal: Inverse Problems 28 (2012), 035007
- DOI: https://doi.org/10.1088/0266-5611/28/3/035007
- arXiv id: 1912.05139v1
- Primary URL: https://arxiv.org/abs/1912.05139
- theorem_id used for diagnostic comparison: Lemma 2.1
- Local PDF/text: data/relay001/continuation_014.refs/downloads/Ikehata1912.05139.pdf and Ikehata1912.05139.txt.

Complete lemma: let \(k_0>0\), and let \(v\in C^2(\Omega;\mathbb R)\) be strictly positive with \(\Delta v+k_0^2v\le0\) on the open ambient domain. If \(U\) is bounded, open and connected with \(\overline U\subset\Omega\), \(0<k\le k_0\), and \(u\in C^2(U)\cap C(\overline U)\) satisfies \((\Delta+k^2)u=0\) and \(u=0\) on \(\partial U\), then \(u=0\).

The proof divides by \(v\), using
\[
\operatorname{div}(v^2\nabla(u/v))=v\Delta u-u\Delta v,
\]
and applies the maximum principle. The statement, proof, surrounding obstacle definitions, and appendix were read. Positivity on an ambient neighborhood and the differential-inequality sign are essential. Neither is supplied by the original target; the physical modulus has the opposite sign away from zeros. This result is not imported into PROOF.md.

## DLMF — bounded helper's special-function identities

- paper_id: NIST-DLMF
- arXiv id: not applicable
- theorem_ids: 10.49.6 with 10.49.1; 10.50.1; 10.60.7.
- Primary URLs: https://dlmf.nist.gov/10.49.E6 ; https://dlmf.nist.gov/10.50.E1 ; https://dlmf.nist.gov/10.60.E7 .

The helper's report gives the complete formulas, arguments, outgoing convention, convergence checks and independent derivation of its magnitude inequality. These support only its physical sphere calculation. Its attempted TeX downloads returned HTTP 403; no downloaded TeX file is claimed. The primary HTML equations were read through the web tool.

## Excluded claimed solution

The primary page https://arxiv.org/abs/1610.03237v8 states that Genqian Liu's paper is withdrawn and that its main proof has a gap. Only that current status page was read; no theorem from the paper is used. A search-result abstract claiming uniqueness was not accepted as mathematical evidence.

## Search outcome

Native theorem searches were made for the physical shape derivative, original fixed-plane zero boundaries, the phase-lift lemma, and the spherical-shell deformation obstruction. Returned multi-incidence, electromagnetic, penetrable-corner and unrelated spectral theorems did not match the hypotheses. Raw saved responses and web results are under logs/relay001/continuation_014. Retrieval failure was treated as missing support, and the subsequent arguments were derived directly.


# Complete author file: RESEARCH.md

# C014 research record

RH_MODE = RETHLAS_ONLY. Allowed history: the full current input, initially empty supplied reference directory, public primary literature, and fresh work in this lane. Requested model/effort: gpt-6-astra / ultra; effective backend unverified. The preliminary judgment was appended to native memory before public proofs were read. No prior project proof or other task memory was read.

## Independently chosen method

The initial alternatives were boundary-current continuation, paired real/imaginary eigenfunctions, and exact source synthesis. The first was selected. The work was conducted directly on complete physical Dirichlet boundaries; no upper-halfspace angular-spectrum test was performed.

The current proof route is:

1. Equal far fields give a common physical field in the unbounded common exterior.
2. A distinct pair creates a bounded discrepancy with zero boundary trace.
3. On a bounded nonzero component, a global phase lift forces constant phase, by the amplitude-cutoff energy proof.
4. Constant phase on an exterior open region contradicts the coefficient-one plane wave.
5. Hence every bounded nonzero discrepancy component must have a nonzero integer phase period.

Steps 1–5 are fully derived in PROOF.md. The proposed next step, excluding these periods using the complete physical boundary and radiation conditions together, has not been justified.

## Why the initial shape-derivative route was insufficient

Formally, for a real normal speed \(h\), the outgoing first variation has trace
\[
u'[h]=-h\,q,\qquad q=\partial_\nu U.
\]
If its far field is zero, outgoing uniqueness gives \(h q=0\). The normal derivative cannot vanish on an open boundary patch: otherwise both Cauchy data would be zero there, zero-extension gives a local Helmholtz solution, and continuation contradicts the plane wave. Thus a continuous normal speed in the derivative kernel is zero. Kirsch's domain-derivative proof supplies the standard rigorous setting for this observation; its scope and assumptions are recorded in PUBLIC_SOURCES.md.

This does not prove global injectivity. The elementary map \(t\mapsto(\cos t,\sin t)\) has injective derivative everywhere and repeats its values. This example tests the abstract inference only; it is not an obstacle example. No Banach-space inverse theorem has been invoked from derivative injectivity alone.

## The phase proof was strengthened during the attempt

An initial version would have assumed a nonzero boundary derivative, a nonvanishing normalized field, and a bounded phase. Those assumptions were unnecessary. Testing \(\operatorname{div}J=0\) with
\[
\chi(|u|/\varepsilon)\arctan\theta
\]
uses compact interior support, a bounded function of the phase, and the finite total Dirichlet energy. It establishes the final lemma without regularity assumptions on the discrepancy boundary or bounds on the phase. This is why the original-class reduction does not insert obstacle topology or spectral simplicity.

## Counterexample attacks on the critical implications

The outgoing monopole in M1 has exactly the prescribed plane-wave incidence and real outgoing behavior, yet has a simple vortex ring. It falsifies the claim that those asymptotics alone imply zero phase winding. Its zero set has no complete obstacle boundary.

The standing dipole in M2 has two full analytic zero spheres, independent real and imaginary parts, and zero boundary current, yet has nonzero phase winding. It falsifies the claim that the bounded Dirichlet PDE and boundary current alone provide a phase lift. Its incidence is not the target plane wave.

These examples satisfy different proper subsets of the necessary conditions. Neither has been promoted to an obstacle counterpair. They identify the need for a theorem using the complete boundary and physical infinity conditions jointly.

## Attempted repair by a positive supersolution

Write \(U=\rho e^{i\theta}\) locally away from zeros. The real part of the Helmholtz equation gives the exact identity
\[
\Delta\rho+k^2\rho=\rho|\nabla\theta|^2\ge0.
\]
The positive-supersolution uniqueness method needs a positive real function with the opposite inequality. Substituting the physical amplitude therefore has the wrong sign, even before the zeros and the global phase obstruction are considered. The precise external lemma and the reason it needs its extra hypothesis are recorded in PUBLIC_SOURCES.md. No ambient size bound or positive supersolution is part of the original target.

## Attempted counterpair repair by moving the two zero spheres

The real standing wave \(w_0=\sin(kr)/(kr)\) has zero scattering from both \(B_{\pi/k}\) and \(B_{2\pi/k}\) for incidence \(w_0\). To try to reach the exact plane wave, use \(p_t=(1-t)w_0+t p_d\) and allow both boundaries to move.

The first boundary variations are real multiples of the real radial derivatives of \(w_0\). Hence the imaginary common field variation would have zero trace on both original spheres, but asymptotic \(\sin(kx\cdot d)+O(1/r)\). The radial energy identity kills all sufficiently large angular degrees on the shell; the remaining finite sum decays as \(1/r\). This contradicts the required asymptotic. M3 supplies the complete argument and its differentiability boundary.

Thus a natural exact auxiliary pair cannot be lifted by this smooth incidence-and-shape continuation. This is a failed construction mechanism, not a proof that all original pairs are impossible.

As a counterexample attack on overextending that conclusion, replace the target plane wave by its real part. The entire real field \((1-t)w_0+t\cos(kx\cdot d)\) has two analytic zero radial graphs by the implicit-function theorem, since \(w_0'\) is nonzero on both original spheres. The two enclosed obstacles have exactly zero scattered fields for this auxiliary incidence. M4 gives all details. Thus real perturbations really do deform the pair; the imaginary plane-wave condition is decisive in the failed original-target attempt.

## Single bounded helper

The helper independently attacked sphere normal-derivative zeros and local axial-current negativity for the actual physical plane-wave solution. Its exact result is
\[
|\partial_\nu U|\ge \frac4{31R}>0\quad(0<kR\le1/4).
\]
The report contains its full derivation, imported special-function identities and scope checks. Its finite scans found no diagnostic counterexample. All scan values remain heuristic; no rounding or truncation certificate was produced.

That helper result is not needed for the phase theorem, and neither current positivity nor normal-derivative nonvanishing has been assumed in the original-class argument. The helper was not an independent final verifier.

## First open arrow

> The physical coefficient-one incident wave, outgoing condition, and complete admissible zero boundaries exclude the bounded phase-winding discrepancy configuration in STATEMENT.md.

This is missing proof, not a demonstrated false original claim. The three exact auxiliary failures do not settle it. A physical vortex field without a complete zero boundary, a standing-wave counterpair, a local sphere estimate, and a favorable scan all leave this same original-class arrow open.


# Complete accompanying file: sphere_scan.py

```python
"""Fresh exploratory double-precision sphere scan; NOT a certificate."""
import cmath
import math
import json

def hankel(x, nmax):
    out = [-1j * cmath.exp(1j*x)/x]
    if nmax:
        out.append(-cmath.exp(1j*x)*(1+1j/x)/x)
    for n in range(1, nmax):
        out.append((2*n+1)/x*out[-1]-out[-2])
    return out

def legendre(mu, nmax):
    p, dp = [1.0], [0.0]
    if nmax:
        p.append(mu)
        dp.append(1.0)
    for n in range(1, nmax):
        p.append(((2*n+1)*mu*p[-1]-n*p[-2])/(n+1))
        dp.append(((2*n+1)*(p[-2]+mu*dp[-1])-n*dp[-2])/(n+1))
    return p, dp

def q_coeff(a):
    nmax = int(a + 12*a**(1/3) + 35)
    h = hankel(a, nmax)
    return [-1j*(2*n+1)*1j**n/(a*a*h[n]) for n in range(nmax+1)]

def q_eval(co, mu):
    p, dp = legendre(mu, len(co)-1)
    q = sum(c*t for c,t in zip(co,p))
    qp = sum(c*t for c,t in zip(co,dp))
    return q, qp

def bessel_j(a, nmax):
    nm = nmax + int(a) + 100
    vals = [0.0]*(nm+2)
    vals[nm]=1.0
    for n in range(nm,0,-1):
        vals[n-1] = (2*n+1)/a*vals[n]-vals[n+1]
        if abs(vals[n-1])>1e150:
            vals = [t*1e-150 for t in vals]
    j0 = math.sin(a)/a
    j1 = math.sin(a)/a**2-math.cos(a)/a
    scale = j0/vals[0] if abs(j0)>abs(j1) else j1/vals[1]
    return [v*scale for v in vals[:nmax+1]]

def scatter_coeff(a):
    nmax = int(a+12*a**(1/3)+35)
    h = hankel(a,nmax)
    j = bessel_j(a,nmax)
    return [-(2*n+1)*1j**n*j[n]/h[n] for n in range(nmax+1)]

def field_eval(co,r,mu):
    p,dp=legendre(mu,len(co)-1)
    h=hankel(r,len(co))
    u=cmath.exp(1j*r*mu)
    dz=1j*u
    for n,c in enumerate(co):
        hp=n/r*h[n]-h[n+1]
        u += c*h[n]*p[n]
        dz += c*(mu*hp*p[n]+(1-mu*mu)/r*h[n]*dp[n])
    return u,dz

def field_scan():
    best=(float('inf'),)
    for ia in range(1,101):
        a=ia/2
        co=scatter_coeff(a)
        local=(float('inf'),)
        for ir in range(1,101):
            r=a+ir/10
            for im in range(101):
                mu=-1+im/50
                u,dz=field_eval(co,r,mu)
                v=((u.conjugate()*dz).imag,a,r,mu,u.real,u.imag,dz.real,dz.imag)
                if v[0]<local[0]: local=v
                if v[0]<best[0]: best=v
        print(json.dumps({'local':local,'best':best}),flush=True)
        if best[0]<-1e-5: break

def run():
    best = (float('inf'),)
    near_zero = (float('inf'),)
    for ia in range(1,501):
        a = ia/5
        co = q_coeff(a)
        local = (float('inf'),)
        for im in range(401):
            mu = -1+im/200
            q, qp = q_eval(co,mu)
            phase_current = (q.conjugate()*qp).imag
            ratio = phase_current/(abs(q)**2) if q else float('nan')
            v = (phase_current,a,mu,q.real,q.imag,ratio)
            if v[0] < local[0]: local=v
            if v[0] < best[0]: best=v
            z=(abs(q),a,mu,q.real,q.imag)
            if z[0] < near_zero[0]: near_zero=z
        if ia % 25 == 0 or local[0] < -1e-8:
            print(json.dumps({'local_min_phase_current':local,'best':best,'near_zero':near_zero}),flush=True)
            if local[0] < -1e-8: break

if __name__=='__main__':
    import sys
    field_scan() if len(sys.argv)>1 and sys.argv[1]=='field' else run()

```


# Fresh complete verification boundary

Audit the COMPLETE THREE statements, their complete proofs and all included mathematical mechanism claims. No prior PASS is a premise. The full-class phase-winding necessary condition was independently rederived but already existed as A M8; do not certify novelty or original uniqueness. Check rough discrepancy topology and all-component compact-support phase-cutoff arguments. Check M1 exact outgoing normalization, complete zero set and local loop orientation; M2 entire standing dipole, roots and connected nonzero shell, with wrong incidence explicitly distinguished; M3 the two-real-sphere finite-angular-mode obstruction for every 0<a<b and the stated differentiable deformation corollary (its differentiability properties are explicit assumptions, not a theorem for arbitrary paths); M4 exact real-incident zero-scattering deformation and global analytic radial graphs, never the original plane. Audit every identity and estimate in the helper's complete report, including the radial-current Taylor coefficients, infinite-sum convergence/radiation, derived positive Hankel modulus recurrence, and all-angle 4/(31R) bound for kR<=1/4. The numerical scans are expressly heuristic and no sign or infinite conclusion follows from them. The source register's theorems may support only their stated hypotheses; verify the cited exact identities and applicability if used. The original problem allows disconnected obstacles/boundaries with connected individual exteriors, fixed k,d and unit same plane; neither alternative is solved by these scoped results. Report errors/gaps rather than silently narrowing or repairing the statements.


Use AGENTS.md to verify the above proof for the statement.
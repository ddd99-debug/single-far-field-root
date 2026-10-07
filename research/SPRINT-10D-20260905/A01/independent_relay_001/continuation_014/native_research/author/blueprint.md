# C014 working blueprint — original target unresolved

Terminal verdict: CHECKPOINT. The scoped derivation below awaits controller-owned fresh verification. It is not the original endpoint.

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

# theorem thm:original-fixed-plane-target

## statement

Fix the already specified real number k > 0 and direction d in S^2. Work in R^3.

An admissible obstacle is a bounded open set D with C-infinity boundary and connected exterior G_D = R^3 \ closure(D). Do not assume that D itself or its boundary is connected. There is no convexity, analyticity, star-shapedness, symmetry, nesting, diameter, spectral-multiplicity or finite-parameter restriction.

The incident field is exactly p_d(x) = exp(i k x dot d), with coefficient one. For each admissible D, let U_D = p_d + u_D^s be the physical sound-soft solution: (Delta + k^2)u_D^s = 0 in G_D, U_D = 0 on boundary(D), and u_D^s satisfies the outgoing Sommerfeld radiation condition. Use the same far-field normalization for every obstacle. The measured data are the full complex function U_D^infinity(hat_x; d, k) for every observation direction hat_x in S^2.

Resolve either of these exact alternatives:

A. For every admissible D1,D2 at these fixed k,d, equality of their full complex far-field functions implies D1 = D2.

B. Construct two distinct admissible D1,D2 for these same fixed k,d and this same coefficient-one plane wave with exactly identical full complex far fields.

A real-analytic counterexample is acceptable because it belongs to the stated smooth class. A theorem restricted to a special class is only a scoped result, not alternative A. Coordinate rotations or scaling may be auxiliary normalizations only if their exact transformation back to the fixed target, including incident amplitude and far-field equality, is proved.

No replacement by a different incident field, several incidences, several frequencies, arbitrary boundary data, near-field measurements, intensity-only data, approximate equality, finite-mode matching or floating-point residual is a terminal solution. Auxiliary models may be used to test a mechanism but must be labeled as auxiliary and not substituted for the physical problem.

## proof

Not established. The first open arrow is: the physical coefficient-one incident wave, outgoing condition, and complete admissible zero boundaries exclude the bounded phase-winding discrepancy configuration in STATEMENT.md. Neither original alternative is claimed, and no verified blueprint is created.

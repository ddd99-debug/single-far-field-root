# Scope and source context

This is an exact counterexample to an auxiliary continuation claim, not an equal-data sound-soft obstacle pair. It preserves the prescribed single plane, the fixed frequency, smooth bounded domains with connected exteriors, Helmholtz throughout each exterior, outgoing radiation and full complex far-field equality. The homogeneous Dirichlet boundary condition fails explicitly for both fields.

Background source: Gerald Kaiser, *Making electromagnetic wavelets*, paper_id=Kaiser2004_MakingWavelets, arXiv id=math-ph/0402006, theorem_id=Section 1 equations (1), (8)–(16) and Section 4 equation (44). [Primary paper](https://arxiv.org/abs/math-ph/0402006). Local PDF/text: autonomous_epoch_001/sources/math-ph0402006.pdf and .txt. Sections 1 and the derivation around (44) were read. The complete relevant geometric assertion is: the complex distance sigma squared=(x-i a) dot (x-i a) has a real branch circle; a bounded spanning cut selects a branch agreeing with positive radial distance at infinity; deforming the cut preserves that exterior branch while reversing its sign in the swept region. The paper concerns pulsed scalar and electromagnetic fields and source distributions, not homogeneous sound-soft obstacles. We use its branch geometry as background and prove every needed claim directly below, including the time-harmonic equation. No theorem about electromagnetic fields is imported into the acoustic problem.

# definition def:explicit-domains-and-radicand

## statement

Fix the original k>0 and d in S2. Choose any real unit vector e, use z=x dot e and rho squared=|x| squared-z squared, and set

\[
a=1/k,\quad \varepsilon=a/10,\quad
\eta(t)=\begin{cases}e^{-1/t},&t>0,\\0,&t\leq0,\end{cases}
\]

\[
\chi(s)=\frac{\eta(1/4-s)}{\eta(1/4-s)+\eta(s-1/16)}.
\]

The denominator is positive for every real s. This defines a smooth function equal to one for s<=1/16 and zero for s>=1/4, with values in [0,1]. Define

\[
D_1=\left\{\frac{\rho^2}{4a^2}+\frac{z^2}{\varepsilon^2}<1\right\},
\qquad
D_2=\left\{\frac{\rho^2}{4a^2}+
\frac{(z-a\chi(\rho^2/a^2))^2}{\varepsilon^2}<1\right\},
\tag{1}
\]

and

\[
f(x)=\rho^2+(z-ia)^2.
\tag{2}
\]

# lemma lem:domain-and-root-existence

## statement

The domains (1) are distinct bounded open sets with smooth one-sided boundaries and connected, simply connected exteriors G1,G2. The zero set of f is the circle C={rho=a,z=0}, contained strictly inside both domains. On each exterior there is a unique smooth complex square root Rj of f selected by

\[
R_j(r\omega)=r-ia(\omega\cdot e)+O(r^{-1})\quad(r\to\infty).
\tag{3}
\]

It is real analytic in the exterior and locally extends smoothly across every boundary point. The two roots agree outside a sufficiently large ball.

## proof

D1 is an ellipsoid. The global smooth diffeomorphism

\[
T(x_\perp,z)=(x_\perp,z+a\chi(|x_\perp|^2/a^2))
\]

has inverse given by subtracting the same shift and maps D1 onto D2, and G1 onto G2. Thus both domains have the claimed smoothness, boundedness and topology. The exterior of an ellipsoid is diffeomorphic to the exterior of a ball, which deformation retracts onto S2 and is connected and simply connected. The two domains differ on the axis, where their interior z intervals are respectively (-epsilon,epsilon) and (a-epsilon,a+epsilon).

The imaginary part of f is -2az, and at z=0 its real part is rho squared-a squared. This proves the zero-circle assertion. At C, chi(1)=0 and each left side in (1) is 1/4<1, so C lies strictly inside both domains.

On a connected simply connected domain where f is nonzero, its local analytic square roots can be continued consistently along paths: changing a path through a homotopy does not change the endpoint branch, since sufficiently small homotopy rectangles lie in neighborhoods with a fixed local square root. Every closed path contracts, so the continuation is single-valued. Equivalently, integration of the closed complex one-form df/(2f) gives a global primitive and exponentiation gives the chosen root. The ratio of two roots is a continuous function with values in {1,-1}; it is constant on the connected domain. This proves existence and uniqueness after a value is fixed near infinity.

For large r, the convergent square-root expansion with leading sign positive is

\[
r\sqrt{1-2ia(\omega\cdot e)/r-a^2/r^2}
=r-ia(\omega\cdot e)+O(r^{-1}),
\]

uniformly in omega. It specifies the same branch for both exteriors. Local analyticity follows from the nonvanishing radicand. At a boundary point, f remains nonzero in a small ball, and the local exterior in this ball is connected. Its root agrees with one of the two analytic local roots there, and that root extends across the boundary. This proves the stated boundary regularity as well.

# lemma lem:opposite-roots-in-a-hidden-component

## statement

Let x0=(a/2)e. Then x0 belongs to G1 intersect G2, R1(x0)=a/2-ia and R2(x0)=-a/2+ia. The connected component H of G1 intersect G2 containing x0 is bounded, and R2=-R1 throughout H. If E is the unbounded common-exterior component, R2=R1 throughout E.

## proof

The axis intervals computed above show that a/2 lies outside both closed domains. The positive axis z>=a/2 lies entirely in G1. There f=(z-ia)^2, and the root continued from positive infinity is R1=z-ia.

The whole axis segment z<=a/2 lies in G2: the only excluded axis interval for D2 is [a-epsilon,a+epsilon], above a/2. At negative infinity the positive-radial root is -z+ia, and analytic continuation up this axis gives R2=-z+ia at x0. There is no zero of f on the real axis.

On the common exterior, R2/R1 is a continuous {1,-1}-valued function, hence constant on each connected component. It is -1 on H and +1 outside a large ball. A component with sign -1 cannot meet that ball exterior and is therefore bounded. The ball exterior is connected and belongs to the unique unbounded component E; hence the sign there and throughout E is +1. This establishes the hidden component without assuming the whole common exterior connected or using an unsupported gluing principle.

# lemma lem:full-exterior-helmholtz-and-far-field

## statement

Put

\[
A=\frac{\sqrt{a^2+\varepsilon^2}}{4}e^{-ka}>0,
\qquad
s_j(x)=A\frac{e^{ikR_j(x)}}{R_j(x)},\quad
U_j(x)=e^{ikx\cdot d}+s_j(x)\qquad(x\in G_j).
\tag{4}
\]

Each Uj solves Helmholtz throughout Gj and is smooth up to its boundary. Each sj satisfies the outgoing Sommerfeld condition and has the same full complex far field

\[
F(\omega)=A e^{ka(\omega\cdot e)}
\tag{5}
\]

in the normalization sj(r omega)=exp(ikr)F(omega)/r+O(r^-2). The total fields agree throughout E and differ at x0, hence throughout some open subset of H.

## proof

In Cartesian coordinates adapted to e, write q=(x1,x2,z-ia). Since Rj squared=q dot q with the bilinear complex dot product, direct differentiation gives

\[
\partial_mR_j=q_m/R_j,\qquad
\nabla R_j\cdot\nabla R_j=1,\qquad
\Delta R_j=3/R_j-(q\cdot q)/R_j^3=2/R_j.
\]

For g(R)=exp(ikR)/R, ordinary differentiation gives g''+2g'/R+k squared g=0. The chain rule therefore proves (Delta+k squared)sj=0 at every exterior point. Adding the prescribed plane preserves the equation. The root lemma gives boundary regularity.

Expansion (3), including its radial derivative obtained by differentiating the convergent expansion, gives

\[
s_j(r\omega)=\frac{e^{ikr}}r A e^{ka(\omega\cdot e)}+O(r^{-2}),
\qquad
\partial_r s_j-ik s_j=O(r^{-2}),
\]

uniformly in omega. Thus the Sommerfeld condition and (5) hold exactly for both. No finite-mode approximation is involved. Equality in E follows from equality of the roots there. At x0 put R=a/2-ia; then

\[
U_1(x_0)-U_2(x_0)=\frac{2A\cos(kR)}R\ne0.
\]

Indeed the zeros of the complex cosine have zero imaginary part: cos w=0 implies exp(2iw)=-1, whose modulus forces Im w=0. Here Im(kR)=-ka=-1. Continuity proves difference on an open neighborhood inside H.

# lemma lem:explicit-failure-of-sound-soft-traces

## statement

The fields (4) do not satisfy the homogeneous Dirichlet condition on either corresponding boundary. In particular they are not the physical sound-soft solutions for these domains.

## proof

At the north axis point x1=epsilon e of partial D1, continuation from the positive axis gives R1=epsilon-ia. Formula (4) and the choice of A give |s1(x1)|=1/4. Since the prescribed incident plane has modulus one, |U1(x1)|>=3/4.

At the north axis point x2=(a+epsilon)e of partial D2, continuation from above gives R2=a+epsilon-ia. Hence

\[
|s_2(x_2)|=\frac{\sqrt{a^2+\varepsilon^2}}{4\sqrt{(a+\varepsilon)^2+a^2}}<\frac14,
\]

and |U2(x2)|>3/4. These explicit trace inequalities apply for every prescribed d. They identify the exact missing hypothesis; no assertion of a physical equal-data pair is made.

# theorem thm:hidden-component-continuation-counterexample

## statement

For every originally fixed k>0 and d in S2, there exist two distinct bounded smooth open sets D1,D2 with connected and even simply connected exteriors, and two complex fields Uj=exp(ikx dot d)+sj, such that sj solves Helmholtz throughout Gj, is smooth up to its boundary, is outgoing, and has exactly the same nonzero full complex far-field function for both j, yet U1 and U2 differ in a nonempty bounded connected component of G1 intersect G2. They agree in the unbounded common-exterior component.

Thus equal far fields, global exterior Helmholtz solutions, the same coefficient-one plane incidence and individual exterior simple connectedness do not alone justify gluing the fields across every common-exterior component. The sound-soft Dirichlet condition fails explicitly for both fields, so this theorem is an auxiliary counterexample to that weakened continuation argument and is not alternative B of the original problem.

## proof

Use the explicit domains, roots and fields (1)–(4). The domain lemma verifies every asserted geometric condition. The hidden-component lemma supplies H and the opposite roots there. The full-exterior Helmholtz and far-field lemma verifies the exact original incident amplitude, frequency, outgoing condition and complete equality of (5), and gives an explicit nonzero field difference in H. The last lemma proves the claimed Dirichlet failure, which prevents interpreting this construction as a physical sound-soft counterexample. This proves the whole scoped statement.

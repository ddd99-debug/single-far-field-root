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

# lemma lem:one-complex-source-has-no-nodal-surface

## statement

Let k>0, a>0, e,d be arbitrary real unit vectors, and A be any nonzero complex constant. On any open subset of real three-space avoiding the circle {x dot e=0, |x|=a}, choose any smooth branch R of

\[
R^2=\rho^2+(z-ia)^2,\quad z=x\cdot e,\quad \rho^2=|x|^2-z^2.
\]

Then

\[
W(x)=e^{ikx\cdot d}+A\frac{e^{ikR(x)}}{R(x)}
\]

cannot vanish on any nonempty C1 embedded two-dimensional surface patch in that open set. This is an exact obstruction for the one-complex-source ansatz; it does not restrict a general outgoing field or an infinite source distribution.

## proof

Write R=xi-i eta, where xi,eta are real. Squaring gives

\[
z=\xi\eta/a,\qquad
\rho^2=(\xi^2+a^2)(1-\eta^2/a^2).
\tag{6}
\]

In particular |eta|<=a and |eta|=a can occur only on the axis rho=0. On a nodal surface the two terms have equal modulus, so

\[
\xi^2+\eta^2=|A|^2e^{2k\eta}.
\tag{7}
\]

First take a putative surface point at which rho>0 and xi is nonzero. In a small neighborhood, (xi,eta,phi), with phi a continuous local azimuthal angle, are smooth coordinates. Indeed |eta|<a and the Jacobian determinant of (rho squared,z) with respect to (xi,eta), as computed from (6), is

\[
\frac{2}{a}(\xi^2+\eta^2)>0.
\]

The differential of the left side minus the right side of (7) has xi derivative 2xi, which is nonzero. Thus the modulus level is a smooth surface xi=xi(eta), independent of phi. An embedded C1 surface contained in this smooth surface is locally open in it: its tangent space is included and has the same dimension, and the inverse function theorem for surface coordinates applies. Consequently the zero condition holds for all (eta,phi) in a small open rectangle of that level surface.

Use a continuous phase of R and A in this rectangle. Vanishing of W means that

\[
\Phi=k\xi+\arg A-\arg(\xi-i\eta)-k x\cdot d
\]

is a constant odd multiple of pi. For fixed eta, the first three terms are independent of phi and rho>0. Differentiating in phi forces the component of d perpendicular to e to vanish: its scalar product with the azimuthal unit tangent is zero for every phi in an interval, and those tangents span that perpendicular plane. Since d is a unit vector, d=s e for s=1 or -1.

In this case the phase, up to a constant choice of argument, is

\[
\Phi(\eta)=k\xi(\eta)(1-s\eta/a)
+\arctan(\eta/\xi(\eta))+\arg A.
\tag{8}
\]

Only its derivative matters, so the possible constant pi shift when xi<0 has no effect. Set L=xi squared+eta squared. Differentiation of (7) gives xi xi'=kL-eta. Differentiating (8) and substituting this identity yields the exact formula

\[
\xi\Phi'
=1-2k\eta+\frac{2ks}{a}\eta^2
+L\left(k^2-\frac{ks}{a}-\frac{k^2s}{a}\eta\right).
\tag{9}
\]

Constancy of the phase and (7) would therefore imply on an open real interval that

\[
P(\eta)+|A|^2e^{2k\eta}Q(\eta)=0,
\]

where P is the quadratic polynomial in (9) and Q is its displayed affine polynomial. Their coefficients are real and Q has nonzero slope -k squared s/a. The left side is an entire function of the complex variable eta. The identity theorem extends this equality to all real eta. As eta tends to positive infinity, a nonzero affine polynomial times exp(2k eta) cannot be canceled by a quadratic polynomial, a contradiction. This excludes every surface point with rho>0 and xi nonzero.

To cover the remaining possibilities, a nonempty two-dimensional embedded surface cannot lie entirely on the one-dimensional axis. Choose a surface point off the axis and a small surface patch still off it. By the preceding contradiction xi must vanish everywhere on this patch. Equation (6) then puts it in the plane z=0 with 0<rho<a; the branch circle and axis are excluded. A C1 embedded surface contained in a plane is locally open in that plane, so rho varies on an interval there. The chosen analytic local root has eta=plus or minus sqrt(a squared-rho squared), with a fixed sign and eta nonzero. Thus eta also varies on an interval. Equation (7) would give

\[
\eta^2=|A|^2 e^{2k\eta}
\]

on that interval. Differentiation and division by the nonzero equality give 2/eta=2k throughout an interval, which is impossible. This excludes the last possibility and proves the lemma.

## diagnostic consequence

Changing the scalar strength, the complex-source displacement, the chosen bounded branch cut, or the relative direction of the prescribed incident plane cannot turn this ansatz into a sound-soft solution on any nonempty smooth obstacle whose full boundary avoids the branch circle. The modulus constraint first forces an open rotational level surface, the incident phase then forces axial alignment, and the remaining phase identity contradicts exponential growth. The obstruction concerns this single source formula only; superpositions and general outgoing analytic fields are outside its hypotheses.

# theorem thm:complex-source-continuation-and-realization-obstruction

## statement

For every originally fixed k>0 and d in S2, there exist two distinct bounded smooth open sets D1,D2 with connected and even simply connected exteriors, and fields Uj=exp(ikx dot d)+sj, such that sj solves Helmholtz throughout Gj, is smooth up to its boundary, is outgoing, and has exactly the same nonzero full complex far-field function for both j, yet U1 and U2 differ in a nonempty bounded connected component of G1 intersect G2. They agree in the unbounded common-exterior component. Explicit boundary values of each Uj have modulus at least 3/4, so the homogeneous Dirichlet condition fails for both.

Moreover, let k>0, a>0, A be any nonzero complex constant, and e,d be any real unit vectors. On any open subset avoiding the real circle {x dot e=0, |x|=a}, take any smooth branch R of R squared=rho squared+(z-ia) squared, where z=x dot e and rho squared=|x| squared-z squared. The field exp(ikx dot d)+A exp(ikR)/R cannot vanish on any nonempty C1 embedded two-dimensional surface patch in that open set.

Thus a bounded-cut complex-source construction refutes gluing based only on individual exterior simple connectedness, Helmholtz, one-plane incidence and equal outgoing farfields, but this one-source ansatz cannot realize a sound-soft boundary by changing its strength, displacement, branch cut, or orientation. This is an auxiliary continuation counterexample and a scoped ansatz obstruction; it is neither original alternative A nor alternative B. General outgoing fields and source superpositions are not covered by the no-surface assertion.

## proof

The explicit domains, roots and fields (1)–(4) and their proved lemmas establish the first assertion, including exact far-field equality, opposite continuation in a bounded component, and the explicit nonzero traces. The one-complex-source nodal lemma establishes the more general second assertion for every stated branch and relative direction, with no symmetry assumption on the putative surface. The stated interpretation keeps the missing Dirichlet condition and the one-source scope explicit. All parts of this complete scoped statement are proved.

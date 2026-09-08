# Scope, hypotheses and normalization

This proof concerns the entire exact physical solution for a ball. Its sole purpose is to test an attempted original-goal exclusion: if the scattered field always had modulus strictly below the unit plane wave in the exterior, the total field could not have an extra zero boundary. The theorem disproves that proposed bound in the original physical incidence class. No new measurement, incidence, boundary condition or finite-dimensional scattering model replaces the given physical problem.

Initially k=1 and D=B_3(0); d is any real unit vector. Put r=|x|, t=x·d/r. The physical solution exists and is smooth up to the sphere from outside. We use the standard smooth-boundary regularity for the scalar Helmholtz Dirichlet problem: a solution with smooth Dirichlet data on a smooth boundary has all one-sided spatial derivatives smooth on compact boundary collars. The incident field is entire and the sphere smooth, so the hypotheses hold. Exterior uniqueness follows from Green's imaginary-part flux and the outgoing spherical-harmonic expansion, or the usual Rellich lemma. These are elementary classical foundations for the physical problem, not imported research-paper claims.

# lemma lem:full-boundary-series

## statement

Let q(t)=∂rU(3,t), with the normal pointing out of the ball. Define real spherical Bessel functions by

    j0(r)=sin(r)/r, j1(r)=sin(r)/r²−cos(r)/r,
    y0(r)=−cos(r)/r, y1(r)=−cos(r)/r²−sin(r)/r,
    f_(n+1)(r)=(2n+1)f_n(r)/r−f_(n−1)(r),
    h_n=j_n+i y_n.

With Legendre polynomials P_n normalized by P_n(1)=1, the exact boundary derivative is

    q(t)=Σ_(n=0)^∞ [−i i^n(2n+1)/(9 h_n(3))] P_n(t).                 (1)

The series converges absolutely and uniformly. In particular at the shadow pole t=1 every term has P_n(1)=1.

## proof

Rotations fixing d leave both the ball and incident plane unchanged. Exterior uniqueness makes U axisymmetric. Projecting onto Legendre polynomials in t gives the radial equation

    f''+2f'/r+[1−n(n+1)/r²]f=0.

The plane expansion has coefficients i^n(2n+1)j_n(r). One direct justification is Rodrigues' formula for P_n, integration by parts in ∫_(-1)^1 e^{irt}P_n(t)dt, and the resulting identity ∫e^{irt}P_n(t)dt=2i^n j_n(r). It may also be taken as the definition of j_n; integration by parts gives exactly the initial functions and recurrence displayed above. The two displayed real functions j_n,y_n solve the radial equation. Their Wronskian is

    j_n y_n'−j_n' y_n=1/r².

For n=0 this follows by differentiation of sin(r)/r and −cos(r)/r. The differential recurrences f_n'=f_(n−1)−(n+1)f_n/r, obtained inductively from the same initial functions and recurrence, preserve this Wronskian for successive n. Thus h_n(3)≠0, because real j_n,y_n cannot vanish simultaneously. The outgoing radial solution is h_n: its recurrence and h0=−i e^{ir}/r, h1=−e^{ir}(1+i/r)/r show its outgoing asymptotics; the independent conjugate solution is incoming.

Projection of the physical scattered field and its Sommerfeld condition therefore gives the exact nth total radial coefficient

    i^n(2n+1)[j_n(r)−j_n(3)h_n(r)/h_n(3)].

Differentiating at r=3 is valid for the projected smooth physical field, without differentiating an unspecified remainder. The Wronskian gives j_n'−j_n h_n'/h_n=−i/(r²h_n). This proves every coefficient in (1).

The next lemma gives a summable absolute majorant for its terms, since |P_n(t)|≤1 on [−1,1]. For clarity that elementary bound follows from the integral formula

    P_n(t)=(1/π)∫_0^π [t+i sqrt(1−t²)cosφ]^n dφ;

expansion of the integral verifies Rodrigues' polynomial, and the integrand has modulus at most1. The uniformly convergent series thus defines a continuous function with exactly q's Legendre coefficients. Completeness of polynomials in continuous functions (or of the Legendre basis in L²) makes it equal to q everywhere. Hence the boundary value is the full physical derivative, not a truncated model. QED.

# lemma lem:full-tail-bound

## statement

For n≥3,

    |h_n(3)| > (1/2)(2/3)^(n−3)(n−2)!.

The absolute sum of the terms of (1) with n≥12, at any t∈[−1,1], is less than

    T=81/1146880 < 1/1000.                                      (2)

## proof

Write b_n=−y_n(3). The initial recurrence gives

    b2=−2cos(3)/9+sin(3)/3,
    b3=−13cos(3)/27+2sin(3)/9.

The exact Taylor enclosures computed explicitly in the next lemma give 0<b2<b3 and b3>1/2. If b_n≥b_(n−1)>0 for n≥3, then

    b_(n+1)=(2n+1)b_n/3−b_(n−1)≥(2n−2)b_n/3>b_n.

Induction yields b_n>(1/2)∏_(m=3)^(n−1)(2m−2)/3=(1/2)(2/3)^(n−3)(n−2)!. Since |h_n|≥|y_n|=b_n, the first assertion follows. In (1), the magnitude of its nth term is bounded above by

    t_n=(2/9)(2n+1)(3/2)^(n−3)/(n−2)!.

For n≥12, t_(n+1)/t_n=[3/(2(n−1))][(2n+3)/(2n+1)]≤81/550<1/6, since each factor decreases in n. Summing the geometric majorant gives Σ_(n≥12)t_n≤(6/5)t_12=81/1146880. The strict initial lower bound for |h_n| makes the bound for the actual series strict. This estimate covers every discarded mode. QED.

# lemma lem:exact-rational-sign

## statement

The exact physical value in (1) satisfies −2Re[e^(−3i)q(1)]>1/3.

## proof

Put z_n=3e^(−3i)h_n(3). Then z0=−i, z1=−1−i/3, and z_(n+1)=(2n+1)z_n/3−z_(n−1). All z_n are exact Gaussian rationals, with nonzero norm by the preceding Wronskian. Define the finite Gaussian rational

    C=(−i/3)Σ_(n=0)^11 i^n(2n+1)/z_n.

Equation(1) and (2) give |e^(−3i)q(1)−e^(−6i)C|<T. Thus the error in −2Re is less than2T.

The calculation below uses only integer/Fraction arithmetic. For cosine it sums the Taylor polynomial through degree40 and uses the Lagrange error |x|^41/41!; for sine it sums through degree41 and uses |x|^42/42!. Every derivative of sine and cosine has absolute value≤1 on the real line, so the enclosures are rigorous even though the initial Taylor terms at x=6 need not decrease. Interval scalar multiplication respects its scalar's sign. The output endpoints printed as coarse fractions are obtained by outward floor/ceiling rounding from exact fractions, never by floating-point rounding.

The computed enclosing intervals are

    b2 ∈ [53407667/200000000, 2086237/7812500],
    b3 ∈ [101604611/200000000, 31751441/62500000],
    Re(e^(−6i)C) ∈ [−184515437/10^9, −46128859/250000000].

In particular the first two intervals justify exactly the initial inequalities in the tail lemma. After adding both signs of the complete tail error, the physical intensity derivative lies strictly inside

    [368889621/10^9, 369172127/10^9],

whose lower endpoint exceeds1/3 by integer cross multiplication. For complete reproducibility the entire exact calculation, followed by its actual output, is embedded next. This finite arithmetic checks the prefix; the preceding analytic argument, rather than the number of computed modes, controls the infinite tail.

<!-- EXACT_CODE_AND_OUTPUT -->

This proves the strict sign for the exact physical field. QED.

# lemma lem:intensity-and-original-normalization

## statement

At k=1, the outward derivative of |s|² at x=3d is −2Re[e^(−3i)q(1)]. For arbitrary originally fixed k,d, the corresponding derivative for the ball of radius3/k is k times this number.

## proof

On the entire sphere s=−p. At the pole, ∂r s=q−i e^(3i). Hence

    ∂r|s|²=2Re[−e^(−3i)(q−i e^(3i))]=−2Re[e^(−3i)q].

For general k keep the same direction d and set y=kx. If U_1(y;d)=e^(iy·d)+s_1(y;d) is the unit-frequency solution for B3, then U_k(x)=U_1(kx;d) solves the exact Helmholtz equation with frequency k outside B_(3/k). Its boundary trace is zero on the whole sphere, and its incident field is precisely e^(ikx·d), with coefficient one. Its scattered part is outgoing; under the usual e^(ikr)/r convention its far field is F_1/k. Exterior uniqueness identifies it with the physical solution. The radial derivative acquires the factor k. The ball has one-sided analytic boundary, is bounded and has connected exterior. No restriction on the target class is inferred from this particular example. QED.

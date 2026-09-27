# Genuinely separated sources: the first proof bridge fails, and one full physical return fails

RH_MODE=RETHLAS_ONLY. AUTHOR_RESEARCH. This dependent test was requested by the lead after FULL_ARGUMENT_R1.md. It uses no other current author's draft. Original UNRESOLVED.

This is an auxiliary exact two-source model, followed by a complete legal enclosure and its exact physical correction. It is not an original same-data pair. No no-wall theorem is asserted for the unrestricted two-source family.

## Exact field, complete source support and incidence

Use dimensionless coordinates X=kx in an orthonormal frame with e3=d. All displayed constants below are dimensionless; the inverse scaling returns the original fixed k,d and coefficient-one plane p=exp(iz). Let h=2, a=1, and

    c_plus=(h,0,0), c_minus=(-h,0,0),
    R_plus=sqrt((x-h)^2+y^2+(z-i)^2),
    R_minus=sqrt((x+h)^2+y^2+(z-i)^2),
    g(R)=exp(iR)/R,
    q=C_plus g(R_plus)+C_minus g(R_minus).

Each root has positive real part off its full disk K_plus or K_minus. These disks have radius one, lie in z=0, and have centers separated by four; they are disjoint with positive separation two. Their complete face and rim sources are retained in the excluded source sets. The field is analytic and solves Helmholtz outside the two disks. It is outgoing, and its exact complete far field is

    F(theta)=exp(theta_z)[C_plus exp(-2i theta_x)
                         +C_minus exp(2i theta_x)].       (1)

There is no shrinking channel, source coalescence, high-frequency limit, omitted wall or angular truncation. The C's are auxiliary source coefficients used only to test return; they are not arbitrary loads on a physical sound-soft wall.

## A necessary physical constraint can be met exactly

Take equal coefficients C_plus=C_minus=C and let

    F0(theta)=2 exp(theta_z) cos(2 theta_x).

Its complete squared norm is

    I=integral_S2 |F0|^2
     =4pi [sinh 2+sin(2sqrt3)/sqrt3].                  (2)

Here is a direct derivation retaining every observation direction. For a complex vector w, expand exp(w dot theta) into its power series on the compact sphere. The integral is entire in w. For real w, rotation of coordinates gives integral exp(w dot theta)=4pi sinh(sqrt(w dot w))/sqrt(w dot w); both sides extend analytically, with the removable value one at zero, to complex w. Alternatively compare the even power series term by term. Apply this to w=(0,0,2) and w=(4i,0,2), and use 4 cos^2(2theta_x)=2+2cos(4theta_x). The second squared length is -12, producing sin(2sqrt3)/(2sqrt3). This gives (2). Positivity also follows directly from the nonzero integrand, so its denominator cannot vanish.

The exact choice

    C=i t,    t=2e/[sinh 2+sin(2sqrt3)/sqrt3] >0      (3)

satisfies the complete optical theorem for the original plane:

    Im F(d)=t F0(d)=2e t = t^2 I/(4pi)
            =integral_S2 |F|^2/(4pi).

Thus the single scalar energy identity that decisively rejected the magnitude-four one-source template does **not** reject this two-source candidate. Equation (3) is one fixed exact coefficient, not a freely adjustable physical boundary control. Satisfying the optical theorem is only a necessary condition and provides no zero wall.

## The single-center algebraic-logarithmic proof actually breaks

Set C_plus=C_minus to any fixed nonzero C, in particular (3), and restrict to the real line (x,y,z)=(t,0,1) near t=0. This line lies away from both disks. Define

    Delta(t)=R_plus(t)-R_minus(t),
    E(t)=exp(i Delta(t)),
    A(t)=1/R_minus(t), B(t)=1/R_plus(t).

Then

    q(t)=C exp(iR_minus(t))[A(t)+B(t)E(t)].           (4)

At t=0 let R0=sqrt(4-2i), with positive real part. We have

    Delta(0)=0, Delta'(0)=-2h/R0 !=0,
    R_minus'(0)=h/R0, R_plus'(0)=-h/R0.

Consequently Delta is a nonconstant analytic algebraic function. Lemma A of FULL_ARGUMENT_R1.md shows E is not algebraic over C(t).

This nonalgebraicity survives the logarithmic derivative rather than disappearing by cancellation. Let ell=q'/q, analytic near zero since q(0) is nonzero. Differentiating (4) gives

    ell-iR_minus'=(A'+[B'+i Delta' B]E)/(A+B E).

If ell were algebraic over C(t), it would imply

    E=[A'-(ell-iR_minus')A]
       /[(ell-iR_minus')B-B'-i Delta' B].            (5)

The denominator is nonzero at zero. By reflection symmetry q'(0)=0, and substituting the exact derivatives yields

    denominator at 0 = h(iR0-1)/R0^3 !=0,

because Re R0>0. Thus (5) would make E algebraic on a neighborhood, contradiction. The logarithmic derivative ell is genuinely nonalgebraic. Since the original p is constant along this line, ell is also the line derivative of log(q/p).

Therefore at least one of the real and imaginary coefficients of d log(q/p) is not algebraic. This is the **first false extension line** of the one-center proof: Lemma B's algebraicity does not survive a genuinely separated two-source sum. It is not merely unproved in this example. This calculation does not prove that every Jacobian minor is nonalgebraic, nor that no other exclusion method can work. It decisively blocks importing the previous algebraic-surface reduction without a new argument.

The calculation is independent of a chosen enclosing obstacle and independent of whether C satisfies (3). It therefore isolates the source-superposition mechanism instead of attributing the failure to a bad numerical fit.

## A finite legal whole-wall enclosure: two disjoint balls

Choose the actual obstacle

    D_ballpair=B_(3/2)(c_plus) union B_(3/2)(c_minus).

Both complete analytic sphere boundaries are included. The balls are disjoint, since their center distance four exceeds their diameter three. D_ballpair is bounded and one-sided analytic, with connected exterior; its material is allowed to be disconnected in the original class. Each full source disk lies strictly inside its corresponding ball. The candidate q is therefore a genuine smooth outgoing Helmholtz field on the entire closure of this true exterior, including neighborhoods of all physical walls. It still is not assumed to be the actual scattered field.

There is an exact positive lower bound on its whole boundary residual for **every** pair of complex coefficients C_plus,C_minus, so it also applies to the fixed optical-theorem choice (3).

Let r=3/2. Evaluate at the four real poles c_plus+/-r e3 and c_minus+/-r e3. At either northern pole the self response is

    A_N=g(r-i),

and the response from the other source is

    B_N=g(T),    T=sqrt(16+(r-i)^2)=sqrt(69/4-3i).

At the corresponding southern poles they are A_S=g(r+i) and B_S=g(Tbar). Write T=u-i v. Then

    u^2-v^2=69/4, u v=3/2, u>4, 0<v<3/8, |T|>4.

The exact bounds e>8/3 and sqrt13<11/3 give

    |A_N|=2e/sqrt13 >16/11.

For 0<v<3/8, the exponential series gives exp(v)<1/(1-v)<8/5, hence

    |B_N|=exp(v)/|T|<2/5,
    |S_N|:=|A_N+B_N|>58/55=:L>1.                  (6)

Similarly sqrt13>7/2 and e>8/3 give

    |A_S|=2/(e sqrt13)<3/14,
    |B_S|=exp(-v)/|T|<1/4,
    |S_S|:=|A_S+B_S|<13/28=:H<1/2.               (7)

These are complete responses at actual points, not truncated partial waves.

Let epsilon be the maximum modulus of the four total-field residuals and let Cbar=(C_plus+C_minus)/2. Averaging the two northern residuals and then the two southern residuals gives

    |exp(ir)+S_N Cbar|<=epsilon,
    |exp(-ir)+S_S Cbar|<=epsilon.                   (8)

For epsilon<1, (6)--(8) imply

    (1-epsilon)/H < |Cbar| < (1+epsilon)/L.

Therefore

    epsilon>(L-H)/(L+H)=909/2339>1/3.               (9)

If epsilon>=1, (9) already holds. Since these four points belong to the complete physical walls,

    ||p+q||_(C(boundary D_ballpair))>909/2339.       (10)

Antisymmetric choices of the source coefficients cannot repair this: they cancel from the two averages in (8). Thus the estimate includes all source phases and all relative complex coefficients, without treating them as physical loads.

## Exact physical correction and the remaining source-family question

Let q_phys denote the actual scattered field for the original coefficient-one plane and D_ballpair. Its existence is part of the original direct scattering setup. The exact correction w=q_phys-q is outgoing on the complete actual exterior, with the whole boundary trace w=-(p+q). Equation (10) gives

    ||w||_(C(boundary D_ballpair))>909/2339.

The full far fields also cannot be equal: equality would imply w=0 on the connected exterior by Rellich, contradicting its nonzero whole boundary trace. This is an exact unequal-data conclusion for one specified physical geometry and the full explicit two-source response. It is not a quantitative far-field distance estimate. In particular the optical theorem has already been made exact by (3), so it supplies no positive full-data lower bound here.

The nonlinear free-wall question remains open for this separated-source family. The proof neither constructs another wall nor excludes all possible smooth nonspherical walls for q. Replacing the ball enclosure by an arbitrary unknown real surface imposes the two coupled real equations Re(p+q)=Im(p+q)=0; neither the energy identity nor the explicit source separation solves that condition. A finite pole fit or a low normalized residual would not establish it.

## Scope and next executable test

Compared with the one-center result, the genuinely changed fact is that the algebraic-logarithmic premise fails after nontrivial source superposition, even with fixed positive disk separation and exact optical-theorem matching. A naive complete two-ball enclosure nevertheless requires an order-one physical correction. This is evidence to test the actual joint zero set of this one fixed two-source field, not evidence that it supports a wall.

One concrete further test, if selected by the lead, is to determine whether the exact field (1),(3) has a two-dimensional common real/imaginary zero component outside the two source disks, with compact closure and all boundary sheets present. The first obligation is an exact analytic characterization of that common-zero component. A point cloud, nodal curves, or a truncated expansion would fail it. No such test is claimed executed here.

All formulas revert to the original k by dividing lengths by k and source coefficients by k; p becomes exp(ik x dot d), with coefficient unchanged. The strict boundary residual (10) is dimensionless and unchanged. Both actual ball radii are 3/(2k), disk radii 1/k, and centers +/-2e1/k. No assertion about a same-data pair of original obstacles has been obtained.

Dependencies: direct differentiation; the elementary algebraic-exponential lemma proved in FULL_ARGUMENT_R1.md; the fully derived optical identity and the exact elementary sphere exponential integral; direct exterior uniqueness. The current two-source claim uses no literature uniqueness theorem. `check.py` records exact rational bounds and separately labeled floating diagnostics. No verifier was invoked by this lane.

# The actual two-sphere plane tangent cannot be repaired by a distribution Herglotz curvature

Author: finite_span_attack, GPT-6 Astra/ultra, 2026-09-09.
This is a separate consequence of the full incident-to-defect proof
and the full new physical-ray two-saddle proof. Neither a previous
verdict nor an extrapolation of a strict-sector asymptotic is a premise.

## 1. Exact theorem and topology

Fix k=1 and d=e_z. Let a<b be the first two positive zeros of j_1,
let Psi(theta)=theta_x+i theta_y, and set

    U_0(x)=j_1(|x|)Psi(x/|x|), p(x)=exp(ix_z).

U_0 has its entire extension at the origin. Consider one incident
path v_epsilon, common to both obstacles, of entire Helmholtz fields.
Assume it is C^2 in epsilon in every local spatial C^m topology, with

    v_epsilon=(1-epsilon)U_0+epsilon p
                         +epsilon^2 v_2+o(epsilon^2),              (1.1)
    v_2(x)=<mu(omega),exp(i omega.x)>, mu in D'(S^2).               (1.2)

Here S^2 consists of real directions; mu may be complex. Every such
mu has finite distribution order M. In particular the theorem covers
every finite complex measure and every fixed polynomial path with
second coefficient (1.2).

There do not exist two real radial graph paths

    rho_R(epsilon,theta)=R+epsilon f_R(theta)
                            +epsilon^2 g_R(theta)+o(epsilon^2),
    R=a,b,                                                        (1.3)

C^2 in epsilon in every C^m(S^2), with arbitrary real smooth f_R,g_R,
whose actual sound-soft scattered far fields for v_epsilon satisfy

    ||u_a^infinity(epsilon)-u_b^infinity(epsilon)||_(C(S^2))
                                                    =o(epsilon^2). (1.4)

The associated obstacles are D_R(epsilon)={r theta:0<=r<rho_R(epsilon,theta)}.
For small epsilon they are bounded one-sided smooth balls with connected
exteriors, and the graphs remain separated. No restriction on their
azimuthal shape components is imposed.

The same conclusion holds if (1.1) is supplied by a common density
path mu_epsilon that is C^2 in the strong distribution topology,
with the stated first field jet: then v_2=H(mu_0''/2).
It does not apply to the larger class of paths that are merely
pointwise Herglotz for epsilon!=0 and C^2 only as local fields, without
a distribution Herglotz second coefficient.

This is an obstruction at the specified auxiliary two-sphere base
and specified first incident direction. The coefficient of p near
zero is epsilon. It is not the original fixed coefficient-one
plane-wave obstacle uniqueness statement.

## 2. From actual scattering to the modified central equations

We recall the physical differentiation argument with the new right
side rather than treating (1.1) as a linear incident path. Choose an
outer sphere S>b containing both graphs for sufficiently small
epsilon. Pull each truncated exterior to its fixed base annulus by
a real radial diffeomorphism equal to the identity near S. On the
zero inner-trace H^1 space the exact outgoing-DtN variational
operator is

    A_epsilon(u,v)=int(C_epsilon grad u.grad bar(v)
                                      -J_epsilon u bar(v))
                                      -<T gamma_S u,gamma_S v>.

The full fixed-domain and collar proofs establish that A_0 is
invertible, using the positive outgoing DtN flux, Rellich, the
Garding inequality and compactness. Its inverse requires no
nonresonant Dirichlet eigenvalue assumption for the ball. The
C^2 shape path gives a C^2 operator path and hence a C^2 inverse
on a sufficiently small interval by the operator Neumann formula.

The incident right side is now

    F_epsilon(v)=<partial_r v_epsilon-T v_epsilon,gamma_S v>.

It is C^2, and its second coefficient is the generally nonzero
functional F_2 associated with v_2. If material coefficients
are denoted u_0,u_1,u_2, the recursion is exactly

    A_0 u_0=F_0,
    A_0 u_1=F_1-A_1 u_0,
    A_0 u_2=F_2-A_1 u_1-A_2 u_0.                       (2.1)

Thus the second Eulerian TOTAL coefficient is v_2 plus an outgoing
coefficient, not an outgoing field by itself. Near the fixed outer
sphere the remainder is the incident remainder plus the outgoing
Poisson extension of its scattered trace. The bounded H^1 outgoing
extension, local gluing, and elliptic estimates in the complete
collar supplement give o(epsilon^2) in each fixed spatial norm;
the incident remainder and all its local derivatives have precisely
that order by (1.1). This explicitly replaces the zero incident
remainder used in the linear-path version of that proof.

The outgoing Cauchy trace on S maps continuously to the far field
in every C^m(S^2), by its smooth Green kernels and the bounded DtN
map H^(1/2)->H^(-1/2). Consequently (1.4) forces equality of both
outgoing Taylor coefficients in the two problems. Rellich first
identifies them on r>b, and the inner problem supplies the common
smooth outgoing coefficients on r>=a. No inward continuation of
an arbitrary outgoing trace through its own obstacle is assumed.

Write the common first additive field as W^+=p+V, and the second
as Z=v_2+Z^s. Boundary Taylor expansion gives exactly

    W^+(R)=-kappa_R Psi f_R,
    Z^s(R)+v_2(R)+Q_R+kappa_R Psi h_R=0,
    Q_R=f_R (W^+)'(R), h_R=g_R-f_R-f_R^2/R real,        (2.2)

where kappa_R=j_1'(R). In deriving this formula the first total
coefficient is W^+-U_0, and U_0''(R)=-2kappa_R Psi/R.
The whole pole behavior and real boundary condition remain present.

The full first-order kernel proof shows

    W^+=W_p+c i h_1 Psi,
    f_R=f_p,R+c y_1(R)/kappa_R, c real.                (2.3)

Here W_p,f_p are the complete canonical first solution; all its
infinite tails and the certified infinite inverse are included
among the carrying proofs. Formula (8.1) of PROOF.md proves that
(2.3) changes no imaginary central coefficient of degree l>=2.
Thus every possible first velocity in (1.3) has the very same
actual canonical central defect

    N(t)=sum_(l>=2)n_l P_l'(t),
    n_l=Re(tau_l)q_a,l-q_b,l, tau_l=h_l(b)/h_l(a).       (2.4)

The positive angular convention is Psi P_l'(t), with squared
norm 4pi l(l+1)/(2l+1). There is no sign conversion to the negative
Condon--Shortley associated-Legendre convention in (2.4).

## 3. Upper bound forced by a distribution Herglotz second coefficient

Write the m=1 incident component as

    v_2^(1)(R,theta)=Psi H_R(t),
    H_R(t)=sum A_l j_l(R)P_l'(t), a_l=Im A_l,
    I_R=Im_# H_R=(H_R-H_R#)/(2i).

Let Rop be the completed multiplier Rop(P_l')=Re(tau_l)P_l'.
The imaginary central equations of (2.2) give the exact identity

    sigma_l Re z_l
       =n_l+[Re(tau_l)j_l(a)-j_l(b)]a_l
       =n_l+y_l(a)sigma_l a_l, sigma_l=Im tau_l,        (3.1)
    N_H=N+Rop I_a-I_b in E2.                           (3.2)

Here z_l is the smooth inner outgoing trace coefficient of Z^s.
The full all-index sigma_l bound gives E2 and its entire estimate
C exp(C sqrt(1+|t|)). The l=1 incident traces vanish because
j_1(a)=j_1(b)=0. In particular no finite resonant mode has been
silently divided by zero.

For a distribution of order M, the complete mapping proof gives

    |A_l|<=C(1+l)^M,
    |I_b(iT)|<=C(1+T)^M exp(bT)/sqrt(1+T^2),            (3.3)
    |Rop I_a(iT)|<=C(1+T)^(M+1) exp(c_0T),
    c_0=3a^2/(2b)<b.                                  (3.4)

Equation (3.3) follows by applying the exact real-rotation m=1
projector to the Herglotz field at
theta_T=(sqrt(1+T^2),0,iT), using
|v_2(x)|<=C(1+||x||)^M exp(||Im x||), and treating both signs
of T before taking Im_#. Equation (3.4) uses the completed
derivative-Legendre series, |tau_l|<=C(a/b)^l and
|j_l(a)|<=a^l/(2l+1)!!. No multiplier is passed through a product.

Combining (3.2)--(3.4), their negative-T versions, and the strict
gap c_0<b yields, for T>=1,

    |Ev N(iT)|<=C(1+T)^(M-1)exp(bT).                   (3.5)

This bound holds for the ACTUAL unchanged N of (2.4). For a measure,
M=0, its prefactor can be taken C/(1+T). Its constant may depend
on the chosen distribution and the outgoing correction; it is
fixed once a path in the theorem has been fixed.

## 4. The actual two-saddle lower bound and the contradiction

We use the complete new physical-ray proof, frozen at

    continuation_009/physical_ray_stokes/PROOF.md
    SHA256 972c07742f0607579bd657dfadb6651502739852fe25862cdf8b0a56b7c72f14.

It is a carrying proof supplied in full, including its dependencies,
not a verdict. Define

    xi=a/b, C_0=xi/[2b^2(1-xi^2)], A_b=C_0 xi,
    gamma_a=2bC_0/(1-xi^2), gamma_b=xi^3 gamma_a,
    B_*=1/(kappa_a a xi^4)-1/(kappa_b b xi^2),
    C_*=8 A_b gamma_b B_*/sqrt(3).

The first j_1 zero lies in (pi,3pi/2), the second in (2pi,5pi/2),
and kappa_R=cos R at those zeros. Thus kappa_a<0<kappa_b,
B_*<0, and C_*!=0. Put

    r=(b^3T/4)^(1/3),
    Phi(r)=3sqrt(3)r/2+2pi/3.

For the very same actual N in (2.4), that full proof establishes

    Ev N(iT)=C_* r^5 exp(bT+3r/2)
                              [cos(Phi(r))+O(1/r)].    (4.1)

The error is uniform and additive on the positive ray. Both roots
r exp(i pi/3) and r exp(-i pi/3) are retained. Completed products
are transferred using the new additive resolvent envelope, which
does not divide by the reflected field and remains valid at its
infinitely many ray zeros. The actual load's standing and radiation
remainders and the final output multiplier remain in (4.1).
Thus (4.1) is not obtained by taking a boundary value of the older
strict-sector theorem.

Choose the explicit sequence

    r_n=4pi(n-1/3)/(3sqrt(3)), T_n=4r_n^3/b^3.

Then Phi(r_n)=2pi n, so (4.1) gives, for all sufficiently large n,

    |Ev N(iT_n)|>=(|C_*|/2)r_n^5 exp(bT_n+3r_n/2).     (4.2)

Combining (4.2) with (3.5) would give

    (|C_*|/2)r_n^5 exp(3r_n/2)
                                  <=C(1+4r_n^3/b^3)^(M-1).

This is impossible for every fixed finite M and C as n tends to
infinity. It proves the theorem. There is no assertion that the
lower bound (4.2) holds at every sufficiently large T; the true
even defect has infinitely many intervening zeros.

## 5. Precisely what has been excluded

The proof excludes every distribution Herglotz v_2, not just a
single choice, and every real first shape velocity compatible with
the common first incident direction. Therefore it also excludes
an O(epsilon^3) two-obstacle agreement or exact local agreement
under those hypotheses.

It implies that any entire v_2 providing the known arbitrary-entire
quadratic repair must fail to belong to the distribution Herglotz
class. No construction or convergence claim about unrestricted
incident paths is needed for the obstruction.

It does not exclude families whose individual nonzero-parameter
fields happen to be Herglotz while their second FIELD coefficient
is not distribution Herglotz. A second derivative in local field
topology alone does not supply (1.2). It does not claim a uniform
distribution order or norm along an unspecified path. It does not
exclude all entire incident curvatures or modify the frozen
arbitrary-entire repair. Nor does it produce distinct obstacles
with identical data for the fixed coefficient-one plane.

All arguments use complete local carrying proofs. No new numerical
or native verification run, Git operation, Goal/B action, publication,
installation, or recursive worker is part of this proof.


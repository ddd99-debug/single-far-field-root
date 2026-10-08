# Actual transverse correlation: a paid tail sign, sharper remainder, and the remaining cross-phase term

AUTHOR_RESEARCH on unchanged J034/v1. At M's explicit steering, C/BRACKET_ZERO_AND_TRANSVERSE_TEST_005.md was read FULL, with sections2–4 the assigned mathematical test. Its references to C004 were not read or inherited. This report independently reconstructs the translation test and substitutes the ACTUAL radial coefficients. No radius, source, incident plane or material anchor is changed.

## 1. The exact physical path and its costs

Translate the inner material by tau e1 in normalized coordinates and keep D2 fixed. Since e1 is perpendicular to the fixed incident direction e3,

    U_1,tau(y)=U_1(y-tau e1),
    F_1,tau(theta)=exp(-i tau theta1)F_1(theta).

The entire original plane has translation factor1. Each field is used only in its own translated exterior. Azimuthal integration at the axial anchor gives EXACTLY

    E_y(tau)-E_y(0)=integral [1-cos(tau theta1)]
                                  Re(F1 conjugate(F2))dOmega,
    Theta=integral theta1^2 Re(F1 conjugate(F2))dOmega,
    |E_y(tau)-E_y(0)-(Theta/2)tau^2|<=K4 tau^4/24,
    K4=integral theta1^4 |F1 F2|dOmega.

This retains all azimuthal returns. In particular E_y'(0)=0 while the first response -i theta1 F1 is nonzero. The latter cannot vanish identically: analytic nonzero F1 cannot be supported on the great circle theta1=0, and an identically zero sound-soft farfield would contradict the nonvanishing original plane on its wall.

The initial normal speed is the same explicit real function read in C,

    eta(theta,phi)=5 sin(theta)cos(phi)/sqrt(25-16cos(theta)^2),
    C_X=||eta||_C^{6,1/2}, tau=s/C_X for unit X normalization.

There is no division by q. The denominator is at least3, so this is a finite strong geometry norm of an explicit analytic function. For |tau|<=1 the translated inner body stays in the radius7/2 ball, inside D2's radius4sqrt(2) inscribed ball, with a positive gap; reaches and topology are unchanged by rigid motion. For a full witness, B_(1/2)(5e3) is inside D2 because its center-to-complement distance is at least4sqrt(2)-5>1/2, and it is outside D1(tau), whose z coordinate never exceeds5/2. Thus a uniform finite differentness witness is paid.

Physical energy is E_x=E_y/k^2 and physical displacement is tau/k. The step and strong normalization are not silently improved by varying k.

## 2. Substitution of the ACTUAL radial phases

Use S_n unit L2(-1,1), and write F_j(mu)=sum_n f_jn S_n(mu). The actual coefficients are

    f_jn=-4pi c I_n(a_j)/H_n(a_j)
        =-4pi c eta_n S_n(1)P_n(a_j)/H_n(a_j),

where eta_n=I_n(1)/S_n(1) is the fixed finite-Fourier eigenvalue and P_n is the REAL regular radial solution normalized at1. These are exactly the old actual focal densities d_jn=B_n I_n(a_j)/H_n(a_j) through f_jn=4pi c epsilon_n eta_n d_jn. No arbitrary positive density or independent modal load is substituted.

Define the full real angular matrix

    W_nl=integral_-1^1 (1-mu^2)S_n(mu)S_l(mu)dmu.

It is positive as a multiplication operator, and vanishes for n+l odd. It is NOT diagonal or finite band in the spheroidal basis. The target is

    Theta=pi Re sum_nl W_nl f_1n conjugate(f_2l).       (2.1)

Thus radial diagonals carry the actual factors

    Re[f_1n conjugate(f_2n)]
      =16pi^2 c^2 |eta_n|^2 S_n(1)^2 P_n(a1)P_n(a2)
         cos(Delta_n)/(|H_n(a1)||H_n(a2)|),
    Delta_n=arg H_n(a2)-arg H_n(a1)>0

with the continuous phase. The low-degree signs of P_n(a_j) and cos(Delta_n), and the n!=l phase products in(2.1), must be retained. This differs from merely applying positivity of the focal kernel to uncontrolled complex sources.

## 3. One genuine source-specific sign that can be paid: high diagonal terms

For sufficiently large n the diagonal terms just displayed are POSITIVE. Here is a complete estimate tied to the actual radial functions, rather than an assumed WKB phase.

By005, Re[H_n'(a2)/H_n(a2)]<0 above an explicit fixed finite threshold. For n with lambda_n>c^2 a2^2, let Z(xi)=|H_n(xi)|^2 on the existing interval [a1,a2]. Direct use of the radial ODE gives

    (P Z')'=2P|H_n'|^2+2(lambda_n-c^2 xi^2)|H_n|^2>0.

Since Z'(a2)<0, it follows that Z'<0 throughout this interval. Hence |H_n(xi)|>=|H_n(a2)| there. The conserved radial flux therefore gives the exact estimate

    0<Delta_n=integral_a1^a2 c/[P(xi)|H_n(xi)|^2]dxi
                <=c(a2-a1)/(p1 |H_n(a2)|^2).          (3.1)

The complete Q coefficient in Phi_n=S_n/sqrt(2pi) normalization is

    Q_2n=2epsilon_n sqrt(2pi)S_n(1)/(p2 H_n(a2)).

The independently proved endpoint lower bound S_n(1)>=1/sqrt(2) yields

    |H_n(a2)|^-2 <=p2^2 |Q_2n|^2/(4pi),
    Delta_n <=c(a2-a1)p2^2 |Q_2n|^2/(4pi p1).        (3.2)

Report002 bounds |Q_2n| explicitly by its e_n(a2) expression, with a complete fixed DtN multiplier constant, and that expression tends to zero superexponentially. Thus(3.2) is eventually less than pi/2. The regular comparison already gives P_n(a1),P_n(a2)>0 in this same high range. Since W_nn=integral(1-mu^2)S_n^2>0 and eta_n!=0, each sufficiently high DIAGONAL contribution to Theta is strictly positive.

This argument evaluates no new physical radius: xi only parametrizes the radial ODE of the same two complete responses in their intervening interval. It uses the newly proved fixed-wall bound at a2 and the same source tail. The threshold is an exact finite inequality, not a fabricated numerical cutoff.

What it does NOT imply is Theta>0: off-diagonal W_nl products and every lower degree remain. Nor does it imply Theta<0, which would be needed for transverse descent. Promoting the positive diagonal tail to a full correlation sign would discard the actual cross-degree phase terms.

## 4. The first unpaid actual term, with its complete error separated

For an integer N, keep the EXACT head

    Theta_N=pi Re sum_(n,l<=N) W_nl f_1n conjugate(f_2l),
    A_j,N=(sum_(n<=N)|f_jn|^2)^(1/2),
    e_j,N=(sum_(n>N)|f_jn|^2)^(1/2).

The actual source bounds in002 give convergent explicit upper bounds for each e_j,N, with all smaller coefficients retained exactly. Since ||multiplication by(1-mu^2)||L2->L2<=1,

    |Theta-Theta_N|<=pi[A_1,N e_2,N+A_2,N e_1,N+e_1,N e_2,N].   (4.1)

Unlike the orthogonal unweighted output pairing in004, these weighted products DO have head-tail cross terms: W does not commute with the spectral projection. They cannot be dropped.

The first unpaid ACTUAL quantity for the suggested negative-sign test is

    Theta_N+pi[A_1,N e_2,N+A_2,N e_1,N+e_1,N e_2,N] <0.       (4.2)

No N for which(4.2) is established has been found analytically in this lane. In particular the original low-degree joint radial phases and the real off-diagonal products in Theta_N have not been bounded with a sign. The existing norm, flux and high-diagonal facts do not decide them. We did not use a positive kernel with freely reassigned nonnegative densities, a floating radial solve, or a radius scan to hide this gap. This is missing sign evidence, not a proof that transverse descent is impossible.

## 5. A definite improvement to the PAID remainder, even though sign remains unpaid

The axial anchor permits a sharper explicit remainder bound than the crude K4<=||F1||||F2||. Let

    W_j=integral theta1^2 |F_j|^2dOmega
         =pi integral_-1^1(1-mu^2)|F_j(mu)|^2dmu,
    V_j=integral theta1^4 |F_j|^2dOmega
         =(3pi/4)integral_-1^1(1-mu^2)^2|F_j(mu)|^2dmu.

These are full actual radial Gram sums, with the same source tails. Azimuthal integration and Cauchy-Schwarz give

    |Theta|<=sqrt(W1 W2),
    K4<=sqrt(V1 V2)<= (3/4)sqrt(W1 W2)
                        <= (3/8)||F1||_2 ||F2||_2.    (5.1)

The last constant3/8 is rigorously smaller than the crude constant1. The first inequality for K4 can be strictly sharper still and retains the actual source dependence. This improves a paid upper remainder quantity; it is NOT a lower gain. Using (5.1), the complete normalized-path certificate would be

    E_x(s)-E_x(0) <=Theta s^2/(2k^2 C_X^2)
                      +sqrt(V1 V2)s^4/(24k^2 C_X^4),
    |s|<=C_X.

If Theta<0 were actually proved, taking tau^2<=min(1,6(-Theta)/sqrt(V1 V2)) would ensure decrease at least(-Theta)tau^2/(4k^2). The values Theta,V_j,C_X are all the SAME actual pair/path, not fitted controls. Here Theta<0 remains unproved, so no positive decrease is claimed.

## 6. Comparison with003 must respect the path's second acceleration

The translation remainder is materially sharper for THIS exact rigid-motion path: it uses the actual cross farfield moment and an explicit quartic error, with no weak resolvent, observation or matrix-perturbation norm. Its geometry/reach are preserved exactly. It does not improve a known first-order a, since this path has a=0 at the axial anchor.

It also cannot simply be substituted for003's B for the straight normal graph having the same initial eta. A translated surface written as a normal graph over the base has second graph acceleration

    rho''(0)=-II(e1_T,e1_T),
    e1_T=e1-(e1.nu)nu,

where II uses the outward-positive curvature of the convex base. This follows by expanding signed distance at x+rho nu-s e1. Therefore, in normalized units,

    E_translation''(0)=E_straight_graph''(0)
                       +E'[-II(e1_T,e1_T)]
                     =E_straight_graph''(0)
                       +integral_Gamma1 II(e1_T,e1_T) G1 dS.

The extra actual-source term is not known to vanish at this pair. Thus comparing the explicit translation Theta with the graph Hessian requires this term; merely matching the initial normal direction is insufficient. At a genuinely stationary pair it would vanish, but stationarity is not an assumption available here.

## Scope and stopping point

The source-specific radial substitution and energy argument prove eventual positive DIAGONAL correlation and a sharper paid quartic remainder. They do not determine the sign of the full actual Theta, because(4.2) is unpaid. This is a concrete researched mechanism boundary. It leaves the original favorable source response and CB/SC terminal targets unresolved. No new generic budget, surrogate source, numerical scattering or new radius was introduced.

Read dependencies:005 and its endpoint supplement007, the FULL old prolate/source proofs already recorded, and M-shared C005. C004 and any C verdict remain uninspected and unused. All mathematical statements here are author derivations only; no independent audit/service acceptance is claimed.

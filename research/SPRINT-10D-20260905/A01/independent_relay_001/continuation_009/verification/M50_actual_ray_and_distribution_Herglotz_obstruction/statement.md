# Complete combined M50 statement

This submission asserts both complete statements below, with their shared exact auxiliary base and all scope restrictions. The full two-saddle asymptotic and additive completed-product interface are included, as are the physical distribution-jet exclusion, complete mapping and sharp countertest. No prior verdict is a premise; the original target remains unresolved.

# Exact statement: distribution Herglotz curvature cannot repair the actual plane tangent

Fix k=1,d=e_z. Let a<b be the first two positive zeros of j_1,
Psi(theta)=theta_x+i theta_y, t=theta_z, U_0=j_1(r)Psi, p=exp(ix_z),
kappa_R=j_1'(R), h_l=j_l+i y_l, tau_l=h_l(b)/h_l(a), and
sigma_l=Im tau_l. Use the complete canonical first-order solution
W_p=p+V_p, real f_p,R, and actual Q_p,R=f_p,R W_p'(R) in the
carrying full first-order and range proofs. In the positive basis
Psi P_l'(t), of squared norm 4pi l(l+1)/(2l+1), let q_R,l be the
imaginary coefficient of Q_p,R and define the completed exact defect

    N(t)=sum_(l>=2)n_l P_l'(t),
    n_l=Re(tau_l)q_a,l-q_b,l.

The complete proofs, not their verification verdicts, form the
mathematical dependencies listed in SOURCE_BINDING.json.

## A. Actual local nonexistence

Let v_epsilon be a common path of entire Helmholtz incident fields,
C^2 in epsilon in every local spatial C^m norm, with

    v_epsilon=(1-epsilon)U_0+epsilon p+epsilon^2 v_2+o(epsilon^2),
    v_2(x)=<mu(omega),exp(i omega.x)>, mu in D'(S^2),

where the directions omega are real and mu may be complex.
There are no real radial graph paths

    rho_R=R+epsilon f_R+epsilon^2 g_R+o(epsilon^2), R=a,b,

C^2 in epsilon in every C^m(S^2), with arbitrary real smooth
f_R,g_R, for which the actual sound-soft scattered far fields
of the two graphs satisfy

    ||u_a^infinity(epsilon)-u_b^infinity(epsilon)||_(C(S^2))
                                                    =o(epsilon^2).

This includes every finite complex measure mu, every fixed polynomial
incident path with such a v_2, and every common density path that is
C^2 in the strong distribution topology with the stated first field
jet. It consequently excludes O(epsilon^3) or exact local agreement
under those same hypotheses.

The proof combines the full incident-to-defect result B below with
the new complete physical-ray proof. Explicitly put

    xi=a/b, C_0=xi/[2b^2(1-xi^2)], A_b=C_0 xi,
    gamma_a=2bC_0/(1-xi^2), gamma_b=xi^3 gamma_a,
    B_*=1/(kappa_a a xi^4)-1/(kappa_b b xi^2)<0,
    C_*=8 A_b gamma_b B_*/sqrt(3)!=0,
    r_n=4pi(n-1/3)/(3sqrt(3)), T_n=4r_n^3/b^3.

For this exact actual N, the carrying two-saddle proof gives

    |Ev N(iT_n)|>=(|C_*|/2)r_n^5 exp(bT_n+3r_n/2)

for all sufficiently large n. It contradicts B's bound for every
fixed finite distribution order M. No lower bound at every large T
and no extrapolation of an older strict-sector formula is asserted.

## B. Exact full/central equations and Herglotz bounds

If common smooth first/second Eulerian fields exist for such an
actual second jet, write W^+=p+V and Z=v_2+Z^s with V,Z^s outgoing.
Their whole boundary equations are

    W^+(R)=-kappa_R Psi f_R,
    Z^s(R)+v_2(R)+Q_R+kappa_R Psi h_R=0,
    Q_R=f_R(W^+)'(R), h_R=g_R-f_R-f_R^2/R real.

Let

    v_2^(1)(R,theta)=Psi H_R(t),
    H_R(t)=sum_(l>=1)A_l j_l(R)P_l'(t),
    a_l=Im A_l, I_R=Im_# H_R=(H_R-H_R#)/(2i),
    H#(t)=overline(H(overline t)),
    Rop(P_l')=Re(tau_l)P_l'.

For the inner outgoing m=1 coefficients z_l, the exact equations are

    sigma_l Re z_l=n_l+y_l(a)sigma_l a_l, l>=2,
    N_H=N+Rop I_a-I_b
       =sum_(l>=2)[n_l+y_l(a)sigma_l a_l]P_l' in E2,

where E2 here entails |N_H(t)|<=C exp(C sqrt(1+|t|)).
The regular incident changes no degree-one boundary equation:
j_1(a)=j_1(b)=0, and q_b,1=tau_1 q_a,1 is the central resonance.
No low zero of y_l(a) is divided by in this identity.

If mu has order M, then

    |v_2(x)|<=C(1+||x||)^M exp(||Im x||), x in C^3,
    |A_l|<=C(1+l)^M,
    |I_R(iT)|<=C(1+T)^M exp(RT)/sqrt(1+T^2).

The last bound is proved by real-rotation projection at
theta_T=(sqrt(1+T^2),0,iT), using both signs before taking Im_#.
For a finite measure one has |v_2(x)|<=||mu||_TV exp(||Im x||),
|A_l|<=(3/sqrt(2))||mu||_TV, and the individual I_R bound with
M=0 and constant ||mu||_TV.

The exact completed inner transfer obeys

    |Rop I_a(iT)|<=C(1+T)^(M+1)exp(cT),
    c=3a^2/(2b)<b.

Consequently actual agreement requires

    |Ev N(iT)|+|N(iT)|<=C'(1+T)^(M-1)exp(bT), T>=1.

All constants may depend on the chosen distribution and smooth
outgoing coefficient. No uniformity over unbounded orders is claimed.
All real smooth first solutions have W^+=W_p+c_1 i h_1 Psi, c_1 real;
their q_R,l for l>=2, and hence this N, are exactly unchanged.

## C. Isolated central criterion and sharp forcing countertest

For smooth central data with the degree-one resonance satisfied,
choose L large enough that y_l(a)!=0 for l>=L. The isolated m=1
block admits a finite-order-distribution Herglotz second coefficient
and a smooth outgoing correction if and only if

    -n_l/[y_l(a)sigma_l], l>=L,

is bounded by a polynomial in l. This does not assert sufficiency
for the other azimuthal pairs or characterize finite measures.

The explicit order-one distribution Herglotz field

    v_*(x)=i(x_x+i x_y)exp(ix_z)

has I_R^*=R cos(Rt). Prescribing the NONCANONICAL test loads
Q_R^*=-v_*(Rtheta), the second-order whole boundary equations are
solved by Z=v_*, Z^s=0, h_R=0. Their unmodified defect is

    N_*(t)=b cos(bt)-Rop[a cos(at)],
    N_*(iT)=(b/2)exp(bT)[1+o(1)],

and N_* is not E2, but its modified defect is exactly zero.
No assertion Q_R^*=f_R(W^+)' is made. This is an interface
countertest, not an actual obstacle pair; it shows why N not in
E2 or exp(bT) growth alone is insufficient for A.

## D. Scope and complete proof files

A is proved in ACTUAL_HERGLOTZ_OBSTRUCTION.md using the complete
mapping proof PROOF.md and the complete physical_ray_stokes/PROOF.md,
including their carrying full proofs and certificate sources.

The second incident coefficient itself is required to be
distribution Herglotz. The theorem does not exclude paths that
are Herglotz for each nonzero epsilon but merely C^2 in local field
topology with a non-Herglotz second coefficient. It does not exclude
arbitrary entire curvature, assert continuation to epsilon=1, or
solve the original fixed coefficient-one plane-wave uniqueness
problem. The whole statement is local at the auxiliary base.



---

# Exact statement: actual physical-ray two-saddle contrast

Fix k=1 and the first two positive j1 roots a<b. Use precisely the complete canonical first-order solution and actual central quadratic defect N of the carrying M33/SECOND_ORDER_RANGE_AUDIT/actual completed-contrast proofs, with all finite coefficients, completed products, and the positive Psi P_l' convention retained. The carrying full proofs are part of this statement's mathematical dependencies; no prior verdict is a premise.

Let

    xi=a/b, C=xi/[2b^2(1-xi^2)], A_b=C xi,
    gamma_a=2bC/(1-xi^2), gamma_b=xi^3 gamma_a,
    kappa_R=j1'(R)=cos(R),
    B_*=1/(kappa_a a xi^4)-1/(kappa_b b xi^2)<0,
    C_*=8 A_b gamma_b B_*/sqrt(3) != 0,
    Ev f(t)=[f(t)+f(-t)]/2.

For T>0 put r=(b^3T/4)^(1/3). Then the actual full-series contrast obeys

    Ev N(iT)=C_* r^5 exp(bT+3r/2)
        [cos(3sqrt(3)r/2+2pi/3)+O(1/r)]

as T tends to infinity. The error is additive and bounded uniformly for all sufficiently large positive real T. The proof retains both roots w_+=r exp(i pi/3) and w_-=r exp(-i pi/3) of the negative real cubic argument. It does not extrapolate the previous strict-sector asymptotic.

For

    r_n=4pi(n-1/3)/(3sqrt(3)), T_n=4r_n^3/b^3,

all sufficiently large integers n satisfy

    |Ev N(iT_n)| >= (|C_*|/2)r_n^5 exp(bT_n+3r_n/2).

The actual N has real coefficients, so |N(iT_n)| has the same lower bound. In particular no bound C(1+T)^M exp(bT), with fixed finite C,M, holds on the entire positive imaginary ray. No such lower bound is claimed for every sufficiently large T: the even contrast has infinitely many zeros there.

The proof also establishes the needed completed-product interface without a zero-free assumption. Take a closed wedge |arg t-pi/2|<=eta<pi/4 and a slightly enlarged wedge still of this kind; define w_+,w_- there by the root branches in PROOF.md Section 3, at any fixed positive cubic scale. Suppose G is globally entire with bound C exp(A(1+|z|)^sigma), some sigma<1, and has on the enlarged wedge a bound by a finite sum of envelopes |z|^p[exp(3Re w_+(z))+exp(3Re w_-(z))]. Then, for s in a fixed compact subinterval of (0,1] and a fixed carrier z_0=-ic, c>0,

    S_s[e^(z_0 dot)G](t)
       =s^2e^(s z_0t)[G(st)+O(E(st)/|t|)],
    S_s(P_l')=s^(l+1)P_l'.

This is an additive envelope estimate for the full completed product; it remains valid at zeros of G. The exact pure multiplier, full translated resolvent tail, standing Mellin integrals, and final V multiplier are all retained.

The endpoint comparison with a finite-order real-direction Herglotz field uses the elementary bound C(1+||z||)^M exp(|Im z|). Applying it to a second-order incident correction still requires the separate exact incident-to-defect equation. This statement does not independently assert that equation, classify every first-order choice, prove a nonlinear continuation obstruction for unrestricted families, or solve the original fixed coefficient-one plane obstacle problem.

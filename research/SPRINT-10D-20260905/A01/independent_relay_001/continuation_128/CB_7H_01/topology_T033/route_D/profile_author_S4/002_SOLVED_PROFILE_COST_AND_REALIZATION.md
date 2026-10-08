# S4/002: actual solved-source profile costs, both control types

Author derivation only. All constants below depend on k,A, positive profile
bounds, and the indicated actual fixed-background source families. They are
not multiples of ||F_1-F_2|| unless explicitly written. No numerical scan,
external search retry, free complex weights, or acceptance is asserted.

## 1. Charge equation and a proved inverse bound

Use the SAME disk Omega={|z|<L}, L=A sqrt(R), x_z=-Rd+z. For a real measurable
profile s<=sigma(z)<=S, 0<s<S<infinity, define

    C_j u=4pi int_Omega G_j(x_z,x_z')u(z')dz',
    B_j=M_(1/sigma)+C_j,  f_j=U_j(x_z),
    u_j=B_j^(-1) f_j,
    P_j u(theta)=4pi int_Omega U_j(x_z;-theta)u(z)dz.

The letter P here denotes this radiation map, not an incident control. The
physical coefficient-one p is unchanged. The sheet is a mathematical
diagnostic; the finite positive-radius realization is proved in section 5.
With u=sigma a these equations are exactly S2's complete sheet equations.

For clarity, the inverse is not a premise. Write C_0 for the free kernel
exp(ik|z-z'|)/|z-z'|. Its real quadratic form is nonnegative: extend a disk
function by zero to the plane, use outgoing k+i epsilon, and transform in
the transverse variables. The multiplier of 4pi Phi is
2pi i/sqrt((k+i epsilon)^2-|q|^2), whose real part is positive because the
square root has positive imaginary part. Plancherel proves positivity.
On a finite disk the regularized kernels converge in operator norm as
epsilon decreases to zero, by the integrable Schur bound. Thus positivity
persists for real k, including the grazing frequencies. This is the explicit
argument in S2/002 section 2, with the sigma factor removed.

The actual reflected kernel obeys |R_j(x_z,x_z')|<=C_D/R^2. Consequently

    ||C_j-C_0|| <= 4pi C_D |Omega|/R^2 =: delta_R,
    Re<B_j u,u> >= (1/S-delta_R)||u||_2^2.

Choose R so delta_R<=1/(2S), and write kappa=2S. The lower bound gives
injectivity and closed range; the adjoint has the same real lower bound,
so the range is dense and hence all of L2. Therefore ||B_j^(-1)||<=kappa.
This pays the inverse even though ||C_0|| can grow with L.

The actual source and return bounds imply

    ||f_j||<=C L, ||f_1-f_2||<=C L/R,
    ||u_j||<=C L,
    B_1(u_1-u_2)=f_1-f_2-(C_1-C_2)u_2,
    ||u_1-u_2||<=C L/R.                                    (4)

Indeed ||C_1-C_2||<=C L^2/R^2 and L^2=A^2 R. This includes both complete
backgrounds and the source feedback, for any bounded positive common
profile, not only a constant profile.

## 2. Exact derivative and its source-specific radiation estimate

Let sigma_j(t)=sigma+t eta_j, with real eta_j in L-infinity and a positive
interval. For each j define m_j=eta_j/sigma_j^2, n_j=eta_j^2/sigma_j^3. Then

    w_j=partial_t u_j=B_j^(-1)(m_j u_j),
    z_j=partial_t^2 u_j=2B_j^(-1)(m_j w_j-n_j u_j),
    H^s=F_1-F_2-P_1u_1+P_2u_2,
    partial_t H^s=-P_1w_1+P_2w_2.                         (5)

For uniform estimates on a path with s/2<=sigma_j(t)<=2S, choose R large
enough that delta_R<=1/(4S) and use kappa=4S throughout that path. The
baseline bound kappa=2S in section 1 is not silently reused with a doubled
upper profile bound. All later path constants include this adjustment.

B'_j=-M_m and B''_j=2M_n establish the signs. P_j is independent of the
profile only at sheet level; the finite PULLBACK radiation map Q_j has the
nonzero derivatives in S4/001. No assertion setting dot Q_j=0 at finite
radius is made.

The full flux identity in charge normalization is

    c_rad ||P_j w||^2=4pi Im<B_j w,w>,
    c_rad=k/(16pi^2).                                    (6)

To check the factor, the layer 4pi int G_j w has jump -4pi w across the
plane, trace C_j w, and zero trace on all old walls. Sum Green identities
on both sides; the outgoing flux equals 4pi Im<C_jw,w>. The real multiplier
M_(1/sigma) changes no imaginary part. Smooth densities are dense, and the
finite-disk maps are bounded, so (6) holds in L2. In particular a SOLVED
source B_j w=b satisfies

    ||P_jw|| <= sqrt(4pi kappa/c_rad)||b||.                 (7)

This uses the actual forcing b. It is not a uniform bound for P_j on
arbitrary sources as the disk grows.

## 3. Common profiles: the transverse derivative and nonlinear cost

Let F=F_1-F_2, and let Pi_perp be orthogonal projection away from complex
span{F}; use Pi_perp=I if F=0. At a common profile and common eta, put
m=eta/sigma^2, E=||eta||_infinity, delta u=u_1-u_2,
delta w=w_1-w_2. The COMPLETE difference equation is

    B_1 delta w=m delta u-(C_1-C_2)w_2.                  (8)

Equations (4)-(7) give

    ||w_j||<=C E L,
    ||m delta u-(C_1-C_2)w_2||<=C E L/R,
    ||delta w||+||P_1 delta w||<=C E L/R.                (9)

For any charge v define tau_R(v)=int exp(ik r_z)v(z)/r_z dz,
r_z=|x_z|. The actual auxiliary families and reciprocity give

    (P_1-P_2)v=F tau_R(v)+E_R v,
    ||E_R v|| <= [C_ang L/R^2+C_ret/R^2]||v||_1.         (10)

Here C_ang bounds the observation-direction derivative of the complete
two-background far-field family near -d, and C_ret bounds its radial
remainder. In particular these are not controlled by ||F|| alone.
Combining (8)-(10), including the full solved w_2, yields

    ||Pi_perp partial_t H^s||
      <= C E [L/R+L^3/R^2+L^2/R^2] <= C E R^(-1/2).    (11)

The SAME proof with u in place of w gives

    ||Pi_perp H^s|| <= C R^(-1/2).                     (12)

This avoids the unquantified E_L bulk convergence error, since the possibly
large scalar return is projected away exactly. It holds near alpha=0 and
elsewhere for the stated uniformly positive common profiles.

For a common profile path, the second derivative difference obeys

    B_1(z_1-z_2)=2m(w_1-w_2)-2n(u_1-u_2)-(C_1-C_2)z_2.

Its right side is O(E^2 L/R); individually ||z_j||<=C E^2 L. Applying the
same flux and angular-return bounds gives, uniformly on any interval with
s/2<=sigma+t eta<=2S,

    ||Pi_perp partial_t^2 H^s|| <= C E^2 R^(-1/2),
    ||Pi_perp[H^s(t)-H^s(0)-t partial_t H^s(0)]||
                                      <= C t^2 E^2 R^(-1/2).  (13)

These are useful full actual-source estimates, not an obstruction or a
real inverse. The actual residual (12) has the same upper-bound scale as
(11). No lower bound, angle separation, or inability to descend follows.

## 4. Independent profiles: uncancelled direct angular radiation

At the common baseline write eta_c=(eta_1+eta_2)/2 and
eta_a=(eta_1-eta_2)/2. Linearity of (5) gives

    partial_t H^s=L_c eta_c+L_a eta_a,
    L_c eta=-P_1 w_1(eta)+P_2 w_2(eta),
    L_a eta=-P_1 w_1(eta)-P_2 w_2(eta).                 (14)

The cancellation in (8) only applies to L_c. In particular
||L_a eta||<=C||eta||_infinity L by (7), rather than (11).

A more informative full-source decomposition is available without any
constant-density ansatz. Put

    B_0=M_(1/sigma)+C_0, p_0=exp(-ikR),
    u_0=B_0^(-1)p_0, w_0=B_0^(-1)[(eta/sigma^2)u_0],
    P_0 w(theta)=4pi exp(ikR theta.d) w_hat(k theta_transverse).

Here B_0 has the already proved coercivity. From the complete old sources
and reflected kernels,

    B_j(u_j-u_0)=(f_j-p_0)-(C_j-C_0)u_0,
    B_j(w_j-w_0)=(eta/sigma^2)(u_j-u_0)-(C_j-C_0)w_0.

Their loads are O(L/R) and O(E L/R), respectively. Equation (7) controls
P_j(w_j-w_0) by C E L/R. The individual version of (10) gives
(P_j-P_0)w_0=F_j tau_R(w_0)+O(E R^(-1/2)). Thus

    L_a eta=-2P_0 w_0-(F_1+F_2)tau_R(w_0)
                                         +O_(L2)(E R^(-1/2)). (15)

Both terms in (15) are ACTUALLY solved from the same real eta. In particular
there is no independent complex coefficient multiplying F_1+F_2. The direct
term can cost O(E sqrt(R)); |tau_R(w_0)|<=C E. It cannot be thrown away by
differentiating alpha, or by treating (11) as the derivative for all controls.

There are explicit angle and real-source constraints before any inverse:
if rho(theta)=theta-2(theta.d)d, then exactly

    P_0w(theta)=exp(2ikR theta.d)P_0w(rho(theta)).        (16)

This follows by evaluating the SAME transverse Fourier transform at the
two hemispheres. Also B_0 w_0=(eta/sigma^2)u_0 requires
Im[(B_0w_0) conjugate(u_0)]=0 almost everywhere, and B_0w_0=0 wherever
u_0=0. These are necessary real-source constraints, not a sufficient
controllability theorem. The full corrected radiation still has the old
return and remainder in (15). No hemispherical truncation is made.

For independent paths, (5)-(7) also prove the complete sheet nonlinear bound

    ||H^s(t)-H^s(0)-t partial_t H^s(0)|| <= C t^2 E^2 L, (17)

where E=max||eta_j||_infinity and the profile stays in a fixed positive
interval. At fixed R this is a paid Taylor bound, not an all-angle right
inverse or a cumulative correction budget.

## 5. Return to positive-radius wall speeds, including derivatives

This paragraph restricts the continuum profiles to fixed smooth bounded
sigma,eta_1,eta_2 on the closed disk. The estimates (4)-(17) themselves
required only L-infinity bounds. Fix R FIRST. On cells C_i of side h wholly
inside Omega take their averages sigma_i,eta_ji and radii
b_ji(t)=h^2(sigma_i+t eta_ji). The wall speeds are the REAL positive-radius
normal speeds h^2 eta_ji. Choose a compact t interval satisfying the legal
conditions in S4/001. This is the same finite center family, with no extra
layout or cap variant.

For the proof, transform the sheet charge by q=u/sqrt(sigma_j(t)). Its
operator is

    T_j(t)=I+M_sqrt(sigma_j(t)) C_j M_sqrt(sigma_j(t)),
    load=sqrt(sigma_j(t)) f_j.

The free part has nonnegative real quadratic form. The old return has norm
O(S L^2/R^2). The full finite A_j comparison is diag(S_0) plus the cell
compression of that weighted free kernel on constant sphere harmonics.
No nonconstant sphere harmonics are removed: they remain in diag(S_0).
The point-versus-cell and sphere-versus-point estimates in S2/002 section 6
apply with b_i between (s/2)h^2 and 2S h^2. Their row sums are bounded by

    C[k S h^2+S h V_h+S^2 h^2 V_h],
    V_h=1+log(1+L/h)+kL,

which tends to zero at fixed R. The reflected kernels add their complete
O(S L^2/R^2) part plus an approximation error tending to zero. Thus the
finite full inverses have a common bound for all sufficiently small h and
all t in this compact interval. This is a forward bound, not a shape inverse.

Here is why differentiation is legitimate instead of an exchange of limits
without proof. Differentiate each comparison block using S4/001. Weight
derivatives introduce bounded factors eta_ji/(sigma_i+t eta_ji). Sphere
position derivatives introduce beta_ji=O(h^2), just as a sphere displacement
did in the undifferentiated kernel error. A second derivative introduces a
second such factor. Away from neighboring cells the explicit Phi derivatives
are bounded by constants times k^m/s_distance and its higher inverse powers;
the accompanying O(h^2) displacements make their annular row sums tend to
zero. For adjacent and self cells use the explicit rescaled integrable cell
kernel; only its positive profile weights vary. The diagonal sphere kernel
derivatives are precisely the regular kernels in S4/001. Separate first
surface derivatives satisfy the same bounds, so the full X-to-Y interpolation
argument in D2/001 section 2 applies without a harmonic cutoff.

More explicitly, differentiating a sphere-point error term of size
b^2(k/s_distance+1/s_distance^2) costs only a constant depending on
s,S,E,k at first and second t order: beta_i/b_i is bounded and an extra
beta_i/s_distance is O(h). The cell-point errors have only differentiated
weights and hence the same O(h V_h) row sum. Smooth sigma,eta give uniform
convergence of their cell averages; the omitted boundary strip has vanishing
area. These observations bound A_j, dot A_j, ddot A_j uniformly in h at
fixed R, and make the comparison errors and their first two derivatives
tend to zero. Fixed-R constants may grow with R.

Galerkin solutions of T_j(t) and their derivatives converge in L2. To see
this without regularity at the disk edge, first use the coercive residual
estimate against cell averages of the true solution. Apply it next to
T q'=load'-T' q, and then to T q''=load''-T''q-2T'q'. Bounded operators and
strongly convergent cell projections suffice; continuity in t makes each
solution family a compact L2 set, hence gives uniform projection convergence
on the compact t interval. Smooth multiplier approximation adds a vanishing
operator error. This proves the derivative assertion also with the
piecewise averaged rather than original smooth profiles.

Lift the resulting cell charges u_ji^h to the FULL sphere trial

    vhat_ji=h u_ji^h/sqrt(sigma_i+t eta_ji).

This is sqrt(b_ji)a_ji^h, so the area and radius factors are exact. Let
e_j=v_j-vhat_j and e_load,j=g_j-A_j vhat_j. The foregoing estimates give
||e_load,j||+||partial_t e_load,j|| ->0 and

    A_j e_j=e_load,j,
    A_j partial_t e_j=partial_t e_load,j-dot A_j e_j.

The uniform finite forward inverse therefore yields e_j and partial_t e_j
tending to zero in the COMPLETE l2 X space. Smooth fixed-R auxiliary
kernels give uniform bounds on Q_j and dot Q_j; sphere/cell quadrature
and its first derivative converge. It follows that

    H_(R,h)(t) -> H^s_R(t),
    partial_t H_(R,h)(t) -> partial_t H^s_R(t)

in full angular L2, uniformly on that legal compact interval. The same
second-order argument proves the second-derivative convergence if needed.
This pays continuum use by genuine positive-radius wall speeds and complete
solved densities. It supplies existence of sufficiently small positive h
for each fixed R, not a uniform-in-R rate or a numerical geometry certificate.

## 6. Geometry and actual cost context

The source-family constants in (11)-(17) are the actual constants in S2's
full solvers. The finite Taylor constants of S4/001 remain available without
homogenization. Geometry costs remain: sum b_i is of order R for uniformly
positive profiles; the remote support distance is of order R; reach is at
most max_i b_i and tends to zero as h tends to zero. The curvature derivative
is explicitly recorded in S4/001. No uniform strong geometry control follows.

For the constant Fresnel baseline the M/005 flux computation gives
||F_j,new||^2/|Omega| ->16pi^2 at sigma=k/(2pi), A^2=pi/k. Multiplication
by |Omega|=pi^2 R/k yields 16pi^4 R/k, as corrected in its ERRATUM_001.
The paired small residual thus coexists with large individual radiation.
M/004's fixed-compact expansion also suppresses the old local field near
alpha=0. These are source/geometry costs, not endpoint exclusion theorems.

First unpaid correction arrow before the later endpoint screen: find a
real full-angle correcting control for the ACTUAL residual satisfying
(5), (16), the return terms and a usable nonlinear/strong-geometry budget.
Neither (11) nor a nonzero finite derivative supplies that arrow. The later
user steer is addressed separately in S4/003 and terminates the radius-only
endpoint investigation in its exact stated scope.

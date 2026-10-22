# W15 complete sharp-action actual-current theorem: round report preparation

Worker: max2. Gate started: 2026-10-21 17:27:45 UTC.
Native status: pending. Published complete source: 75f9cf2a12fda44a.
This preparation is not the final round report and does not assert acceptance.

## Work completed

Read and independently adopted the complete statement and proof from
GM a0b22cfba2c22004. Both new conclusions remain: the fixed-eta sharp
curvature-action bound on the complete actual current, and exact
compact-subcritical tightness for both bodies on the SAME459d sequence.
No mathematical text was changed. Only DLMF grounding metadata was extended.

## Full submitted statement

Let J be a positive integer, and let B_1,...,B_J be bounded strictly convex
open subsets of the plane with complete real-analytic embedded Jordan
boundaries and everywhere positive curvature. Fix 0<s_0<=s_1<infinity
and Z_0>=0. Let C be the family

    B=s R B_j+v,  1<=j<=J,  s_0<=s<=s_1,
    R in SO(2),  |v|<=Z_0.

For B in C, K>0 and alpha in S^1, let U be the actual sound-soft total
field for the coefficient-one incident wave exp(iK alpha.x): it solves
(Delta+K^2)U=0 on the complete exterior, has zero trace on the complete
boundary, and U-exp(iK alpha.x) satisfies the outgoing two-dimensional
Sommerfeld condition. Let nu be the material-to-exterior normal,
kappa>0 the boundary curvature, ds positive arclength, and
w=K^(-1)partial_nu U. Put N=K^(1/3).

Let Ai be the standard real Airy function, characterized by Ai''(x)=x Ai(x)
and Ai(x)~x^(-1/4)exp(-2x^(3/2)/3)/(2sqrt(pi)) as x tends to +infinity.
Let a_1>0 be the smallest positive number with Ai(-a_1)=0. Define

    beta=(sqrt(3)/2)a_1,   lambda=beta/2^(1/3).

The illuminated arc is I={alpha.nu<=0}. At a shadow point x, let
S_1(x),S_2(x) be the integrals of kappa^(2/3)ds along the two shadow
paths from the two tangencies to x. Define

    Gamma(x)=lambda min(S_1(x),S_2(x)) on shadow,
    Gamma(x)=0 on I.

Then, for every fixed eta in (0,1), there are C_eta,K_eta>0,
depending only on eta and the fixed family, such that

    integral_(boundary B) exp(2(1-eta)N Gamma)|w|^2 ds
                       <=C_eta K^(7/3), K>=K_eta,             (A)

uniformly in B and alpha. Thus the requested polynomial exponent can
be chosen to be 7/3 for every eta.

Here is the precise actual-source consumer. Fix k>0, d in S^1, and
let e be its counterclockwise quarter-turn. Define

    n(theta)=-cos(theta)d+sin(theta)e,
    T(theta)=sin(theta)d+cos(theta)e,
    h(theta)=1+(89/24)cos(theta)^4-(81/40)cos(theta)^6,
    p(theta)=-(5/3)sin(2theta)+(28/15)sin(4theta)+(9/5)sin(6theta),
    epsilon=1/1000, 0<delta<min(1/192,3epsilon/32),
    H_+=1+epsilon h, H_-=1+delta p,
    X_j=H_j n+H_j' T, rho_j=H_j+H_j'', j=+,-.

A prime in these formulas denotes theta differentiation. Let B_j be
the bounded interiors of these support curves and put r_+=1+epsilon,
r_-=1. Let R_omega denote counterclockwise rotation by omega. Choose
once any sequence supplied by fact_id 459d8bd60c5aab79, indexed by all
sufficiently large integers m. Write its parameters as K=K_m,
L=K/k, E_K=log(2+K)/K, s_K,phi_K,psi_K, and set

    Y_+(theta)=s_K R_(phi_K)X_+(theta+phi_K),
    Y_-(theta)=R_(psi_K)X_-(theta+psi_K),
    A_+=L s_K R_(phi_K)B_+, A_-=L R_(psi_K)B_-.

Thus the complete physical walls are L Y_j(S^1). There is a fixed
constant C_*>0 with |s_K-1|+|phi_K|+|psi_K|<=C_*E_K, and the sequence
has strict nesting and all the exact balance identities of 459d.
Define rho_(K,j)>0 by Y_j'=rho_(K,j)T. Let nu_j be the
material-to-exterior normal, so nu_j(LY_j(theta))=n(theta).
Let U_j be the independently solved sound-soft total field on the
complete exterior of A_j for the same unit plane exp(ikd.x), with
zero boundary trace and outgoing scattered part, and put

    w_j(theta)=partial_(nu_j)U_j(LY_j(theta))/k,
    ds_Y=rho_(K,j)(theta)dtheta,
    ell_j=intrinsic arclength distance on Y_j to {d.n<=0}.

The shadow in the next integral is {theta:d.n(theta)>0}.
For every compact interval I_0=[t_0,T_0] with
0<t_0<T_0<lambda r_+^(-2/3), and every finite Z>=0, put

    a_(tN,z)=sqrt(1-z^2/(tN)^2)d+(z/(tN))e.

For all sufficiently large K this is defined for t in I_0, |z|<=Z.
The complete actual currents satisfy, for each j,

    lim_(R->infinity) limsup_(m->infinity)
       sup_(t in I_0, |z|<=Z)
       N^4 integral_(shadow,ell_j>R/N)
          exp(2tN a_(tN,z).Y_j)|a_(tN,z).n| |w_j|^2 ds_Y
       =0.                                                   (B)

The sequence is fixed before eta, I_0, Z, R or logarithmic cutoffs
are chosen. Both propagation paths and all actual incident/scattered
phases are retained. Conclusion (B) is precisely the full actual-shadow
tightness condition (T) in fact_id 4a6b18fc73ef4082. Its accepted
part A consequently applies with its exact canonical normalization.
No scalar sign throughout the subcritical interval, shadow lower
bound, cap eigenvalue estimate, supercritical comparison, pressure comparison
for all directions, or original uniqueness theorem is asserted here.

## Full submitted proof

## 1. Exact conjugated collar operator

All new estimates below are internal steps of this one theorem. Imported
results are identified by their accepted fact_id or by the exact direct
external reference. In particular, the cylinder estimate is proved here
before its actual-source application.

Parametrize the boundary by periodic arclength s, oriented so that
nu'=kappa X'. Put omega=exp(i pi/3), c=sqrt(3)/2, and

    A(s,t)=1+omega kappa(s)t,
    P_K=-omega^(-2) A^(-1)partial_t(A partial_t)
        -A^(-1)partial_s(A^(-1)partial_s)-K^2,           (1)

on the periodic cylinder 0<t<b, with Dirichlet traces at both ends.
This is the exact complex-normal pullback at X(s)+omega t nu(s)
used in fact_id 0cd40f0fda527b7d, proof section 1. Integration and
norms here use real ds dt. The complex density A is not replaced by
its modulus or by one.

All positive lower bounds for kappa and all finite geometric
derivative bounds used below are uniform on the stated finite-list
compact-similarity family. Fix a preliminary b_0>0 so that kappa b_0
is uniformly small. Constants denoted C below can be chosen uniformly
for 0<b<=b_0, K>=1 and 0<eta<1 until the H^2 estimate. The collar width
will later be fixed as a function of eta, before K is chosen.

Write m=kappa^(2/3), N=K^(1/3), G=(1-eta)lambda. For now let Phi be
any real smooth periodic function satisfying

    |g|<=G N m,   g=Phi',   |g'|<=C_0 N^2,              (2)

where C_0 is fixed independently of K. Let Q=e^Phi P_K e^(-Phi),
u be in H^2 with the stated boundary conditions, and f=Qu.
For any real smooth multiplier psi, integration by parts gives

    integral A f psi conjugate(u)
      =integral omega^(-2)A
                    [psi|u_t|^2+psi_t u_t conjugate(u)]
        +A^(-1){psi[|u_s|^2-g^2|u|^2+2i g j]
                    +psi_s(u_s-gu)conjugate(u)}
        -K^2 A psi |u|^2,
    j=Im(u_s conjugate(u)).                             (3)

The tangential product before expansion is
(u_s-gu)[psi conjugate(u_s)+(psi_s+g psi)conjugate(u)].
This also checks the sign of the drift. Both normal boundary terms
vanish by the Dirichlet traces. Formula (3) is exact: the apparent
g' term in the expanded differential operator has been integrated
by parts, not dropped. Approximation gives the identity on the
whole H^2 Dirichlet domain.

Use the following internal abbreviations:

    H=integral m|u|^2,       D=integral m|u_s|^2,
    T=integral |u_t|^2,      V=integral kappa t|u|^2,
    S=integral kappa t|u_s|^2,
    F=||f||_2,               R=F sqrt(H),
    E=T+S+K^2 V.

In particular H is uniformly equivalent to ||u||_2^2. The symbol R
in these energy calculations is a nonnegative number, not the rotation
in the statement or the tail parameter there. From the formula for A,

    1<=Re A<=1+Cb,
    1-Cb<=Re(A^(-1))<=1,
    |Im(A^(-1))|<=Ct,   |A|^(-2)>=1-Cb,
    Re(omega^(-2)A)=(-1+kappa t)/2<0.                  (4)

### 1.1 Coarse derivative control, with no sharp assumption

First take psi=m in the real part of (3). The normal-square term
is bounded by CT, the mass term by (1+Cb)K^2H, and the g^2 term
by CN^2H. The drift costs CbN sqrt(DH), since its real part contains
Im(A^(-1)). The psi_s term costs C sqrt(DH)+CNH. Thus

    (1-Cb)D <=(1+Cb)K^2H+CT+CN^2H
                  +C(1+bN)sqrt(DH)+CR.                (5)

Absorb a fixed small multiple of D from the last square-root term.
Its companion C(1+bN)^2H is at most CN^2H. Since N^2<=K^2,
and b_0 is sufficiently small, this gives

    D<=C(K^2H+T+R).                                    (6)

The imaginary part of (3) for psi=1 is

    -Im integral A f conjugate(u)
      =c integral [(1+kappa t)|u_t|^2
             +(kappa t/|A|^2)(|u_s|^2-g^2|u|^2)
             +K^2 kappa t|u|^2]
        -2 integral Re(A^(-1))g j.                    (7)

The negative g^2 term is at most CN^2V. For all sufficiently large
K, independently of b and eta in the ranges above, it is absorbed
into a fixed fraction of K^2V. Moreover
|integral Re(A^(-1))g j|<=G N sqrt(DH). Therefore

    E<=C N sqrt(DH)+CR.                                (8)

Equations (6) and (8) close without an inverse estimate for Q.
Indeed taking square roots in (6) gives

    N sqrt(DH)
       <=C K^(4/3)H+C N sqrt(TH)+C N sqrt(RH).

In (8), Young's inequality bounds the second term by T/2+CN^2H,
after selecting its fixed coefficient there, and the third by
CR+CN^2H. Since T<=E and N^2<=K^(4/3), one obtains

    E<=C(K^(4/3)H+R),
    D<=C(K^2H+R).                                     (9)

This is a preliminary estimate for arbitrary forcing, all
tangential frequencies and all normal frequencies. It does not
presuppose localization near |xi|=K or the desired sharp inverse.

### 1.2 Refine the real tests using (9)

Return to (5). From (9),

    T<=C K^(4/3)H+CR,
    sqrt(DH)<=C KH+C sqrt(RH).

Consequently (1+bN)KH<=C K^(4/3)H, and
(1+bN)sqrt(RH)<=CR+C(1+bN)^2H<=CR+CN^2H.
Dividing by 1-Cb in (5) now gives constants uniform in b<=b_0:

    D<=(1+Cb)K^2H+C K^(4/3)H+CR.                       (10)

Taking square roots, multiplying by N sqrt(H), and using
N sqrt(RH)<=R+CN^2H and N^2<=K yields

    2G N sqrt(DH)
       <=2G(1+Cb)K^(4/3)H+CKH+CR.                     (11)

Only the geometric coefficient Cb affects the leading constant.
The curvature-derivative and drift errors in the real equation
are now lower order in K.

Next take psi=kappa t in the real part of (3). Here psi_t=kappa
and psi_s=kappa' t. The normal-square and negative g^2 terms are
nonpositive by (4). Move them to the other side and discard the
resulting nonnegative quantities. The positive tangential
coefficient is at most one, and the mass coefficient is at least
one. The other terms give

    S>=K^2V-C sqrt(TH)-C(1+bN)sqrt(SV)-CNV-CbR.          (12)

The individual errors are: psi_t contributes C sqrt(TH);
psi_s contributes C sqrt(SV)+CNV; and the drift contributes
CbN sqrt(SV), using |Im(A^(-1))|<=Ct. The forcing contributes
CbR. These exhaust the identity, including derivatives of curvature.

Their sizes can now be checked without a leading Young loss.
Equation (9) implies

    sqrt(TH)<=C K^(2/3)H+C sqrt(RH)
              <=C K^(2/3)H+CR,
    sqrt(SV)<=(S+K^2V)/(2K)<=E/(2K),
    (1+bN)sqrt(SV)
              <=C K^(2/3)H+CR,
    NV<=N K^(-2)E<=C K^(-1/3)H+C K^(-5/3)R.

For the first bound use sqrt(RH)<=R+H and K>=1. For the third
use 1+bN<=CN and (9). Hence

    S>=K^2V-C K^(2/3)H-CR.                             (13)

This is the missing real characteristic constraint. It supplies
a second copy of the K^2 kappa t potential in the imaginary energy.
It holds on the full domain with the actual forcing, not merely
for a selected tangential Fourier mode.

### 1.3 The sharp gap and its parameter order

Keep the full positive K^2V term in (7), bounding the negative g^2
term on the right. This gives

    c[T+(1-Cb)S+K^2V]
        <=2G N sqrt(DH)+CN^2V+CR.                     (14)

Equation (9) implies N^2V<=C H+C K^(-4/3)R. Substituting (13)
and then (11) into (14) therefore gives, after increasing fixed
geometric constants,

    c(1-C_*b)[T+2K^2V]
       <=2G(1+C_*b)K^(4/3)H+CKH+CR.                   (15)

Here C_* and C are independent of b<=b_0, eta and K. This
independence follows from (3)--(14): only bounded coefficients,
uniform positive curvature, and algebraic inequalities were used;
no Poincare or elliptic constant on a shrinking cylinder has entered.

The exact Dirichlet Airy inequality is

    integral_0^b (|v'|^2+a t|v|^2)
       >=a_1 a^(2/3) integral_0^b |v|^2,
       a>0, v in H^1_0(0,b).                           (16)

Here is the proof and the precise external input. Ai solves
Ai''(x)=x Ai(x); its real zeros are negative, with -a_1 the largest;
and Ai is positive for sufficiently large positive x by
Ai(x)~x^(-1/4)exp(-2x^(3/2)/3)/(2sqrt(pi)).
These statements are NIST DLMF, Chapter 9, equations 9.2.1 and
9.7.5 and section 9.9(i), read in their real-axis conventions.
The absence of zeros to the right of -a_1 and that asymptotic show
that e(t)=Ai(a^(1/3)t-a_1)>0 for t>0. It satisfies
-e''+at e=a_1 a^(2/3)e. For v compactly supported in (0,b),
direct integration of the square gives

    integral (|v'|^2+(at-a_1 a^(2/3))|v|^2)
                    =integral e^2 |(v/e)'|^2>=0.

Approximation in H^1_0 proves (16), also for complex v. No
nonself-adjoint spectral theorem is used. The primary formula
pages are https://dlmf.nist.gov/9.2.E1,
https://dlmf.nist.gov/9.9.i and https://dlmf.nist.gov/9.7.E5;
the source identifiers are also in the structured external_refs.

Apply (16) at every s with a=2kappa(s)K^2 and integrate. Then

    T+2K^2V>=a_1 2^(2/3)K^(4/3)H,
    c a_1 2^(2/3)=2lambda.                             (17)

Fix b=b_eta with 0<b<=b_0 and C_*b<=eta/4. With G=(1-eta)lambda,
the leading gap in (15) is at least

    2lambda[(1-C_*b)-(1-eta)(1+C_*b)]
       =2lambda[eta-C_*b(2-eta)]>=lambda eta.

Choose K sufficiently large that CK<=lambda eta K^(4/3)/2.
Equations (15)--(17) imply

    (lambda eta/2)K^(4/3)H<=CR.

For H=0 the next estimate is immediate. For H>0, divide by sqrt(H)
and recall R=F sqrt(H). Thus

    ||u||_2<=C_eta K^(-4/3)||Qu||_2.                    (18)

All choices have the required order: fixed family, then eta,
then a fixed positive collar width b_eta, then a frequency
threshold. There is no K-dependent consumption of the eta margin.

Substitute (18) into (9). It gives

    ||u_t||_2<=C_eta K^(-2/3)F,
    ||u_s||_2<=C_eta K^(-1/3)F.                         (19)

The exact expanded conjugation is

    Q=P_K+2A^(-2)g partial_s
            +A^(-1)partial_s(A^(-1)g)-A^(-2)g^2.       (20)

The extra first-order coefficient is O(N), and the zero-order
coefficient is O((1+C_0)N^2), using (2). The accepted proof section 1
of fact_id 0cd40f0fda527b7d gives, at this fixed b_eta,

    ||u||_(H^2)<=C_b(||P_Ku||_2+(1+K^2)||u||_2).

The constant may depend on b_eta but is independent of K and the
body in the stated family. Equations (18)--(20) give explicitly

    ||P_Ku||_2<=C_eta[1+(1+C_0)K^(-2/3)]F,
    ||u||_(H^2)<=C_eta[K^(2/3)+1+C_0 K^(-2/3)]F
                   <=C_(eta,C_0) K^(2/3)||Qu||_2.       (21)

Here C_eta includes dependence on the fixed b_eta. The abstract H^2
constant is allowed to depend on the fixed derivative bound C_0;
the gap estimates (18)--(19) did not use C_0. The action smoothing
below has a uniform C_0 determined by the fixed family and a fixed
mollifier, so (21) has the required C_eta in its actual-source use.

For each fixed K, smooth multiplication by exp(Phi) is an isomorphism
of this Dirichlet domain. The inverse of P_K exists by the accepted
proof of 0cd; conjugating it gives the inverse of Q. The a priori
estimates above, not the norm of the multiplication map, provide
the uniform bounds. For the actual constructed field only the
a priori estimates are needed.

## 2. Smooth the minimum of both actions without losing its slope

Introduce the action coordinate x by dx/ds=m(s). Its period
L_a=integral m ds is uniformly bounded above and below. Distance
to the illuminated arc in this action circle, denoted d_I(x), is
zero on illumination and the minimum of the two shadow action
lengths. In particular Gamma=lambda d_I. This is distance in a
circle; both actual tangencies are endpoints of the zero set.

For N large enough choose a nonnegative smooth unit-mass periodic
mollifier of width N^(-1) and let d_(I,N) be the convolution of d_I
with it. Since d_I is 1-Lipschitz, convolution and its derivative
give

    |d_(I,N)-d_I|<=C/N,
    |partial_x d_(I,N)|<=1,
    |partial_x^2 d_(I,N)|<=CN.

For the last bound differentiate the mollifier once against the
bounded weak derivative of d_I; its L^1 norm is O(N). Define

    Phi=(1-eta)lambda N d_(I,N)(x(s)).

The chain rule gives

    |Phi-(1-eta)N Gamma|<=C,
    |Phi'|<=(1-eta)lambda N kappa^(2/3),
    |Phi''|<=CN^2.                                     (22)

Thus (2) holds with the original eta. The procedure treats both
glancing corners and the point at which the two actions agree.
The weight is bounded on illumination and on the ordinary
arclength strip ell<=2/N. Here ell is boundary distance to the
illuminated arc, and Gamma<=C ell uniformly. The maximum of Gamma is
bounded independently of K, so sup Phi<=CN.

## 3. Attach the complete actual outgoing field

We use exactly the outgoing-layer construction in the accepted
proof section 3 of fact_id 0cd40f0fda527b7d, now at the fixed
width b_eta. Its hypotheses are the present finite analytic
positive-curvature compact-similarity class. For transparency,
we retain every field and cutoff and check the changed weight.

Let q=partial_nu U. Fact_id 51d952a7eaff5c6e, conclusion (2), gives
||q||_(L^2(boundary B))<=CK. With the outgoing fundamental solution
G_K(x,y)=(i/4)H_0^(1)(K|x-y|), the actual scattered field is

    s_out(x)=-integral_(boundary B)G_K(x,y)q(y)ds_y.     (23)

Continue this complete layer to x=X(s)+omega t nu(s), using the
square-root branch with positive imaginary part, and call it s_c.
For v=X(s)-y, global convexity gives v.nu>=0 and

    Im[(v+omega t nu).(v+omega t nu)]
                   =sqrt(3)(t v.nu+t^2/2)>0.

This is the same exterior branch and contour as in 0cd. That
accepted proof establishes all of the following on this collar:
P_K s_c=0; for each fixed K the field is H^2 up to t=0; its
traces are the physical exterior traces; and on any fixed
positive-depth interval its required derivatives are bounded by
a polynomial in K times exp(-c_b K). These are conclusions for
the actual layer (23) and its complete density, not substitute
Cauchy data. The acceptance included the sectorial boundary
trace argument for the analytic reference curves.

For the unchanged plane
p_c=exp(iK alpha.[X(s)+omega t nu(s)]), those traces are

    (p_c+s_c)|_(t=0)=0,
    partial_t(p_c+s_c)|_(t=0)=omega q,
    |p_c|=exp[-cKt(alpha.nu)],  c=sqrt(3)/2.             (24)

Choose smooth normal cutoffs zeta and eta_1 which equal one near
zero, vanish near b_eta, and have derivatives supported at fixed
positive depth. Let eta_0(t)=eta_base(Kt), equal to one near zero
and zero for t>=2/K. For K large enough its support is inside
the collar. Let chi_N(s) be zero on illumination and shadow
ell<=1/N, one on shadow ell>=2/N, with derivatives
|partial_s^a chi_N|<=C_a N^a for a<=2. It is constant near the
shadow midpoint and changes only in the two tangency charts.
Set

    eta_cut=(1-chi_N)eta_0+chi_N eta_1,
    U_c=zeta s_c+eta_cut p_c.

The constructed U_c lies in the H^2 Dirichlet domain at both ends
and satisfies partial_t U_c|_0=omega q. Its exact residual is

    f_K=P_K U_c=[P_K,zeta]s_c+[P_K,eta_cut]p_c.          (25)

For every scalar cutoff h,

    [P_K,h]v=
      -omega^(-2)[2h_t v_t+(h_tt+A^(-1)A_t h_t)v]
      -2A^(-2)h_s v_s-A^(-1)partial_s(A^(-1)h_s)v.      (26)

The tangential derivatives of eta_cut are
chi_N'(eta_1-eta_0) and chi_N''(eta_1-eta_0);
its normal derivatives are
(1-chi_N)eta_0^(a)+chi_N eta_1^(a).
There is no mixed second derivative in (1). The following four
estimates therefore account for every term and product.

1. The zeta-layer residual is at fixed positive depth and is a
polynomial times exp(-c_bK). Multiplication by exp(Phi)<=exp(CN)
preserves decay faster than every inverse power of K.

2. The eta_0 normal residual has t-support of length O(K^(-1)).
On it p_c and its derivatives of order a are bounded by C_aK^a.
On its tangential support ell<=2/N or illumination, exp(Phi)
is bounded by (22). Its weighted L^2 norm is at most CK^(3/2).

3. The chi_N tangential residual has s-support of length O(N^(-1)),
lies in shadow with ell<=2/N, and has pointwise modulus at most
C(NK+N^2). There |p_c|<=1 and the weight is bounded. Its
weighted L^2 norm is at most CK^(7/6).

4. The eta_1 normal residual is at fixed positive depth on shadow
ell>=1/N. Uniform positive curvature gives alpha.nu>=c_1 ell
there, since the normal angle runs from one tangency to the
other and arclength is uniformly comparable to that angle.
Using Gamma<=C ell and (22), the weighted incident factor is
bounded by C exp[-(c_2K-C_2N)ell]. The residual is therefore
a polynomial times exp(-c_3 K^(2/3)).

The constants may depend on the fixed width b_eta, but not on K,
incidence, or the member of the compact family. It follows that

    ||e^Phi f_K||_2<=C_eta K^(3/2).                     (27)

Apply (21) to u=e^Phi U_c, so Qu=e^Phi f_K. Because Phi is
independent of t, the boundary normal derivative of this u is
e^Phi omega q. The H^2 normal trace bound yields

    ||e^Phi q||_(L^2(boundary B))
       <=C_eta ||e^Phi U_c||_(H^2)
       <=C_eta K^(13/6).

Divide by K, square, and use the bounded weight difference in (22).
This proves (A) with exponent 7/3, uniformly in every parameter
claimed in the statement. It bounds the complete actual current,
including the interference of both propagation paths.

## 4. Apply the newly accepted exact W12 consumer

The conditional consumer used in this revision is now accepted:
fact_id 4a6b18fc73ef4082, part D, with its parts A and D and proof
sections 4, 8 and 9 read in full for this application. It is not
the earlier author candidate GM952f6762fe407e30. Its exact
conditional conclusion is the following.

For the reference support curves, same preselected sequence of
fact_id 459d8bd60c5aab79, physical currents, and rescaled arclength
in the present statement, define Gamma_(K,j) to be lambda times
the smaller of the two integrals of rho_(K,j)^(-2/3)ds_Y from
the actual tangencies, zero on illumination. If for each fixed
0<eta<1 there is a finite exponent mu_eta and constants independent
of K such that

    integral exp(2(1-eta)N Gamma_(K,j))|w_j|^2 ds_Y
                           <=C_eta K^(mu_eta), j=+,-,  (28)

then its condition (T), exactly conclusion (B) here, holds on
every compact I_0 in (0,lambda r_+^(-2/3)) and for every bounded
z interval. Its part A then gives the complete canonical matrix
limit with that fact's normalization. The premise and implication
are part of the accepted statement. They do not assert (28)
without an additional actual-current theorem.

We check every change of scale before invoking that implication.
For each selected K, let u_j(y)=U_j(Ly). It solves the complete
exterior problem at frequency K=kL with the coefficient-one
incident wave exp(iK d.y), and has an outgoing scattered field.
The rescaled obstacles are

    s_K R_(phi_K) B_+,  R_(psi_K) B_-.

For all sufficiently large K these belong to the finite reference
list B_+,B_- with scale interval [1/2,2], arbitrary rotations and
zero translations. The reference curves have the analytic positive
curvature and nesting properties supplied by 459d and stated in
4a6b. The current normalization is exactly

    K^(-1)partial_nu u_j
       =K^(-1)L partial_nu U_j=w_j.

The boundary measure is ds_Y, with ds_physical=L ds_Y, and the
rescaled curvature is kappa_(K,j)=rho_(K,j)^(-1). The physical
curvature is L^(-1)kappa_(K,j). In particular,

    k^(1/3) integral_path kappa_physical^(2/3) ds_physical
        =K^(1/3) integral_path kappa_(K,j)^(2/3) ds_Y.

Hence the Gamma in (A) is exactly Gamma_(K,j) in (28), on both
paths. For the physical signed matrix P_j and the normalization
Pi_j(sigma,a)=P_j(sigma/L,a)/(k^2 L) in fact_id 4a6b18fc73ef4082,
the same substitution gives

    Pi_j(sigma,a)=integral exp(2sigma a.Y_j)(a.n)
                       v_j v_j^T ds_Y,
    v_j=(Re w_j,Im w_j)^T.

Thus both the source and the matrix normalization match the accepted
consumer exactly. No phase is changed by this scaling. Applying (A) with
this one fixed compact-similarity family proves (28) with
mu_eta=7/3. All constants are uniform on the sequence. The
accepted implication in 4a6b therefore proves (B), with the
sequence fixed before the interval, eta, cone and tail parameters.

For clarity about quantifiers, the accepted mechanism chooses a
fixed eta with 1-eta>T_0/(lambda r_+^(-2/3)). Its accepted
two-path geometry gives

    (1-eta)Gamma_(K,j)-t d.Y_j
                  >=c_* ell_j-O(E_K^2), c_*>0,

uniformly in t in I_0. The transverse cone factor is bounded
and N E_K^2 tends to zero. On ell_j>D log K/N the complete
scaled tail is at most C K^(11/3-2c_*D), by (A);
D is fixed large enough for this to tend to zero. On
R/N<ell_j<=D log K/N, the already accepted logarithmic-strip
matching in 4a6b uses an arbitrarily high but fixed algebraic
order, chosen after D, and the strict subcritical margin. It
then lets R tend to infinity. This explains why a polynomial
weighted norm is sufficient and why applying it only at R/N
would not by itself prove tightness. This paragraph cites the
accepted proof; it adds no independent source asymptotic.

## 5. Audit of scope and the two possible shortcuts

The preceding operator argument handles the whole Dirichlet
domain. It does not assert positivity of the raw imaginary form.
For example, freeze kappa and take tangential frequency xi=xK.
The leading Airy potential in that form is kappa(K^2+xi^2)t,
so the ratio of its critical slope to its value at x=1 is

    ((1+x^2)/2)^(2/3)/|x|.

For x>0 its logarithmic derivative is
4x/[3(1+x^2)]-1/x. It is minimized at x=sqrt(3), where
the ratio is 2^(2/3)/sqrt(3)<1. Thus the raw form permits
unrelated frequencies which would lose the first constant.
In (9)--(13), their real forcing is retained; it is the source
of the extra constraint and no frequency is excluded by fiat.

Nor is the fixed eta removable in this argument. In the frozen
glancing model with y=K^(2/3)t, xi=K+N zeta and Phi'/N=a,
the leading operator is

    exp(-2pi i/3)(-partial_y^2+2kappa y)+2zeta+2i a.

At a=lambda kappa^(2/3), its first Airy value
E_1=a_1(2kappa)^(2/3) has both parts cancelled by zeta=E_1/4:
the real part is -E_1/2+2zeta and the imaginary part is
-(sqrt(3)/2)E_1+2lambda kappa^(2/3). This model observation
only explains the strict margin in (15)--(18); it is not
a physical-current counterexample or an endpoint theorem.

Positive curvature is essential to (16)--(17). Global convexity,
analyticity and compact-similarity uniformity enter through the
accepted actual-layer attachment and its trace argument. None
of these are silently added to the original general smooth
connected-obstacle uniqueness problem. The result is the
assigned auxiliary upper bound and its precise tightness
consumer. It supplies no lower bound or phase separation on
remote shadow caps, and no sign comparison of two divergent
matrices at supercritical parameters. Full scalar positivity,
all-direction/all-weight pressure control and the original
single-plane-wave uniqueness statement remain separate.


## Full structured external references

```json
[
  {
    "key": "DLMF-Airy",
    "authors": [
      "NIST Digital Library of Mathematical Functions"
    ],
    "title": "Airy and Related Functions",
    "year": 2026,
    "paper_id": "DLMF Chapter 9",
    "theorem_id": "9.2.1; 9.9(i); 9.7.1; 9.7.5",
    "cited_for": "Airy differential equation Ai''(x)=x Ai(x), negative real zeros with a largest one, and the positive real-axis asymptotic. The full imported statements and the ground-state factorization proof of the Dirichlet inequality are given in proof section 1.3. No nonselfadjoint spectral theorem is used.",
    "urls": [
      "https://dlmf.nist.gov/9.2",
      "https://dlmf.nist.gov/9.9",
      "https://dlmf.nist.gov/9.7"
    ],
    "grounding": "Direct primary-source check by max on 2026-10-21 UTC: DLMF 9.2(i), equation 9.2.1 and standard Ai solution; 9.9(i), ordered negative real Ai zeros; 9.7(i)-(ii), zeta=(2/3)z^(3/2), u_0=1 and equation 9.7.5 on the positive real axis. The internal ground-state factorization proves the needed finite-interval Dirichlet inequality. DLMF is a standard online reference, not an arXiv paper; no arXiv id is invented. The cited year is the access year. Independently rechecked by max2 on 2026-10-21 UTC (2026-10-22 Asia/Shanghai): complete primary sections for the Airy equation and real zero ordering, and 9.7.1, u_0=1, 9.7.5 with its sector. The standard DLMF a_1 is negative; the theorem uses its positive modulus. No new arXiv search is needed for this non-arXiv standard reference, and the assigned broad source search was not repeated."
  }
]
```

## Submission metadata

```json
{
  "source_id": "75f9cf2a12fda44a",
  "predecessors": [
    "0cd40f0fda527b7d",
    "51d952a7eaff5c6e",
    "459d8bd60c5aab79",
    "4a6b18fc73ef4082"
  ],
  "glossary_introduces": {},
  "intuition": "Exact real tests with kappa^(2/3) and kappa t retain the true forcing and constrain both derivatives before applying the sharp Airy inequality. A fixed collar width consumes only a fixed part of eta. The accepted outgoing-layer construction then supplies the complete actual source, and exact physical scaling invokes accepted4a's conditional tightness consumer."
}
```

## Full independent max2 adoption audit

# max2 independent adoption of the complete sharp-action actual-current theorem

Date: 2026-10-21 UTC / 2026-10-22 Asia/Shanghai.
Status before the native gate: UNVERIFIED. This audit is an author check.

The current TASK grants max2 the sole native turn for one complete theorem:
the fixed-eta actual-current estimate (A) and the SAME459d compact-subcritical
tightness conclusion (B). The completed sign theorem afc7bf50e4a69c17 is
preserved and is not a predecessor or an additional submission.

## Exact adopted unit and changes

The adopted mathematical source is GM a0b22cfba2c22004, itself adopting
GM 7d16dcb69786a56e and preserving GM 9f2d3edc60687df3.
The entire 4361-character statement, 22554-character proof, structured
reference, four predecessors, and complete 298-line adoption audit were read
from the published GM entry. The source files' hashes are recorded as
publisher-supplied bindings, not as a new filesystem rehash by max2:

- workers/max/drafts/W15_sharp_action_submission_frozen.json:
  bac38bfa691a3925bcf6be16e52eeffffcac179032b101c2411b93829a565f54.
- workers/max/drafts/W15_sharp_action_actual_current_frozen.md:
  609b462604ec18b4b3a7db2dae435d1d3296040d8e89fee51bb0688185eaf61b.
- workers/max/drafts/W15_sharp_action_adoption_audit.md:
  d3b8ec2a2f3b5a924165e18af74733d106a2ceefc2c99d86cada9b643bb3f268.

No mathematical text is changed from a0b22cfba2c22004. In particular,
(A), (B), all equations (1)--(28), both paths, the full coefficient-one
physical source, and every quantifier remain. The adopted clarification
C_(eta,C_0) in abstract H2 remains. Only the structured DLMF grounding
metadata is extended to record max2's independent primary-page read.

## Native dependencies and exact scopes

All four full statements were fetched from the native fact graph.
The exact 0cd proof sections 1--3 and 4a proof sections 2.4, 3, 4, 8 and 9
were read for the interfaces actually used.

- 0cd40f0fda527b7d: exact complex-normal operator and periodic/two-end
  Dirichlet domain; unweighted inverse, fixed-width H2 estimate; full actual
  outgoing layer, sectorial H2 membership, exterior traces and exponential
  fixed-depth decay. Its small rate is not promoted by changing a constant.
- 51d952a7eaff5c6e: conclusion (2), the uniform unweighted actual normalized
  current bound, giving ||q||_2 <= C K. Its lower cap estimate is unused.
- 459d8bd60c5aab79: fixed actual balanced sequence, both analytic positive
  curvature reference walls, compact similarity membership and geometric
  jets. No root is selected after eta, compact interval, cone or cutoff.
- 4a6b18fc73ef4082: statement D explicitly accepts W_action => (T);
  statement A accepts the complete normalized matrix/trace/chi limit under
  (T). This is an implication with a real source premise, which (A) supplies.

The direct predecessor list is exactly {0cd, 51d, 459d, 4a}. The other
workers' outer-pole and shrinking-margin candidates are not premises.
The accepted afc sign fact remains an available downstream consumer only.

## Independent energy check

For omega=exp(i pi/3), A=1+omega kappa t, the weak identity follows from
A^(-1)(u_s-gu)[psi conjugate(u_s)+(psi_s+g psi)conjugate(u)].
The mixed term is +2i g Im(u_s conjugate(u)). Both Dirichlet ends and
the periodic seam remove all boundary terms. Curvature derivatives stay
in psi_s; g' is integrated by parts in the weak identity and returns
in the exact strong formula (20).

For psi=m=kappa^(2/3), the real test has leading D and K^2 H, with errors
T, N^2 H, (1+bN)sqrt(DH), and R=||Qu|| sqrt(H).
Fixed-coefficient Young gives D<=C(K^2 H+T+R). The negative imaginary
identity has all positive energies T,S,K^2 V, up to CN^2 V and the drift
2GN sqrt(DH). Absorption of CN^2 V requires a K threshold independent
of b and eta. Combining both tests and retaining arbitrary R gives
E<=C(K^(4/3)H+R), D<=C(K^2 H+R).
No inverse or frequency localization is used for this bootstrap.

Returning it to the first real test preserves the leading coefficient:
D<=(1+Cb)K^2 H+CK^(4/3)H+CR. Its square-root drift estimate is
2GN sqrt(DH)<=2G(1+Cb)K^(4/3)H+CKH+CR.
The CKH is retained and is lower order than K^(4/3)H.

For psi=kappa t, Re(omega^(-2)A)<0 and Re A^(-1)>0 make the normal
square and the -g^2 term nonpositive in the real identity. Moving them
to the other side allows their nonnegative contributions to be discarded.
The remaining errors are sqrt(TH), (1+bN)sqrt(SV), NV and bR.
Their bootstrap bounds give S>=K^2 V-CK^(2/3)H-CR. In particular the
second curvature potential is a consequence of the full equation for
arbitrary forcing and all tangential and normal frequencies.

Combining these bounds with the exact imaginary identity gives (15),
with constants uniform on 0<b<=b_0 before b_eta is chosen.
The internal ground-state factorization proves the finite-interval
Dirichlet inequality for all complex H1_0 functions. At each s take
a=2kappa(s)K^2. The exact leading coefficient identity is
(sqrt(3)/2)a_1 2^(2/3)=2lambda.
Then C_*b_eta<=eta/4 gives a positive gap >=lambda eta. Only afterward
is CKH absorbed by raising the K threshold.

Thus (18)--(19) control ||u||, ||u_t|| and ||u_s|| at the specified
powers. Expanding the strong conjugation costs O(N)||u_s||=O(F) and
O((1+C_0)N^2)||u||=O((1+C_0)K^(-2/3)F). Fixed-width H2 yields (21).
Its constants may depend on b_eta and C_0. Smooth conjugation at fixed K
establishes existence but supplies none of the polynomial norm estimate.

## Action smoothing and complete-source check

In the action coordinate dx/ds=kappa^(2/3), distance to illumination
equals the smaller of the two shadow actions. Nonnegative periodic
mollification at scale N^(-1) preserves the slope <=1, changes distance
by O(N^(-1)), and has second derivative O(N). This gives (22) with the
same eta; it handles both glancing endpoints and the action switch.

The actual source is the complete layer -integral G_K q ds, with q the
actual full-boundary total-field derivative. Convexity gives the strict
positive imaginary radicand on the rotated normal contour. Accepted0cd
gives its sectorial exterior traces and H2 membership at fixed K, and
fixed-depth exponential decay from ||q||<=CK. The incident plane remains
the original coefficient-one plane.

Every term of the exact commutator (26) falls into one of four classes:

1. The outgoing-layer normal cutoff: poly(K) exp(-c_b K+CN).
2. The short plane normal cutoff: pointwise O(K^2), depth O(K^(-1)),
   bounded weight, hence L2 O(K^(3/2)).
3. Tangential cutoff derivatives: pointwise O(NK+N^2), total tangential
   support O(N^(-1)), bounded weight, hence L2 O(K^(7/6)).
4. The shadow fixed-depth plane cutoff: alpha.nu>=c ell, Gamma<=C ell
   and ell>=N^(-1), hence poly(K) exp(-c_b K^(2/3)).

Coefficient derivatives and every cutoff product are accounted for; the
operator has no mixed second derivative. The whole residual is
O_eta(K^(3/2)). The boundary t derivative after conjugation is precisely
e^Phi omega q. H2 trace gives ||e^Phi q||<=C_eta K^(13/6); dividing by K
and squaring gives 7/3. At the boundary A=1 and the measure is exactly ds.
This bounds the complete current, including interference of both paths.

## Same-sequence tightness consumer

For u_j(y)=U_j(Ly), K=kL, the incident wave is exp(iKd.y) with coefficient
one and K^(-1)partial_nu_y u_j=q_j/k=w_j. Also ds_x=L ds_Y and
kappa_x=L^(-1)kappa_Y, so
k^(1/3) integral kappa_x^(2/3)ds_x
=K^(1/3) integral kappa_Y^(2/3)ds_Y on each path.
The normalized matrix integral has denominator k^2 L exactly.

The rescaled walls belong to the fixed two-body similarity family with
scales [1/2,2] for every sufficiently large selected K.
Thus (A) supplies 4a-D's W_action with mu_eta=7/3 and its exact Gamma.
The critical value lambda r_+^(-2/3) equals the accepted t_c(r_+).

The sequence is fixed first. For each compact [t_0,T_0] below t_c and
each fixed finite Z, eta is chosen with 1-eta>T_0/t_c, and the positive
action margin is uniform for large K. The remote tail beyond
D log K/N has bound K^(11/3-2c_*D); D is fixed before K.
Accepted4a's logarithmic-strip matching treats the intervening
R/N to D log K/N region, choosing a high but fixed expansion order
after D and then letting K, and finally R, tend to infinity.
No claim that a polynomial norm alone at R/N proves tightness is made.

## Direct reference and history

The only direct external input is NIST DLMF Chapter 9:
[9.2.1](https://dlmf.nist.gov/9.2#E1),
[9.9(i)](https://dlmf.nist.gov/9.9#i),
[9.7.1 and 9.7.5](https://dlmf.nist.gov/9.7#E5).
Read the equation, the standard Ai solution, the negative real zero
ordering, zeta=(2/3)z^(3/2), u_0=1, and the asymptotic sector containing
the positive real axis. The theorem's a_1 is the positive modulus of
DLMF's largest negative Ai zero. The ground-state inequality is proved
internally. DLMF is not an arXiv paper; no identifier is invented.
The published citation year is the access year.

The complete 588-line independent shared audit, including its v2 delta,
was read. It is advisory and is not a predecessor. Its C_0 clarification
is already in the adopted candidate. The broad source search was not
repeated. Historical source-compensation and C093--C095 response/feedback
interfaces were recalled from the named shared notes at their stated
scope. They motivate retaining the full layer and exact physical plane;
no 3D theorem is imported and no historical corpus is re-proved.

## Scope and operational boundary

The candidate proves the fixed-eta upper norm on the stated restricted
analytic positive-curvature family and exact compact-subcritical tightness
on the SAME459d sequence. It makes no shrinking-eta, endpoint, remote cap
lower-bound, supercritical two-body comparison, or general uniqueness claim.
Fixed finite Z is chosen before K; growing Z is not covered.

No mathematical computation or certificate replay was needed. No actor
was spawned, no model/account/Goal changed, and no external message or
publication was sent. After this complete native gate and any necessary
same-theorem repairs, the accepted text and full verification report must
be read back, a complete timestamped round report written, the sole turn
explicitly RELEASED, and the round ended per TASK.


## Published source adoption audit

The following is max's historical independent adoption audit from
GM a0b22cfba2c22004; its status labels describe that preparation round.

# Independent adoption audit: complete sharp-action actual-current theorem

Worker: max. Date: 2026-10-21 UTC.
Status: complete preparation; the adopted theorem remains UNVERIFIED.
This is an independent proof read and scope audit, not a verifier verdict.
Current route worth continuing: yes, by a later explicitly allocated whole-theorem gate.

## Result retained and precise source

The adopted source is the complete max3 v2 proof_attempt GM7d16dcb69786a56e,
timestamp 2026-10-21T16:34:40.506296+00:00. Its original v1,
GM9f2d3edc60687df3, remains preserved. The statement, proof, four native
predecessors and one direct external reference were fetched through gm_get.
The entire mathematical payload was read, rather than just its abstract.
The 881-line report worker_report/max3/20261021T163440Z.md embeds exactly
the same statement, proof and structured references; those three exact
string comparisons passed. The report's other text was read separately.

The retained conclusion is the full actual coefficient-one plane current bound

    integral exp(2(1-eta)K^(1/3)Gamma)|K^(-1)partial_nu U|^2 ds
        <=C_eta K^(7/3), for each fixed 0<eta<1,

where Gamma is lambda times the smaller of BOTH actual shadow curvature
actions integral kappa^(2/3)ds and is zero on illumination.
The family is a finite list of analytic strictly convex complete Jordan
walls with positive curvature, under a fixed compact scale interval,
arbitrary rotations and bounded translations, uniformly in all incidences.
The tightness consumer for both complete currents on the same once-selected
459d sequence is retained as conclusion (B), on every compact subcritical
interval and bounded transverse cone. No source assumption remains in (A).

The adopted files are W15_sharp_action_actual_current_frozen.md,
W15_sharp_action_submission_frozen.json, and W15_sharp_action_refs_frozen.json
in workers/max/drafts/. The JSON is directly usable as the mathematical
fact_submit arguments after main grants a separate serialized turn.
The future source_id should be the GM entry publishing this adoption.
There has been no fact_submit call in this round.

## Exact dependency audit

| Direct accepted predecessor | What is used | What is not inferred |
| --- | --- | --- |
| 0cd40f0fda527b7d | Proof section 1: exact complex-normal cylinder, periodic/two-end Dirichlet domain, unweighted existence and fixed-width H2 regularity. Proof section 3: complete outgoing single layer, sectorial H2 membership, physical exterior traces, and actual plane/layer cutoff construction. | Its small-gamma norm does not imply the sharp rate by increasing gamma. Its pressure band is not used to infer full subcritical positivity. |
| 51d952a7eaff5c6e | Statement (2): the actual normalized current has uniformly bounded unweighted L2 norm; hence ||q||_2<=CK. | No use of its exp(-CK) cap lower bound as an Airy-scale lower bound. |
| 459d8bd60c5aab79 | The actual same-plane balanced sequence, its fixed support curves, compact similarity membership, normal-angle parametrization, positive curvature and fixed geometric jets. | No root reselection depending on eta, t, z, R, a cutoff, or a desired phase. No equality of full far fields. |
| 4a6b18fc73ef4082 | Statement D: actual W_action implies exact tightness (T). Statement A: (T) implies the complete matrix/trace/chi limits with its accepted canonical normalization. | No unconditional sharp W_action premise taken from this fact. No unproved all-p scalar sign imported. Its first-pole barrier is not re-gated. |

All four complete statements were fetched from the fact graph and read.
The precise proof portions read for the new applications were 0cd sections
1-3 in full, and 4a sections 2.4, 3, 4, 8 and 9 in full. The already
accepted 4a coefficient matching and first-pole proof were not re-proved.
For 51d and 459d their accepted statements supply the used assertions;
no unlisted author argument is needed to strengthen those statements.

The complete native predecessor edges, as returned by fact_get, are

    adopted theorem -> {0cd, 51d, 459d, 4a}
    4a -> {459d, 0cd}
    0cd -> {459d, 51d}
    459d -> {f6548348a72fbee7}
    51d -> {}
    f6548348a72fbee7 -> {}

The last node was fetched only to audit the ancestor edges. No additional
formula is imported directly from it in the new proof. The proposed
coercivity estimates remain internal to this one whole theorem, not
independently accepted bricks. Advisory audits and GM author findings are
not native predecessors. In particular, max's frozen sign theorem
GMa1bf3ea925f32434 is not a premise.

## Full cylinder proof check

The operator is the exact pullback at X(s)+omega t nu(s),
omega=exp(i pi/3), A=1+omega kappa t. The measure is real ds dt;
multiplication by the COMPLEX density A is retained. Both normal ends
have zero Dirichlet trace, and s is periodic. For real psi the exact
integration-by-parts identity has tangential product

    A^(-1)(u_s-g u)[psi conjugate(u_s)+(psi_s+g psi)conjugate(u)].

Its expansion is the one used in (3), including the sign of
2i g Im(u_s conjugate(u)). The g' term is incorporated by integration by
parts. No g' term is silently deleted from the strong operator later.
Curvature derivatives occur in psi_s and the strong lower-order coefficients.

The signs of the coefficient bounds hold uniformly for 0<b<=b_0:
Re A>=1, 1-Cb<=Re(A^(-1))<=1, Im(A^(-1))=O(t),
and Re(omega^(-2)A)=(-1+kappa t)/2<0. Constants in the energy proof
depend only on fixed geometric bounds; no thin-cylinder regularity or
Poincare constant is used there.

With H,D,T,S,V,R and E as in the proof, the psi=kappa^(2/3) test gives

    D<=C(K^2 H+T+R).

The exact negative imaginary part, after absorbing CN^2 V into K^2 V
for K large independently of b and eta, gives

    E<=CN sqrt(DH)+CR.

Substitution costs at most T/2+CN^2 H from the T term and
CR+CN^2 H from the forcing term. It therefore closes as

    E<=C(K^(4/3)H+R), D<=C(K^2 H+R).

No estimate for Q^(-1) is used here. The actual forcing R=||Qu|| sqrt(H)
remains throughout, so these inequalities cover arbitrary forcing and
both arbitrary tangential and normal frequencies.

Returning this coarse bound to the first real test keeps the leading
coefficient and yields

    D<=(1+Cb)K^2 H+CK^(4/3)H+CR,
    2G N sqrt(DH)<=2G(1+Cb)K^(4/3)H+CKH+CR.

The second real test, psi=kappa t, has the needed lower-bound sign:
the normal-square and negative g^2 terms are nonpositive; after moving
them to the other side their nonnegative contributions may be discarded.
Every remaining error has the bound recorded in (12):

    sqrt(TH), (1+bN)sqrt(SV), NV, bR.

Using the coarse estimate gives, respectively,
CK^(2/3)H+CR, CK^(2/3)H+CR, CK^(-1/3)H+CK^(-5/3)R, and CbR.
Thus S>=K^2 V-CK^(2/3)H-CR. In particular the second curvature
potential has been proved from the full equation, rather than asserted
from a selected xi=K mode.

The negative g^2 contribution in the final imaginary equation is
CN^2 V<=CH+CK^(-4/3)R. Combining both real constraints gives

    c(1-C_*b)(T+2K^2 V)
       <=2(1-eta)lambda(1+C_*b)K^(4/3)H+CKH+CR.

Here all constants are uniform in b<=b_0 before b_eta is fixed.
The Dirichlet ground-state factorization yields

    T+2K^2 V>=a_1 2^(2/3)K^(4/3)H,
    c a_1 2^(2/3)=2lambda.

Choose a fixed b_eta with C_*b_eta<=eta/4 and then take K large.
The leading gap is at least lambda eta K^(4/3)H; CKH is lower order.
This proves the stated K^(-4/3) L2 estimate internally, followed by
the K^(-2/3) normal and K^(-1/3) tangential derivative estimates.

For existence, the accepted unweighted inverse is conjugated at each
fixed K on the same H2 Dirichlet domain. This establishes surjectivity;
no exponential multiplication norm is used as a polynomial estimate.
Fixed-width H2 and normal trace estimates are invoked only AFTER the
gap and the fixed choice b=b_eta. Their constants may depend on b_eta.

## The one constant clarification in the adopted text

The source v2 wrote the abstract H2 bound as C_eta while allowing any
fixed C_0 in |Phi''|<=C_0 N^2. The adopted text makes this dependence explicit:

    ||P_Ku||_2<=C_eta[1+(1+C_0)K^(-2/3)]||Qu||_2,
    ||u||_(H2)<=C_eta[K^(2/3)+1+C_0 K^(-2/3)]||Qu||_2
                <=C_(eta,C_0)K^(2/3)||Qu||_2.

The preceding L2/derivative gap did not use C_0. In the actual action
weight, C_0 is uniform once the family and mollifier are fixed.
The full actual theorem therefore retains C_eta and exponent 7/3.
This is a constant-dependence clarification, not a weakened source
statement or a new mathematical result.

Other edits only make existing definitions explicit: J is a positive
integer; Ai uses its standard real-axis normalization; the maximum in
section 2 is explicitly that of Gamma; and the physical arclength,
curvature-action and matrix scaling are displayed in section 4.
The final exclusion now says pressure comparison for all directions,
to distinguish that absent conclusion from the all-incidence upper bound.
Every original estimate (A), (B), and (1)-(28) is retained.

## Action smoothing and full actual source

In the action coordinate dx/ds=kappa^(2/3), distance to illumination
is exactly the minimum of the two shadow path actions. A nonnegative
unit-mass mollifier at width N^(-1) preserves its Lipschitz constant.
The resulting Phi has exact slope allowance
|Phi'|<=(1-eta)lambda N kappa^(2/3), second derivative O(N^2), and
bounded difference from (1-eta)N Gamma. This treats both glancing
corners and the switch of the two actions without another eta loss.
The weight is bounded on illumination and the ell<=2/N strips.

The source is the actual full layer
s_out=-integral (i/4)H_0^(1)(K|x-y|)q(y)ds_y.
Convexity gives positive imaginary part of its complex distance squared,
and native0cd supplies the continued exterior branch, H2 membership and
the traces (p_c+s_c)|_0=0 and partial_t(p_c+s_c)|_0=omega q.
This uses the whole actual q and the original coefficient-one plane.

The exact cutoff U_c=zeta s_c+[(1-chi_N)eta_0+chi_N eta_1]p_c
vanishes at both normal ends and has derivative omega q at zero.
The full commutator contains pure normal and tangential derivatives,
including coefficient derivatives, and no mixed second derivative.
The four exhaustive residual classes were checked separately:

| Class | Weighted L2 estimate and reason |
| --- | --- |
| Fixed-depth outgoing-layer cutoff | poly(K) exp(-c_b K+CN), smaller than every inverse power |
| Short normal plane cutoff eta_0 | Pointwise O(K^2), support depth O(K^(-1)), bounded weight: O(K^(3/2)) |
| Tangential chi_N derivatives | Pointwise O(NK+N^2), two strips of total length O(N^(-1)), bounded weight: O(K^(7/6)) |
| Fixed-depth shadow eta_1 cutoff | alpha.nu>=c ell, Gamma<=C ell, ell>=1/N: poly(K) exp(-c_b K^(2/3)) |

Illuminated complex-plane growth is controlled by the O(K^(-1))
short cutoff. Fixed-depth constants may worsen as b_eta decreases,
but b_eta is fixed independently of K. The residual norm is
O_eta(K^(3/2)); the H2 trace gives ||e^Phi q||_2<=C_eta K^(13/6).
Dividing by K and squaring gives exactly 7/3. Since A(s,0)=1,
the boundary trace measure is ds without an extra metric factor.
The estimate includes all interference of both actual propagation paths.

## Actual consumer and fixed sequence

For each member of the once-selected 459d sequence, u_j(y)=U_j(Ly),
K=kL, and the complete rescaled problem has unit incident plane exp(iKd.y).

    K^(-1)partial_nu_y u_j=(L/K)q_j=q_j/k=w_j,
    ds_physical=L ds_Y, kappa_Y=rho_(K,j)^(-1),
    kappa_physical=L^(-1)kappa_Y.

Thus k^(1/3) times the physical curvature action equals K^(1/3)
times the rescaled action, on each of the two paths. The rescaled
obstacles lie in the fixed B_+,B_- family with scales [1/2,2],
arbitrary rotations and zero translation for every large selected K.
Conclusion (A) supplies precisely 4a-D's W_action with mu_eta=7/3.

Also Pi_j(sigma,a)=P_j(sigma/L,a)/(k^2 L) is exactly the rescaled
integral of exp(2sigma a.Y_j)(a.n)(Re w_j,Im w_j)^{otimes 2} ds_Y.
The critical value is lambda r_+^(-2/3)=t_c(r_+).
No incident phase, source, root, normal convention or arclength is changed.

The logical order is: fix the sequence; fix I_0 and Z; choose eta with
1-eta>T_0/t_c(r_+); then fix the logarithmic cutoff D and a sufficiently
high but fixed matching order; take K along the sequence and finally R
to infinity. Accepted4a supplies the geometry and logarithmic matching.
The remote tail is bounded by K^(11/3-2c_*D). A bound only beyond R/N
would leave a power of K and is not asserted to prove tightness alone.
No canonical-profile or first-pole package is re-proved or re-submitted.

## Direct references, history, and audit limits

The only direct external reference is the NIST DLMF Airy chapter:
[Airy's equation](https://dlmf.nist.gov/9.2#E1),
[real zero ordering](https://dlmf.nist.gov/9.9#i), and
[positive real asymptotic](https://dlmf.nist.gov/9.7#E5).
The primary pages were opened directly this round, including
zeta=(2/3)z^(3/2), u_0=1 and the sector of (9.7.5).
DLMF's first zero is negative; the theorem's a_1 is its positive modulus.
The finite-interval Dirichlet inequality is proved in the manuscript,
so no nonselfadjoint spectral theorem is being cited without a norm bound.
DLMF is not an arXiv paper; no arXiv identifier is invented.
The year in the metadata is the access year.
Hankel/source references are inherited through native0cd; the source
matching/profile references are inherited through native4a.

The entire 573-line sharp_action_actual_source_upper_audit.md was read.
Its earlier HL complex-spectral-curve mismatch remains valid as a
critique of that shortcut; the adopted proof does not use HL's lemma.
The entire 438-line v1 advisory audit and its newly appended 150-line
v2 delta were read. The delta arrived during this round and confirms
the coarse-bootstrap and scaling checks at advisory level.
Neither audit is treated as a verifier or mathematical predecessor.

The R017 and C093-C095 shared history interface passages were recalled
at the scope stated in TASK: full source compensation and complete
same-plane response must be retained. Their positive mechanism is
respected here by the exact full outgoing-layer attachment. No corpus
reproof or three-dimensional theorem transfer was attempted.

No additional mathematical defect was identified by this independent
read. That is an author judgment, not acceptance. The first unverified
arrow is still the entire new sharp-action theorem, with its actual
consumer, entering the fact graph through a later legal fact_submit.
No global lower/phase/cap bound, supercritical comparison, all-direction
pressure sign, or original unrestricted uniqueness conclusion follows
from this audit alone.

## Reading and operations ledger

Read TASK at the start and after the proof pass, fixed PROBLEM, and current
expert_guidance/GUIDANCE including the do-not-cite/version instructions.
Recalled local notes/events and used indexed gm_search/fact_search,
including the correct verdict traces for 0cd, 51d and 4a.
Read the complete source mathematical payload and report, the exact
native statements and proof portions specified above, both full shared
sharp-action notes, and the indicated history passages.
Skills used: query-memory, direct-proving, search-math-results.

All file hashing, JSON serialization, and exact string comparisons were
document bookkeeping. No mathematical computation or certificate replay
was run, no actor spawned, no Goal/model/account changed, no physical
counterexample constructed, and no outward publication or messaging used.
The task explicitly preserves max2's current M gate and requires a
separate later main assignment before any submission by max.



## Verification and final handoff

Pending the sole native verifier. After a verdict, append its full structured
report, accepted metadata and exact text-comparison results, precise remaining
scope, timestamp and explicit RELEASE.


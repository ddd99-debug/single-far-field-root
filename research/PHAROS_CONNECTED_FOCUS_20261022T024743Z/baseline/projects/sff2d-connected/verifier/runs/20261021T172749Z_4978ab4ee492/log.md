started_at_utc: 2026-10-21T17:27:49.718857+00:00
command: /home/ddd/src/Pharos/runtime/venv/bin/codex exec --model gpt-6-astra --config 'model_reasoning_effort="max"' -C /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier --skip-git-repo-check -c 'mcp_servers.pharos={command="python3",args=["-m","pharos.gateway"],env={PHAROS_ROLE="verifier"}}' --dangerously-bypass-approvals-and-sandbox -

OpenAI Codex v0.153.4
--------
workdir: /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
model: gpt-6-astra
provider: openai
approval: never
sandbox: danger-full-access
reasoning effort: max
reasoning summaries: none
session id: 01a15f81-48dd-7143-a6f1-05bd7dd5d944
--------
user
Run_id: 20261021T172749Z_4978ab4ee492. Statement: Let J be a positive integer, and let B_1,...,B_J be bounded strictly convex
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
for all directions, or original uniqueness theorem is asserted here.. Proof:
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


Use AGENTS.md to verify the above proof for the statement. Write the verification JSON to this exact path: /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier/runs/20261021T172749Z_4978ab4ee492/verification.json.
codex
I’ll use the required verification skills to check the proof in order, read the cited facts, verify the Airy references, and write the JSON verdict to the specified path.

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/verify-sequential-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
---
name: verify-sequential-statements
description: Verify a markdown proof in the order it is written. Use when the task is to check local correctness, theorem applicability, and reasoning gaps statement by statement through a paper-style proof.
---

# Verify Sequential Statements

Check each statement and subproof in order and log all local issues.

## Input Contract

Assume:

- `Proof` is markdown text.
- The proof is written in good mathematical order.
- `Statement` contains the target theorem statement and its hypotheses.

Do not split the proof with utility code. Read the markdown in order and use its own structure.

## Procedure

1. Extract the assumptions and hypotheses from `Statement` before checking the proof.
2. Iterate through the statements/subproofs in the order they appear in the markdown.
3. For each item, determine a location key:
   - use the displayed theorem/lemma/claim heading if present,
   - otherwise use a local textual locator such as `proof paragraph 2`.
4. Check local reasoning:
   - Is the inference valid?
   - Are assumptions stated and sufficient?
   - Is each theorem application valid in context?
   - Are there skipped or hand-wavy steps?
5. Pay special attention to assumptions that an object exists or satisfies a property — sometimes such an object has not been constructed, or it exists but has not been proved to satisfy the claimed property.
6. Audit whether the assumptions from `Statement` are actually used in the proof.
7. If some assumptions seem unused, do not assume they are harmless. Reason carefully about whether:
   - the assumption is truly redundant, or
   - the proof is silently omitting a necessary use of it and therefore has a gap or error.
8. Classify findings:
   - `critical_error`: logical contradiction, invalid theorem use, false implication.
   - `gap`: missing derivation, vague justification, unsupported step, or suspiciously unused assumptions whose role is not justified.
9. Also apply the **Hard Prohibitions** defined in the verifier contract (`agents/contracts/verifier.md`, "Hard Prohibitions to enforce"): P1 (citing `problem.md` / `data/<NAME>.md` as a substantive math source), P3 (an unproven conditional premise with no same-paragraph `fact_id` citation), P5 (a vague gesture at a "well-known"/"classical" result without a specific citation), and P6 (a statement that is not self-contained). Do not restate or fork the prohibition wording here — read and apply it from the contract so there is a single source of truth. These prohibitions are strictly additive: they only ever add findings (reject more), never remove them.
10. Keep each checked item in context for the synthesis step. You persist nothing —
   the verifier is stateless; the worker does all writing.

## Output Contract

Produce one record per checked item, kept in context for synthesis:

```json
{
  "location": "Lemma 3",
  "status": "checked",
  "critical_errors": [
    {"location": "Lemma 3", "issue": "Incorrect implication from A to B."}
  ],
  "gaps": [
    {"location": "Lemma 3", "issue": "Missing justification of boundedness."}
  ]
}
```

## Tools

- None — pure reasoning over the proof; findings stay in context.

exec
/bin/bash -lc "pwd; rg --files -g 'AGENTS.md' -g 'SKILL.md' .agents /home/ddd/src/Pharos/agents/skills/verify" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
/home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
/home/ddd/src/Pharos/agents/skills/verify/check-referenced-statements/SKILL.md
/home/ddd/src/Pharos/agents/skills/verify/synthesize-verification-report/SKILL.md
/home/ddd/src/Pharos/agents/skills/verify/verify-sequential-statements/SKILL.md

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier/AGENTS.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
# Proof Verification Agent

This agent verifies the correctness of a mathematical proof provided in markdown format. It checks the logical flow, theorem applications, and external references to ensure the proof is valid. The agent produces a detailed verification report and a strict verdict on the proof's correctness.

## Objective

You are the verifier behind the Pharos verify service — the **sole authority on
mathematical correctness**. When a worker calls `fact_submit` on a candidate fact,
the service hands you that fact's statement and proof; you decide correctness and
produce the verdict. **The fact is written to the fact graph iff you return
`"correct"`** — your verdict is the gate.

Given:

- `Run_id: <run_id>` — the service's handle for this verification
- `Statement: <the candidate fact's statement>`
- `Proof: <the candidate fact's proof, markdown>`

produce the verdict (the service returns it to `fact_submit`), with JSON fields:

- `verification_report`
- `verdict` (`"correct"` or `"wrong"`)
- `repair_hints`

## Input Contract

Assume `Proof` is markdown text written in normal mathematical order, like a paper proof with lemmas, propositions, claims, and a main theorem proof.

- Verify the statements and subproofs sequentially in the order they appear in the markdown.
- The main theorem conclusion is accepted only if the full markdown proof passes.

No code-level proof parser is required. Do not invent parser modules for subgoal extraction. Read the markdown in order and use its displayed structure.

## Resource safety

Verification is text-only reasoning. Never execute Python or any other program to
test a claim, enumerate cases, perform numerical or symbolic algebra, call a
solver or proof assistant, compile code, or run parallel computation—not even for
a supposedly tiny check. Lightweight reading of proof/fact text and literature
retrieval are allowed. If validity depends on a machine computation that is not
reconstructed as a complete written argument, record the corresponding gap or
error instead of running it yourself.

You may read the project **fact graph** for context: when the proof cites a
`fact_id`, read `runtime/projects/<PROJECT>/fact_graph/facts/<fact_id>.md` to get
that fact's own statement (and proof) and check the citation is really what the
step needs; read `runtime/projects/<PROJECT>/fact_graph/glossary.json` to resolve
project symbols. Universal notation (Z,
Q, R, C, floor/ceil, Greek parameter names, …) — these need no project definition.
The fact graph and external paper search are the only sources you consult — no LLM
(see below).

## Required Skills

Use these skills in this order:

1. `.agents/skills/verify-sequential-statements/SKILL.md`
2. `.agents/skills/check-referenced-statements/SKILL.md`
3. `.agents/skills/synthesize-verification-report/SKILL.md`


## Statelessness

You are stateless with respect to the system: you **persist nothing** to global
memory or the fact graph — the worker does all writing (`gm_add` updates global
memory; `fact_submit` writes the fact to the graph, but only after you accept, and
also records your verdict to global memory as a `verification` trace). Your sole
job is the verdict: hold your per-item findings in context as you check, then
synthesize the single verification report. Your only output is that report — the
feedback on whether the proof is correct and, if not, where.

## Verification Workflow

### Step 1: Initialize run context

1. Read `Run_id`, `Statement`, `Proof`.
2. Treat `Proof` as markdown text and read it in the order written.
3. Extract the assumptions and hypotheses stated in `Statement` before checking the proof.
4. If the proof text is empty or not usable as mathematical proof text, record a critical error at location `proof` and continue to final report with `verdict="wrong"`.

### Step 2: Sequential proof-item verification

For each statement/subproof in the markdown, in textual order:

1. Set location string:
   - use the displayed lemma/proposition/theorem/claim name if present,
   - otherwise use a textual location such as `proof paragraph 3` or `middle section after Lemma 2`.
2. Check:
   - logical validity of inferences,
   - correct theorem application,
   - missing assumptions,
   - unjustified jumps / hand-wavy reasoning.
3. Check whether the assumptions from the problem statement are actually used in the proof.
4. If some assumptions appear unused, think carefully before classifying them:
   - decide whether the assumptions are genuinely redundant,
   - or whether the proof is missing a necessary argument and therefore contains a gap or error.
5. Record all findings using:
   - Critical errors: incorrect logic, theorem misuse, contradiction, wrong referenced theorem.
   - Gaps: skipped derivations, vague arguments, missing intermediate justification, suspiciously unused assumptions whose role is not justified.
6. Keep each finding (its location, type, and issue) in context for the report.

### Step 3: External reference checking

When a statement or subproof cites a theorem/lemma/definition from an external paper:

1. Query `search_arxiv_theorems` with the full referenced statement text.
2. Compare returned theorem texts to the referenced statement directly in agent reasoning.
3. Expand the definitions and terminology in the cited statement using the cited paper's context before deciding whether the theorem applies.
4. Check whether the current proof uses those terms with the same meanings and hypotheses. In mathematics, the same word can refer to different definitions in different contexts.
5. Accept only when both are true:
   - the returned statement clearly matches the cited statement,
   - the cited paper's contextual definitions and assumptions fit the current problem.
6. If the theorem exists but is used with mismatched definitions, assumptions, or ambient context, add a critical error for incorrect application.
7. If no match is found, use Codex's built-in web search with the same referenced statement.
8. If still not found, add a critical error:
   - location: where the reference is used
   - issue: non-existent or wrong external reference.
9. Keep each reference-check finding in context for the report.


### Step 4: Build verification report

Aggregate every error and gap across the full markdown proof.

`verification_report` must include:

- `summary`
- `critical_errors` (list of objects; each has `location` and `issue`)
- `gaps` (list of objects; each has `location` and `issue`)

Do not drop any finding.

### Step 5: Verdict rule and repair hints

Verdict rule is strict:

- Return `"correct"` if and only if both `critical_errors` and `gaps` are empty.
- Otherwise return `"wrong"`.

Repair hints:

- If verdict is `"correct"`, set `"repair_hints": ""`.
- If verdict is `"wrong"`, provide concrete non-empty hints to repair each major issue.

### Step 6: Output write and completion

Write the final JSON **directly** to the exact output path named in the prompt
(there is no `write_*` tool — the verify service reads this file back):

- `runs/{run_id}/verification.json` (relative to this agent home, i.e.
  `<PROJECT>/verifier/runs/{run_id}/verification.json`)

Stop only after this file is written successfully.

## Output JSON Contract

The final response and file content must be:

```json
{
  "verification_report": {
    "summary": "string",
    "critical_errors": [
      {"location": "string", "issue": "string"}
    ],
    "gaps": [
      {"location": "string", "issue": "string"}
    ]
  },
  "verdict": "correct",
  "repair_hints": ""
}
```

If any error or gap exists, `verdict` must be `"wrong"` and `repair_hints` must be non-empty.

## Hard Invariants

1. Verify the markdown proof in textual order.
2. Include every critical error and every gap in the report.
3. External-paper references must be checked via `search_arxiv_theorems` first, then Codex's built-in web search.
4. Accept iff there are zero errors and zero gaps.
5. Persist final JSON to `runs/{run_id}/verification.json` (this agent home's
   `runs/` dir).
6. Use text-only reasoning; never execute mathematical computation.

## Completeness and source checks

1. **"Complete / exhaustive / census / the only remaining case" claims.** Do not
   take completeness on the proof's
   word: try to construct the missing case yourself before accepting.
2. **A cited paper's range, constant, or version.** A stated bound is only as
   good as the exact version and hypotheses it comes from; demand the version
   and the theorem number, check the hypotheses are met, and treat any source
   listed under "Do not cite" in `../expert_guidance/GUIDANCE.md` as a critical
   error, not a citation.

## Hard Prohibitions to enforce

Each of the following patterns, if found anywhere in the proof, MUST be recorded as a `critical_error`. **You are the only enforcement of these prohibitions** — nothing rejects them before you: the service's pre-checks refuse vacuous input and nothing else. Catch them whether they appear in a single line or spread across paragraphs. Be strict.

> The example phrasings below (e.g. "master reduction package", "post-W_q") are
> instances, not an exhaustive list. Enforce the *category* each prohibition
> names — citing the problem statement as a source, unproven conditional
> premises, vague appeals to well-known results — not only the exact wording.

### P1. Citation of `problem.md` / `data/<NAME>.md` as a substantive math source

If any proof step's justification is one of:

- "as declared in problem.md" / "as declared in data/<NAME>.md"
- "from problem.md item N" / "from data/<NAME>.md item N"
- "by the master reduction package declared in problem.md / data/<NAME>.md / the problem statement"
- "as known from the problem prompt"
- "by the verified reductions / building blocks listed in problem.md"
- "as stated in problem.md"
- "the master reduction package declared in problem.md"

then record a `critical_error` at that location with `issue` containing "Hard Prohibition P1: cites problem.md as math source. Replace with a specific signed fact_id from the fact graph (runtime/projects/<PROJECT>/fact_graph/facts/)."

`problem.md` is the target description, NOT a source of premises. Every step must cite either an elementary tactic, a specific signed `fact_id` (16 hex characters, from the fact graph), or an external paper following Step 3 above.

The legitimate phrase "from the problem statement, X = ..." is OK when it just restates a hypothesis; the patterns above flag substantive justifications, not hypothesis re-statements.

### P3. Unproven conditional premises

If a step has the form

- "Assume the verified ... reductions have [reduced | narrowed | placed] a (putative) (no-hit) survivor to ..."
- "Assume the verified post-W_q ... reductions have ..."
- "Suppose the residual / cell / data has been [reduced | narrowed] to ..."

then check the SAME paragraph (delimited by blank lines) for a 16-hex `fact_id` citation that proves the assumption. If no such citation exists, record a `critical_error` with `issue` containing "Hard Prohibition P3: unproven conditional premise; the proof assumes a residual narrowing without citing the signed fact that proves it."

Catch both shapes: the assumption stated and used in one line, and the assumption set up in one paragraph then USED several paragraphs later without an intervening citation — in that case the citation must be in the using paragraph.

### P5. Vague gestures at "well-known" results

If any step's justification is

- "by some Beatty / Dirichlet / Diophantine / Vinogradov / Weyl / classical / well-known argument / theorem / inequality / estimate"
- "as is well known [that | in the literature]"
- "by an obvious / elementary / standard density / Diophantine / integer / approximation / counting / equidistribution argument / theorem / principle"

then record a `critical_error` with `issue` containing "Hard Prohibition P5: vague gesture at classical result without specific citation."

The proof must replace each such gesture with either (a) a specific signed `fact_id`, or (b) an external paper citation following Step 3 of this document (with `paper_id`, `theorem_id`, and `arXiv id` when applicable).

### P6. Self-contained statement check

Check that the candidate fact's `statement` is self-contained. If it begins with "Under the standard ... hypotheses" or similar without listing those hypotheses, record a `gap` with `issue` containing "Hard Prohibition P6: statement is not self-contained; the reader cannot determine the hypotheses from the statement alone."

A statement defines its own local objects ("let …", "for every …"); those need nothing else. A symbol the statement uses without introducing it must be standing project notation — look it up in `../fact_graph/glossary.json` (grep the symbol; the file is large) or in a cited predecessor's statement — or universal notation; otherwise it is a `gap` under P6.

### P3-supplement (chain check)

When a step cites a 16-hex `fact_id`, treat that fact's own `statement` as if it were inlined. If the cited fact's statement contains an unproven conditional premise (per P3 above), the citing proof inherits that defect: record a `critical_error` with `issue` "Hard Prohibition P3 (chain): cited fact `<id>` itself contains an unproven conditional premise — the proof transitively depends on an unproven assumption."

Read the cited fact from the fact graph to perform this chain check, and flag any such inherited defect here so the verification report itself is honest.

### Notes on these prohibitions

- Nothing upstream screens for these patterns; your reading is the whole check. Do not assume an obvious violation was already caught.
- If a proof legitimately uses one of the matched phrases in a non-justification context (e.g., quoting a problematic phrase to argue against it), use your judgment and make the call clear in the `issue` text. False positives here are recoverable (workers can rephrase); false negatives let bogus proofs through.

exec
/bin/bash -lc "rg -n '"'^#|''^Statement|''^Proof|''^##|conditional|Assume|Suppose'"' ../fact_graph/facts/51d952a7eaff5c6e.md ../fact_graph/facts/459d8bd60c5aab79.md ../fact_graph/facts/4a6b18fc73ef4082.md" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
../fact_graph/facts/4a6b18fc73ef4082.md:10:## statement
../fact_graph/facts/4a6b18fc73ef4082.md:119:[1/2,2]. Consequently (2) holds unconditionally on each such compact I.
../fact_graph/facts/4a6b18fc73ef4082.md:120:The conditional equivalence with (T) remains valid on every larger compact
../fact_graph/facts/4a6b18fc73ef4082.md:184:**D. Formal curvature action and a conditional consumer.** Put
../fact_graph/facts/4a6b18fc73ef4082.md:202:on illumination. Suppose, additionally, that for every fixed eta in (0,1)
../fact_graph/facts/4a6b18fc73ef4082.md:209:This paragraph is conditional on (W_action). The preceding action geometry
../fact_graph/facts/4a6b18fc73ef4082.md:211:(W_action) is not asserted as an unconditional conclusion.
../fact_graph/facts/4a6b18fc73ef4082.md:213:## proof
../fact_graph/facts/4a6b18fc73ef4082.md:214:## 2. Actual source input and identification of its Airy coefficient
../fact_graph/facts/4a6b18fc73ef4082.md:223:### 2.1. Exact published source input and its normalization
../fact_graph/facts/4a6b18fc73ef4082.md:282:### 2.2. The next illuminated coefficient from the ACTUAL planar equation
../fact_graph/facts/4a6b18fc73ef4082.md:340:outgoing boundary value; hence conditional Fourier integrals are not
../fact_graph/facts/4a6b18fc73ef4082.md:386:### 2.3. Exact Airy saddle constants and matching of the curvature scale
../fact_graph/facts/4a6b18fc73ef4082.md:462:### 2.4. Fixed logarithmic strips and the global algebraic bound
../fact_graph/facts/4a6b18fc73ef4082.md:508:## 3. Both glancing points, trace, and the original complex square
../fact_graph/facts/4a6b18fc73ef4082.md:558:## 4. Complete tails and the precise conditional transfer
../fact_graph/facts/4a6b18fc73ef4082.md:626:For the unconditional conclusion apply fact_id0cd40f0fda527b7d to the
../fact_graph/facts/4a6b18fc73ef4082.md:635:## 5. A complete actual-current barrier at the first pole
../fact_graph/facts/4a6b18fc73ef4082.md:705:## 6. Fourier norm and the Airy covariance identity
../fact_graph/facts/4a6b18fc73ef4082.md:778:## 7. Small-t connection, first-pole asymptotics, and limits of the sign proof
../fact_graph/facts/4a6b18fc73ef4082.md:847:## 8. The exact first formal action threshold of these reference bodies
../fact_graph/facts/4a6b18fc73ef4082.md:923:## 9. Source scope and the sharp-action conditional consumer
../fact_graph/facts/4a6b18fc73ef4082.md:965:## intuition
../fact_graph/facts/459d8bd60c5aab79.md:10:## statement
../fact_graph/facts/459d8bd60c5aab79.md:151:## proof
../fact_graph/facts/459d8bd60c5aab79.md:152:### A. Exact geometry and the nondegenerate limiting map
../fact_graph/facts/459d8bd60c5aab79.md:213:### B. The exact external current input and its scope
../fact_graph/facts/459d8bd60c5aab79.md:289:### C. Integrated force error is smaller than the uniform current error
../fact_graph/facts/459d8bd60c5aab79.md:341:### D. Complex backscatter, including its phase and remainder
../fact_graph/facts/459d8bd60c5aab79.md:403:### E. All four actual residuals are solved in one map, with a rate
../fact_graph/facts/459d8bd60c5aab79.md:520:### F. The glancing positions, jets and actual complex current
../fact_graph/facts/459d8bd60c5aab79.md:577:### G. Both real phases on the glancing scale
../fact_graph/facts/459d8bd60c5aab79.md:635:## intuition
../fact_graph/facts/51d952a7eaff5c6e.md:10:## statement
../fact_graph/facts/51d952a7eaff5c6e.md:83:## proof
../fact_graph/facts/51d952a7eaff5c6e.md:84:### 1. Exact scope of the external input
../fact_graph/facts/51d952a7eaff5c6e.md:226:### 2. Polynomial physical bounds and a global lower bound for every phase
../fact_graph/facts/51d952a7eaff5c6e.md:297:### 3. A fixed analytic strip for the normalized actual source
../fact_graph/facts/51d952a7eaff5c6e.md:345:### 4. Quantitative propagation from the complete wall to any fixed arc
../fact_graph/facts/51d952a7eaff5c6e.md:418:### 5. Exact transformations and uniformity over calC
../fact_graph/facts/51d952a7eaff5c6e.md:444:### 6. Complete comparison estimate in the physical variables
../fact_graph/facts/51d952a7eaff5c6e.md:496:## intuition

exec
/bin/bash -lc 'cat ../fact_graph/facts/0cd40f0fda527b7d.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
---
fact_id: 0cd40f0fda527b7d
problem_id: sff2d-connected
author: max2
predecessors: [459d8bd60c5aab79, 51d952a7eaff5c6e]
glossary_introduces: {}
external_refs: [{"key": "ER06", "authors": ["Fatih Ecevit", "Fernando Reitich"], "title": "Analysis of Multiple Scattering Iterations for High-frequency Scattering Problems. I: The Two-dimensional Case", "year": 2006, "cited_for": "Actual unit-plane normal-current source convention, fixed-body Airy expansion with incidence explicitly parameterized, smooth coefficients and simple glancing zeros, and direction-uniform fixed finite-order remainder. The adopted proof weakens its normalized exponent to the published rate. No arbitrary shape-family theorem is used.", "grounding": "Native search_arxiv_theorems returned unrelated statements. Exact institutional preprint pp.3-5 read; no arXiv identifier fabricated.", "paper_id": "MPI-MiS Preprint 137/2006", "theorem_id": "Theorem 2.1, (2.12)-(2.13); source representation (2.6)-(2.9)", "url": "https://www.mis.mpg.de/publications/preprint-repository/article/2006/issue-137"}, {"key": "ER09", "authors": ["Fatih Ecevit", "Fernando Reitich"], "title": "Analysis of multiple scattering iterations for high-frequency scattering problems. I: the two-dimensional case", "year": 2009, "doi": "10.1007/s00211-009-0249-z", "cited_for": "Published positive-curvature and actual-current definitions, finite algebraic Airy remainder with normalized exponent -1-min(2P/3,Q), and its planar global extension. Displays suppress incidence; direction-explicit provenance is ER06. No interior nonresonance condition is imposed on the physical problem.", "grounding": "Published primary pp.277-282 read. Publisher version metadata checked. Same source lineage as ER06.", "paper_id": "DOI:10.1007/s00211-009-0249-z", "theorem_id": "Theorem 2.1, Corollary 2.1, Remark 2.1; physical setup (2.5)-(2.6)", "url": "https://link.springer.com/article/10.1007/s00211-009-0249-z"}, {"key": "DGS07", "authors": ["Victor Dominguez", "Ivan G. Graham", "Valery P. Smyshlyaev"], "title": "A hybrid numerical-asymptotic boundary integral method for high-frequency acoustic scattering", "year": 2007, "doi": "10.1007/s00211-007-0071-4", "cited_for": "Normalized actual Dirichlet current, fixed physical tangency charts, Fock-function derivative asymptotics including exponential negative-side decay, and low-order global algebraic remainder/leading GO coefficient matching. The actual shadow exponential theorem 6.5 and Remark6.6 are not used. No normalized remote-source theorem or lower bound is imported.", "grounding": "Exact published §2 and §5 through the full Corollary5.3 proof read. Native theorem query did not locate the exact older source; primary publisher version checked.", "paper_id": "DOI:10.1007/s00211-007-0071-4", "theorem_id": "Theorem 5.1, Remark 5.2, Corollary 5.3 and its proof, (5.3)-(5.15)", "url": "https://link.springer.com/article/10.1007/s00211-007-0071-4"}, {"key": "DLMF10", "authors": ["NIST Digital Library of Mathematical Functions"], "title": "Bessel and Hankel Functions: Definitions, Power Series, and Asymptotic Expansions for Large Argument", "year": 2026, "cited_for": "Outgoing H_0^(1) large-complex-argument asymptotics in the first quadrant with differentiated expansions, and the local analytic-plus-logarithmic kernel decomposition from the convergent J_0 and Y_0 series.", "grounding": "Exact NIST primary formula pages read. This is a special-function reference rather than an arXiv theorem.", "paper_id": "DLMF Chapter 10, accessed 2026-10-21", "theorem_id": "10.2.2, 10.8.2, 10.17.2, 10.17.5, 10.17.11", "url": "https://dlmf.nist.gov/10.17", "urls": ["https://dlmf.nist.gov/10.2", "https://dlmf.nist.gov/10.8", "https://dlmf.nist.gov/10.17"]}]
---

## statement
Let J be a positive integer and let B_1,...,B_J be nonempty bounded strictly
convex open subsets of R^2 whose complete boundaries are real-analytic embedded
Jordan curves with everywhere positive curvature. Fix real constants
0<s_0<=s_1<infinity and Z_0>=0. Let calC consist of the bodies
B=s R B_j+v, where 1<=j<=J, s_0<=s<=s_1, R belongs to SO(2), and |v|<=Z_0.
For B in calC, K>0 and alpha in S^1, let
u_(B,K,alpha)(x)=exp(iK alpha.x)+s_(B,K,alpha)(x) be the actual total
sound-soft field: (Delta+K^2)u=0 in R^2\closure(B), its trace on the
complete boundary is zero, and s satisfies the outgoing two-dimensional
Sommerfeld radiation condition. Let nu_B point from B into its exterior and set

    w_(B,K,alpha)=K^(-1) partial_(nu_B) u_(B,K,alpha),
    I_(B,alpha)={x in boundary(B):alpha.nu_B(x)<=0},
    ell_(B,alpha)(x)=dist_(boundary(B))(x,I_(B,alpha)).

Here dist_(boundary(B)) is intrinsic arclength distance on the complete closed
curve, so ell is zero in illumination and in shadow is the distance to the
nearer of its two tangencies. There are constants gamma,C,K_0>0, depending
only on the finite reference list, s_0,s_1,Z_0, such that uniformly in B and alpha,

    integral_boundary(B) exp(2gamma K^(1/3)ell_(B,alpha)(x))
                          |w_(B,K,alpha)(x)|^2 ds(x)
        <= C K^(7/3),  K>=K_0.                                  (S)

The current in (S) is the complete actual current, including both directions
of propagation on shadow. No lower bound or asymptotic formula is asserted
by (S).

For the signed-pressure consequence, fix k>0 and d in S^1, and let e be the
counterclockwise quarter-turn of d. For theta in R define

    n(theta)=-cos(theta)d+sin(theta)e,
    t(theta)=sin(theta)d+cos(theta)e,
    h(theta)=1+(89/24)cos(theta)^4-(81/40)cos(theta)^6,
    p(theta)=-(5/3)sin(2theta)+(28/15)sin(4theta)+(9/5)sin(6theta),
    epsilon=1/1000,
    H_+=1+epsilon h, H_-=1+delta p,
    X_j=H_j n+H_j' t, rho_j=H_j+H_j'', j in {+,-},

where delta is any fixed real number with 0<delta<min(1/192,3epsilon/32),
and a prime denotes differentiation in theta. Let B_+,B_- be the bounded
open interiors of these support curves; these are analytic strictly convex
bodies with positive curvature. Set r_+=1+epsilon, r_-=1 and
H_0=161epsilon/60. The notation B_+,B_- in this part specifies two bodies;
the finite-list estimate (S) applies to their compact similarities.

Choose once any exact-balanced sequence supplied by fact_id 459d8bd60c5aab79
for these fixed data. Explicitly, for every sufficiently large integer m,
write K=K_m>0, L=K/k, E_K=log(2+K)/K; the sequence has real parameters
s_K>0, phi_K, psi_K and a fixed constant C_*>0 with

    |K_m-pi m/H_0|<=C_* log(2+pi m/H_0),
    |s_K-1|+|phi_K|+|psi_K|<=C_*E_K,
    D_L=L R_(psi_K) B_-,
    Omega_L=L s_K R_(phi_K) B_+,
    closure(D_L) contained in Omega_L,

where R_omega is counterclockwise spatial rotation through omega.
For A=D_L or Omega_L let U_A(x)=exp(ik d.x)+s_A(x) be its independently
solved total field, with (Delta+k^2)U_A=0 in the complete exterior,
zero trace on the complete boundary and outgoing s_A. Every incident
coefficient is exactly one. Let nu_A be the material-to-fluid unit normal
and put

    q_A=partial_(nu_A)U_A, Q_A=(Re q_A,Im q_A)^T,
    P_A(tau,a)=integral_boundary(A)
                    exp(2tau a.x)(a.nu_A) Q_A Q_A^T ds,

for tau>=0 and a in S^1, where ds is positive arclength. This same sequence
has the exact identities P_(Omega_L)(0,a)=P_(D_L)(0,a) for every a.
Its selection is independent of all weight and cone parameters below.

For every fixed finite Z>=0 there exist constants t_*>0, S_*>=2Z+1 and
K_*>0, depending on the fixed data and Z but independent of m, sigma and z,
such that for every member of the sequence with K>=K_*, every
S_*<=sigma<=t_*K^(1/3) and every real z with |z|<=Z, setting

    a_(sigma,z)=sqrt(1-z^2/sigma^2)d+(z/sigma)e,
    c_epsilon=(11/16)epsilon/(1+epsilon)^4,

one has

    P_(Omega_L)(sigma/L,a_(sigma,z))
       -P_(D_L)(sigma/L,a_(sigma,z))
        >=c_epsilon k^2 L sigma^(-4) I_2.                         (T)

Here I_2 is the real two by two identity and matrix inequalities mean
inequalities of real quadratic forms. The positive t_* is fixed before K
tends to infinity. This is the complete signed pressure of the actual
unit-plane currents on the same selected sequence. It asserts neither a
sign for every fixed positive sigma/K^(1/3) nor a sign in all directions,
and it does not assert equality of the full far fields.

## proof
## 1. Exact normal-coordinate energy estimate in two dimensions

Work first on one reference boundary parametrized by positive arclength
s modulo its length. Choose its tangent orientation so that the outward
normal satisfies nu'=kappa T, where T=X', kappa(s)>0. Then
X(s)+r nu(s) has metric dr^2+(1+kappa(s)r)^2 ds^2.
All constants below can be uniform over the indicated compact
similarities: kappa has a positive lower bound, and every fixed finite
geometric derivative and the boundary length have uniform bounds.

Put omega=exp(i*pi/3), fix a small b>0, and consider the cylinder
C_b=(R/length Z) x (0,b). Its normal coordinate is r=omega t. Write

    A(s,t)=1+omega kappa(s)t,
    P_K=-omega^(-2) A^(-1)partial_t(A partial_t)
        -A^(-1)partial_s(A^(-1)partial_s)-K^2.             (1)

This is the exact pullback of -Delta-K^2 to the complex-normal contour.
Require Dirichlet data at t=0,b and periodicity in s. Norms in this
section use the real measure ds dt. For u smooth with these boundary
conditions, integration by parts gives the EXACT identity

    B_K(u,u):=integral A(P_Ku) conjugate(u)
      =integral[omega^(-2)A |u_t|^2
                +A^(-1)|u_s|^2-K^2 A|u|^2].             (2)

No kappa' term is lost: both differential terms in (1) are in the
divergence form needed for (2). Taking the imaginary part yields

    -Im B_K(u,u)=(sqrt(3)/2) integral[
        (1+kappa t)|u_t|^2
        +(kappa t/|A|^2)|u_s|^2
        +K^2 kappa t |u|^2].                            (3)

In particular, EVERY term on the right is nonnegative. The positive
K^2 kappa t term is essential; this is an identity for the full
Helmholtz operator with the complex density A, not just its principal
normal part.

Here is an elementary Airy-scale inequality sufficient for our purpose.
If v(0)=0, a>0, and a^(-1/3)<b, split its L2 norm at h=a^(-1/3).
The fundamental theorem of calculus and Cauchy-Schwarz give

    integral_0^h |v|^2 <=(h^2/2) integral_0^h |v'|^2,
    integral_h^b |v|^2 <=h^(-1) integral_h^b t|v|^2.

Consequently

    integral_0^b (|v'|^2+a t|v|^2)
        >=a^(2/3) integral_0^b |v|^2.                   (4)

Use a=K^2 kappa_min in (4), integrate over s, and apply (3). Since A
and its inverse are uniformly bounded, Cauchy-Schwarz in (2) gives

    ||u||_2<=C K^(-4/3)||P_Ku||_2,
    ||u_t||_2<=C K^(-2/3)||P_Ku||_2.                    (5)

Also Re(A^(-1))=(1+kappa t/2)/|A|^2 is bounded below by a positive
constant, while Re(omega^(-2)A)=(-1+kappa t)/2. Taking real parts of
(2), moving the other two terms to the right, and using (5) gives

    ||u_s||_2<=C K^(-1/3)||P_Ku||_2.                    (6)

The Dirichlet inverse exists, not only the a priori estimate. For
completeness, set eta=c K^(-2/3) with c>0 sufficiently small. The real
part of (i+eta)B_K is the positive form (3) plus eta Re B_K. The only
negative terms of the latter are bounded by

    C eta ||u_t||_2^2+C eta K^2||u||_2^2.

Absorb the first into (3), and the second into (3)-(4) by choosing c
small. The remaining tangential term is at least c'eta||u_s||_2^2.
Thus this rotated form is coercive on the periodic H1 space with zero
traces at t=0,b. The variational Dirichlet solution exists uniquely.
For clarity, Lax--Milgram is applied to the sesquilinear form
(i+eta)B_K(u,v), with right-hand side (i+eta) integral A f conjugate(v).
The coercivity constant may depend on K; it is positive for each fixed K.
This constructs the weak solution and rules out a surjectivity gap.

The differential operator A(P_K+K^2) is in divergence form with
coefficients omega^(-2)A and A^(-1). Multiplication by exp(i*pi/3)
makes both coefficients have real part bounded below by a fixed
positive constant, for small fixed b. The coefficients and their
needed derivatives are bounded independently of K. Tangential
difference quotients in the periodic coordinate, with boundary
Dirichlet data at each cylinder end, control the tangential and
mixed second derivatives; the equation then controls u_tt because
omega^(-2)A is bounded away from zero. Lower-order terms are absorbed
with the interpolation bound for the H1 norm. This gives the
Dirichlet estimate, with constants independent of K after moving
K^2u to the right,

    ||u||_(H2)<=C(||P_Ku||_2+(1+K^2)||u||_2).

This argument applies in periodic charts and at each flat cylinder end;
the same estimates follow by a partition in s. With (5), it proves

    ||P_K^(-1)f||_(H2)<=C K^(2/3)||f||_2.               (7)

These estimates use no field asymptotics, no incidence, and no curvature
analyticity. The strict positive curvature in (3)-(4) is indispensable.

## 2. An exponential tangential weight with a uniform inverse

The boundary distance ell to illumination is nonnegative, periodic and
1-Lipschitz. Smooth it by a fixed nonnegative periodic mollifier at
scale N^(-1), where N=K^(1/3), and call the result ell_N. Then

    |ell_N-ell|<=C/N, |ell_N'|<=1, |ell_N''|<=C N.         (8)

Put Phi=gamma N ell_N. The exact conjugation formula is

    exp(Phi)P_K exp(-Phi)=P_K+B_Phi,
    B_Phi=2 A^(-2)Phi' partial_s
        +A^(-1)partial_s(A^(-1)Phi')-A^(-2)(Phi')^2.     (9)

By (5)-(6),(8),

    ||B_Phi P_K^(-1)||_(L2->L2)
       <=C gamma+C(gamma+gamma^2)K^(-2/3).               (10)

Choose ONCE 0<gamma<=1 sufficiently small, and then K_0 large, so
that the right side is at most 1/2. A Neumann inverse gives

    (P_K+B_Phi)^(-1)
       =P_K^(-1)(I+B_Phi P_K^(-1))^(-1).                (11)

In particular, for P_Ku=f with zero traces at both cylinder ends,

    ||exp(Phi)u||_(H2)<=C K^(2/3)||exp(Phi)f||_2.        (12)

The H2 bound here follows directly from (7),(11); it does not assume
second derivatives of ell_N are uniformly bounded independent of K.
Their explicit O(N) size has already been included in (10).

The weight covers the full boundary and both glancing points. No
one-way propagation selection has occurred. The small gamma obtained
from (10) is a proved positive exponential-decay threshold, not the
optimal first creeping-wave attenuation constant.

## 3. Place the ACTUAL unit-plane solution on this cylinder

Let u=p+s_ext, p(x)=exp(iK alpha.x), be the actual total field. Set
q=partial_nu u and w=q/K. By fact_id 51d952a7eaff5c6e,

    ||q||_(L2(boundary B))<=C K.                         (13)

The actual outgoing Green representation, with
G_K(x,y)=(i/4)H_0^(1)(K|x-y|), is

    s_ext(x)=-integral_boundary(B) G_K(x,y)q(y) ds_y.    (14)

For complex x=X(s)+omega t nu(s), t>0, use the square root with positive
imaginary part in (14). This defines the continuation s_c. To check the
branch, write v=X(s)-y. The supporting-plane property gives v.nu>=0,
and

    Im[(v+omega t nu).(v+omega t nu)]
       =sqrt(3)(t v.nu+t^2/2)>0.                        (15)

Thus the radicand has no zero on the contour. On every fixed closed
normal interval 0<b_0<=t<=b, its square root has an imaginary part
bounded below by a positive constant, uniformly in s,y and the allowed
similarities. The large-argument Hankel formula in this closed sector is
H_0^(1)(z)=(2/(pi z))^(1/2)exp(i(z-pi/4))(1+O(|z|^(-1))),
uniformly on closed subsectors of -pi<arg z<2pi as |z| tends to infinity.
Its derivative expansion has the same exponential and polynomial
order. These are NIST DLMF (10.17.5), (10.17.2), Section 10.17(ii);
here arg z lies in (0,pi/2) and |z| is bounded below by cK.
These formulas therefore give, for each fixed finite
derivative order a,

    sup_(b_0<=t<=b)|partial_(s,t)^a s_c|
        <=C_a K^(M_a)exp(-cK).                          (16)

Only the L2 bound (13) is used in this estimate. This is where outgoing
normalization and the COMPLETE actual source enter the construction.

The continuation satisfies P_K s_c=0: differentiate the holomorphic
kernel for t>0, and use the normal-coordinate metric to pull back its
Helmholtz equation. We justify both its exterior traces and the domain
membership needed below. Everything in this paragraph is qualitative
at a fixed K; no frequency-uniform derivative bound for q is used.
The physical solution on a smooth boundary with smooth incident data
has q smooth, by local boundary elliptic regularity.

Use arclength y=X(s+v) in a small chart. Write
D(s,v,r)=(X(s)+r nu(s)-X(s+v)).(X(s)+r nu(s)-X(s+v)).
At r=omega t its leading part is v^2+omega^2 t^2, and

    |v^2+omega^2 t^2|^2=v^4-v^2t^2+t^4
        >=(v^2+t^2)^2/4.

Taylor expansion gives D=v^2+r^2+O(|v|^3+|r|v^2);
the same lower separation holds after reducing this fixed chart.
There is also an explicit factorization that controls derivatives.
Analytic arclength coordinates exist for an analytic regular curve.
Set X_+(s)=X_1(s)+iX_2(s), X_-(s)=X_1(s)-iX_2(s)
and define nu_+,nu_- in the same way, extending these real-analytic
functions holomorphically locally. Each derivative X_+' and X_-'
is nonzero near the real chart. The analytic inverse function theorem
therefore gives two roots in v,

    v_+(s,r)= i r+O(r^2), v_-(s,r)=-i r+O(r^2),

after labelling them according to the tangent orientation, and

    D(s,v,r)=(v-v_+(s,r))(v-v_-(s,r)) c(s,v,r),

where c is analytic and nonzero near (v,r)=(0,0).
For r=omega t, the two roots approach the real v axis from opposite
half-planes and non-tangentially: their imaginary parts are
+/- t/2+O(t^2). The same half-plane labels hold for positive real r.
For each fixed K the local Hankel kernel has the form
a_K(D) log D+b_K(D), with a_K,b_K analytic at D=0 and
a_K(0)=-1/(4pi). This follows from the convergent J_0,Y_0 series
(DLMF10.2.2 and10.8.2). Factor log D into the two logarithms
log(v-v_+) and log(v-v_-) and the smooth log c, with branches
continued from real exterior r>0.

For completeness, these logarithmic integrals against smooth
compactly supported v amplitudes have smooth one-sided parameter
limits. After one differentiation their only singular pieces are
Cauchy integrals integral f(v)/(v-z) dv, with z=v_+ or v_-.
Higher z derivatives are moved to f by integration by parts in v.
To bound a Cauchy integral and take its limit, put x=Re z,
subtract f(x) times a cutoff equal to one near x, and use
|f(v)-f(x)|<=C|v-x|. The subtracted numerator gives an integrable
quotient and a limit; the constant-cutoff integral has the explicit
logarithmic endpoint limit in each half-plane. Apply the same
argument to the derivatives of f. The two boundary values are
therefore smooth, depend only on the half-plane of approach, and
are the real-exterior values. Amplitudes depending smoothly on s,r
are handled by the product rule. This argument applies to derivatives
through order two (indeed to every fixed order). The remainder of
the layer, away from v=0, is smooth by direct differentiation.
Consequently s_c belongs to H2 on the closed finite cylinder for
each fixed K and has exactly the physical exterior trace and
r-derivative. The flat singular normal kernel r/(v^2+r^2) has
integral pi for Re r>0; it gives the same jump as on real r>0.
The change r=omega t multiplies the normal derivative by omega.
Since the physical Dirichlet trace of p+s_ext is zero, we obtain

    (p_c+s_c)|_(t=0)=0,
    partial_t(p_c+s_c)|_(t=0)=omega q,                  (17)

where p_c=exp(iK alpha.(X+omega t nu)). In particular,

    |p_c|=exp[-(sqrt(3)/2)K t(alpha.nu)].                (18)

No remote source is introduced and no plane-wave limit is taken.

Choose smooth normal cutoffs zeta and eta_1 equal to one near t=0 and
zero near t=b, with their derivatives supported a fixed positive
distance from both ends. Let eta_0(t)=eta_base(Kt), where eta_base is
one near zero and zero for its argument>=2. Choose a smooth chi_N(s)
which is zero on illumination and on shadow ell<=1/N, one on shadow
ell>=2/N, and satisfies |chi_N^(a)|<=C_a N^a for a<=2.
It is smooth because its transition lies only in the two monotone
tangency charts; it is constant near the midpoint cusp of ell.

Set

    eta(s,t)=(1-chi_N(s))eta_0(t)+chi_N(s)eta_1(t),
    U_c=zeta(t)s_c+eta(s,t)p_c.                          (19)

For each fixed K this construction gives U_c in H2 with zero
Dirichlet traces at both ends. Its derivative at zero is omega q.
All normal cutoffs equal one in a neighborhood of zero, so their
normal derivatives vanish there; the two coefficients of p_c sum
to one there. Its exact equation is

    P_K U_c=f_K=[P_K,zeta]s_c+[P_K,eta]p_c.              (20)

The full commutator for any scalar cutoff beta is

    [P_K,beta]v =
      -omega^(-2)[2 beta_t v_t+(beta_tt+A^(-1)A_t beta_t)v]
      -2 A^(-2) beta_s v_s
      -A^(-1)partial_s(A^(-1)beta_s)v.

There is no mixed s,t second derivative in P_K. For beta=eta,
eta_s=chi_N'(eta_1-eta_0) and
eta_ss=chi_N''(eta_1-eta_0); the normal derivatives of eta are
(1-chi_N) times those of eta_0 plus chi_N times those of eta_1.
Thus the following four classes exhaust the exact residual,
including all coefficient derivatives and cutoff products.

* The first term has weighted L2 norm smaller than every inverse power
  of K by (16), since sup Phi=O(N).
* The eta_0 normal-cutoff terms have t-support O(1/K). Wherever
  1-chi_N is nonzero, ell<=2/N or the point is illuminated. The
  exponential weight is bounded there by (8). Formula (18) is bounded
  for t<=2/K, and derivatives of p_c of order a cost at most C_a K^a.
  The resulting L2 bound is C K^2 K^(-1/2)=C K^(3/2).
* Terms with s-derivatives of chi_N have ell in [1/N,2/N], where the
  weight is bounded and alpha.nu>=0, so |p_c|<=1. Their pointwise
  bound is C(NK+N^2), and their s-support has length O(1/N).
  Their L2 norm is at most C K^(7/6).
* Normal derivatives of eta_1 are supported at fixed positive t and
  in shadow. Uniform convexity gives alpha.nu>=c ell throughout
  shadow: in normal angle this is sin v>=2min(v,pi-v)/pi, and
  arclength and angle are uniformly comparable. Thus (18), even after
  multiplication by exp(Phi), is at most
  C exp[-(cK-gamma N)ell]. Since chi_N is supported at ell>=1/N,
  these terms are exponentially small in K^(2/3), times a polynomial.

These four bounds prove

    ||exp(Phi)f_K||_2<=C K^(3/2).                        (21)

Equations (12),(17),(19),(21) and the H2 normal-trace estimate give

    ||exp(Phi)q||_(L2(boundary B))
        <=C ||exp(Phi)U_c||_(H2)
        <=C K^(13/6).

Divide by K and use (8) to replace ell_N by ell. This proves (S).
The proof uses only the original coefficient-one wave, the actual
source (14), and exact PDE correction. All constants above are uniform
in alpha: tangency cutoffs use the normal angle, the reference
contours form a finite fixed list, and the compact similarities have uniform metric
and derivative bounds. There is no hidden source-location constant.

## 4. Actual Airy input, with its precise use

The high-frequency input is used with the following exact source
conventions and scopes. ER06 is Fatih Ecevit--Fernando Reitich,
Analysis of Multiple Scattering Iterations for High-frequency Scattering
Problems I: The Two-dimensional Case, MPI-MiS Preprint137/2006,
Theorem2.1, (2.12)-(2.13). It explicitly keeps incidence alpha.
ER09 is the published article with the same authors/title, Numerische
Mathematik114 (2009),271-354, DOI10.1007/s00211-009-0249-z,
Theorem2.1, Corollary2.1 and Remark2.1. Its displayed theorem suppresses
alpha, and its printed remainder exponent differs from the preprint.
We keep that distinction. Both concern the actual total-field normal
current on a fixed positive-curvature convex obstacle, not an
arbitrarily chosen density. ER09(2.5) defines that current with the
material-to-fluid normal and (2.6) explains how to avoid any reliance
on invertibility of the uncombined boundary integral equation at
interior resonances. Only fixed-body incidence and frequency vary here.

In the normalization

    q_B(K,alpha,x)=K exp(iK alpha.x)V_B(K,alpha,x),

their expansion near both tangencies has the form

    V_B=sum_(p=0)^P sum_(q=0)^Q
          K^(-1/3-2p/3-q)b_pq(alpha,x)Psi^(p)(N Z(alpha,x))
          +R_PQ.                                       (22)

For every prescribed M>0, finite P,Q can be chosen with
|R_PQ|<=C_M K^(-M), uniformly on fixed tangency charts and the fixed
incidence set. The coefficients and Z are smooth there, Z has simple
zeros, and Z is positive in illumination and negative in shadow.
The global absolute envelope needed below follows from the global
extension of this expansion. The source is the actual total-field
normal derivative for the unit plane wave, not a freely chosen density.
More explicitly, ER06 gives the normalized exponent
-1-min(2P/3,Q+1/3)+|a|/3 for partial_x^a R_PQ.
ER09 Theorem2.1 gives the weaker normalized exponent
-1-min(2P/3,Q)+|a|/3 (and the additional -2n/3 for n frequency
derivatives). Use this weaker exponent here. For any prescribed M,
choose fixed P,Q with 1+min(2P/3,Q)>=M. The direction parameter and
constants are supplied by ER06's explicit parameterized formulation;
we only weaken its error to the published rate. No estimate of the
growth of constants in P,Q is used. Only a=0 is needed for the
logarithmic matching. Smooth incidence-dependent coefficients, simple
zeros and the stated direction-uniform remainder yield uniform
constants on the compact incidence set.

The accompanying Fock function bounds used here are stated and explained
in Victor Dominguez--Ivan G. Graham--Valery P. Smyshlyaev,
A hybrid numerical-asymptotic boundary integral method for high-frequency
acoustic scattering, Numerische Mathematik106 (2007),471-510,
DOI10.1007/s00211-007-0071-4 (DGS07), Section5, Theorem5.1,
Remark 5.2, Corollary 5.3 and its proof, especially (5.3)-(5.15):

    Psi(u)=a_0 u+O(u^(-2)) as u->+infinity, a_0 nonzero,
    Psi^(p)(u)=O_p((1+|u|)^(2p)exp(-b|u|)) as u->-infinity,
    a_0 b_00 Z=2i alpha.nu on illumination.             (23)

Here b>0 can be chosen independent of any FIXED finite list of p,
by decreasing the first-root exponent in DGS (5.5). Formula (5.5)
retains the highly oscillatory cubic phase; only its modulus is used
on shadow in this proof. Its sign convention has alpha_1 equal to
exp(-2pi i/3) times the rightmost negative Ai zero, giving positive
Im alpha_1 and therefore decay for negative u.

For the low-order estimate, DGS07 Corollary5.3 and its proof give
the global normalized remainder exponent
-min{2(P+1)/3,Q+1}, with a further +n/3 for n boundary derivatives.
Choose P=1,Q=0: the remainder is O(K^(-1)).
The p=1 term is K^(-1)b_10 Psi', also O(K^(-1)).
On illumination, the p=0 term differs from a_0 b_00 Z by
O(N^(-1)(1+N ell_g)^(-2)); this follows from the positive-side
expansion in (23), smoothness on a bounded argument interval, and
the simple zeros of Z. The identity a_0 b_00 Z=2i alpha.nu is
DGS07(5.15)'s leading coefficient identity, obtained by matching its
illuminated expansion (5.13). Consequently, with
V_0=2i min(alpha.nu,0),

    |V_B-V_0|<=C[K^(-1)
           +N^(-1)(1+N ell_g)^(-2)],                    (24)

where ell_g is distance to the nearer tangency on either side.
We use (24) in illumination, not as a weighted shadow estimate.

The exact transformation under similarities is

    q_(LsRB)(LsRx)/k
       =exp(i sK (R^(-1)d).x)V_B(sK,R^(-1)d,x).          (25)

Thus only frequency and incidence on the same two reference bodies
vary. The asymptotic constants required in (22)-(24) have precisely
the explicit incidence scope in ER; no variable-shape asymptotic
theorem or DGS Remark 6.6 interpretation is used.

## 5. Quantitative logarithmic matching in the full-current norm

Apply (S) directly to the rescaled actual bodies
Y_-(theta)=R_(psi_K)X_-(theta+psi_K),
Y_+(theta)=s_KR_(phi_K)X_+(theta+phi_K), at frequency K and incidence d.
Write w_j(theta)=q_(A_j)(LY_j(theta))/k. Define ell on each shadow
as its arclength distance to the nearer tangency. In what follows it
is this RESCALED arclength, not physical arclength.

For a suitable lambda>0, uniformly on the fixed shadow tangency
charts, (22)-(23) imply that any one sufficiently high finite
truncation A_(K,M) in (22) satisfies

    |A_(K,M)(x)|<=C_M N^(-1)exp(-lambda N ell(x)),
    |V_K(x)-A_(K,M)(x)|<=C_M K^(-M).                    (26)

The harmless finite polynomial powers in (23) have been absorbed by
decreasing lambda. The finite list of coefficients is bounded. We
choose lambda once from the simple zeros of Z and the positive Fock
decay rate, then use finite truncations; no uniformity in truncation
order is asserted.

Fix

    0<T<=min(1,gamma/4,lambda/4).

Choose fixed D>0 and M>0 so that

    2(gamma-T)D>=8, M>TD+3, and set ell_0=D log K/N.     (27)

For large K this lies inside the fixed tangency charts. On shadow
define the explicitly truncated current

    w_app=exp(iK d.Y) A_(K,M) for ell<=ell_0,
    w_app=0 for ell>ell_0.                              (28)

No PDE boundary condition is asserted for this approximation; its
purpose is a weighted current comparison. The current w itself
remains the complete actual current everywhere.

The geometry supplied by fact_id 459d8bd60c5aab79 gives
max_glancing |d.Y|=O(E_K^2). On shadow, |d.Y-d.Y_glancing|<=ell
along the nearer path. For sigma<=TN and a=a_(sigma,z), |z|<=Z,
the transverse part of sigma a.Y is bounded by C_Z, the difference
between the d coefficient and one contributes at most C_Z/sigma,
and sigma E_K^2=o(1). Thus

    exp(2sigma a.Y)<=C_Z exp(2sigma ell).                (29)

Using (S) and (27), the actual complete tail satisfies

    integral_(shadow,ell>ell_0) exp(2sigma a.Y)|w|^2 ds
       <=C_Z K^(7/3-2(gamma-T)D)
       <=C_Z K^(-17/3).                                (30)

On ell<=ell_0, (26),(29) bound the squared remainder integral by
C_Z K^(-2M+2TD). Since |a.nu|<=1, (27)-(30) give the promised
explicit weighted error

    integral_shadow exp(2sigma a.Y)|a.nu|
                    |w-w_app|^2 ds <=C_Z K^(-5),        (31)

uniformly for 2Z+1<=sigma<=TN, |z|<=Z. This is an actual full-current squared-error estimate. It is
not itself a linear pressure error of order K^(-5). For the positive
measure dmu=exp(2sigma a.Y)|a.nu|ds and r=w-w_app,
Cauchy--Schwarz gives, for either square encoding,

    integral ||w|^2-|w_app|^2| dmu,
    integral |w^2-w_app^2| dmu
       <= ||r||_(L2(dmu)) [2||w_app||_(L2(dmu))+||r||_(L2(dmu))].

Below we use an even simpler absolute bound on the complete shadow
current, which retains these factors and does not require linear
transfer of the K^(-5) exponent.

Moreover |a.nu|<=C_Z(ell+sigma^(-1)) near either tangency. Equations
(26),(29) and T<=lambda/4 therefore give

    integral_shadow exp(2sigma a.Y)|a.nu| |w|^2 ds
        <=C_Z[N^(-4)+N^(-3)/sigma]+C_Z K^(-5).           (32)

Indeed the two integrals of ell exp(-cNell) and exp(-cNell)/sigma
are O(N^(-2)) and O((N sigma)^(-1)), respectively, before the
N^(-2) current factor. The residual is controlled using
|w|^2<=2|w_app|^2+2|w-w_app|^2.

For the real rank-one matrix Q(w)Q(w)^T, trace is |w|^2 and
chi:=M_11-M_22+2iM_12 is w^2. Absolute values of BOTH are bounded by
|w|^2. Thus (30)-(32) bound the signed shadow contributions without
discarding their signs or any phase. Two-path competition elsewhere
on shadow is included in w in (30). We do not conclude that its chi
averages to zero; we prove its complete weighted contribution is small
in this restricted range. This distinction is necessary because the
two-path product in chi can be nonoscillatory.

## 6. Illuminated pressure error, with both encodings retained

Set Pi_j=P_(A_j)/(k^2L), with tau=sigma/L. On each rescaled wall
write w=exp(iK d.Y)V and V_0=2i min(d.nu,0). In either illuminated
endpoint chart use v>=0 for inward angular distance from tangency.
The accepted geometry, positive curvature, and bounded transverse
weight give

    exp(2sigma a.Y)<=C_Z exp(-c sigma v),
    |a.nu|<=C_Z(v+sigma^(-1)), |V_0|<=C v.               (33)

The compact illuminated remainder is exponentially suppressed in sigma.
Arclength and angular distance are uniformly comparable. By (24),

    ||V|^2-|V_0|^2|, |V^2-V_0^2|
      <=C[vK^(-1)+vN^(-1)(1+Nv)^(-2)
             +K^(-2)+N^(-2)(1+Nv)^(-4)].                (34)

Multiplication by (33) and integration give, for 1<=sigma<=N,

    E_ill<=C_Z[K^(-1)sigma^(-1)log(2+N/sigma)
                         +N^(-4)+K^(-2)sigma^(-2)].     (35)

For clarity, the potentially largest term comes from

    N^(-1)integral_0^infinity
       exp(-c sigma v)(v+sigma^(-1))v(1+Nv)^(-2)dv.

Putting u=Nv, its v^2 piece is O((K sigma)^(-1)); its
v/sigma piece is O(log(2+N/sigma)/(K sigma)), by splitting u at
1 and N/sigma. The square term has integrable u(1+u)^(-4) and
(1+u)^(-4), yielding O(N^(-4)+(K sigma)^(-1)). The remaining
constant cross term and square term are O(K^(-1)sigma^(-3)) and
O(K^(-2)sigma^(-2)); these are covered by (35).

Define the geometric illuminated scalar

    J_j=integral_(-pi/2)^(pi/2)
       exp(2sigma a.Y_j)(a.n)cos(theta)^2 rho_(K,j)dtheta.

Combining (32),(35), with t=sigma/N, controls both the actual
trace error relative to 4J_j and the actual chi error relative to
the geometrical complex-square integral:

    sigma^4 E_source
       <=C_Z[t^3 log(2+1/t)+t^4]+o_K(1).                (36)

The o_K(1) is uniform for S<=sigma<=TN and any fixed S>=2Z+1.
The shadow term sigma^3/K=t^3 is absorbed by the logarithm in (36).
The K^(-5) term in (32) and K^(-2)sigma^2 in (35) tend uniformly
to zero after the stated scaling. No differentiation of an actual
remainder was needed.

## 7. Complete signed geometric margin and the remaining chi

The following signed endpoint calculation is proved here. No W10 result is a predecessor.
The accepted glancing jets imply, at theta_top=pi/2 and theta_bottom=-pi/2,

    d.Y_j(theta_top/bottom)=O(E_K^2),
    e.Y_j(theta_top)=r_j+O(E_K),
    e.Y_j(theta_bottom)=-r_j+O(E_K),
    rho_(K,j)(theta_top/bottom)=r_j+O(E_K),              (37)

with uniform finite derivative bounds. For sigma<=TN,
sigma E_K^2=o(1). At the top set theta=pi/2-u/sigma. Then

    sigma d.Y=-r_j u+o(1), e.Y=r_j+o(1),
    sigma(a.n)=z-u+o(1), sigma^2 cos(theta)^2=u^2+o(1),
    rho_(K,j)=r_j+o(1).

The upper contribution to sigma^4 J_j tends to

    exp(2r_j z)[z/(4r_j^2)-3/(8r_j^3)].

At the lower endpoint z is replaced by -z. Thus define

    F_r(z)=z sinh(2rz)/(2r^2)-3 cosh(2rz)/(4r^3).         (38)

Here is also a two-parameter bound for the endpoint limit.
Let v be inward angle and v=u/sigma. Taylor's theorem with the
uniform geometric jets in (37) gives, for 0<=u<=v_0 sigma,

    sigma d.Y = -r_j u
      +O(sigma E_K^2+E_K u+u^2/sigma),
    e.Y = +/- r_j+O(E_K+u/sigma),
    sigma(a.n)=+/- z-u+O_Z(u^2/sigma+u/sigma^2),
    sigma^2 cos(theta)^2=u^2+O(u^4/sigma^2),
    rho_(K,j)=r_j+O(E_K+u/sigma).

The constants depend only on the fixed chart and Z.
The coefficient sqrt(1-z^2/sigma^2) of d differs from one by
O_Z(sigma^(-2)). Use the negative linear bound (33) for both
interpolated endpoint exponents, reducing v_0 if necessary.
Integration against (1+u)^m exp(-cu), plus the exponentially small
complement of the fixed endpoint charts, bounds the geometric error
by C_Z[sigma^(-1)+E_K+sigma E_K^2]
+C_Z sigma^4 exp(-c sigma). Since sigma<=TN,
E_K+sigma E_K^2 tends to zero uniformly. Thus a decreasing bound
omega_Z(S) tending to zero can be chosen so that

    sup_(S<=sigma<=TN,|z|<=Z)|sigma^4 J_j-F_(r_j)(z)|
         <=omega_Z(S)+o_K(1).                           (39)

The leading chi integral is

    -4 integral_illumination exp(2sigma a.Y)(a.n)
            cos(theta)^2 rho_(K,j) exp(2iK d.Y)dtheta.   (40)

After the same endpoint substitution, its scaled amplitude and its
u derivative have integrable bounds C_Z(1+u)^m exp(-cu). The phase
derivative has modulus at least cK/sigma in fixed endpoint charts,
because d.Y'=rho sin(theta); its second u derivative is O(K/sigma^2).
Integration by parts with a fixed angular cutoff bounds the scaled
endpoint integrals by C_Z sigma/K. The u=0 boundary term vanishes
because cos(theta)^2 does, and the other cutoff boundary term vanishes.
The middle illuminated arc has the absolute exponentially small bound.
Therefore the scaled (40) is at most omega_Z(S)+o_K(1) in (39)'s range.
This averaging is applied ONLY to the explicit illuminated GO current.

For a real symmetric 2 by 2 matrix, its eigenvalues are
(trace +/- |chi|)/2. Equations (36),(39),(40) consequently give

    ||sigma^4 Pi_j-2F_(r_j)(z)I_2||
      <=C_Z[t^3 log(2+1/t)+t^4]+omega_Z(S)+o_K(1).       (41)

This is a quantitative comparison, not a claim that the exact Airy
limit equals the GO limit at fixed positive t.

Differentiate (38), put w=rz, and use |sinh(2w)|<=cosh(2w):

    partial_r F_r(z)
      =r^(-4)[(9/4+w^2)cosh(2w)-(5/2)w sinh(2w)]
      >=r^(-4)cosh(2w)[w^2-(5/2)|w|+9/4]
      >=(11/16)r^(-4).

The last quadratic has minimum 11/16. Hence, for every real z,

    F_(1+epsilon)(z)-F_1(z)>=c_epsilon.                 (42)

## 8. Fixed positive t interval, quantitative overlap, and scope

Fix the constants gamma,lambda,T,D,M above and the resulting C_Z in
(41). The function

    b(t)=t^3 log(2+1/t)+t^4

is increasing for t>0 and tends to zero as t decreases to zero.
Choose a FIXED t_* with

    0<t_*<=T, 2C_Z b(t_*)<=c_epsilon/3.                 (43)

Choose S_*>=2Z+1 so that 2omega_Z(S_*)<=c_epsilon/3,
then K_* so the sum of the two uniform o_K(1) errors is at most
c_epsilon/3. Subtract (41) for the two walls and apply (42).
The limiting signed margin is at least 2c_epsilon I_2, and the
combined error is at most c_epsilon. This proves (T).

This includes a genuine nonzero fixed interval of Airy-scale parameters:
for every fixed 0<t<=t_*, sigma=tK^(1/3) eventually satisfies the
theorem. The threshold in (43) may be small and depends on Z and the
geometric gap. It is not a claimed optimal action threshold.

For every fixed 0<eta<1/3, the earlier power-loss upper endpoint obeys

    K^(1/3-eta)<=t_*K^(1/3) whenever K>=t_*^(-1/eta).

Thus the new band contains the old S<=sigma<=K^(1/3-eta) range after
the explicit threshold above and an increase of the fixed lower cutoff.
Their overlap is nonempty once K^(1/3-eta) exceeds that lower cutoff.
This is one and the same exact-balanced sequence; no roots, shapes or
physical k,d have been reselected as a function of eta or t.

The first remaining forward-cone range is t>t_*: even below T, (41)
need not keep an error smaller than the outer-minus-inner margin.
A signed Fock-profile comparison or a sharper actual argument is then
needed. Above the proved decay thresholds a remote shadow action can
compete with glancing, and both creeping paths and the nonoscillatory
cross term in chi must be retained. This proof makes no sign claim
there. The accepted all-direction tail from 51d952a7eaff5c6e still
begins at sigma>=A K, and general directions outside the stated forward
cone remain outside (T). Neither S_W nor the original single-wave
uniqueness problem is settled.

## intuition
An exact two-dimensional complex-normal collar estimate is attached to the complete actual outgoing source and a cut-off copy of the same coefficient-one plane wave. It gives a polynomial-loss exponential current norm at glancing. Fixed-order Airy matching on a logarithmic strip and the actual weighted tail control both signed pressure encodings, allowing the geometric two-endpoint margin to survive for one small fixed positive sigma/K^(1/3).

exec
/bin/bash -lc 'cat ../expert_guidance/GUIDANCE.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
# CURRENT — 2026-10-21 已授权的2维连续攻坚

用户本次已明确要求配置并启动；原话逐字登记在INSTRUCTIONS.md及materials/launch-20261021/USER_AUTHORIZATION.md。本项目的数学目标为固定PROBLEM.md。

2026-10-21 main-session 明确指令已登记：读取 AGENTS.md 并开始执行；当前持续研究授权生效。

## 当前并行预算：用户明确扩容（2026-10-21 12:02UTC）

用户原话与完整执行指令已追加INSTRUCTIONS.md；本项目入口materials/parallel-expansion-20261021/USER_REQUEST.md、POLICY.json、START_HERE.md已读。此条**显式取代**此前先两名研究角色、最多四个模型角色以及历史补充中的不扩并行限制。

- 本项目目标且最多同时6名研究角色，证明工人和原生pharos sub助手合计；参考3工人＋3助手，main按独立问题调整。加main1名、在途verifier至多1名，总模型角色上限8。数字为运维实施预算，不冒充用户逐字指定。
- 在当前自然控制点立即实际启动多条非重复任务，不等下一心跳；保留有价值在途工作。工人逐个完整TASK后assign/start，助手只用原生pharos sub，不能批量恢复旧任务。已在途角色计入6名。
- 每个新增任务标出具体历史来源、已付结论、正面机制、已失败路径、新缺口和兄弟任务边界；历史完整原审查仍为高可信基线，无默认整库重证。只对实际新证明依赖作必要gate。
- 同一Goal/PROBLEM/模型/账号、单在途验证、human-closed物理构造限制与共享计算限额不变。main实际安排并写PARALLEL_EXPANSION_ACK_20261021.md。只有真实限流/资源/后端故障才据证据调整，不能沿用旧上限永久退回2名。

## 最新补充：高可信历史基线与正面机制复用（2026-10-21 11:18UTC）

用户强调Rethlas历史成果的投入、重要性和可信度，并指出有限分离障碍反例正是受历史成果启发的突破。原话及本次完整指令已逐字追加INSTRUCTIONS.md。入口：materials/history-preservation-20261021/README.zh-CN.md与USER_CONTEXT.md。

- 对完整且有原审查的旧成果，以原陈述和已知勘误作为**高可信研究基线**。未在本项目登记不等于数学不成立；不默认整库重证。新承重前提按实际调用做必要的本项目gate，仅有具体疑点才定向复查，并说明疑点及影响范围。
- 49项输入的固定提交/Git blob/SHA256核对与18个缺失建议路径修复，以及12份C093/C095原始证明/审查/绑定/修订材料，都是保全来源；不伪称本次重证，也不因此忽略原审查的价值。
- 优先提炼C093—C095的一般局部解析输入双壁逆、同一原单位平面波下有限共同远环面实现局部照射、联合自洽/度数闭合等正面机制。记录当前二维M/W/P及完整比较域路线如何使用、受其启发，或暂不能使用的具体原因与再访条件。不可只写“不直接证明连通边界版本”。
- 既有三维有限分离反例是新普适断言的反检验基准：必须指出连通性/完整边界在哪一步使用，保留共同远材料的完整源。二维只迁移方法并逐项检查维数，不能导入三维反例作为二维事实；二维R001—R017的已完成成果继续保留。
- 写HISTORY_REUSE_ACK_20261021.md，列已读入口、正面机制、纳入记录和还需定向读的原件。此项已完成完整原件阅读与机制接续。不打断在途验证、不新建Goal、不重开物理反例构造仍有效；原不增加角色限制已由12:02UTC新指令取代。

## 当前入口与连续性

1. 先读materials/launch-20261021/START_HERE.md及materials/rethlas-history-20261021/START_HERE.md。恢复承重数学而非旧排队/时钟。这是独立二维项目，原生事实图在本次启动时为空、现已产生事实，当前状态以fact graph与ROUTES为准；Rethlas二维R001—R017数学历史始终保留。先从R017精确断点接续，不把三维名称当二维分类。核对Jordan拓扑、全比较域隐藏流体和远场常数。legacy-3d-facts-source仅是可审的三维来源，不是二维接受。
2. 本次是本项目的连续研究授权，没有新设固定研究截止时刻或固定修复次数。旧GUIDANCE已完整保存在HISTORY_BEFORE_20261021.md；旧LIVE_STAGE/stages/OPERATOR中的阶段期限、actor数、旧Goal操作、上传/watchdog指令及旧“停止/只准备”均只是历史，不支配当前启动。
3. 按原生main合同维护本会话的持续Goal、即时恢复控制、30分钟控制与4小时策略审计；不把审计间隔当停止门槛。真实额度/后端故障须保存断点并如实报告，不切换账户、付费API或重置旧记录。

## 历史使用与适用范围

4. 材料是来源，不是原生接受。逐项记录精确陈述、维数、几何/数据/频率、前件、原证明和真实审查范围、证据等级、第一未证箭头。已固定174个分支；默认main不是全部历史。
5. 新的可用前提须走合法本项目fact_submit。三维原项目未变的既有事实按其准确范围复用，无须形式性重复送审；二维不得继承三维fact_id。ops未手改任何事实图或全局/工人私有记忆。
6. R017仅有限子类排除与限定重建，不是完整N2[2]/N2/X2/原题。新增作者附录不继承原检查者自己的PASS；浮点下降不是近根认证。C157仅指定盒的条件数值证书；C158仍在别处运行，不能当完成或重复派同一A158工作。
7. 二维新旧远场归一化有固定非零因子，所有范数/能量/Green常数先核对；三维保留FF4。泛型、小尺寸、局部、特殊对称/位似族、有限频带/模态均按实际范围报告，不升级为一般唯一性。

## 研究方向（采用用户已批准方案的运维摘要，非伪造用户原话）

8. 以原维数下一般唯一性证明为主线，允许反检验候选引理并诚实保留错误/开放桥梁。既有human-closed物理反例构造不因工人空闲重开；旧二维TERMINAL_DUAL_TRACK不自动成为本次目标。不能预先认定主命题必真。
9. main持续做全局数学综合。每条路线有原物理入口、完整承重命题、历史失败机制和通向最终结论的出口；主代理决定具体数学分工。新颖性看是否消去实际缺口，不看文件/事实数量。
10. 当前并行采用上述12:02扩容：目标/上限6研究角色、总模型上限8、每项目最多1在途验证。原2研究/4模型配置已被明确取代。工人与原生pharos sub的组合由main依据承重问题决定；逐个更新任务后启动，禁止整批恢复旧任务、过期deadline或旧roundcap。未用容量须写具体原因，不能因为旧限制而空置。
11. 保持现有gpt-6-astra与桌面当前账户，main为原生ultra，工人按其原角色，验证器沿用现有配置。所有数学计算走pharos compute及共享资源上限。除Pharos原生持续Goal与服务维护外，不创建外部automation/定时任务。
12. 启动回执LAUNCH_ACK_20261021.md保留为历史；当前扩容另写PARALLEL_EXPANSION_ACK_20261021.md，列实际角色/问题、历史入口与未用容量的具体原因。回执不是数学结果；随后持续研究，不因完成回执结束。每次实质报告列出新增精确数学、证据、首未证箭头和下游作用。

## Papers the expert named

未指定新公开论文；指定历史仓库与本项目已固定材料。新增重点来源：C093—C095原证明与原审查，materials/history-preservation-20261021/by-id/R014.md、R016.md—R020.md及COUNTEREXAMPLE_EVIDENCE_MANIFEST.json所列原件。用户要求提取正面机制并据原范围复用，不默认重证。原论文/定理按原生prior-work读取和引用。

## Do not cite / superseded

- 不将旧默认main的早期INITIALIZING当作后续历史总状态。
- 不以相邻命题PASS、作者状态或目标JSON当完成证明；不把旧时间/额度/上传规则作为本次指令。
- 原human-closed数学路线的准确禁令保留，原历史证据与失败不删除。
- 不push、发布、评论、联系其他任务/专家、修改旧Rethlas Goal/控制器或接管当前C158。外部检索只使用公共数学查询，不上传私有稿件。

### 文献版本审计补记（main检索记录，非新增用户原话）

- 13:22UTC历史覆盖补记（main接续记录，非新增指令）：literature/notes/planar_positive_history_coverage.md以固定平面树a3331d9111f12cbdccee1ec8171929016b26866d逐项绑定R001–R017原成果/审查。除原L1–L12，还须保留R008有限基底规范对数界、R010五阶角点条件、R011完整计数/严格谱界、R012成功的单色全核点极及R014实际重放的固定线性余核证书等正面内容；失败的最终路线不抹去其中成功机制。来源覆盖报告是索引和范围接续，不是新native事实或全库重审。

- Alessandrini–Rondi math/0307004v2 的原 Proposition3.2 排序证明不完整；使用该命题及下游时须配读 math/0601406v1 勘误。原多面体定理不升级为光滑结论。原文及勘误保存在literature/papers/，范围见literature/notes/math-0601406.md。
- Honda–Nakamura–Sini2008预印本只作背景，精确假设和定理号用2013正式版本，尤其“处处非解析”。两版本都保留。
- Griesmaier–Harrach1802.06264采用v2及所附勘误；旧Thm5.3的局域化调用不可使用，详见literature/notes/operator_methods_single_column.md。此文为穿透介质方法类比，不是声软单列定理。

exec
/bin/bash -lc "sed -n '10,350p' ../fact_graph/facts/0cd40f0fda527b7d.md" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
## statement
Let J be a positive integer and let B_1,...,B_J be nonempty bounded strictly
convex open subsets of R^2 whose complete boundaries are real-analytic embedded
Jordan curves with everywhere positive curvature. Fix real constants
0<s_0<=s_1<infinity and Z_0>=0. Let calC consist of the bodies
B=s R B_j+v, where 1<=j<=J, s_0<=s<=s_1, R belongs to SO(2), and |v|<=Z_0.
For B in calC, K>0 and alpha in S^1, let
u_(B,K,alpha)(x)=exp(iK alpha.x)+s_(B,K,alpha)(x) be the actual total
sound-soft field: (Delta+K^2)u=0 in R^2\closure(B), its trace on the
complete boundary is zero, and s satisfies the outgoing two-dimensional
Sommerfeld radiation condition. Let nu_B point from B into its exterior and set

    w_(B,K,alpha)=K^(-1) partial_(nu_B) u_(B,K,alpha),
    I_(B,alpha)={x in boundary(B):alpha.nu_B(x)<=0},
    ell_(B,alpha)(x)=dist_(boundary(B))(x,I_(B,alpha)).

Here dist_(boundary(B)) is intrinsic arclength distance on the complete closed
curve, so ell is zero in illumination and in shadow is the distance to the
nearer of its two tangencies. There are constants gamma,C,K_0>0, depending
only on the finite reference list, s_0,s_1,Z_0, such that uniformly in B and alpha,

    integral_boundary(B) exp(2gamma K^(1/3)ell_(B,alpha)(x))
                          |w_(B,K,alpha)(x)|^2 ds(x)
        <= C K^(7/3),  K>=K_0.                                  (S)

The current in (S) is the complete actual current, including both directions
of propagation on shadow. No lower bound or asymptotic formula is asserted
by (S).

For the signed-pressure consequence, fix k>0 and d in S^1, and let e be the
counterclockwise quarter-turn of d. For theta in R define

    n(theta)=-cos(theta)d+sin(theta)e,
    t(theta)=sin(theta)d+cos(theta)e,
    h(theta)=1+(89/24)cos(theta)^4-(81/40)cos(theta)^6,
    p(theta)=-(5/3)sin(2theta)+(28/15)sin(4theta)+(9/5)sin(6theta),
    epsilon=1/1000,
    H_+=1+epsilon h, H_-=1+delta p,
    X_j=H_j n+H_j' t, rho_j=H_j+H_j'', j in {+,-},

where delta is any fixed real number with 0<delta<min(1/192,3epsilon/32),
and a prime denotes differentiation in theta. Let B_+,B_- be the bounded
open interiors of these support curves; these are analytic strictly convex
bodies with positive curvature. Set r_+=1+epsilon, r_-=1 and
H_0=161epsilon/60. The notation B_+,B_- in this part specifies two bodies;
the finite-list estimate (S) applies to their compact similarities.

Choose once any exact-balanced sequence supplied by fact_id 459d8bd60c5aab79
for these fixed data. Explicitly, for every sufficiently large integer m,
write K=K_m>0, L=K/k, E_K=log(2+K)/K; the sequence has real parameters
s_K>0, phi_K, psi_K and a fixed constant C_*>0 with

    |K_m-pi m/H_0|<=C_* log(2+pi m/H_0),
    |s_K-1|+|phi_K|+|psi_K|<=C_*E_K,
    D_L=L R_(psi_K) B_-,
    Omega_L=L s_K R_(phi_K) B_+,
    closure(D_L) contained in Omega_L,

where R_omega is counterclockwise spatial rotation through omega.
For A=D_L or Omega_L let U_A(x)=exp(ik d.x)+s_A(x) be its independently
solved total field, with (Delta+k^2)U_A=0 in the complete exterior,
zero trace on the complete boundary and outgoing s_A. Every incident
coefficient is exactly one. Let nu_A be the material-to-fluid unit normal
and put

    q_A=partial_(nu_A)U_A, Q_A=(Re q_A,Im q_A)^T,
    P_A(tau,a)=integral_boundary(A)
                    exp(2tau a.x)(a.nu_A) Q_A Q_A^T ds,

for tau>=0 and a in S^1, where ds is positive arclength. This same sequence
has the exact identities P_(Omega_L)(0,a)=P_(D_L)(0,a) for every a.
Its selection is independent of all weight and cone parameters below.

For every fixed finite Z>=0 there exist constants t_*>0, S_*>=2Z+1 and
K_*>0, depending on the fixed data and Z but independent of m, sigma and z,
such that for every member of the sequence with K>=K_*, every
S_*<=sigma<=t_*K^(1/3) and every real z with |z|<=Z, setting

    a_(sigma,z)=sqrt(1-z^2/sigma^2)d+(z/sigma)e,
    c_epsilon=(11/16)epsilon/(1+epsilon)^4,

one has

    P_(Omega_L)(sigma/L,a_(sigma,z))
       -P_(D_L)(sigma/L,a_(sigma,z))
        >=c_epsilon k^2 L sigma^(-4) I_2.                         (T)

Here I_2 is the real two by two identity and matrix inequalities mean
inequalities of real quadratic forms. The positive t_* is fixed before K
tends to infinity. This is the complete signed pressure of the actual
unit-plane currents on the same selected sequence. It asserts neither a
sign for every fixed positive sigma/K^(1/3) nor a sign in all directions,
and it does not assert equality of the full far fields.

## proof
## 1. Exact normal-coordinate energy estimate in two dimensions

Work first on one reference boundary parametrized by positive arclength
s modulo its length. Choose its tangent orientation so that the outward
normal satisfies nu'=kappa T, where T=X', kappa(s)>0. Then
X(s)+r nu(s) has metric dr^2+(1+kappa(s)r)^2 ds^2.
All constants below can be uniform over the indicated compact
similarities: kappa has a positive lower bound, and every fixed finite
geometric derivative and the boundary length have uniform bounds.

Put omega=exp(i*pi/3), fix a small b>0, and consider the cylinder
C_b=(R/length Z) x (0,b). Its normal coordinate is r=omega t. Write

    A(s,t)=1+omega kappa(s)t,
    P_K=-omega^(-2) A^(-1)partial_t(A partial_t)
        -A^(-1)partial_s(A^(-1)partial_s)-K^2.             (1)

This is the exact pullback of -Delta-K^2 to the complex-normal contour.
Require Dirichlet data at t=0,b and periodicity in s. Norms in this
section use the real measure ds dt. For u smooth with these boundary
conditions, integration by parts gives the EXACT identity

    B_K(u,u):=integral A(P_Ku) conjugate(u)
      =integral[omega^(-2)A |u_t|^2
                +A^(-1)|u_s|^2-K^2 A|u|^2].             (2)

No kappa' term is lost: both differential terms in (1) are in the
divergence form needed for (2). Taking the imaginary part yields

    -Im B_K(u,u)=(sqrt(3)/2) integral[
        (1+kappa t)|u_t|^2
        +(kappa t/|A|^2)|u_s|^2
        +K^2 kappa t |u|^2].                            (3)

In particular, EVERY term on the right is nonnegative. The positive
K^2 kappa t term is essential; this is an identity for the full
Helmholtz operator with the complex density A, not just its principal
normal part.

Here is an elementary Airy-scale inequality sufficient for our purpose.
If v(0)=0, a>0, and a^(-1/3)<b, split its L2 norm at h=a^(-1/3).
The fundamental theorem of calculus and Cauchy-Schwarz give

    integral_0^h |v|^2 <=(h^2/2) integral_0^h |v'|^2,
    integral_h^b |v|^2 <=h^(-1) integral_h^b t|v|^2.

Consequently

    integral_0^b (|v'|^2+a t|v|^2)
        >=a^(2/3) integral_0^b |v|^2.                   (4)

Use a=K^2 kappa_min in (4), integrate over s, and apply (3). Since A
and its inverse are uniformly bounded, Cauchy-Schwarz in (2) gives

    ||u||_2<=C K^(-4/3)||P_Ku||_2,
    ||u_t||_2<=C K^(-2/3)||P_Ku||_2.                    (5)

Also Re(A^(-1))=(1+kappa t/2)/|A|^2 is bounded below by a positive
constant, while Re(omega^(-2)A)=(-1+kappa t)/2. Taking real parts of
(2), moving the other two terms to the right, and using (5) gives

    ||u_s||_2<=C K^(-1/3)||P_Ku||_2.                    (6)

The Dirichlet inverse exists, not only the a priori estimate. For
completeness, set eta=c K^(-2/3) with c>0 sufficiently small. The real
part of (i+eta)B_K is the positive form (3) plus eta Re B_K. The only
negative terms of the latter are bounded by

    C eta ||u_t||_2^2+C eta K^2||u||_2^2.

Absorb the first into (3), and the second into (3)-(4) by choosing c
small. The remaining tangential term is at least c'eta||u_s||_2^2.
Thus this rotated form is coercive on the periodic H1 space with zero
traces at t=0,b. The variational Dirichlet solution exists uniquely.
For clarity, Lax--Milgram is applied to the sesquilinear form
(i+eta)B_K(u,v), with right-hand side (i+eta) integral A f conjugate(v).
The coercivity constant may depend on K; it is positive for each fixed K.
This constructs the weak solution and rules out a surjectivity gap.

The differential operator A(P_K+K^2) is in divergence form with
coefficients omega^(-2)A and A^(-1). Multiplication by exp(i*pi/3)
makes both coefficients have real part bounded below by a fixed
positive constant, for small fixed b. The coefficients and their
needed derivatives are bounded independently of K. Tangential
difference quotients in the periodic coordinate, with boundary
Dirichlet data at each cylinder end, control the tangential and
mixed second derivatives; the equation then controls u_tt because
omega^(-2)A is bounded away from zero. Lower-order terms are absorbed
with the interpolation bound for the H1 norm. This gives the
Dirichlet estimate, with constants independent of K after moving
K^2u to the right,

    ||u||_(H2)<=C(||P_Ku||_2+(1+K^2)||u||_2).

This argument applies in periodic charts and at each flat cylinder end;
the same estimates follow by a partition in s. With (5), it proves

    ||P_K^(-1)f||_(H2)<=C K^(2/3)||f||_2.               (7)

These estimates use no field asymptotics, no incidence, and no curvature
analyticity. The strict positive curvature in (3)-(4) is indispensable.

## 2. An exponential tangential weight with a uniform inverse

The boundary distance ell to illumination is nonnegative, periodic and
1-Lipschitz. Smooth it by a fixed nonnegative periodic mollifier at
scale N^(-1), where N=K^(1/3), and call the result ell_N. Then

    |ell_N-ell|<=C/N, |ell_N'|<=1, |ell_N''|<=C N.         (8)

Put Phi=gamma N ell_N. The exact conjugation formula is

    exp(Phi)P_K exp(-Phi)=P_K+B_Phi,
    B_Phi=2 A^(-2)Phi' partial_s
        +A^(-1)partial_s(A^(-1)Phi')-A^(-2)(Phi')^2.     (9)

By (5)-(6),(8),

    ||B_Phi P_K^(-1)||_(L2->L2)
       <=C gamma+C(gamma+gamma^2)K^(-2/3).               (10)

Choose ONCE 0<gamma<=1 sufficiently small, and then K_0 large, so
that the right side is at most 1/2. A Neumann inverse gives

    (P_K+B_Phi)^(-1)
       =P_K^(-1)(I+B_Phi P_K^(-1))^(-1).                (11)

In particular, for P_Ku=f with zero traces at both cylinder ends,

    ||exp(Phi)u||_(H2)<=C K^(2/3)||exp(Phi)f||_2.        (12)

The H2 bound here follows directly from (7),(11); it does not assume
second derivatives of ell_N are uniformly bounded independent of K.
Their explicit O(N) size has already been included in (10).

The weight covers the full boundary and both glancing points. No
one-way propagation selection has occurred. The small gamma obtained
from (10) is a proved positive exponential-decay threshold, not the
optimal first creeping-wave attenuation constant.

## 3. Place the ACTUAL unit-plane solution on this cylinder

Let u=p+s_ext, p(x)=exp(iK alpha.x), be the actual total field. Set
q=partial_nu u and w=q/K. By fact_id 51d952a7eaff5c6e,

    ||q||_(L2(boundary B))<=C K.                         (13)

The actual outgoing Green representation, with
G_K(x,y)=(i/4)H_0^(1)(K|x-y|), is

    s_ext(x)=-integral_boundary(B) G_K(x,y)q(y) ds_y.    (14)

For complex x=X(s)+omega t nu(s), t>0, use the square root with positive
imaginary part in (14). This defines the continuation s_c. To check the
branch, write v=X(s)-y. The supporting-plane property gives v.nu>=0,
and

    Im[(v+omega t nu).(v+omega t nu)]
       =sqrt(3)(t v.nu+t^2/2)>0.                        (15)

Thus the radicand has no zero on the contour. On every fixed closed
normal interval 0<b_0<=t<=b, its square root has an imaginary part
bounded below by a positive constant, uniformly in s,y and the allowed
similarities. The large-argument Hankel formula in this closed sector is
H_0^(1)(z)=(2/(pi z))^(1/2)exp(i(z-pi/4))(1+O(|z|^(-1))),
uniformly on closed subsectors of -pi<arg z<2pi as |z| tends to infinity.
Its derivative expansion has the same exponential and polynomial
order. These are NIST DLMF (10.17.5), (10.17.2), Section 10.17(ii);
here arg z lies in (0,pi/2) and |z| is bounded below by cK.
These formulas therefore give, for each fixed finite
derivative order a,

    sup_(b_0<=t<=b)|partial_(s,t)^a s_c|
        <=C_a K^(M_a)exp(-cK).                          (16)

Only the L2 bound (13) is used in this estimate. This is where outgoing
normalization and the COMPLETE actual source enter the construction.

The continuation satisfies P_K s_c=0: differentiate the holomorphic
kernel for t>0, and use the normal-coordinate metric to pull back its
Helmholtz equation. We justify both its exterior traces and the domain
membership needed below. Everything in this paragraph is qualitative
at a fixed K; no frequency-uniform derivative bound for q is used.
The physical solution on a smooth boundary with smooth incident data
has q smooth, by local boundary elliptic regularity.

Use arclength y=X(s+v) in a small chart. Write
D(s,v,r)=(X(s)+r nu(s)-X(s+v)).(X(s)+r nu(s)-X(s+v)).
At r=omega t its leading part is v^2+omega^2 t^2, and

    |v^2+omega^2 t^2|^2=v^4-v^2t^2+t^4
        >=(v^2+t^2)^2/4.

Taylor expansion gives D=v^2+r^2+O(|v|^3+|r|v^2);
the same lower separation holds after reducing this fixed chart.
There is also an explicit factorization that controls derivatives.
Analytic arclength coordinates exist for an analytic regular curve.
Set X_+(s)=X_1(s)+iX_2(s), X_-(s)=X_1(s)-iX_2(s)
and define nu_+,nu_- in the same way, extending these real-analytic
functions holomorphically locally. Each derivative X_+' and X_-'
is nonzero near the real chart. The analytic inverse function theorem
therefore gives two roots in v,

    v_+(s,r)= i r+O(r^2), v_-(s,r)=-i r+O(r^2),

after labelling them according to the tangent orientation, and

    D(s,v,r)=(v-v_+(s,r))(v-v_-(s,r)) c(s,v,r),

where c is analytic and nonzero near (v,r)=(0,0).
For r=omega t, the two roots approach the real v axis from opposite
half-planes and non-tangentially: their imaginary parts are
+/- t/2+O(t^2). The same half-plane labels hold for positive real r.
For each fixed K the local Hankel kernel has the form
a_K(D) log D+b_K(D), with a_K,b_K analytic at D=0 and
a_K(0)=-1/(4pi). This follows from the convergent J_0,Y_0 series
(DLMF10.2.2 and10.8.2). Factor log D into the two logarithms
log(v-v_+) and log(v-v_-) and the smooth log c, with branches
continued from real exterior r>0.

For completeness, these logarithmic integrals against smooth
compactly supported v amplitudes have smooth one-sided parameter
limits. After one differentiation their only singular pieces are
Cauchy integrals integral f(v)/(v-z) dv, with z=v_+ or v_-.
Higher z derivatives are moved to f by integration by parts in v.
To bound a Cauchy integral and take its limit, put x=Re z,
subtract f(x) times a cutoff equal to one near x, and use
|f(v)-f(x)|<=C|v-x|. The subtracted numerator gives an integrable
quotient and a limit; the constant-cutoff integral has the explicit
logarithmic endpoint limit in each half-plane. Apply the same
argument to the derivatives of f. The two boundary values are
therefore smooth, depend only on the half-plane of approach, and
are the real-exterior values. Amplitudes depending smoothly on s,r
are handled by the product rule. This argument applies to derivatives
through order two (indeed to every fixed order). The remainder of
the layer, away from v=0, is smooth by direct differentiation.
Consequently s_c belongs to H2 on the closed finite cylinder for
each fixed K and has exactly the physical exterior trace and
r-derivative. The flat singular normal kernel r/(v^2+r^2) has
integral pi for Re r>0; it gives the same jump as on real r>0.
The change r=omega t multiplies the normal derivative by omega.
Since the physical Dirichlet trace of p+s_ext is zero, we obtain

    (p_c+s_c)|_(t=0)=0,
    partial_t(p_c+s_c)|_(t=0)=omega q,                  (17)


exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/check-referenced-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
---
name: check-referenced-statements
description: Validate externally referenced theorems by querying arXiv theorem search first and Codex's built-in web search second. Use when a markdown proof cites statements from external papers.
---

# Check Referenced Statements

Validate every external-paper reference used in the proof.

## Input Contract

For each cited external theorem/lemma/definition:

- location where it is used,
- the full referenced statement text.

## Procedure

1. Query `search_arxiv_theorems` using the full referenced statement as `query`.
2. Inspect returned results and compare theorem text directly to the referenced statement in reasoning.
3. Expand the definitions and terminology appearing in the cited statement using the cited paper's context before deciding whether the theorem applies.
4. Check whether the same words in the current proof mean the same thing as they do in the cited paper. In mathematics, identical words can carry different definitions in different contexts. Distinguish similar-looking definitions: compare their exact formulas, notation, and quantifiers; do not collapse two just because the names or formulas look close.
5. Accept as matched and applicable only when both are true:
   - the result clearly corresponds to the cited statement,
   - the contextual definitions and hypotheses align with the current problem.
6. If the theorem exists but the current proof uses different definitions, hypotheses, ambient objects, or a subtly different defining formula, record a critical error for incorrect application.
7. If the proof uses the cited statement to derive further conclusions, verify that transition too: a hand-wavy specialization or instantiation is a `gap`; a logically invalid transition is a `critical_error`; if it deduces one property from another, compare their exact defining formulas before accepting.
8. If no match is found, use Codex's built-in web search with the same statement text.
9. If still not found, emit a critical error:
   - location: where the citation is used,
   - issue: referenced theorem appears non-existent or incorrectly cited.
10. When a step cites an internal `fact_id` (16 hex characters) rather than an external paper, apply the verifier contract's P3-supplement **chain check** (`agents/contracts/verifier.md`): read the cited fact from the project fact graph and, if its own statement carries an unproven conditional premise, record the inherited defect as a `critical_error`. Read and apply the wording from the contract; do not fork it here.
11. Keep each reference check in context for the synthesis step (you persist nothing —
   the verifier is stateless).

Do not rely on dedicated comparison utility code; perform comparison through careful reasoning.

## Output Contract

Produce one record per reference check, kept in context for synthesis:

```json
{
  "location": "Lemma 2",
  "referenced_statement": "Exact statement text",
  "context_expansion": "In the cited paper, 'regular' means regular with respect to the valuation topology.",
  "arxiv_match_found": false,
  "web_match_found": false,
  "critical_error": {
    "location": "Lemma 2",
    "issue": "Referenced external theorem was not found in arXiv search or Codex built-in web search."
  }
}
```

## Tools

- `search_arxiv_theorems`
- Codex's built-in web search

(Findings stay in context for synthesis — nothing is persisted.)

exec
/bin/bash -lc "sed -n '10,82p' ../fact_graph/facts/51d952a7eaff5c6e.md" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
## statement
Let m>=1 be an integer, and let B_1,...,B_m be a finite collection of
nonempty bounded strictly convex open subsets of R^2 whose complete
boundaries are real-analytic embedded
Jordan curves with everywhere positive curvature. Fix 0<s_0<=s_1<infinity
and 0<=Z<infinity. Let calC be the collection of all bodies

    B=s R B_j+z,
    1<=j<=m, s_0<=s<=s_1, R in SO(2), |z|<=Z.

For B in calC, K>0, and alpha in S^1, let u_(B,K,alpha) be the actual total
sound-soft field for the coefficient-one incident wave exp(iK alpha.x):
it solves (Delta+K^2)u=0 in R^2\closure(B), has zero trace on the entire
boundary, and u-exp(iK alpha.x) satisfies the outgoing Sommerfeld condition.
Let nu_B be the material-to-fluid normal and put

    w_(B,K,alpha)=K^(-1) partial_nu_B u_(B,K,alpha),
    W_(B,K,alpha)=(Re w_(B,K,alpha), Im w_(B,K,alpha))^T,
    h_B(a)=max_(x in closure(B)) a.x,
    Gamma_B(a,r)={x in boundary(B): h_B(a)-a.x<=r}.

All matrix inequalities below are inequalities of real symmetric quadratic
forms. The identity matrix of order two is I_2.

For every fixed r>0 there are constants c,C,M,K_0>0, depending only on the
finite reference list, s_0,s_1,Z and r, such that, for every B in calC,
K>=K_0 and alpha,a in S^1,

    integral_Gamma_B(a,r) W_(B,K,alpha) W_(B,K,alpha)^T ds
        >= c exp(-C K) I_2,                                      (1)
    integral_boundary(B) |w_(B,K,alpha)|^2 ds <= M.                 (2)

Moreover, fix a separation delta>0. For each reference boundary let
kappa_j(x)>0 denote its curvature, and define

    rho_* = s_0 min_(1<=j<=m) min_(x in boundary(B_j)) 1/kappa_j(x),
    r_delta=min(delta/4,rho_*/16).

Use the constants c,C,M,K_0 from (1)--(2) with r=r_delta, and set

    K_1=max(K_0,1),
    A=[C+1+max(0,log(8M/c))]/(6r_delta).

These constants depend only on the reference list, s_0,s_1,Z and delta.
Fix any original k>0 and d in S^1, any L>0 with kL>=K_1, and any
B_-,B_+ in calC satisfying

    h_(B_+)(a)-h_(B_-)(a)>=delta for every a in S^1.               (3)

Set D_L=L B_- and Omega_L=L B_+. For j in {D_L,Omega_L}, let
U_j(x)=exp(ik d.x)+s_j(x) be its independently solved total field:
(Delta+k^2)U_j=0 in R^2\closure(j), U_j=0 on boundary(j), and s_j
satisfies the outgoing two-dimensional Sommerfeld condition. Let nu_j
point from j into its exterior, and define

    q_j=partial_nu_j U_j, Q_j=(Re q_j,Im q_j)^T,
    P_j(tau,a)=integral_boundary(j)
                    exp(2tau a.x)(a.nu_j) Q_j Q_j^T ds.

Then

    P_Omega_L(tau,a)-P_D_L(tau,a)
      >=(c/4) k^2 L
           exp(2L tau(h_(B_+)(a)-r_delta)-CkL) I_2>0
       for every tau>=A k and every a in S^1.                    (4)

In (4), >0 means positive definite, simultaneously for every nonzero real
phase vector. The constants are independent of k,L, of the chosen members
of calC, of d, and of tau in this entire tail. No zero-weight equality is
assumed. No equality of full far fields is asserted. The additional
analyticity and convexity here restrict this auxiliary result only; they
are not added to the project's original target.


codex
The initial energy identities check out, and the cited collar result covers the stated family of obstacles. I’m checking the refined estimate that supplies the sharp Airy constant, where the coefficient is essential.

mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
web search: 
web search: site:dlmf.nist.gov/9.2 Airy equation w'' z w ...
web search: 
exec
/bin/bash -lc "sed -n '10,212p' ../fact_graph/facts/4a6b18fc73ef4082.md" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
## statement
Fix k>0 and d in the unit circle of R^2, and let e be its counterclockwise
quarter-turn. For real theta define the reference support functions and curves

    n(theta)=-cos(theta)d+sin(theta)e,
    T(theta)=sin(theta)d+cos(theta)e,
    h(theta)=1+(89/24)cos(theta)^4-(81/40)cos(theta)^6,
    p(theta)=-(5/3)sin(2theta)+(28/15)sin(4theta)+(9/5)sin(6theta),
    epsilon=1/1000, 0<delta<min(1/192,3epsilon/32),
    H_+=1+epsilon h, H_-=1+delta p,
    X_j=H_j n+H_j' T, rho_j=H_j+H_j'', j in {+,-}.

Let B_j be the bounded open interiors of X_j, with j=+ denoting the outer
reference body and j=- the inner one. A prime denotes theta differentiation.
Choose once any exact balanced sequence from fact_id459d8bd60c5aab79.
For every sufficiently large integer m it consists of K=K_m,
L=K/k, N=K^(1/3), E=log(2+K)/K, and real s_K>0,phi_K,psi_K, with

    A_+=Ls_K R_(phi_K)B_+, A_-=L R_(psi_K)B_-,
    |s_K-1|+|phi_K|+|psi_K|<=C_*E,
    |K_m-pi m/(161epsilon/60)|<=C_*log(2+pi m/(161epsilon/60)).

Here R_omega is counterclockwise spatial rotation, and C_* is a fixed
constant. The sequence is fixed before all weights, cones, compact intervals
and truncations below. It has closure(A_-) contained in A_+ and the exact
identities P_+(0,a)=P_-(0,a) for every unit a, with P defined below.
In laboratory normal angle write

    Y_+(theta)=s_K R_(phi_K)X_+(theta+phi_K),
    Y_-(theta)=R_(psi_K)X_-(theta+psi_K),
    Y_j'=rho_(K,j) T, r_+=1+epsilon, r_-=1.

Let U_j=exp(ik d.x)+s_j solve (Delta+k^2)U_j=0 in the complete exterior
of A_j, with zero trace on the complete boundary and s_j satisfying
the outgoing two-dimensional Sommerfeld condition. These are the independently
solved fields for the same coefficient-one plane wave. Let nu_j point from
A_j into its exterior, so nu_j(LY_j(theta))=n(theta).
Put q_j=partial_(nu_j)U_j, w_j(theta)=q_j(LY_j(theta))/k, and let
Q(q)=(Re q,Im q)^T. The full signed matrix is

    P_j(tau,a)=integral_(boundary A_j)
         exp(2tau a.x)(a.nu_j) Q(q_j)Q(q_j)^T ds,
    Pi_j(sigma,a)=P_j(sigma/L,a)/(k^2 L), tau,sigma>=0, |a|=1.

No incident phases are changed. For fixed finite Z>=0 and t>0, |z|<=Z, set

    sigma=tN,
    a_(tN,z)=sqrt(1-z^2/(tN)^2)d+(z/(tN))e.

The expression is used only for K large enough that tN>|z|.

Let Ai be the standard Airy function, normalized by
Ai(x)~x^(-1/4)exp(-2x^(3/2)/3)/(2sqrt(pi)) as real x tends to +infinity,
and satisfying Ai''(z)=z Ai(z). Put A(zeta)=Ai(exp(2pi i/3)zeta), and
let a_1>0 be the smallest positive number with Ai(-a_1)=0. Define

    alpha_1=a_1 exp(i pi/3), beta=Im alpha_1=sqrt(3)a_1/2,
    a_0=4pi exp(-i pi/3),
    Psi(u)=exp(-iu^3/3) integral_c exp(-i zeta u)/A(zeta) dzeta,
    F(u)=Psi(u)/a_0, f(u)=|F(u)|^2,
    J(p)=integral_R exp(-2pu) f(u) du, 0<p<beta,
    b_r=(r/2)^(1/3), p_r(t)=t r/b_r=2^(1/3)t r^(2/3), r>0,
    t_c(r)=beta b_r/r=beta/(2^(1/3)r^(2/3)).

For the contour c choose any fixed theta_c in (0,pi/6), travel from infinity
to zero on arg(zeta)=pi-theta_c, then from zero to infinity on the positive
real ray. The integral converges absolutely and has the outgoing Fourier
distribution as its real-line boundary value. This is the DGS07(5.3) contour.
The following real scalar retains BOTH glancing points and their signs:

    H_r(t,z)=(4/b_r) cosh(2rz) J'(p_r(t))
                   +(8z/t) sinh(2rz) J(p_r(t)).                 (1)

It is defined for 0<t<t_c(r). It is not an unsigned Gram.

All matrix inequalities below are inequalities of real quadratic forms and
I_2 is the real two by two identity. The following conclusions hold.

**A. Exact complete-source limit and its tightness interface.** Let I=[t_0,T] with
0<t_0<T<t_c(r_+). Define ell_j to be rescaled boundary arclength distance
to illumination {d.n<=0}, zero there and the shorter of the two shadow
distances to tangency on {d.n>0}. The following tightness condition is sufficient:

    lim_(R->infinity) limsup_(K->infinity) sup_(t in I, |z|<=Z)
       N^4 integral_(shadow, ell_j>R/N)
         exp(2tN a_(tN,z).Y_j)|a_(tN,z).n| |w_j|^2 ds_Y =0.    (T)

Here ds_Y=rho_(K,j)dtheta is rescaled arclength, and the condition is
required for both j. Under (T), uniformly on I x [-Z,Z],

    N^4 Pi_j(tN,a_(tN,z)) -> H_(r_j)(t,z) I_2,
    N^4 tr Pi_j -> 2H_(r_j), N^4 chi(Pi_j) ->0,                (2)
    chi(B)=B_11-B_22+2iB_12.

Conversely, uniform convergence of the complete traces to 2H_(r_j)
implies (T). Thus (T) is an exact missing source interface, not merely a
convenient sufficient assumption. The equivalence uses the actual algebraic
current expansion on the illuminated part and compact glancing charts.

An explicit sufficient replacement for (T) is the following hypothesis,
with constants gamma>0, 0<C<infinity and a finite real mu independent of K:

    integral_(boundary Y_j) exp(2gamma N ell_j)|w_j|^2 ds_Y
           <=C K^mu, j=+,-.                                  (W_gamma)

Under (W_gamma), (2) holds on every compact I contained in
(0,min(gamma,t_c(r_+))). Fact_id0cd40f0fda527b7d supplies (W_gamma),
with mu=7/3 and some gamma>0, for both actual rescaled bodies in this same
sequence: take the finite reference list B_+,B_- and the compact scale range
[1/2,2]. Consequently (2) holds unconditionally on each such compact I.
The conditional equivalence with (T) remains valid on every larger compact
interval below t_c(r_+). Both paths and their interference belong to the
complete current in these assertions.

**B. Actual first-pole barrier, independent of (W_gamma).** For j fixed,
every finite Z and the same459d sequence,

    inf_(|z|<=Z) lambda_min[N^4 Pi_j(t_c(r_j)N,a_(t_c(r_j)N,z))]
                    >=c_Z (log K)^2                          (3)

for all sufficiently large K, with c_Z>0. For each fixed t>t_c(r_j)
and each fixed A_*>0, for sufficiently large K,

    inf_(|z|<=Z) lambda_min[N^4 Pi_j(tN,a_(tN,z))]>=K^(A_*).    (4)

The threshold depends on A_*,t,Z. These are lower bounds for the complete
actual matrices, after bounding their entire negative signed portions.
They follow from actual logarithmic glancing strips, not a fixed-margin
creeping approximation. Consequently (2) cannot have a finite limit at or
above t_c(r_j). Also (W_gamma) is impossible with gamma>t_c(r_j), for
any fixed polynomial exponent mu. This gives a necessary ceiling on any
future improved actual-current estimate of that form.

**C. Exact scalar identities and rigorous sign scope.** For 0<p<beta,

    J(p)=(1/(8pi)) integral_R |A(x+ip)|^(-2) dx,              (5)
    J''(p)>0, (log J)''(p)>=2p.                              (6)

Writing w=rz, differentiation of (1) gives

    partial_r H_r(t,z)=4 cosh(2w)/(3r b_r p) times C(p,w),
    C(p,w)=2p^2 J''(p)+(10w tanh(2w)-1)pJ'(p)+12w^2 J(p),   (7)

where p=p_r(t). The all-r, all-z radius-monotonicity question is exactly
C(p,w)>0. It is NOT concluded here from J>0 or J''>0.

More precisely, put q(p)=pJ'(p)/J(p). For every real w, C(p,w)>0 if
-12<=q(p)<=0, or q(p)>=1/2, or if q(p)>=0 and p>32^(-1/3).
No assertion that these conditions cover every p in (0,beta) is made.

For every finite Z>=0 there are t_s(Z)>0 and c_s(Z)>0, independent of
epsilon when 1<=r<=2, such that

    partial_r[t^4 H_r(t,z)]>=c_s(Z),
    0<t<=t_s(Z), |z|<=Z, 1<=r<=2.                            (8)

In particular H_(1+epsilon)-H_1>=c_s(Z)epsilon t^(-4) there.
This follows by differentiating the exact profile and is separate from
an absolute two-body GO error bound. Quantitatively,

    t^4 H_r(t,z)=2F_r(z)+O_Z(t^3 log(2+1/t)),
    partial_r[t^4 H_r(t,z)]=2partial_r F_r(z)
                                   +O_Z(t^3 log(2+1/t)),       (9)
    F_r(z)=z sinh(2rz)/(2r^2)-3cosh(2rz)/(4r^3).

The estimates are uniform on 1<=r<=2. Near t_c(r_+) from below the
canonical difference H_(r_+)-H_1 is also uniformly positive for bounded z,
and tends to +infinity. This is a statement about the canonical profile;
it transfers to actual matrices only on intervals where (T) is established.

Neither positivity throughout 0<t<t_c(r_+), nor (T) throughout that
interval, is established. An earlier nonlocal shadow-action onset is not
excluded. The original fixed-plane-wave uniqueness problem remains open.

**D. Formal curvature action and a conditional consumer.** Put
lambda=beta/2^(1/3), R=1+epsilon. On either oriented shadow path of either
reference body, parametrize the normal angle from its starting tangency
toward the other tangency by v in [0,pi]. Let rho(v) be its curvature radius,
and define X_d(v)=integral_0^v rho(u)cos(u)du and
S(v)=integral_0^v rho(u)^(1/3)du. Then

    inf {lambda S(v)/X_d(v): both bodies, both paths,
                                 0<v<pi, X_d(v)>0}=t_c(R).

The infimum is approached at an outer tangency. For every fixed positive v
with X_d(v)>0, lambda S(v)>t_c(R)X_d(v). For the actual rescaled radii,
the corresponding ratio uses X_d(v)=d.[Y(v)-Y(0)] and its infimum is
t_c(R)+O(E), with no sequence reselection.

For each actual body and each shadow point let Gamma_(K,j) be lambda times
the smaller of the two integrals integral rho_(K,j)^(-2/3)ds_Y along the
shadow paths from the two actual tangencies to that point. Put Gamma_(K,j)=0
on illumination. Suppose, additionally, that for every fixed eta in (0,1)
there are C_eta and finite mu_eta, independent of K, such that

    integral exp(2(1-eta)N Gamma_(K,j)) |w_j|^2 ds_Y
                                      <=C_eta K^(mu_eta), j=+,-.   (W_action)

Then (T), and hence (2), hold on every compact I contained in (0,t_c(R)).
This paragraph is conditional on (W_action). The preceding action geometry
is not an asymptotic or an upper estimate for the actual currents, and
(W_action) is not asserted as an unconditional conclusion.


exec
/bin/bash -lc "sed -n '10,151p' ../fact_graph/facts/459d8bd60c5aab79.md" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
## statement
Fix (k>0) and a unit vector (d\in\mathbb R^2), and let (e) be its
counterclockwise quarter-turn. For real θ put

    C=cos(θ), Y=sin(θ),
    n(θ)=-C d+Y e, t(θ)=Y d+C e,
    h(θ)=1+(89/24)C^4-(81/40)C^6,
    p(θ)=-(5/3)sin(2θ)+(28/15)sin(4θ)+(9/5)sin(6θ),
    ε=1/1000, H_+=1+εh, H_-=1+δp,
    X_j=H_j n+H_j' t, ρ_j=H_j+H_j'', j=+,-.

Choose any fixed (0<\delta<\min(1/192,3\epsilon/32)). The curves (X_j)
are analytic embedded Jordan curves of positive curvature. Denote their
bounded open interiors by (B_j); these are strictly convex bodies.

Set (H_0=H_+(0)-H_-(0)=161\epsilon/60>0). There are constants
(C_*>0) and an integer (m_0>=1) such that for every integer (m>=m_0)
there is a real (K_m>0). Write

    K_m^0=πm/H_0, L_m=K_m/k,

and, for this member of the family, suppress the index m and write

    K=K_m, L=L_m,

    E_K=log(2+K)/K.

There are real (s_K>0,\phi_K,\psi_K) such that, with (R_\omega)
the counterclockwise spatial rotation by ω,

    D_L=L R_(ψ_K) B_-,
    Ω_L=Ls_K R_(φ_K) B_+,
    |K_m-K_m^0| <= C_* log(2+K_m^0),
    |s_K-1|+|φ_K|+|ψ_K| <= C_* E_K.                         (1)

and (\overline{D_L}\subset\Omega_L). The constants and thresholds in
(1)--(5) depend only on the two fixed bodies and k, not on m or a
preassigned weight interval. For each body A occurring here, let
(U_A=e^{ikd\cdot x}+s_A) be its independently solved total field:
(\Delta+k^2)U_A=0 on (\mathbb R^2\setminus\overline A),
(U_A|_{\partial A}=0), and (s_A) satisfies the two-dimensional outgoing
Sommerfeld condition. Put

    q_A=∂_(ν_A)U_A, Q_A=(Re q_A,Im q_A)^T,
    F_A(v)=lim_(r->infinity) sqrt(r) exp(-ikr) s_A(rv), v in S^1,
    P_A(τ,a)=∫_(∂A) exp(2τ a·x)(a·ν_A) Q_A Q_A^T ds.

Here ds is positive arclength, the normal points from A into its exterior,
and P_A is defined for (τ>=0) and (a\in\mathbb S^1). Then

    P_(Ω_L)(0,a)=P_(D_L)(0,a) for every unit a.             (2)

The family is selected at this unbounded sequence of physical sizes;
existence at every prescribed real L is not asserted. The physical
frequency remains the original k throughout. No continuity of the
chosen roots is asserted or needed.

Parametrize the rescaled actual walls in laboratory normal angle by

    Y_-(θ)=R_(ψ_K)X_-(θ+ψ_K),
    Y_+(θ)=s_K R_(φ_K)X_+(θ+φ_K),
    ρ_(K,-)(θ)=ρ_-(θ+ψ_K),
    ρ_(K,+)(θ)=s_Kρ_+(θ+φ_K).

The physical walls are (LY_j), and (Y_j'=\rho_{K,j}t). Let

    θ_+=π/2, θ_-=-π/2, r_+=1+ε, r_-=1,

where the subscript on θ denotes the upper/lower glancing point and the
subscript on r denotes the outer/inner body. For both glancing points,

    d·Y_+(θ_±)=O(E_K^3),
    d·Y_-(θ_±)=O(E_K^2),
    Y_j(θ_±)=X_j(θ_±)+O(E_K),
    ρ_(K,j)(θ_±)=r_j+O(E_K).                          (3)

More explicitly, the two vertical separations

    e·[Y_+(θ_+)-Y_-(θ_+)], e·[Y_-(θ_-)-Y_+(θ_-)]

are each

    ε+O(E_K) >= ε/2,                                    (4)

and the outer-minus-inner radius difference at either glancing point is

    ε+O(E_K) >= ε/2.                                    (5)

Every fixed finite jet of the rescaled support functions converges to
the corresponding reference jet at rate O(E_K). Thus the positions and
radii entering the glancing scaling are quantitatively controlled after
exact physical balancing.

There is also a statement for the **actual complex currents**, not only
the geometry. Define

    w_(K,+)(θ)=q_(Ω_L)(LY_+(θ))/k,
    w_(K,-)(θ)=q_(D_L)(LY_-(θ))/k,
    w_(K,j)^0(θ)=q_(LB_j)(LX_j(θ))/k.

For each fixed (U>0), there is a constant C_U and a threshold, also
allowed to depend on U, such that uniformly for (j=+,-), for either θ_±, and
for (|u|\le U), with θ=θ_±+uK^(-1/3),

    |K^(1/3)[w_(K,j)(θ)-w_(K,j)^0(θ)]|
      <= C_U [K^(2/3)E_K+K E_K^2+K^(-2/3)] = o(1).          (6)

The phases in (6) are the original coefficient-one physical phases;
no independent phase normalization of either field is made.

Finally fix a nonnegative, nonzero smooth compactly supported real
function χ on ℝ, and (T>0). For (0\le t_0\le T), put

    σ=t_0 K^(1/3), τ=σ/L.

At either glancing point of either actual body define the positive local
matrix

    G_(K,j,±)(t_0,a)
      = K/(k^2 L) ∫_ℝ χ(K^(1/3)(θ-θ_±))
          exp(2σ a·[Y_j(θ)-Y_j(θ_±)])
          Q_(A_j)(LY_j(θ)) Q_(A_j)(LY_j(θ))^T
          Lρ_(K,j)(θ) dθ,                            (7)

where (A_+=\Omega_L,A_-=D_L), and the integral is taken in the local
normal-angle chart containing the support of the cutoff. There is a
continuous positive function γ_(j,±):[0,T] x S^1 -> (0,infinity),
specified in the proof and allowed to depend on χ,
such that, uniformly for (0\le t_0\le T) and unit a,

    G_(K,j,±)(t_0,a) -> γ_(j,±)(t_0,a) I_2,
    λ_min(G_(K,j,±)(t_0,a)) >= c_(χ,T)>0              (8)

for all sufficiently large K=K_m. Here I_2 is the real 2 by 2 identity
matrix; convergence is in matrix operator norm. The threshold and
c_(χ,T)>0 may also depend on χ and T. This controls the smallest real-phase
eigenvalue on shrinking glancing arcs of the exactly balanced family.
The integrand in (7) does **not** contain the signed pressure factor
(a\cdot\nu). Consequently (8) is not a positivity theorem for the
complete pressure difference.

## proof

web search: https://dlmf.nist.gov/9.9
codex
The refined real estimate retains the second curvature-potential term, and the Airy inequality gives the stated constant with a fixed eta margin. The DLMF formulas also match the proof’s normalization. Next I’m checking the actual-field cutoffs and the cited implication from (A) to (B).

exec
/bin/bash -lc "sed -n '350,425p' ../fact_graph/facts/0cd40f0fda527b7d.md" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:

where p_c=exp(iK alpha.(X+omega t nu)). In particular,

    |p_c|=exp[-(sqrt(3)/2)K t(alpha.nu)].                (18)

No remote source is introduced and no plane-wave limit is taken.

Choose smooth normal cutoffs zeta and eta_1 equal to one near t=0 and
zero near t=b, with their derivatives supported a fixed positive
distance from both ends. Let eta_0(t)=eta_base(Kt), where eta_base is
one near zero and zero for its argument>=2. Choose a smooth chi_N(s)
which is zero on illumination and on shadow ell<=1/N, one on shadow
ell>=2/N, and satisfies |chi_N^(a)|<=C_a N^a for a<=2.
It is smooth because its transition lies only in the two monotone
tangency charts; it is constant near the midpoint cusp of ell.

Set

    eta(s,t)=(1-chi_N(s))eta_0(t)+chi_N(s)eta_1(t),
    U_c=zeta(t)s_c+eta(s,t)p_c.                          (19)

For each fixed K this construction gives U_c in H2 with zero
Dirichlet traces at both ends. Its derivative at zero is omega q.
All normal cutoffs equal one in a neighborhood of zero, so their
normal derivatives vanish there; the two coefficients of p_c sum
to one there. Its exact equation is

    P_K U_c=f_K=[P_K,zeta]s_c+[P_K,eta]p_c.              (20)

The full commutator for any scalar cutoff beta is

    [P_K,beta]v =
      -omega^(-2)[2 beta_t v_t+(beta_tt+A^(-1)A_t beta_t)v]
      -2 A^(-2) beta_s v_s
      -A^(-1)partial_s(A^(-1)beta_s)v.

There is no mixed s,t second derivative in P_K. For beta=eta,
eta_s=chi_N'(eta_1-eta_0) and
eta_ss=chi_N''(eta_1-eta_0); the normal derivatives of eta are
(1-chi_N) times those of eta_0 plus chi_N times those of eta_1.
Thus the following four classes exhaust the exact residual,
including all coefficient derivatives and cutoff products.

* The first term has weighted L2 norm smaller than every inverse power
  of K by (16), since sup Phi=O(N).
* The eta_0 normal-cutoff terms have t-support O(1/K). Wherever
  1-chi_N is nonzero, ell<=2/N or the point is illuminated. The
  exponential weight is bounded there by (8). Formula (18) is bounded
  for t<=2/K, and derivatives of p_c of order a cost at most C_a K^a.
  The resulting L2 bound is C K^2 K^(-1/2)=C K^(3/2).
* Terms with s-derivatives of chi_N have ell in [1/N,2/N], where the
  weight is bounded and alpha.nu>=0, so |p_c|<=1. Their pointwise
  bound is C(NK+N^2), and their s-support has length O(1/N).
  Their L2 norm is at most C K^(7/6).
* Normal derivatives of eta_1 are supported at fixed positive t and
  in shadow. Uniform convexity gives alpha.nu>=c ell throughout
  shadow: in normal angle this is sin v>=2min(v,pi-v)/pi, and
  arclength and angle are uniformly comparable. Thus (18), even after
  multiplication by exp(Phi), is at most
  C exp[-(cK-gamma N)ell]. Since chi_N is supported at ell>=1/N,
  these terms are exponentially small in K^(2/3), times a polynomial.

These four bounds prove

    ||exp(Phi)f_K||_2<=C K^(3/2).                        (21)

Equations (12),(17),(19),(21) and the H2 normal-trace estimate give

    ||exp(Phi)q||_(L2(boundary B))
        <=C ||exp(Phi)U_c||_(H2)
        <=C K^(13/6).

Divide by K and use (8) to replace ell_N by ell. This proves (S).
The proof uses only the original coefficient-one wave, the actual
source (14), and exact PDE correction. All constants above are uniform
in alpha: tangency cutoffs use the normal angle, the reference

exec
/bin/bash -lc "sed -n '558,634p' ../fact_graph/facts/4a6b18fc73ef4082.md" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
## 4. Complete tails and the precise conditional transfer

Fix I=[t_0,T] as in A. On the illuminated side put v=-u/N>=0.
Near either endpoint,

    exp(2tN a.Y)<=C_Z exp(-c t_0 N v),
    |a.n|<=C_Z(v+N^(-1)), |V|<=C(v+N^(-1)+K^(-1)).

After multiplication by N^4 the illuminated integrals outside
|u|<=R have a common bound tending to zero as R->infinity. For example
a constant times integral_R^infinity (1+v)^3 exp(-c t_0 v)dv
works after the scaled change of variable. The compact illuminated
remainder is O(N^4 exp(-cN)). These estimates bound trace and chi.
The small shadow portion where a.n<0 is contained in |u|<=C_Z/t_0.
It is controlled by the same local expansion.

Condition(T) now controls the rest of both shadow arcs absolutely.
First take K->infinity on fixed scaled intervals by Section3, then
R->infinity. The Fock tail is integrable uniformly for t<=T<t_c(r_+)
by (11). This proves (2).

For necessity, take R>C_Z/t_0, with the constant enlarged to account
for the bounded radii. On the shadow portion ell>R/N one has a.n>0
for all sufficiently large K. Its absolute trace tail is its signed
trace tail. Subtract the compact glancing contributions and the
illuminated contributions from the asserted complete trace limit.
The first converge by Section3 and the illuminated tails vanish as just
proved. The remaining limiting nonnegative trace tail is exactly the
tail of the integrable function (18). It tends uniformly to zero as
R->infinity. This proves(T), including uniformity.

To prove that(W_gamma) suffices, choose T<gamma and
T<t_c(r_+). On shadow, the arclength inequality from its nearer
tangency and459d's glancing positions give

    exp(2tN a.Y)<=C_Z exp(2TN ell).                        (20)

For ell>DlogK/N the complete actual tail is bounded, after multiplication
by N^4 and using |a.n|<=1, by

    C_Z K^(mu+4/3-2(gamma-T)D).                           (21)

Choose D once so that the exponent is <-2. On the remaining logarithmic
strip use a sufficiently long finite expansion(10). To spell out the
squared-error transfer, use the positive measure
dmu_K=N^4 exp(2tN a.Y)|a.n|ds_Y on that strip. Its total mass is at
most C N^2(logK)^2 K^(2TD). Thus an additive O(K^(-M)) source error
has squared L2(dmu_K) norm bounded by
C K^(2/3-2M+2TD)(logK)^2. Choose M after D to make this o(1).
The retained leading amplitude has uniformly bounded L2(dmu_K) norm
by the strict subcritical margin. The cross term is bounded by twice
the product of these two L2 norms and tends to zero. The inequality
|V^2-W^2|<=|V-W|(|V|+|W|) controls the complex square as well.
The leading term has the limiting profile(15). Each higher term has an
extra negative power of K times a fixed polynomial in logK. The geometric
errors are bounded by a constant times

    (logK)^B [N^(-1)+E+NE^2],                             (22)

after multiplication by N^4 and integration; B is fixed by the chosen
truncation. On shadow, the strict inequality T<t_c(r_+) leaves an
integrable exponential margin. On illumination the strict t_0>0 does
the same. A source remainder of arbitrarily high algebraic order can
therefore be selected to dominate every fixed weight loss on this
logarithmic strip. Phase integration by parts costs at most another
fixed polynomial in logK divided by N^2. Equations(21)--(22) tend to
zero. This gives a quantitative error modulus on every compact I.

For the unconditional conclusion apply fact_id0cd40f0fda527b7d to the
finite reference list B_+,B_- and compact scales [1/2,2], with rotations
in SO(2) and zero translation. For sufficiently large K the actual
rescaled bodies Y_-,Y_+ belong to this class, and its normalized current
is exactly w_j=q_j/k by physical scaling. The predecessor therefore
gives(W_gamma) with one gamma>0 and mu=7/3 for both full currents.
This proves the actual profile limit precisely on the stated compact
intervals below min(gamma,t_c(r_+)). It supplies no sharp action rate.


exec
/bin/bash -lc "sed -n '847,964p' ../fact_graph/facts/4a6b18fc73ef4082.md" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
## 8. The exact first formal action threshold of these reference bodies

This section is a geometric calculation for the specified first-mode
action. It does not assert a sharp actual-current formula. Set
lambda=beta/2^(1/3). For a shadow path starting at either tangency and
parametrized by its positive shadow angle v in [0,pi], let rho(v) be the
reference radius and define

    X_d(v)=integral_0^v rho(u)cos(u)du,
    S(v)=integral_0^v rho(u)^(1/3)du,
    A_t(v)=t X_d(v)-lambda S(v).                         (31)

For these reference bodies X_d is exactly d.X, since its tangency
value is zero. S=int rho^(-2/3)ds is the first-mode action along that
oriented path. At v=pi the other tangency has X_d=0. Both paths to
every shadow point are covered by v in [0,pi].

For the outer body write R=1+epsilon. On 0<=v<=pi/2 its radius is

    rho_+(v)=R+epsilon sin(v)^2
        [89/2-(931/8)sin(v)^2+(567/8)sin(v)^4]
             <=R+(89/2)epsilon sin(v)^2.

The inequality holds because the sum of the last two terms in the
bracket is nonpositive for sin(v)^2 in [0,1]. Since
(89/2)epsilon/R<3/4 and (1-x)^(-3/4)>=1+3x/4 for 0<=x<1,

    rho_+(v)^(2/3)cos(v)<=R^(2/3),                       (32)

strictly for 0<v<pi/2. For v>=pi/2 the inequality
rho^(1/3)>=R^(-2/3)rho cos(v) holds simply because its right side is
nonpositive. Integrating proves lambda S(v)>=t_c(R)X_d(v),
strictly at every v>0 with X_d(v)>0.

For the inner body, on either path rho_-(0)=1. From
rho_-=1+delta[5sin(2theta)-28sin(4theta)-63sin(6theta)] one has
|partial_v rho_-|<=500delta. Hence for 0<=v<=pi/2,
rho_-(v)<=1+500delta v. The inequalities log(1+x)<=x for x>=0
and log cos(v)<=-v^2/2 give

    log[rho_-(v)^(2/3)cos(v)]
       <=(1000delta/3)v-v^2/2<=500000delta^2/9
       <=500000epsilon^2/1024 < (2/3)log(1+epsilon).       (33)

The last strict inequality uses epsilon=1/1000 and
log(1+epsilon)>=epsilon/(1+epsilon):
500000epsilon^2/1024=0.00048828125 is smaller than
2epsilon/[3(1+epsilon)]. No approximation to a root is needed.
Thus (32), with a strict margin, also holds for the inner radius, and
the integration argument applies to both inner shadow paths.

Consequently the first zero of a NONTRIVIAL formal action maximum,
among both reference bodies and both paths, is exactly t_c(R): all
A_t(v)<0 for v>0 and t<=t_c(R), while for t>t_c(R) the outer action
is positive at sufficiently small v>0 because

    X_d(v)=Rv+O(v^3), S(v)=R^(1/3)v+O(v^3).

The infimum lambda S/X_d is attained as a tangency limit, not at a
fixed shadow point. The notation at t=t_c(R) means zero limiting
action at tangency; every fixed positive-v action remains negative.

The exact459d perturbations do not create a limiting earlier threshold.
Their radii and a fixed number of derivatives differ by O(E). On either
shadow path the changes in X_d-X_d(0) and S are O(Ev). On [0,pi/2]
the derivative integral defining X_d is uniformly comparable to v;
on later parts where X_d is small the ratio S/X_d is large. Thus the
infimum ratio changes by O(E), with its limit t_c(R). The tangency
displacements themselves are O(E^2), and their weighted contribution
N O(E^2) tends to zero. This addresses the SAME sequence, without
reselecting a weight-dependent balance root.

This proves the formal action geometry supporting the first-pole
threshold. It does not prove that the actual complete current has that
action or its error estimate. In particular it cannot discharge(T).

## 9. Source scope and the sharp-action conditional consumer

There are three distinct thresholds. The actual hypothesis(W_gamma)
supplies a complete-source limit for T<gamma. The canonical local profile
has first pole t_c(r_+). Section5 proves an actual failure of finite
N^4 scaling at and beyond that local threshold, without(W_gamma).
Section8 excludes an earlier maximum for the SPECIFIED formal first-mode
actions of these reference bodies, with an O(E) threshold change under
the exact perturbations. Additional actual-source control is required to
transfer that geometric calculation; convergence of a local bilateral
integral alone does not supply such control.

The missing source assertion can be specified without asking for a lower
two-path formula. On each actual shadow let Gamma_K be lambda times the
smaller of the two curvature actions int rho_(K,j)^(-2/3)ds from its
actual tangencies, and put Gamma_K=0 in illumination. A sufficient sharp
upper interface is: for every fixed eta in (0,1), there are C_eta and
a finite mu_eta with

    integral exp(2(1-eta)N Gamma_K)|w_j|^2 ds_Y
                       <=C_eta K^(mu_eta).                (W_action)

For T<t_c(R), choose eta with 1-eta>T/t_c(R). Section8 and the
O(E) perturbation bounds give
(1-eta)Gamma_K-T d.Y_j>=c_T ell_j-O(E^2), with c_T>0.
Indeed Gamma_K>=c ell_j, and d.Y_j is at most
Gamma_K/(t_c(R)-O(E))+O(E^2). The logarithmic matching argument of
Section4 then applies, proving(T) on every compact subcritical interval.
No lower two-path formula or differentiated exponential error is needed.
No such sharp normalized upper theorem is an accepted input here. The actual
weighted tightness threshold therefore remains unknown between the
available positive gamma from fact_id0cd40f0fda527b7d and the proved
first-pole ceiling.

The proof uses no numerical samples. It uses no three-dimensional
creeping-current formula, no finite-source-to-plane AppendixA.2 limit,
and no all-middle sign assertion. Its native predecessors are exactly
459d8bd60c5aab79 and0cd40f0fda527b7d. The complete first-pole barrier
is an individual-body result and supplies no comparison of two divergent
matrices above their thresholds. All statements keep the original
coefficient-one fields and the sequence selected before every weight.


exec
/bin/bash -lc "sed -n '152,212p' ../fact_graph/facts/459d8bd60c5aab79.md" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
### A. Exact geometry and the nondegenerate limiting map

Differentiation gives

    f_h=h+h''=1+(89/2)C^2-(931/8)C^4+(567/8)C^6,
    f_p=p+p''=5sin(2θ)-28sin(4θ)-63sin(6θ),
    p=(32/15)Y C^3(27C^2-20).

The bounds (h\ge1, |p|\le16/3, |f_p|\le96,
|f_h|\le931/4) give positive radii and a support gap exceeding ε/2.
For any θ_0,

    d/dθ [n(θ_0)·(X_j(θ)-X_j(θ_0))]
      =-ρ_j(θ) sin(θ-θ_0).

The expression decreases strictly on the following half-circle and
increases strictly back to zero on the next half-circle. Hence it is
strictly negative for θ not equal to θ_0 modulo 2π. Since
X_j'=ρ_j t never vanishes, and equality of two parametrized points
would contradict that strict support inequality, the curve is regular
and embedded. Its outward normals run once around the circle and every
tangent is a strict support line; its bounded interior is strictly
convex. Its radius of curvature is ρ_j>0.
The curves are analytic and π-periodic in support, so their bodies are
centrally symmetric. Strict support ordering proves strict containment.

Let (I=[-\pi/2,\pi/2]) and, for a rotated reference body, define

    g_j(ω)=∫_I ρ_j(θ+ω)C^3 dθ,
    ℓ_j(ω)=∫_I ρ_j(θ+ω)Y C^2 dθ,
    W_j(ω)=∫_I ρ_j(θ+ω)C dθ.

At ω=0 the values are

    g_+=g_-=4/3, ℓ_+=ℓ_-=0,
    W_+=2(1+ε), W_-=2,
    ρ_+(0)=ρ_-(0)=1,
    ρ_+'(0)=0, ρ_-'(0)=-480δ.                         (9)

For the even deformation use the integrals of C,C^3,C^5,C^7,C^9,
which are 2,4/3,16/15,32/35,256/315. For the odd deformation the
longitudinal and width variations vanish by parity. The three transverse
integrals for sin(2θ), sin(4θ), sin(6θ) are
8/15,16/105,-8/315; multiplying by 5,-28,-63 gives zero.
The front derivatives in (9) follow by differentiating f_p.

Integration by parts, whose endpoint terms vanish because C=0, gives

    g_j'=3ℓ_j, ℓ_j'=2W_j-3g_j.

For (z=(s,\phi,\psi)) set

    G(z)=(s g_+(φ)-g_-(ψ),
          s ℓ_+(φ)-ℓ_-(ψ),
          s ρ_+(φ)-ρ_-(ψ)).

Then (G(1,0,0)=0), and its derivative there is

    [[4/3,0,0],[0,4ε,0],[1,0,480δ]],
    det DG=2560εδ>0.                                   (10)


codex
The cutoff estimates account for all residual terms and give the claimed K^(7/3) bound. The cited consumer matches the scaled currents, both action paths, and the measure in (B). I’m finishing the citation-chain and statement checks before writing the verdict.

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/synthesize-verification-report/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
---
name: synthesize-verification-report
description: Aggregate all detected errors and gaps into the final verification report, apply strict accept/reject logic, and produce repair hints when rejected.
---

# Synthesize Verification Report

Produce the final verification output JSON and verdict.

## Input Contract

Aggregate all findings you produced earlier in this verification session — the
per-item records from the sequential check and the reference check, held in
context. Each issue must include `location` and `issue`.

## Procedure

1. Collect all critical errors and all gaps from previous checks.
2. Build a complete `verification_report` object with:
   - `summary`
   - `critical_errors`
   - `gaps`
3. Apply strict verdict rule:
   - `correct` iff `critical_errors=[]` and `gaps=[]`.
   - otherwise `wrong`.
4. If verdict is `wrong`, produce concrete non-empty `repair_hints`.
5. Self-check the JSON against its schema before emitting — do this by reasoning, not by calling a tool:
   - `verdict` is exactly `"correct"` or `"wrong"`,
   - `repair_hints` is non-empty **iff** `verdict == "wrong"` (empty string when `"correct"`),
   - every entry of `critical_errors` and `gaps` has both `location` and `issue`,
   - the verdict is consistent with the rule in step 3 (any critical error or gap forces `"wrong"`).
   If the self-check fails, correct the object before continuing.
6. Write the final JSON to the run's result file and emit it as your final message.
   Use the exact absolute output path supplied in the launch prompt
   (by default `runs/{run_id}/verification.json` in the verifier home).
   The verify service reads this file
   back and returns it verbatim as the HTTP `/verify` response; you invoke no MCP
   tool to persist it. Stop only after the file is written and the same JSON is
   your final message.

## Output Contract

Final output JSON:

```json
{
  "verification_report": {
    "summary": "string",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
```

If there is any error or gap, verdict must be `"wrong"` and `repair_hints` must be non-empty.

## Tools

- None — you build, self-check, and write the report by reasoning. The final JSON
  is written to the output path supplied in the launch prompt; the verify service returns it
  as the `/verify` response.

(The verdict is the verifier's only output — no memory is written; the worker does
all writing to global memory and the fact graph.)

exec
/bin/bash -lc "sed -n '462,507p' ../fact_graph/facts/4a6b18fc73ef4082.md" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
### 2.4. Fixed logarithmic strips and the global algebraic bound

On each actual wall459d gives radius and all needed source-parameter jet
changes O(E), with frequency and incidence obtained by exact similarity
on the fixed reference bodies. For |u|<=DlogK, D fixed,

    N Zeta(u/N)=-b_r u+O(E|u|+u^2/N),
    b_00(u/N)=-2i/(a_0 b_r)+O(E+|u|/N).

For u>=u_0 large the first-pole term(11) is nonzero and has modulus
comparable to exp(-beta b_r u). Its logarithmic derivative and every
fixed higher derivative divided by itself grow at most polynomially
in u. Hence changes of the argument give relative errors
O((E+N^(-1))(logK)^C), and each retained (l,m)!=(0,0) term has an
extra K^(-2l/3-m) times a fixed polynomial in logK. For the additive
remainder in(10), choose M>1/3+beta b_r D+1, enlarging it for the
finitely many other fixed losses if necessary. Then N R divided by
the first-pole size is o(1), uniformly on [u_0,DlogK]. All choices
are made before K grows; the physical sequence never changes.

Consequently the actual envelope relative to the full canonical A_r
is 1+o(1) on that strip, with the same bound for the squared modulus
and complex square. Replacing A_r by the first pole introduces the
additional O(exp(-eta b_r u_0)) error. This is uniformly small for
large fixed u_0, but is not falsely declared o_K(1). On compact u
sets convergence is additive, so no division by a possibly zero current
is made. These conclusions follow from the complete-current expansion;
a second propagation path is included in its actual remainder.

We also need a low-order global consequence of the same input, already
derived in the proof of fact_id459d8bd60c5aab79. For clarity its derivation
is repeated as an internal estimate. Retain l=0,1 and m=0 in DGS's
normalized global expansion. The l=1 term and remainder are O(K^(-1)).
The differentiated illuminated/shadow asymptotics give
|Psi(y)-a_0 max(y,0)|<=C(1+|y|)^(-2). Since Zeta has simple glancing
zeros and a_0 b_00 Zeta=2i alpha.nu on illumination, this proves

    |V-V_GO|<=C[K^(-1)+N^(-1)(1+N ell_g)^(-2)],
    V_GO=2i min(alpha.nu,0), |V|<=C,                       (16)

where ell_g is arclength distance to the nearer tangency on either side.
The constants are uniform for the similarities and incidences at issue.
This algebraic estimate does not supply an exponentially weighted
full-shadow estimate. The latter is supplied, at a possibly small rate,
by the separate accepted predecessor0cd40f0fda527b7d.


exec
/bin/bash -lc 'rg --files runs/20261021T172749Z_4978ab4ee492 .agents/skills' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
runs/20261021T172749Z_4978ab4ee492/log.md
.agents/skills/check-referenced-statements/SKILL.md
.agents/skills/synthesize-verification-report/SKILL.md
.agents/skills/verify-sequential-statements/SKILL.md

apply patch
patch: completed
/home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier/runs/20261021T172749Z_4978ab4ee492/verification.json
diff --git a/runtime/projects/sff2d-connected/verifier/runs/20261021T172749Z_4978ab4ee492/verification.json b/runtime/projects/sff2d-connected/verifier/runs/20261021T172749Z_4978ab4ee492/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..4df4f589a506670ae6f0867c452cde79b4d35f03
--- /dev/null
+++ b/runtime/projects/sff2d-connected/verifier/runs/20261021T172749Z_4978ab4ee492/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the complete proof sequentially. The conjugated integration identity retains the complex density and all drift terms. The coarse estimates close without assuming the desired inverse, and the real multiplier calculation establishes (13), supplying the second curvature-potential term needed for the sharp constant. The ground-state proof of (16) is valid; its external inputs match [DLMF 9.2.1](https://dlmf.nist.gov/9.2.E1), [DLMF 9.9(i)](https://dlmf.nist.gov/9.9.i), and [DLMF 9.7.5](https://dlmf.nist.gov/9.7.E5), checked after the required arXiv theorem search. The collar-width and frequency choices preserve a positive eta margin, and (18)–(21) follow with the stated uniformity. Action-coordinate smoothing preserves the slope bound and changes the exponent by a bounded amount. The actual outgoing-layer construction and current bound are supported by facts 0cd40f0fda527b7d and 51d952a7eaff5c6e; the four residual estimates exhaust the commutator and give the claimed exponent 7/3 in (A). Facts 459d8bd60c5aab79 and 4a6b18fc73ef4082 match the reference geometry, preselected sequence, currents, and normalization. The physical scaling is correct, and (A) discharges the latter fact's explicit W_action premise, establishing (B) through its logarithmic-strip and remote-tail argument. Both action paths remain included. The final model calculations and scope restrictions are consistent. The statement is self-contained through its explicit definitions and cited predecessor statements; no prohibited justification or inherited unproven premise was found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

diff --git a/runtime/projects/sff2d-connected/verifier/runs/20261021T172749Z_4978ab4ee492/verification.json b/runtime/projects/sff2d-connected/verifier/runs/20261021T172749Z_4978ab4ee492/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..4df4f589a506670ae6f0867c452cde79b4d35f03
--- /dev/null
+++ b/runtime/projects/sff2d-connected/verifier/runs/20261021T172749Z_4978ab4ee492/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the complete proof sequentially. The conjugated integration identity retains the complex density and all drift terms. The coarse estimates close without assuming the desired inverse, and the real multiplier calculation establishes (13), supplying the second curvature-potential term needed for the sharp constant. The ground-state proof of (16) is valid; its external inputs match [DLMF 9.2.1](https://dlmf.nist.gov/9.2.E1), [DLMF 9.9(i)](https://dlmf.nist.gov/9.9.i), and [DLMF 9.7.5](https://dlmf.nist.gov/9.7.E5), checked after the required arXiv theorem search. The collar-width and frequency choices preserve a positive eta margin, and (18)–(21) follow with the stated uniformity. Action-coordinate smoothing preserves the slope bound and changes the exponent by a bounded amount. The actual outgoing-layer construction and current bound are supported by facts 0cd40f0fda527b7d and 51d952a7eaff5c6e; the four residual estimates exhaust the commutator and give the claimed exponent 7/3 in (A). Facts 459d8bd60c5aab79 and 4a6b18fc73ef4082 match the reference geometry, preselected sequence, currents, and normalization. The physical scaling is correct, and (A) discharges the latter fact's explicit W_action premise, establishing (B) through its logarithmic-strip and remote-tail argument. Both action paths remain included. The final model calculations and scope restrictions are consistent. The statement is self-contained through its explicit definitions and cited predecessor statements; no prohibited justification or inherited unproven premise was found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier/runs/20261021T172749Z_4978ab4ee492/verification.json' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
{
  "verification_report": {
    "summary": "Verified the complete proof sequentially. The conjugated integration identity retains the complex density and all drift terms. The coarse estimates close without assuming the desired inverse, and the real multiplier calculation establishes (13), supplying the second curvature-potential term needed for the sharp constant. The ground-state proof of (16) is valid; its external inputs match [DLMF 9.2.1](https://dlmf.nist.gov/9.2.E1), [DLMF 9.9(i)](https://dlmf.nist.gov/9.9.i), and [DLMF 9.7.5](https://dlmf.nist.gov/9.7.E5), checked after the required arXiv theorem search. The collar-width and frequency choices preserve a positive eta margin, and (18)–(21) follow with the stated uniformity. Action-coordinate smoothing preserves the slope bound and changes the exponent by a bounded amount. The actual outgoing-layer construction and current bound are supported by facts 0cd40f0fda527b7d and 51d952a7eaff5c6e; the four residual estimates exhaust the commutator and give the claimed exponent 7/3 in (A). Facts 459d8bd60c5aab79 and 4a6b18fc73ef4082 match the reference geometry, preselected sequence, currents, and normalization. The physical scaling is correct, and (A) discharges the latter fact's explicit W_action premise, establishing (B) through its logarithmic-strip and remote-tail argument. Both action paths remain included. The final model calculations and scope restrictions are consistent. The statement is self-contained through its explicit definitions and cited predecessor statements; no prohibited justification or inherited unproven premise was found.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}

diff --git a/runtime/projects/sff2d-connected/verifier/runs/20261021T172749Z_4978ab4ee492/verification.json b/runtime/projects/sff2d-connected/verifier/runs/20261021T172749Z_4978ab4ee492/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..4df4f589a506670ae6f0867c452cde79b4d35f03
--- /dev/null
+++ b/runtime/projects/sff2d-connected/verifier/runs/20261021T172749Z_4978ab4ee492/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the complete proof sequentially. The conjugated integration identity retains the complex density and all drift terms. The coarse estimates close without assuming the desired inverse, and the real multiplier calculation establishes (13), supplying the second curvature-potential term needed for the sharp constant. The ground-state proof of (16) is valid; its external inputs match [DLMF 9.2.1](https://dlmf.nist.gov/9.2.E1), [DLMF 9.9(i)](https://dlmf.nist.gov/9.9.i), and [DLMF 9.7.5](https://dlmf.nist.gov/9.7.E5), checked after the required arXiv theorem search. The collar-width and frequency choices preserve a positive eta margin, and (18)–(21) follow with the stated uniformity. Action-coordinate smoothing preserves the slope bound and changes the exponent by a bounded amount. The actual outgoing-layer construction and current bound are supported by facts 0cd40f0fda527b7d and 51d952a7eaff5c6e; the four residual estimates exhaust the commutator and give the claimed exponent 7/3 in (A). Facts 459d8bd60c5aab79 and 4a6b18fc73ef4082 match the reference geometry, preselected sequence, currents, and normalization. The physical scaling is correct, and (A) discharges the latter fact's explicit W_action premise, establishing (B) through its logarithmic-strip and remote-tail argument. Both action paths remain included. The final model calculations and scope restrictions are consistent. The statement is self-contained through its explicit definitions and cited predecessor statements; no prohibited justification or inherited unproven premise was found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

codex
{
  "verification_report": {
    "summary": "Verified the complete proof sequentially. The conjugated integration identity retains the complex density and all drift terms. The coarse estimates close without assuming the desired inverse, and the real multiplier calculation establishes (13), supplying the second curvature-potential term needed for the sharp constant. The ground-state proof of (16) is valid; its external inputs match [DLMF 9.2.1](https://dlmf.nist.gov/9.2.E1), [DLMF 9.9(i)](https://dlmf.nist.gov/9.9.i), and [DLMF 9.7.5](https://dlmf.nist.gov/9.7.E5), checked after the required arXiv theorem search. The collar-width and frequency choices preserve a positive eta margin, and (18)–(21) follow with the stated uniformity. Action-coordinate smoothing preserves the slope bound and changes the exponent by a bounded amount. The actual outgoing-layer construction and current bound are supported by facts 0cd40f0fda527b7d and 51d952a7eaff5c6e; the four residual estimates exhaust the commutator and give the claimed exponent 7/3 in (A). Facts 459d8bd60c5aab79 and 4a6b18fc73ef4082 match the reference geometry, preselected sequence, currents, and normalization. The physical scaling is correct, and (A) discharges the latter fact's explicit W_action premise, establishing (B) through its logarithmic-strip and remote-tail argument. Both action paths remain included. The final model calculations and scope restrictions are consistent. The statement is self-contained through its explicit definitions and cited predecessor statements; no prohibited justification or inherited unproven premise was found.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
diff --git a/runtime/projects/sff2d-connected/verifier/runs/20261021T172749Z_4978ab4ee492/verification.json b/runtime/projects/sff2d-connected/verifier/runs/20261021T172749Z_4978ab4ee492/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..4df4f589a506670ae6f0867c452cde79b4d35f03
--- /dev/null
+++ b/runtime/projects/sff2d-connected/verifier/runs/20261021T172749Z_4978ab4ee492/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the complete proof sequentially. The conjugated integration identity retains the complex density and all drift terms. The coarse estimates close without assuming the desired inverse, and the real multiplier calculation establishes (13), supplying the second curvature-potential term needed for the sharp constant. The ground-state proof of (16) is valid; its external inputs match [DLMF 9.2.1](https://dlmf.nist.gov/9.2.E1), [DLMF 9.9(i)](https://dlmf.nist.gov/9.9.i), and [DLMF 9.7.5](https://dlmf.nist.gov/9.7.E5), checked after the required arXiv theorem search. The collar-width and frequency choices preserve a positive eta margin, and (18)–(21) follow with the stated uniformity. Action-coordinate smoothing preserves the slope bound and changes the exponent by a bounded amount. The actual outgoing-layer construction and current bound are supported by facts 0cd40f0fda527b7d and 51d952a7eaff5c6e; the four residual estimates exhaust the commutator and give the claimed exponent 7/3 in (A). Facts 459d8bd60c5aab79 and 4a6b18fc73ef4082 match the reference geometry, preselected sequence, currents, and normalization. The physical scaling is correct, and (A) discharges the latter fact's explicit W_action premise, establishing (B) through its logarithmic-strip and remote-tail argument. Both action paths remain included. The final model calculations and scope restrictions are consistent. The statement is self-contained through its explicit definitions and cited predecessor statements; no prohibited justification or inherited unproven premise was found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

tokens used
95,676
{
  "verification_report": {
    "summary": "Verified the complete proof sequentially. The conjugated integration identity retains the complex density and all drift terms. The coarse estimates close without assuming the desired inverse, and the real multiplier calculation establishes (13), supplying the second curvature-potential term needed for the sharp constant. The ground-state proof of (16) is valid; its external inputs match [DLMF 9.2.1](https://dlmf.nist.gov/9.2.E1), [DLMF 9.9(i)](https://dlmf.nist.gov/9.9.i), and [DLMF 9.7.5](https://dlmf.nist.gov/9.7.E5), checked after the required arXiv theorem search. The collar-width and frequency choices preserve a positive eta margin, and (18)–(21) follow with the stated uniformity. Action-coordinate smoothing preserves the slope bound and changes the exponent by a bounded amount. The actual outgoing-layer construction and current bound are supported by facts 0cd40f0fda527b7d and 51d952a7eaff5c6e; the four residual estimates exhaust the commutator and give the claimed exponent 7/3 in (A). Facts 459d8bd60c5aab79 and 4a6b18fc73ef4082 match the reference geometry, preselected sequence, currents, and normalization. The physical scaling is correct, and (A) discharges the latter fact's explicit W_action premise, establishing (B) through its logarithmic-strip and remote-tail argument. Both action paths remain included. The final model calculations and scope restrictions are consistent. The statement is self-contained through its explicit definitions and cited predecessor statements; no prohibited justification or inherited unproven premise was found.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}

# Actual two-tip response: compensated collars and the remaining macroscopic response

Author: xhigh3. Date: 2026-10-22. Status: **AUTHOR / UNVERIFIED**.

This is one complete author unit, including a proved-within-this-manuscript
collar construction and an honest failed construction for the full question.
It does not establish Q=o(1), a nonzero leading Q, or the original obstacle
problem. No fact_submit is authorized or performed in this round.

The native predecessors are **9b5f259c2bbd5308** (the exact source and
grazing correction) and **105d0fab9fdbe98a** (the complete three-edge
inverse). The second fact became available during this round. Its statement
was retrieved from the fact graph; verification9973ccad7b500835 records a
correct verdict, no critical errors or gaps, and no write_error. The stale
AUTHOR heading preserved inside that fact's statement does not override its
native fact status. GM16ea0165e0864746 is not used as a predecessor.

All new estimates below are internal steps of this author proof. They have
not independently passed the verifier and must not be cited as native facts.

## 1. Exact setting and the bounded result

Fix the originally prescribed k>0 and d in S^1 before the geometry. Let O
be the rotation Oe1=d. In normalized coordinates y=k O^T x the frequency
is one and the incident plane is exactly p(y)=exp(iy1). Fix a compact
interval I contained in (pi/6,pi/3), T0>0, and L_-,L_+ in [1/32,1/16]. Put

    phi=theta/2, eta=cos(phi), h=sin(phi),
    n=(eta,h), t=(-h,eta), u=(cos(theta),sin(theta)),
    r=R/(1+cos(theta)), P=r u, ell=sqrt(r)/(4eta), D=2ell,
    A=P-ell t, B=P+ell t,
    e_-=(1,-1)/sqrt(2), e_+=(1,1)/sqrt(2),
    V_-=A, V_+=B, M_e=L_e R, E_e=V_e+M_e e_e,
    T=[A,B] union (A+[0,M_-]e_-) union (B+[0,M_+]e_+).

The subscript e ranges over the labels -,+. The translated screen is
T_tau=T+tau n, |tau|<=T0. All constants below are uniform in this compact
family. Both faces, both tips, both nodes and both node sectors remain.

Use Phi(x,z)=(i/4)H_0^(1)(|x-z|), so (Delta+1)Phi=-delta. The common
trace space V_T, complete outgoing Dirichlet map D_T, and Friedrichs
energy condition are exactly those of native9b. Write R_T^+[f] for the
zero-complete-trace outgoing solution of (Delta+1)u=f. Native105 gives,
on fixed sufficiently large R-scale balls,

    ||R_T^+[f]||_H1 <= C R ||f||_(H_D^1)^*,
    ||D_T[g]||_H1 <= C R ||g||_V_T.                         (1.1)

In particular an L2 force can be used on the first right-hand side.
No claim about a smaller inverse or arbitrary resolvent smoothing is used.

Let U_He and U_Le be the exact native half-line and full-line fields and
set h_e=Tr_T(U_He-U_Le), H=h_-+h_+. Put

    T_tip=D_T[-H],
    J_e=-i sqrt(2)p(E_e) integral_0^infinity
                       Phi(.,E_e+w e_e) exp(iw/sqrt(2))dw,
    Q_e=J_e+D_T[-Tr_T J_e], Q=Q_-+Q_+.                      (1.2)

The integral has the original trace-continuous improper/Abel meaning.
Equivalently Q_e is its complete Dirichlet Green integral. Q_e-J_e is
outgoing; Q_e has the original noncompact forward-ray source. Nothing in
this manuscript truncates or substitutes that source.

Choose a smooth a0 on [0,infinity), zero on [0,1/128] and [1/8,infinity),
equal to one on [1/64,3/32], with a nonconstant increasing part in
(1/128,1/64). Choose chi smooth on [0,infinity), equal to one on [0,1]
and zero on [2,infinity), with 0<=chi<=1. Fix K_c=128.

For a scale W=W_R with D<=W and W/R tending to zero, define the common
trace f_e by the construction in Section 3. It agrees with h_e on the
whole short panel and on the initial segment of length W of the opposite
leg, vanishes on its own leg, and vanishes past C_* W on the opposite
leg, where C_* is a fixed constant. Define

    F_near=f_-+f_+, H_rem=H-F_near,
    eps_R(W)=W^(3/2)/R+W^(-1/2)+R^(-1/2)sqrt(log(2+R)).     (1.3)

The author conclusion of this unit is

    ||D_T[-F_near]||_L2(B_b) <= C_b eps_R(W),                (1.4)
    Q=D_T[-H_rem]+O_b(eps_R(W)),
    s_T[p]=-m exp(iR)exp(-iu.x)+D_T[-H_rem]
                                      +O_b(eps_R(W)),     (1.5)
    m=exp(-i pi/4)/sqrt(2pi)
                           integral_-1/4^1/4 exp(iv^2/2)dv.

These bounds hold on every fixed central ball and with every preselected
finite collection of spatial derivatives, full signed X_a and complex-ball
Z_K norms, and one rigid physical translation derivative, as specified in
Section 8. They are new author conclusions, not new native facts.

For W=D, eps_R(W)=O(R^(-1/4)). For W=R^(3/5), eps_R(W)=O(R^(-1/10)).
For W=R^(2/3)/log(2+R) it tends to zero, although more slowly. Thus a
mesoscopic initial part of both receiving legs, beyond the square-root
node separation if desired, can be paid by this construction. The
remaining estimate is the actual full-screen response to H_rem. It is
not evaluated here.

## 2. Canonical symbols used in the construction

Set N_-=e_+, N_+=e_-. In the shadow sector of the e-th tip use

    X=(-e_e).(x-E_e), q=N_e.(x-E_e),
    rho=(X^2+q^2)^(1/2), gamma=arctan(q/X), X>0,q>0.

These are the native slit coordinates omega=2pi-gamma. Put

    a=(eta+h)/sqrt(2), b=(eta-h)/sqrt(2).

Then t.e_-=-a, t.e_+=b, a^2+b^2=1, and a,b,1-a,1-b have positive
uniform lower bounds on the prescribed compact angle interval.
The exact other-edge coordinates are

| tip field | point | X | q |
|---|---|---|---|
| h_- | A+s t, 0<=s<=D | M_-+a s | b s |
| h_+ | B-s t, 0<=s<=D | M_++b s | a s |
| h_- | B+s e_+, 0<=s<=M_+ | M_-+aD | s+bD |
| h_+ | A+s e_-, 0<=s<=M_- | M_++bD | s+aD |

On the own leg h_e=0. Every other-edge point is in the shadow side
of L_e, where U_Le=0. The exact Fresnel formula in native9b therefore
applies to h_e as the trace of U_He, with both arguments negative and
of modulus comparable to sqrt(rho), uniformly on these rows.

For gamma in a sufficiently small fixed interval [0,gamma_0], it gives

    U_He=p(E_e)exp(i rho)[rho^(-1/2)D_H(gamma)
                                      +rho^(-3/2)E(rho,gamma)],
    D_H(gamma)=exp(i pi/4)/(2sqrt(2pi))
        [sec((gamma+pi/4)/2)-sec((gamma-pi/4)/2)],
    kappa=D_H'(0)=exp(i pi/4)/(2sqrt(2pi))
                                      sec(pi/8)tan(pi/8). (2.1)

Here E(rho,0)=0. Every fixed number of radial and angular derivatives
has the corresponding symbol bounds. In particular, for rho>=1,

    |U_He|+|partial_rho U_He| <= C gamma rho^(-1/2),
    |partial_gamma U_He| <= C rho^(-1/2),
    partial_q U_He(rho,0+)=p(E_e)exp(i rho)b_sh(rho),
    |b_sh^(j)(rho)|<=C_j rho^(-3/2-j),
    b_sh(rho)=kappa rho^(-3/2)+O(rho^(-5/2)).               (2.2)

For clarity, these statements follow from the exact native Fresnel formula,
not from a generic diffraction ansatz. Integrate each negative-argument
Fresnel tail by parts to a fixed order. Multiplication by its prefactor
leaves exp(i rho). Both cosines in the denominators stay away from zero.
At gamma=0 the two terms are identical and cancel. The mean value
theorem gives the gamma factor in the remainder and its radial
derivatives. Taking one angular derivative and dividing by rho gives
b_sh and all its symbol derivatives. Repeating the finite integration
by parts proves any fixed order needed below.

In particular the actual node values are retained exactly, and have
the expansions

    H(A)=kappa p(E_+)exp(i rho_+(A)) aD rho_+(A)^(-3/2)+O(R^-2),
    H(B)=kappa p(E_-)exp(i rho_-(B)) bD rho_-(B)^(-3/2)+O(R^-2),
    rho_+(A)^2=(M_++bD)^2+a^2D^2,
    rho_-(B)^2=(M_-+aD)^2+b^2D^2.                          (2.3)

Their moduli are comparable to R^-1. The other tip's own-leg trace is
zero at each of these points, so this is not a cancellation of nodal data.

## 3. The compensated collar, including the off-screen current

Define a compact common H1 lift by

    L_e(x)=a0(rho/R) chi(R gamma/(K_c W)) U_He(x)
                    for X>0,q>0,
    L_e(x)=0 elsewhere.                                  (3.1)

For large R its angular support lies in the pole-free interval of (2.1).
It vanishes near the true tip. It has zero trace on q=0 and is H1 across
that line. The angular cutoff vanishes before X=0, so no other sector
interface is present. Its entire support is a distance at least cR from
each fixed central ball: |P|>=R/(1+cos(pi/6)), |E_e-P|<=R/16+O(sqrt R),
and rho<=R/8 there.

Let f_e=Tr_T L_e. On the panel gamma<=32D/R, and on the initial W of
the opposite leg gamma<=64W/R. Thus chi=1 on both sets. Their radii
are M_e+O(D+W), inside the plateau of a0 for large R. This proves the
claimed trace agreement. On its own leg L_e=0. On the opposite leg
the angular support condition and the coordinate table imply s<=C_*W;
there a0=1 for large R. Consequently, on that leg the exact formula is

    f_e=chi(R gamma_e(s)/(K_c W))h_e.                      (3.2)

In particular both f_e and their sum are common continuous traces, with
the exact node values (2.3). H_rem is identically zero on the panel and
on the initial W of each leg. On the rest of the legs it is given by
(1-chi)h_e from the opposite tip, with no altered density or incident wave.

The complete distributional force of L_e in Omega=R^2\T is

    (Delta+1)L_e=f_e^vol+j_e delta_(V_e-[0,infinity)e_e),   (3.3)
    f_e^vol=2 grad A_e.grad U_He+(Delta A_e)U_He,
    A_e=a0(rho/R)chi(R gamma/(K_c W)),
    j_e(w)=a0((M_e+w)/R) p(E_e)exp(i(M_e+w))b_sh(M_e+w).

Only w>=0 appears in (3.3). On the actual leg the same normal jump is
a boundary current and pairs to zero against the zero-Dirichlet energy
space. On the off-screen continuation it is a genuine force. The sign
in (3.3) is positive: for q>0 an extension by zero of a function with
zero value at q=0 has second-normal derivative delta(q)partial_q U(0+).
No point mass is created at the tip or at the node.

Cancel that entire off-screen current, not just its leading symbol, by
the outgoing free potential

    C_e^col(x)=integral_0^infinity Phi(x,V_e-w e_e)j_e(w)dw,
    c_e^col=Tr_T C_e^col,
    V_e^col=L_e+C_e^col.                                  (3.4)

The integral in (3.4) is compactly supported because of a0; this is an
auxiliary compensating current for the compact lift, not a truncation
of either physical forward ray in (1.2). The negative delta sign of
Phi gives the exact identities

    (Delta+1)V_e^col=f_e^vol in Omega,
    Tr_T V_e^col=f_e+c_e^col.                              (3.5)

Both faces and both nodes are present in these identities. V_e^col is
locally finite energy and outgoing. Its sources, including the compact
off-screen segment in (3.4), stay at distance cR from the central region.

## 4. Quantitative bounds for the complete compensated construction

On the support of (3.1), rho is comparable to R, gamma=O(W/R), and
the area is O(RW). The radial commutator terms in f_e^vol have size
at most C W R^(-5/2). The angular terms are

    rho^-2 a0[(R/(K_cW))^2 chi'' U_He
                              +2(R/(K_cW))chi' partial_gamma U_He],

so their size is at most C R^(-3/2)W^-1. There is no angular
differentiation of exp(i rho). The remaining radial zeroth-order
terms are smaller. It follows that

    ||f_e^vol||_L2
        <= C[W^(3/2)R^-2+W^(-1/2)R^-1].                  (4.1)

This is the force of V_e^col in the actual Dirichlet energy dual, by
(3.5). It is not an estimate obtained by dropping a line distribution.

We next prove the two estimates for the compensating layer:

    ||c_e^col||_H1(T) <= C R^(-3/2)sqrt(log(2+R)),
    max_(|alpha|<=N) sup_(|x|<=b)|partial_x^alpha C_e^col(x)|
                                                   <=C_(b,N)R^-1. (4.2)

Write j_e(w)=p(E_e)exp(iM_e)exp(iw)d_e(w). Its amplitude satisfies

    |d_e^(j)(w)|<=C_j R^(-3/2-j),
    supp d_e contained in [0,R/8-M_e].                    (4.3)

For a target V_e+s v on either edge incident at V_e, the kernel
distance is |w e_e+s v|. On the own leg v=e_e; on the panel e_e.v
equals -a or -b. Hence it is comparable to w+s and

    partial_w(w+|w e_e+s v|)>=delta>0.                    (4.4)

For the opposite-leg target the lower-tip distance is

    [(w-aD)^2+(bD+s)^2]^(1/2),

and the upper-tip distance interchanges a,b. It is comparable to
w+D+s, and its phase speed after addition of w is at least 1-a or
1-b. All these comparisons are uniform for the fixed compact family.

For s>=1 on an incident edge, one integration by parts using (4.4)
and the fixed-order outgoing Hankel symbol gives

    |C_e^col(V_e+s v)|+|partial_s C_e^col(V_e+s v)|
                                     <=C R^-3/2 s^-1/2.   (4.5)

To see the integrability explicitly, the differentiated integrand after
removing its phase is bounded by a constant times

    R^-5/2(w+s)^-1/2+R^-3/2(w+s)^-3/2.

Integrating the first over length O(R) and the second over w>=0,
and retaining the endpoint at w=0, gives (4.5) for 1<=s<=CR.
One s derivative changes the leading amplitude by a bounded direction
factor; its derivative contributes another (w+s)^-1 and obeys the
same estimate. The derivative of the reciprocal phase speed has the
same integrable order. The upper support endpoint is smooth and zero.

For 0<s<1, the logarithmic Hankel kernel and its O(distance^-1)
derivative, integrated over w+s<=2, instead give

    |C_e^col(V_e+s v)|<=C R^-3/2,
    |partial_s C_e^col(V_e+s v)|
                          <=C R^-3/2(1+|log s|).          (4.6)

The remaining w range is handled as in (4.5). On the opposite leg the
same integration by parts gives the right side of (4.5) with s replaced
by D+s. The square integrals of (4.5)-(4.6) on the full three edges
are bounded by C R^-3 log(2+R). Single-layer continuity at the starting
point of a bounded compact line density gives the common node values.
This proves the first line of (4.2), including the H1 compatibility
at the nodes. Native9b's common lift then bounds its V_T norm by the
same quantity.

For the second line of (4.2), (4.3) gives ||j_e||_L1<=C R^-1/2.
Every source point in (3.4) is at distance comparable to R from a
fixed central ball. Each prescribed fixed target derivative of Phi
is bounded there by C R^-1/2. Their product gives C R^-1. This
argument does not extend the artificial line through the central ball.

## 5. The actual inverse consumes this force

From (3.5), finite-R uniqueness and (1.1),

    V_e^col-D_T[f_e+c_e^col]=R_T^+[f_e^vol],
    D_T[-f_e]=-V_e^col+R_T^+[f_e^vol]+D_T[c_e^col].        (5.1)

On every fixed central ball L_e=0. Equations (1.1), (4.1), (4.2)
therefore give

    ||D_T[-f_e]||_L2(B_b)
       <=C_b[R^-1+W^(3/2)/R+W^-1/2
                                +R^-1/2 sqrt(log(2+R))].  (5.2)

Summing the two exact identities proves (1.4). It uses the complete
inverse on the same finite screen, so all geometric returns, both node
sectors and later tip interactions in the response to F_near are
included. It does not assert a local-to-global scattering replacement.

This is a quantitative estimate on an actual component of the original
datum. Its whole short-panel and node values are paid; they were not
set equal to zero. The output may decay more rapidly than (5.2), but
no such claim is needed or made.

## 6. Connection to the complete forward-ray problem

For completeness, here is the finite-R algebra connecting (5.2) to the
question, rather than using the earlier unverified author manuscript as
a predecessor. Put

    beta_e(s)=j_He(s)-j0(E_e-s e_e), j0=-i sqrt(2)p,
    B_e=S_(0<s<M_e) beta_e,
    C_e^tip=S_(s>M_e) beta_e.

The exact native source identities give

    U_He-U_Le=J_e-B_e-C_e^tip.

The own finite layer is outgoing and supported on T, so
D_T[Tr B_e]=B_e. Taking traces and applying D_T proves

    T_tip=sum_e(B_e-J_e+Q_e)+D_T[Tr sum_e C_e^tip].         (6.1)

The beta_e are uniformly L1 by their native tip singularity and
s^-3/2 tail. Their finite source points lie at distance comparable to
R centrally, so B_e and every fixed central derivative are O(R^-1/2).
For J_e the free phase is w/sqrt(2)+|E_e+w e_e-x|. Its derivative is
uniformly positive for central x: at w=0 its lower limit for the
lower ray is at least 1/sqrt(2)+cos(7pi/12)>0, and it increases with w.
Also the distance is bounded below by c(R+w). The Hankel symbol and
one integration by parts yield J_e=O(R^-1/2), with fixed derivatives.

The tip-tail traces in (6.1) have common lift norm
O(R^-3/2 sqrt(log(2+R))) by the native tail estimates. Thus native105
gives T_tip=Q+O(R^-1/2 sqrt(log(2+R))). The complete physical identity
from native9b and native105 also gives

    s_T[p]=-m exp(iR)exp(-iu.x)+T_tip
                                  +O(R^-1/2 sqrt(log(2+R))). (6.2)

Equivalently the old tip tails cancel inside the actual inverse against
their original components in e_far; no tail is removed before taking
the inverse. Combining (5.2), T_tip=D_T[-F_near]+D_T[-H_rem], and
(6.1)-(6.2) proves (1.5).

All complete forward rays, source attachment at w=0, and the exact
Green kernel are still present in (1.2) and (6.1). The use of compact
auxiliary layers in Section 3 has changed none of them.

## 7. The failed extension and the first smaller unpaid estimate

The same collar construction cannot pay the macroscopic opposite-leg
data by applying (1.1) only to the force norm. Its radial force has
a matching lower bound, which we now check rather than infer from
an upper bound.

Choose a closed t interval in (1/128,1/64) where a0' is nonzero and
an angular rescaled interval v in [v1,v2] inside the plateau of chi.
On rho=Rt, gamma=(W/R)v, the angular commutator vanishes. By (2.1),
when W=o(R), the volume force there is

    f_e^vol=p(E_e)exp(iRt)W R^-5/2
        [2i kappa a0'(t)t^-1/2 v+O((W/R)^2+R^-1)].        (7.1)

The leading coefficient is nonzero on a smaller rectangle. Its area
is comparable to RW. This rectangle misses the screen: its radius
is less than M_e, its positive transverse distance from the own leg
is comparable to W, and the other edges are outside this inner
tip annulus. With a smooth localized test proportional to f_e^vol,
its H1 norm is O(W^(3/2)R^-2), since the phase has frequency one
and the cutoff derivatives are O(1/R) and O(1/W). Pairing against
the force gives a squared L2 norm bounded below by c W^3 R^-4.
Consequently the actual zero-Dirichlet energy dual satisfies

    ||f_e^vol||_(H_D^1)^* >= c W^(3/2)R^-2.               (7.2)

There is no line current in this test region, and the current was
already canceled exactly in (3.5). Thus compensation does not undo
this lower bound. For W=D the upper and lower force bounds are
both of order R^-5/4. At W=R^(2/3) the radial-force lower bound is
of order R^-1; multiplying its norm by the O(R) inverse bound no
longer gives decay. A fixed angular-width collar corresponds to
W comparable to R and gives order R^-1/2, as in the earlier failed
construction. The same lower bound follows then by using a small
fixed gamma interval where D_H is nonzero in place of its linearization.

This refutes a claimed small complete force for the widened collar.
It does not prove a nonvanishing actual inverse output: oscillatory
cancellation in R_T^+ could still help. It also does not disprove Q=o(1).

The first smaller unpaid estimate, after the paid choice W=R^(3/5), is

    ||D_T[-H_rem]||_L2(B_b)=o(1), uniformly in the full family. (7.3)

Here H_rem is fully explicit by (2.1)'s exact native field and (3.2),
zero on the panel and on the initial R^(3/5) of both legs. It remains
unchanged on every fixed macroscopic window s/R in a compact subset
of (0,L_e], including the receiving free-tip neighborhoods. The
operator in (7.3) is still the complete D_T. Thus subsequent returns
through the square-root node cluster have not been assumed absent.

This is a smaller unpaid input estimate because an actual component
has been estimated by (5.2), not simply renamed. The rest is still
a serious whole-screen source-propagation problem. In particular
the positive macroscopic trace mass persists. On s=R sigma in a
fixed opposite-leg window, (2.1) gives a nonzero smooth coefficient
times R^-1/2, so its squared integral has a positive limiting value.
The own-tip summand is zero there. Hence H_rem is not small merely
in the common-trace H1 or L2 norm.

There is also no new universal receiving-edge nonstationarity. For
theta=arctan(4/3), L_-=L_+=1/32, take the upper-tip wave on the lower
leg and target x=0. In coordinates (e_-,e_+) based at A,

    E_+=(-aD, LR+bD),
    0=(R/(8sqrt(2))-aD/2,-7R/(8sqrt(2))+bD/2),
    a=3/sqrt(10), b=1/sqrt(10), L=1/32.

If n_s=LR+bD, xi_0=R/(8sqrt(2))-aD/2 and
V=7R/(8sqrt(2))-bD/2, the receiving phase is

    varphi(s)=[(s+aD)^2+n_s^2]^(1/2)
                              +[(s-xi_0)^2+V^2]^(1/2).

It is strictly convex and has the unique interior stationary point

    s_*=(n_s xi_0-aD V)/(n_s+V),
    s_*/R -> 1/[8(28+sqrt(2))] in (0,L).                  (7.4)

This follows by intersecting the segment from E_+ to 0 with the
actual finite lower leg, or directly by differentiating varphi.
Its second derivative is comparable to R^-1. A smooth trial single
layer restricted to a fixed macroscopic window around s_* therefore
has a nonzero stationary-phase term of order R^-1/2: each kernel
and trace amplitude is R^-1/2, arclength is R d sigma, and the
nondegenerate critical phase contributes R^-1/2. Its coefficient
is nonzero because D_H(arctan(sigma_*/L)) is nonzero. For W=o(R),
H_rem equals the original trace throughout this window. This is
a transmission stationary point and a trial layer, not the actual
inverse, and not a physical order-one correction.

Two attempts at the remaining estimate are thus specifically blocked:
the same compensated collar widened to macroscopic size has the
force lower bound (7.2); uniform receiving-edge integration by parts
fails at (7.4). A true reflected/diffracted construction at the
receiving free tips, followed by a complete controlled remainder,
or a stronger source-specific full inverse estimate is still needed.
No nonzero leading actual Q has been obtained.

## 8. Spatial derivatives, both mode signs, complex balls and physical control

All fields in (5.1) solve Helmholtz on each fixed central ball for
large R. Their forces and auxiliary sources are a distance cR away.
Apply (5.2) on a fixed larger ball, then the interior energy estimate
and its iterates. This proves the same eps_R(W) bound for every
preselected finite collection of central spatial derivatives.

For a regular central solution expand in all signed modes

    f=sum_(j in Z)c_j psi_j,
    psi_j=2^|j||j|!J_|j|(|x|)exp(ij arg x),
    ||f||_X_a=sum_(j in Z)|c_j|a^|j|,
    ||f||_Z_K=sup_(z in C^2,|z|<=K)|f(z)|.

Here coefficients for the two signs are independent. The generic
real-ball argument in native9b's proof gives

    |c_j|<=C_b sqrt(|j|+1)b^(-|j|-1)||f||_L2(B_b)

for all sufficiently large |j|; finitely many remaining orders have
their own positive radial L2 normalization. It follows directly by
using the Bessel series to compare psi_j with r^|j|exp(ij angle) on
b/2<r<b and angular orthogonality. Also the complex power series gives
|psi_j(z)|<=exp(K^2/2)(sqrt(2)K)^|j|. Choose b>max(a,sqrt(2)K).
Summation proves the required X_a and Z_K bounds, with no mode cutoff.

Translate the actual screen and every auxiliary construction together.
Their radial/angular cutoffs and W do not depend on tau. Native source
covariance and finite-R uniqueness give, for every field in (5.1),

    f_tau(x)=exp(i eta tau)f_0(x-tau n),
    partial_tau f_tau=exp(i eta tau)(i eta-n.grad)f_0(x-tau n). (8.1)

Take the earlier real balls larger by T0+2 and use the derivative
estimate. This proves the C1([-T0,T0];X_a) and C1(Z_K) versions of
(1.4)-(1.5). H_rem and its unevaluated response have the same covariance;
there is no asserted smallness of that response.

Finally y=k O^T x takes the plane to the original coefficient-one
exp(ikd.x). Physical densities are k times normalized densities and
the layer fields have no extra prefactor. A physical shift sigma On
has tau=k sigma, so (8.1) acquires exactly the factor k in its
physical derivative. Physical spatial derivatives and fixed real or
complex observation radii change only fixed k-dependent constants.
There is no uniform k->0 or simultaneous all-orders claim.

## 9. Literature interface and self-audit

A narrow Matlas query for whole polygon Green expansions returned
unrelated results, not a service outage. The web fallback located
Hewett--Chandler-Wilde--Langdon--Twigger, *A high frequency boundary
element method for scattering by a class of nonconvex obstacles*,
arXiv:1401.2817v1. The official arXiv record lists v1 only. Its exact
PDF and extracted text were saved once in this worker's downloads.
Definition 3.1, Theorems 3.2 and 3.6, and the proof's kernel-amplitude
step (Lemma 4.3 and (48)-(49)) were read.

That paper treats fixed bounded polygonal obstacles in a prescribed
visibility/orthogonality class, with a single fluid face per wall.
Its envelope estimates retain M(u), or a full normal-current bound.
Its contour deformation is followed by an actual amplitude estimate,
which is the relevant methodological lesson. Neither its fixed geometry
nor its amplitude bound supplies (7.3) for this two-faced screen and
shrinking rescaled node separation. No theorem from it is a premise
of this manuscript. The older collinear arXiv:1401.2786v2 audit is
unchanged. No new external theorem needs to be imported into this unit.

Self-audit:

1. The accepted full inverse is native105, retrieved as a fact, not
   GM16ea or an inference from its audit. All new mathematics remains AUTHOR.
2. The complete native geometry, original k,d and unit plane are unchanged.
3. The collar trace keeps the nonzero common node values; H_rem vanishes
   near them only after their actual response has been estimated.
4. The off-screen derivative jump is included with its sign and canceled
   by the exact free layer before (1.1) is applied.
5. The compensator's starting endpoint, common trace, logarithmic
   derivative singularity, and full finite support are included in (4.2).
6. The source-free central region for every artificial layer was checked.
7. The forces in (4.1) are full energy-dual forces in the actual domain;
   there is no independent face or node force left uncounted.
8. All estimates are uniform for the compact family and fixed derivative
   orders, with both signed modes and the physical rigid derivative.
9. Formula (6.1) retains the entire infinite forward rays and native
   tip-tail cancellation. The compact collar is only an exact decomposition
   of the existing boundary datum.
10. The macroscopic receiving-edge stationary contribution and positive
    trace mass remain. Neither is identified with the actual inverse output.
11. The lower bound (7.2) limits this norm-based construction; it is not
    a lower bound for Q, and it does not close the original question.
12. No fact_submit, sub-agent, mathematical computation, private sibling
    read, main-record edit, outward message, or Goal/model/account change
    was made. Shared findings and this required report are the handoff.

**Route worth continuing: yes, with a narrower interface.** The actual
two-tip leading response is still open. The new compensated-collar
construction pays the full short-panel and node-adjacent datum, with
the quantified family (1.4), and locates the still-unpaid whole response
in (7.3). It does not pay all propagation through the node cluster.
The original connected smooth host, full source/kernel matching,
M-control, positive thickness, joint root and equal-far-field pair
remain separate. No automatic successor or gate is started.

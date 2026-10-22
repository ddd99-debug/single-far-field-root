# A33 — complete geometric current and weighted source comparison

AUTHOR / UNVERIFIED. Worker max2, controlled33, execution backend PHAROS.
This is one continuing manuscript, not a collection of accepted lemmas.
No fact submission, helper, new incident field or mathematical computation
is authorized or used in this round. Original Stage07 and its absolute
2026-10-12T21:48:25.925401Z stop remain unchanged. The stricter round limit
is also retained. General CB uniqueness and the conditional A2 estimate
are open. All new calculations below remain internal to this author body.

## 1. Physical state, accepted inputs and the intended comparison

Fix the original k>0 and unit d before the obstacles, and p(x)=exp(ik d.x)
with coefficient ONE. For j=1,2 retain the complete original smooth
one-sided obstacles D_j, their connected own exteriors G_j, complete
walls Gamma_j, material-outward normals nu_j and actual fields
U_j=p+s_j. Thus (Delta+k^2)U_j=0 in G_j, U_j=0 on ALL Gamma_j,
and the outgoing s_j have the same full complex FF4 far field F:

    s_j(R omega)=exp(ikR)F(omega)/(4pi R)+O(R^-2).

The materials and complete boundaries remain connected in the CB
application. Let E be the unbounded component of G_1 intersect G_2.
Equality U_1=U_2=:U is used ONLY on E, as given by accepted fact
edce6d1507222d53. Put q_j=partial_nu_j U_j, delta_j=d.nu_j,

    t=d.x, y=x-td, mu=d.omega, w=1-mu,
    v_j=(partial_d-ik)U_j=(partial_d-ik)s_j,
    gamma=k/(16pi^2),
    Fwd=2 gamma k integral_S2 w|F|^2,
    E_D=gamma k^2 integral_S2 w^2|F|^2,
    Fgap=Fwd-E_D/k=gamma k integral_S2(1-mu^2)|F|^2>0.

The sign of v is opposite to v_D in edce6d1507222d53; its norm is the
same. That accepted fact supplies the complete own-wall equations

    U_j=p-S_jq_j,
    S_jq_j(x)=integral_Gamma_j exp(ik|x-z|)q_j(z)/(4pi|x-z|) dS_z,
    integral_Gamma_j delta_j|q_j|^2=-Fwd,
    Im F(d)=gamma ||F||_2^2>0.                         (1.1)

In particular F(d) is nonzero. The positivity follows also from the
accepted Fwd>0. Every subsequent multiplier acts on these same fields
and densities; no free source or source phase is substituted.

For the conditional collar consumer only, retain ALL hypotheses of
8648267cb5989c98, equivalently the full exact-cosine/strict-slope/actual-
side entrance restated in cebbd3205314890e. No general smooth crossing
is inferred to have that entrance. Here Omega_s is its actual common
sector, E_s=integral_Omega_s |grad U|^2, P_s is its weighted second-wall
pressure, and C(s) is its full cap flux, with precisely the definitions
and normals in that accepted statement. Its quantities obey

    C(s)>=P_s+E_s/2,     C(s)+L_j(s)=-Fwd.             (1.2)

For the complete negative budget N_j of cebbd3205314890e, an independent
N_j<=E_s/2+E_D/k would suffice. The different global implementation
tested here is whether filled current conservation and weighted
longitudinal/transverse stresses force

    limsup_(R->infty) S_E(R)/R<=0,
    S_E(R)=integral_(E intersect B_R)[2|grad b|^2-|v|^2], (1.3)

where U/p=a+ib. The claimed equivalence with Fgap is rederived below,
not imported from B32, which was author-unverified at this round's start.

## 2. The complete filled interface and the plane-slice current

Put O_j=G_j minus closure(E), u_j=U_j|O_j. These bounded open sets
include every hidden common-fluid component. Up to sets of volume zero,

    G_j intersect B_R=(E intersect B_R) disjoint union O_j            (2.1)

for every enclosing R. An empty O_j contributes zero. The following
interface argument does not assume smoothness or finitely many components
of its filled boundary. Boundary(O_j) is contained in Gamma_1 union
Gamma_2. On its own-wall portions U_j=0. On a portion of boundary(E)
inside G_j, the equality on E with the other field and that field's
zero own-wall trace imply U_j=0 there as well. Smoothness up to each
original own wall, supplied in edce6d1507222d53, makes the own zero
extension locally Lipschitz on any fixed enclosing ball. Consequently

    |u_j(x)|<=C_j dist(x,boundary O_j).

Distance cutoffs removing an epsilon boundary strip converge in H^1:
the cutoff derivative is O(1/epsilon), this displayed bound cancels
that factor, and the boundary-strip volume tends to zero because the
boundary is contained in two smooth surfaces. Interior approximation
then gives u_j in H_0^1(O_j). It satisfies the weak Dirichlet equation

    integral_Oj grad u_j.grad(conjugate(phi))
       =k^2 integral_Oj u_j conjugate(phi),  phi in H_0^1(O_j).        (2.2)

This reconstructs the general interface used here; the corresponding
collar-side construction is also in accepted cebbd3205314890e. It never
identifies the own fields on hidden fluid.

For one such O,u, extend u by zero to all of R^3 and define the L^1
compactly supported physical current

    j_u=Im(conjugate(u)grad u).

Testing (2.2) by chi u for a real smooth compactly supported chi and
taking imaginary parts gives integral j_u.grad chi=0. Thus

    div j_u=0 on R^3 as a distribution.                (2.3)

No surface delta is omitted: the H_0^1 test is precisely the full weak
interface proof. Write x=td+y, y perpendicular to d, and define for
almost every t

    J_u(t)=integral_(d-perp) j_u(td+y).d dy.

Fubini puts J_u in L^1(R) with compact support. Test (2.3) against
chi(t) times a transverse cutoff equal to one on the compact support.
It follows that J_u'=0 distributionally; compact support then gives

    J_u(t)=0 for almost every t.                       (2.4)

This concerns COMPLETE transverse planes, including every filled
component. It is not a statement that the pointwise current vanishes.

In the physical gauge z=U/p=a+ib, with a,b real, the exact system is

    Delta a=2k partial_t b,    Delta b=-2k partial_t a,
    v=p partial_t z,
    j_U=a grad b-b grad a+k(a^2+b^2)d.                 (2.5)

On O both a and b belong to H_0^1. The gauge version of (2.4) reads

    integral_(d-perp)[a b_t-b a_t+k(a^2+b^2)]=0.        (2.6)

For any smooth real h(t) on the bounded t-range of O it follows that
integral_O h(t) j_u.d=0. In particular the complete weighted identity

    integral_O h(t)(|v|^2-|grad_perp u|^2)
       =2 integral_O h(t)|u_t|^2
                         -(1/2) integral_O h''(t)|u|^2              (2.7)

holds. Indeed |v|^2=|u_t|^2+k^2|u|^2-2k j_u.d, and testing (2.2)
with h(t)u gives integral h(|grad u|^2-k^2|u|^2)
=(1/2)integral h''|u|^2. This retains both longitudinal and transverse
energies and uses no sign of h''.

## 3. The longitudinal gauge stress and the full original-wall source

Let T(U)=2Re(grad U tensor grad conjugate(U))
                 -( |grad U|^2-k^2|U|^2 ) Id.
Both div T(U)=0 and div j_U=0 follow by direct differentiation in own
fluid. Define the real vector

    P(U)=T(U)d-2k j_U.

Expanding grad U=p(grad z+ikdz) gives the useful exact cancellation

    P(U)=2Re(grad z conjugate(z_t))-|grad z|^2 d,
    div P(U)=0,
    P(U).d=|v|^2-|grad_perp U|^2.                     (3.1)

Thus P depends quadratically on grad(z-1)=grad(p^-1 s). It has no
incident self term and NO incident-scattered cross term. At every
point of the COMPLETE own wall, z=0 and

    P(U_j).nu_j=delta_j |q_j|^2.                      (3.2)

For any real C^1 f(t), finite-radius divergence on the smooth own
truncation therefore gives exactly

 integral_(Gj intersect B_R) f'(t)(|v_j|^2-|grad_perp U_j|^2)
   +integral_Gamma_j f(t)delta_j|q_j|^2
       =integral_SR f(t) P(U).omega.                 (3.3)

The right side has not been replaced by an outgoing norm. All original
wall portions remain. The corresponding split is

 integral_(E intersect B_R) f'(t)(|v|^2-|grad_perp U|^2)
   + A_j[f]+W_j[f]=integral_SR f(t)P(U).omega,         (3.4)
 A_j[f]=integral_Oj f'(t)(|v_j|^2-|grad_perp u_j|^2),
 W_j[f]=integral_Gamma_j f(t)delta_j|q_j|^2.

By (2.7),

    A_j[f]=2 integral_Oj f'|u_{j,t}|^2
                            -(1/2)integral_Oj f'''|u_j|^2.         (3.5)

This is the full filled correction, not a named unknown wall defect.
In particular A_j[t]=2||u_{j,t}||^2>=0. For the genuinely non-affine
weight f_lambda(t)=exp(lambda t)/lambda, lambda>0, completion of the
one-dimensional square gives

    A_j[f_lambda]=2 integral_Oj
                     |partial_t(exp(lambda t/2)u_j)|^2>=0.         (3.6)

For this last identity, expansion and zero-trace integration by parts
give integral |partial_t(exp(lambda t/2)u)|^2
=integral exp(lambda t)|u_t|^2
 -(lambda^2/4)integral exp(lambda t)|u|^2. Every component of O_j
is included. The exponential weight is only a mathematical multiplier;
the physical plane, fields and q_j are unchanged.

## 4. Affine and exponential weights: evaluated exterior compensation

All large spheres in this manuscript are centered at the original origin
used for p and F. The compact smooth original source in (1.1), expanded
in inverse powers of r=|x|, gives a smooth angular expansion with all
needed spatial derivatives. Write

    s(r omega)=exp(ikr)[A(omega)/r+B(omega)/r^2+O(r^-3)],
    A=F/(4pi),   B=Delta_S2 A/(2ik).                  (4.1)

The second equality follows by substitution in (Delta+k^2)s=0:
the r^-3 coefficient is Delta_S2 A-2ik B. This is a calculation from
the actual compact layer source, not an additional measurement. Uniform
angular derivatives of every remainder follow by differentiating that
source expansion. If h=p^-1s, then

    P(U).omega=-2k^2(1-mu)|A|^2/r^2+O(r^-3).          (4.2)

For f=1, (3.3) is the full source identity -Fwd. For f=t, (4.2) gives

 integral_SR t P(U).omega
   =-2k^2 R integral_S2 mu(1-mu)|A|^2+O(1)
   =(2E_D/k-Fwd)R+O(1).                              (4.3)

The affine comparison therefore has complete common-exterior rate

 lim R^-1 integral_(E intersect B_R)(|v|^2-|grad_perp U|^2)
       =2E_D/k-Fwd.                                  (4.4)

Its filled correction is the nonnegative finite number 2||u_{j,t}||^2,
and its wall correction is the complete finite W_j[t]. Neither changes
the rate. The coefficient in (4.4) has no fixed sign from
0<E_D/(k Fwd)<1. In particular the conserved filled plane current does
not convert (4.4) into a nonpositive transverse-energy rate.

The exponential weight tests a different, non-affine positive filled
comparison. For every FIXED lambda>0 the complete outer flux is

 B_lambda(R):=integral_SR [exp(lambda t)/lambda]P(U).omega
  =-[k^2 |F(d)|^2/(4pi lambda^3)] exp(lambda R)/R^2
                                      [1+O(R^-1)].    (4.5)

Here is the needed endpoint calculation; the generic uniform remainder
in (4.2) alone would be insufficient for (4.5). Put D_S=d_T.grad_S2,
where d_T=d-mu omega, and write
h=exp(ik(r-t))A_r/r with A_r=A+O(r^-1),
partial_r A_r=O(r^-2). Direct expansion of (3.1) gives

 r^2 P.omega=-2k^2(1-mu)|A_r|^2
       +(2k/r)Im(conjugate(A_r)D_S A_r)
       +O(r^-2)+O((1-mu)r^-2).                       (4.6)

The last error is uniform with smooth angular coefficients; radial
derivatives of A_r are included there. In the cap about d, the rotational
average of Im(conjugate(A_r)D_S A_r) is O(1-mu). Indeed D_S=-sin(theta)
partial_theta in polar coordinates about d; the first-order tangent term
averages to zero and the average of a smooth scalar is even in theta.
The same averaging shows |A_r|^2 has average
|A(d)|^2+O(1-mu)+O(r^-1). For eta=lambda R,

 integral_S2 exp(eta mu)(1-mu)|A_r|^2
   =2pi |A(d)|^2 exp(eta)/eta^2 [1+O(R^-1)].           (4.7)

This follows by setting v=1-mu and integrating v exp(-eta v) on [0,2];
the v^2 remainder is O(eta^-3), and the other endpoint is exponentially
smaller. The second term of (4.6) contributes O(exp(eta)/R^3), and the
uniform r^-2 term contributes O(exp(eta)/R^3). Substitution proves (4.5).
The accepted optical identity in (1.1) makes its leading coefficient
strictly negative on this SAME actual source.

Consequently (3.4), with no term removed, reads

 integral_(E intersect B_R) exp(lambda t)(|v|^2-|grad_perp U|^2)
       =B_lambda(R)-A_j[f_lambda]-W_j[f_lambda].      (4.8)

The positive filled square (3.6) and the complete original wall moment
are fixed finite terms. The common exterior supplies the exponentially
large negative compensation (4.5). An attempt to infer positivity of
the full exterior integral from the positive filled square therefore
fails with a computed same-state outer contribution, rather than with
an unspecified remainder. This is not a constructed physical counterpair
and does not refute A2. It tests this proposed implication on the unchanged
conditional state and locates its exact compensation.

## 5. Transverse dilation with the full forward source retained

The second spatial comparison uses y=x-(d.x)d, not a weight in t.
Define, for any Helmholtz field w,

    Q_perp(w)=T(w)y+2Re(conjugate(w)grad w).

Since sym Dy is the perpendicular projection and div y=2, direct
differentiation gives

    div Q_perp(w)=2|grad_perp w|^2.                  (5.1)

For w=U_j, the right side is 2|grad_perp s_j|^2. On its own wall,
Q_perp(U_j).nu_j=(y.nu_j)|q_j|^2. Put

    W_perp,j=integral_Gamma_j (y.nu_j)|q_j|^2,
    Y_j=integral_Oj |grad_perp u_j|^2,
    Y_E(R)=integral_(E intersect B_R)|grad_perp U|^2.

No sign of y.nu_j is assumed. The exact finite-radius identity is

    2Y_E(R)+2Y_j+W_perp,j
                      =integral_SR Q_perp(U).omega.  (5.2)

It includes the whole own field on every hidden region through Y_j.

The incident cross term in (5.2) is explicitly computable. One has
Q_perp(p)=0. Let Q_cross=Q_perp(p+s)-Q_perp(s). Its divergence is zero,
because partial_perp p=0. On the own wall s=-p and
grad s=q_j nu_j-ikdp, whence

    T(s)y.nu_j=(y.nu_j)|q_j|^2,
    2Re(conjugate(s)partial_nu_j s)=-2Re(conjugate(p)q_j),
    Q_cross.nu_j=2Re(conjugate(p)q_j).

The full source formula F(d)=-integral_Gamma_j conjugate(p)q_j and
divergence on the own truncation now give, for EVERY enclosing R,

    integral_SR Q_cross.omega=-2Re F(d).              (5.3)

Thus the finite forward cross term is retained before any limit:

    2Y_E(R)+2Y_j+W_perp,j=B_perp^s(R)-2Re F(d),
    B_perp^s(R)=integral_SR Q_perp(s).omega.           (5.4)

The entire remaining outer term has the expansion

    B_perp^s(R)=2Fgap R+C_F+O(R^-1),
    C_F=2k integral_S2 mu Im(conjugate(A)D_S A)
       =[k/(8pi^2)] integral_S2 mu Im(conjugate(F)D_S F).             (5.5)

For verification of its finite part, y.grad s=R(1-mu^2)s_r-mu D_S s.
Pulling the sphere measure back to S2, (4.1) gives the constant term

    4k^2 integral (1-mu^2)Re(conjugate(A)B)
                       -2k integral mu Im(conjugate(A)D_S A).

As B=Delta_S2 A/(2ik), integration by parts and
grad_S2(1-mu^2)=-2mu d_T turn the first integral into
4k integral mu Im(conjugate(A)D_S A). Their difference is C_F.
All other terms are O(R^-1), including 2Re(conjugate(s)s_r) and
the angular-gradient square in T(s). Thus

    Y_E(R)=Fgap R
        +(C_F-2Re F(d)-W_perp,j-2Y_j)/2+O(R^-1).       (5.6)

In particular the two complete own-wall/filled quantities satisfy

    W_perp,1+2Y_1=W_perp,2+2Y_2.                     (5.7)

This is an actual source-selected relation, not a sign assertion on
arbitrary traces. The source normalization, real forward term and the
finite angular term are all explicit. The positive exterior growth is
paid by the outer transverse stress itself; positive filled offsets do
not cancel that rate.

## 6. Reconstruction of S_E, and the overlap with MAIN17

During this round the indexed memory search returned main's new
AUTHOR/UNVERIFIED MAIN17, GM c49ad2164a328341. Its full evidence was read.
The following finite-sphere calculation independently reconstructs the
overlapping gauge identity and evaluates its source by exact Green
pairing; MAIN17 is awareness, not a premise or a second contribution.
The new weighted longitudinal stress, transverse finite part and negative-
budget test in the other sections are separate calculations.

Set z=a+ib=U/p and

    K=b grad b-a grad a+2kab d.

The gauge system (2.5) gives

    div K=|grad b|^2-|grad a|^2,
    2|grad b|^2-|v|^2=|grad_perp U|^2+div K.           (6.1)

The full own-wall trace of K is zero. Write h=p^-1s, so a=1+Re h,
b=Im h. On any enclosing sphere, direct expansion splits the flux into

    K.omega=-Re[conjugate(p)(s_r+ikmu s)]
                            -Re[conjugate(p)^2 s s_r].             (6.2)

The first bracket is the Green flux conjugate(p)s_r-s partial_r
conjugate(p). It has divergence zero in own fluid. On the own wall its
integral is integral conjugate(p)q_j-2ik integral delta_j=-F(d), since
integral_Gamma_j delta_j=0 for the complete bounded material. Therefore

    integral_SR K.omega=Re F(d)-H_R,
    H_R=Re integral_SR conjugate(p)^2 s s_r=O(R^-1).  (6.3)

For the last bound use (4.1): its leading angular integrand is
ik exp(2ikR(1-mu))A^2. Rotational averaging about d and one integration
by parts in mu retain both endpoints and bound its integral by O(R^-1).
The next smooth far coefficients give the same or smaller error.

On a complete filled O, the integral of div K is zero. This also follows
without any boundary regularity by testing the complex gauge equation
bilinearly with z in H_0^1: integral grad z.grad z=0, because
integral z z_t=0. Its real part is equality of the a and b gradient
energies. Thus the complete filled contribution to S_j is EXACTLY Y_j.
Combining (5.4) and (6.3) now yields, for every enclosing R,

    2S_E(R)=B_perp^s(R)-2H_R-W_perp,j-2Y_j,            (6.4)
    S_E(R)=Fgap R+(C_F-W_perp,j-2Y_j)/2+O(R^-1).       (6.5)

This reconstructs B32's rate on the original source and strengthens the
outer accounting to the displayed finite part. It does not use B32 as a
fact. The real forward term has canceled only after both (5.3) and (6.3)
were retained and evaluated. Every quantity in (6.4) uses the actual
q_j through (1.1); no hidden-fluid term has been equated across j.

## 7. A compact transverse test of the COMPLETE negative budget

The unbounded transverse dilation has a positive outer flux. A natural
attempt to remove it is a slowly varying compact dilation, added to a
legal collar-to-translation multiplier. This section computes both its
signed compensation and its actual full negative budget. It tests a
specific global family, not every possible geometric implementation.

Fix any legal base (V_0,a_0) agreeing with the accepted collar multiplier
near its closed collar and with (d,0) outside a ball B_R0 containing both
materials. Take a smooth radial zeta equal to zero on B_R0 and to one
outside B_(2R0). Take a fixed smooth nonincreasing profile chi on [0,infinity)
such that chi=1 for tau<=1, chi=0 for tau>=2. In particular chi'<0 on
some open subinterval of (1,2). Fix a real epsilon_test !=0; it is a
multiplier coefficient and has no relation to the geometric cosine
coefficient. For R>2R0 first use the natural scalar choice

 V_R=V_0+(epsilon_test/R) zeta(r)chi(r/R)y,
 a_R=a_0+(2epsilon_test/R) zeta(r)chi(r/R).             (7.1)

This is a legitimate extension for EACH R. It changes neither the local
multiplier nor any complete own-wall value, and equals (d,0) outside
B_(2R). All its new bulk is on the common unbounded field. Set

 M_R=2sym(DV_R)+(a_R-div V_R)Id,
 W_R=k^2(div V_R-a_R)-(1/2)Delta a_R,
 N_j^(R)=integral_(Gj minus closure(Omega_s))
       [grad(conjugate(U_j)).(M_R)_- grad U_j+(W_R)_-|U_j|^2]
            +integral_Gamma_j (-V_R.nu_j)_+ |q_j|^2.  (7.2)

Here a symmetric matrix's negative part replaces each eigenvalue lambda
by max(-lambda,0), and (W_R)_-=max(-W_R,0). This is precisely the full
budget used in the A2 consumer; there is no cancellation between its
matrix and potential negative parts. The notation N_j^(R) distinguishes
the multiplier parameter from the fixed physical source. In this section
B_R(U)=grad(conjugate(U)).M_R grad U+W_R|U|^2 denotes the signed bulk.

The complete signed bulk on the outer annulus A_R={R<r<2R} satisfies

 integral_AR B_R(U)
    =-(epsilon_test/R) integral_SR Q_perp(U).omega
    =-2epsilon_test Fgap+O(R^-1).                     (7.3)

Indeed the difference current at S_R is epsilon_test Q_perp(U)/R,
and it is zero at S_(2R). Its scalar-gradient term is zero at both
spheres since the profile is constant to all orders there. Thus (7.3)
is an exact annular divergence calculation followed by (5.3),(5.5),
with the outer and inner sphere normals retained. In the intervening
region 2R0<r<R the added bulk is exactly

    (2epsilon_test/R)|grad_perp U|^2,

whose integral tends to +2epsilon_test Fgap by (5.6). The inner fixed
transition contributes O(R^-1), and every original wall is unchanged.
The positive finite rate and the negative outer shell therefore cancel
on the SAME state. Moving the outer boundary to a compact cutoff has
not removed its cost. This also directly checks extension invariance.

There is a stronger obstruction for the negative budget (7.2). On A_R
write tau=r/R, g=1-mu^2. Since the base multiplier is (d,0), its bulk
vanishes there. Formula (7.1) gives

 d.M_R d=-(epsilon_test/R) tau chi'(tau)g,
 W_R=(epsilon_test k^2/R)tau chi'(tau)g
       -(epsilon_test/R^3)[chi''(tau)+2chi'(tau)/tau].  (7.4)

The actual original source has U=p+O(R^-1), grad U=ikdp+O(R^-1)
uniformly on this shell. If epsilon_test>0, retain just the potential
negative part and use (W_R)_- >= -W_R. If epsilon_test<0, retain just
the matrix negative part and use (M_R)_- >= -M_R. In either case,

 N_j^(R) >= (8pi/3) k^2 |epsilon_test| R^2
                    integral_1^2 [-chi'(tau)]tau^3 d tau - O(R).   (7.5)

The angular integral is integral_S2(1-mu^2)=8pi/3. The error O(R)
comes from the actual O(R^-1) scattered corrections to the unit plane;
the scalar Laplacian contributes only O(1). The constants may depend
on this same geometry and source. In particular this is an actual-field
lower bound, not a test on arbitrary Cauchy data.

The signed bulk in (7.3) remains finite even while the sum of negative
parts in (7.5) diverges quadratically. For the incident plane alone,
the two k^2 terms in (7.4) cancel in the SIGNED form. The definition of
N_j cannot use that cancellation. The full source has coefficient one,
so this leading budget cost cannot be removed by choosing a different
normalization of U.

## 8. Scalar adjustment cannot repair this compact transverse family

It is necessary to test whether (7.5) was merely a poor scalar choice.
Keep the same vector field V_R, but allow a completely general fixed
smooth scaled scalar profile on the shell:

    a_R=a_0+(epsilon_test/R) zeta(r) h(r/R,omega),     (8.1)

where h=2 for tau in a neighborhood of [0,1] and h=0 for tau near
[2,infinity). Angular dependence is allowed; h and its fixed derivatives
are bounded. The extension near r=0 is smooth because zeta is zero
there. In particular the alternative a_R=div V_R on the remote shell
is included by h=2chi+tau(1-mu^2)chi'. The signed annular comparison
(7.3) still holds: its current at either endpoint sphere is unchanged.

On A_R put A_R^mat=2sym(DV_R), c_R=a_R-div V_R. Then

    M_R=A_R^mat+c_R Id,
    W_R=-k^2 c_R+O(R^-3),    d.A_R^mat d=0.            (8.2)

For every real symmetric matrix A, unit d, and real c, the elementary
spectral inequality is

    d.(A+c Id)_- d+c_+ >= d.A_- d.                    (8.3)

To prove it, diagonalize A and use the weights given by squared
projections of d. For c<=0 each max(-lambda-c,0) is at least
max(-lambda,0). For c>=0 use
max(-lambda-c,0)+c>=max(-lambda,0) for every eigenvalue, and sum the
weights, whose sum is one. Thus even pointwise scalar minimization
cannot beat c=0 at leading plane order. This is internal algebra of the
full proof; it is not a separately submitted fact.

The negative budget density on A_R, evaluated at the ORIGINAL field,
therefore obeys

 grad(conjugate(U)).(M_R)_- grad U+(W_R)_-|U|^2
        >= k^2 d.(A_R^mat)_- d-O(R^-2).               (8.4)

The uniform error follows from grad U=ikdp+O(R^-1), |U|^2=1+O(R^-1),
M_R=O(R^-1), c_R=O(R^-1), and Delta a_R=O(R^-3).

Here the right side can be computed explicitly. Away from the two
measure-zero axes g=0, use the orthonormal basis d,e_rho,e_phi, where
e_rho=y/|y|. Define dimensionless real numbers

    A0=chi+tau chi' g,      C0=tau chi' mu sqrt(g).

The d,e_rho block of A_R^mat is

    (epsilon_test/R) [[0,C0],[C0,2A0]],               (8.5)

and e_phi is an independent eigenvector with eigenvalue
2epsilon_test chi/R. The two eigenvalues of the unscaled displayed
block are A0 +/- sqrt(A0^2+C0^2). Consequently

 d.(A_R^mat)_- d
    =(|epsilon_test|/R) C0^2/[2 sqrt(A0^2+C0^2)].      (8.6)

At A0=C0=0 set the quotient to zero, its continuous value. For a
negative epsilon_test the same expression holds because d.A_R^mat d=0
implies equal positive and negative spectral expectations in direction d.
No eigenvalue or mixed longitudinal/transverse term has been discarded.

Let the explicitly determined positive number

 I_chi=integral_1^2 tau^2 d tau integral_S2
       [tau^2 chi'(tau)^2 mu^2(1-mu^2)]
       /[2 sqrt((chi+tau chi'(1-mu^2))^2
                         +tau^2 chi'^2 mu^2(1-mu^2))] d omega.      (8.7)

It is finite, and positive because chi' is nonzero on an interval and
mu can be restricted, for example, to (1/4,1/2). Integrating (8.4)-(8.6)
over the COMPLETE shell, which lies in E and in both own exteriors,
gives the genuine full-budget estimate

    liminf_(R->infty) N_j^(R)/R^2
                       >= k^2 |epsilon_test| I_chi>0.              (8.8)

This holds for every fixed smooth profile h in (8.1), including angular
ones; its leading lower constant is independent of h. The remainder
constant may depend on h. It is not a claim for R-dependent profiles
with uncontrolled derivatives, different vector fields, or all legal
extensions. In particular the simple scalar repair a=div V is tested
and does not fix the budget: its mixed d,e_rho strain in (8.5) still
creates a strictly negative spectral component seen by the plane.

The sharper practical conclusion for this family is a scale tradeoff.
If epsilon_test is allowed to depend on R with the same fixed profiles,
the proof gives a lower bound
k^2 |epsilon_test(R)| I_chi R^2-O(|epsilon_test(R)|R).
Keeping this negative budget bounded requires
epsilon_test(R)=O(R^-2). Its signed transverse-energy effect
2epsilon_test(R)Fgap in (7.3) then tends to zero. Thus this normalized
remote transverse-dilation family cannot retain a nonzero rate comparison
while making its COMPLETE negative cost small. This is a proved
family-level failure mechanism, not a theorem that every possible
two-wall geometric source bound is impossible.

### 8a. The incident budget obstruction for every fixed compact scaled profile

The preceding mechanism extends beyond radial transverse dilations,
so adding a longitudinal component to a fixed compact profile does not
by itself remove the leading plane cost. The following argument also
checks that the failure was not caused by the two-by-two choice in (8.5).

Let Z:R^3->R^3 and b_prof:R^3->R be fixed real smooth compactly supported
profiles, not both zero. The scalar b_prof is distinct from the imaginary
gauge component b. Use the same base and inner zeta as
in Section 7 and define the legal multipliers

 V_R=V_0+epsilon_test zeta(r) Z(x/R),
 a_R=a_0+(epsilon_test/R) zeta(r) b_prof(x/R).          (8.9)

In profile coordinates xi=x/R set

 c_prof=b_prof-div_xi Z,
 M_prof=2sym(D_xi Z)+c_prof Id,
 sigma_test=sign(epsilon_test),
 I_sigma[Z,b_prof]=integral_R3
       [d.(sigma_test M_prof)_- d+(sigma_test c_prof)_+ ] d xi.
                                                                    (8.10)

All quantities in (8.10) are explicit functions of the chosen test
profiles. They are not unknown source Gram constants. Direct scaling
on the same original actual field gives the sharper asymptotic

 N_j^(R)=k^2 |epsilon_test| R^2 I_sigma[Z,b_prof]+O(R),
                 I_sigma[Z,b_prof]>0.               (8.11)

To check the error, outside the fixed inner transition one has
M_R=(epsilon_test/R)M_prof(x/R),
W_R=-(epsilon_test k^2/R)c_prof(x/R)
       -(epsilon_test/(2R^3))Delta_xi b_prof(x/R).
Use U=p+O(r^-1) and grad U=ikdp+O(r^-1) for r>=2R0.
The field error integrates to O(R), because
R^-1 integral_(2R0)^(CR) r dr=O(R). The scalar Laplacian error is O(1).
The fixed inner transition, the excluded collar and every unchanged
wall contribute O(1); if Z(0) is nonzero, its zeta derivatives remain
supported in that same fixed transition. Change variables x=R xi in
the leading term. The omitted fixed ball changes its coefficient by
O(R^-3) and does not affect (8.11).

Here is the strict positivity proof, including all possible longitudinal
couplings. Changing (Z,b_prof) to their negatives handles sigma_test=-1,
so suppose sigma_test=+1 and assume I_+=0. The continuous nonnegative
integrand then vanishes pointwise. Hence c_prof<=0 and
d.(M_prof)_-d=0. In particular d.M_prof d>=0. On the other hand

    d.M_prof d-c_prof=2partial_d(Z.d),
    integral_R3 partial_d(Z.d)=0                     (8.12)

by compact support. Its left side is nonnegative. It therefore vanishes
everywhere, forcing c_prof=0 and d.M_prof d=0 as well. The negative
spectral part has zero expectation on d, and the total expectation is
zero, so both positive and negative parts annihilate d. Thus M_prof d=0.
The first equation in (8.12) now says partial_d(Z.d)=0; compact support
along every d-line gives Z.d=0. Finally

    M_prof d=partial_d Z+grad(Z.d)=partial_d Z=0,

so compact support gives Z=0. Then c_prof=0 forces b_prof=0. This
contradicts the nontrivial-profile hypothesis and proves (8.11).

This is an exact restriction on the large-scale-cutoff implementation of
the ORIGINAL negative budget. It does not rule out a useful multiplier
whose transition remains in the fixed interaction region, a family whose
rescaled profiles genuinely change with R, or a differently signed source
comparison that does not bound the separate negative parts in (7.2).
The pure-plane signed terms can cancel; their separate negative costs
cannot all vanish for a nontrivial compact profile. That distinction is
why a slowly varying remote extension is not a small-budget argument.

## 9. Hidden fluid, full source, and the precise consumer still unproved

For explicit bookkeeping define

    H=(G_1 intersect G_2) minus closure(E),
    M_1^fluid=D_2 intersect G_1,
    M_2^fluid=D_1 intersect G_2.

Up to the original walls of volume zero, O_j=M_j^fluid disjoint union H.
Thus every filled term above means, for example,

 Y_j=integral_(M_j^fluid)|grad_perp U_j|^2
                          +integral_H|grad_perp U_j|^2,
 A_j[f]=integral_(M_j^fluid) f'(|v_j|^2-|grad_perp U_j|^2)
                          +integral_H f'(|v_j|^2-|grad_perp U_j|^2).
                                                                    (9.1)

The H terms keep their OWN field U_j. No difference of them is set to
zero. For the exponential profile their sum is alternatively the entire
nonnegative H_0^1 square in (3.6), with the complete zero-extension
interface already proved. No facewise integration on a rough filled
boundary, deletion of an eigenkernel, or assumption of finite component
count enters the argument.

All complete wall terms are the actual source quadratics

 W_j[f]=integral_Gamma_j f(d.x)(d.nu_j)|q_j|^2,
 W_perp,j=integral_Gamma_j (y.nu_j)|q_j|^2,
 q_j=partial_nu_j p-Lambda_Gj(p|Gamma_j),              (9.2)

with the normal convention of edce6d1507222d53. The representation
U_j=p-S_jq_j in (1.1) is sufficient for every far expansion and every
source realization. Neither (9.2) nor any argument here inverts a
resonant interior single-layer operator. The common outgoing derivative
v_j retains the same far field -ik(1-mu)F throughout.

For the collar consumer, the exact matrices in (7.2) give by pointwise
matrix order and the accepted collar inequality

    L_j(s)>=-N_j-P_s,
    C(s)+L_j(s)>=E_s/2-N_j.                           (9.3)

The accepted original-source identity is C+L_j=-Fwd, hence

    N_j>=E_s/2+Fwd.                                  (9.4)

This lower demand is not a contradiction. An independently derived
upper N_j<=E_s/2+E_D/k would contradict Fgap>0. The new work has NOT
proved that upper bound. Equivalently the complete original wall current
from edce6d1507222d53 remains, with d_T,j=d-delta_j nu_j,

 integral_Gamma_j delta_j
       Im(conjugate(q_j)d_T,j.grad_Gamma_j q_j)=-k Fgap<0.           (9.5)

The filled conservation law (2.4) concerns Im(conjugate(u_j)grad u_j),
whose trace is zero where u_j=0. It is not a sign statement about the
normal-derivative phase current in (9.5); that full source term remains.
The concrete contributions to the attempted
global implementation are instead:

* the complete current/interface and the weighted positive filled square,
  with the strictly negative exponential exterior compensation (4.5);
* the full transverse original-source identity and finite part (5.4)-(6.5),
  with every original wall and hidden-fluid term retained;
* an evaluated finite signed cutoff compensation (7.3), and the actual
  quadratic negative-budget obstruction (8.8), strengthened to ALL fixed
  smooth compact scaled profiles by (8.11).

Thus the smallest unmet inference for this implementation is an
INDEPENDENT upper bound on the common-exterior transverse-energy rate,
or on the complete negative budget of a genuinely different, fixed
interaction-region comparison. The filled current alone supplies no
such bound: (4.8) and (6.4) give its complete paid exterior terms. The
remote-cutoff implementation has now been tested rather than left as
a named unknown; its negative budget grows instead of becoming small.

In particular none of the new estimates extracts a constraint from CB
connectedness strong enough to reverse the source sign. Their far-shell
costs are already present for each original obstacle separately. To use
the two-wall hypothesis beyond the common field and the finite filled
identities, the next comparison must constrain the source-selected field
in the fixed interaction region, including the respective hidden-fluid
terms in (9.1). It cannot be supplied by replacing a remote sphere by a
fixed-shape slowly varying compact multiplier. This is a narrowed method
diagnosis, not a proof that A2, the conditional pair exclusion, or general
CB uniqueness is false or impossible.

## 10. Author checks and status

The normals in every own-exterior divergence identity are -nu_j on the
inner boundary and +omega on the outer sphere. The signs in (3.3),
(5.2) and (6.3) were checked with those normals before taking limits.
The next far coefficient B in (4.1) was recomputed from the Helmholtz
equation; its use cancels the potential logarithmic term in the
transverse energy and fixes C_F. The exponential calculation retains
the forward endpoint scale 1-mu=O(R^-1), rather than treating a uniform
O(R^-3) pointwise remainder as harmless after exponential weighting.
The scalar-gradient term of the compact stress is retained in (7.3)
and (8.2), even where its integral at the endpoint spheres is zero.

The logical counterexample check was restricted to the proposed
inferences on the SAME state. No distinct matching physical pair has
been constructed, so none of these checks is labeled a counterexample
to a conditional two-wall theorem. The negative-budget family result
is obtained directly from the actual coefficient-one asymptotics.

The relevant classical multiplier source was read for method grounding:
E. A. Spence, I. V. Kamotski and V. P. Smyshlyaev, *Coercivity of Combined
Boundary Integral Equations in High-Frequency Scattering*, author PDF
dated 5 February 2014, Section 2, Lemmas 2.1-2.2 and their proofs,
and the integrated formulations in Lemmas 2.5-2.6. Their scalar alpha
is half the scalar a in this manuscript, and beta=0 gives the stress
used here. The identities are rederived above and in the accepted
predecessor; no coercivity theorem from that paper is used. Its convexity
and high-frequency hypotheses are not assumptions on this project.
Exact read locations and artifact hashes are in READING_AND_SCOPE.md.

All new formulas remain AUTHOR / UNVERIFIED. There are zero fact_submit
calls, zero helpers and zero mathematical compute calls. The accepted
facts and B33's separately allocated review are unchanged. No A1/A2,
conditional matching-pair exclusion, or general N/X/CB/SC uniqueness
has been obtained in this author round.

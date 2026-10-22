# Integrated corrected signed C137 candidate — stage11a round14

Execution backend: PHAROS. AUTHOR_UNVERIFIED. This bounded revision preserves
all original files and the 20261021T161353Z report. It corrects the two positive
Green projections, total/scattered-field wording and actual-response quantifier,
and records the accurate old-C137 overlap. It introduces no new theorem or
geometric coverage. No fact_submit is authorized or made. The complete file
texts below are the corrected S/P/RESULT/SOURCE_SCOPE plus the correction record;
the manifests bind their exact bytes and the separate literal unified diff.
Original integrated finding: dd5879b55eb3dcf2 (unchanged, unverified).
Local package: workers/stage11a/results/launch-20261021/N_SIGNED_REFERENCE_DEFECT_CORRECTED/.
SHA256SUMS paths are relative to this package; OLD_SHA256SUMS paths are relative
to workers/stage11a/. The original timestamped report's correction is stated in
CORRECTIONS.md and the new round report, without modifying the frozen report.

<!-- BEGIN FILE: STATEMENT.md -->
# Corrected signed C137 candidate: complete statement

Stage11a round14, 2026-10-21 UTC. Execution backend: PHAROS.
**AUTHOR_UNVERIFIED. No native submission or new fact.** This is a standalone
statement of the corrected round12 candidate, with its complete argument in
PROOF.md. It introduces no extension or new theorem. Historical inputs and
their exact source identities are recorded in SOURCE_SCOPE.md. The original
round12 manuscript, finding dd5879b55eb3dcf2 and report remain unchanged.

## Fixed data and reference inputs

Fix k>0 and d in the unit sphere S^2 before choosing any obstacle, and keep
p(x)=exp(ik d.x) with coefficient exactly one. Use FF4: an outgoing scattered
field s has s(r omega)=exp(ikr)F(omega)/(4 pi r)+O(r^-2). The data being
compared are the entire complex function F on S^2 for this same p.

Fix a center c in R^3, real alpha_1,alpha_2,alpha_3 and real s_-<s_+ with
s_-+alpha_i>0, and the complete confocal reference solids

    D_s^0={x:sum_i (x-c)_i^2/(s+alpha_i)<1},
    D_-^0=D_(s_-)^0,             D_+^0=D_(s_+)^0.

Put Gamma_±=boundary D_±^0, Omega=D_+^0\closure(D_-^0), and choose a fixed
ball B with closure B contained in D_-^0 and x0 in B. Choose R>0 with
closure(D_+^0) contained in B_R(c). Set S_R=boundary B_R(c),
O=B_R(c)\closure(D_-^0), A=B_R(c)\closure(D_+^0). Normals nu_± point from
material into its own exterior. The shell outward normal is -nu_- on
Gamma_- and +nu_+ on Gamma_+.

Let L0=-Delta-k^2, A0=-Delta on H2(Omega) intersect H1_0(Omega), and retain
the entire complex kernel E0=ker(A0-k^2). Let Pi be its ordinary L2(Omega)
orthogonal projection, and R0=(A0-k^2)^(-1)(I-Pi) its reduced inverse. Choose
a real L2-orthonormal basis phi_1,...,phi_m of the reference kernel, also a
complex basis of E0, where m=dim_C E0. Thus
Pi f=sum_j phi_j integral_Omega phi_j f. All unbarred products below are
complex bilinear, not Hermitian.

The historical C137 reference input is the following full-kernel test. With
y=x-c and a fixed real unit vector v perpendicular to d, define

    K0=sum_(i<j)(y_i partial_j-y_j partial_i)^2
                                      +sum_i alpha_i partial_i^2,
    P0(lambda)=det(lambda I-K0|E0), Q0=partial_v^(2m)P0(K0),
    gamma=(2m)!(-k^2)^m, ell(f)=(Q0 f)(x0)/(gamma p(x0)),
    Phi_k(x)=exp(ik|x|)/(4 pi |x|),
    G0 e(x)=integral_Gamma+ Phi_k(x-y) partial_nu+ e(y) dS_y.

For m=0 use P0=Q0=gamma=1. The reference input includes K0 E0 subset E0,
the complete source intertwining, ell(p)=1 and ell(G0 e)=0 for every e in
E0. Define Psi(y)=ell_x Phi_k(x-y). It is a smooth Helmholtz field on
closure O and is outgoing outside a ball; its singular sources are inside B.

Let X={v in H1(O;C):v|Gamma_-=0} with the full H1 norm. Let Lambda be the
complete outgoing Dirichlet-to-Neumann operator on S_R, retaining every
spherical harmonic mode, with eigenvalues
mu_l=k h_l^(1)'(kR)/h_l^(1)(kR); h_l^(1) is the spherical Hankel function of
the first kind and prime differentiates its argument. Define

    b_0(v,zeta)=integral_O [grad v.grad zeta-k^2 v zeta]
                              -integral_S_R (Lambda v)zeta,
    f_p(zeta)=integral_S_R [(partial_R-Lambda)p]zeta.

Here partial_R is the outward radial derivative on S_R. Write B0 for the
operator of b_0 on X, and X' for its continuous linear dual in this bilinear
formulation. Conjugation of the second test identifies its norm with the
historical anti-dual formulation. Retain the fixed finite positive reference
constants C_R, M_ext and L_p satisfying

    ||R0 f||H2(Omega)<=C_R||f||L2(Omega),
    ||B0^-1||X'->X=M_ext,             ||f_p||X'<=L_p.

Choose a fixed smooth real chi on closure Omega, zero near Gamma_- and one
near Gamma_+, and put

    H=chi Psi,             z=H-Pi H-R0 L0 H,
    Z0=z on Omega,         Z0=Psi on A,
    j=partial_nu+ z-partial_nu+ Psi on Gamma_+,
    Z_*=||H||H1(Omega)+sqrt(1+k^2)||H||L2(Omega)
                        +C_R||L0 H||L2(Omega)+||Psi||H1(A).

The corrected Green projection is
integral_Omega phi_j L0 H=+integral_Gamma+ Psi partial_nu+ phi_j=0.
Thus z has inner trace zero, outer trace Psi, L0 z=0 and Pi z=0.
The continuous piecewise field Z0 is in X, L0 Z0=j delta_Gamma+,
and ||Z0||X<=Z_*. Here delta_Gamma+ denotes surface measure as a distribution.
No reference kernel projection is suppressed.

## Actual fields and the complete signed identities

Let F be a smooth orientation-preserving global diffeomorphism equal to the
identity near closure B and S_R. Write D_±^F=F(D_±^0),
Gamma_±^F=boundary D_±^F and Omega_F=D_+^F\closure(D_-^F). Let
U_-^F[p]=p+s_-^F be the actual sound-soft total field in the complete own
exterior of D_-^F, with outgoing s_-^F, before any matching assumption.
Define

    w=U_-^F[p] composed with F on O,       h=w|Gamma_+,
    J=det DF, B_F=DF^-1 DF^-T, T_F=J B_F,
    A_F=-J^-1 div(T_F grad), L_F=-div(T_F grad)-k^2 J,
    Psi_F=Psi composed with F,
    a_F=nu_+ dot T_F nu_+, c_F(v)=nu_+ dot T_F grad v on Gamma_+.

The full density pullback is

    (partial_nu_F U_-^F[p])(Fy)dS_F=c_F(w)(y)dS_y,
    c_F(w)=a_F partial_nu+ w+nu_+ dot T_F grad_Gamma h.

The analogous inner formula uses nu_- and its correlated physical source.
The outer tangential term is retained whenever h need not vanish. Set
f=L0 w=(A0-A_F)w on Omega, using the differential expression A0 here.
For any smooth lift H_h with inner trace zero and outer trace h,

    Pi f=+sum_j phi_j integral_Gamma+ h partial_nu+ phi_j,
    w=H_h+Pi(w-H_h)+R0(f-L0 H_h),
    integral_Gamma+ Psi partial_nu+ w
       =integral_Gamma+ h partial_nu+ z-integral_Omega z f.

The last minus sign and the identity
ell(G0 R0 f)=-integral_Omega z(I-Pi)f=-integral_Omega z f remain unchanged.
The positive projection comes from the trace-zero first argument in Green's
identity; the negative boundary pairing comes from its trace-zero second
argument. These are distinct applications of the same convention L0=-Delta-k^2.

On the whole X define

    b_F(v,zeta)=integral_O [T_F grad v.grad zeta-k^2 J v zeta]
                                      -integral_S_R (Lambda v)zeta,
    delta b_F(v,zeta)=integral_O [(T_F-I)grad v.grad zeta
                                             -k^2(J-1)v zeta],
    D_F=delta b_F(w,Z0),
    C_F(w)=integral_Gamma+ (Psi_F a_F-Psi)partial_nu+ w
          +integral_Gamma+ Psi_F nu_+ dot T_F grad_Gamma h
          -integral_Omega z(A0-A_F)w.

The load is fixed: b_F(w,zeta)=f_p(zeta). The full identities are

    1=C_F(w)+integral_Gamma+ h[partial_nu+ z-c_F(Psi_F)],
    D_F=1-integral_Gamma+ j h,
    C_F(w)=D_F+integral_Gamma+ h[c_F(Psi_F)-partial_nu+ Psi].

Let Z_F in X solve the complete outgoing bilinear transpose problem
b_F(v,Z_F)=integral_Gamma+ j v for all v in X. It has continuous interface
trace, zero inner trace, L_F Z_F=0 on both Omega and A, conormal jump j,
and partial_R Z_F=Lambda Z_F on S_R. The Hermitian-adjoint formulation uses
conjugate(Z_F), the conjugated interface source and incoming Lambda^*;
it is not an outgoing Hermitian adjoint. For Y_F=Z0-Z_F one retains

    b_F(v,Y_F)=delta b_F(v,Z0),
    L_F Y_F=-div((T_F-I)grad Z0)-k^2(J-1)Z0
                                             on each of Omega and A,
    nu_+ dot T_F(grad Y_F|Omega-grad Y_F|A)=(a_F-1)j,
    D_F=f_p(Y_F)=1-f_p(Z_F)=1-F_ZF(-d).

Here F_ZF is the complete FF4 far field of the outgoing continuation of Z_F
beyond S_R. No volume, interface, tangential or outer-trace contact term is
discarded. A single value F_ZF(-d) has not been identified with a radiation
norm or assigned a sign by an optical identity.

## Finite remainder and the whole-kernel exclusion quantifier

Let V be a nonzero real smooth vector field compactly supported in B_R(c)
and zero near closure B and S_R. For real t put F_t=id+tV,
w_t=U_-^{F_t}[p] composed with F_t, w0=U_-^0[p]|O and
q0=partial_nu- w0. Define M1=||DV||Linf,op>0 and the fixed reference functional

    M_p(V)=integral_O {[(div V)I-DV-DV^T]grad w0.grad Z0
                                           -k^2(div V)w0 Z0}
          =integral_Gamma- (V.nu_-)q0 partial_nu- z
                           -integral_Gamma+ j V.grad w0.

Both complete walls and the outer tangential displacement occur. This is
the exact complex-valued real-linear first derivative of D_t=D_{F_t}; its
fields are fixed before t and before any data-matching hypothesis. Put

    C1=26+5k^2,                   C2=41+4k^2,
    K_V=M1^2 M_ext L_p Z_* (C2+2 M_ext C1^2)>0.

Whenever |t|M1<=1/2 and M_ext C1 M1|t|<=1/2, the maps F_t are legal global
diffeomorphisms and the candidate's independent bound is

    |D_t-t M_p(V)|<=K_V t^2.

For the cancellation class M_p(V)=0 put

    t_V=min{1/(2M1),1/(2 M_ext C1 M1),1/sqrt(2K_V)}.

Then for every real t with 0<|t|<=t_V the same actual original-p response
satisfies |D_t|<=K_V t^2<=1/2. This estimate contains no unknown current
response norm, moving shell gap or matched-data assumption.

For each such t let E_{F_t} be the ENTIRE complex Dirichlet kernel
{e in H1_0(Omega_{F_t}):(-Delta-k^2)e=0 weakly}. For e in that space define
r_e=partial_nu_+^{F_t} e on Gamma_+^{F_t} and
q_e=partial_nu_-^{F_t} e on Gamma_-^{F_t}, using the material normals and
the shell traces. Let S_±^{F_t} be single-layer potentials with kernel
Phi_k on the respective complete walls, and set g_e^{F_t}=S_+^{F_t}r_e.

The candidate excludes every e in E_{F_t} for which g_e^{F_t}=p throughout
D_+^{F_t}. Indeed each such hypothetical e, with its two correlated sources,
would give the total field p-S_-^{F_t}q_e. Only -S_-^{F_t}q_e is outgoing.
Complete own-exterior uniqueness identifies this total field with
U_-^{F_t}[p], and its shell restriction with that same e. It then forces
h=0 and D_t=ell(g_e^{F_t})=1, contradicting the actual-response bound.
Equal entire complex FF4 data for the actual inner and outer obstacles
would imply precisely such a shell field. Their far-field functions are
therefore different under the stated candidate hypotheses.

This quantifier retains all actual resonances and multiplicities. It is
not an amplitude-independent estimate |ell(g_e^{F_t})|<=K_V t^2 for every
arbitrarily scaled e in E_{F_t}. Away from matching, C_{F_t}(w_t) retains
its displayed contact difference from D_t; the quadratic bound is for D_t.

## Direction class, historical comparison and exact scope

The kernel of M_p in the real space of allowed vector fields has codimension
at most two. Three disjoint real outer-wall normal bump fields, extended
with support away from the inner wall, B and S_R, give a nonzero kernel
member that moves the outer wall. The construction imposes no preservation
of an eigenvalue or finite-parameter resonance.

For the historical comparison, fix a cancellation direction with
S_V=||DV+DV^T||Linf(Omega),Frobenius>0. The wall-bump construction has this
property. Retain the original comparison quantities

    beta_F=div B_F+B_F grad(log J),
    d_A(F)=||B_F-I||Linf(Omega),Frobenius+||beta_F||Linf(Omega),
    epsilon_src(F)=C_reg C_tr [||Psi_F a_F-Psi||L2(Gamma_+)
                              +||Psi||L2(Gamma_+) C_R d_A(F)],
    A_*(F)=M_ext L_p/(1-M_ext C1 delta),
    delta=||F-id||C4,

where (div B_F)_j=sum_i partial_i(B_F)_ij, and the C4 norm is the same
norm as in the original C137 neighborhood theorem. The fixed reference
constants retain their original definitions: choose a smooth reference
vector field N equal to the shell outward normal on both walls; put

    n=max(1,||N||infty), d_N=max(1,||div N||infty),
    h_curv=||div_boundary nu_shell||infty,
    Cg=2 h_curv d_N+4 h_curv^2 n^2, C_ell=sqrt((5+Cg)/2),
    C_tr=sqrt(d_N+2n),             C_reg=2 C_ell(1+k^2).

Here nu_shell is the shell outward normal and div_boundary is surface
divergence. In the original C137 validity neighborhood, for all sufficiently
small nonzero t along this fixed direction,

    epsilon_src(F_t)A_*(F_t)>=c_V|t|,
    c_V=(C_reg C_tr C_R ||Psi||L2(Gamma_+) S_V/2)M_ext L_p>0.

Thus also taking |t|<c_V/K_V makes the independent bound K_V t^2 strictly
smaller than that exact separately estimated historical quantity. This is
a comparison of sufficient bounds for the same hypothetical matching field
through its actual-p identification. It is not a strict inclusion of excluded
geometric classes.

For the same reference and protected neighborhoods let delta_*>0 denote
the original C137 C4 neighborhood radius. Every fixed legal direction has
||F_t-id||C4=|t| ||V||C4, so the old theorem already covers its sufficiently
small tail |t|<=delta_*/||V||C4, independently of M_p(V). No inequality
t_V>delta_*/||V||C4 and no geometry outside the old exclusion class is
established here. The historical Lemma 7 family already preserves multiple
resonance by exact spectral scaling; the newly read scope card does not
identify that curve with any present fixed linear cancellation path or
prove the classes disjoint. This historical comparison is card-level
attribution, without new personal original-proof credit.

No new finite-parameter resonant family, arbitrary nested-pair exclusion,
one-body result against all competitors, different handle topology, C043
capacity extension, automatic positivity or general N/X/CB/SC theorem is
claimed. The extra source-specific condition M_p(V)=0 remains essential to
this quadratic local consumer. The entire corrected candidate, including
its historical carrying inputs, remains AUTHOR_UNVERIFIED.
<!-- END FILE: STATEMENT.md -->

<!-- BEGIN FILE: PROOF.md -->
# The combined C137 defect: complete adjoint transfer and a quadratic directional budget

Stage11a, continuation round14, 2026-10-21 UTC. Execution backend: PHAROS.
Corrected version of the frozen round12 candidate; the original files and
20261021T161353Z report remain unchanged. The standalone statement is
STATEMENT.md; CORRECTIONS.md and EXACT_DIFF.patch identify every revision.
**AUTHOR_UNVERIFIED.** This is one integrated author argument, not a fact-graph
node. No fact_submit is authorized or made. Historical C137 packet002 is used
at its exact, independently reviewed reference scope; its native carrying gate,
if this candidate is selected, belongs to main. See SOURCE_SCOPE.md.

The answer has two parts that concern the same scalar. Combining the two errors
does not produce positivity: its complete outgoing adjoint is a forced interface
problem, and optical identities retain a mixed term. It does, however, permit an
independently bounded **quadratic local estimate on an explicitly defined class
of displacement directions**. The class is the kernel of a fixed complex-valued
real-linear functional of a displacement, computed from the original-p reference
response. It has real codimension at most two and contains deformations that
move an actual wall. The improvement is an order improvement of a local budget,
not a proof for arbitrary N or a demonstrated uniform enlargement of the old
admissible geometric neighborhood.

## 1. Fixed reference and conventions

Fix k>0 and d in S^2 before any obstacle, and p(x)=exp(ik d.x), with coefficient
exactly one. All far fields use FF4, s(r omega)=exp(ikr)F(omega)/(4 pi r)+O(r^-2).
Take the complete C137 confocal reference solids

    D_s^0={sum_i (x-c)_i^2/(s+alpha_i)<1},
    D_-^0=D_(s_-)^0, D_+^0=D_(s_+)^0,
    s_-<s_+, s_-+alpha_i>0.

Write Omega=D_+^0\closure(D_-^0), Gamma_±=boundary D_±^0,
O=B_R(c)\closure(D_-^0), and A=B_R(c)\closure(D_+^0). The fixed ball B has
closure B contained in D_-^0 and contains the test point x0. The closed outer
solid lies strictly inside B_R(c). Material normals nu_± point into fluid; on
Omega its inner outward normal is -nu_-.

Put L0=-Delta-k^2 and let E0 be the ENTIRE complex Dirichlet kernel of L0 on
Omega. Let Pi be its ordinary L2 orthogonal projection and
R0=(A0-k^2)^(-1)(I-Pi), A0=-Delta with domain H2 intersect H1_0. We use C137's
finite reference constants C_R, M_ext, L_p and C_ext=26+5k^2. In particular

    ||R0 f||H2(Omega) <= C_R ||f||2,
    ||B0^-1||X'->X = M_ext,
    ||f_p||X' <= L_p,                                  (1.1)

where X={v in H1(O):v|Gamma_-=0}, with the full H1 norm. The reference exterior
operator B0 and original-plane load are specified below. No moving shell gap
or eigenspace is inverted.

For completeness, the fixed C137 test is as follows. Set m=dim E0,

    K0=sum_(i<j)((x-c)_i partial_j-(x-c)_j partial_i)^2
                                      +sum_i alpha_i partial_i^2,
    P0(z)=det(zI-K0|E0), Q0=partial_v^(2m)P0(K0),
    gamma=(2m)!(-k^2)^m,
    ell(f)=(Q0 f)(x0)/(gamma p(x0)),

where v is a fixed real unit vector perpendicular to d. For m=0, P0=Q0=1 and
gamma=1. The reference theorem proves K0 E0 subset E0, the full inner/outer
source intertwining, and

    ell(p)=1,       ell(G0 e)=0 for every e in E0,
    G0 z(x)=integral_Gamma+ Phi_k(x-y) partial_nu+ z(y) dS_y,
    Phi_k(x)=exp(ik|x|)/(4 pi |x|).                     (1.2)

Thus this test is fixed by reference differential invariance, not selected by
the desired distance to a current source image. Define

    Psi(y)=ell_x Phi_k(x-y).                            (1.3)

It is smooth on closure O, solves L0 Psi=0 there, and is outgoing outside a
ball. All its singular distributions are inside B. It contains every
derivative and normalization factor of Q0, including p(x0).

Products without a bar below are complex BILINEAR products. Hilbert products
and energy identities are explicitly conjugated. Choose a real orthonormal
basis phi_1,...,phi_m of the real reference kernel, also a complex basis of E0.
This makes Pi f=sum_j phi_j integral_Omega phi_j f valid in our bilinear
calculations. The choice is possible because L0 and its Dirichlet domain are
real. It is not a restriction of the actual complex shell space.

## 2. Reference lift, including every kernel projection

Choose a fixed real smooth cutoff chi on closure Omega, zero near Gamma_- and
one near Gamma_+, and set H=chi Psi. Equation (1.2) and Green's formula give,
for every j,

    integral_Omega phi_j L0 H
        =+integral_Gamma+ Psi partial_nu+ phi_j=0.

The sign follows from the bilinear second Green identity for L0=-Delta-k^2:

    integral_Omega [u L0 v-v L0 u]
      =integral_boundaryOmega [v partial_n u-u partial_n v],

where n is the shell outward normal. Here u=phi_j has zero trace on both
walls and v=H has outer trace Psi. Its surviving boundary term is positive.

Consequently the following reference lift is well defined even at resonance:

    z=H-Pi H-R0 L0 H.                                  (2.1)

It satisfies L0 z=0, z|Gamma_-=0, z|Gamma_+=Psi, and Pi z=0. This is a
specified lift, not an arbitrary solution of a resonant Dirichlet problem.
Its smoothness follows from the smooth reference boundary, data and reduced
inverse. For ANY f in L2(Omega), including f with a nonzero kernel projection,

    ell(G0 R0 f)
      =-integral_Omega z (I-Pi)f
      =-integral_Omega z f.                            (2.2)

Indeed the second Green identity for z and R0 f has boundary term
-integral_Gamma+ Psi partial_nu+ R0 f; Pi z=0 removes the displayed full
projection, not an unmentioned resonance assumption.
This minus sign is unchanged: now u=z has outer trace Psi and v=R0 f has
zero trace. It is the other boundary term of the same Green identity.

The corresponding outgoing reference test on the ENTIRE truncated fluid is

    Z0=z on Omega,             Z0=Psi on A.

The traces agree on Gamma_+, so Z0 belongs to X. Define its complete interface
jump

    j=partial_nu+ z-partial_nu+ Psi on Gamma_+.         (2.3)

Distributionally L0 Z0=j delta_Gamma+ on O. There is no delta derivative,
since Z0 is continuous. Its inner trace is zero; its outer sphere trace is
Psi and obeys the full outgoing condition.

A wholly reference-controlled upper bound for its norm is

    Z_* = ||H||H1(Omega)+sqrt(1+k^2)||H||2
                    +C_R||L0 H||2+||Psi||H1(A),
    ||Z0||H1(O) <= Z_*.                               (2.4)

For the projection term use ||Pi H||H1=sqrt(1+k^2)||Pi H||2. Every term in
(2.4) is fixed before the displacement. In particular Z_* is not the norm of
an unknown deformed scattering response. It is finite and positive.

## 3. Actual response before any matching assumption

Let F be any smooth orientation-preserving global diffeomorphism, identity on
neighborhoods of closure B and S_R=boundary B_R(c). No smallness is required in
Sections 3--7. It maps B_R(c) to itself and the reference solids and complete
fluid domains to their actual images. Only this diffeomorphism class is being
considered; different handle types are not covered.

Write

    D=DF, J=det D, B_F=D^-1 D^-T, T_F=J B_F,
    A_F=-J^-1 div(T_F grad), L_F=-div(T_F grad)-k^2 J.

Let U_F=U_-^F[p] be the actual inner-obstacle total field on its whole own
exterior, without assuming equal data with the outer obstacle. Put

    w=U_F composed with F on O,       h=w|Gamma_+,
    Psi_F=Psi composed with F,
    c_F(v)=nu_+ dot T_F grad v on Gamma_+,
    a_F=nu_+ dot T_F nu_+.

Thus L_F w=L_F Psi_F=0 on O, w|Gamma_-=0. Smoothness of the actual field makes
all the following traces classical; the weak forms extend to their natural
trace spaces. At the outer comparison wall the complete normal-density
pullback is

    (partial_nu_F U_F)(Fy) dS_F = c_F(w)(y) dS_y,
    c_F(w)=a_F partial_nu+ w+nu_+ dot T_F grad_Gamma h.  (3.1)

This follows directly from nu_F=D^-T nu/|D^-T nu| and
dS_F=J|D^-T nu|dS. The tangential term in (3.1) is present before h=0. On the
inner wall the identical conormal-density formula uses nu_- and its actual
correlated source. Only there is the zero-trace simplification already legal.

Let Lambda be the COMPLETE outgoing sphere DtN, with every spherical mode
mu_l=k h_l^(1)'(kR)/h_l^(1)(kR). It is symmetric for the bilinear pairing
integral fg, not self-adjoint. For v,zeta in X define

    b_F(v,zeta)=integral_O [T_F grad v.grad zeta-k^2 J v zeta]
                         -integral_S_R (Lambda v) zeta,
    f_p(zeta)=integral_S_R [(partial_R-Lambda)p] zeta.  (3.2)

Then b_F(w,zeta)=f_p(zeta) for all zeta in X. This is the original total-field
load; w itself has not been assigned a homogeneous outgoing condition.
Conjugating the second test recovers the C137 sesquilinear operator and its
norms. For each finite F it is invertible by complete exterior uniqueness and
the coercive-shift/compactness argument, or by transporting the corresponding
physical exterior problem. This asserts finiteness for each F, not a uniform
finite-deformation inverse bound.

## 4. The two C137 terms on the actual field, with the missing contact terms

Set f=(A0-A_F)w=L0 w on Omega. Here A0 w denotes the differential expression
-Delta w, not an application of the zero-Dirichlet operator to a vector
outside its domain. Generally Pi f is NOT zero. Precisely,

    Pi f=+sum_j phi_j integral_Gamma+ h partial_nu+ phi_j. (4.1)

This is the same positive boundary term as in Section 2, with u=phi_j and
v=w. The shell outward normal on Gamma_+ is nu_+; the negative inner-wall
normal does not reverse this outer-wall sign.

If H_h is any smooth lift with inner trace zero and outer trace h, the full
reference decomposition is

    w=H_h+Pi(w-H_h)+R0(f-L0 H_h).                      (4.2)

The argument of R0 in (4.2) is orthogonal to all of E0 because w-H_h has zero
trace on BOTH walls. In particular Pi f and Pi L0 H_h have the same positive
boundary formula (4.1), so Pi(f-L0 H_h)=0. Applying Green's formula with z,
or inserting (2.2) into (4.2), gives

    integral_Gamma+ Psi partial_nu+ w
       =integral_Gamma+ h partial_nu+ z-integral_Omega z f. (4.3)

The minus sign in (4.3) is unchanged: the same Green identity gives
integral_Omega z f=integral_Gamma+ [h partial_nu+ z-Psi partial_nu+ w],
which is then solved for the Psi-weighted normal derivative.
Thus no reference projection, boundary lift or eigenfunction has been dropped.

Define the complete actual-field extension of the C137 combined defect by

    C_F(w)=integral_Gamma+ (Psi_F a_F-Psi) partial_nu+ w
            +integral_Gamma+ Psi_F nu_+ dot T_F grad_Gamma h
            -integral_Omega z (A0-A_F)w.              (4.4)

The first line contains the kernel, normal and surface-area changes; its
second term is the tangential contact term in (3.1). By (2.2), the last term
is exactly ell(G0 R0(A0-A_F)w), including its full reference-kernel projection.
When h=0, (4.4) is precisely the sum of the TWO historical C137 errors.

For the actual field, Green's formula on the shell, retaining the sign at the
inner wall, gives

    1=integral_Gamma+ [Psi_F c_F(w)-h c_F(Psi_F)].      (4.5)

Here the inner contribution is +1 after moving it to the right side: the
actual inner source represents p inside D_-^F. Equivalently, apply Green's
formula on O; the outer sphere integral is
integral_S_R [Psi partial_R p-p partial_R Psi]=ell(p)=1, and the scattered
part has zero bilinear Wronskian with the outgoing Psi. This also proves (4.5)
without assuming a physical field inside a material. The same identity follows
by applying ell to the full Green representation of p in the sphere. All
derivatives of the point test are legitimate because the sphere is separated
from B.

Combining (4.3)--(4.5) yields the signed complex identity

    1=C_F(w)+integral_Gamma+ h[partial_nu+ z-c_F(Psi_F)]. (4.6)

In particular it is invalid to apply the zero-wall C137 identity directly to
the nonmatching actual response and omit the last term. A useful alternative,
which follows by integrating L_F w=0 and L0 z=0, is

    C_F(w)=integral_Omega [(T_F-I)grad w.grad z-k^2(J-1)wz]
                     +integral_Gamma+ (Psi_F-Psi)c_F(w). (4.7)

Equation (4.7) retains the full weighted equation residual; it does not replace
A_F by a self-adjoint operator in unweighted L2.

## 5. Complete outgoing adjoint and its equation/contact residual

Since Z0 is continuous at the interface, integration by parts on Omega and A
gives, for every v in X,

    b_0(v,Z0)=integral_Gamma+ j v,
    f_p(Z0)=1.                                        (5.1)

At Gamma_- the test trace v is zero. At Gamma_+ the two conormals give exactly
j. At S_R the conormal of Psi and the FULL symmetric outgoing DtN cancel.
There is no remaining contact boundary or artificial cut.

Define the scalar and volume form

    D_F=delta b_F(w,Z0),
    delta b_F(v,zeta)=integral_O [(T_F-I)grad v.grad zeta
                                           -k^2(J-1)v zeta].

Then, independently of any matching assumption,

    1=integral_Gamma+ j h+D_F,
    C_F(w)=D_F+integral_Gamma+ h[c_F(Psi_F)-partial_nu+ Psi]. (5.2)

Let Z_F in X be the unique complete outgoing transpose-adjoint solution

    b_F(v,Z_F)=integral_Gamma+ j v for every v in X.    (5.3)

Its strong description is L_F Z_F=0 on Omega and A, zero inner trace, continuous
trace across Gamma_+, and

    nu_+ dot T_F(grad Z_F|Omega-grad Z_F|A)=j,
    partial_R Z_F=Lambda Z_F on S_R.                  (5.4)

For a Hermitian-adjoint formulation the test is conjugate(Z_F) and the
radiation condition is incoming, with Lambda^*=Lambda_in. Calling the
Hermitian adjoint outgoing without this conjugation would change the problem.
The bilinear transpose (5.3) is outgoing and carries the complex-linear ell.

Set Y_F=Z0-Z_F. It satisfies the full equation

    b_F(v,Y_F)=delta b_F(v,Z0).                         (5.5)

This contains a contact residual as well as volume residuals. More explicitly,
put C=T_F-I and rho=J-1. On each of Omega and A,

    L_F Y_F=-div(C grad Z0)-k^2 rho Z0,

using z or Psi for Z0 in the respective piece. The traces of Y_F are continuous,
its inner trace is zero, its outer condition is outgoing, and

    nu_+ dot T_F(grad Y_F|Omega-grad Y_F|A)=(a_F-1)j.  (5.6)

To verify the jump, the tangential gradients of z and Psi agree, so their
gradient difference is nu_+ j. Thus the distributional source in (5.5) has
the surface term nu_+ dot C nu_+ j=(a_F-1)j. There is no double layer. The
coefficients vanish in the fixed sphere collar, and the inner Dirichlet test
removes the inner boundary term; its physical normal source has not been set
to zero. This is the complete adjoint residual, not just its volume part.

The exact load transfer is

    D_F=f_p(Y_F)=1-f_p(Z_F),
    f_p(Z_F)=integral_Gamma+ j h.                      (5.7)

This is not by itself a new inequality. If F has no independently controlled
inverse or coefficient smallness, the signed scalar in (5.7) is still unknown.

## 6. Physical identification under hypothetical matching

Equal actual far fields imply U_-^F[p]=U_+^F[p] throughout the complete outer
exterior by Rellich and connected continuation. The inner-obstacle field is
smooth across the outer wall, hence h=0 and e=U_-^F[p]|Omega_F belongs to the
ENTIRE actual Dirichlet eigenspace. Equations (4.4) and (5.2) then give

    ell(g_e^F)=C_F(w)=D_F=1.                           (6.1)

Conversely, if a complete shell vector e has g_e^F=S_+^F r_e=p in D_+^F, its
two correlated conormals obey the full shell representation

    e=S_+^F r_e-S_-^F q_e in Omega_F,
    0=S_+^F r_e-S_-^F q_e outside closure Omega_F.

The total field p-S_-^F q_e equals e in the whole shell, has zero inner
trace, and is p plus the outgoing scattered field -S_-^F q_e on the whole
inner own exterior. The total field itself is not assigned an outgoing condition.
Exterior uniqueness identifies it with the very same U_-^F[p] used above.
Thus an estimate for D_F obtained BEFORE matching is a valid consumer; it is
not an estimate for a freely chosen or normalized shell vector. All actual
shell resonances and all outgoing modes remain.

## 7. Why passivity does not supply a general sign

The scalar f_p(Z_F) has a direct directional interpretation. Extend Z_F
outgoing beyond S_R and denote its FF4 far field by F_Z. The exterior Green
representation gives

    F_Z(omega)=integral_S_R [Z_F partial_nu exp(-ik omega.x)
                                      -exp(-ik omega.x)partial_nu Z_F],
    f_p(Z_F)=F_Z(-d).                                 (7.1)

The second equality uses the bilinear symmetry of Lambda. It retains the
full direction phase and the FF4 normalization; no angular delta is treated
as an L2 vector. For Z0 the exterior field is Psi and F_Z0(-d)=ell(p)=1.
Thus D_F is the change of one complex adjoint far-field value.

For comparison put W=(Lambda-Lambda^*)/(2i). With the sesquilinear form
a_F(v,zeta)=b_F(v,conjugate(zeta)), real T_F and J give

    Im integral_Gamma+ j conjugate(Z_F)
       =-integral_S_R (W Z_F)conjugate(Z_F)
       =-k/(16 pi^2)||F_Z||L2(S2)^2.                 (7.2)

The positive radiation quantity in (7.2) is not F_Z(-d). Polarizing the same
Green identity for the actual w and Z_F, and writing s_R=(U_F-p)|S_R, gives

    integral_Gamma+ h conjugate(j)
      =integral_S_R [(partial_R-Lambda^*)p]conjugate(Z_F)
          +ik/(8 pi^2) integral_S2 F_s conjugate(F_Z). (7.3)

To check (7.3), subtract conjugate(a_F(Z_F,w)) from a_F(w,Z_F). The volume
terms cancel, leaving -2i integral (W w)conjugate(Z_F). Split w=p+s_R and
combine the p term with (partial_R-Lambda)p. The outgoing cross flux equals
k/(16 pi^2) integral F_s conjugate(F_Z), obtained at infinity from FF4.

Under matching, (7.3) is precisely cancellation of its two mixed terms.
It does not set either term or ||F_Z|| to zero. Rellich requires zero ENTIRE
far field, not its value at -d. Even abstractly a nonzero smooth angular
function such as 1+d.omega can vanish at -d while having positive L2 norm;
this is only a test of the proposed norm-to-point implication, not an
obstacle realization or new physical counterexample.

Nor is delta b_F a positive form. At the pointwise algebraic level a real
Jacobian diag(s,1,1) has T_F=diag(1/s,s,s) and J=s, so T_F-I has both signs
when s!=1. More fundamentally delta b_F(w,Z0) is a bilinear mixed expression,
not a modulus square. This calculation refutes a tensor-positivity inference;
it does not claim to refute any unproved sign theorem for the actual fields.

The general sign route stops here. The next sections use an additional,
explicit reference-direction condition and an independently paid remainder,
not the radiation norm or the desired current source distance.

## 8. The original-p first variation and both complete wall terms

Let V be a real C-infinity compactly supported vector field in B_R(c), zero on
neighborhoods of closure B and S_R. For a real scalar t set F_t=id+tV. Let
w0=U_-^0[p]|O, defined independently of any comparison with the outer solid.
Write M1=||DV||Linf,op. For a nonzero compactly supported V, M1>0.

Define the fixed complex-valued real-linear functional of this direction by

    M_p(V)=integral_O {
       [(div V)I-DV-DV^T]grad w0.grad Z0
                            -k^2(div V)w0 Z0}.        (8.1)

It uses only the fixed original-plane reference response and the fixed
reference adjoint. It does not use w_t, a current source image, or an assumed
matching vector. Its complete boundary form is

    M_p(V)=integral_Gamma- (V.nu_-)q0 partial_nu- z
                         -integral_Gamma+ j V.grad w0,
    q0=partial_nu- w0.                                (8.2)

Here both integrals are on the entire original walls. In particular an outer
tangential displacement is not dropped from the last term.

For a direct proof, if u and v solve L0=0 on one smooth piece, the integrand
in (8.1) is the divergence of

    V(grad u.grad v-k^2uv)
                    -(V.grad u)grad v-(V.grad v)grad u.

Differentiate this vector field: Hessian terms cancel pairwise, and the two
mass derivatives cancel using Delta u=-k^2u and Delta v=-k^2v. Apply this to
(w0,z) on Omega and (w0,Psi) on A. On Gamma_- both fields have zero trace;
with outward normal -nu_- the boundary term is
+(V.nu_-)q0 partial_nu- z. At Gamma_+, w0 and its entire gradient agree from
both sides, the trace of Z0 agrees, and its gradient jump is nu_+ j. The
two interface terms combine to -j V.grad w0. The sphere term is zero because
V vanishes in its collar. This proves (8.2) without a shape-differentiability
theorem or a path on which data match.

Formula (8.2) exhibits the signed linear obstruction: complex products of the
actual original-p source and a distinct reference test remain. There is no
general reason for them to be real, positive, or zero.

## 9. Independently controlled finite remainder

Set C1=26+5k^2 and C2=41+4k^2. For eta=|t|M1<=1/2 the maps F_t are global
orientation-preserving smooth diffeomorphisms: injectivity follows from
|F_t(x)-F_t(y)|>=(1-eta)|x-y|, surjectivity from the contraction solving
x=y-tV(x), and orientation from det(I+tDV)>0. They preserve the required ball
and collar, and their image pairs remain strictly nested CB pairs.

At a point put E=tDV. The determinant expansion gives

    |J-1-tr E|<=3 eta^2+eta^3<=4 eta^2,
    |J-1|<=5 eta,             J<=27/8.

Each of the three principal two-by-two minors is bounded by eta^2. Also
(I+E)^-1=I-E+R with ||R||<=2 eta^2. If K=(I+E)^-1-I, then ||K||<=2 eta, and

    ||B_F-I+E+E^T||
       =||R+R^T+KK^T|| <=8 eta^2.

Consequently

    ||T_F-I-[(tr E)I-E-E^T]||
      <=(7/2+10+27)eta^2 <=41 eta^2.                 (9.1)

For the 7/2 use the sharper determinant remainder 3 eta^2+eta^3. The bound
||T_F-I||<=26 eta follows also from ||B_F-I||<=6 eta and the preceding J
bounds. These are operator norms of matrices. They imply form bounds on X:

    ||delta B_t|| <= C1 M1 |t|,
    ||delta B_t-t B'_0[V]|| <= C2 M1^2 t^2,           (9.2)

where B'_0[V](v,zeta) is the form in (8.1) with w0,Z0 replaced by v,zeta.
Only first derivatives of V enter these bounds; smoothness is retained for
the geometrical and trace identities. No numerical calculation is used.

If theta=M_ext C1 M1|t|<=1/2, the exact exterior resolvent identity gives

    ||w_t-w0||X
       <=2 M_ext C1 M1 |t| ||w0||X,
    ||w0||X<=M_ext L_p.                              (9.3)

The load has not changed because F_t is the identity near S_R. The identity
is (B_t)(w_t-w0)=-delta B_t w0; hence it applies to the actual original-p
response before imposing any outer zero trace.

Expand the exact scalar D_t=delta b_t(w_t,Z0), using (9.2) once and (9.3) on
the remaining term. With the completely specified reference constant

    K_V=M1^2 M_ext L_p Z_* [C2+2 M_ext C1^2]>0,

one obtains

    |D_t-t M_p(V)| <= K_V t^2.                        (9.4)

This is the needed independent remainder estimate. Its right-hand side
contains no current response norm, no current source distance, no moving
spectral gap and no hypothetical matching data. The reduction to a scalar
in (5.7), without (9.1)--(9.4), would not have supplied this estimate.

## 10. Precise quadratic consumer and strict comparison with the old budget

Consider the explicitly defined real vector space

    V_cancel={V as in Section 8 : M_p(V)=0}.            (10.1)

Its defining condition is at most two real linear conditions on fixed
reference data, equivalently the full wall integrals (8.2). For any nonzero
V in this space define the positive symbolic threshold

    t_V=min{1/(2M1), 1/(2 M_ext C1 M1), 1/sqrt(2K_V)}.

For EVERY real t with 0<|t|<=t_V, equations (9.4) and (10.1) give

    |D_t| <= K_V t^2 <=1/2.                           (10.2)

Thus (6.1) is impossible: no entire actual shell vector has g_e^F=p, and the
two actual obstacles F_t(D_-^0), F_t(D_+^0) have different full complex far
fields for the original prescribed p. This is an author candidate for a local
N consumer. It is stronger than a conditional statement that the unknown
desired scalar is <1: (10.1) uses only fixed reference fields, and every
remaining t is covered by the explicit independent bound (10.2).
The bound in (10.2) is for the same actual response w_t=U_-^{F_t}[p] composed
with F_t. The whole-kernel conclusion quantifies over every hypothetical
e in E_{F_t} with g_e^{F_t}=p: Section 6 identifies each such e with the
restriction of that response. No amplitude-independent quadratic bound is
asserted for arbitrary e in E_{F_t}.

The class contains actual wall changes. Choose three nonzero real smooth
normal bump fields V_1,V_2,V_3 on disjoint patches of Gamma_+, extend them in
disjoint outer-wall collars, and make them zero near Gamma_-, B and S_R.
The real linear map (a1,a2,a3) -> sum a_i M_p(V_i) has target C, of real
dimension two, so it has a nonzero real kernel vector. Its field V=sum a_i V_i
is nonzero on the wall because the supports are disjoint. It lies in
V_cancel and moves the outer boundary at first order. This is a construction
of a sufficient-condition class, not a matching pair or a counterexample.
The argument imposes no spectral simplicity and does not require the
deformed shell to remain resonant; whenever it is resonant its full kernel
is retained by the exclusion.

There is a precise sense in which the bound improves the separately estimated
C137 quantity. Fix any such nonzero V. Set

    S_V=||DV+DV^T||Linf(Omega),Frobenius.

For the outer-wall bump construction S_V>0 on Omega: if the symmetric gradient
vanished there, differentiating the Killing equations would make V affine
on the connected shell; its vanishing near the inner wall would make it zero
on the whole shell, contrary to the nonzero outer trace. The following
comparison applies to every cancellation direction for which S_V>0; it is
not claimed for directions supported entirely outside the shell.

Here the historical comparison quantity has its original definition. Write
beta_F=div B_F+B_F grad(log J), where (div B_F)_j=sum_i partial_i(B_F)_ij, and

    d_A(F)=||B_F-I||Linf(Omega),Frobenius+||beta_F||Linf(Omega),
    epsilon_src(F)=C_reg C_tr [||Psi_F a_F-Psi||L2(Gamma_+)
                              +||Psi||L2(Gamma_+) C_R d_A(F)],
    A_*(F)=M_ext L_p/(1-M_ext C1 delta),
    delta=||F-id||C4.

The fixed positive reference constants C_tr and C_reg are C137's proved
normal-trace and pulled-eigenfunction regularity constants. Explicitly, choose
the smooth reference vector field N equal to the shell OUTWARD normal on both
walls; set n=max(1,||N||infty), d_N=max(1,||div N||infty),
h_curv=||div_boundary nu_shell||infty, Cg=2 h_curv d_N+4 h_curv^2 n^2, and
C_ell=sqrt((5+Cg)/2). Then C_tr=sqrt(d_N+2n) and
C_reg=2 C_ell(1+k^2). No current-source quantity enters these constants.

Using (9.1)'s preceding B_F remainder, for all sufficiently small nonzero t,

    d_A(F_t)>=||B_F-I||Linf(Omega),Frobenius
                                     >=(S_V/2)|t|.

Also ||Psi||L2(Gamma_+)>0. Otherwise its whole outer Dirichlet trace would
vanish, outgoing uniqueness outside D_+^0 would give Psi=0 there, contradicting
F_Psi(-d)=ell(p)=1. In the original C137 validity neighborhood, therefore,

    epsilon_src(F_t) A_*(F_t) >= c_V |t|,
    c_V=(C_reg C_tr C_R ||Psi||L2(Gamma_+) S_V/2) M_ext L_p>0.

For 0<|t|<c_V/K_V as well, K_V t^2<c_V|t|. Hence the new independently paid
budget is strictly smaller than the exact separately bounded historical
quantity for all sufficiently small nonzero t in this nonempty class.
This compares bounds on the same hypothetical matching source via its actual
p response. Away from matching C_F(w_t) and D_t differ by the explicit
contact term (5.2); no inequality between those two arbitrary-field scalars
has been asserted.

This order improvement does NOT prove that t_V exceeds the old C4 threshold
for every chosen direction or reference. The proof requires only a small
first derivative for its resolvent remainder, but no particular geometry
outside the historical exclusion class is established here. For the same
reference and protected test/sphere neighborhoods, put N4=||V||C4>0 and let
delta_* be the positive radius supplied by the original C137 neighborhood
theorem. The exact equality ||F_t-id||C4=|t|N4 shows that every fixed legal
direction's sufficiently small tail, |t|<=delta_*/N4, already lies in that
old exclusion neighborhood, whether or not M_p(V)=0. The strict comparison
above is inside the original C137 validity neighborhood; it compares two
sufficient budgets and does not establish a larger excluded geometric set.
No claim of worldwide novelty is made. The useful additional input is the independent
reference first-variation cancellation, not passivity or an automatic
consequence of CB connectedness.
No new finite-t resonant family is exhibited. The statement covers its full
kernel whenever one occurs, but it does not assert that the constructed
linear paths preserve the reference eigenvalue. In particular, this local
bound is not reported as a demonstrated new resonant family beyond C137.
The historical Lemma 7 already has a nonconfocal multiple-resonant family:
its exact spectral scaling preserves the fixed frequency. The newly read
C137_RESONANT_FAMILY_SCOPE card explains that this is not shown to be a
fixed linear path id+tV satisfying M_p(V)=0. This version neither identifies
that historical family with the present direction class nor asserts that
the two classes are disjoint. This is card-level scope attribution, not a
new personal reading or proof of Lemma 7.

## 11. Limits, logical tests and the remaining general problem

The original-p specification is used in w0, f_p, L_p and M_p. For the
reviewed R019 auxiliary input f=tau p+H_k h with a nonzero smooth incoming
part, the same construction would use its complete load f_f, its own
reference response, its own first variation and ell(f) on the left. A
direction in V_cancel for p need not cancel that first variation. Dividing
by tau leaves a 1/|tau| scale in the non-plane load; neither L_p nor (10.2)
can then be copied. Thus this candidate does not assert that an atomic
component is forbidden or that the early auxiliary CB construction is false.

The final reviewed same-p example with common remote materials is not the
image of this complete nested confocal pair. Those common boundaries carry
actual sources and cannot be deleted to make it one. We have not changed or
constructed a physical counterexample. The fixed reference diffeomorphism
class has its original topology, so this result also makes no claim for
different handle types.

C043's capacity-independent lower barrier remains intact. The bound (10.2)
is for a particular adjoint defect, not an upper estimate for its whole
actual H1 plane-distance quantity. No general capacity or arbitrary-reference
extension is obtained, and the sibling's capacity/Mosco task is not taken over.

For a general direction M_p(V) is the retained signed term. Without a
small deformation, a uniform exterior inverse and an independent bound on
the complete residual in (5.5), the general finite-F scalar remains
uncontrolled. The optical identities (7.2)--(7.3) close back to Green
identities. The cancellation class is a precise extra local condition, not
something proved for every original N pair. General N, X, CB and SC remain
OPEN. This complete argument is AUTHOR_UNVERIFIED and awaits main's decision
about any single whole carrying/verification gate.
<!-- END FILE: PROOF.md -->

<!-- BEGIN FILE: RESULT.md -->
# Result of the signed C137 reference-defect probe

2026-10-21 UTC · stage11a round14 correction · execution_backend: PHAROS.
**AUTHOR_UNVERIFIED. No native submission or new fact.**

The complete statement is [STATEMENT.md](STATEMENT.md), with the whole argument
in [PROOF.md](PROOF.md). The frozen round12 files and report are preserved;
[CORRECTIONS.md](CORRECTIONS.md) and [EXACT_DIFF.patch](EXACT_DIFF.patch) record
the bounded changes. This correction is not new mathematical progress.
The candidate gives a narrowly scoped outcome
(a), together with the obstruction to a general positivity argument. The new
candidate consumer is a quadratic local budget on displacement directions
satisfying an independent reference first-variation condition. It is not a
general N consumer.

For the actual inner-obstacle response to the original coefficient-one p,
before any matching assumption, the complete defect transfers to

    D_F = delta b_F(U_-^F[p] composed with F,Z0)
        = f_p(Z0-Z_F)
        = 1-integral_Gamma+ j (U_-^F[p] composed with F)
        = 1-F_ZF(-d).

Z0 is the fixed reference outgoing lift with its ENTIRE kernel projection
removed; j is its full outer interface conormal jump. Z_F is the complete
outgoing transpose-adjoint with that fixed interface source. Its Hermitian
adjoint is incoming. The residual for Z0-Z_F contains both piecewise volume
sources and the interface source (a_F-1)j. The complete actual-field C137 sum
also contains the tangential conormal term and the explicit outer-trace
contact term in PROOF (4.4), (5.2). Under hypothetical source matching the
same shell vector is the actual p response, the outer trace is zero, and
D_F=ell(g_e^F)=1.

For L0=-Delta-k^2 the corrected kernel projection is
Pi L0 w=+sum_j phi_j integral_Gamma+ h partial_nu+ phi_j. The minus signs
in PROOF (2.2) and (4.3) remain correct; the two different trace assignments
in Green's identity explain the distinction. In the source-identification
argument p-S_-^F q_e is the total field; only -S_-^F q_e is outgoing.

For a static family F_t=id+tV, with V real smooth, compactly supported inside
the fixed sphere and zero near the test ball, define the reference functional

    M_p(V)=integral_Gamma- (V.nu_-)q0 partial_nu- z
                           -integral_Gamma+ j V.grad U_-^0[p].

Both complete walls occur; this is the complex-valued real-linear first variation, with
no conjugation and no discarded tangential term. It uses only fixed
reference fields. If M1=||DV||infty, C1=26+5k^2, C2=41+4k^2 and

    K_V=M1^2 M_ext L_p Z_* (C2+2 M_ext C1^2),

where Z_* is the explicit reference upper bound in PROOF (2.4), then

    |D_t-t M_p(V)| <= K_V t^2

whenever |t|M1<=1/2 and M_ext C1 M1|t|<=1/2. This follows from the full
coefficient expansion and exterior resolvent identity, without estimating
the two historical source errors separately.

The real space M_p(V)=0 has codimension at most two. Three disjoint outer-wall
normal bump directions furnish a nonzero member that actually moves the
outer boundary. For every such V and

    0<|t|<=min{1/(2M1),1/(2 M_ext C1 M1),1/sqrt(2K_V)},

the bound is <=1/2 and excludes matching for the original p. When the
symmetric gradient is nonzero on the shell, the exact old separately
estimated epsilon_src(F_t)A_*(F_t) is bounded BELOW by c_V|t| with c_V>0,
whereas this new bound is K_V t^2. Thus it is strictly smaller for all
sufficiently small nonzero t in that nonempty class. This is an asymptotic
improvement of the independently controlled bound; no claim is made that
its threshold is uniformly larger than C137's old threshold.
No deformed resonant family or geometry outside the old neighborhood has
been separately exhibited. The independent quadratic amplitude budget is
for the same actual original-p response U_-^{F_t}[p]. The whole-E_{F_t}
exclusion means that every hypothetical e reproducing p is identified by
complete exterior uniqueness with the restriction of that response, so
each would force D_t=1 and contradict its independently obtained bound.
There is no amplitude-independent quadratic bound for arbitrary e in E_{F_t}.

For the same reference and protected neighborhoods, the old C137 theorem
already covers the sufficiently small tail of every fixed legal direction:
||F_t-id||C4=|t| ||V||C4, so its positive old radius delta_* applies whenever
|t|<=delta_*/||V||C4. The strict budget comparison is made within that old
validity neighborhood; it proves no enlargement of the geometric exclusion
set. Historical Lemma 7 already supplies a nonconfocal multiple-resonant
family through exact spectral scaling. The newly read scope card does not
identify that curve with a fixed linear cancellation path id+tV, nor prove
the classes disjoint. Its history is retained at card scope, without new
personal full-original-proof credit. The corrected candidate remains an
author-level directional budget, pending any authorized complete gate.

The uncontrolled general term is M_p(V), or D_F without a smallness regime.
Optical identities control an integrated radiation norm and retain the mixed
plane/adjoint scattering term; they give no sign or pointwise lower bound for
F_ZF(-d). The candidate has not proved automatic cancellation for arbitrary
geometry. No differing handle type, arbitrary finite deformation, new
physical counterexample, extra measured data, or C043 capacity extension is
claimed. General N, X, CB and SC remain open.

Recommended disposition: main may review this ONE complete candidate for a
single whole gate if the limited quadratic consumer is useful. Do not gate
the routine adjoint identities separately. Do not resume the generic
positivity route without an independent input controlling the full mixed
functional. Source scope and historical receipt limits are in
[SOURCE_SCOPE.md](SOURCE_SCOPE.md).
<!-- END FILE: RESULT.md -->

<!-- BEGIN FILE: SOURCE_SCOPE.md -->
# Corrected source and scope ledger — round14

2026-10-21 UTC · stage11a · execution_backend: PHAROS.
**AUTHOR_UNVERIFIED.** This version preserves the complete round12 ledger
below verbatim, including its exact original identities and reading limits.
Its past-tense reading claims refer to round12, not this correction round.
The new round14 ledger follows it. No card transfers a sibling's primary
reading credit or verifier status to this author.

## Preserved round12 ledger begins

# Exact source and scope ledger

2026-10-21 UTC · stage11a round12 · execution_backend: PHAROS.
The new PROOF.md is AUTHOR_UNVERIFIED. This ledger records actual reading,
not a transfer of a source author's or prior reader's correctness status.

## Current assignment and shared recall

Read own TASK.md, project PROBLEM.md, current expert_guidance/GUIDANCE.md and
materials/n-priority-c043-c137-20261021/USER_REQUEST.txt. Read the last eight
own local-memory notes and last two own events. Used indexed gm_search and
fact_search; did not scan shared-memory, fact-graph or verifier directories.

Read GM8f8b458cada3602d in full. Read search summaries for GM40780721899d6768,
GM3607968fbc3b1512, GM3db666460449428c and GM843dda428788a5d1 to locate the
positive history, existing failures, current assignment and sibling boundary.
No GM finding is used as a verified mathematical premise.

Native fact_get read the complete statement and predecessors of
e069ec44db95bf21 (N/X entrance) and 2abf707933a28273 (complete relative-source
comparison and its limits). The e069 statement was explicitly read back
after combined tool output truncated. These were context and scope inputs;
the new local estimate does not call the 2abf factorization. No proof of
those facts was newly read or resubmitted. Fact-search statements outside
this task, including finite-jet X facts, were not adopted as premises.

## C137 primary historical source

Read with git show from the project-owned fixed history repository:

    materials/rethlas-history-20261021/repository.git
    commit 99e34bc1c748dda09f0130ed9220dc87be4813da
    research/SPRINT-10D-20260905/A01/independent_relay_001/
    continuation_137/activations/20261015T031630Z/
    publication/archives/final_001/files/math/

Actual coverage:

- STATEMENT.md, full text, read again in an untruncated tool result. This
  includes the general full-kernel test, constants, two-error estimate,
  original-plane response and scope. The special triple-resonant family
  statement was read, but its Lemma 7 proof was not used or reviewed.
- PROOF_PACKET_002.md, lines 1--370: the complete Lemmas 1--6, covering
  trace/Dirichlet foundations, reduced inverse, complete sphere DtN and
  exterior inverse, reference annihilator, actual pullback, BOTH source
  errors and physical original-p identification. Lines 1--136 were explicitly
  reread separately after a combined-output truncation; the initial 1--200
  read and separate 195--375 read cover the remaining carrying text.
- ACCEPTANCE.json, full text. It identifies packet001 as wrong and the exact
  packet002 as correct, preserving both. The frozen pending header is not the
  final review status. The accepted scope is the fixed-reference local theorem
  and its stated special family, with general N and CB open.

The historical receipt records packet002 native run
20261015T040241Z_62bfffa4d9dc, statement SHA256
62bfffa4d9dc54ab77179f5b6f2c7b49dc407c028c70810ec512247367e844f4,
proof SHA256
143c26f3a0aeffdd98dc1f4ddb02b027ddbe1296792cc31d76f9a853efcb5b38,
and response SHA256
f37e519bf3d2f218a91d2706cc4eb7ed84c3f3fd9add266d6216d2f2ef350121.
These are quoted receipt bindings, not a newly rerun verifier or certificate.
The full review_002 response and its detailed review were not newly opened.
The reference carrying result remains high-confidence reviewed history;
the new consumer does not inherit its acceptance.

The task's control/launch-20261021/C137_SOURCE_BUDGET_FOUNDATIONS.md was not
yet present on two direct reads during this round. No substitute report was
invented. The original carrying proof itself was read as specified above;
the sibling retains responsibility for its separate missing-review audit.

## Mechanism cards and logical scope tests

Read the full literature/notes/N_affine_remainder_architecture_20261021.md.
Read the full control/launch-20261021/C043_PLANE_DISTANCE_SOURCE_BUDGET.md in
separate portions, including its actual lower barrier, independent capacity
upper budget, anchor change, phase032 distinction and source ledger. No
C043 primary proof or actual response file was newly opened in this round;
the card is used for comparison, not as a new carrying theorem in PROOF.md.

Read control/launch-20261021/N_NEXT_GLOBAL_INPUT_AFTER_HISTORY.md, with the
later signed-weight and C137 sections separately recovered after combined
output truncation. Read the full C093_C095_POSITIVE_REUSE.md card, including
its early-auxiliary addendum, complete remote-source scope and old review
bindings. No R019 physical construction, old certificate or source program
was executed or newly extended. Its primary 2044-line proof was not reread
by this worker; the ledger does not claim that coverage.

Read the mathematical portions of literature/notes/
N_actual_shape_source_evolution_20261021.md and
N_complex_frequency_passivity_20261021.md, including complete-trace,
normal/area and relative-passivity distinctions. Their primary papers were
not newly read or invoked. The current first variation is proved directly
by a piecewise divergence identity and a finite coefficient expansion, not
by attributing a stronger theorem to those papers. The trailing bibliography
of the combined output is not claimed as full reading coverage.

## What is new and what has not been shown

The new author argument is the complete transfer of the combined C137 errors
to an outgoing interface adjoint on the actual original-p response, its
fully retained projections and contacts, the exact two-wall first variation,
and the independently controlled quadratic remainder. It specifies a
nonempty class M_p(V)=0 and a positive threshold, and compares its quadratic
bound with the actual historical separate linear budget on that class.

It does not assume M_p(V)=0 for an arbitrary prescribed pair, does not
produce a uniformly better radius for every reference/direction, and does
not establish any all-CB theorem. No actual shell multiplicity is reduced,
no source density is free, no current shell inverse is taken, and no data
equality is imposed along an intermediate path. The two fields in the
first-variation condition are fixed reference mathematical fields for the
same p. They are not extra measured incident responses.

Zero fact_submit calls, zero subagents/helpers, zero mathematical
computations and zero new physical counterexample work. No external
publication, shared control edit, other worker-private memory access or
new Goal/actor occurred. New files are confined to this worker's assigned
result directory, its own local memory and its required project-level
timestamped worker report. One complete GM finding will carry PROOF.md;
publication receipt records its exact identity separately.

## Preserved round12 ledger ends; round14 addendum

The round14 TASK restricts work to correcting and preserving this candidate.
No extension of the one-body candidate, new theorem, certificate replay,
construction, external search, helper, mathematical computation or native
fact submission is authorized or performed. The full original candidate
directory and worker_report/stage11a/20261021T161353Z.md are unchanged.
The old report's erroneous negative projection at line 36 is corrected in
CORRECTIONS.md and the new timestamped report, not overwritten in place.

Actual new reading, with paths relative to the project root:

- control/launch-20261021/N_SIGNED_CANDIDATE_INDEPENDENT_REVIEW.md,
  all 241 lines, recovered in separate 1--125 and 126--241 reads after an
  initial combined-output truncation. This is sub57's ADVICE_ONLY review,
  not a verifier acceptance of either version of the candidate.
- control/launch-20261021/SIGNED_C137_CORRECTION_NEXT_BOUNDARY.md, full text.
  Its exact correction list and preservation instruction govern this copy.
- control/launch-20261021/C137_RESONANT_FAMILY_SCOPE.md, all 198 lines; the
  ending 173--198 was separately recovered. This is sub55's source-scope
  interpretation, not this author's new reading of the original Lemma 7.
- Own original PROOF.md, all 611 lines; RESULT.md, all 82 lines;
  SOURCE_SCOPE.md, all 120 lines; PUBLICATION.json, full text; own old
  worker_report/stage11a/20261021T161353Z.md, all 153 lines.
- Own TASK.md and the last five entries each of own notes/events. Applied
  query-memory. Indexed gm_search recovered the original integrated
  finding dd5879b55eb3dcf2 and the separate capacity-transfer context.
  Fact-search hits are recall only; none is added as a premise to this
  corrected candidate. No shared-store directories were scanned.

No original C137 S/P, finite certificate, historical verifier response,
Lemma 7 construction, C043 phase032 proof or R019 proof was newly read or
replayed in round14. The original identities and coverage above remain the
exact source ledger. Neither the review's reading list nor the resonant-family
card's reading list is personal original-proof credit. The separate accepted
capacity-transfer result does not authorize or verify this signed candidate.

The corrections change only the two displayed Green-projection signs and
the accompanying explanation, the total/scattered-field wording, the
actual-response/full-kernel quantifiers, and the explicit historical-overlap
scope. A standalone STATEMENT.md is supplied as a restatement of the same
corrected candidate, with no new mathematical claim. All original kernel,
tangential, contact, volume and interface terms, the outgoing transpose /
incoming Hermitian-adjoint distinction, the two-wall M_p(V), and the exact
constants Z_*, C1, C2, K_V and t_V are retained.

The newly read historical scope card records that old C137 Lemma 7 already
has an exact spectrally scaled multiple-resonant nonconfocal family. It
does not identify that curve with the present fixed linear cancellation
paths. The original C4 neighborhood covers every fixed legal direction's
sufficiently small tail. The candidate compares numerical sufficient
budgets there, not geometric exclusion sets. No additional carrying gap
was identified by the bounded downstream sign/quantifier check; this is
an author assessment, not verification. Both the historical dependency
scope and the corrected whole argument still require any gate main elects
to authorize. No native gate was called.

EXACT_DIFF.patch records all edits to the copied manuscript files and the
new standalone statement/correction note. OLD_SHA256SUMS binds the preserved
original files and report. SHA256SUMS binds the corrected S/P/RESULT/SOURCE_SCOPE,
correction note and exact diff. One new native gm_add proof_attempt carries
the complete corrected package as integrated AUTHOR_UNVERIFIED evidence;
PUBLICATION.json records its receipt and exact gm_get readback separately.
The original finding dd5879b55eb3dcf2 remains unchanged and is not a fact.
<!-- END FILE: SOURCE_SCOPE.md -->

<!-- BEGIN FILE: CORRECTIONS.md -->
# Bounded correction record — stage11a round14

2026-10-21 UTC · execution_backend: PHAROS.
**AUTHOR_UNVERIFIED.** This is a correction and preservation task, not new
mathematical progress or a verifier acceptance. No fact_submit was made.

The frozen source is ../N_SIGNED_REFERENCE_DEFECT/, original GM finding
dd5879b55eb3dcf2. Its complete files and the original timestamped report
worker_report/stage11a/20261021T161353Z.md remain unchanged. OLD_SHA256SUMS
records all their baseline hashes. All old line numbers below refer to
those frozen bytes. The corrected manuscript's equation numbers are retained.

| Old location | Correction in the new version |
|---|---|
| PROOF 87--88 | integral phi_j L0 H=+integral Psi partial_nu+ phi_j=0. |
| PROOF 186, (4.1) | Pi L0 w=+sum_j phi_j integral h partial_nu+ phi_j. |
| Old report 36 | The same positive projection is stated in this note and the new report; the old timestamped report is preserved, not silently edited. |
| PROOF 324--325 | p-S_-^F q_e is the TOTAL field. Its scattered part -S_-^F q_e is outgoing. |
| RESULT 64--65 | The quadratic amplitude budget belongs to the same actual original-p response. Every hypothetical e reproducing p is identified with that response; there is no amplitude-independent quadratic estimate for arbitrary e in E_F. |
| PROOF Section 10 and RESULT scope | Make the old C137 coverage of every fixed legal direction's small tail explicit; distinguish its actual spectrally scaled multiple-resonant family from the unproved intersection with fixed linear cancellation paths. |
| New STATEMENT.md | Full standalone restatement of the corrected candidate and its quantifiers, definitions, constants and scope; no new theorem. |
| SOURCE_SCOPE.md | Preserve the entire old ledger verbatim, then record only the actual new reading and correction scope. |

For L0=-Delta-k^2 the common convention is

    integral_Omega (u L0 v-v L0 u)
       =integral_boundaryOmega (v partial_n u-u partial_n v).

With u=phi_j and v=w, the first argument has zero trace and the surviving
outer term is +integral h partial_nu+ phi_j. The analogous H formula has
the same sign. This is not an inner-wall orientation correction: the shell
outward normal on the outer wall is nu_+.

By contrast, in old PROOF 99--101, equation (2.2), u=z and v=R0 f has zero
trace. The surviving term is -integral Psi partial_nu+ R0 f, giving the
original negative ell(G0 R0 f). In old PROOF 197--198, equation (4.3),
integral z f=integral(h partial_nu+ z-Psi partial_nu+ w); solving for the
last flux preserves the original negative volume term. Neither sign is
globally flipped. The positive projections of f and L0 H_h coincide, so
Pi(f-L0 H_h)=0 and the full decomposition (4.2) is unchanged.

The bounded check traced these corrected equalities through the existing
consumer. The full reference projections, (4.4)'s tangential conormal,
(4.6)/(5.2)'s outer-trace contact, the piecewise residual and (a_F-1)j
interface source, the full outgoing transpose and incoming Hermitian
adjoint, both complete wall terms in M_p(V), and every remainder constant
are preserved. In particular C1=26+5k^2, C2=41+4k^2,

    K_V=M1^2 M_ext L_p Z_* (C2+2 M_ext C1^2),
    t_V=min{1/(2M1),1/(2 M_ext C1 M1),1/sqrt(2K_V)}

are unchanged. No newly observed carrying gap emerged from this bounded
sign and quantifier check. This author assessment is not a whole-candidate
verification and does not inherit historical C137's acceptance.

The comparison interval is within old C137's validity neighborhood. For
the same reference and protected neighborhoods,
||F_t-id||C4=|t| ||V||C4 puts every fixed legal direction's sufficiently
small tail in the old positive-radius neighborhood. A smaller quadratic
sufficient budget there does not demonstrate new excluded geometries.
The separate historical Lemma 7 family preserves multiple resonance by
exact spectral scaling; the scope card does not identify it with id+tV,
M_p(V)=0, and does not prove the classes disjoint. This version makes no
new original-proof reading claim for that construction.

EXACT_DIFF.patch is a literal unified diff of every changed manuscript
file against its original, with /dev/null entries for STATEMENT.md and
this correction record. SHA256SUMS binds the corrected text and diff.
One integrated native GM proof_attempt carries the complete corrected
S/P/RESULT/SOURCE_SCOPE and this record; PUBLICATION.json binds its exact
evidence readback and the new required timestamped report. All status
labels remain AUTHOR_UNVERIFIED. Main alone decides any later whole gate;
this round starts no automatic next task.
<!-- END FILE: CORRECTIONS.md -->

<!-- BEGIN FILE: SHA256SUMS -->
5a2a0ccec58328ade1b2e63eebabd8b74a4078de3a3bf407025645c463e3a103  STATEMENT.md
37ae9cd3d892b33a9a505f527b756e860a5200392e8b9ded7d36a497680f12b8  PROOF.md
e8a4c9f76b418a32421fd6b94055c44abca7c1e8dca48b424440232d311b762a  RESULT.md
5b3192ff1592d36fd8cc3b45d1c41ea22796f8841a4544d8cd77f094c9dfd779  SOURCE_SCOPE.md
7bf529d381fe96316744da7091de87f3f2afe9b45abebe7512319607a137905e  CORRECTIONS.md
2bd9c2d763e219b30741b9ad190f4a2e47fed275585b2dbbb4db2e870449d547  EXACT_DIFF.patch
c744f5170ecad5ed065dc273bed3c1568ff2d0970eed1cdc9f70192aea9971e8  OLD_SHA256SUMS
<!-- END FILE: SHA256SUMS -->

<!-- BEGIN FILE: OLD_SHA256SUMS -->
e6224cd995b3894c509c5327439dc98740a96a19561ebab0231a8c09ef220711  results/launch-20261021/N_SIGNED_REFERENCE_DEFECT/PROOF.md
3ffcade3255fad0a6472462f6addf4cee2dd8b95301e2261c716c1b74e4c62df  results/launch-20261021/N_SIGNED_REFERENCE_DEFECT/RESULT.md
b23f15e86122853a46b874a587d627f2df3ae289ebfb9ac9b065ace75303a983  results/launch-20261021/N_SIGNED_REFERENCE_DEFECT/SOURCE_SCOPE.md
da64caf39c07437cc6ee575448565740c66a77b65f788d247f19656b5e54a54c  results/launch-20261021/N_SIGNED_REFERENCE_DEFECT/PUBLICATION.json
cc62a11b13d4cf7a923b8b60eafe9483e35608f44aa98032be04405f41e0a7b7  ../../worker_report/stage11a/20261021T161353Z.md
<!-- END FILE: OLD_SHA256SUMS -->

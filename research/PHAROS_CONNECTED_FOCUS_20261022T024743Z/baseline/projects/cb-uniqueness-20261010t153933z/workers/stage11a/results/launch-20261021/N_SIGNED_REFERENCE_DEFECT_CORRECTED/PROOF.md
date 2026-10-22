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

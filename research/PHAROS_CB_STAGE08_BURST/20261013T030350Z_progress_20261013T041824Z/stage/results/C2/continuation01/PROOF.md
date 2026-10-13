# C2 continuation01 — actual signed source comparison and current connection

AUTHOR CANDIDATE ONLY. This continues the same Stage08/T0/account/model.
The explicit human quota override was actually read at continuation start;
the former 03:33:50 UTC stop is cancelled. No native submission, descendants,
mathematical computation, or physical counterpair search.

## Early formulas saved 2026-10-13T03:47 UTC

Keep the original C2.27, with its coefficient-one plane term:

    K_j=c_j-2 Re <q_j,ell_j>+<q_j,Q_j q_j>.

Here Q_j=K_C,j-K_col,j+M_m is the signed complete source form;
all own fluid, all original wall, and the full resonant response remain.
On the accepted finite joint space, write q_j=Qsrc_j c and Bc=b_p.
Its actual vector is c_p=Gsrc^(-1)g_p, Gsrc=B*B. Define

    l_(j,a)=<q_(j,a),ell_j>,
    H_(j,ab)=<q_(j,a),Q_j q_(j,b)>,
    E_ab=int_Omega_s grad(bar Psi_a).grad Psi_b.

Then E is positive definite (zero gradient on the open collar implies a
zero Helmholtz solution and then zero joint state). The explicit boundary
dual y_j=B Gsrc^(-1)l_j satisfies

    <q_j,ell_j>=<b_p,y_j>,
    ||y_j||^2=l_j*Gsrc^(-1)l_j.

For ANY rho,tau>=0 let H=E+rho R_Fwd+tau R_ED/k; H is positive definite.
The real, computable finite constant

    Lambda_j=||H^(-1/2)H_j H^(-1/2)||_F

gives the proved upper estimate

    K_j <= c_j-2 Re<b_p,y_j>
                     +Lambda_j (E_s+rho Fwd+tau E_D/k).       (C2c.1)

This keeps the signed original-plane term exactly. It is an actual norm
bound, not a definition of a desired infimum. Its constants need not be
small, and it does not establish the target strict loss.

A distinct field-dependent connection is defined from the ORIGINAL own
wall source. Put delta=d.nu, r=|q|^2, j=Im(bar q grad_Gamma q), epsilon>0,
and let theta be a smooth nonnegative wall cutoff supported away from the
fixed collar. Give the compact vector Z_epsilon the wall value

    Z_epsilon|Gamma=-theta delta j/(r+epsilon^2),
    Z_epsilon.nu=0,

using a fixed smooth normal tubular extension. Set v=(d.grad-ik)U,
w=Z_epsilon.grad U, f=(Delta+k^2)w. A full own-exterior calculation gives

    Im int_G bar(v+w) f
           =int_Gamma theta delta^2 |j|^2/(r+epsilon^2).     (C2c.2)

The new wall phase square is thus paid exactly by a volume forcing term.
It is not a free negative correction. The complete proof, derivative
estimates, signed budget comparison, and source-matrix audit follow below.

## 1. Scope and the complete joint source space

Fix the original k,d,p and a hypothetical matching pair at the full
conditional collar entrance of accepted cebbd3205314890e. In particular
there is no assertion that a general smooth crossing has this entrance.
Use an enclosing sphere S_R outside both complete obstacles and the collar.
Let H_joint be the ENTIRE finite space in that fact's proof Section 9:
pairs of own-domain Helmholtz solutions, zero on their respective whole
original walls, whose value and radial derivative agree on S_R. That
section injects this space into the complete filled eigenspace; it does
not identify the two spaces or discard any filled eigenmode.

Choose a basis Psi_a, a=1,...,m, and put

    q_(j,a)=partial_nu_j Psi_(j,a),
    u_a=Psi_a|S_R, t_a=partial_R Psi_a|S_R,
    b_a=t_a-Lambda_out u_a,
    Bc=sum_a c_a b_a,
    G=B*B, g=B*b_p, b_p=(partial_R-Lambda_out)p.

All source inner products use L2(S_R) area measure and are conjugate
linear in the first slot. Smoothness makes them finite. The accepted
source argument gives G>0, and the actual coefficient is

    c_p=G^(-1)g,              B c_p=b_p.                    (C2c.3)

The second equality, including its full range condition, is retained.
The formula G^(-1)g by itself is merely a projection if b_p is not in
range B. No proof below replaces actual source compatibility by that
projection alone. Also b_p is nonzero: b_p=0 would glue the plane to an
entire outgoing Helmholtz solution with the same outer Cauchy data,
whereas a coefficient-one plane is not outgoing.

The complete normal sources of every joint basis pair have equal layer
far fields. To check this without assuming an additional physical input,
extend the difference Psi_(1,a)^0-Psi_(2,a)^0 by zero outside B_R, where
the superscript denotes zero through the own material. Both outer
Cauchy traces cancel, so no sphere distribution occurs. The result h_a
is compactly supported and

    (Delta+k^2)h_a=q_(1,a)delta_Gamma1-q_(2,a)delta_Gamma2.

Since (Delta+k^2)Phi_k=-delta, outgoing uniqueness gives
h_a=-S_1q_(1,a)+S_2q_(2,a). This retains the difference of the two own
fields in every hidden common-fluid component. Consequently the smooth
functions

    F_a(omega)=-int_Gamma_j exp(-ik omega.x)q_(j,a)(x)dS_x

are independent of j. On the ACTUAL state sum c_(p,a)F_a=F. The F_a are
mathematical basis responses, not extra physical incidences or data.

## 2. A positive measured Gram with an explicit source mismatch term

Define Hermitian positive semidefinite matrices

    R_F,ab=k^2/(8pi^2) int_S2 (1-d.omega) bar F_a F_b,
    R_D,ab=k^2/(16pi^2) int_S2 (1-d.omega)^2 bar F_a F_b,
    R_B=2k(R_F-R_D)
       =k^3/(8pi^2) int_S2 [1-(d.omega)^2] bar F_a F_b.

On c_p their values are respectively Fwd, E_D/k, and

    B_meas=2k Fgap>0.                                     (C2c.4)

Use a different name B_meas for this scalar to distinguish it from the
source map B. Each matrix has the same kernel, namely F_c=0. Indeed its
weight is positive away from at most two points, and F_c is continuous.
We do NOT assert that this kernel is zero on the joint space.

Let P_p be orthogonal projection in L2(S_R) onto the span of b_p. The
complete incident-source mismatch matrix is explicitly

    D_p=B*(I-P_p)B=G-g g*/||b_p||^2 >=0.                   (C2c.5)

For any fixed gamma>0 and for R equal to R_F, R_D, or R_B, set

    H_R=R+gamma D_p.                                      (C2c.6)

Claim: H_R is POSITIVE DEFINITE, although R can be singular.

Proof. A vector c in its kernel satisfies F_c=0 and Bc=lambda b_p for
one complex lambda. On each own domain, glue Psi_(j,c) outside S_R to
lambda p plus the outgoing exterior solution whose Dirichlet trace is
u_c-lambda p. Its radial derivative is Lambda_out u_c+lambda b_p=t_c;
thus the Cauchy data match. This is a genuine global own-exterior field
with incident lambda p, zero complete original wall, and own conormal
q_(j,c). The full source representation is -S_jq_(j,c) for its scattered
part. This follows by zero extension and outgoing uniqueness, exactly
as in the accepted original-source proof; no interior inverse is used.
Its far field is F_c=0, so Rellich and continuation in the connected own
exterior make the scattered field zero. Its total field is lambda p.
Since p never vanishes and the complete wall is nonempty, lambda=0.
Own-exterior uniqueness, or the already proved injectivity of B, now
gives c=0. This proves the claim. No hypothetical physical pair or
nonradiating density was constructed during this argument.

On the unchanged ACTUAL source, the extra positive term costs exactly
zero:

    c_p*D_p c_p=0,
    c_p*H_RF c_p=Fwd,
    c_p*H_RD c_p=E_D/k,
    c_p*H_RB c_p=B_meas.                                  (C2c.7)

Thus the following is a genuine, fully paid finite comparison, for any
Hermitian matrix T and ALL joint coefficients c:

    |c*T c| <= L_R(T) [c*R c+gamma||(I-P_p)Bc||^2],
    L_R(T)=||H_R^(-1/2) T H_R^(-1/2)||_F < infinity.      (C2c.8)

To prove it, put z=H_R^(1/2)c, diagonalize the Hermitian matrix in the
norm, and use its operator norm <= its Frobenius norm. For T>=0 there
is the also explicit, sometimes simpler coefficient

    c*T c <= tr(H_R^(-1)T)
                       [c*R c+gamma||(I-P_p)Bc||^2].     (C2c.9)

Its proof is that the largest nonnegative eigenvalue is at most the sum
of all eigenvalues. These coefficients are finite integrals and ordinary
finite matrix operations, not an infimum of the desired budget. They
are particular to the two walls, k,d, the chosen source norm and the
COMPLETE joint space. No uniformity over obstacles or favorable size
has been proved.

## 3. The actual compact C2.27, with its plane term retained

Here the joined cylinder and compact connection are fixed. The full
connection theorem has now independently appeared in the native graph
as 84c2acee94fbc236; its entire statement and proof were read in this
continuation. Its accepted scope is the full fixed connection/fee
theorem, not a compact source upper estimate.

Use its definitions B_0=2sym D_y V, A=B_0+M_C, W_C, X_infty=d+V+C,
and Z_j=G_j minus closure(Omega_s). To make the C2.27 input completely
explicit, put

    D_C(x)=diag(A_-(x)-(B_0)_-(x),(W_C(x))_-),
    P(x)=(grad p(x),p(x)),
    T_j(x,y)=(grad_x Phi_k(x-y),Phi_k(x-y)),
    m_j=[-X_infty.nu_j]_+-[-(d+V).nu_j]_+.

Then

    c_j=int_Zj P*D_C P,
    ell_j(y)=int_Zj T_j(x,y)*D_C(x)P(x) dx,
    K_C,j(y,z)=int_Zj T_j(x,y)*D_C(x)T_j(x,z) dx,
    K_col,j(y,z)=int_Omega_s grad_yperp bar Phi_k(x-y)
                         (B_0)_-(x) grad_yperp Phi_k(x-z) dx,
    Q_j=K_C,j-K_col,j+M_mj.

The subscript yperp here denotes the transverse derivative in the
FIELD variable x, not differentiation of a source point. At a sheet,
these kernels are weak quadratic forms, not bounded pointwise kernels.
All their matrix entries below are finite. Indeed every q_(j,a) is
smooth on a compact smooth wall, and the absolute gradient kernel is
bounded by a constant times |x-y|^(-2)+|x-y|^(-1). A finite system of
smooth wall charts gives the bound C(1+|log dist(x,Gamma_j)|) for the
absolute surface integral near that wall: its radial model is
integral_0^a rho/(rho^2+t^2) d rho. The square of this bound is locally
integrable in x. Away from the wall the field is smooth. This suffices
for every compact volume matrix entry and for the removed collar term;
no pointwise boundedness claim for the kernel is needed. In particular
no common hidden-fluid field has been substituted.

Define the FINITE entries

    l_(j,a)=<q_(j,a),ell_j>,
    T_(j,ab)=<q_(j,a),Q_j q_(j,b)>.

T_j is Hermitian but not asserted positive. Expanding U_j=p-S_jq_j
on its OWN domain gives exactly

    K_j=c_j-2 Re(c_p*l_j)+c_p*T_j c_p.                    (C2c.10)

No optical theorem sets the middle term to zero. An actual boundary
dual for it, with no variational existence gap, is

    y_j=B G^(-1)l_j,
    B*y_j=l_j,
    ||y_j||^2=l_j*G^(-1)l_j,
    c_p*l_j=<b_p,y_j>.                                  (C2c.11)

The identities follow by direct multiplication. In particular the
source cross term is still signed and entirely explicit. Combining
(C2c.8) with (C2c.10) proves, for each of the three measured scalars
R_act in {Fwd,E_D/k,B_meas},

    |K_j-[c_j-2 Re<b_p,y_j>]|
                              <=L_R(T_j) R_act.         (C2c.12)

This is a reverse upper comparison, not an inference from MAIN02's
lower bound. It applies to the full original C2.27, including all
resonant coordinates and hidden-fluid entries.

One can also include the plane term in the same homogeneous matrix
without dropping it. Put alpha=g/||b_p||^2. On the actual state
alpha*c_p=1 by Bc_p=b_p. Define

    Khat_j=T_j-l_j alpha*-alpha l_j*+c_j alpha alpha*.

For arbitrary c this is the complete source form with the explicitly
chosen mathematical plane coefficient sigma(c)=alpha*c. Its value at
c_p is exactly the coefficient-one original form. Therefore

    K_j=c_p*Khat_j c_p,
    |K_j|<=L_R(Khat_j) R_act.                            (C2c.13)

The rank-one and rank-two terms in Khat_j ARE the original plane
constant and signed linear term. They have not been suppressed by
calling this a homogeneous form. Away from c_p no field with incident
sigma(c)p is asserted to solve the physical boundary problem.

For comparison with the earlier saved estimate, the collar matrix
E_ab=int_Omega_s grad bar Psi_a.grad Psi_b is positive definite. Zero
gradient on that open set gives a constant field there; k>0 and the
Helmholtz equation make that constant zero. Unique continuation and
the outer common Cauchy traces give zero on both connected own domains.
Thus (C2c.1) is valid. More generally replace H_R by

    H=E+rho R_F+tau R_D+gamma D_p,
    c_p*Hc_p=E_s+rho Fwd+tau E_D/k,

for rho,tau>=0 and gamma>=0. The same proofs yield the explicit
combined energy comparison. No radiation coercivity or spectral gap
was assumed to obtain these bounds.

## 4. A proved reverse comparison for MAIN02 and the complete budget

On each COMPLETE original wall set delta=d.nu and define finite PSD
matrices

    A_(j,ab)=int_Gamma_j (1-delta^2) bar q_(j,a) q_(j,b),
    D_(j,ab)=int_Gamma_j
                   grad_Gamma bar q_(j,a).grad_Gamma q_(j,b).

For the actual q_j, j_j=Im(bar q_j grad_Gamma q_j) and
J_j=int_{q_j!=0}|j_j|^2/|q_j|^2, with zero value at q_j=0, satisfy

    A_j=c_p*A_j c_p,
    J_j<=c_p*D_j c_p.                                   (C2c.14)

The second inequality is pointwise Cauchy--Schwarz and is legitimate
at zeros. Apply (C2c.9) with R=R_B. With the explicit nonnegative
constants a_j=tr(H_RB^(-1)A_j) and d_j=tr(H_RB^(-1)D_j),

    A_j<=a_j B_meas,       J_j<=d_j B_meas,
    A_j J_j<=a_j d_j B_meas^2.                           (C2c.15)

For clarity the symbol A_j on the left denotes the scalar wall
integral, and in each trace it denotes its printed finite matrix.
This proves a reverse comparison BEFORE using one; it does not reverse
the direction of Cauchy--Schwarz. The direct Green identity in MAIN02,
rederived in Section 5 below, gives the other side:

    B_meas^2/4<=A_j J_j<=a_j d_j B_meas^2.               (C2c.16)

Consequently a_j d_j>=1/4 whenever the hypothetical actual state exists.
There is no reason supplied here for either constant to be small.

One can bound the ENTIRE joined budget as well, without hiding its
plane cross term. For every basis index put

    V_(j,a)(x)=bar alpha_a p(x)-S_jq_(j,a)(x).

Then sum c_(p,a)V_(j,a)=U_j on G_j. Define the positive matrix

    Nmat_(j,ab)=int_Zj [grad bar V_(j,a) (M_infty)_-
                                  grad V_(j,b)
                    +(W_C)_- bar V_(j,a)V_(j,b)]
       +int_Gamma_j [-X_infty.nu_j]_+
                                  bar q_(j,a)q_(j,b).

Every entry converges. Outside the compact connection the strain is
transverse on a fixed cylinder, grad_perp p=0, and each differentiated
single layer is O(|t|^-2) there, by differentiating its compact smooth
source kernel. Thus the tail is integrable for every basis vector.
All own hidden fluid and both full sources remain in their respective
matrices. Since each weight is positive semidefinite, Nmat_j>=0 and

    N_infty,j=c_p*Nmat_j c_p
       <=C_R,j R_act,    C_R,j=tr(H_R^(-1)Nmat_j).       (C2c.17)

This supplies a concrete finite upper estimate, but not the REQUIRED
one. In the accepted zero-fee cylinder class, 84c2 gives

    C_R,j R_act >= N_infty,j >= E_s/2+Fwd.               (C2c.18)

For example C_RF,j>=1+E_s/(2Fwd). It would be invalid to replace this
proved geometry/source coefficient by 1, or infer the favorable
E_D/k coefficient from positivity of H_R. The first unpaid assertion
is a genuinely stronger signed estimate on Khat_j and the baseline
matrices that defeats this source demand. Equations (C2c.12)--(C2c.17)
prove finite comparison and kernel control, not that assertion.

## 5. A different, field-dependent tangential connection

This construction works on any one original smooth complete wall. All
fields in the proof are that wall's actual own-exterior fields. Fix a
smooth nonnegative theta on Gamma supported at positive distance from
the prescribed closed collar, with 0<=theta<=1, and epsilon>0. Put

    r=|q|^2, j=Im(bar q grad_Gamma q), delta=d.nu,
    Z_Gamma=-theta delta j/(r+epsilon^2).                (C2c.19)

This is a real smooth tangent vector; it divides by neither q nor its
phase. Choose a tubular radius small enough that its supporting tube
misses the collar. In signed normal coordinates x=y+t nu(y), multiply
Z_Gamma(y) by a real smooth cutoff chi(t), supported inside that tube
and equal to one at zero. Extend by zero. This is a global smooth
compact vector Z with Z.nu=0 on the entire own wall, identically zero
near the prescribed collar. A fixed legal base connection X_0 can
therefore be changed to X_0+lambda Z, with the same scalar a_0, for
every real lambda. This is a field-dependent connection distinct from
C1's fixed cylinder. It need not be tangent to the OTHER original wall;
that other wall's budget, if considered, retains its changed full term.

Set

    v=(d.grad-ik)U,
    w=Z.grad U,
    f=(Delta+k^2)w=(Delta Z).grad U
                            +2 sum_ai (partial_a Z_i)partial_ai U.
                                                               (C2c.20)

The full original p is included in f; the compact correction w is not
claimed to annihilate p. It is a mathematical test, not an added
illumination. The field v+w is outgoing with the same FF4 derivative
amplitude ik(d.omega-1)F as v, since w is compactly supported.

On the whole original wall the exact traces are

    v=delta q,
    partial_nu v=d_T.grad_Gamma q-H_Gamma delta q-ikq,
    w=0,
    partial_nu w=Z_Gamma.grad_Gamma q+(nu.DZ.nu)q.        (C2c.21)

Here H_Gamma=div_Gamma nu and d_T=d-delta nu. The second formula follows
from the zero-wall Helmholtz equation. For the fourth, differentiate
Z.grad U normally; Z is tangent and Hess(U)(nu,tangent) is the
tangential derivative of q, since grad U=q nu on the zero wall.
All coefficients multiplying q in its last summand are real.

The outgoing imaginary Green flux is E_D. For v it gives

    E_D=int_Gamma delta [d_T.j-k|q|^2].                  (C2c.22)

For v+w, remembering that the outward normal of fluid is -nu, it gives

    Im int_G bar(v+w) f
      =E_D-int_Gamma Im[bar v(partial_nu v+partial_nu w)]
      =-int_Gamma delta Z_Gamma.j
      =int_Gamma theta delta^2 |j|^2/(r+epsilon^2)
      =:Q_epsilon(theta)>=0.                           (C2c.23)

This proves the saved formula (C2c.2), including its sign. The self
term Im int bar w f is zero because w is compact and has zero whole
wall trace. Scaling Z by lambda scales the complete imaginary forcing
payment by lambda; no hidden quadratic gain occurs. Reversing the sign
of the chosen current therefore reverses BOTH the wall change and its
volume payment.

For completeness the measured current relation is also derived here.
For a real constant vector e, use v_e=(e.grad-ik d.e)U, whose incident
part cancels. Its traces are (e.nu)q and
e_T.grad q-H_Gamma(e.nu)q-ik(d.e)q. Imaginary Green gives

    int_Gamma (e.nu)[e.j-k(d.e)|q|^2]
      =k^3/(16pi^2) int_S2 [e.(omega-d)]^2|F|^2.

Sum for two orthonormal e in d-perp. The left side is
int(P nu).j=-int delta d_T.j, where P=I-d tensor d and nu.j=0.
It follows that

    -2 int_Gamma delta d_T.j=B_meas.                   (C2c.24)

Weighted Cauchy--Schwarz gives MAIN02's A_jJ_j>=B_meas^2/4, with all
zeros retained, and supplies an even more directly relevant bound.
Put

    B_theta=-2int_Gamma theta delta d_T.j,
    A_theta,epsilon=int_Gamma theta |d_T|^2(r+epsilon^2).

Then whenever B_theta is nonzero,

    Q_epsilon(theta)>=B_theta^2/(4 A_theta,epsilon)>0.  (C2c.25)

The proof pairs sqrt(theta)d_T sqrt(r+epsilon^2) with
sqrt(theta)delta j/sqrt(r+epsilon^2). Its denominators are strictly
positive. As epsilon decreases to zero, Q_epsilon increases to
int_{q!=0}theta delta^2|j|^2/|q|^2 and is bounded above by
int theta delta^2|grad_Gamma q|^2. Thus no nodal set or circulation is
deleted in the limit. The limiting vector Z need not be smooth or even
bounded, and is NOT substituted for the legal epsilon>0 connection.

For the shrinking exact collar, theta_s can be chosen zero on a
neighborhood of its wall portions and one outside a slightly larger
tube of the crossing circle. This circle has wall area zero, and j is
bounded on the full wall. Hence B_theta_s tends to B_meas. For each
fixed actual pair and sufficiently small s it is at least B_meas/2.
Consequently

    Im int_G bar(v+w)f
          >=B_meas^2/[16(A_j+epsilon^2 area(Gamma))].   (C2c.26)

All these compact tests thus have a definite positive source payment;
they do not turn the measured current into an uncharged negative
budget correction. The region of integration is the complete G, so
all hidden fluid and any resonant response are already included.

## 6. All connection derivatives and budget changes are paid

Here are quantitative bounds, so that (C2c.19) is not only a formal
phase prescription. Write G_a=sup_Gamma|nabla_Gamma^a q|, a=1,2,3,
using intrinsic covariant derivatives. For v_epsilon=j/(r+epsilon^2),
ordinary product differentiation gives

    |j|<=sqrt(r)G_1,
    |nabla j|<=G_1^2+sqrt(r)G_2,
    |nabla^2 j|<=3G_1G_2+sqrt(r)G_3,
    |nabla r|<=2sqrt(r)G_1,
    |nabla^2 r|<=2G_1^2+2sqrt(r)G_2.

No derivatives are commuted. These formulas are for the one-form
current; raising its index is parallel for the induced metric. Using
sqrt(r)/(r+epsilon^2)<=1/(2epsilon),
r/(r+epsilon^2)^2<=1/(4epsilon^2), and
sqrt(r)/(r+epsilon^2)^2<=1/(2epsilon^3), one obtains the safe bounds

    V_0:=||v_epsilon|| <=G_1/(2epsilon),
    V_1:=||nabla v_epsilon||
             <=G_2/(2epsilon)+3G_1^2/(2epsilon^2),
    V_2:=||nabla^2 v_epsilon||
             <=G_3/(2epsilon)+6G_1G_2/epsilon^2
                                      +6G_1^3/epsilon^3. (C2c.27)

For example the second derivative of the reciprocal contributes
-j nabla^2 r/(r+epsilon^2)^2 and
2j nabla r tensor nabla r/(r+epsilon^2)^3; both terms are included in
V_2. Let h=theta delta and h_a=||nabla_Gamma^a h||. Intrinsic derivative
bounds for the prescribed wall vector are then

    W_0=h_0 V_0,
    W_1=h_1 V_0+h_0 V_1,
    W_2=h_2 V_0+2h_1 V_1+h_0 V_2.                       (C2c.28)

To pass from this tangent field to its ambient vector components, let
K_0=||II||, K_1=||nabla_Gamma II|| for the complete smooth wall. The
Gauss formula bounds its first two ambient derivatives along the wall
by

    W_1^amb<=W_1+K_0 W_0,
    W_2^amb<=W_2+3K_0 W_1+(K_1+2K_0^2)W_0.

These follow by differentiating the Gauss formula without commuting
derivatives and using Hilbert--Schmidt tensor norms. Here is an explicit
control of the extension: let pi and t denote the nearest-wall projection
and signed distance on the fixed tube, let L_1=||D pi||_op, and let L_2 bound
its covariant second derivative as a map into Gamma. Both are finite
on a tube strictly smaller than the smooth normal tubular radius;
D pi restricted to a parallel tangent plane is (I+t D_Gamma nu)^(-1).
One can for example choose the tube so |t|K_0<=1/2, giving L_1<=2;
its differentiated displayed inverse and the bounded derivative of
II give L_2. Let T_2=||D^2t|| and chi_a=||chi^(a)||. Chain and product
rules for Z=chi(t)Z_Gamma(pi) give

    Z_0:=||Z||<=chi_0 W_0,
    Z_1:=||DZ||_F<=chi_1 W_0+chi_0 L_1 W_1^amb,
    Z_2:=||D^2Z||_F
      <=(chi_2+chi_1 T_2)W_0
        +(2chi_1 L_1+chi_0 L_2)W_1^amb
        +chi_0 L_1^2 W_2^amb.                          (C2c.29)

All tensor norms except the explicitly indicated L_1 operator norm are
Hilbert--Schmidt norms. These are fixed ordinary geometry/cutoff constants, not desired
energies renamed. If the tube width shrinks with the collar, chi_1,
chi_2 carry its inverse first and second powers; h_1,h_2 carry every
derivative of theta_s. No uniform small-collar claim is made.

Let K be the compact support of Z in the own exterior. Equation
(C2c.20) and the product rule now give paid bounds

    ||w||_2<=Z_0 ||grad U||_(L2(K)),
    ||grad w||_2<=Z_1||grad U||_(L2(K))
                                  +Z_0||Hess U||_(L2(K)),
    ||f||_2<=sqrt(3)Z_2||grad U||_(L2(K))
                                  +2Z_1||Hess U||_(L2(K)). (C2c.30)

Every field derivative here is the original smooth own-domain field;
all these finite constants exist for fixed epsilon,s. Neither a
uniform epsilon->0 bound nor an inverse on a resonant complement is
being assumed.

Finally consider the ACTUAL multiplier budget under X_0+lambda Z,a_0.
Since the scalar is unchanged, its coefficient increments are

    Delta M=lambda[2sym DZ-(div Z)Id],
    Delta W=lambda k^2 div Z.                           (C2c.31)

The collar is unchanged and the own-wall normal speed is unchanged
EVERYWHERE. For symmetric A,B,
||A_--B_-||_F<=||A-B||_F: expand in eigenbases of A and B and apply the
scalar 1-Lipschitz inequality to every pair of eigenvalues, as in the
original C2.24. This is not operator convexity. Since
||2sym DZ-(div Z)Id||_F<=5||DZ||_F and
|div Z|<=sqrt(3)||DZ||_F, it follows that

    |N_j[X_0+lambda Z,a_0]-N_j[X_0,a_0]|
       <=|lambda|int_K ||DZ||_F
                        [5|grad U|^2+sqrt(3)k^2|U|^2]. (C2c.32)

This is a full derivative-paid finite budget estimate. Its right side
has no favorable sign and includes every own fluid component. Compact
stress conservation also gives exactly

    int_G [grad bar U(2sym DZ-(div Z)Id)grad U
                              +k^2 div Z |U|^2]=0,     (C2c.33)

because the full wall flux Z.nu |q|^2 is zero and there is no outer
flux. Thus this field-dependent connection changes the split into
positive and negative parts, while its complete signed load remains
fixed. The phase-current square in (C2c.23) cannot supply a sign for
(C2c.32); they are different complete identities.

## 7. Exact audit of the penalty parameter: no hidden optimization gain

The finite constants above are invariant under a change of the complete
joint basis. If c=S c_new, then H,T change to S*HS,S*TS; their normalized
Hermitian matrices are unitarily conjugate, using the unitary map
H^(1/2)S(S*HS)^(-1/2). Thus the Frobenius and trace coefficients cannot
be made small by a convenient rescaling of source coordinates.

There is also an exact Schur audit of the positive penalty gamma. Under
the actual compatibility Bc_p=b_p, injectivity of B gives

    ker D_p=span{c_p}.

Set n=c_p/||c_p|| and split coefficient space as span{n} plus its
Euclidean orthogonal complement. In this splitting write

    R=[[r,v*],[v,R_perp]], D_p=[[0,0],[0,D_perp]],
    C_gamma=R_perp+gamma D_perp,
    s_gamma=r-v*C_gamma^(-1)v.

Here r=R_act/||c_p||^2>0, D_perp>0, and the already proved H_R>0
gives s_gamma>0. If m=1, all perpendicular blocks are empty and the
following formulas have their evident scalar meaning. Direct block
multiplication, not a convexity assumption, gives

    H_R^(-1)=[[s_gamma^(-1),
                        -s_gamma^(-1)v*C_gamma^(-1)],
               [-C_gamma^(-1)v s_gamma^(-1),
                 C_gamma^(-1)+C_gamma^(-1)v s_gamma^(-1)
                                            v*C_gamma^(-1)]].
                                                               (C2c.34)

As gamma tends to infinity, C_gamma^(-1) tends to zero, s_gamma tends
to r, and H_R^(-1) tends to n n*/r. Consequently the PRINTED finite
comparison coefficients obey the exact limits

    tr(H_R^(-1)Nmat_j) -> N_infty,j/R_act,
    L_R(Khat_j) -> |K_j|/R_act.                         (C2c.35)

For the second identity square the Frobenius norm to obtain
tr(H_R^(-1)Khat_j H_R^(-1)Khat_j) and take the finite matrix limit.
Thus sending this penalty to infinity merely recovers the unknown
same-source value. It does not produce an independent strict bound.
The proved finite comparison should not be presented as an optimized
solution of the original budget problem, or as a new desired infimum.

## 8. MAIN04 follow-up: a stronger complete measured phase-layer fee

After the first whole proof was saved, MAIN04 was supplied through the
existing C2 FOLLOWUP and actually read. The connection in that note is
DIFFERENT from (C2c.19): it is the regularized bulk phase vector

    H_epsilon=Im(bar U grad U)/(k(|U|^2+epsilon^2)),
    X_epsilon=X_base+c H_epsilon,                       (C2c.36)

with fixed smooth real X_base, fixed smooth scalar a, and fixed smooth
c>=0. The coefficients may be completed outside the wall neighborhood
by their full legal cutoffs. This section audits its wall-layer cost;
it does not add that cost to the forcing cost of the DIFFERENT test in
Section 5. All own fluid outside the layer still remains in the full
budget. If Omega_s is removed from that budget, the layers counted
below must lie in its retained region. The actual c=1-eta, with eta=1
near the whole closed collar, has exactly this property.

Fix a compact wall patch on which Q=|q|>=q0>0. Write n>0 for physical
normal distance into the OWN exterior. The zero-wall Helmholtz equation
and its smooth Taylor expansion give, uniformly on this patch,

    U=nq-H_Gamma n^2 q/2+O(n^3),
    Im(bar U grad_T U)=n^2 j+O(n^3),
    Im(bar U partial_n U)=O(n^3).

The coefficient of n^2 in the normal current is real because the
second normal coefficient is the REAL multiple -H_Gamma q/2. Put

    a_epsilon=n^2 Q^2/(n^2 Q^2+epsilon^2), v=j/Q^2.

The tangential part of H_epsilon is a_epsilon v/k+O(n a_epsilon),
and its normal derivative is a_epsilon' v/k+O(1). Here

    a_epsilon'=2nQ^2 epsilon^2/(n^2Q^2+epsilon^2)^2.

The error is uniform: n a_epsilon'<=1/2, the denominator correction
from |U|^2=n^2Q^2(1+O(n)) has a bounded differentiated error, and Q is
bounded below. Tangential derivatives of H_epsilon and its normal
component's normal derivative are also bounded. The latter follows
by differentiating O(n^3)/(n^2Q^2+epsilon^2) with its smooth numerator.
Thus the ENTIRE strain and scalar potential obey

    M_epsilon=(c a_epsilon'/k)(nu tensor v+v tensor nu)+O(1),
    W_epsilon=k^2(div X_epsilon-a)-Delta a/2=O(1).       (C2c.37)

There is no singular divergence: nu.v=0, so the displayed mixed
matrix has trace zero. Derivatives of c multiply bounded H_epsilon
and do not introduce a new epsilon^(-1) term. Replacing c(y,n) by
c(y,0) costs O(n a_epsilon'), included in the O(1) remainder.

For b tangent, nu tensor b+b tensor nu has eigenvalues |b|,-|b|,0
and nu.M_-nu=|b|/2. Since grad U=q nu+O(n), the actual negative
gradient density in (C2c.37), INCLUDING its Jacobian, is

    c(y,0)a_epsilon'|j|/(2k)+O(n a_epsilon'+1).

The Frobenius Lipschitz estimate for the negative part proves this
without matrix convexity. The elementary substitution t=nQ/epsilon
gives

    int_0^delta a_epsilon' dn ->1,
    int_0^delta n a_epsilon' dn<=pi epsilon/(2q0).

At each fixed n>0 all regularized coefficients converge; the remaining
bounded error therefore has an ordinary limit after subtraction of
the displayed singular term. It contributes O(delta), while the
second displayed error tends to zero. The scalar negative density is
bounded on the fixed patch and contributes a vanishing integral too.
Consequently, for every such retained patch K,

    lim_(delta->0) lim_(epsilon->0)
       int_(K x(0,delta))
          [grad bar U (M_epsilon)_- grad U
                                +(W_epsilon)_-|U|^2]
                 =(1/(2k))int_K c|j|.                  (C2c.38)

Exhaust the noncritical set by compact patches, or by finite unions
with disjoint interiors. All full-budget contributions are
nonnegative. The current vanishes at q=0, so regularity of the finite
measure c|j|dS and (C2c.38) prove

    liminf_(epsilon->0) N_epsilon
                          >=(1/(2k))int_Gamma c|j|.    (C2c.39)

This is a global LOWER bound. No uniform estimate at the critical set
or equality for the full budget follows from this argument.

The source consumer in MAIN04 can be improved by a factor of two.
Equation (C2c.24), tangency nu.j=0, and
2|d.nu|sqrt(1-(d.nu)^2)<=1 give

    B_meas=|-2int_Gamma delta d_T.j|
              <=int_Gamma 2|delta||d_T||j|
              <=int_Gamma |j|,
    (1/(2k))int_Gamma |j|>=Fgap.                        (C2c.40)

This uses the tangential component of Pnu rather than its larger
ambient length. For actual c=1-eta on the full wall, (C2c.39) therefore
gives Fgap-(1/(2k))int eta|j|, retaining the exact collar subtraction.

There is a further concrete matrix improvement using the SAME full
measured F. The accepted edce6d1507222d53 complete force vector is

    Q_force=int_Gamma nu|q|^2
             =k^2/(8pi^2)int_S2 (omega-d)|F|^2.

That statement and its carrying proof equation (3.7) were freshly read.
Polarizing the arbitrary-e derivative Green identity already proved
in Section 5 yields

    int_Gamma sym(nu tensor j)
       =k sym(d tensor Q_force)
        +k^3/(16pi^2)int_S2(omega-d) tensor(omega-d)|F|^2
       =k^3/(16pi^2)int_S2
                        (omega tensor omega-d tensor d)|F|^2
       =:C_rad.                                        (C2c.41)

Thus C_rad is a measured real symmetric 3-by-3 matrix and has trace
zero. Let P=I-d tensor d. Its restriction A_perp=P C_rad P to d-perp
is positive definite: for a nonzero transverse e, (e.omega)^2|F|^2
has positive integral, because continuous nonzero F is nonzero on
some open patch and e.omega cannot vanish on an open sphere patch.
Also

    d.C_rad.d=-kFgap=:-a_*,  a_*>0,
    tr A_perp=a_*.

Hence C_rad has exactly two positive eigenvalues and one negative
eigenvalue -r, r>0. If n is a real unit eigenvector for the latter,
the same pointwise tangent inequality in the direction n gives

    2r=-2n.C_rad.n
       =-2int_Gamma(n.nu)(n.j)<=int_Gamma |j|.          (C2c.42)

This is equivalently the nuclear-norm estimate, proved here directly
without importing a matrix convexity claim. It implies r>=a_* by the
Rayleigh quotient at d. More explicitly, put m=P C_rad d. The block
form relative to d-perp plus d is [[A_perp,m],[m*,-a_*]]. Since
A_perp+rI is invertible, its negative eigenvalue equation is

    r=a_*+m*(A_perp+rI)^(-1)m.

The largest eigenvalue of A_perp is at most tr A_perp=a_*. Therefore

    r-a_*>=|m|^2/(a_*+r),
    r>=sqrt(a_*^2+|m|^2).                              (C2c.43)

All quantities in this 3-by-3 formula are measured integrals of the
original F. This is strictly stronger than r>=kFgap if m!=0; no
assumption of that nonvanishing is imposed. Combining with the layer
proof yields the sharpened scoped consumer

    c=1 on Gamma: liminf N_epsilon>=r/k>=Fgap,
    c=1-eta on Gamma:
       liminf N_epsilon>=r/k-(1/(2k))int_Gamma eta|j|.   (C2c.44)

Each original wall has its own q,j and its own collar subtraction;
both share C_rad because they share the measured F. These are same-sign
costs, not an original-pair contradiction. They strengthen the fee for
this particular bulk-phase connection. No conclusion that every
field-dependent connection must pay this fee is asserted.

## 9. MAIN05 follow-up: the finite constants are not uniform at a vortex

The next existing-task relay supplied MAIN05, which was read at the
next tool point. Here is its direct scoped check and its consequence
for the upper matrices above. Assume a compact positive-length segment
of an ACTUAL rank-two zero curve lies in the retained own fluid, strictly
away from the wall and the removed collar, with c>=c0>0 nearby in
(C2c.36). The scalar a and the base X_base stay fixed and smooth.

Use any smooth normal frame on a short curve segment. At a single
point, an orthogonal change of its two transverse axes and a constant
complex phase put the linear normal term into a x+i sigma b y, with
a,b>0 and sigma=+/-1. No smooth singular-vector frame is needed: the
following principal eigenvalue bound is orthogonally invariant, and
the smallest singular value has a positive uniform lower bound on the
compact segment. In polar coordinates its phase derivative is

    h'(phi)=ab/(a^2 cos^2 phi+b^2 sin^2 phi)>0.

Locally differentiating phase, without requiring a single-valued phase
around the zero, gives transverse Hessian
r^(-2)[[0,-h'],[-h',h'']]. Thus the full principal strain of H=grad
phase/k has transverse block

    sigma/(kr^2)[[-h'',-2h'],[-2h',h'']],

and longitudinal entry -sigma h''/(kr^2); leading mixed longitudinal
entries vanish. The transverse block has eigenvalues
plus/minus sqrt(h''^2+4h'^2)/(kr^2). The covariance of the real and
imaginary transverse gradients has minimum eigenvalue min(a^2,b^2),
whereas the leading longitudinal field derivative is zero. Consequently
its ACTUAL gradient negative density, after multiplication by c>=c0,
has a uniform strictly positive lower bound C/r^2.

Here is the error payment. On K epsilon<r<delta, regularization changes
the strain by O(epsilon^2/r^4). Smooth curvature/frame changes, the
higher actual Taylor terms, derivatives of c, and fixed base/scalar
terms change the strain by O(1/r)+O(1). The actual gradient covariance
has O(r) error, which against the principal r^(-2) strain is O(1/r).
The negative-part Frobenius inequality bounds all these errors in the
contracted density. Choose K large enough to make the regularization
error at most one quarter of the principal positive coefficient, then
delta small enough for the other errors to cost at most another
quarter. These choices are uniform on a shorter positive-length segment.
The full three-dimensional matrix is used before taking its negative
part. Its leading block diagonal form above justifies the transverse
principal contraction; subleading off-block terms are in the paid error.

The tube volume has Jacobian comparable to r dr dphi ds. Integration
therefore proves, with fixed C_1,C_2>0,

    N_epsilon>=C_1 log(1/epsilon)-C_2.                  (C2c.45)

Every other negative-budget contribution, including the full scalar
one, is nonnegative; none is cancelled against this local lower bound.
For the isotropic straight principal field a(x+i y), the transverse
negative eigenvalue is 2c/(kr^2), giving the checked leading fee
4pi c a^2/k per unit length times log(1/epsilon).

This result does not infer the rank-two interior segment from a boundary
jet or an unverified divisor, nor place it outside the excluded collar
without evidence. It concerns this fixed-scalar phase implementation.
An epsilon-dependent singular scalar would require its own full
Laplacian-potential accounting and is outside the claim.

For any legal compact completion, the matrix construction (C2c.17)
still gives a finite Nmat_j(epsilon) for each FIXED epsilon. If the
conditional vortex entrance just printed holds, its explicit measured
comparison coefficient must satisfy

    tr(H_R^(-1)Nmat_j(epsilon))
       >=[C_1 log(1/epsilon)-C_2]/R_act.                (C2c.46)

Indeed the actual source mismatch is zero, so its matrix upper bound
and (C2c.45) concern precisely the same state and budget. In particular
the proved finite Gram comparison cannot be used as an epsilon-uniform
bound for this family. This confirms the MAIN05 cost and its exact
interface with the C2 upper-bound construction, not a general
impossibility of other field-dependent connections.

## 10. What this continuation closes, and its first unpaid arrow

The new finite construction proves source-matched upper comparisons
(C2c.12)--(C2c.17), even with nonradiating joint directions present.
The exact source mismatch matrix kills those directions without
charging anything on the original coefficient-one source. The full
plane constant and mixed term are explicit in Khat_j. No hidden
fluid or resonant mode was removed to obtain coercivity. In particular
(C2c.15) is a proved reverse comparison for the MAIN02 quantities,
with an explicitly stated geometry/source dependent coefficient.

The distinct current connection exists as a legal compact perturbation,
has the exact forced payment (C2c.23), the measured lower cost (C2c.26),
and the derivative-paid whole-budget comparison (C2c.32). Its apparent
favorable boundary square is exactly compensated by the full body
source, even before any limiting or spectral estimate.

The later MAIN04 follow-up has a reconstructed noncritical/global-lower
proof and a stronger measured fee (C2c.44). Its complete-wall coefficient
is at least Fgap, and is r/k from the explicit full measured tensor;
the actual collar subtraction remains. This is separate from the
tangential forcing calculation and was not double counted with it.

The subsequent MAIN05 conditional vortex cost is reconstructed in
(C2c.45), including all full-matrix errors. Under its actual retained-
region rank-two entrance, (C2c.46) quantifies why the finite comparison
constants above cannot be uniform in the phase regularization parameter.

The first unpaid arrow is still a quantitative favorable bound for
the complete original-source Khat_j together with the fixed baseline
terms in 84c2 part (iii), strong enough for
N_infty,j<=E_s/2+E_D/k (or a sufficient convex combination). Positivity
of H_R and the finite trace/Frobenius constants do not prove it; the
accepted opposite demand (C2c.18) shows exactly what their missing
size control must defeat. No general N, X, CB or SC theorem is proved.
This is one complete author candidate, not a submission or acceptance.

# Complete proof of the declared limited claims

Parts I-III use the definitions and hypotheses in STATEMENT/DEFINITIONS. No author or review verdict is a premise. Equation numbers are retained to bind the exact source mathematics; references to older file numbers resolve through DEPENDENCIES.md. No favorable joint test or larger state set is claimed.

# Part I — Full outgoing conormal difference

## 1. Object, geometry margin and no single-complex-target kernel

Write tau=Hc and choose 0<r_rot<=eta/4, 0<e_mu<=eta/4. Then tau+r_rot+e_mu<H_g. For the actual outer embedding
X(omega)=(M(omega3)omega1,M(omega3)omega2,Z(omega3)),
use the complex orthogonal rotation about the second axis
X_z(omega)=R_-z X(R_z omega).
For the sphere Phi=bw this is EXACTLY b omega. The anchor X*_z uses the actual Phi*, not the sphere.

The physical operator for real z is the full three-dimensional outgoing one. Complex z is an analytic coefficient pullback, not a physical problem on a complex solid. Every azimuthal degree remains in the variational solve. The former null-distance obstruction concerned complexifying the evaluation point while leaving the source contour real; it does not invalidate this simultaneous covariance construction.

Here is a direct all-Laurent bound for the rotated embedding difference. Let rho=||Phi-Phi*||_(H_g,12), tau_c=tau+r_rot and let d_mu>0 be the Euclidean distance from the closed Bernstein ellipse E_(tau_c) to the boundary of E_(tau_c+e_mu). This is a directly determined positive geometric number, not an operator norm. Set d=H_g-tau_c-e_mu>0 and
C_X=e^tau_c+8 e^(3tau_c)(1+d_mu^-1) sum_(n>=1)(n+1)e^(-dn).
Then
sup_(|Im z|<=tau_c)||X_z-X*_z||_C1(S2)<=C_X rho.             (V1)

To prove it, write DeltaPhi=sum_n phi_n w^n, |phi_n|<=rho e^(-H_g |n|). For n!=0 the corresponding embedding is
(sign(n) U_(|n|-1)(omega3)omega1,
 sign(n) U_(|n|-1)(omega3)omega2,T_|n|(omega3)).
For n=0 it is (0,0,1). Here T_j,U_j are the exact Chebyshev polynomials, including the removable pole values. On E_(tau_c+e_mu),
|T_n|<=e^((tau_c+e_mu)n),
|U_(n-1)|<=n e^((tau_c+e_mu)(n-1)).
Cauchy's formula on radius d_mu disks bounds their first mu derivatives by d_mu^-1 times these upper bounds. The two rotation matrices have norms <=e^tau_c, and differentiation in a real unit tangent costs one more such factor. Summing both signs of n proves the conservative V1. Thus both poles and the entire Fourier tail are paid. Further C2 bounds follow with 2d_mu^-2 in the same sum if needed for the original smooth reference chart; no numerical truncation is involved.

## 2. Exact exterior forms and explicit coefficient difference

Use the fixed reference annulus Omega={b<|y|<R} and the SAME cutoff chi0 of the original variational construction: chi0=1 near b, zero near R. Its actual fixed derivative norms are retained. Define
Psi_z(r omega)=r omega+chi0(r)(X_z(omega)-b omega),
F_z=D Psi_z, d_z=det F_z, A_z=d_z F_z^-1 F_z^-T.
Stars denote the corresponding old-anchor objects. Write
C_cut=||chi0'||_infty+||chi0/r||_infty,
e=C_cut C_X rho.
Then ||F_z-F*_z||_infty<=e for |Im z|<=tau_c.

Retain the OLD proved common rotated-family bounds
kappa=sup||F*_z^-1||_infty, Dstar=sup|det F*_z|,
Mstar=sup||a*_z^-1||_(V*->V), Lstar=sup||a*_z||_(H1 x H1),
V={v in H1(Omega):v|inner=0},
and a fixed trace lifting E with L_E=||E||_(H1/2(S2)->H1(Omega)), vanishing near the outer sphere. These are properties of the old actual anchor and its actual fixed reference problem. They must be justified by the full old complex-rotation neighborhood, not by ordinary real uniqueness. No value is invented here.

Put q=e kappa<1,
d_d=Dstar[(1+q)^3-1],
d_A=Dstar kappa^2[(1+q)^3/(1-q)^2-1],
d_form=d_A+k^2 d_d.                                    (V2)

For H=(F-F*)F*^-1, F=(I+H)F*. The determinant expansion gives
|det(I+H)-1|<=(1+q)^3-1, and the geometric inverse series gives
||(I+H)^-1||<=(1-q)^-1.
Subtract the two products defining A, keeping their order. This proves
||A-A*||_infty<=d_A, ||d-d*||_infty<=d_d.
The same bound applies uniformly at every complex rotation in the stated strip. These are independent coefficient inequalities derived before estimating any new inverse.

The form is the full outgoing form
a_z(u,v)=integral_Omega[A_z grad u.grad v-k^2 d_z uv]
                -integral_SR (T_R u)v,                 (V3)
written bilinearly. This is the old sesquilinear formulation with the second argument conjugated; its operator norms are the same. T_R is the complete exact outgoing spherical DtN, in every l,m. Its term is unchanged by the cutoff and cancels in a-a*. Thus
||a_z-a*_z||<=d_form.
There is no shell Dirichlet invertibility assumption.

If theta=Mstar d_form<1, the actual V inverse obeys
||a_z^-1||<=Mstar/(1-theta).
Let S_z and S*_z be the complete Dirichlet solution maps into H1(Omega). Then
Cstar=L_E(1+Mstar Lstar),
||S*_z||<=Cstar,
S_z-S*_z=-a_z^-1 (a_z-a*_z) S*_z,
||S_z||<=Cstar/(1-theta).                               (V4)
In the difference identity the inverse acts on the restricted zero-boundary equation. The trace stays fixed.

## 3. Conormal difference with its true order and area

The reference-measure conormal is
<Lambda_z f,h>=-a_z(S_z f,E h).
It is j_X T_X at a real embedding, with the ACTUAL surface area j_X. The sign is the material-outward sign, opposite the inner normal of Omega.

Both coefficient matrices are bilinearly symmetric. The full spherical outgoing T_R is also bilinearly symmetric because it is diagonal on real orthonormal spherical harmonics. Thus for all trace data f,h the exact two-solution identity is
<(Lambda_z-Lambda*_z)f,h>
           =-(a_z-a*_z)(S_z f,S*_z h).                  (V5)

Indeed either solution may replace E h in its corresponding definition since its difference has zero inner trace. Subtract the two forms and use symmetry and the equation for S*_z h to annihilate a*_z(S_z f-S*_z f,S*_z h). This proof does not replace an outgoing field by its complex conjugate or change its radiation condition.

Equations V2-V5 give the explicit bound
||Lambda_z-Lambda*_z||_(H1/2->H-1/2)
       <=Ldiff:=Cstar^2 d_form/(1-Mstar d_form).         (V6)
This is the required ordinary conormal difference, not an L2 density or a physical-normal operator without its area. It keeps the actual whole outgoing inverse; all finite and high modes are present. At real z it agrees with the physical operator by exact reconstruction at S_R.

## 4. Critical rotation conversion, with every differentiated input

For normalized zonal coefficients f_l, define A_tau^p as in the task and the full spherical Sobolev norms by weights (l+1)^(2s). Set
a_tau=(1-e^(-4tau))/2,
C_tau=max(1,sqrt(pi)/(2sqrt(a_tau))), c_tau=3/(4pi).
The exact rotation identity and the Laplace formula give
c_tau e^(2tau l)/sqrt(l+1)
 <=P_l(cosh 2tau)
 <=C_tau e^(2tau l)/sqrt(l+1).                         (V7)
For the lower bound integrate theta<=1/sqrt(l+1), using Bernoulli's inequality. For the upper bound use 1-cos theta>=2theta^2/pi^2 and the Gaussian integral; l=0 is retained separately.

Covariance first holds for real z, and extends degree by degree holomorphically:
(Lambda_z-Lambda*_z)(f composed R_z)
                 =((Lambda-Lambda*)f) composed R_z.
For finite harmonic data this needs only the actual holomorphic variational inverse. Applying finite output projections before passage to the full norm avoids assuming the desired analytic output. V6 and V7 imply
||Lambda-Lambda*||_(A_tau^(1/4)->A_tau^(-3/4))
              <=sqrt(C_tau/c_tau) Ldiff.              (V8)

To obtain r=4 without the old false strong signature, Cauchy's formula in the FIXED r_rot margin of the rotated coefficient family gives
||partial_z^j(Lambda_z-Lambda*_z)||_(H1/2->H-1/2)
                      <=j! r_rot^-j Ldiff, 0<=j<=4.
If a closed boundary disk is inconvenient, replace r_rot by any fixed smaller half radius in both V1 and this bound. This is a PAID geometry margin already present in U002; the angular width tau of the data and output is unchanged. It makes no claim of endpoint estimates without this margin.

All Leibniz terms remain:
D_z^4[g composed R_z]
 =sum_(j=0)^4 binom(4,j) D_z^j(Lambda_z-Lambda*_z)
                                   D_z^(4-j)[f composed R_z].

For completeness the moment lower bound can be explicit. The mass of the extremal rotation-generator eigenvalue in Y_l0 is
q_l=binom(2l,l)/4^l.
This follows from the highest exponential coefficient of P_l(cosh 2tau). Induction using q_(l+1)/q_l=(2l+1)/(2l+2) proves q_l>=1/(2sqrt(l)) for l>=1. Consequently the fourth rotation moment (squared derivative) is at least
l^8 q_l e^(2tau l)
 >=2^-9(l+1)^(15/2)e^(2tau l).
The zero degree is controlled by the undifferentiated norm. Upper moments use |m|<=l and V7. Hence, with
S4(r)=sum_(j=0)^4 binom(4,j)j! r^-j,
one safe complete estimate is
||Lambda-Lambda*||_(A_tau^(17/4)->A_tau^(13/4))
 <=sqrt(C_tau)[1+sqrt(512) S4(r_rot)] Ldiff.            (V9)
It does NOT bound four differentiated outputs from an undifferentiated H1/2 input. Finite-output projections followed by Fatou justify completion just as for V8. Both bounds include all axial degrees and come from a full three-dimensional forward operator.

## 5. Actual gauged boundary operator in B003(K7)

At r=1 write U_g=M_1^-1/2 and alpha_g=1/2+(partial_s M)/(2M). The actual gauged boundary operator is
B_Phi=alpha_g+U_g Lambda_Phi U_g.
For p=1/4 or17/4, the exact ordered difference is
Delta B=Delta alpha_g
       +(Delta U_g)Lambda_Phi U_g
       +U_g* (Delta Lambda) U_g
       +U_g* Lambda* (Delta U_g).                      (V10)

Use V8/V9 for Delta Lambda. Use the old Lambda* bound and V8/V9 to bound Lambda_Phi. Every multiplier in V10 is evaluated in its actual input or output polynomial order: p at the right, p-1 at the left. An A^p multiplier bound alone is not a replacement for both. Delta alpha_g, U_g and Delta U_g are obtained from the literal M, partial_s M. Their complete Laurent monomial sums use coefficients |n| and |n(n-1)|, respectively; division and square root use the actual complex nonzero M branch. For example if sup|Delta M/M*|<=q_M<1, the same branch satisfies
|Delta U_g|<=sup|M*|^-1/2 [(1-q_M)^-1/2-1].
A uniform lower bound m_* for |M*| makes the right side m_*^-1/2[(1-q_M)^-1/2-1]. Spare-ellipse polynomial approximation gives the complete multiplier constants, as in B003(K3). This explicitly identifies every factor of the gauged conormal difference; no physical normal/area factor has been dropped.

At fixed Q, inserting these bounds into B003(K7), together with its explicit Delta Vmax, supplies an actual symbolic critical-forward perturbation test in terms of old-anchor forward data and independent geometry radii. Q variation still needs the radial resampling and exact weight identification; V10 itself uses the outer X1 and therefore is independent of Q. It is not legitimate to declare the entire joint defect controlled just from this outer term.


### Binding domain and notation qualification

The real pullback must globally map the reference annulus to the actual exterior and equal the identity near the same outer sphere. Pointwise invertible Jacobians alone do not prove this. One sufficient independent check extends the cutoff through an interior collar and proves ||D(Psi_X composed Psi_star^-1)-I||<1 globally; the contraction perturbation of identity gives injectivity and surjectivity. The cutoff constants and reference inverse bounds must then cover that extension. Use the same old cutoff and norm, or prove the replacement bounds separately.

In V10, sup|M_star|^-1/2 means sup(|M_star|^-1/2), bounded by m_star^-1/2 with m_star=inf|M_star|>0, never the reciprocal of its supremum. Precisely Delta alpha_g=Delta M_s/(2M)-M_star,s Delta M/(2 M M_star). Left and right multipliers act at orders p-1 and p respectively. Complex rotations concern the outer embedding X_1; an inner X_Q rotation needs its additional radial width. The old rotated anchor data are hypotheses at their actual proof domain, not inferred from real uniqueness or extended to all U002 by notation.

# Part II — Complete conformal transport and its norm bound

## 1. Exact transport, inner propagation and BOTH means

Use current real common-meridian coordinates and phase-normalized
physical F,a,b. Let ell_B=sqrt(J_1), ell_A=sqrt(J_Q),
gB=H_B/ell_B, gA=H_A/(Q ell_A). Write their even Fourier series
as gA=sum A_n exp(in theta), gB=sum B_n exp(in theta), with
opposite coefficients equal. The complete Laurent formula gives

    Qdot=Q(A0-B0), f0=B0,
    Im f=sum_(n>=1) [2(1+Q^(2n))B_n-4Q^n A_n]
                                    sin(n theta)/(1-Q^(2n)). (57)

Both means survive in Qdot,f0; only the angular Hilbert transform
kills their direct tangential contribution. The actual coefficients
gA,gB and multipliers mix physical modes, so this is not permission
to discard a physical constant or a low row.

Let Hper cos(n theta)=sin(n theta), Hper 1=0. On n>=1 define
C_D(n)=(1+Q^(2n))/(1-Q^(2n)), S_D(n)=2Q^n/(1-Q^(2n)),
and set both multipliers zero on n=0. Then exactly

    Im f=Hper C_D gB-Hper S_D gA.

Put D_B=sin(theta) Hper C_D M_(1/ell_B),
D_A=sin(theta) Hper S_D M_(1/(Q ell_A)). These map real EVEN
functions to real even functions. With F_mu=partial_mu F,

    (Im f)partial_theta F=-F_mu [D_B H_B-D_A H_A]. (58)

This formula includes the exact inner Q^n propagation and both
outer Hilbert-transform directions. Both sine factors make (58)
regular at the two poles. There is no derivative of the new
unknown H_A,H_B in (58); the derivative is on the actual STATE
residual. Thus it is order zero when its actual multiplier is paid.

## 2. Explicit same-width bounds in the ACTUAL Legendre norms

We supply the norm conversion rather than assume circular and
spherical Hilbert norms coincide. Let p>=0 (use p=1/4 or p+1),
and tau>0. Write even functions in Chebyshev coordinates
sum a_n T_n(mu), with norm sum exp(2tau n)(n+1)^(2p)|a_n|^2.
Let B map normalized spherical Legendre coefficients to a_n and
C map back. The generating identity gives, with
c_j=binom(2j,j)/4^j,

 P_n((z+z^-1)/2)=sum_(j=0)^n c_j c_(n-j) z^(n-2j).

The inequality c_j<=1/sqrt(j+1) follows by induction from
c_(j+1)/c_j=(2j+1)/(2j+2). Hence every Legendre-to-Chebyshev
coefficient is bounded by 2/sqrt(pi), uniformly in its two indices;
it vanishes above degree n. Conversely every coefficient of T_n
in normalized Y_l0 has modulus <=sqrt(4pi), by its real sup bound
one, spherical orthogonality and Cauchy--Schwarz; it too vanishes
above degree n. Conjugating the exponential/polynomial weights
therefore gives, by both Schur sums,

    ||B||_(tau,p)<=B_tau=(2/sqrt(pi))/(1-exp(-tau)),
    ||C||_(tau,p)<=C_tau=sqrt(4pi)/(1-exp(-tau)).    (59)

The polynomial weight ratio is <=1 because output degree<=input
degree and p>=0. B and C are inverses first on polynomials, then
on the complete weighted spaces by density and their bounds.
These are same-width estimates, with no unrecorded angular loss.

Multiplication of sine coefficients by sin(theta) has norm at most

    Z_(tau,p)=[2^p exp(tau)+exp(-tau)]/2,            (60)

since sin(theta)sin(n theta)=(cos((n-1)theta)-cos((n+1)theta))/2.
The Hilbert transform itself is coefficient-isometric apart from
its zero constant. Since H=sigma+D, the EXACT Fourier multiplier
S_D maps width sigma to width H with bound 2/(1-Q^2); the inner
factor Q^n cancels exp((H-sigma)n) exactly. Thus

    dB:=||D_B||_(A_H^p->A_H^p)
      <=C_H Z_(H,p) B_H (1+Q^2)/(1-Q^2)
                                      ||M_(1/ell_B)||_(H,p),
    dA:=||D_A||_(A_sigma^p->A_H^p)
      <=C_H Z_(H,p) B_sigma 2/(1-Q^2)
                                      ||M_(1/(Q ell_A))||_(sigma,p). (61)

Take the maximum of (61) at p and p+1 if an H0-to-H1 remainder is
to be composed through these operators. All constants are written
explicitly and use actual geometric multipliers. No input-tail
smoothing is used. The outer C_D-I and inner normalized S_D-2Q^N
are exponentially smoothing, but their leading Hilbert pieces are
NOT smoothing and must remain in the actual principal.

## 3. Exact outer recovery INCLUDING its transport feedback

At the current state freeze R,S,J as physical row operations.
Let L denote the whole explicit source/control diagnostic load:

    L=sum dc_j F_j+e^(-i chi)M f_lambda-i dchi F.

It includes c_j DQ_j before any actual cancellation. The homogeneous
physical derivative in common meridian coordinates is

    DF=-E(a H_A)+b H_B+L-F_mu(D_B H_B-D_A H_A).     (62)

For a correction equation its actual inhomogeneous residual F is
added to L in the same linear formulas; it is not changed to a
two-source span. Set r_mu=R F_mu, j_mu=J F_mu,
w=D_B H_B-D_A H_A and B0=||M_(bR^-1)||. The R equation gives

    H_B=H_B^0+(r_mu/bR)w,
    H_B^0=bR^-1[R E(a H_A)-R L].                  (63)

Thus the exact feedback, NOT merely normal-only outer recovery, is

    w=O^-1{[D_B M_(bR^-1)R E M_a-D_A]H_A
                                  -D_B M_(bR^-1)R L},
    O=I-D_B M_(r_mu/bR).                           (64)

One sufficient ACTUAL bound is

    kappa= dB ||M_(r_mu/bR)|| <1,
    ||O^-1|| <=1/(1-kappa).                       (65)

If (65) is not paid, O must be treated as another actual order-zero
operator with its kernel/cokernel and feedback; it is not inverted
by decree. Applying J to (62), multiplying by the old sign c0,
and retaining all nonconstant high/low rows gives the exact upper
joint expression

 calN c0 {J E(a H_A)-J L
    + j_mu O^-1([D_B M_(bR^-1)R E M_a-D_A]H_A
                                      -D_B M_(bR^-1)R L)}. (66)

Append the two ORIGINAL dc/t rows. This is the frozen physical
joint operator with all conformal transport. It does not contain
D(J_b F), yet it is also NOT just the zero-state (26). The actual
outer H_B is (63), not H_B^0 alone.

## 4. A full normalized defect bound, including finite columns

Let N0 be the full high/low normalization norm, r=1+|u|/v,
A0=||M_a||_(sigma,p), E0=||E||_(sigma,p->H,p), and C_L the
operator norm of the FOUR actual source/control columns in L,
with the chosen explicit finite-coordinate scaling. Define
G=||M_(F_mu)||_(H,p), J0=v^-1+r||M_m||_(H,p). Then

    kappa<=dB B0 r G,
    ||Delta L_transport|| <=
       N0 |c0| J0 G/(1-kappa)
          {dB B0 r(E0 A0+C_L)+dA}.                (67)

The bottom control rows are unchanged. Equation (67) follows by
submultiplicativity in (64)--(66) and includes both low rows, all
high-to-low returns, both control columns and both parameter
columns. It does not require or assert small F. Rather, G and
(65) are precisely quantified tests that must hold before using
this sufficient bound. If their bounds are large, (67) supplies
no contraction. A small residual only in a weaker norm does not
pay G in the actual multiplier norm.


# Part III — Constrained source response and signed joint test

## 1. Repair first, and retain the original nonlinear object

The nonlinear object remains G=(F,c/t), F=exp(-i chi) Tr_B U.
At each FIXED original t use the invertible output identification

    R_t=diag(I,t/t0),   R_t DG|_(dt=0)=(DF,dc/t0).       (71)

All anchor comparisons below use (71), not the unrescaled operator
of the failed test in file006. The actual lower residual is identified
as c/t0, so its fixed-t correction is still dc=-c. If t is varied,

    R_t D(c/t)=dc/t0-c dt/(t0 t),
    D(R_t G)_lower=dc/t0.                              (72)

The difference is exactly (DR_t)G, not a deleted physical term.
The signed test below is a family of FIXED-t correction operators;
it does not claim a joint t-Newton solve. Every finite coordinate
dc1,dc2,du,dchi, both low rows and the constant/flux obligation remain.

## 2. The five responses have constrained, not arbitrary coefficients

First fix the actual anchor geometry and source center. Let W[f] be
its whole soft-inner-wall total field for incident f. Set W*=U*,
W_p=W[p], W_m=W[m], W_j=W[r_j], with exactly the sources in U002.
The supplied source identity follows directly by eliminating h:

 I=kappa I*+C_p p+C_m m+exp(i chi) zeta sum c_j r_j,
 kappa=(1-t)exp(i(chi-chi*))zeta/[(1-t0)zeta*],
 C_p=t-kappa t0,
 C_m=-(1-t)exp(i chi)(u-u*)/zeta*.                   (73)

Actual forward linearity gives the SAME identity for the five fields.
The trace of kappa U* is zero, but its inner and outer normals are
not zero. Omitting either normal would corrupt the leading operator.

It is useful to display the exact diagnostic gauge V=exp(-i chi)U/zeta.
Put V*=exp(-i chi*)U*/zeta*, beta=(1-t)/(1-t0)>0 and

 d_p=t exp(-i chi)/zeta-beta t0 exp(-i chi*)/zeta*,
 d_m=(1-t)(1/zeta-1/zeta*)
     =-(1-t)(u-u*)/(zeta zeta*).

Then, as a WHOLE field, including both normal traces,

    V=beta V*+d_p W_p+d_m W_m+sum c_j W_j.          (74)

These coefficients range on the stated real source parameter set.
There is no replacement by independent complex d_p,d_m,c_j. In
particular beta is real, c_j are real, and d_m,d_p are linked to the
same t,u,chi. For any current geometry the source identity still
holds after its actual W is substituted; its anchor-incident trace
W[I*]|B is then generally NONZERO. Only at the fixed anchor walls
may the first trace in (74) be erased. Geometry variation is not
covered by pretending this trace stays zero.

Write a0,b0 for normals of V*, a_l,b_l,f_l for the corresponding
normals and B trace of W_l. At fixed anchor walls (74) says

 abar=beta a0+delta a, bbar=beta b0+delta b,
 Fbar=delta f,
 (delta a,delta b,delta f)
     =d_p(a_p,b_p,f_p)+d_m(a_m,b_m,f_m)
                                  +sum c_j(a_j,b_j,f_j). (75)

Thus the paired normal and residual-gradient changes arise from
the SAME four coefficients, as required.

## 3. Exact real projection and the signed paired-normal term

Let b=exp(-i chi)partial_n U=zeta bbar. Direct substitution into
the actual R,S,J of the task gives

 b_R=-(|zeta|^2/v) Im bbar,
 J_b(zeta w)=T_bbar w,
 T_bbar w=Re w-[Re bbar/Im bbar] Im w.              (76)

Here and below Re and Im mean their coefficient-reflected analytic
extensions on complex ellipses. They agree with the real-wall
operations, not pointwise conjugation of a complex coordinate.
Consequently every reciprocal is still the actual b_R reciprocal.

Normalize the normals in (75) by beta. Put ea=delta a/beta,
eb=delta b/beta, B=Im b0, n0=Re b0/B, T0=Re-n0 Im and

    r=Im eb/B, q=T0 eb/B, nu=q/(1+r).

On an actual reciprocal chart, exactly

 T_bbar=T0-nu Im,
 beta^-1 T_bbar E(abar h)-T0 E(a0 h)
    =T0 E(ea h)-nu Im E((a0+ea)h).                (77)

For example the SIGNED first-order operator is

    V_e h=T0 E(ea h)-q Im E(a0 h),

and the exact remainder to it is

    [q r/(1+r)] Im E(a0 h)-[q/(1+r)] Im E(ea h).  (78)

The first term V_e is a paired-response operator, not the sum of
independent normal norms. A sufficient complete bound if ||r||_#<1
is

 ||difference in (77)|| <= ||V_e||
   +||q||_#/(1-||r||_#)
       [||r||_# ||Im E M_a0||+||Im E M_ea||].     (79)

Use the specified actual multiplier and critical transfer spaces
of file007, at both p and p+1 for a one-order remainder. Formula
(79) preserves a possible cancellation inside V_e. No available
source identity makes V_e vanish for arbitrary real h. Its two
terms involve inner-to-outer propagation and multiplication by
outer normal data in different orders.

## 4. Do not confuse a frozen physical row with a differentiated gauge

For fixed geometry, after dividing the phase-diagnostic derivative
DF by zeta as a FROZEN row operation, its explicit source columns are

 L_u^fr=[(1-t)M h+sum c_j M r_j]/zeta,
 L_chi^fr=-i t exp(-i chi)M p/zeta,
 L_cj^fr=M r_j.                                    (80)

The c_j DQ_j and -i dchi F terms have been included before deriving
these equalities. In particular L_u^fr is NOT obtained by discarding
the normal contribution beta a0 or beta b0 in (75).

If instead the NONLINEAR map Fbar=F/zeta is differentiated, its u
column is L_u^fr-Fbar/zeta, exactly the lead's J3; its other columns
are as in (80). For that alternative residual, (77)--(79) still
apply to the geometry part but this additional finite column must
be retained. The two off-zero linear equations are not identified.
The following test uses the lawful frozen physical row (80).

## 5. A stronger exact t-family test, beyond the phase slice

Now specialize only u=u*, chi=chi*, c=0, leaving the WHOLE specified
t interval [t0/2,(1+t0)/2]. This is an actual slice of U002, not a
zero-state assertion. For this section only, absorb the fixed factor
exp(-i chi*)/zeta* into the plane response and call its triple
(aP,bP,fP). Then

 abar=beta(a0+lambda aP), bbar=beta(b0+lambda bP),
 Fbar=beta lambda fP,
 lambda=(t-t0)/(1-t),
 -t0/(2-t0)<=lambda<=1.                            (81)

The anchor normal has therefore been retained exactly. In this
slice the SIGNED source columns of the frozen physical row obey

    L_u,t^fr=beta L_u,*,
    L_chi,t^fr=(t/t0)L_chi,*,
    L_cj,t^fr=L_cj,*.                              (82)

For the differentiated Fbar alternative the first of (82) would
instead contain -beta lambda fP/zeta*. Formula (82) is an actual
cancellation, not a smallness assumption or independent choice of
parameter loads.

Let J_t be the full frozen physical joint correction in these
coordinates, including the conformal transport of file007. Its
upper normalization calN and c0 are unchanged on this slice. Use
the exact REAL domain identification

 D_t=diag(beta I_h,I_dc,beta I_du,(t/t0) I_dchi),
 Jhat_t=R_t J_t D_t^-1.                            (83)

On the complete stated t interval, ||D_t^-1||<=2 in the product
Hilbert norms, since beta>=1/2 and t/t0>=1/2. Thus undoing this
identification has a paid bound; it is not an assumed input-tail
gain. At t0 both identifications are the identity. The lower rows
of Jhat_t are EXACTLY dc/t0, and the explicit source load before
the real projection is now the entire ANCHOR load

 C_* z=sum L_cj,* dc_j+L_u,* du+L_chi,* dchi.       (84)

The bound two concerns only D_t^-1. For the original unscaled
operator, J_t^-1=D_t^-1 Jhat_t^-1 R_t; the original residual norm
therefore also pays R_t. Outer-wall recovery uses (88) with its
own actual reciprocal/transport costs. No bound two for the whole
physical inverse or nonlinear step is claimed.

This pays a source-column comparison across this t slice rather
than bounding four independently varying columns by absolute norms.
It does not pay the changed normals or their signed feedback.

## 6. Full signed defect, including inner/outer transport and all finite rows

Set rP=Im bP/B, qP=T0 bP/B,

 nu_lambda=lambda qP/(1+lambda rP),
 T_lambda=T0-nu_lambda Im, B_lambda=B+lambda Im bP,
 a_lambda=a0+lambda aP,
 W_P=T0 E M_aP-M_qP Im E M_a0,
 V_P=M_rP T0 E M_aP-M_qP Im E M_aP.               (85)

The exact normal-only defect of Jhat_t against J_* has upper part

 calN c0 {lambda M_(1/(1+lambda rP))(W_P+lambda V_P)h
                                      +nu_lambda Im(C_* z)}. (86)

This follows by clearing 1+lambda rP in (77). W_P and V_P are
actual signed ALL-MODE operators. No assertion that V_P is nonzero
is made. The identities and sufficient tests remain valid if it
vanishes. Its nonvanishing for this fixed geometry and actual plane
response has not been established here.

Use EXACTLY D_B,D_A from file007(58)--(61): their outer coth(nD)
Hilbert term, inner csch(nD) term including Q^n, both means and
the low-coordinate multiplier mixing are unchanged. With

 O_lambda=I-D_B M_(lambda Im(fP_mu)/B_lambda),
 Z_lambda(h,z)=[D_B M_(1/B_lambda) Im E M_a_lambda-D_A]h
                              -D_B M_(1/B_lambda) Im(C_* z),

the COMPLETE additional transport in Jhat_t is

 calN c0 lambda (T_lambda fP_mu) O_lambda^-1 Z_lambda(h,z). (87)

To derive (87), write the actual outer recovery equation and set
w_hat=beta(D_B H_B-D_A H_A), with H_A=h/beta from (83).
Then O_lambda w_hat=Z_lambda. The factor beta in Fbar_mu cancels
the factor beta^-1 in the actual tangential speed, giving precisely
(87). No derivative of the moving projector is being substituted.

The actual outer velocity is recovered as

 beta H_B=B_lambda^-1[Im E(a_lambda h)-Im(C_* z)]
              +(lambda Im fP_mu/B_lambda) w_hat.     (88)

Equations (86)--(88), plus dc/t0, retain every finite return and
physical low row. The mean/modulus equations remain Qdot=Q(A0-B0),
f0=B0 on the recovered actual velocities. They are not absorbed
into a high principal or dropped by a Hilbert transform. The
nonlinear constant still needs the physical flux/beta estimate.

One checkable SIGNED sufficient test is the following. Require the
actual complex reciprocal and O_lambda inverse; for example

 ||lambda rP||_#<1,
 k_lambda=||D_B M_(lambda Im fP_mu/B_lambda)||<1.    (89)

Put

 S_lambda=||M_(1/(1+lambda rP))(W_P+lambda V_P)||,
 Q_lambda=||M_nu_lambda Im C_*||,
 Tcost_lambda=||M_(lambda T_lambda fP_mu)
                                      O_lambda^-1 Z_lambda||.

These are norms of the DISPLAYED SIGNED complete operators, not
unspecified Lipschitz constants. Bounds for Tcost can use the paid
file007 dA,dB and 1/(1-k_lambda), preserving the exact finite load
C_*. If a legitimate full anchor inverse bound is M_*, then

 M_* ||calN|| |c0|
       [|lambda| S_lambda+Q_lambda+Tcost_lambda] <1 (90)

proves a complete anchor correction inverse on this slice after
(83), with physical input recovery cost at most two. Instead one
may compute the norm of the combined operator (86)+(87) before
majorizing its summands, preserving still further signed cancellation.
Every finite column and low row is in that combined operator.

There is no assertion that (89) or (90) holds on the whole interval.
At its included upper endpoint lambda=1. Shrinking the geometric,
u,chi,c radii does not shrink that coefficient or evaluate W_P,V_P,
O_1^-1 or their joint signed norm. On that endpoint Fbar=fP/2.
The formulas neither prove singularity nor reduce this question
to fixed-wall source rigidity.

For right-normalized finite feedback, (86)+(87) must be included in
the ACTUAL ordered principal and remainder of file007(70), using
the original-t finite completion of file006 or its identified one.
The exact E=K P^-1 then still has Pi_N E Q_N and all FOUR finite
coordinates. Finite rank source identities do not eliminate the
infinite h-to-h term W_P or transport in (87).


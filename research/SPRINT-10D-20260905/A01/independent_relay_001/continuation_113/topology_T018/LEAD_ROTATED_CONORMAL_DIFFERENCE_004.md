# Lead004: actual rotated variational conormal difference on U002

AUTHOR_RESEARCH. This is the direct attempt requested after B003(K7), on the SAME U002 and actual positive anchor. It uses the actual outgoing Dirichlet problem and the old proved rotated forward inverse only at the anchor. It assumes no new shape/control inverse. The bound is symbolic in explicit old-anchor forward data, not a claim that the full proposed t interval has been protected.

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

## 6. Actual result and its limitations

This unrolls the former unknown Lipschitz coefficient into an explicit coefficient/resolvent bound using the SAME actual rotated outgoing problem. It is a legitimate old-anchor forward estimate on the geometrical part satisfying q<1 and Mstar d_form<1, with all critical r=0,4 input orders retained.

Its carrying old data are kappa,Dstar,Mstar,Lstar,L_E on the stated rotated anchor family, with the original cutoff. The frozen proofs establish an old sufficiently small complex neighborhood but do not supply numerical enclosures of these quantities in this stage. Consequently no favorable value of the test has been established for the entire U002, and no enlargement beyond the WHOLE original sufficient neighborhood has been shown. The estimate does not define U by an assumed inverse; it tests separately specified geometrical radii using an OLD anchor inverse, as expressly permitted.

Even after V10, the full signed same-source real projection, finite feedback, normalized u/chi columns, off-zero transport, weighted flux and nonlinear scale remain. Applying absolute norms to independent field components may lose the source coupling; A is separately testing that exact coupling. The t/t0 output row identification in A006 is now adopted for all anchor comparisons, while the nonlinear object remains (mathfrak F,c/t). This removes only the coordinate lower bound, not these physical obligations.

No new exact state, no protected t interval, no claim of M3, and no removal of the auxiliary incident. This is not a service object. Existing denied memory/verification services are not invoked.


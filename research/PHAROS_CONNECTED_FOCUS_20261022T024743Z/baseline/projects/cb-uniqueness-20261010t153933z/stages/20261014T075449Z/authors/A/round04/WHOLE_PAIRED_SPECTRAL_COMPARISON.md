# Coupled physical phases and the off-shell logarithmic source defect

Stage 20261014T075449Z, author A, controlled round04.
Execution backend: PHAROS. AUTHOR_UNVERIFIED throughout the new argument.
No native submission is authorized or made. This is one continuous
source comparison, including the failed paired test and a different
quantitative spectral test. It proves no exclusion of an original pair.
Accepted inputs are cited by fact_id; the old A03 and A07 author
calculations are not used as accepted predecessors.

## 1. Original setting and exact objects

Fix k>0 and d in S^2 before the two original CB obstacles D_i. Each is
nonempty and bounded, with path-connected material, connected complete
compact smooth one-sided embedded boundary Gamma_i, and connected own
exterior G_i=R^3 minus closure(D_i). Put p(x)=exp(ik d.x), with coefficient
one, and let U_i=p+s_i be the actual sound-soft fields in their own
exteriors. Their complete complex FF4 far fields are assumed equal to F:
s_i(r theta)=exp(ikr)F(theta)/(4pi r)+O(r^-2). The material-outward normal
is nu_i, q_i=partial_nu_i U_i, and E is the unbounded component of
G_1 intersect G_2. Equality of the fields is used only on E.

Write L=Delta+k^2, Phi_k(x)=exp(ik|x|)/(4pi|x|), S=Phi_k*, and
S_R=(Re Phi_k)*, S_I=(Im Phi_k)*. Thus LS=-Id. The accepted source
and regularity conventions are those of edce6d1507222d53, part 1 and
proof Sections 0,2. In particular, with W_i the zero extension of U_i,

    W_i=p-S(q_i delta_Gamma_i),       LW_i=q_i delta_Gamma_i.       (1.1)

The extension is not a physical Helmholtz field in material. By
4cd51a75ed22d09d, part 6, W_1-W_2 is compactly supported H^1 and
retains every bounded common-fluid difference. Put

    O_i=G_i minus closure(E), Hhid=(G_1 intersect G_2) minus closure(E),
    M_1=D_2 intersect G_1,    M_2=D_1 intersect G_2.

Up to volume-null walls, O_i=M_i disjoint union Hhid. The field on Hhid
is always its respective own U_i. None of the operators below equates
the two full Green kernels or the two full Dirichlet-to-Neumann maps.

Use the exact exposed orthogonal loop hypotheses of ca96da6a801f83a9,
with arclength s modulo L_c, frame T=gamma', e_1=nu_2, e_2=nu_1, and

    T'=x e_1+y e_2, e_1'=-xT+tau e_2, e_2'=-yT-tau e_1,
    Gamma_1: (X,Y)=(t,f_1(s,t)), Gamma_2: (X,Y)=(-f_2(s,t),t).

Here the original material sides and exposed common quadrant are kept;
f_i=O(t^2), tau is nowhere zero, and every higher wall coefficient is
retained. Write a_g=[t^2]f_1, e_g=[t^2]f_2,
u=([t^3]f_1+[t^3]f_2)/tau, psi(s)=integral_0^s u, w=exp(2psi), and

    h_j=sqrt(|tau(0)|/|tau(s)|) exp(-(j+1)psi(s)).

Assume the complete D0 and P-identically-zero layer, as defined by
ca96da6a801f83a9 and aa913544e84338bb, not only selected leading
coefficients. In particular psi(L_c)=0. The accepted actual phase
entrance (e134fee5ad2d6fa8(B), 2c98210dc59fde04(5), in the ca96 frame)
gives one constant phase rotation phi with positive even field orders
n<m, leading coefficients alpha h_n and beta h_m, alpha>0, beta real
and nonzero. Define on each WHOLE original wall

    a_i=Re(exp(-i phi)q_i), b_i=Im(exp(-i phi)q_i),
    sigma_j=(-1)^(j/2), lambda=-sigma_n sigma_m, N=n+m,
    sigma_R=a_1 delta_Gamma1-a_2 delta_Gamma2,
    sigma_I^lambda=b_1 delta_Gamma1-lambda b_2 delta_Gamma2,
    w_R=Re(exp(-i phi)(W_1-W_2)),
    W_I^lambda=Im(exp(-i phi)W_1)-lambda Im(exp(-i phi)W_2).

Thus Lw_R=sigma_R and LW_I^lambda=sigma_I^lambda. The latter field
need not be compact for lambda=-1; no compactness of it will be used.

Let chi be a fixed even nonnegative C-infinity compactly supported
function on R, equal to one near zero. The tube radius is r=(X^2+Y^2)^1/2.
For fixed real smooth periodic A,B, put

    a_epsilon=chi(r/epsilon)A(s), b_epsilon=chi(r/epsilon)B(s),
    f_A=a_epsilon sigma_R, f_B=b_epsilon sigma_R,
    g_A=a_epsilon sigma_I^lambda, g_B=b_epsilon sigma_I^lambda.

All four are the original physical source densities with specified
mathematical weights. They are not freely prescribed surface densities.
The tube is small enough to contain only these two original sheets.
On their local union BOTH W_i have zero trace: on an exposed half this
follows from the common field and the sound-soft trace, and on the
other half it follows from zero extension. This is a local trace
statement, not an equality in Hhid or a continuation through material.

Our complete scalar is

    B_epsilon=<f_A,S_R g_B>-<f_B,S_R g_A>.                       (1.2)

Pairings of real distributions here are real bilinear dualities. Define
M_j=int_R chi(t)t^j dt, c_n=alpha n M_n h_n, c_m=beta m M_m h_m,
Omega=A B'-B A', and

    L_AB=(sigma_n/pi) int_0^L_c c_n c_m tau Omega ds.             (1.3)

The letter L_AB is a scalar coefficient, not the differential operator L.

The selected consumer is A=c I_R, B=c J_nm,
c=(h_n h_m |tau|)^(-1/2). Every original primitive and lower source in
I_R,J_nm,R_nm,C0,C1,C9 is given in the unchanged SOURCE_INTERFACE.md,
reproduced as Appendix A of this continuous manuscript. They are fixed
test functions. No unaccepted full A07 rational collapse is assumed.

## 2. Statement of the whole author comparison

For the original objects in Section 1 the following is the result
derived below, with author status only.
Every estimate is for sufficiently small positive epsilon. Constants
and smallness thresholds may depend on this fixed pair, k, the chosen
chi,A,B and the actual phase orders, but are independent of epsilon,T
in the stated ranges. No uniformity over a class of obstacles is claimed.

First, the full real/imaginary DtN equations are (3.4)-(3.7). Their
complete weighted Green matrix is (4.2), including both commutators,
all tangential/curvature/incidence terms and the entire radiative Gram
matrix. In the requested antisymmetric trace, every explicit radiative
term cancels, and the Hermitian commutator is exactly the original
unknown. There is no positive remainder available for absorption from
this particular paired trace calculation.

Second, the complete cross-wall defect has the exact real identity

    B_epsilon=E_H(epsilon)+R_J(epsilon),
    |R_J(epsilon)|<=C epsilon^(N+2),                           (2.1)

where EVERY term of E_H and R_J is specified in (5.5). The estimate
uses the original phase sources and the full J_i kernels. It does not
discard the response in material-filled or hidden fluid. Its consequence
is that the logarithmic coefficient of E_H equals that of B_epsilon;
it is not a bound on E_H by radiation.

Third, let N_0 be the Newton potential, kernel 1/(4pi|x|). For T>=1
define the positive mathematical operator N_T by the Fourier multiplier

    exp(-|xi|/T)/|xi|^2,
    K_T(x)=arctan(T|x|)/(2pi^2 |x|).                           (2.2)

The value at x=0 is the smooth limit T/(2pi^2). Put

    B_epsilon^(T)=<f_A,N_T g_B>-<f_B,N_T g_A>.

This changes only the test kernel, never k, either obstacle, or any
physical density. There are fixed constants C,c_*>0, independent of
epsilon and T, such that for T>=1 and epsilon T<=c_*,

 |B_epsilon^(T)-epsilon^(N+2)L_AB log T|
 <=C epsilon^(N+2)
       +C epsilon^(N+4)T^2+C epsilon^(N+6)T^4.                (2.3)

Also

    B_epsilon=epsilon^(N+2)L_AB log(1/epsilon)
                                      +O(epsilon^(N+2)),
    B_epsilon-[<f_A,N_0 g_B>-<f_B,N_0 g_A>]
                                      =O(epsilon^(N+2)).     (2.4)

Consequently, for EVERY fixed 0<eta<1 and T_epsilon=epsilon^(-eta),

 B_epsilon^(T_epsilon)/(epsilon^(N+2)log(1/epsilon)) -> eta L_AB,
 (B_epsilon-B_epsilon^(T_epsilon))
        /(epsilon^(N+2)log(1/epsilon)) -> (1-eta)L_AB.          (2.5)

Both portions of this split are evaluated on the SAME sources. The
second portion retains the principal-value resolvent term. This is a
quantitative location of the full skew, not a bound on a source norm.
At the natural endpoint T=c_*/epsilon, the entire difference
B_epsilon-B_epsilon^(T) is O(epsilon^(N+2)); it has no logarithm.

Fourth, for h=A or B, write f_h and g_h as above. The positive
N_T energies on these actual densities have, at T=T_epsilon,

 <f_h,N_T f_h>=epsilon^(2n+2)T^2
                  [(1/(2pi))int c_n^2 h^2 ds+o(1)],
 <g_h,N_T g_h>=epsilon^(2m+2)T^2
                  [(1/(2pi))int c_m^2 h^2 ds+o(1)].           (2.6)

The coefficients are zero if h is identically zero; no division by
them is used. Thus the ordinary positive-energy Cauchy bound has scale
epsilon^(N+2)T^2, whereas the skew has the log T scale in (2.3).
These are calculations on the fixed physical columns, not generic
free-density instability examples.

Finally, for the selected primitives,

    L_AB=-(2 alpha beta n m M_n M_m sigma_n sign(tau)/pi) p_nm,
    p_nm=int_0^L_c rho_1 R J_nm, rho_1=w/tau.                 (2.7)

The paired test supplies no new condition on R_nm+p_nm or on the other
simultaneous source rows. A source-specific O(epsilon^(N+2)) bound for
the full B_epsilon would force p_nm=0 by (2.4), but no such bound is
established. Formula (2.5) pinpoints the off-shell term that any proposed
radiation absorption must pay. The further required conditions and the
all-zero branch are stated explicitly in Section 11.

## 3. Reconstructing signs, spaces, and the two physical phases

For one original wall suppress i. Let P:H^(1/2)(Gamma)->H^1_loc(G) be
the full outgoing Dirichlet solution map and Lambda:H^(1/2)->H^(-1/2)
its material-normal DtN map. Smooth data have smooth complete traces.
Use <f,g>=int_Gamma conjugate(f)g and the corresponding duality.

Bilinear Green on the complete own exterior gives
int f Lambda g=int g Lambda f. The outgoing-outgoing outer boundary
term is zero. Thus the transpose is Lambda itself. Complex conjugation
identifies the adjoint with the incoming map: Lambda*=overline(Lambda)
in real coordinates. In particular

    H=(Lambda+Lambda*)/2, J=(Lambda-Lambda*)/(2i)               (3.1)

are real symmetric operators, with Lambda=H+iJ. The full sesquilinear
Green identity of edce6d1507222d53, part 1, gives

    <f,Jg>=gamma_k <F_(P f),F_(P g)>_(S^2),
    gamma_k=k/(16pi^2).                                     (3.2)

This identity extends by continuity to the stated trace spaces. No
principal symbol or finite radiation matrix replaces J. For later use
J has a smooth whole-wall kernel. Indeed the far field of P f is
int_Gamma K^infty(theta,y) f(y)dS_y, with

 K^infty(theta,y)=partial_nu exp(-ik theta.y)
                     -Lambda(exp(-ik theta.y)|Gamma)(y).

This follows from the exterior representation P f=D f-S Lambda f
and transpose symmetry. The data and their theta derivatives are
smooth; the full own-exterior regularity gives a smooth kernel on
S^2 times Gamma. Equation (3.2) expresses J as its full Gram kernel.
This mathematical kernel is not an extra measured incident operator.

Let Hcurv=div_Gamma nu and define, componentwise in Cartesian space,

 D rho=grad_Gamma rho-Hcurv nu rho,
 C_R rho=D rho-H(nu rho), K rho=k d rho+J(nu rho), C=C_R-iK.    (3.3)

On smooth data these are smooth vector-valued expressions; distributional
versions lie in the appropriate Sobolev duals. Since the actual field
has zero trace, its tangential derivatives vanish and its second normal
derivative is -Hcurv q. Therefore the outgoing vector (grad-ikd)U has
boundary value nu q and normal derivative Dq-ikd q. Exterior uniqueness
identifies that derivative with Lambda(nu q). Hence Cq=0.

After rotating by the fixed phi, q becomes a+i b, and the reality of
H,J yields exactly

    C_R a=-K b,          C_R b=K a.                          (3.4)

There is no use of C a=0 or C b=0. In fact

    C a=-K b-iK a,       C b=K a-iK b.                       (3.5)

For any real smooth multiplier h, the complete product rules are

 C_R(h rho)=h C_R rho+rho grad_Gamma h-[H,h](nu rho),
 K(h rho)=h K rho+[J,h](nu rho).                             (3.6)

Thus the weighted equations are

 C_R(ha)+K(hb)=a grad_Gamma h-[H,h](nu a)+[J,h](nu b),
 C_R(hb)-K(ha)=b grad_Gamma h-[H,h](nu b)-[J,h](nu a).         (3.7)

These include the full commutator response on the complementary wall
where h vanishes. No normal-extension convention eliminates it.

For clarity, the conjugate-incident interpretation can also be recovered
directly from the original source. The spherical identity
Im Phi_k(x)=gamma_k int_S2 exp(ik theta.x)dtheta and the original
Fourier column hat(mu_i)(k theta)=-F(theta), mu_i=q_i delta_Gamma_i,
give

 P_sharp=conjugate(p)-2i gamma_k int_S2
                            exp(-ik theta.x)conjugate(F(theta))dtheta,
 S conjugate(mu_i)=P_sharp-conjugate(W_i),
 P_I=(exp(-i phi)p-exp(i phi)P_sharp)/(2i),
 S(b_i delta_Gamma_i)=P_I-Im(exp(-i phi)W_i).                  (3.8)

In particular P_I is generally complex. For a constant direction z,
T_z=partial_z-ik(d.z), and v_i^I=P_i((z.nu_i)b_i), one has

 T_z u_i^I-v_i^I=T_z P_I-P_i(T_z P_I|Gamma_i),
 partial_nu_i(T_z u_i^I-v_i^I)=(C_i b_i).z,                  (3.9)

where u_i^I=Im(exp(-i phi)U_i). This is the full outgoing compensation
on the derived entire incident field. It is determined by p,F and the
own exterior; no equality of the two compensated responses is asserted.
For example T_z P_sharp retains both
-2ik(d.z)conjugate(p) and
-2gamma_k k int z.(theta+d)exp(-ik theta.x)conjugate(F(theta))dtheta.
These terms have not been silently made outgoing or deleted.

## 4. Complete paired Green matrix and exact cancellation

Fix a real orthonormal Cartesian basis e_1^cart,e_2^cart,e_3^cart,
unrelated to the moving loop frame. On each wall put
r_R=a_i,r_I=b_i and t_R=b_i,t_I=-a_i. For phases alpha,beta, Cartesian
indices l,m and weights h,g in {a_epsilon,b_epsilon}, define

 f_(alpha,l)=(e_l^cart.nu_i)r_alpha,
 R^(hg)_(alpha l,beta m)=int h f_(alpha,l) H_i(g f_(beta,m)),
 Q^(hg)_(alpha l,beta m)=int h f_(alpha,l) J_i(g f_(beta,m)).   (4.1)

The full 12-by-12 block over two weights, two phases and three Cartesian
directions is R+iQ. R and Q are real symmetric and Q is positive
semidefinite by (3.2). No cross-Cartesian or cross-phase block is dropped.
Equations (3.4) imply, with D_m=e_m^cart.D,

 R^(hg)_(alpha l,beta m)
 =int hg f_(alpha,l)[D_m r_beta+k(d.e_m^cart)t_beta]
  +int h f_(alpha,l)J_i(g(e_m^cart.nu_i)t_beta)
  +int h f_(alpha,l){[H_i,g]((e_m^cart.nu_i)r_beta)
                         -[J_i,g]((e_m^cart.nu_i)t_beta)}.  (4.2)

This follows by writing H_i(nu_i r_beta)=D r_beta+K_i t_beta,
then inserting the two product commutators. Its first line contains the
complete tangential derivative, -Hcurv_i nu_i r_beta and incidence.
It is symmetric under h<->g because the only weight there is hg.

Take alpha=R,beta=I,l=m and sum l. The first line becomes

    -int hg Hcurv_i a_i b_i-int hg k(d.nu_i)a_i^2.

It cancels in the weight skew. The second line of (4.2) is
-sum_l Q^(hg)_(Rl,Rl), whose skew is zero by real symmetry of J_i.
The J commutator in the last line has skew

 sum_l int {h nu_l a_i[J_i,g](nu_l a_i)
                              -g nu_l a_i[J_i,h](nu_l a_i)}=0,    (4.3)

since its two hg unweighted terms cancel and its two remaining terms
are equal by symmetry. Therefore

 sum_l[R^(hg)_(Rl,Il)-R^(gh)_(Rl,Il)]
 =sum_l int {h nu_l a_i[H_i,g](nu_l b_i)
                              -g nu_l a_i[H_i,h](nu_l b_i)}.     (4.4)

Expanding [H_i,g] and [H_i,h] gives precisely the left side: the
unweighted hg H_i(nu_l b_i) terms cancel. The companion equation with
alpha=I,beta=R yields the same relation with reversed sign, by symmetry
of H_i. Thus using both real equations does not provide a second row
for this scalar. The positive Q form is present in the full matrix,
but its relevant polarization cancels before a strict inequality can
be inferred.

The requested own-wall Hermitian trace is exactly

 A_epsilon^tr=-2 sum_i omega_i sum_l
           [R_i^(ab)_(Rl,Il)-R_i^(ba)_(Rl,Il)],
 omega_1=1, omega_2=lambda.                                (4.5)

The identity follows by expanding exp(-i phi)q_i=a_i+i b_i in
-2 Im<a_epsilon nu_i q_i,H_i(b_epsilon nu_i q_i)>.
Each i has the cancellation (4.3)-(4.4), so adding the two own-wall
rows with these signs cannot cure it. These are signs (1,lambda).
The original cross-wall source in (1.2) has DIFFERENT signs (1,-lambda).
For lambda=-1 it is a sum in its imaginary slot. No argument above
replaces J_1 by J_2 or obtains a full matching response operator.

The complete joint radiative matrix across BOTH obstacles can also be
kept explicitly. For a boundary datum f on Gamma_i define the compact
distribution

    beta_i[f]=-Lambda_i f delta_Gamma_i-div(nu_i f delta_Gamma_i).

The exterior Green representation, including its zero value in the
material, says (P_i f)^0=S beta_i[f]. Its Fourier sphere column is the
entire FF4 field F_(P_i f). On the 24 columns from both walls the full
matrix is

 Qjoint_(i,h,alpha,l;j,g,beta,m)
 =gamma_k <F_(P_i(h f_(alpha,l))),F_(P_j(g f_(beta,m)))>_(S^2)
 =<conjugate(beta_i[h f_(alpha,l)]),
                              S_I beta_j[g f_(beta,m)]>.   (4.6)

The last pairing is bilinear distributional duality. It is well defined
even for the dipole distributions because the S_I kernel is smooth.
Qjoint is Hermitian positive semidefinite; its off-diagonal wall blocks
can be complex and are NOT set to zero. Its diagonal blocks are the
Q_i of (4.1). Formula (4.6), with the full Lambda_i f in beta_i, is the
complete outgoing cross-response compensation, not an identification
of the two maps. All its mixed phase-n/phase-m entries obey the finite
scale (6.3), so this full joint radiation matrix supplies no omitted
logarithmic contribution. The real cross-wall form is separately and
fully defined by (1.2),(5.5); it is not silently replaced by Qjoint.

## 5. The complete cross-wall identity with separated H and J

There is a distributional check that retains every phase correction.
For any smooth scalar rho on one whole wall set Z_rho=-P_i(nu_i rho),
componentwise, and extend it by zero through its own material. For a
constant z, tangential integration by parts gives

 T_z(rho delta_Gamma)
 =[z_T.grad_Gamma rho-Hcurv(z.nu)rho-ik(d.z)rho]delta_Gamma
                  +div(nu(z.nu)rho delta_Gamma).

The general zero-extension identity gives

 L(Z_rho.z)^0=-Lambda_i((z.nu)rho)delta_Gamma
                  -div(nu(z.nu)rho delta_Gamma).

Combining these, using LS=-Id and outgoing uniqueness for the resulting
whole-space difference, proves

    (grad-ikd)S(rho delta_Gamma_i)
                  =Z_rho^0+S(C_i rho delta_Gamma_i).          (5.1)

This does not invert an interior layer trace. Taking rho real, using
C_i rho=C_R,i rho-iK_i rho, and equating real and imaginary parts yields

 grad S_R(rho delta)=Re Z_rho^0+S_R(C_R,i rho delta)
                                      +S_I(J_i(nu_i rho)delta),
 grad S_I(rho delta)=Im Z_rho^0+S_I(C_R,i rho delta)
                                      -S_R(J_i(nu_i rho)delta). (5.2)

For the first equation, the term k d S_I(rho delta) on the left of
(5.1) cancels the same term inside S_I K_i rho on the right. For the
second equation -k d S_R cancels in the same manner. These are complete
cancellations, not omissions of incident-source terms.

Put Z_i[h]=-P_i(h nu_i b_i), Y_i[h]=Z_i[h]+h P_i(nu_i b_i).
With zero extension through each own material define

 Z_lambda[h]^0=Z_1[h]^0-lambda Z_2[h]^0,
 H_lambda[h]=S(h sigma_I^lambda),
 X_lambda[h]=(C_R,1(hb_1))delta_Gamma1
                           -lambda(C_R,2(hb_2))delta_Gamma2,
 J_lambda[h]=(J_1(h nu_1 b_1))delta_Gamma1
                           -lambda(J_2(h nu_2 b_2))delta_Gamma2.

The complete h-dependent source is C_i(hb_i), not
b_i grad_Gamma h-[Lambda_i,h](nu_i b_i) alone. Its missing term if
written in the latter form is h C_i b_i, exactly (3.9).

For a scalar multiplier h write C_h=2grad h.grad+Delta h. Since
Lw_R=sigma_R and w_R is compactly supported H^1, integration by parts
and cancellation of the common ab surface trace give

 B_epsilon=int_R3 w_R[C_a S_R(g_B)-C_b S_R(g_A)].              (5.3)

Here C_a means C_(a_epsilon), not the boundary operator C_i. For example
apply L to a_epsilon w_R, pair with S_R g_B, and use LS_R=-Id.
The term -<a_epsilon w_R,g_B> cancels its swapped counterpart.
There is no product of colliding surface delta distributions.

Inserting the first equation of (5.2) gives the complete form

 E_H=2 int w_R{grad a.Re Z_lambda[b]^0-grad b.Re Z_lambda[a]^0}
     +2 int w_R{grad a.S_R X_lambda[b]-grad b.S_R X_lambda[a]}
     +int w_R{(Delta a)S_R g_B-(Delta b)S_R g_A},
 R_J=2 int w_R{grad a.S_I J_lambda[b]-grad b.S_I J_lambda[a]},
 B_epsilon=E_H+R_J.                                        (5.5)

All integrals in (5.5) are over R^3. Products are between ordinary
locally integrable potentials/fields and compact smooth multipliers.
The full-wall J and C_R output is retained even off the input support.
Replacing Z_i by Y_i-h P_i(nu_i b_i) recovers the full Y term and the
local term -2 int w_R(b grad a-a grad b).Re(v_lambda^I) from A03(5.1).
The last line of that old formula containing 2ik d.grad h cancels
exactly with the k d Im H contribution as in (5.2). Thus (5.5) is the
entire original cross-wall scalar, not a selected block of it.

The domain accounting can be checked before this factorization. Direct
application of L to h Im/ Re(exp(-i phi)W_i) gives

 B_epsilon=-int_O1[S_R g_B C_a u_1^R-S_R g_A C_b u_1^R]
            +int_O2[S_R g_B C_a u_2^R-S_R g_A C_b u_2^R],       (5.6)

where u_i^R=Re(exp(-i phi)U_i). The E terms cancel because this physical
real field is common there. The hidden term is the expression over
Hhid with u_1^R-u_2^R; it is not declared zero. The M_i integrals use
the original fluid field adjacent to the other material. This is the
explicit filled-fluid work carried by (5.5).

For completeness each Y_i[h] is the zero-Dirichlet outgoing solution
of L Y_i=C_h v_i^I, v_i^I=P_i(nu_i b_i), and hence

 Y_1[h](x)-lambda Y_2[h](x)
 =-int_E[G_1^out(x,y)C_h v_1^I(y)
                    -lambda G_2^out(x,y)C_h v_2^I(y)]dy
  -int_O1 G_1^out C_h v_1^I+lambda int_O2 G_2^out C_h v_2^I. (5.7)

Even on E the mathematical phase responses v_i^I need not agree.
Their difference includes the two complete compensations (3.9).
Equivalently Y_i+h(Tu_i^I-v_i^I) is the full outgoing zero-trace
response to C_h T u_i^I; those physical derivatives agree on E, but
the resulting G_1^out-G_2^out integral still remains there.
Equations (5.6)-(5.7) display all material, common and hidden-fluid
terms without asserting auxiliary kernel equality.

All annular sources are retained in C_h. In tube coordinates let
H_t=1-xX-yY, D_s=partial_s-tau(-Y partial_X+X partial_Y), and
b_t=D_s(xX+yY). For h=chi(r/epsilon)A(s),

 C_h v=2chi A'H_t^-2 D_s v
   +chi(A''H_t^-2+A'b_t H_t^-3)v
   +2A chi'/epsilon partial_r v
   +A[chi''/epsilon^2+(chi'/epsilon)
                        (1/r-(xX+yY)/(rH_t))]v.             (5.8)

The expression is smooth at r=0 since chi is constant there. For
A=c I_R, c'/c=(N+2)u/2, so both derivatives of c in A'' are retained.
Specifically A'=c[I_R'+(N+2)u I_R/2] and
A''=c[I_R''+(N+2)u I_R'+((N+2)u'/2+(N+2)^2u^2/4)I_R].
The formula with J_nm is identical. Appendix A gives the entire source
for I_R' and J_nm', including every lower term.

At lambda=-1 each of H_lambda,Z_lambda,X_lambda,J_lambda and every
source in (5.5)-(5.8) is a SUM: the relative column plus twice wall 2.
Neither the relative nonradiation nor the opposite own-wall sign array
has been substituted for this sum.

## 6. Quantifying the complete radiative remainder

The phase-n physical fields have u_i^R=O(r^n) throughout their own
fluid parts of the tube, with uniform finite derivatives when needed.
Consequently |w_R|<=C r^n, and

 int_(tube r<=Cepsilon) |w_R|(|grad a|+|grad b|) <=C epsilon^(n+1).
                                                                  (6.1)

The radial gradient costs epsilon^-1 and the tube volume costs
epsilon^2; longitudinal derivatives are smaller. This estimate includes
the actual material-filled quadrants, with the appropriate zero fields.

For each smooth kernel K(x,y) on a fixed compact x set times the
whole wall, pairing K with h nu_i b_i costs O(epsilon^(m+1)), uniformly
in x. In signed wall coordinates the leading density is a fixed smooth
coefficient times chi(t/epsilon)t^(m-1), which is odd. Its zeroth moment
is zero; one transverse derivative of K supplies epsilon, and the next
actual density coefficient is t^m. Both have integral O(epsilon^(m+1)).
The same proof controls every fixed derivative of a smooth kernel.

Apply this to the full kernel of S_I composed with J_i, whose smoothness
was proved after (3.2). If K_i^J(x,y) denotes that composition including
the normal multiplier, one may take its constant to be a finite linear
combination of sup|K_i^J| and sup|partial_t K_i^J| on the fixed compact
sets, the L^1 cutoff moments and fixed C^1 norms of the actual leading
and next source coefficients and A,B. Thus

    ||S_I J_lambda[h]||_(C^0(fixed tube))<=C_h epsilon^(m+1),
    |R_J|<=C epsilon^(N+2).                                (6.2)

This pays an explicit full remainder. It does not use a radiation norm
to control an unbounded off-shell inverse. The same smooth-kernel
moment estimate applied to K_i^infty gives

    ||F_(P_i(h nu_i a_i))||_2=O(epsilon^(n+1)),
    ||F_(P_i(h nu_i b_i))||_2=O(epsilon^(m+1)).              (6.3)

All their radiative mixed Gram entries are O(epsilon^(N+2)) by (3.2).
No low angular modes, smooth whole-wall kernel, or lambda=-1 summand
is removed in these estimates. In particular their being smaller than
epsilon^(N+2)log(1/epsilon) is an actual-source calculation. It does
not make E_H small, because (3.7) still contains [H_i,h].

One may pay R_J directly with the positive J_i Gram form, with an
explicit finite remaining factor. Define the vector functions

 ell_h(theta)=int_R3 w_R(x)grad h(x)exp(ik theta.x)dx,
 B_i^rad=[int_S2 ||F_(P_i(exp(ik theta.y)|Gamma_i))||_2^2 dtheta]^(1/2).

The latter is a finite constant of the fixed full own-exterior map,
not additional observed incident data. Sphere integration of S_I gives

 R_J=2gamma_k int_S2 [ell_a(theta).hat(J_lambda[b])(k theta)
                       -ell_b(theta).hat(J_lambda[a])(k theta)]dtheta.
                                                                  (6.4)

For each Cartesian component, (3.2) and Cauchy-Schwarz give

 ||widehat((J_i(h nu_i b_i))delta_Gamma_i)(k .)||_(L2(S2;C3))
       <=gamma_k B_i^rad ||F_(P_i(h nu_i b_i))||_(L2(S2;C3)).

Thus an explicit full bound is

 |R_J|<=2gamma_k^2 sum_i B_i^rad
   [||ell_a||_2 ||F_(P_i(b nu_i b_i))||_2
                 +||ell_b||_2 ||F_(P_i(a nu_i b_i))||_2].   (6.5)

Here ||ell_h||_2<=sqrt(4pi)int|w_R grad h|, so (6.1),(6.3)
prove (6.2) again. Equation (6.5) shows exactly what positivity pays.
The norms and constants retain both complete maps and all radiation
modes. No corresponding bound for E_H is obtained.

Substitution of C_R(hb)=h K a+b grad_Gamma h-[H,h](nu b) into (5.5)
does not improve this conclusion. The h K a term then includes the
whole unweighted J(nu a) and k d a, while the commutator contains their
compensating weighted responses. Equation (4.4) shows the complete
same-wall cancellation; deleting one of these terms would change the
physical column. No estimate for the complete cross-wall H commutator
has been obtained by this substitution.

## 7. Full fixed-frequency spectral identity and actual source moments

Use hat f(xi)=int exp(-i xi.x)f(x)dx. The Fourier inverse has factor
(2pi)^-3. The outgoing fundamental solution has multiplier

    PV 1/(|xi|^2-k^2)+i pi delta(|xi|^2-k^2).                (7.1)

Here is a direct justification of the convention. For Im z>0, applying
L_z to exp(iz|x|)/(4pi|x|), including its small-sphere flux, gives
-delta, so its Fourier transform is (|xi|^2-z^2)^-1. At z=k+i0 the
one-dimensional identity (t-i0)^-1=PV(1/t)+i pi delta(t) follows by
separating the real numerator t and the positive approximate identity
eta/(t^2+eta^2). Polar coordinates then give (7.1). Its imaginary
part is gamma_k int_S2 exp(ik theta.(x-y))dtheta, as already checked
in (3.8). This calculation keeps the principal value and the shell.

The densities f_A,f_B,g_A,g_B belong to compactly supported H^-1:
this follows from the H^1 trace inequality on each smooth wall. At
high |xi| their products divided by 1+|xi|^2 are absolutely integrable
by Cauchy-Schwarz. At |xi|=k their Fourier transforms are smooth,
because the sources are compact distributions. Mollification, (7.1),
and the same bounds therefore give the exact identity

 B_epsilon=(2pi)^-3 PV int_R3
  Re[conjugate(hat f_A)hat g_B-conjugate(hat f_B)hat g_A]
                                             /(|xi|^2-k^2) dxi. (7.2)

The imaginary counterpart has the same numerator on the sphere, with
constant gamma_k. No quantity at |xi| different from k is measured;
xi is a kernel variable for the fixed source distributions.

We now record their first complete moments, including the scalar
moments which will be bounded rather than removed. The accepted first
odd section and normal computation in ca96da6a801f83a9, proof (S2), give
for a phase of field origin j and coefficient H_j^amp=alpha or beta,

 q_1[j]=H_j^amp j h_j t^(j-1)
                     {1+[x/2-(j+1)e_g]t}+O(t^(j+1)),
 q_2[j]=-H_j^amp j sigma_j h_j t^(j-1)
                     {1+[y/2+(j+1)a_g]t}+O(t^(j+1)),
 dS_1=(1-xt+O(t^2))dsdt, dS_2=(1-yt+O(t^2))dsdt.           (7.3)

All later real modes and all higher original coefficients are in the
remainders of their actual smooth functions. Put

 c_1j=-x/2-(j+1)e_g, c_2j=-y/2+(j+1)a_g,
 c_R=c_1n+sigma_n c_2n, c_I=c_1m-sigma_n c_2m,
 V_R=e_1+sigma_n e_2, V_I=e_1-sigma_n e_2.                 (7.4)

For h=A or B, define order-one distributions on the closed curve by

 <L_R^h,varphi>=int c_n h[c_R varphi(gamma)+V_R.grad varphi(gamma)]ds,
 <L_I^h,varphi>=int c_m h[c_I varphi(gamma)+V_I.grad varphi(gamma)]ds.

Then, on any fixed tube,

 f_h=epsilon^(n+1)L_R^h+E_R^h,
 g_h=epsilon^(m+1)L_I^h+E_I^h,
 |<E_j^h,varphi>|<=C epsilon^(j+3)||varphi||_(C^3), j=n,m. (7.5)

The bounds hold with one fixed longitudinal derivative too. To verify
the two-power remainder, expand the smooth source, surface Jacobian
and varphi in signed t through degree two after factoring t^(j-1).
The constant odd moment and the next even-degree-in-the-bracket odd
moment vanish under t->-t. The first nonzero moments are exactly t^j.
The wall displacement transverse to its tangent begins at t^2; it
has no additional moment at order epsilon^(j+1). On the actual sheet,
r=|t|(1+O(t^2)); the first cutoff correction is even and of order
epsilon^2 after t=epsilon v, and its next odd correction is order
epsilon^3. The former multiplies the odd leading density and vanishes
unless another transverse power is supplied. Taylor remainders of
order three give the displayed C^3 bound. Smooth compactness makes
all constants uniform in s. This also checks the lowest case j=2.

This calculation keeps the whole scalar c_R,c_I, both walls, their
Jacobian corrections, and the exact sum sign. It uses finite Taylor
formulae, not convergence of a formal tower or freely assigned jets.

For any fixed compact Fourier region, (7.5) gives C^1 radial bounds
hat f_h=O(epsilon^(n+1)), hat g_h=O(epsilon^(m+1)). Thus if vartheta
is a fixed smooth radial cutoff with 0<=vartheta<=1, equal to one near [0,2k+1] and zero
above 2k+2, the entire low-frequency principal-value contribution
obtained by inserting vartheta in (7.2) is O(epsilon^(N+2)). Indeed
the inverse transform of that compactly supported distribution is
smooth on the fixed spatial support; alternatively subtract its
smooth radial numerator at r=k in the principal value integral.
The remaining multiplier (1-vartheta)/(|xi|^2-k^2) is positive. The
fixed shell and the full finite spectral neighborhood therefore do
not produce the logarithm. This statement is restricted to these
actual source profiles and does not assert a general observability
failure for free densities.

The original PDE still appears in the weighted spectral columns:

 hat f_h=(k^2-|xi|^2)hat(h_epsilon w_R)-hat(C_(h_epsilon)w_R),
 hat g_h=(k^2-|xi|^2)hat(h_epsilon W_I^lambda)
                                      -hat(C_(h_epsilon)W_I^lambda). (7.6)

Both products with h_epsilon are compact, even for the sum column.
The full bulk commutators, including the annulus (5.8), remain.
Dropping them would falsely turn the weighted source into a
nonradiating source. Formula (3.8) supplies its entire incident
compensation, including for lambda=-1.

## 8. A positive smoothed spectral test on the same sources

Direct polar Fourier inversion gives

 K_T(r)=(1/(2pi^2 r)) int_0^infty exp(-rho/T)sin(rho r)/rho d rho
       =arctan(Tr)/(2pi^2 r).                               (8.1)

For the last equality differentiate in r, integrate the elementary
Laplace cosine transform, and use zero value of the sine integral
at r=0. This proves (2.2), including every low radial frequency.
The multiplier is nonnegative. Also N_0-N_T has nonnegative
multiplier (1-exp(-|xi|/T))/|xi|^2. These two positive operators are
mathematical tests at the original fixed k, not data from other
physical frequencies.

For every integer l>=0,

    sup_x |partial^l K_T(x)|<=C_l T^(l+1).                 (8.2)

This follows by differentiating the absolutely convergent Fourier
integral; its radial bound is an integral of rho^l exp(-rho/T).
Applying (7.5) twice, with the leading curve distributions of order
one, first gives the coarse bound, valid for every T>=1,

B_epsilon^(T)=epsilon^(N+2) B_T^curve
                 +O(epsilon^(N+4)T^5+epsilon^(N+6)T^7).    (8.3a)

where B_T^curve=<L_R^A,N_T L_I^B>-<L_R^B,N_T L_I^A>.
One error of order three and one leading distribution of order one
need derivatives through four, giving T^5. Two errors need derivatives
through six, giving T^7. This was the first complete version's
conservative 0<eta<2/5 window, preserved in v1-v2. The following full
longitudinal cancellation strengthens it; no change of source is made.

Put delta_T=1/T and assume epsilon<=c_* delta_T, with fixed sufficiently
small c_*. The scaling formula (8.1) gives the stronger local derivative
bound

 |partial^l K_T(z)|<=C_l(|z|+delta_T)^(-l-1).                (8.3b)

At all transverse interpolation points in the Taylor remainders,
|z|+delta_T>=c(|h|+delta_T), where h is the longitudinal separation.
For |h|>=Cepsilon this follows from the tangent component of the chord;
for |h|<=Cepsilon it follows from epsilon<=c_*delta_T. Thus derivative
estimates can be integrated in h, not bounded by a global supremum.

More importantly, the two weights have the common radial cutoff, so
their exact scalar skew can be factored before expanding the transverse
sources. In midpoint coordinates v=(s+t)/2, h=t-s, this factor is

 Delta_AB(v-h/2,v+h/2),

which is exactly odd in h and bounded by C|h|. The source moment
remainders (7.5) hold fiberwise in s with the same first longitudinal
derivative bound. Freeze their smooth coefficient functions, transverse
frames and transverse wall profiles at v, while keeping the two centers
at gamma(v)-h T(v)/2 and gamma(v)+h T(v)/2. For these frozen fibers the
radial kernel, and every transverse derivative in an integral Taylor
remainder, is even in h. Its product with the weight skew integrates to
zero on each symmetric local h interval.

The unfrozen single-error contribution, after subtraction of that even
part, is bounded by

 C epsilon^(N+4)|h|(|h|+delta_T)^(-5),

and the double-error contribution by

 C epsilon^(N+6)|h|(|h|+delta_T)^(-7).                       (8.3c)

To verify the extra |h| in these estimates, coefficient and frame
changes cost O(|h|). A change of transverse interpolation position
costs O(epsilon|h|) times one additional derivative of the kernel, and
the center/chord correction costs O(h^2) times that derivative. Both
costs are bounded by the displayed |h| times the old derivative bound,
because epsilon<=c_*delta_T and |h|<=|h|+delta_T. The integral Taylor
representation keeps these bounds through order four for one remainder
and order six for two. The s derivative of the cutoff profile costs
no inverse epsilon: r_s=O(t^3), so r_s/epsilon=O(epsilon^2) on support.
This verifies the uniform longitudinal derivative bound used here.

Multiplication by the additional |h| from the scalar weight skew gives
integrals bounded by constants times

 int_R h^2(|h|+delta_T)^(-5)dh=O(T^2),
 int_R h^2(|h|+delta_T)^(-7)dh=O(T^4).

Outside a fixed diagonal neighborhood all kernels and their derivatives
are bounded, and the same epsilon factors apply. Consequently the
improved complete source estimate is

 B_epsilon^(T)=epsilon^(N+2)B_T^curve
                    +O(epsilon^(N+4)T^2+epsilon^(N+6)T^4),
               T>=1, epsilon T<=c_*.                      (8.3)

This is the extra cancellation needed for the full 0<eta<1 window.

We evaluate the WHOLE curve form, rather than only the diagonal wall
part. Let Delta_AB(s,t)=A(s)B(t)-B(s)A(t). Write t=s+h in a local
periodic chart and r_st=|gamma(s)-gamma(t)|. By (7.4),

 V_R(s).V_I(s)=0,
 V_R(s).V_I'(s)=2sigma_n tau(s),
 Delta_AB(s,s+h)=h Omega(s)+O(h^2),
 V_R(s).(gamma(s)-gamma(s+h))=O(h^2),
 V_I(s+h).(gamma(s)-gamma(s+h))=O(h^2),
 r_st=|h|(1+O(h^2)).                                      (8.4)

For a radial kernel define A_T(r)=-K_T'(r)/r. Its mixed derivative is

 partial_(x,V)partial_(y,W)K_T(x-y)
 =A_T(r)V.W-[K_T''(r)-K_T'(r)/r](V.e)(W.e), e=(x-y)/r.    (8.5)

The only logarithmic term in the full curve form is consequently

 2sigma_n int c_n c_m tau Omega ds
                       int_(-h0)^(h0) h^2 A_T(|h|)dh.     (8.6)

All other terms have a uniform bounded integral. Here are estimates
that include them. For r>=1/T, |partial^l K_T(r)|<=C_l r^(-1-l);
for r<=1/T use (8.2). A scalar-scalar term has an extra h from
Delta_AB and a kernel O(r^-1), hence an integrable bounded majorant.
A scalar-dipole term has V.e=O(h), so its derivative is O(r^-1),
and again the skew supplies h. The second term of (8.5) has
(V.e)(W.e)=O(h^2), is O(r^-1) outside 1/T, and is likewise integrable
after the skew. Errors of order h^3 in the product of the first two
factors in (8.4), multiplied by A_T, are bounded outside 1/T and
integrate to O(T^-1) inside it. Amplitude variations c_m(s+h)-c_m(s)
add that same order. Replacing r_st by |h| has an O(h^3) change of
radius; differentiating A_T gives the same integrable bound. Off a
fixed diagonal neighborhood the embedded closed curve has positive
chord separation, so all terms are bounded uniformly. The scalar
moments c_R,c_I have thus been estimated in full, not discarded.

Finally,

 int_0^h0 h^2 A_T(h)dh=-h0 K_T(h0)+int_0^h0 K_T(h)dh
                       =(1/(4pi))log T+O(1).               (8.7)

The last equality follows from K_T(h)=1/(4pi h)+O(1/(T h^2)) for
h>=1/T and from its bounded rescaling for h<=1/T. Combining both
signs of h in (8.6) gives

    B_T^curve=L_AB log T+O(1).                             (8.8)

Equations (8.3),(8.8) prove (2.3). No radiation norm was invoked.

## 9. Original resolvent, full logarithm, and the paid finite remainder

For clarity we give the finite-source argument that connects this
different spectral test to the entire original B_epsilon. It also
reconstructs the A03 logarithmic normalization inside this proof.

First replace S_R by N_0. Their exact kernel difference is

    D_k(z)=(cos(k|z|)-1)/(4pi|z|).                          (9.1)

It retains the whole principal-value difference; it is not an
on-shell approximation. Near z=0 its derivatives of order l obey
|partial^l D_k(z)|<=C_l |z|^(1-l). On a compact set away from zero
they are bounded. Split the longitudinal difference into
|s-t|<=C0 epsilon, C0 epsilon<|s-t|<h0, and the separated complement,
with fixed sufficiently large C0 and small h0.

In the first region use signed transverse coordinates t_1=epsilon v,
t_2=epsilon w and longitudinal difference epsilon z. The surface
densities and measures have total size epsilon^N before the kernel
and longitudinal skew are included; longitudinal integration costs
another epsilon. The kernel difference is O(epsilon) and the weight
skew is O(epsilon). Hence this region is O(epsilon^(N+3)). The weak
singularity of derivatives is not needed for this bound.

In the middle region Taylor-expand the two transverse source integrals
as in (7.5). The leading moments involve at most two derivatives of
D_k, bounded by C/|s-t|; multiplying the skew O(|s-t|) is integrable.
A single error needs at most four derivatives, and is bounded after
the skew by C epsilon^(N+4)|s-t|^-2. Two errors need six derivatives
and give C epsilon^(N+6)|s-t|^-4. Their integrals are respectively
O(epsilon^(N+3)) and O(epsilon^(N+3)). The separated region is bounded
by the full smooth-kernel moment estimate. It follows that

    |B_epsilon-B_epsilon^Newton|<=C epsilon^(N+2),           (9.2)

with B_epsilon^Newton defined by N_0 in (1.2). This explicitly pays
the real-frequency finite remainder, including its pole.

For N_0 use the same three regions. In the middle region the leading
curve moments give, by (8.4)-(8.5) with A_0(r)=1/(4pi r^3),

    epsilon^(N+2)L_AB log(1/epsilon)+O(epsilon^(N+2)).       (9.3)

The source-moment remainders require one additional cancellation,
which we spell out to avoid an incorrect loss of epsilon. Use midpoint
coordinates v=(s+t)/2 and h=t-s. Freeze at v the source Taylor
coefficients, the tangent line and its two transverse axes. For this
frozen geometry every transverse derivative of the Newton kernel
needed here is EVEN in h: the transverse variables are perpendicular
to the frozen tangent. The leading weight skew is h Omega(v), which
is odd. Thus its product with each frozen remainder kernel integrates
to zero over symmetric h. The deviation from this frozen integrand
has one additional |h|: longitudinal coefficient differences are
O(|h|); frame differences are O(|h|); and chord/tangent deviations are
O(h^2+epsilon|h|). When |h|>=C0epsilon a kernel derivative of order l
therefore has deviation bounded by C|h|^(-l), instead of
C|h|^(-l-1). Fixed transverse wall curvature shifts can be included
in the frozen transverse positions; their variation has the same
bound. Smooth Taylor remainders and their first s derivatives in
(7.5) obey these estimates with the same epsilon factors.

The symmetrized single-error integrand is consequently bounded by
C epsilon^(N+4)|h|^-3, and the double-error integrand by
C epsilon^(N+6)|h|^-5. Integrating from C0epsilon to h0 gives
O(epsilon^(N+2)) in both cases. This retains the higher moments at
their true finite scale; they cannot simply be bounded without the
longitudinal parity cancellation.

In the near region |h|<=C0epsilon, the naive Newton scaling is
epsilon^(N+1). Its leading integrand is odd in the scaled longitudinal
variable z: freeze all longitudinal amplitudes and geometry at the
midpoint, and the kernel is even in z, whereas the weight skew is
epsilon z Omega. It integrates to zero. The first remaining correction
has an additional epsilon and is O(epsilon^(N+2)). Uniform control
at the integrable singularity follows from the fixed smooth wall
charts: for a same-wall block the leading distance is
epsilon sqrt(z^2+(v-w)^2), and for a transverse block it is
epsilon sqrt(z^2+v^2+w^2). The chart perturbation and its derivative
are small relative to these distances; the resulting inverse-distance
majorants are locally integrable in respectively two and three
variables. The source powers and cutoffs are bounded on the fixed
rescaled supports. No singular cross-wall self-product occurs.

The separated complement has a smooth kernel and contributes
O(epsilon^(N+2)) by (7.5). This completes (9.3), with every block
included. Combining with (9.2) proves (2.4), and with (2.3) proves
(2.5). The restriction eta<1 guarantees
epsilon^2 T_epsilon^2->0 and epsilon^4 T_epsilon^4->0.
For T=c_*/epsilon the errors in (2.3) are still O(epsilon^(N+2));
log T=log(1/epsilon)+log c_* proves the stated endpoint difference.

This full-source derivation also checks the allocation of the old
logarithm: the two signed same-wall logarithms cancel; the two cross
blocks add. Equivalently the combined dipoles V_R,V_I are orthogonal
at each point and have derivative pairing 2sigma_n tau. If lambda=-1,
V_I=e_1-sigma_n e_2 uses the SUM source. Removing its extra twice-wall-2
piece changes that dipole and generally changes the coefficient.

## 10. What positivity actually costs on the spectral test

The energy calculation is again on the physical densities (7.5).
For the moment distribution L_R^h, the leading short-distance energy
is its normal dipole-dipole term. Rescale h_long=z/T. Scalar-scalar,
scalar-dipole and curvature contributions are o(T^2); the estimates
in Section 8 give at most O(T) or O(log T). The leading dipole term
has coefficient

    int_R A_1(|z|)dz=1/(4pi),
    A_1(r)=[arctan r-r/(1+r^2)]/(2pi^2 r^3).                (10.1)

To check the constant, the derivative of the numerator is
2r^2/(1+r^2)^2. Integration by parts gives
int_0^infty [arctan r-r/(1+r^2)]/r^3 dr
=int_0^infty (1+r^2)^-2 dr=pi/4. This proves (10.1).
Dominated convergence after the rescaling is valid since A_1 is
bounded at zero and O(|z|^-3) at infinity; the chord-normal Hessian
term is lower order because the dipoles are normal to the tangent.
Thus

 <L_R^h,N_T L_R^h>/T^2 -> (1/(4pi))int c_n^2 h^2 |V_R|^2 ds,
 <L_I^h,N_T L_I^h>/T^2 -> (1/(4pi))int c_m^2 h^2 |V_I|^2 ds.

Both squared vector lengths are exactly two. For the error terms use
the integrated derivative bound (8.3b). With no weight skew required,
one error needs four derivatives and its longitudinal integral is
O(T^4); two errors need six derivatives and integrate to O(T^6).
The resulting costs, divided by epsilon^(2j+2)T^2, are
O(epsilon^2 T^2+epsilon^4 T^4), which tend to zero for every fixed
eta<1. This proves (2.6) for the actual finite-width sources.

The full positive Cauchy inequality is

 |B_epsilon^(T)|
 <=sqrt(<f_A,N_T f_A><g_B,N_T g_B>)
   +sqrt(<f_B,N_T f_B><g_A,N_T g_A>).                       (10.2)

Its right side has the T^2 cost in (2.6), with the entire actual
source amplitudes retained. It therefore gives no O(epsilon^(N+2))
bound as T grows. Subtracting that leading positive cost would create
a different form whose positivity has not been proved. The skew
itself is not a nonnegative energy. This identifies a specific failure
of this positivity implementation, without asserting that the actual
source-specific estimate is false.

There is a full-matrix check, which rules out selecting a hidden null
direction of this particular positive leading cost. Normalize the four
columns by epsilon^(n+1) in the real phase and epsilon^(m+1) in the
imaginary phase, and let G_T be their 4-by-4 N_T Gram matrix, in order
(f_A,f_B,g_A,g_B). The same rescaling proof, with arbitrary pairwise
polarizations, gives

 G_T/T^2 -> (1/(2pi)) diag(G_n,G_m),
 G_j=int c_j(s)^2 [[A(s)^2,A(s)B(s)],[A(s)B(s),B(s)^2]] ds. (10.3)

The cross-phase leading blocks are zero because V_R.V_I=0, not because
either full cross-phase kernel is zero. If A and B are linearly
independent over R as functions on the circle, both G_j are positive
definite: their quadratic form is int c_j^2|z_1 A+z_2 B|^2, and c_j
is nowhere zero. Thus the smallest eigenvalue of G_T/T^2 is bounded
below by a positive constant for small epsilon. This controls even
epsilon-dependent unit coefficient vectors in this fixed four-column
span. If A,B are dependent, the original skew is already exactly zero.
Hence no nonzero combination of these four columns can eliminate the
leading T^2 positive cost in the non-blind case. This is a limitation
of this precise Gram test on the actual sources, not a claim about
all possible source comparisons or arbitrary physical densities.

The sharp source comparison established here is the spectral split
(2.5), together with the finite fixed-shell bounds (6.2)-(6.3),(7.2).
For example T=epsilon^-1/4 carries one quarter of L_AB in the first
term and three quarters in the complementary term. The principal-value
correction to Newton is completely paid by (9.1)-(9.2). If L_AB is
nonzero for a hypothetical physical pair, both pieces display a
logarithm despite the fixed-frequency radiation products being only
O(epsilon^(N+2)). This is a conditional statement, not an existence
claim for a pair with L_AB nonzero.

## 11. Exact primitive consumer and remaining simultaneous rows

Use the complete source definitions of Appendix A. In particular

 I_R'=rho_1 R,
 J_nm=(D9/2)J5+12D1 T7,
 J_nm'=rho_2[(D9/2)Q5+12D1 Q7],
 D9=(z_n-9)(z_m-9), D1=(z_n-1)(z_m-1), z_j=(j+4)^2.

The primitives have based zero values at both endpoints, with all
periodic kernels and old forced constants retained by their full
prescriptions. For A=c I_R, B=c J_nm, differentiation gives
Omega=c^2(I_R J_nm'-J_nm I_R'); the c' terms cancel. Since
h_n h_m tau c^2=sign(tau), integration by parts gives

 int h_n h_m tau Omega ds=-2 sign(tau)int I_R' J_nm ds.

This proves (2.7), without division by a source amplitude, I_R,
J_nm, Vstar, or any zero of those functions. Therefore the entire
paired and spectral comparison acts on the original p_nm of the
source interface, not on a renamed diagonal coefficient.

The unchanged author algebra at that interface is

    D9 C1+D1 C9=R_nm+p_nm.                                  (11.1)

Its full R_nm is reproduced in Appendix A, equation (2.6), including
H3,Ps0,C9low,L5,B6 and all the forced lower sources. The old assertion
that the WHOLE third period has only the constant and two printed
poles remains unaccepted. Only CONDITIONAL on that whole assertion do
the two actual origins yield

    R_nm+p_nm=0,              D9 C0-8C9=0.                   (11.2)

Neither (4.4), (5.5), nor the new spectral split supplies an independent
equation on (11.1). In particular a future proof p_nm=0 would still
require control of R_nm and of the eighth/ninth-wall source condition
D9 C0-8C9. The all-zero possibility C0=C1=C9=0 stays in the system.
It does not imply zero primitives. If I_R or J_nm is identically zero,
or if A,B are proportional, the exact skew is zero for every kernel
before taking limits, and this selected test cannot exclude the pair.

The concrete comparison now left open can be stated without a pole
approximation or an arbitrary-density quantifier: for THESE fixed
physical columns and weights, prove an independent

    |E_H(epsilon)|<=C epsilon^(N+2),                         (11.3)

or a source relation of opposite sign sufficient for (11.2). By (6.2)
and (2.4), (11.3) is equivalent to L_AB=0 within the present expansion.
The split (2.5) specifies exactly what a proposed proof of (11.3)
must cancel: both the growing spectral window and its full complement,
with their respective eta and 1-eta coefficients for every 0<eta<1.
The paired source
equations merely return their H commutator; fixed-k radiation alone
has no logarithmic term available in this computation.

No claim is made that (11.3) is false. No physical counterpair, free
replacement density, matching deformation family, or additional
measurement was introduced. The original P-zero branch and general
N/X/CB/SC remain OPEN.

## 12. References, acceptance boundary, and source integrity

Carrying accepted facts are edce6d1507222d53 (one-exterior Green,
source, regularity), 4cd51a75ed22d09d(6) (compact relative source and
full fluid accounting), e134fee5ad2d6fa8(B) and 2c98210dc59fde04(5)
(actual two-phase finite-order entrance), ca96da6a801f83a9 (the exact
D0/P-zero scope, first odd source section and complete primitive
entrance), and aa913544e84338bb (complete forced third-row definitions
and retained constant responses). ccec61f8b1a236b2(4) was reread for
the one-obstacle nonconstant-phase scope; no nested theorem from it
is transferred to this crossing problem. Its rank result is not an
additional estimate used here.

The new distributional, matrix, kernel and asymptotic steps are all
inside this one author argument. No unverified intermediate is cited
as a fact. There is zero fact_submit authority in this round.

For background the exact primary author PDF of Maciej Zworski,
Mathematical Study of Scattering Resonances, Section 2.1, printed
pages 14-15, equations (2.1)-(2.6), was read. The current arXiv record
is 1609.03550v3, revised 11 March 2017; the downloaded bytes are the
author-hosted revres.pdf, independently hashed in the output index.
That source uses R_0(z)=(-Delta-z^2)^-1, the same positive kernel
exp(iz|x-y|)/(4pi|x-y|), and sphere area measure. Its operator E(z)
has normalization 1/(2pi), so its resolvent jump gives precisely
gamma_k=k/(16pi^2) for the imaginary part in our FF4 convention.
These definitions were checked rather than identifying different
normalizations by name. Equations (7.1),(8.1) and their applications
are rederived here, so no external theorem is a new black-box premise.
The Matlas searches returned other scalar/vector settings; none was
imported as an applicable theorem.

The complete A03 source comparison was read with SHA256
7118cd22fad4188fdaffffea714d56735588ae1cef231251fd6d2951fe3ba435.
Its v1 sign-array and v2 missing-phase versions remain untouched.
The unchanged source interface below has SHA256
196028f1dadd751300bd26a595110fe8113aba9df99e523d7c9be6d338459719
as a standalone file. Its author-status statements remain so.

## Appendix A. Complete unchanged primitive and source interface

The following source body is copied exactly from A03 SOURCE_INTERFACE.md.
It is included for the full definitions of the selected weights and
consumer; its unaccepted assertions are not promoted by inclusion.
# Original primitive/source interface carried verbatim into A02

This file reproduces definitions and the conditional comparison from the
frozen A01 WHOLE_NEARFIELD_PAIRING.md, SHA256
4bbe5d6c645ff8bcb278b6c9c5217b344193766b0bddf0e3ff9023acd749256f.
These are AUTHOR_UNVERIFIED source-interface derivations, not new accepted
predecessors. A02 uses their explicitly defined fixed primitives as test
functions. Its asymptotic applies to ANY fixed smooth periodic A,B and
therefore does not require the old A07 rational collapse to be correct.
The whole third-row definition is the one in accepted aa913544e84338bb;
its carrying Sections 1--4 were reread this round. The conditional target
R_nm+p_nm=0 and D9 C0-8C9=0 retains exactly the status explained below.
The extraction preserves every lower-source definition and old constant.

## 2. Independent audit of the complete primitive substitution

All geometric functions in this section have the accepted definitions
of ca96da6a801f83a9, restated in Appendix A. Put

    A_j=tau partial_s+2j delta,  I_R=wJ,
    A_1 I=f_(1,5)-f_(2,5)+B, A_1 J=R,
    I_R'=rho_1 R.

These are the actual based periodic primitives; I_R(0)=I_R(L)=0.
The two P-zero scalar source equations are

    int rho_2 Q5=0, Q5=Vstar S5+4L5, S5=f_(1,5)+f_(2,5),
    int rho_2 Q7=0, Q7=S7+B6, S7=f_(1,7)+f_(2,7).

Here L5=H00-Hc R-2I*R, where I*R is the ordinary product of I and R.
The scalar H00 is defined by the complete
accepted four-row residue prescription, not an omitted error.

Define the ACTUAL periodic functions

    J5(s)=int_0^s rho_2 Q5,
    T7(s)=int_0^s rho_2 Q7.

Both vanish at 0 and L. Let R2=Res_(z=-3)E_z^(2),
K=-2 T_2 R2, where T_j g=w^(-j) int_0^s rho_j g.
The complete source formulas reconstructed in Appendix A are

    C1=(2/3) int rho_3 [Ps S5+K B-H3-2I R2],
    Ps=Ps0-(3/4)Vstar J,
    C9=C9low-(3/2)int rho_3 Vstar D7-12int rho_3 J S7,
    D7=f_(1,7)-f_(2,7),
    C0=C0low+6int rho_3[e f_(1,8)+a f_(2,8)]
                       +int rho_3[f_(1,9)-f_(2,9)].             (2.1)

The definitions of H3, Ps0, C9low, C0low and B6 are complete finite
coefficient extractions, given in Appendix A. In particular lower
source terms are never allowed to disappear under the label "low".

For an arbitrary smooth periodic real eta, integration by parts gives

    int rho_2 eta Q5=-int eta' J5.                              (2.2)

A nonconstant eta does not preserve the zero scalar equation without
this derivative cost. The corresponding formula for Q7 is
int rho_2 eta Q7=-int eta' T7.

Apply (2.2) with eta=I_R. Since rho_3 J=rho_2 I_R,

    int rho_3 Vstar J S5
       =-int rho_1 R J5-4int rho_2 I_R L5.

Therefore the FULL first two coefficients in (2.1) become

    C1=(2/3)int rho_3[Ps0 S5+K B-H3-2I R2]
                        +(1/2)int rho_1 R J5+2int rho_2 I_R L5,
    C9=C9low-(3/2)int rho_3 Vstar D7
                        +12int rho_1 R T7+12int rho_3 J B6.     (2.3)

There is no division by Vstar. Its zero set is unrestricted.

Put z_j=(j+4)^2 and

    D9=(z_n-9)(z_m-9), D1=(z_n-1)(z_m-1),
    J_nm=(D9/2)J5+12D1 T7,
    p_nm=int_0^L rho_1 R J_nm.                                 (2.4)

The precise full source identity is

    D9 C1+D1 C9 = R_nm+p_nm,                                   (2.5)

where

    R_nm=(2D9/3)int rho_3[Ps0 S5+K B-H3-2I R2]
            +2D9 int rho_2 I_R L5
            +D1[C9low-(3/2)int rho_3 Vstar D7
                                  +12int rho_3 J B6].          (2.6)

These are exactly the factors and signs in MAIN26(26.8). One additional
useful form, with every multiplier derivative paid, is

    p_nm=-int I_R rho_2[(D9/2)Q5+12D1 Q7]
        =(1/2)int [I_R' J_nm-I_R J_nm'].                       (2.7)

Thus p_nm is a skew primitive pairing, not a square.

The A07 assertion that the WHOLE third period is
C0+C9/((z+1)(z+7))+C1/((z+3)(z+5)) has no native acceptance.
Conditional on that full assertion, the two actual origins require

    R_nm+p_nm=0,  D9 C0-8C9=0.                                (2.8)

The second equation retains the eighth- and ninth-wall terms in (2.1).
The case C0=C1=C9=0 is retained in (2.8).
Our actual-source representation of p_nm below does not require the
unaccepted rational collapse: it applies to the defined actual
geometric primitives and to the accepted actual phase entrance.

## Appendix A. Complete finite source definitions and the pole audit

This appendix gives the exact source interface needed in Section 2.
It does not repeat A07's high-coefficient tables or claim its last
all-degree cancellation as a fact.

Set l=-tau'/(2tau), Kc=x^2+y^2, V0=k^2+Kc/4,
Vstar=V0-tau^2+l'+l^2, v=(f-b)/2 and

    xi_1=x'-tau y, xi_2=y'+tau x,
    eta_1=xi_1'-tau xi_2, eta_2=xi_2'+tau xi_1,
    Jop z=z''+4l z'+(Kc-9tau^2+4l'+4l^2)z,
    Gminus=xy(l'+l^2-tau^2)+(x xi_2+y xi_1)l
          +tau(x xi_1-y xi_2)+Kc xy/4
          +(x eta_2+y eta_1)/4+5xi_1 xi_2/12,

    R=(v/2-ae)Vstar+[-a Jop x+e Jop y]/8
              +3tau(ay'+ex')/4+l tau(ay+ex)/4+Gminus/4.        (A.1)

Let c4=f_(1,4), g4=f_(2,4), d1=f_(1,5), d2=f_(2,5).
The complete earlier functions are

    B=2(ag4+ec4)+(-2ae+3v)(a^2+e^2)-tau u(a^2-e^2)/2
      +tau(aa'-ee')-ae tau^2-a'e'-tau(a'y+e'x)
      -3tau u(ay+ex)-tau u(x^2-y^2)-tau^2xy/2
      +u^2[-2ae-ax+ey+v+xy/2]
      +u[-2(ae)'-a'x+e'y+v']+v tau^2,

    V=[(ae)'+(a'x-e'y)/2-v'/2
                  +u(2ae+ax-ey-v-xy/2)]/tau
                         +3(ay+ex)/2+(x^2-y^2)/2,

    Q=d1-d2+B, I=T_1 Q, J=T_1 R, Lambda=(a^2-e^2)/2.          (A.2)

D0 says int rho_1 Q=int rho_1 R=0. The functions I,J and all their
derivatives are therefore periodic. Here T_j g=w^(-j)int_0^s rho_j g,
defined whenever the indicated full period is zero. Its exact identity is

    T_j A_j H=H-w^(-j)H(0), ker A_j=span{w^(-j)}.             (A.3)

The periodic kernels are not suppressed.

For a parameter zeta, let a normalized array V_j have pairs
(c_(j,q),s_(j,q)) at tagged frequency zeta+q, with offsets
q=2-j,4-j,...,j for j>=2; V_0=(0,1) at q=0, and V_1 has only q=1.
Put ell=l-(zeta+1)u and define

    T_q(C,S)=(C'+ell C-tau(zeta+q)S,
               S'+ell S+tau(zeta+q)C).

Multiplication M(B0,C0) by B0 X+C0 Y sends a pair (P,Q) at q to

    q+1: ((B0 P-C0 Q)/2,(C0 P+B0 Q)/2),
    q-1: ((B0 P+C0 Q)/2,(-C0 P+B0 Q)/2).

Let M_r=M(x,y), M_b=M(xi_1,xi_2), M_e=M(eta_1,eta_2).
The COMPLETE degree-raising array operators for 0<=a0<=6 are

    Qhat_a0=(a0+1)M_r^a0 T^2
       +a0(a0+1)M_r^(a0-1)M_b T
       +(a0+1)Kc M_r^a0/4
       +a0(a0+1)M_r^(a0-1)M_e/4
       +5a0(a0-1)(a0+1)M_r^(a0-2)M_b^2/24
       +k^2 1_(a0=0).                                      (A.4)

Zero-prefactor terms are omitted before negative powers are read.
Each derivative acts on the entire coefficient to its right.

For j<r and 1<=h<=r-j, set

    D_(j,q,h)(zeta)=sum_(v0=0)^h (-1)^(h-v0)
       binom(zeta+(j+q)/2,v0)binom((j-q)/2,h-v0),
    F_(i,m,h)=sum_(a1+...+ah=m; a_l>=1)
                                  product_l f_(i,a_l+1).

The binomials are finite falling-factorial polynomials. The two full
wall shifts are

    U_(1,r)=sum_(j<r,q,1<=h<=r-j) F_(1,r-j,h)D_(j,q,h)
                          [cos(hpi/2)c_(j,q)+sin(hpi/2)s_(j,q)],
    U_(2,r)=sum_(j<r,q,1<=h<=r-j) F_(2,r-j,h)D_(j,q,h)
          [cos((q+h)pi/2)c_(j,q)+sin((q+h)pi/2)s_(j,q)].       (A.5)

Construct G_j=-sum_(a0=0)^(j-2)Qhat_a0 V_(j-2-a0).
The particular pair at q<j is G_(j,q)/[(j-q)(2zeta+j+q)].
Append the top cosine -U_(1,j) minus all particular cosines.
At odd j append the top sine
-sin(jpi/2)[U_(2,j)+sum_(q<j)sin(qpi/2)p_(j,q)^s].
Even top sines are the complete forced states below.

In the same periodic gauge as A07,

    Z1=-zeta^2(zeta+3)Lambda/(zeta+2)
        -zeta(zeta+3)I/(zeta+2)
        -2zeta J/[(zeta+1)(zeta+2)]-zeta V/(zeta+2),

    Z2=C4(zeta)w^-2-(zeta+5)/(zeta+4) T_2 E2,
    C4(zeta)=zeta^4 H4(0)/24
              +zeta^3[I(0)Lambda(0)+H4(0)/4-a(0)e(0)v(0)],
    H4=a^4-6a^2e^2+e^4.                                    (A.6)

The choice of C4 is a scalar gauge for computing the period, not the
actual field's constant. On D0 and P=0 the complete constant-response
laws of aa913544e84338bb make the scalar period independent of the
two old constants. Their entire forced descendants, not just their
leading harmonic, are kept in (A.4)--(A.6).

For E2 construct through j=5 using s_(2,2)=Z1,s_(4,4)=0 and set

    E2=U_(1,6)+U_(2,6)+G_(6,-4)^c/[10(zeta+1)]
               +G_(6,0)^c/[6(zeta+3)]+G_(6,4)^c/[2(zeta+5)].

For E3 reconstruct through j=7 with s_(2,2)=Z1,s_(4,4)=Z2,
s_(6,6)=0 and set

    E3=U_(1,8)-U_(2,8)+G_(8,-6)^c/[14(zeta+1)]
       +G_(8,-2)^c/[10(zeta+3)]+G_(8,2)^c/[6(zeta+5)]
                                +G_(8,6)^c/[2(zeta+7)],       (A.7)

with the full G_8=-sum_(a0=0)^6 Qhat_a0 V_(6-a0).
These are precisely the complete finite prescriptions in aa913.
The signed odd parameter poles below are rational coefficient
extractions. Their tags are not combined into physical odd-origin
wall equations.

Write G(zeta)=int rho_3 E3/zeta. The pole coefficients have definitions

    C9=6 Res_(zeta=-1)G, C1=2 Res_(zeta=-3)G.                 (A.8)

For the constant coefficient use the A07 convention
C0=int rho_3(e1-16e3), e_j=[zeta^j]_(zeta=infinity)E3.
Its equality with int rho_3 e1 uses A07's unaccepted zero third-degree
period. Either convention has the same explicit eighth/ninth source
contribution in (2.1); those terms have no e3 contribution.

Here is an independent check of the small pole interface, without
re-expanding the high-coefficient tables. At zeta=-3 set
L_s=partial_s+l+2u. The complete regular input to the first residue is

    V0 at tag0=(0,1), V1 at tag1=(3a,3e),
    V2 at tag0=(3tau u/2,[Vstar-8tau^2+4lu+4u^2+2u']/8),
    V2 at tag2=(3(2ae-v),3(J-V)).

Consequently the first particular residue at relative degree four is

    (Pc,Ps)=-(1/4)[Qhat_0 V2+Qhat_1 V1+Qhat_2 V0]_(tag2,-3). (A.9)

Its top cosine is -Pc. The full second-state residue is
K=Res_(-3)Z2=-2T_2 R2, R2=Res_(-3)E2; by accepted ca96 the
complete E2 period has no pole at -3, so K is periodic and
A_2 K=-2R2. Its homogeneous kernel is retained by (A.3) and the
accepted zero constant-response law.

To make the local Ps0 coefficient explicit, let
Wc=2ae-v and put
Dloc=[Qhat_1 V1+Qhat_2 V0]^s_(tag2,-3), the sine component
of that pair, using (A.4).
Then

    Ps0=(3/4)[(L_s^2+V0-tau^2)V
                         +2tau L_s Wc+tau'Wc]
             -3[R'+(4l+2u)R]/(4tau)-Dloc/4.                (A.10)

Indeed L_s J=R/tau+lJ, so

    (L_s^2+V0-tau^2)J
                  =Vstar J+[R'+(4l+2u)R]/tau.

Only Qhat_0 acting on the tag2 input of V2 contains J in (A.9).
This proves Ps=Ps0-(3/4)Vstar J, including every multiplier derivative.

Let R3=Res_(-3)E3 and define

    H3=R3+Ps(d1+d2)-K(d1-d2).                               (A.11)

This definition is an explicit finite extraction from (A.4)--(A.7).
The first residue section occurs at relative degree four. Its only
single fifth-wall shift into the final wall row has tag2 derivative
factor -1 and tag4 derivative factor +1 at zeta=-3. The second-wall
sine signs are -1,+1. It contributes exactly
-Ps(d1+d2)+K(d1-d2).
Fresh later divisors at this pole have tag 6-j, unreachable from a
harmonic newly introduced by a fifth or higher wall coefficient.
Thus R2,K and H3 retain all lower terms, with no additional fifth or
higher source hidden in H3. The raw pole in E3/zeta has the factor
-1/3, proving the C1 formula in (2.1).
The identity A_3(KI)=K A_1 I+I A_2 K and complete periodicity give
the printed integration-by-parts form of C1.

For L5, take the entire Rminus=Res_(-1)E2 from (A.4)--(A.7).
Extract its term H0 independent of J,J',J'',J''' before making
primitive substitutions, and put H00=H0-Vstar(d1+d2)/4. Accepted
ca96da6a801f83a9 proves exactly

    Hc=-5a^2+2e^2-V-Vstar/16+tau^2/2-lu/2-u^2-u'/4,
    int rho_2[Vstar(d1+d2)+4(H00-HcR-2I*R)]=0.              (A.12)

This specifies every term of L5. It is not an independently adjustable
function.

Let g1=[zeta^1]_(zeta=infinity)E2 and set B6=g1-S7.
The complete sixth/seventh dependence is

    g1=S7+4(e f_(1,6)-a f_(2,6))+g1low.                    (A.13)

The coefficient 4 comes from the difference
zeta(zeta+5)-zeta(zeta+1) in the forced degree-five harmonic and the
direct first-odd displacement. The accepted full P-zero scalar is
int rho_2 g1=0. Thus (A.13) defines Q7 and T7 with all terms present.

The complete seventh source enters E2 as zeta S7 and hence Z2 as
-zeta(zeta+5)/(zeta+4) T_2 S7. Its propagated degree-four column is
regular at -1,-3. The direct degree-two displacement in E3/zeta is

    s20 D7+(zeta+2)Z1 S7/zeta,
    s20=-[ell'+ell^2-zeta^2 tau^2+V0]/[4(zeta+1)].

At -1 its two residues are -Vstar/4 and -2J. Multiplying by 6 in
(A.8) proves the C9 formula in (2.1).
Define C9low as the coefficient of this FULL formula independent of
both seventh-wall coefficients; equivalently subtract these two
explicit contributions from the fully defined C9.
The eighth/ninth contribution to E3/zeta is
6(e f_(1,8)+a f_(2,8))+f_(1,9)-f_(2,9).
The factor 6 is the difference
zeta(zeta+7)-zeta(zeta+1), including the complete odd response.
Define C0low by subtracting exactly these displayed terms from C0.
No bulk term at this degree contains eighth/ninth coefficients.

These are coefficient extractions from the fixed original finite
source. They are not deformations or independent physical variations.
They independently justify the small-source algebra used in (2.1)--(2.7).
They do not establish the unaccepted full A07 rational collapse.


# Proof — independent atomic Gram test on the unchanged first output

execution_backend: PHAROS. AUTHOR_UNVERIFIED.
Every new assertion below is internal to this single whole author object.
Native dependencies are a29d2dae13ff679c, ac6edaca56e3ddfa,
9c6765dbbdd8695f, edce6d1507222d53 and affc6ad13adab66d.
No author finding is used as a premise.

## 1. What zero density means for the proposed test

Fact a29d2dae13ff679c S2 gives the exact current formula
b_a=2gamma Re(q_a conjugate(T_a^*r)). Its Poisson adjoint uses
physical area on Sigma_a and ordinary angular area. Thus for every
real smooth g_a,

 (2gamma)^-1 integral b_a g_a dS
   =Re integral conjugate(T_a(q_a g_a))r
   =Re<H_a,r>_0.                                        (P1)

This identity is global on the complete wall. It holds through every
zero of q_a and every nodal crossing. We do not form H_a/q_a or an
analytic real quotient, and impose no fictitious incoming extension.
The exact criterion and all incoming-source compatibility needed for
that criterion belong to accepted a29 at their stated scope.

Zero b_a implies (P1) is zero for our test. The converse from one
vanishing test is not used. All plane-direction families below are
mathematical Green kernels, not additional physical illumination data.

The actual outer shape derivative is R'_u=-V_u, by ac6 P5.3. Therefore

 r=F_R0-aV-I_path,
 I_path=integral_0^a(F_Vu-V)du,
 ||I_path||0<=Lresp a²/2.                                (P2)

This is an exact integration of the already executed path. In
particular the parameter a will never be chosen from an angular
inner product.

## 2. Strict Gram positivity from the actual point singularity

The atomic field underlying A is
w_Z=-J q0(y)(P_0,y-P_0,Ty)/2.
The points y and Ty are distinct, J>0 and q0(y) != 0, by the native
selection. Both this field and E_0(q0 f) are outgoing and homogeneous
on the connected G_B0.

Suppose A=cV for a complex constant c. Complete far-field uniqueness
would give w_Z=c E_0(q0 f) on G_B0: the outgoing spherical expansion
outside an enclosing sphere has all coefficients zero for the
difference, and unique continuation propagates this through G_B0.
The right-hand side has a smooth conormal on the complete wall,
since q0 f is smooth and the complete exterior solver has smooth
boundary regularity.

Take the normal trace at wall points z' near y but distinct from y
and Ty. Native 9c Part I §§2–4 gives the physical-area kernel

 partial_nu P_0,y(z')=K(z',y),
 Re K(z',y)=(2pi)^-1|z'-y|^-3+O(|z'-y|^-2),
 Im K(z',y) smooth.

K(z',Ty) is smooth near y. Multiplication by the fixed nonzero
complex coefficient -J q0(y)/2 leaves a nonzero order-three
singularity. It cannot equal the smooth conormal of c E_0(q0 f).
This contradicts the exterior identity. The same argument covers c=0.
Moreover V cannot vanish, since v>=7z/8>0 and vanishing complete FF4
would force its entire observed field to vanish.

The two angular vectors A and V are consequently complex linearly
independent, hence real linearly independent. For real x1,x2,

 (x1,x2)G(x1,x2)^t=||x1 A+x2 V||0²

is positive for every nonzero real pair. In particular G22>0 and
det G>0. Completing the square yields

 ||A-tV||0²=G22(t-G12/G22)²+det(G)/G22>0.                 (P3)

Minimization over the explicit compact interval I gives exactly the
clamp formula in S4. This proves a strict, source-specific margin,
not a full-X-to-angular norm conversion.

## 3. The actual damping coefficient lies in a fixed interval

Put Lhat=delta^-1 L^- and
A_delta=Re<Lhat,V0>_X/v². By the TWO native approximation bounds,

 ||Lhat-V0||X<=z/4, v>=7z/8,
 |A_delta-1|<=2/7.

Hence 5/7<=A_delta<=9/7. Odd-even orthogonality is valid in the
exact master X because its individual Cartesian derivative terms
are invariant under T; the same is true on the sphere. Thus

 gpair=delta A_delta v².

For the actual epsilon in R0=s²L+epsilon, (3) gives

 |Re<epsilon,V0>_X|/(s²delta v²)<=A_delta/16.

Substitute the ACTUAL ac6 rule for a, obtaining

 kappa=t0[A_delta+
            Re<epsilon,V0>_X/(s²delta v²)]
       in [(1/4)(15/16)(5/7),(1/4)(17/16)(9/7)]
       =[75/448,153/448].                               (P4)

No asymptotic replacement of kappa by 1/4 is made. These rational
bounds are evaluated consequences of the old source and first-step
predicates. They do not imply an angular alignment.

## 4. Physical-area smoothing and its price

Use the angular coordinate disk in S5, with radius sigma0 small
enough that its closure and its half-turn are disjoint. J0 is positive
on its compact closure. Direct change of variables gives

 integral beta_sigma dS0
 =N_sigma^-1 integral beta(t)J0(theta_*+pi+sigma t1)dt=1,
 J_min<=N_sigma<=J_max.

Rotational invariance of B0 and p gives q0(Tz)=q0(z) and
P_0,Tz(x)=P_0,z(Tx). The exact Poisson formula therefore yields

 A_sigma=-J/2 integral beta_sigma(z)q0(z)
                         [Q_0(.,z)-Q_0(.,Tz)]dS0(z).    (P5)

The bracketed vector multiplied by q0 is C1 from the coordinate
disk into angular L². This follows directly from native 9c's
complete smooth FF4 kernel, or ac6 P2 with the indexed plane loads.
Let C_at be J/2 times a Lipschitz majorant of this vector in those
angular coordinates. Since every point in the bump is at angular
distance at most sigma, (P5) gives ||A_sigma-A||0<=C_at sigma.

The selection in S6 ensures ||A_sigma-A||0<=m_*/8<=m_kappa/8.
Set H=W_kappa+(A_sigma-A). Cauchy-Schwarz gives

 Re<H,W_kappa>_0
 >=m_kappa²-||A_sigma-A||0 m_kappa>=7m_kappa²/8,
 7m_kappa/8<=||H||0<=9m_kappa/8.                         (P6)

Both zeta_sigma and f are real and T-odd. Thus H is exactly odd.
The real profile g0=zeta_sigma-kappa f has L1 norm at most
J+kappa||f||L1. No complex multiplier was used to improve the pairing.

For a multiindex of order l, angular derivatives of beta_sigma
are bounded by J_min^-1 sigma^(-l-2) times the corresponding fixed
derivative of beta. Their L² bounds have power sigma^(-l-1),
because the support area is O(sigma²). The fixed metric and chart
conversion matrices give the Cj and Hj estimates on Sigma0.
The surface map Y_u and its inverse have bounded derivatives of
every fixed order on this one paid compact path. Leibniz applied to
g_u composed Y_u=c_u g0 gives (8), including derivatives of c_u and
all metric conversions.

The old global derivative bound 3/4<=singular values(DPsi)<=5/4
implies j_u^S<=25/16. Also |c_u|<=1. Thus
||g_a||L2<=5||g0||L2/4. The two lobes have disjoint support and equal
L² norms, so
||zeta_sigma||L2=J||beta_sigma||L2/sqrt(2).
Another change of variables gives
||beta_sigma||L2<=sigma^-1 sqrt(J_max)||beta||L2/J_min.
These prove the explicit L² price.

The scale sigma is chosen only for a mathematical test on the
already fixed body. It neither shrinks a physical channel nor
modifies n,h,delta,a or the original f.

## 5. Kernel transport without a concentration-dependent derivative loss

The exact current response, pulled to Sigma0, is

 H_u=integral_Sigma0 K_u(y)g0(y)dS0(y),                  (P7)
 K_u=j_u^S c_u (q_u composed Y_u)(Q_u composed Y_u).

This retains the actual normal, area, conormal and full FF4 kernel.
A point column still means a unit mass with respect to CURRENT
physical area. The displayed j_u^S is the one necessary change of
integration measure; it is not incorporated a second time in Q_u.

Here are forward definitions that certify C_dotK and its finiteness.
On the fixed truncated exterior, use the complete weak operator
A_u from ac6 P5.2, with all outgoing sphere DtN multipliers. Its
inverse norm is at most K_B. The original plane load ell_p and the
mathematical indexed loads ell_omega for exp(-ik omega·x) on S45
are independent of u, because the ambient map is the identity there.
Write

 L_p=||ell_p||, L_Q=(integral ||ell_omega||²domega)^(1/2),
 B_f=c_A1||f||C1,

where the weak dual norms and c_A1 are the native ones.
The matrix coefficient formula in ac6 P5.2 yields a finite C_coef
such that coefficient derivatives in u through W3,infinity are
bounded by C_coef||f||C6 on the compact path. This constant is a
maximum of derivatives of det F and det(F)F^-1F^-T on the paid
matrix ball, times the fixed collar extension bounds.

For either load ell, differentiation gives

 u_ell=A_u^-1 ell,
 dot u_ell=-A_u^-1(dot A_u)u_ell,
 ||dot u_ell||H1<=K_B² B_f ||ell||.                      (P8)

The native local Dirichlet H4 estimate on nested COMPLETE outer
collars has a uniform constant C_E. Since u_ell is homogeneous
there, enlarge this constant to include the finite overlap factors:

 ||u_ell||H4<=C_E K_B||ell||,
 ||dot u_ell||H4<=
 C_E[C_coef||f||C6 C_E K_B+K_B² B_f]||ell||
                    =:D4||ell||.                       (P9)

Indeed dot u has zero Dirichlet trace and its collar equation is
L_u dot u=-(dot L_u)u. Differentiating its divergence expression
through two spatial orders uses coefficients through W3,infinity
and u through H4, giving the first term in (P9). Its global H1
term is the second. This supplies a parameter derivative by the
complete weak inverse; no thin-source C0 convergence is differentiated.

Let a_u^N=|DPsi_u^-T nu0|. The scalar material conormal identities are

 q_u composed Y_u=a_u^N partial_nu0 u_p,
 Q_u(omega,Y_u .)=a_u^N partial_nu0 u_omega.

Let a0N and a1N bound a_u^N and its u derivative, and let C_tr
bound the H4-to-continuous-normal-trace map. Then valid bounds are

 Qp0=C_tr a0N C_E K_B L_p,
 Qp1=C_tr(a1N C_E K_B+a0N D4)L_p,
 KQ0=C_tr a0N C_E K_B L_Q,
 KQ1=C_tr(a1N C_E K_B+a0N D4)L_Q.                        (P10)

These bound respectively the sup norms of the original conormal
and its pullback derivative, and the uniform-in-y angular L²
norms of Q_u and its pullback derivative. All angular modes occur
in L_Q; no extra measured incident direction is required.

Let S0,S1 be the sup norms of j_u^S c_u and its u derivative.
They are finite algebraic geometry constants. In fact j_u^S c_u
equals det DPsi_u on the wall, by the exact normal identities in
ac6 P5.3, but no simplification is needed. The product rule gives

 C_dotK<= S1 Qp0 KQ0+S0 Qp1 KQ0+S0 Qp0 KQ1.              (P11)

Equations (P8)–(P11) are an independent complete-forward majorant,
not a target inverse norm. They contain the fixed original f,
but no derivative of the concentrated test.

Integrate (P7) in u and use its L1 mass:
||H_a-H||0<=a C_dotK||g0||L1.
This proves (13). A cruder mixed shape Hessian estimate in
||g0||C6 would introduce a false need to pay sigma^-8 in this
particular transport bound. Physical higher profile costs have
not disappeared; they remain explicitly in (8).

## 6. Reconstruct the exact finite source and its signed scalar

Native affc P6 and ac6 P8.2 give the complete lift/complement
decomposition at the same six roots. Dividing its matrix equation
by the indicated powers of t_h proves (9). On G_C the lift volume
sources have no support, so the complete outgoing Dirichlet
representation gives

 w_h,j/t_h=E_C mu_h,j,
 v_h^bg-U_C=E_C nu_bg,
 W0-U_C=E_C g.

The finite lift forcings cancel the complementary forcing in the
full physical field. Hence U_B0-U_D=E_C Xi_h on G_B0.
All hidden fluid and every physical wall entered the solver that
produced these quantities. Only W0, the OLD outer continuation,
is used here. No continuation of the moved U_Ba is asserted.

Subtracting the two complete coefficient equations gives (10).
The imaginary part of z^*(A_n-ik Ghat_h)z, with A_n real symmetric,
has absolute value k z^*Ghat_h z. Since Ghat_h>=g_K I/2,

 ||(A_n-ik Ghat_h)^-1||<=2/(k g_K),
 ||c_h-c_n||<=e_c.                                      (P12)

This includes the linked original-plane load and every Gram cross
term. In particular a zero third MODEL coefficient would not
justify dropping the third PHYSICAL coefficient.

For the specific scalar kernel k_H from (15), put

 K_H0=sup_GammaC |k_H|,
 K_H1=a Lipschitz majorant in the actual source-distance convention,
 h_H,j=sum_p r_pj k_H(y_p),
 delta_H,j=integral k_H dmu_h,j-h_H,j,
 k_h,j=integral k_H dmu_h,j.

The actual aperture decomposition is
integral k_H dmu_h,j =
 sum_p k_H(y_p)mu_h,j(aperture p)
 +sum_p integral_aperture_p [k_H(y)-k_H(y_p)]dmu_h,j(y).
It is exact for complex measures, without a chosen first mode.
Thus

 ||delta_H||C3<=e_Htest
   :=sqrt(3)[K_H0 e_mass+K_H1 d_ap M_TV].                 (P13)

The exact finite-h signed correction is

 E_fin=-Re[
    integral k_H dnu_bg
    +sum_j c_n,j delta_H,j
    +sum_j(c_h,j-c_n,j)k_h,j].                           (P14)

Here the sums are complex bilinear products as written; the
Euclidean Cauchy-Schwarz inequality still bounds their moduli.
The background has total variation at most C_bg h³. Consequently

 |E_fin|<=C_bg K_H0 h³+e_Htest C_c
                       +(||h_H||+e_Htest)e_c.           (P15)

The complete Yplus kernel bounds imply
K_H0<=T_kappa K0plus, K_H1<=T_kappa K1plus and
||h_H||<=T_kappa H_K. Therefore (P15)<=T_kappa Eplus.

The native finite source model includes the shifted missing row,
the fixed feedback, every real-row perturbation and the full
passive quotient. Its remainder is bounded by C_R s³ in Yplus.
This proves |E_disc|<=T_kappa C_R s³ without assigning an
independent sign to any one physical coefficient.

Parity gives integral k_H g dS=0, since g, C and E_C g are even,
whereas H is odd. Thus a completely equivalent exact evaluation
of the initial scalar is

 Re<H,F_R0>_0
   =-Re[integral k_H dnu_bg
                  +sum_(j=1)^3 c_h,j integral k_H dmu_h,j]. (P16)

Equation (P16) makes explicit the source cancellation being tested.
It is not a replacement of the linked physical source by arbitrary
coefficients or arbitrary densities.

## 7. Evaluate the leading signed term and keep every error

Insert (P2) into (P1), first adding and subtracting H:

 I_a=Re<H,F_R0>_0-a Re<H,V>_0
                    -Re<H,I_path>_0+Re<H_a-H,r>_0.     (P17)

The definition of E_disc and E_fin replaces the first term by
s²Re<H,F_Ldelta>_0+E_disc+E_fin.
Because H is odd, the EVEN passive term in L_delta drops from
this ONE original-wall pairing. Its exact odd part is
J_delta g_delta(y_delta)(P_C,y_delta-P_C,Ty_delta)/2.
The native gap estimate rewrites its angular field as
delta(A+D_gap). Finally a=kappa s²delta exactly, so the two
leading terms in (P17) combine into

 s²delta Re<H,A-kappa V>_0=s²delta M_kappa.               (P18)

This is the central evaluated term. It is positive by (P6)
regardless of the unknown sign of the R6 single-f optical moment.

Bounds for E_gap, E_disc, E_fin and E_path follow from their
definitions, (P2), (P15) and the native gap/source bounds.
For the last term use the complete r, not its odd leading part:

 |E_move|<=a C_dotK B1||r||0.                            (P19)

The moved body need not have the old half-turn symmetry.
This is why E_move carries the passive term, physical third
coefficient and all finite-source errors through the exact r.

Adding these estimates proves (16)–(18). If b_a were zero,
the sum of the five SIGNED physical corrections would have to
equal the strictly negative number -s²delta M_kappa. Its
absolute magnitude is bounded below by 7s²delta m_kappa²/8.
This is a definite necessary cancellation for this source;
it is not merely the instruction to evaluate b somewhere.

If D_test>0, (P1) and Cauchy-Schwarz on the CURRENT physical wall
give 2gamma D_test<=||b_a||L2||g_a||L2. This proves (20).
All test prices were fixed in §4. For reference, the current
smooth kernel also gives, at any fixed j,

 ||b_a/e||Cj
 <=2gamma (||r||0/e)
   sum_(l=0)^j binom(j,l)||q_a||Cl
       sup_y||nabla_y^(j-l)Q_a(.,y)||0,

after enlarging by the fixed tensor/product constants and summing
orders through j. Area then bounds its H4 norm. Together with
(20), these are forward-defined numerator and denominator inputs
for the conditional scalar payer in native a29. That observation
does not verify D_test or any subsequent nonlinear step.

## 8. Compare the positive margin with the old error reserves

The combined source restriction in (3) gives

 (C_R s³+Eplus)/(s²delta)
 <=ell eta/(16delta)
 =gpair/(16delta v)
 =A_delta v/16
 <=||Lhat||X/16<=9z/128.                                (P20)

The old gap restriction contributes at most z/8. For the remaining
path part, use a<=t0 e0/v, e0<=e_* and the native threshold

 e_*<=v_-²/(64t0 C_*)=v²/(256t0 C_*),
 v_-=v/2, C_*>=Lresp.

It follows that Lresp a<=v/256, and therefore

 Lresp a²/(2s²delta)<=kappa v/512
 <=(153/448)(9z/8)/512
 =1377 z/1835008 < z/1024.                              (P21)

Combining z/8+9z/128+z/1024 gives exactly 201z/1024.
The sharper literal bound e0<=17e_*/128 is available but unnecessary
for this comparison. We have not inserted any new n or h predicate.

Since a/(s²delta)=kappa, (17), (P20)–(P21) give the sufficient test
(22). This is the required comparison of the signed leading term
and the FULL error. Its last term includes the complete current
forward-kernel derivative from §5. Neither this term nor the
angular Gram fraction is bounded by declaring them finite.

In particular the positive-definite Gram matrix cannot simply be
replaced by the X pairing matrix. Its determinant has been proved
positive, not proved large enough for (22). Exact signed evaluation
via (P14), (P16) and (P17) could improve the majorant. That exact
frozen evaluation also remains open here.

## 9. Stress test of the missing norm inference

This is a diagnostic of a proposed inference, not a reselection
of the current physical member. Consider the geometrically scaled
reference tori at frequency k, obtained from the reference at k=1.
For corresponding points and a fixed dimensionless angular
profile f, direct substitution in Helmholtz and its boundary
condition gives

 q_k(x/k)=k q_1(x), P_k,x/k(z)=k² P_1,x(kz), J_k=k^-2 J_1,
 Z_k(z)=k Z_1(kz), V0,k(z)=k V0,1(kz).

Consequently their FF4 functions A and V are independent of k.
Let A_j be the sum of the squared L² norms of derivatives of
EXACT order j of the nonzero Z_1 on 50<|x|<52, and let B_ang
be its full angular H² norm squared. The native norm is exactly

 ||Z_k||X²=k^-1 A_0+k A_1+k³ A_2+B_ang.                  (P22)

A_0>0, and A_2>0: if every second derivative vanished on the
annulus, Z_1 would be affine there, and Helmholtz with positive
frequency would make it zero, a contradiction. Hence z(k)
tends to infinity as k tends to zero or infinity, while the
angular norms of A-tV remain bounded uniformly for t in I.

If an approximation hypothesis is desired for the same angular
f in this diagnostic, choose the smooth atomic approximation and
then its finite real Fourier approximation sufficiently accurately
in each of the finitely many nonzero volume-order and angular
components separately. Native ac6's Poisson smoothing proves all
these convergences. The resulting componentwise bounds imply
||V0,k-Z_k||Yplus<=||Z_k||X/8 for all k after using the appropriate
fixed component norms of Z on A and Aplus in the choice.
Only finitely many positive comparison constants are involved.

Thus no positive k-independent angular fraction m_kappa/z can
follow from these complete observer conventions and the native
profile approximation alone. This does not show failure at the
preassigned current k, and does not disprove a source-specific
comparison using its actual constants. It explains precisely why
an X angle is not the missing optical lower bound.

We also tested the global phase-collinearity route: the condition
Re(q_a conjugate(T_a^*r))=0 gives a local real proportionality only
away from zeros. A contradiction would require a global incoming
source extension and compatibility theorem. None was proved, and
the present argument neither assumes that theorem nor repeats
R52's local nodal analysis.

## 10. Exact scope

The new independent test is a real smooth complete-wall test,
with explicitly paid physical-area and fixed-order profile norms.
Its positive leading margin comes from the actual point-source
singularity and a two-dimensional full-FF4 Gram matrix, with the
literal spent amplitude. The exact finite source and all old
physical errors enter a signed identity.

This whole argument is AUTHOR_UNVERIFIED. It proves at author
scope the cancellation that b_a=0 would require; it does not
prove that this cancellation fails for the frozen physical
coefficients. No positive useful D_test, actual b_a=0 example,
nonlinear profile budget, repeated return, exact pair or new
accepted fact is claimed. No new incident measurement, inward
continuation of B_a, lost node or discarded resonance occurs.


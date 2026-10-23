## P9. Fixed-n normalized cavity field, with all coefficients and moments

P1--P8 are included in this proof as internal arguments. Their finite
selection is strengthened by P9--P14 BEFORE n and h are finally selected.
The literal formulas of the R39 path are unchanged. The seven native
facts listed in the ledger, plus the exact-scope ordinary handoff method
in native4137, are the only accepted mathematical inputs. No AUTHOR R39,
R8 or current parallel branch is a premise.

After the finite rows, tags, routes and their buffered interval J have
been fixed, all moving inner entries lie in a northern hemisphere and
avoid both poles, uniformly on this compact interval. The final fixed
southern six-control patch avoids the south pole. P4--P5 explicitly keep
the entire route isotopy out of protected polar collars. Take r_pm>0
small enough that the closed disks |w|<=4r_pm in Psi_pm and slightly
larger cavity-side collars miss the routes, their normal-ended extensions
and the control support. At this finite n the minima are positive.
Require h sufficiently small that all physical mouths and h^2 rounding
miss these collars. They are now the SAME physical collars for all lambda.
On them the material wall is exactly the reference sphere and T_u is
identity. In particular nu_D=-omega on this whole patch, not merely to
leading order. This construction uses the new R39 directions and support;
none of the old polar radii is inherited.

Use native428 P2--P3 on the supplied family. In canonical, untuned
coordinates the real moments are

 l_j(v)=integral_K0 phi_j v, j=1,2,3,
 W_h,lambda={v in the complete zero-material H1 space:l_j(v)=0 for all j}.

The full complementary inverse is uniform on J. Its proof retains the
three removed eigenmodes and every other cavity, channel, fringe and
exterior mode; it is not a one-mode truncation. At the SAME small roots
Re Z=t_h^2 A_lambda, |u_h|<=C_root h^3, its lifts satisfy

 max_j ||w_j-phi_j||_H1 <= C_n(h^(3/2)+|u_h|),
 ||v_h||_H1<=C_n ||load_p||.                          (9.1)

These inequalities are native428 (3.1) and its complete complementary
solve. The cap H1-to-L4 trace estimate in that proof costs h^(3/2);
uniformity is over this one supplied compact family, after n is fixed.
The zero-moment background v_h carries the entire original incident load.

Let w^phys=w o T_u^-1, v^phys=v_h o T_u^-1 and c_hat=t_h alpha_h.
At the roots the exact identities are

 Z=t_h^2 A_lambda-ik(F_h)^*F_h,
 b_h=4pi F_h(-d), Z alpha_h=b_h,
 U_D=v^phys+sum_(j=1)^3 w_j^phys alpha_h,j.           (9.2)

The volume sources cancel: -(Delta+k^2)w_j^phys=sum_i Z_ij sigma_i
and -(Delta+k^2)v^phys=-sum_i b_h,i sigma_i, where
sigma_i=(phi_i/det DT_u) o T_u^-1. Thus (9.2), including its background,
solves the homogeneous physical equation even in the cavity. The
ordinary far-field columns F_h and the linked load have not been made
free. Native428's complete mass and coefficient comparison gives

 sup_J |c_hat-rho_lambda(1,i,0)|<=e_c(h),
 sup_J |c_hat|<=C_c+e_c(h).                           (9.3)

The complete 3-by-3 Gram, its cross terms, b_h,3 and c_hat_3 all remain.
In particular c_hat_3 contributes a near-constant error at each pole;
it is among the errors that must be smaller than the NEW cap radius.

On any of the fixed protected collars, T_u is exactly identity. There,
subtract the actual limiting mode combination from (9.2):

 t_h U_D - rho_lambda(phi_1+i phi_2)
 =t_h v_h +sum_j c_hat_j(w_j-phi_j)
               +sum_j(c_hat_j-rho_lambda c0,j)phi_j.  (9.4)

The H1 norm of (9.4) on a larger protected collar is bounded by

 C_n[(C_c+e_c)(h^(3/2)+C_root h^3)+e_c+t_h].         (9.5)

For h with e_c<=1 this is the expression in T1 with an enlarged fixed-n
constant. It uses neither observer convergence alone nor a parameter
derivative of its modulus. The third coefficient and background have
been paid individually before they are combined.

For clarity about moving modes: (9.1)--(9.5) compare all lambda spaces
as zero-extended H1 spaces in the fixed ambient ball; their canonical
moments are the fixed l_j. If instead a route-following ambient map
Phi_h,lambda is used to put the problem on one reference domain, the
pulled moment density is phi_j(Phi_h,lambda(x)) det D Phi_h,lambda(x).
It is NOT phi_j(x). Its parameter derivative contains both
Dphi_j(Phi) partial_lambda Phi det D Phi and
phi_j(Phi) partial_lambda det D Phi. Higher derivatives contain all
product/composition terms. The exact right inverse is obtained by
pulling back the three original moment test functions. Native428 P7
charges their norms, the full saddle matrix and all six implicit roots.
The comparison (9.4) is coordinate invariant and does not omit these
terms; it simply does not differentiate in lambda. On the protected
collars both the route map chosen in P11 and T_u are identity.

## P10. Spatial elliptic transfer, actual zeros, and one reference chart test

Set Z_lambda=t_h U_D-rho_lambda(phi_1+i phi_2) on the protected fluid
collars. Both terms solve the SAME homogeneous Helmholtz equation there
and have zero trace on the SAME fixed smooth spherical face. The complete
source cancellation in (9.2) is essential to this assertion. On nested
smaller collars, native9c Part II.2 gives

 ||Z_lambda||_H4 <= C_n ||Z_lambda||_H1(larger collar). (10.1)

Its constant uses the fixed spherical chart and positive collar
separation. One can localize its displayed estimate with cutoffs: the
commutator is supported in the larger collar and the successive
Dirichlet estimates absorb lower local derivatives into the larger H1
norm. The tangential difference-quotient proof followed by solving for
the highest normal derivative applies here with constant Helmholtz
coefficients. Iterating it gives H^r for any fixed r. Normal trace from
H4 is H^(5/2) on the two-dimensional wall and hence C1. Further iterations
give every fixed Cj. No infinitely many smallness conditions are imposed
on h: only j=1 is needed for qualification; higher constants are finite.

The material normal on the actual patch is -omega, so
partial_nu phi_j=-q_*sqrt(3/(4pi)) omega_j. Equations (9.5)--(10.1)
give exactly T1 with a_lambda=-q_*sqrt(3/(4pi))rho_lambda. The normal
does not require any unproved endpoint normal convergence: here it
is identical for every member. Away from these patches the actual
normal and area are computed from the full map in P12.

Put r=min(r_+,r_-), a0_min=a_min. The rational quotient N(x)/D(x)
has bounded derivative in the l1 coefficient norm on the same neighborhood
as P4, and sum_p |vtilde_p|<=C ebar. Therefore

 sup_(0<=lambda<=Lambda)|a_lambda-a_0|<=C_a Lambda s^2. (10.2)

All constants here precede n; the tiny tags remain in the quotient and
its denominator lower bound. Impose the additional initial n test
C_a Lambda s^2<=a_min/4096. After the finite cap radii are fixed,
impose at the initial h selection

 epsilon_q,1(h)<=a_min r/4096.                        (10.3)

Each is eventually attainable in its stated order. No rate in n is
inferred for the constant C_n,1, and a tiny north cap does not disappear
from (10.3).

Identify C with R2 and write t_h q_h,lambda o Psi_pm=a_lambda w+E_lambda(w).
On |w|<=2r_pm, both the error value and derivative are <=epsilon_q,1.
The map w -> -E_lambda(w)/a_lambda sends the closed disk of radius
r_pm/4 into radius r_pm/4096 and has Lipschitz constant <=r/4096<1/2.
Its unique fixed point w_lambda is the actual zero. Integration along
straight segments gives

 |Q_lambda(w)-Q_lambda(w')| >= (a_lambda-epsilon_q,1)|w-w'|/t_h.

It proves injectivity on the whole disk, actual derivative singular
value >=a_min/(2t_h), and uniqueness of that zero there. On an annulus
r_pm/2<=r'<=r_pm, the error value is <=a_lambda r'/2048 and its
angular derivative is <=epsilon_q,1 r'<=a_lambda r'/4096. Expanding
Im(conj(Q) partial_theta Q) and dividing by |Q|^2 yields a lower bound
strictly greater than 1/2. The same inequalities give the modulus in T2.
The straight homotopy from a_lambda w to a_lambda w+E_lambda never
vanishes on these circles, giving winding one in chart coordinates.
The two sphere chart orientations are opposite.

This is also a PHYSICAL estimate. The singular values of D Psi_pm on
|w|<=2r_pm lie between R_cav and 2R_cav. Thus the derivative in a unit
physical tangent direction has smallest singular value at least
a_min/(4 R_cav t_h). The pulled area is exactly
R_cav^2(1-|w|^2)^(-1/2)dw_1dw_2. In q-image coordinates with inverse
w=Z_lambda(zeta), the density is
R_cav^2(1-|Z_lambda(zeta)|^2)^(-1/2)|det D Z_lambda(zeta)|.
The inverse exists on a common positive image disk of radius, for
example, a_min r_pm/(16t_h) about zero. Its first derivative is at most
2t_h/a_min. Differentiating Q_lambda(Z_lambda(zeta))=zeta recursively
expresses each higher derivative as this inverse times products of
lower inverse derivatives and spatial derivatives of Q_lambda. T1 and
the fixed cap geometry give finite bounds for all these factors.
This also prices physical area ratios if a supported zero-mean phase
profile is later transported; it is not an implementation theorem for
such a phase control.

We now verify the SPECIFIC initial-reference q test, which is stronger
than the mere existence of some zero at each lambda. Let w_0 be the
actual zero for lambda=0 and use the centered coordinate x=w-w_0
on |x|<=r_pm/2. The center satisfies |w_0|<=r_pm/4096. Let
lambda_ref be the actual smallest singular value of the real derivative
of q_h,0 o Psi_pm at w_0. Then lambda_ref>=a_min/(2t_h).
Its derivative variation on this centered disk is at most
2epsilon_q,1/t_h<lambda_ref/4.
Since the ambient maps of P11 fix the whole patch, the pullback
q_h,lambda o Xi_lambda is evaluated at this same physical point.
By (10.2)--(10.3), its difference from q_h,0 on the centered disk is
bounded in derivative by

 (|a_lambda-a_0|+2epsilon_q,1)/t_h < lambda_ref/8,

and in value by

 [|a_lambda-a_0|(|w_0|+r_pm/2)+2epsilon_q,1]/t_h
                   < lambda_ref(r_pm/2)/16.           (10.4)

For the value estimate use r<=r_pm and the explicit factors 4096.
These are the actual tests of nativeac6 proof section 6, now proved
for the changed rows, controls and source path. The reference itself
has zero difference. All statements concern the same h and the same
six roots throughout; no q chart is repaired at the endpoint.

## P11. Actual ambient displacement, full maps, and inverse factors

We need the displacement bound in the ordinary geometric envelope;
finiteness of an arbitrary flow price would not by itself imply it.
Let W_lambda be the physical centerline-transport field constructed
in P5 by radial extension of the angular field. On the given buffered
interval it preserves K0, is zero at the fixed housing and control
support and on the protected polar collars, and satisfies

 ||W_lambda||_C0<=C ebar,
 ||D W_lambda||_C0<=C_n,
 |r_p'|<=C_n h.                                      (11.1)

Physical/dimensionless conversion factors k are included in C,C_n.
For (11.1), beta and all route/length derivatives were fixed before h,
and h max|beta|<=1/2. C may be chosen before n for the C0 centerline
bound; C_n can be very large. The labeled centerline satisfies
partial_lambda gamma=W_lambda(gamma). Reparametrizing it by arclength
does not change its geometric normal velocity. We use that material
label here and do not assert any h-uniform derivative for a longitudinal
fractional-arclength ambient extension.

At a point with unique nearest foot gamma to the current centerline,
put d=|x-gamma| and G=(d^2-r_p^2)/(2r_p). Differentiation at fixed x
gives partial_lambda d^2=-2(x-gamma) dot W_lambda(gamma); the foot's
additional tangent velocity has zero scalar product with x-gamma.
Consequently its material derivative under W_lambda is exactly

 (partial_lambda+W_lambda dot grad)G
 = (x-gamma) dot [W_lambda(x)-W_lambda(gamma)]/r_p
                         -(1+d^2/r_p^2)r_p'/2.       (11.2)

On the active tube band d=O(r_p)=O_n(h), (11.1)--(11.2) give an
O_n(h) defect. The fixed cavity/housing functions have ZERO material
derivative in their active endpoint neighborhoods: the field is radial
radius-preserving near the cavity and vanishes near the housing.

Correct W_lambda by a field Z_h,lambda as follows. On a tube-only
piece solve grad G dot Z=-(partial_lambda+W dot grad)G using its
nonvanishing gradient. At a junction solve simultaneously
grad G_wall dot Z=0 and grad G_tube dot Z=-defect_tube. Use the
two-gradient inverse H^t(HH^t)^(-1); its bound is furnished by the
normal-ended geometry. In one-active wall regions take zero. The
active coordinates and the same equations show that the ORIGINAL
smoothed minimum has zero material derivative under W+Z. Its first
partial derivatives are nonnegative and sum to one; higher smoothing
derivatives are not needed to bound this C0 velocity.

One must also extend through the cap disks inside each artificial wall,
where the actual rounded boundary is absent. The junction correction
is tangent to the corresponding fixed wall. In its annular collar it
is a smooth tangential field of size O_n(h); multiply a continuation
in normal surface coordinates by a cutoff which vanishes on a smaller
concentric disk. Since the annular radius is a fixed positive multiple
of h, its values remain O_n(h), although its spatial derivatives may
cost inverse powers of h. This extends it to the whole cap smoothly.
Extensions off the wall use the supplied collars. Partitions of unity
preserve the common linear equations on the overlap loci. Supports
avoid the fixed protected caps and six-control collar. Thus one obtains
a complete smooth ambient velocity with

 ||W_lambda+Z_h,lambda||_C0<=C ebar+C_n h.             (11.3)

Its flow Phi_h,lambda transports the ALREADY DEFINED literal circular
and rounded materials; it preserves K0 as a set and fixes the control
and protected collars. It is not used to replace circles by ellipses.
The construction justifies a C0 estimate only. The cutoff derivatives,
rounding factors h^(2-2j), separation losses and all mixed derivatives
remain in the finite native428 costs. It makes no claim that they are
h-uniform and is independent of the rejected R8 low-jet argument.

For the tuned material use

 Xi_lambda=T_u_h(lambda) o Phi_h,lambda o T_u_h(0)^(-1).

The two control-map displacements are at most C_n h^3 by their
amplitudes; no estimate on u_h' is used for this C0 conclusion.
Every diffeomorphism has ||Xi^(-1)-I||_C0=||Xi-I||_C0. Hence

 sup_[0,Lambda](||Xi_lambda-I||_C0
                       +||Xi_lambda^(-1)-I||_C0)
 <=2Lambda(C ebar+C_n h)+C_n h^3.                    (11.4)

First require 2Lambda C ebar<1/(4k) by initial n selection, then
2Lambda C_n h+C_n h^3<1/(4k) by initial h selection. This places
the complete maps in the <1/k envelope, with slack, and they remain
identity on both q patches. All supports lie strictly inside 44/k.

For j>=1 retain the complete finite v_j(h), the partition flow
recurrences, pulled-moment derivatives, saddle inverse recurrence,
all six-root implicit derivatives, and composition/reverse-flow costs
in P7 and native428 P7. In particular |u_h|=O(h^3) does NOT imply a
small integrated root speed. Let B_j>=1 bound the resulting sums of
forward/inverse derivatives, displacements and required coordinate
equivalences. These are explicit finite expressions from the supplied
data and h. Do not replace them by (11.4) or by C_j ebar.

Choose r_ref smaller than the native uniform reach c_geo,n h^2/k,
for example half that lower bound. Mark compact core arcs in all
reference fluid channels, extended slightly into their endpoint fluid.
Their compactness and positive channel radii give a positive reference
clearance c_0. Their Xi images have clearance at least c_0/B_1 since
both Xi and its inverse are B_1-Lipschitz. Choose
c_ref=(1/2)min(c_0/B_1,ell_min h/(2k)). This mark continues to have a
physical meaning after independent ordinary maps, even when a channel
is no longer literally circular. The literal path also retains its
native actual circular radius bound. These choices depend on geometry,
not on success of the residual tests.

The complete physical weak inverse has the native bound M_full in T4.
For P_Xi u=u o Xi, change of variables with both first derivatives
bounded by B_1 gives ||P_Xi||,||P_Xi^(-1)||<=B_1^3 on complete H1
spaces (the L2 and gradient squares cost at most B_1^3 and B_1^5).
If A_phys is the complete weak operator, the fixed-reference form is
(P_Xi^(-1))^* A_phys P_Xi^(-1), whose inverse is
P_Xi A_phys^(-1) P_Xi^*. Thus the PULLED inverse bound is

 K_source<=B_1^6 M_full=K_ref/2.                     (11.5)

Both field and load-space factors are present. This is not a Neumann
estimate about a single tiny initial map ball; native428 supplies the
full-path inverse independently. No complement-only inverse replaces it.

## P12. Complete fields, the relative target, and the five actual tests

Declare the inner C6 map/inverse cap G_6=4B_6, using B_6 enlarged to
include the sums of displacement norms and necessary reference charts.
No infinitely many high-order smallness bounds are imposed. Higher
smooth norms are finite and recorded at each fixed order, as in nativeac6.
For an arbitrary independent map Psi passing the cap, write
F=D Psi, J=det F and A=J F^(-1)F^(-T). The full pulled weak form is

 integral_Omega_ref(A grad u dot grad conj(v)-k^2 J u conj(v))
                  -<Lambda_45 Tr u,Tr v>.            (12.1)

The original plane load on the full outer sphere is unchanged. The
coefficient ellipticity bound and W^(3,infinity) norms are finite
expressions in G_6 and the fixed reference atlas; for example a lower
ellipticity bound (1+G_6)^(-5) is sufficient. Its FULL inverse is an
independent test, <2K_ref. Applying the local collar argument of native9c
to (12.1) gives, on nested complete fluid collars,

 ||U_D' o Psi||_H4 <= C_reg(G_6) 2K_ref ||load_p||.    (12.2)

Every physical wall, mouth and cavity is in this estimate. Define a
fixed H4 cap twice the right side, with one added if necessary. Since
the trace is zero on the reference wall, the exact scalar normal and
area formulas are

 q_D' o Psi=|F^(-T)nu_ref| partial_nu_ref(U_D' o Psi),
 dS_D' o Psi=J |F^(-T)nu_ref| dS_ref.                 (12.3)

The H4 normal trace is H^(5/2), which embeds in C1 on the compact
two-dimensional wall. The coefficient factors in (12.3) therefore
give a finite C1 cap, also doubled. This proves strict source-family
slack because its inverse is <=K_ref/2 and its maps have <=G_6/4
cost. Higher fixed derivatives follow by the finite elliptic and
inverse recurrences already printed. The same formulas retain the
physical area and normal at the useful endpoint, beyond the protected
patches where they were exactly spherical.

We next pay the relative target norm. The constants in this paragraph
precede n,h. Let C_3 bound the complete Y_plus error in (2.2) by C_3 s^3,
let V_* bound ||V(a)||_Y_plus on the fixed outer interval, and let C_S
bound the source-path derivative by C_S s^2 there. Such a C_S follows
directly from sum|vtilde|<=C s^2, uniformly bounded physical-area columns,
and the l1 quotient derivative bound in P4. It concerns the MODEL
derivative; no physical parameter derivative is invoked. Taking s<=1,
the pre-h source residual on [0,Lambda] is bounded by

 [||L||_Y_plus+C_3+(2ell/v)V_*+Lambda C_S]s^2.

The actual-vs-model error D_R in (6.5) and the initial regularization
are <=C s^2 under the already paid budget. Also
|a_H|<=C_amp s^2 with C_amp=4ell/v after weakening the constants.
Thus, for example, a fixed sufficiently enlarged

 C_Y=2[||L||_Y_plus+C_3+C_amp V_*+Lambda C_S+ell+1]    (12.4)

bounds the Y_plus residual by C_Y s^2 on BOTH executed segments.
Increasing a finite constant in (12.4) to cover the explicitly fixed
initial normalization estimates is allowed before n, not after observing
an output. The same proof works uniformly in the outer segment parameter.

For the X lower bound, on the inner segment P3 gives ||R_t||_X>=ebar/2,
and P6 gives ||R_h-R_t||_X<=D_R<=ebar/4096. Together with
ebar>=ell s^2/2 this is >ell s^2/8. On the outer segment the exact
linear part has norm at least (1-tau)||R_original||_X and its Taylor
error is <=||R_original||_X/64 under the initial response reserve.
The actual initialization ||R_original||_X>=15ell s^2/16 then gives
the same weaker ell s^2/8 lower bound. Set c_X=ell/8 and
L_rel=4 max(1,C_Y/c_X). These declarations do not involve h or a
successful endpoint. T3 and the class's strict relative-norm test follow.

Take the complete outer graph neighborhood and prices from nativeac6
S7--S9/proof 5.1--5.4 for the unchanged f (a sign reversal merely
reverses the height parameter). Increase the uniform inverse and
strong field/conormal caps by a factor two at declaration; the already
proved M,L_resp remain valid. The outer forward problem is independent
of the inner one. The pair inverse still includes the latter:
it is bounded by max(K_source,K_B), in the declared pair reference norms.

In addition to all P1--P8 source requirements, choose n initially so

 C_Y s^2<e_*/8,
 C_amp s^2 F_6^+<r_B/64,
 C_amp s^2 F_0^+<min(Delta/64,1/(8k)),
 C_amp s^2<min(a_*/8,a_cap/4),                        (12.5)

and so (10.2) and (11.4)'s pre-h conditions hold. The continuum constants
are all fixed and positive before n, so one finite even n suffices.
Here a_cap is chosen in P14 from continuum data before n. The last h
selection also pays the already printed initial physical error budget;
there is no after-endpoint accuracy request.

We now check the five tests in order, on the actual full concatenation.

Test 1: The outer height is u a_H f on the first segment and a_H f on
the second. Equation (12.5) gives its C6 size <r_B/64. The complete
outer inverse, H4 and physical C1 conormal bounds are those of the fixed
neighborhood, with strict caps. The current normal is
D Psi_b^(-T)nu_B/|D Psi_b^(-T)nu_B| and the profile is the prescribed
f_b=f nu_B dot nu_Bb; its dot product stays positive. Since f is a
nonzero real analytic polynomial, its zero set has no open patch.
All these quantities concern the new ACTUAL outer field.

Test 2: During the outer segment D is literally D_ref. During the inner
segment (11.4) gives the permitted independent map. Native428 gives
the full reach and literal radii; the core-clearance definition and
(11.5) give the marked-channel and pulled-inverse tests. The caps
come from (12.2)--(12.3), and (10.4) gives the actual reference q tests.
Thus no old polar chart, old tuning state or complementary-only inverse
has been substituted. All six endpoint root values are u_h(Lambda).

Test 3: The full CB topology and embedding are native428 conclusions
after P5's complete data checks. Every D_h(lambda) lies inside C_b.
The actual outer wall has moved by at most Delta/64; hence its gap
from the inner material is >=63Delta/64>3Delta/4. Both bodies and
all maps lie inside 44/k with the specified support margins. Strict
nesting makes them distinct. No continuation in the cavity is used.

Test 4: Positivity and the upper bound follow from T3 and (12.5).
The complete outer neighborhood gives v_-<||V||_X<v_+. The initial
angle is >=7eta/8. Applying the exact inner-product identity of
nativeac6 (7.6) at parameter u tau for 0<=u<=1, with the response
reserves paid by (12.5), gives angle >=(10/17)(7eta/8)>eta/3
throughout the outer segment. At the pre-h post-outer model state
theta_bar>=35eta/68, and P3 gives nondecreasing model angle on
[0,Lambda]. The actual normalized angle error is <=eta^2/4096 by
P6's min(delta Lambda,eta^2) budget. Since 0<eta<=1, the entire
inner segment has theta_h>eta/3>mu_angle. This is the actual
V(a_H), including new q_B and normal, not V(0). Equation (12.4)
and the positive X lower bound prove the relative test.

Test 5: The explicit slack is

 ||b_out||_C6+2e F_6^+/v_- < r_B/64+r_B/32<r_B/2,
 gap-2e F_0^+/v_- >63Delta/64-Delta/32>Delta/2.

The two response reserves are <1/64 (in fact smaller with e_*/8),
strictly below 1/16. These are the same constants at every state.

This proves actual occupancy, not only a conditional assembly. The
input predicate contains arbitrary independent smooth maps satisfying
the tests. Its constants were declared from the initial physical data,
the full a priori family costs and the actual initial reference q,
before the motions; it never asks whether a future update succeeds.

## P13. What next use means; exact continuation and finite costs

At the useful endpoint, define the current R,V and e exactly as in
test 4. The tests are the ordinary nativeac6 hypotheses with the
additional paid Y_plus/X condition, and the initial-geometry caps
are interpreted exactly as in P11--P12. In particular the formula
a=tau(R,V)_R/||V||_X^2 is a positive permissible ordinary height.
For any member passing these five tests the complete outer estimate
gives, along 0<=u<=1,

 R(u)=R-u a V+N_u, ||N_u||_Y_plus<=M u^2 a^2,
 ||R(u)||_X^2<=e^2-u tau theta^2 e^2,
 ||R(1)||_X>=(3/4-1/64)e>0.                          (13.1)

To check the second formula, the exact linear square is
e^2-u tau(2-u tau)theta^2 e^2; the two remainder terms cost at most
u^2 tau theta^2 e^2/8+u^4 tau^2 theta^4 e^2/256. The bracket left
after extracting u tau theta^2 is >1. This is the same proven
complete-wall rule, with the actual current normal; no phase-control
representation or zero-mean restriction enters it. It confirms next-use
availability. We do not append a new executed segment or a further
same-class-return assertion to the R39 path in this result.

Every ordinary outer cost for each fixed j is C_j|a|, by the complete
map/inverse and elliptic recurrences of nativeac6. The inner operator,
all six endpoint roots and all inner q charts are unchanged if this
rule alone is subsequently used: B is not a wall in D's own exterior
problem. This explains which eligibility inputs would be inherited;
the new residual angle and relative norm would still have to be tested
for a further return, rather than inferred from positivity alone.

The executed outer state is exactly B(a_H), |a_H|<a_cap/4<a_*/4.
Its current common field is native60541's W_(sigma a_H), on all
G_C237/(50k), with the exact original Fourier f0 and sign sigma fixed
before n. The physical 1/(1600k) housing neighborhood lies in its paid
band by P1. All source evaluations and kernel quadrature remain there.
The actual q_B and physical normal profile at a_H are given by the
complete original-plane solution; no copy of q_B0 or frozen amplitude
is used. The cavity proof P9--P10 instead uses the actual U_D PDE; it
does not extend W into the cavity or all drilled fluid. A generic
independent smooth outer map in C_next is not granted this special
continuation; the ordinary exterior controller does not need it.

The R39 endpoint estimates S9 and S10 survive unchanged, because every
new h inequality only strengthens the same initial C0 budget. In
particular e_h(Lambda)<= (1-Lambda/8)e_h(0), its actual angle increases
by at least delta^2/8192, and the entire executed concatenation has
maximum residual <=the original pre-motion residual. No uncharged
preprocessing, data change, row reselection or endpoint retuning occurs.

All full costs are retained. On the source segment use P7's v_j(h),
flow/inverse partition recurrence, actual area/normal factors,
moving moment densities, full saddle inverse derivative recurrence,
six-root implicit recurrence, normalized column factor t_h^(-1),
full inverse factor t_h^(-2), and finite regraph partition at the
actual positive c_geo,n h^2/k reach. Add the original outer segment
C_j|a_H| costs and the corresponding full field/conormal costs.
The C0 improvement (11.4) removes none of the higher-order losses.
The current q-chart inverse prices are those of P10, with their
possibly tiny r_+ and their actual Jacobians. This is one complete
finite record for each fixed j, not a uniform or summable bound.

For clarity that the class permits actual ordinary inner freedom,
at any of these strictly qualified states take an arbitrary fixed
smooth ambient vector field supported inside 44/k. Its flow has
small C6 displacement for a small real time. The coefficient difference
in (12.1) is O(time), and the FULL inverse Neumann condition uses
2K_ref times that difference (including map factors). The same local
H4 difference estimate and normal formula give actual C1 q continuity.
Reach, channel cores, gap, reference chart tests, residual positivity,
angle, relative norm and the finite C6 caps have strict margins, so
some positive time interval preserves them all. Its size depends on
the full inverse and the chosen vector field. Higher smooth norms
remain finite without imposing infinitely many caps. This establishes
local full-wall permission, not a paid macroscopic migration corridor,
nor a replacement for the independently requested B_j^external e tests.

## P14. A genuine fixed-endpoint floor, distinguished from error envelopes

The nonzero g(y*) from P1 and the fixed common-family derivative bound
allow one positive a_cap<a_*/2 such that
|W_(sigma a)(y*)|>=|g(y*)|/2 for all |a|<=a_cap. Also shrink a_cap
using the fixed outer graph radius and a_cap F_0<Delta/8. This
selection precedes n and every physical error. The trace g_a on the
whole housing is smooth and not identically zero throughout this
closed interval. The total field identity on G_C_b is

 W_(sigma a)-U_C_b=P_b g_a.                           (14.1)

It follows from the full outgoing uniqueness, with the incident planes
canceling, on the paid common housing exterior. Let S_n be the real
span of all P_y_p and iP_y_p in the master observation space X.
It is finite dimensional and closed. If T(a)=Obs P_b g_a belonged
to S_n, then Obs(P_b g_a-sum_p z_p P_y_p)=0 for some complex z_p.
Vanishing on the complete open observation annulus and continuation
in the connected housing exterior give equality of these outgoing
fields on all G_C_b. On every open wall patch avoiding the finite
list of source points, each P_y_p is smooth up to the wall and has
zero Dirichlet trace. This is the off-diagonal boundary property of
the complete Dirichlet Green Poisson column. Taking the ordinary
smooth boundary trace there gives

 g_a=0 on partial C_b minus {y_1,...,y_m}.            (14.2)

Continuity forces g_a=0 also at the finitely many source points,
contrary to the witness. No regularity or trace limit AT an atom
is needed for this argument. Thus d_n(a)=dist_X(T(a),S_n)>0 for
every a. This reconstructs the finite-span mechanism of accepted
affc proof section 9 for the changed housing and moving outer target.

The map a->T(a) is continuous in the complete Y_plus, hence X norm,
by the fixed outer family. Distance to a closed subspace is
1-Lipschitz. Compactness therefore gives the strict positive minimum
d_n^* in T5. For a concrete definition, take a maximal real-linearly
independent sublist Z of the 2m real columns
(Obs P_y1,Obs iP_y1,...). Its real Gram matrix G_at has entries
(Z_i,Z_j)_R and is positive definite by that independence. This
avoids needing any quantitative atomic independence estimate.
With v_i(a)=(Z_i,T(a))_R,

 d_n(a)^2=||T(a)||_X^2-v(a)^T G_at^(-1)v(a).          (14.3)

No favorable bound for G_at^(-1) is asserted or used to price a
controller. Formula (14.3) is a finite definition of the distance.
Its positive compact minimum may be extremely small and depends on n.

After n and all literal route data have been fixed, intersect the
initial h selection with E_n(h)<=d_n^*/4. This is feasible because
native428 proves E_n(h)->0 uniformly on the specified J, and d_n^*
is already a fixed positive number. At that SAME h write

 U_Dh(lambda)=U_C_b+H_lambda c_lambda+error_lambda,
 ||Obs error_lambda||_Y_plus<=E_n(h).

The whole model column combination belongs to S_n, including the
positive third rows, every tag and the linked passive coefficient.
The actual third coefficient and background are in error_lambda;
neither is discarded. Orthogonal distance and the triangle inequality
now give, for all |a|<=a_cap and 0<=lambda<=Lambda,

 ||Obs(U_B(a)-U_Dh(lambda))||_X
       >=d_n(a)-E_n(h)>=3d_n^*/4.                    (14.4)

This is an actual restricted-family lower floor. It is not the assertion
that a large sufficient upper price is a physical obstruction. It is
consistent with S9: only finitely many reductions are furnished above
this positive floor. If a hypothetical sequence remained in this
rectangle and contracted by a fixed q in (0,1) on each step, then
e_j<=q^j e_0 would violate (14.4) once q^j e_0<3d_n^*/4.
No such sequence can be obtained by reusing this fixed literal family.
This argument is not applied after inner geometry leaves the supplied
source family or the outer height leaves the stated common interval.

## P15. Simultaneous order and the smallest remaining comparison

The entire parameter order is now explicit. First choose the original
physics, master norms, exact f0/sign, analytic good b, positive third
profile, ell,v,eta,delta,Lambda, the fixed control patch and its six
profiles, common outer constants, e_*, a_cap, c_X,C_Y,L_rel. Choose one
finite even n satisfying P1--P8 and (10.2), (11.4)'s pre-h part, (12.5).
Next choose the tags, all routes, cutoff data, protected polar collars,
their r_pm and every native428 I1--I6 margin. This fixes d_n^*>0 and
all normalized transfer functions and local constants C_n,j.

Finally choose ONE strictly positive h satisfying the complete
native428 geometry/cell/root/Gram tests, the original P6 C0 budget,
e_c<=1, (10.3), the h part of (11.4), and E_n(h)<=d_n^*/4. Every
condition is eventually true for all sufficiently small positive h
at this fixed n; their finite intersection is nonempty. Only j=1
enters the conormal smallness test. Declare the finite full geometry,
pulled inverse and H4/C1 caps and mark the ACTUAL initial q zeros
before any motion. All subsequent states use these same constants,
same n,h, same original load and same family of six roots.

This proves the finite eligibility claim of T1--T6 within this one
whole author argument. The inherited native inputs are the complete
moving-family complement/lift/field estimates and finite costs, the
local elliptic mechanism and outer forward neighborhood. The new
comparisons are the spatial cavity jets for the changed R39 family,
their actual-reference stability (including rho drift), small C0
ambient displacement, actual Y_plus/X ratio, complete five-test
occupancy with new outer state, and the restricted physical floor.

Two tempting continuations do not follow. First, an independent
geometry cap proportional to e_current requires the ACTUAL inequality
Cost_j(n,h,Lambda)<=B_j^external e_current, with map/inverse, normal,
area, root and regraph costs included. The present B_j are initial
finite data-dependent bounds, not those prescribed independent constants.
The proof gives no comparison between them as e_current decreases.
An alternative sufficient single-reference inverse estimate would need
M_full times the full coefficient change small; replacing M_full by
the complement or sealed-housing inverse loses the t_h^(-2) factor.
Neither sufficient certificate is established here; failure of its
coarse upper bound is not a necessary lower obstruction.

Second, the C0 source/physical intercept used in the angle transfer
is C_P s^8+E_n(h), with fixed quadrature and signed-source approximation
terms C_6 s^6 and C_3 s^3 elsewhere. At frozen n,h these are fixed
certification quantities. They are not O(e_current) for arbitrarily
small e_current merely because they were small compared with the
initial s^2 residual. They are upper error envelopes, not automatically
positive physical error lower bounds. The distinct positive lower bound
we actually proved is (14.4) on its restricted rectangle. Rechoosing n
or h would change the frozen geometry/ledger and is not a renewal step.

The abstract scalar error epsilon sin(lambda/epsilon^2) is a direct
countercheck to inferring parameter-C1 from C0 convergence: its C0
norm tends to zero while its derivative is unbounded. It does not
counterexample T1, whose derivatives are SPATIAL and whose homogeneous
fixed-patch PDE supplied (10.1). Similarly the Hilbert projection proof
of (14.4) tests the actual restricted renewal claim, rather than
mistaking a large upper cost for a no-go theorem. These are the precise
limits found by the counterexample skill in this proof.

The smallest remaining gap for an independently budgeted invariant
class is therefore the renewed actual correction/angle and complete
normalized cost comparisons at frozen geometry, with an escape from
the fixed finite source span if exactness is sought. Current cavity
q jets and finite ordinary eligibility need not be left as that gap.
No whole-class invariance, affordable arbitrary later motion, infinite
summability, exact CB pair or new native fact is claimed.

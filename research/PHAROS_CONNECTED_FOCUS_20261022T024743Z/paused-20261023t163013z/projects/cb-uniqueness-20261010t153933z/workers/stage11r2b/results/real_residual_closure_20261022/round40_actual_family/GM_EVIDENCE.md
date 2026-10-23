# Complete R40 actual-family candidate

AUTHOR_RESEARCH / UNVERIFIED. Accepted finite-path input: affc6ad13adab66d. New family and weighted response extension are not facts. No gate this round.

<!-- BEGIN S.md -->

# R40 — An independent physical family around the finite channel corridor

execution_backend: PHAROS. Worker stage11r2b, 2026-10-23.
AUTHOR_RESEARCH / UNVERIFIED. No fact submission is authorized this round.
This is a proposed geometric/operator family theorem, not H or a theorem
about affordability of the next actual residual.

## 1. Fixed physics and the independently specified parameter set

Fix k>0, d in S² and only p(x)=exp(ik d·x), with coefficient one.
A legal CB material has bounded connected material, compact connected
embedded one-sided smooth complete boundary, and connected own exterior.
All fields below solve the actual complete outgoing sound-soft problem.
The normal points from material into fluid; q=partial_nu U. FF4 is defined
by s(r omega)=exp(ikr)F(omega)/(4 pi r)+O(r^-2).
Use throughout

 X=H²({50/k<|x|<52/k};C) direct-sum H²(S²;C),
 Yplus=H²({46/k<|x|<54/k};C) direct-sum H²(S²;C),

with the displayed squared-sum norms and the entire complex FF4. All
ambient maps are the identity outside |x|<44/k. The full outgoing weak
sphere is at 45/k.

Accepted fact affc6ad13adab66d now supplies the complete finite R22/R23
path and its paid physical inputs. Take its toroidal housing C, enclosing torus B, fixed incident data,
complete housing Poisson operator P and kernel K_y=partial_nu P_y from
facts be009316fe50f7a8 and 0344a2af43a272ae. Freeze the finite R22 row
recipe: even grid n, spacing s=2pi/n, feedback distance e=s³/k,
feedback row (Re zeta,Im zeta,0) at y_*, the far row w, near rows +,-,
all other rows r_p, all endpoints, directions, routes, cavity modes
and six real tuning profiles. P1 below reconstructs the source estimates
used from this recipe and cites that accepted path fact; neither the
frozen R22 author record nor R39 is a premise.
The symbol s in this paragraph is grid spacing; Gevrey order below is
denoted gamma>1 to avoid confusing the two.

For positive strengths sigma_p let H(sigma)=sum_p P_y_p sigma_p r_p^T,
G=H^infinity*H^infinity, b=4pi H^infinity(-d), c0=(1,i,0)^T, and
rho(H)=-Im(c0*b)/(k||H^infinity c0||²). All three columns and Gram
cross terms occur. Define A_int(H) by the real symmetric interpolation
formula in P1, so (A_int-ikG)rho c0=b.

Our input rectangle has the following independent REAL coordinates:

 tau in [-1/16,17/16];
 v_p in [-eta_v,eta_v] for p other than w,+,-;
 xi=(xi_1,xi_2) in [-eta_xi,eta_xi]²;
 E=sum_(a=1)^6 e_a E_a, |e_a|<=eta_A,

where E_a are a fixed basis of real symmetric 3-by-3 matrices.
Set sigma_w=1+tau and sigma_p=1+v_p on the other free rows.
The two positive strengths sigma_±=1+x_± are the UNIQUE solution of

 q_C(y_*)/rho(H)+sum_(p != feedback) sigma_p(r_p1+i r_p2)K_y_p(y_*)
                  +sigma_feedback zeta/(2pi e³)=xi_1+i xi_2.       (1)

Finally A=A_int(H)+E. Positive eta_v,eta_xi,eta_A are fixed by the
explicit finite source bounds P1, BEFORE h or any residual-success
test. This is a full-dimensional smooth coordinate rectangle in the
physical strengths and all six symmetric-A entries. Its image is
generally CURVED in raw (sigma,A) coordinates. We do not claim the
entire large Cartesian enclosure K_sigma times K_A has exposed zeros.
The calibration condition (1) has a freely varying two-real defect;
it is not imposed as an equation cutting the physical dimension down.
No residual, successful path, physical output or future control is used
to define this input rectangle, denoted K.

For each kappa in K and small h>0 define

 beta_p=mu^-1 log(sigma_p |r_p|/[c_cell ell_p³]),
 r_p(h)=ell_p h(1+h beta_p), t_h=h³exp(-mu/h),
 D_(h,kappa)=T_(u_h(kappa)){F_(h,beta)>0}/k,
 F_(h,beta)=smooth_min_(h²/100)(G_in,G_C,G_1,...,G_m),
 G_p=(dist(z,route_p)²-r_p(h)²)/(2r_p(h)),
 Re Z(h,beta,u_h(kappa))=t_h² A(kappa).                    (2)

Here c_cell=gamma_cell sqrt(3/(4pi)) is the positive complete cell
constant of be009, mu² is the unit-disk ground eigenvalue, and all
extensions and rounding in F are the actual accepted construction.
There are m channels, one three-mode cavity and the original six knobs.

## 2. The full-wall class, defined before its outputs

P2-P4 give h_0>0, eta_0>0, uniform source charts and positive margins.
Fix one h_* in (0,h_0) by the selection ledger BEFORE any update;
write t=t_(h_*). Around EACH base D_(h_*,kappa), use complete normal
graphs g_D, and use g_B around the fixed B. A fixed exposed cutoff chi
equals one on a collar containing all phase patches, their source
collars and a positive reserve. Its support misses every mouth,
rounding, route, cavity and tuning support.

Let V_L be the fixed local normal extension of chi g_D, and let
V_R be the SUM of the complete normal extensions of (1-chi)g_D and
g_B. These extensions map the base walls to the prescribed graphs
and have disjoint inner/outer wall collars. P3 gives their actual
finite derivative costs. V_R vanishes on the larger protected source
collar. Set

 a=||V_L||_C6, b_R=t^-2 ||V_R||_C6,
 a+b_R < eta_0.                                         (3)

On a fixed analytic exposed surface neighborhood U_l with positive
real margin l, require chi g_D to be Gevrey-gamma with reported
positive radius rho and finite norm M:

 |f|_(gamma,rho;U_l)=sum_alpha rho^|alpha|/(|alpha|!)^gamma
                                      ||partial^alpha f||_infinity <= M. (4)

For every higher finite jet requested, its actual finite bound is
recorded; it is not inferred from (3). The class is the union over
positive l,rho and finite M and higher finite caps. Uniform response
constants are asserted on bounded input slices of this union.
No Gevrey property is required of remote walls or the outer wall.
Here U_l is an l-neighborhood of a fixed compact source core. On a
bounded slice the auxiliary collars are chosen inside U_l from its
positive margin; later smaller l uses newly selected smaller collars.
Any finite jets outside U_l needed by an auxiliary housing construction
are separately recorded smooth input caps.
Every location on both complete walls can move: ordinary inner motion
on U_l must have its own reported Gevrey norm. That is an input cost,
not a consequence of finite Cj smallness.

The entire class is specified by (1)-(4) and explicit input bounds.
It is not the set of successful R22 outputs. The t² radius in (3)
is a positive, potentially extremely small full-wall allowance at the
ONE chosen h_*. It pays a real remote cost; it is not a uniform raw
wall-motion allowance as h tends to zero.

If an admissible R22 h_* is already frozen, P2 also gives a fixed-h
version: keep that h_* and shrink the three transverse coordinate
widths by the explicit full parameter-derivative price Q_par(h_*).
The interval [0,1] and the three actual R22 states are unchanged;
only its outside padding becomes the explicit delta_tau(h_*)>0.
This version's
rectangle widths can depend on h_*; they are still fixed before any
update and do not depend on successful outputs. The h-independent
rectangle version uses the joint initial h selection described above.

## 3. Proposed family theorem

The choices in P and the ledger have these simultaneous properties.

(a) Actual membership. Equation (2) has a unique smooth six-root branch
on K with |u_h|<=C_A h³ and inverse real root Jacobian at most
2||L_root^-1||. All base materials are legal, have channel radii
>=c h/k, reach >=c h²/k, gap to B >=delta, and explicitly bounded
complete embedding/inverse jets. The class (3) preserves these with
fixed reduced positive constants. Both complete weak inverse norms
are bounded: for D by C(1+t^-2), and for B by 2K_B.

The R22 initial and two actual endpoint bodies are EXACTLY the states
kappa_j=(tau_j,v=0,xi=0,E=0), g_D=g_B=0, for
tau_j=0,3/4,15/16, at this SAME h_*. Each has parameter margin at least
1/16 in tau in the joint-selection version, or delta_tau(h_*) in
the fixed-h version, all the other positive rectangle margins, and the full
eta_0 graph reserve. This identifies their actual roots, rather than
replacing their endpoints by source fields. Their entire intervening
calibrated source path also belongs. No small global graph from the
first body to the later body is required.

(b) Actual conormal, area and support. The complete original q_D has
a transverse zero and an inverse map x_D:W_plus -> boundary D on a
common disk W_plus about zero. A smaller common disk W and fixed
annuli A_1 compactly inside A_0 compactly inside W have positive
nonzero-q, physical support and inverse-Jacobian margins. In the
reference local coordinates, sigma_min(DQ_D)>=sigma_q>0 and
||DQ_D||<=L_q. The embeddings, actual q, inverse q charts, metrics,
physical area density mu_D(w) and its reciprocal have same-order
Gevrey bounds at positive widths, uniformly in kappa,h and on a
bounded local slice. In particular

 m_X²/L_q² <= mu_D <= M_X²/sigma_q².                      (5)

Choose one actual base density mu_ref, after the single h_* selection.
For a real independent profile rhat supported in A_1 with
|rhat|_(gamma,rho_r)<=M_r and integral mu_ref rhat=0, define

 r_D(x_D(w))=mu_ref(w)rhat(w)/mu_D(w).                     (6)

It has exactly zero physical-area mean. All profiles and source kernel
bounds use this same physical convention and the same X,Yplus norms.
The actual q_B is independently solved on the actual B graph, with
the complete inverse and all requested finite smooth bounds paid.

(c) Uniform local physical response, paid remote response. Let E_D b
be the complete outgoing Dirichlet solution with trace b on the entire
wall, and Lambda_D=partial_nu E_D. For any supported exposed trace b,
these COMPLETE operators obey

 ||E_D b||_H1(N_inner)+||E_D b||_Yplus <= C_E ||b||_H1/2(local),
 |Lambda_D b|_(gamma,r_Lambda) <= C_Lambda
                 (|b|_(gamma,r_b)+||b||_H1/2(local)).     (7)

Let C_f be the complete auxiliary housing with the same local graph,
extended by the specified cutoff on the rest of the housing. There
is an exact localized identity Lambda_D=Lambda_(C_f)+S_D;
S_D includes the full physical inverse and has product factorial
bounds in ALL source and output derivatives. The physical-area
Poisson/FF4 kernel has a Yplus-valued factorial source bound at a
positive width r_K. Constants are independent of small h on the
specified WEIGHTED family. Width r_K is not identified with rho_r.

The complete global inverse still costs C/t². An arbitrary global
weak source costs at most C/t into the local patch or Yplus. For
normal/ambient shape directions use the weighted size

 ||V||_w=||V_L||_C1+t^-2||V_R||_C1.                     (8)

On its independent ball the physical local and Yplus observations
are uniformly C3 in this norm. In raw remote coordinates this permits
first, second and third derivative costs C t^-2,C t^-4,C t^-6,
in addition to the explicit normal-extension/atlas costs.
P10 proves an actual tuning direction with Yplus and X first-response
lower bound c t^-2. Thus a uniform raw all-wall response claim would
be false. This is not a lower bound on any optimal target price.

(d) Same-order carrier construction. The actual finite phase procedure
of fact aa9b6ba2ea9d515f applies with uniform local constants. For a
sign sigma, finite covectors kappa_j, lambda>=1, and the COMPLETE
carrier h_N and compensator

 h_N=sum_j a_j cos(N kappa_j·Q_D), H_D=div_(boundary D)nu_D,
 g_N=H_D h_N²+2h_N Re[Lambda_D(q_D h_N)/q_D],
 u_ph=sqrt(epsilon N)h_N+(epsilon N/2)g_N,               (9)

the normalized physical error
||(U_(D[u_ph])-U_D)/epsilon-sigma(i/4)E_D[r_D/conjugate(q_D)]||_Yplus
is bounded by the sum of ALL three terms

 C_1 sqrt(lambda)epsilon^-1/2 N^1/2 exp(-c N^(1/gamma))
       +C_2 lambda/N+C_3 lambda^(3/2)epsilon^1/2 N^(13/2). (10)

Every phase, mixed carrier, radiative and exact finite DtN remainder
is retained. Fix 0<alpha<1/2, Delta=1/2-alpha,
A_log=max(1,2/c), Kappa=max_j ||kappa_j||_1. Choose the carrier
measuring width, AFTER c, by

 0<r_h<=min(r_cap,Kappa^-1[Delta/(4 gamma 2^(1/gamma)A_log)]^gamma).

Then N=ceil((A_log log(1/epsilon))^gamma), at a sufficiently small
epsilon threshold, yields

 |u_ph|_(gamma,r_ph)<=C_G(r_h)lambda epsilon^alpha, r_ph>0. (11)

The positive width and the potentially large constant are explicitly
constructed in P8; both survive in the ledger. This is a SAME-order
bound, not the substitution of equal orders into an order-loss estimate.
At each fixed finite j one also has
P_j=C_j[sqrt(lambda epsilon)N^(j+1/2)+lambda epsilon N^(j+4)]
as an upper bound for ||u_ph||_Cj; these include j=1 used below.

(e) Actual first geometric/operator reentry. For ordinary real complete
wall controls a_D,a_B, with their local inner Gevrey cost A_G at width
r_a and complete finite costs reported, update the current walls by
u_D=a_D+u_ph and u_B=a_B. The exact reference regraph P9 supplies
positive-coefficient budgets R_L,6 and R_R,6, with

 a^+ + b_R^+ <= a+b_R+R_L,6+t^-2 R_R,6.                 (12)

Here R_R,6 charges only ordinary motion once the phase support/chart
reserve is imposed; a supported phase update contributes zero to the
remote graph. Sufficient membership is strict RHS<eta_0, together
with the stated tubular-projection and ambient-inverse inequalities.
The budgets are derived from the exact regraph, not hypotheses about
an unknown output. Higher Cj costs follow its finite jet recursion.

With U=A_G+P_G<=1, where P_G is the complete preabsorption bound P8,
the new local state obeys

 l^+=l/4, rho^+=min(rho,r_ref,r_a,r_ph,1)/2>0,
 M^+=max(1,M+C_ref U)<infinity.                          (13)

The new original-plane problems, actual q_D+,q_B+, inverse q map,
physical area and support x_D+(A_1) are recomputed. Formula (6) with
mu_D+ gives the exact new mean. The reference kappa and h_* do not
change. The six-root label remains the base label; arbitrary ordinary
motion is NOT falsely asserted to preserve Re Z=t²A. Its actual
normalized Schur matrix is the one controlled by P5.

For physical ordinary and phase observations the mixed error is
C_mix(A_w²+A_w P_1), where A_w is the paid size (8) of the actual
complete ordinary extensions. If epsilon=theta B(e), retain 0<theta<=1
and all three unnormalized errors epsilon times (10). No feasible
B(e), next-target representation, or fixed-fraction decrease is
deduced from geometric membership. N51 owns that separate question.

There is no endless fixed-housing class, no uniform positive limiting
width, no summable infinite geometry claim, no H instance and no
distinct equal-FF4 pair in this proposed theorem.

<!-- END S.md -->

<!-- BEGIN P.md -->

# R40 — Whole internal argument and complete cost ledger

AUTHOR_RESEARCH / UNVERIFIED. This proof is submitted as one author
object. Its internal calculations are not separate accepted facts.
The only correctness inputs are the fact ids cited below. The newly
accepted affc6ad13adab66d supplies the full finite R22/R23 path; it was
retrieved during the final source audit after drafting the extension.
The source/path calculations recorded below specify the constructive
inputs already contained in that fact, and are not claimed as new
results. R21, frozen author R22, R39 and their independent advice are method/source awareness; every
extension used here is proved internally. No fact_submit is performed.

## P1. A physical input rectangle that is independent of successful outputs

We specify the accepted affc6ad13adab66d finite row recipe and its
source bounds, then extend it to the independent rectangle, before constructing
any body at positive h. All constants in this section may depend on
k, the two fixed tori and, once selected, the finite grid n.

Facts be009316fe50f7a8 and 0344a2af43a272ae supply the complete torus
Poisson kernel and its off-diagonal conormal K_y. In surface distance r,

 Re K_y(x)=1/(2pi r³)+O(r^-2),
 |D_x^a D_y^b K_y(x)|<=C_ab r^(-3-a-b),
 Im K_y(x)=k integral_S² conjugate(P_x^infinity)P_y^infinity.       (P1.1)

The differentiated real remainder has its corresponding orders; the
last kernel is jointly smooth. The facts also give the actual analytic
axisymmetric g on the housing, real independence of Re g,Im g, and
the optical compatibility of H0=(P Re g,P Im g,P cos(phi)).

Write Y(theta,phi) for the standard torus chart and
J(theta)=b_C(R0+b_C cos(theta)), R0=32/k. Since
Im(conjugate(g)g') cannot vanish identically without making g have one
constant phase on a nonzero analytic interval, choose theta_* with
Im(conjugate(g_*)g'_*)!=0. The isolated zeros of the nonzero analytic
function g also permit g(theta_*+pi)!=0. Choose an even grid n and
the shifted half-grid at (theta_*+(i+1/2)s,(j+1/2)s), s=2pi/n.
The raw rows are s²J(theta_i)(Re g_i,Im g_i,cos(phi_j)). A real total
row perturbation <=s^8 makes all directions distinct and their first
and third coordinates nonzero: successively try a(t,t²,t³), with a
small enough and more than 3m+4 distinct positive t values. Each
previous parallelism excludes at most three values, and the two
coordinate zeros exclude at most four. Thus an admissible choice
exists by a finite explicit exclusion, with no change of channel count.

For clarity all source/observer estimates use the MASTER norm.
The exact representation
P_y(x)=partial_nu_y Phi_k(x-y)-Lambda_C[Phi_k(x-.)](y)
and its full FF4 version with exp(-ik omega·y) give bounded source
derivatives into Yplus, including two x and two angular derivatives.
The surfaces are separated from the observer; complete fixed-domain
DtN bounds from fact 9c6765dbbdd8695f pay the second term. A C4
periodic Banach-valued integrand has Fourier coefficients bounded by
C(1+|l|²)^-2, by two integrations with 1-Delta. Summing the surviving
grid frequencies l=nq proves the full column quadrature error O(s^4).
The perturbation adds O(s^8). Removing the far row p0 costs O(s²).
These statements concern all three columns and the point evaluation
of their smooth far fields; no L² point-evaluation inequality is used.

The finite columns therefore stay in a predeclared neighborhood of H0
where G>=g_0 I, 3/4<rho<5/4, and the first three derivatives of rho
are bounded by explicit quotient rules. These rules use E0/2 as a
denominator floor for ||H^infinity c0||². The small feedback row is
constructed once by

 zeta=-2pi e³[q_C(y_*)/rho(H^-+P_y_*(Re zeta,Im zeta,0))
                         +sum_(p != p0)alpha_p K_y_p(y_*)], e=s³/k,
 alpha_p=r_p1+i r_p2.                                  (P1.2)

Its derivative has norm <=C e³. A disk of radius C e³/s is invariant
with contraction <=1/4, and |zeta| is comparable to e³/s. The lower
bound follows by subtracting the at-zero value and using contraction.
This is precisely the initial single replacement; zeta is thereafter
fixed as row direction and magnitude data.

Here are the source estimates that ensure the later source chart is
an actual open condition, rather than a hypothesized output. Put
A_*=R0+b_C cos(theta_*), R(u)²=b_C²u_1²+A_*²u_2² and
Lambda=(Z+1/2)². On a source-free cell about y_* the positive convergent
sums

 a_lat=J_*/(2pi) sum_(l in Lambda)R(l)^-3,
 b_lat=3J_*b_C²/(2pi) sum_(l in Lambda)l_1²R(l)^-5

obey 0<b_lat/a_lat<3. Dyadic shells have at most C(r/s)² points,
so s² sum |u|^-p has bounds C,C log(2/s),C s^(2-p) as p<2,p=2,p>2.
Evenness cancels the odd leading terms. For the sum with p0 removed,
the real leading amplitude is a_lat/s+O(log(2/s)), its derivative is
O(s^-1), and after subtracting g_* times that real amplitude the value
is O(1), the theta derivative is b_lat g'_*/s+O(log(2/s)), and the
phi derivative is O(log(2/s)). Each remainder follows from (P1.1)
and the just stated shell bounds: the differentiated worst remainder
is s² sum |u|^-2. The imaginary kernel is smooth. Consequently for
the complete background beta=q_C+rho sum alpha_p K_y_p,

 |beta(y_*)| comparable to s^-1,
 Im(d beta/beta)(y_*)=(b_lat/a_lat) Im(g'_*/g_*)dtheta
                                      +O(s log(2/s)),
 ||beta||_Cj<=C_j s^(-1-j), j<=3.                       (P1.3)

The total s^8 row perturbation contributes at most Cs^(5-j) here.

Let p+=(0,0), p-=(-1,0), and let w be the surviving far neighbor of
p0. Define the real 2-by-2 matrix B_s with complex columns
alpha_±K_y_±(y_*). Dividing these columns by g_* gives

 Re(B_±/g_*)=c_half/s+O(1),
 Im(B_±/g_*)=±c_half Im(g'_*/g_*)/2+O(s), c_half>0.

The O(r^-2) kernel remainder is real and changes only the leading real
row; multiplied by the O(s) imaginary part of g/g_* it gives the
displayed O(s) error. Thus |det B_s|>=c/s and ||B_s||<=C/s,
which gives ||B_s^-1||<=C. These two real physical strength controls
are available with a positive margin.

For free coordinates (tau,v,xi) of S, the map determining x is

 x=-B_s^-1{tau alpha_w K_w+sum_free_nonfeedback v_p alpha_p K_p
       +v_feedback zeta/(2pi e³)
       +q_C(y_*)[rho(H)^-1-rho(H_initial)^-1]-xi}.        (P1.4)

All K values in (P1.4) are at y_*. On |tau|<=17/16, |x|<=1/4,
and sufficiently small free v, the derivative in x has norm <=1/4:
each changed column has observation norm O(s²). The at-zero value
for v=xi=0 is O(s²), because w is separated from y_*. Choose a
finite C_x larger than four times this bound and then n large so
2C_x s²<1/8. Choose eta_v and eta_xi so that the additional at-zero
norm in (P1.4) is <=C_xs²/4. For example this follows from

 C_Binv[(sum_free_nonfeedback |alpha_p K_p|
         +|zeta|/(2pi e³)+C_rho sum_free||P_y_p r_p^T||)eta_v
                                      +sqrt(2)eta_xi]<=C_xs²/4. (P1.5)

All quantities in (P1.5) are known finite source data; C_rho includes
|q_C(y_*)| and the reciprocal derivative bound. The ball
|x|<=2C_xs² is strictly invariant. Contraction proves its unique root
and finite derivatives, with inverse Jacobian <=4/3 after factoring
the identity. In particular sigma_±>=7/8. At v=xi=0 this defines
the entire source calibration interval, not merely three selected
values. Its x(0)=0 and |x'(tau)|<=Cs² follow by differentiating
(P1.4); every higher finite derivative follows the same inverse rule.

For c=rho c0=x_c+i y_c, define
X_c=[x_c,y_c], Y_c=[Re b-kGy_c,Im b+kGx_c],
Q_c=X_c(X_c^T X_c)^-1/2, R_c=Y_c(X_c^T X_c)^-1/2, and

 A_int=R_c Q_c^T+Q_c R_c^T-Q_c(Q_c^T R_c)Q_c^T.           (P1.6)

The exact optical identity Im(c*b)+kc*Gc=0 gives X_c^TY_c symmetric.
Multiplication in (P1.6) gives A_int X_c=Y_c and hence the stated
three complex equations. The lower bound rho>=3/4 pays every
denominator and all finite derivative bounds. For an arbitrary real
symmetric offset E the exact source coefficient is

 c(sigma,A)=(A-ikG)^-1 b,
 |c-rho c0|<= (kg_0)^-1 ||E||rho sqrt(2).                (P1.7)

This inverse bound follows by imaginary energy for every real A;
no smallness of A is used to invert it.

We now obtain the source margin uniformly on the calibrated interval.
At v=xi=E=0, (1) fixes
beta_tau(y_*)=-rho_tau zeta/(2pi e³). Its phase gradient retains
(P1.3): far-row variation in its derivative is O(s²), near balancing
variation is O(1), and division by |beta_tau(y_*)| comparable to s^-1
makes the latter O(s). Rotate an oriented orthonormal surface frame
to this phase covector and use the surface chart X_e,tau at scale e.
On fixed disks about z_±=(0,±1), the complete field satisfies

 (Re(q_src/beta_tau(y_*)), e^-1 Im(q_src/beta_tau(y_*))) composed X_e,tau
           =(1-|z|^-3,a_tau z_1)+O_C1(s), c<=a_tau<=C.   (P1.8)

The largest divided imaginary Taylor error is e s^-2=O(s); the
singular real kernel curvature error is O(e), not divided by e,
since the singular coefficient divided by beta_tau is exactly real.
Its imaginary kernel remainder contributes O(e²). These observations
justify both components and their first derivatives in (P1.8).
The model Jacobians at z_± have nonzero determinant and a common
positive smallest singular value. Select doubled small disks with
inverse-weighted variation <1/16, then n large so the error and center
error are <1/16 of those margins. The fixed-center Newton contraction
gives unique opposite-index zeros, smoothly in tau.

At the positive zero, let L_tau be the actual source derivative in
the scaled chart, and lambda_tau its smallest singular value.
Undoing the output scaling gives c s²<=lambda_tau<=C s² and
||L_tau||<=C/s. Second scaled derivatives are <=C/s. In the analytic
chart Psi_tau(z)=X_e,tau(z_tau+lambda_tau L_tau^-1 z),
choose r_s=kappa_s s³ with a fixed small kappa_s>0. Then

 q_src,tau(Psi_tau(z))=lambda_tau(z_1+i z_2)+E_tau(z),
 E_tau(0)=0, ||DE_tau||<=lambda_tau/32 on |z|<=2r_s.      (P1.9)

The union of these disks has a fixed enlarged neighborhood T separated
from every endpoint. Their centers can move inside T. It is not
required that they stay inside the initial radius-r_s disk.

To extend (P1.9) to the full rectangle, let C_src be the following
finite bound, computed on the broad SOURCE coordinate box before its
final widths are fixed. In the fixed analytic charts on T, sum the
C² norms of all K_y_p times |r_p|, the column observation and far-field
norms, C_Binv, the 4/3 inverse bound for (P1.4), the quotient-rule
bounds for rho, and the coefficient inverse 1/(kg_0). Apply the
ordinary product/inverse rules to (P1.4),(P1.6),(P1.7) and
q_src=q_C+sum_p K_y_p sigma_p r_p^T c. Include the C² chart norms
of Psi_tau. The resulting finite expression bounds the derivative
of q_src composed Psi_tau in C¹ with respect to every v,xi,e_a.
This is a bound for explicit finite source formulas, not an unknown
physical solution or successful-output supremum. Shrink the three
positive widths so that

 C_src[(m-3)eta_v+2eta_xi+6eta_A]
                         <=lambda_min r_s/256,          (P1.10)

where lambda_min=min_tau lambda_tau>=c s² and r_s<=1. Positivity and
(P1.5) are preserved. Every member of K now has the same open source
zero/annulus margin. Its physical conormal has not yet been asserted.

The coordinate map to (sigma,A) has full rank: the two x derivatives
in xi form the inverse of the nonsingular feedback derivative, the
remaining strengths are independent coordinates, and the E derivatives
span all real symmetric matrices. Thus K has nonempty physical
interior. Its image is curved. Claiming the whole rectangular raw
enclosure has a zero would discard (P1.10) and is not part of this
argument. All selections precede positive h and residual outcomes.

## P2. Actual compact six-root transfer and a single h

The compact root/transfer/path estimates in this section are also
available directly in affc6ad13adab66d P6-P8; the formulas identify
their precise use and the additional all-rectangle conormal tests.
Enclose the image of K in a compact positive-strength box and a bounded
real symmetric-A box, chosen using (P1.5)-(P1.7). These ENCLOSING boxes
are used only for physical transfer and inverse bounds. They need not
have phase zeros. Directions, endpoints, routes and control supports
are the same throughout. The normalized radii lie between two fixed
positive bounds once h max|beta_p|<=1/2.

We spell out the uniformity needed from fact be009316fe50f7a8. If its
complementary inverse failed uniformly on this compact beta set,
choose h_j tending to zero and a convergent beta subsequence. The
same weak-limit argument on the common cavity and G_C applies: all
channel radii are comparable to h_j, rounding/radius tends to zero,
and all limiting routes, end strips and control supports are fixed.
The cavity zero-moment limit and the complete outgoing exterior limit
both vanish. The compact energy step then contradicts the normalized
unit norm. This proves one Q_0 for the full zero-moment complement.
The fixed six-profile shape calculation gives, uniformly,

 ||w_j-phi_j||_H1<=C(h^(3/2)+|u|), ||Z(h,beta,0)||<=Ch³,
 D_u Re Z(h,beta,0)=L_root+o(1), ||D_u² Re Z||<=C,        (P2.1)

with invertible L_root. The real contraction on |u|<=C_A h³ has
Lipschitz constant <=1/2 for every bounded A in the enclosure. It
gives a unique root and ||(D_u Re Z)^-1||<=2||L_root^-1||.
At fixed h the full rounded defining functions are smooth in beta.
Their nonzero wall gradient gives local ambient pullbacks; moment
functionals are pulled back too. The finite moment Gram inverse and
the complement inverse are differentiated, not held fixed. Uniqueness
patches the local root maps into one smooth branch on the whole box.

The accepted weighted channel estimate uses a positive deficit
mu/h-C_beta depending only on max|beta| and fixed route geometry.
The exterior receiver coercivity has the same limiting complete
outgoing problem. Both end-cell blowups have compact positive radius
ratios. Their complete entrance/exit problems have the unique limits
used in be009; therefore a subsequence argument gives uniform C0
mass convergence on the beta enclosure, not just pointwise convergence.
The same proof bounds the full aperture total variations. The accepted
holomorphic u bound on |u|<=c h² gives derivative <=Ct_h/h², so using
the actual O(h³) roots costs O(h)t_h and does not change the limit.
Consequently at THESE SAME roots,

 mu_h,j=t_h^-1 Tr_GammaC(w_h,j^phys)dS,
 ||mu_h,j||_TV<=M_TV,
 sum_p |mu_h,j(aperture p)-sigma_p r_pj|<=e_mass(h)->0,
 diameter(apertures)<=d_ap(h)<=C h/k.                   (P2.2)

The full complementary original-plane trace costs C_bg h³. The exact
identities, including all source cancellation and all radiation, are

 Z=Re Z-ikF_h*F_h, b_h=4pi F_h(-d), Z alpha_h=b_h,
 U_D=v_h^phys+w_h^phys alpha_h.                         (P2.3)

Here F_h is the ordinary far field of the three lifts. In particular
their normalized Gram tends to G>=g_0 I uniformly. Write
H_h=w_h^phys/t_h on exposed/observer regions, gamma_h=t_h alpha_h,
and c=(A-ikG)^-1 b. The exact normalized equation and imaginary-energy
bound give

 ||gamma_h-c||<=2(Delta_b+kDelta_G C_c)/(kg_0)=e_c(h)->0, (P2.4)

where Delta_b=||b_h/t_h-b||, Delta_G=||F_h*F_h/t_h²-G||,
C_c=sup|c| bounded by sup|b|/(kg_0). These are actual complete
moduli. Source concentration in (P2.2) and the separated full kernels
give

 E_plus(h)=C_bg K_0^+ h³+e_H^+(h)C_c+(H_K+e_H^+(h))e_c(h)->0,
 e_H^+(h)=sqrt(3)[K_0^+e_mass+K_1^+d_ap M_TV],
 ||U_D-(U_C+Hc)||_Yplus<=E_plus(h).                     (P2.5)

On the enlarged protected T, every fixed conormal order similarly has

 ||q_D-q_src||_Cj(T)<=K_T,j,0 e_nu(h)
                         +K_T,j,1 d_ap(h)M_nu=:E_q,j(h)->0, (P2.6)

where M_nu=sqrt(3)sup|gamma_h|M_TV+C_bg h³ and
e_nu=sqrt(3)sup|gamma_h|e_mass+e_c sum_p sup|sigma_p r_p|+C_bg h³.
All three coefficients are included. This is bounded-total-variation
concentration; no total-variation convergence to Dirac masses is used.

Select h_0 so the Gram error is <=g_0/2, the mouths/rounding stay in
their preassigned caps separated from T, E_q,2<=1, and

 sup_tau C_Psi E_q,1(h)<=lambda_min r_s/256.              (P2.7)

Also impose all R22 initial physical tolerances: in particular
E_plus<=s²||L_res||_X/64 and the scaled-zero transfer bound in that
packet, with L_res its explicitly fixed nonzero source residual
coefficient. These additional tolerances do not enter our geometry
proof; they allow this h selection to be shared with the two existing
R22 updates. If the optional finite-span floor tolerance d_n/4 is
retained, it too is just one positive eventual threshold. We neither
re-prove nor use the claimed contraction ratios or floor as premises.
Every modulus above tends uniformly to zero after n is fixed. The
intersection of these finitely many eventual conditions is an interval.
Choose one h_*=1/N in it (or the already selected R22 h if it meets
the enlarged initial ledger). This choice is BEFORE any of the updates;
there is no later change of scale. This is an existence/selection law,
not a fabricated numerical value or an unproved error rate in h.

At tau=0,3/4,15/16 and v=xi=E=0, (P1.4) is literally the R22
two-strength equation, (P1.6) is its full A, and (P2.1) gives the same
unique root. Thus the actual bodies, not just their limits, coincide.
Their tau distance from the ends of our interval is >=1/16; all other
coordinates are at the centers of their positive intervals. They are
strict interior members of the parameter family. This argument does
not use their residual values to infer membership.

There is also a version that DOES NOT replace an already frozen R22
h_* supplied by fact affc6ad13adab66d. It meets its original source-path transfer tests;
the derivation (P1.8)-(P1.9),(P2.2)-(P2.6) on v=xi=E=0 is the same
calculation and gives the R22 path margins |E(0)|<=lambda_tau r_s/16,
||DE||<=lambda_tau/16. On the original broad parameter enclosure use
P3's actual parameter pullbacks, root derivative recursion and the
full inverse C(1+t^-2) to bound the first parameter derivative of
q on T. One safe explicit recipe is

 Q_par(h)=C_chart,4(h)(1+M_full(h))²
                         (1+E_param,4(h))(1+||p||_C6),  (P2.8)

enlarged by the fixed local elliptic cutoff and trace constants.
C_chart,4 is the finite atlas/projection/composition polynomial from
P3; E_param,4 contains the spatial coefficient derivatives through
four and their first coordinate derivatives, including the implicit
root derivatives and all moment derivatives. They are known finite
coefficient bounds on the entire broad enclosure. The differentiated
complete equation is U'=-B_full^-1 B_full' U; local finite elliptic
estimates then give (P2.8). The two inverse factors pay U and U'.
All factors are finite at the given h, though potentially enormous.

Include in Q_par the tau derivatives of the analytic source charts
and their displayed lambda_tau model; these are explicit source
data and finite. Replace each transverse width by its minimum with
lambda_min r_s/[512(m+6)(1+Q_par(h_*))]. The variation at fixed tau
from v=xi=E=0 is then below lambda_min r_s/256 in C1. The whole new
rectangle has the path's actual positive margins, without shrinking
h_*. The later graph perturbation consumes a further smaller margin.
To avoid using an untested extension of the old path beyond [0,1],
use tau in [-delta_tau,1+delta_tau], where
delta_tau=min(1/16,lambda_min r_s/[512(1+Q_par(h_*))]).
Compare the added padding to the endpoint at 0 or 1 by the same
derivative bound. The model/chart derivatives were included above;
alternatively use the endpoint charts on these two extra parameter
patches. The full [0,1] tau span and all three R22 members are unchanged, and
the transverse widths are chosen from explicit coefficient/inverse
input bounds before outputs. Uniform local estimates P5-P8 remain
valid with the same broad-envelope constants; this family may have
h-dependent coordinate widths. This is the paid fixed-h fallback,
not a claim that the earlier h-independent widths automatically fit
an arbitrary previously selected h. Neither version changes h during
the two updates or the subsequent geometric reentry.

## P3. Complete base geometry and actual finite derivative prices

All beta_p lie in a fixed compact set. In a rounded mouth only the
two transverse defining functions are active; their gradient angle
is bounded away from opposition. The derivatives of the smoothed
minimum are nonnegative and sum to one, so its wall gradient is >=c.
Tube radii are between ell_min h/2 and 3ell_max h/2. Fixed unused route
clearances stay positive. At junctions, rescaling by h² gives bounded
second graph derivatives and nonzero gradient. Other nonlocal pieces
are separated at order h or by a fixed distance. The local normal
injectivity estimate and that separation give reach >=c_m h²/k,
as in the explicit geometric proof of be009. Tuning displacements are
O(h³) on a fixed support away from all junctions and preserve this
bound. The material, complete wall and own fluid have the same connected
topology for the entire compact family. The bases lie in C, with gap
at least delta from B, and every channel has positive radius.

Here is a finite recipe for complete parameter maps and their costs.
On a path in the input rectangle differentiate the ACTUAL F_(h,beta).
In a wall band use

 V_par=-cutoff (partial_tau F) grad F/|grad F|².          (P3.1)

At a cavity mouth one can preserve the cavity set using the vector
dual to G_p tangent to G_in=0; transversality bounds this dual vector.
Patch these velocities by a partition of unity where they all satisfy
partial_tau F+grad F·V=0. The cutoffs have scale h². Since
partial_tau r_p=ell_p h² beta'_p, differentiation gives

 ||V_par||_Cj<=C_j h^(2-2j)|beta'|, j>=0.               (P3.2)

Derivatives of radius functions cost h^-1 per order and those of the
rounding/cutoffs at most h^-2; the nonzero wall-gradient denominator
is included in C_j. All physical k-conversion factors are retained.
For its flow, B_1<=exp(integral v_1), and for j>=2 its differentiated
equation gives

 B_j<=exp(integral v_1) integral sum_(partitions pi, |pi|>=2)
                                 v_|pi| product_(Q in pi)B_|Q|.  (P3.3)

The lower B indices on the right have already been obtained. Reverse
time gives inverse-map bounds. Integrating (P3.2) and these composition
polynomials pays the path length, not only its endpoints.

To include the actual roots, form coefficient and moment derivatives
E_r(h) from (P3.1)-(P3.3), the fixed profiles and their finite derivatives.
For the complement inverse I_r=||partial_tau^r Q|| use

 I_r<=Q_0 sum_(a=1)^r binom(r,a)E_a(h) I_(r-a), I_0=Q_0. (P3.4)

Apply this same identity first to a changing finite moment Gram when
needed. It bounds every mixed derivative F_ab of
F_root=Re Z-t_h² A. Implicit differentiation gives root derivatives
U_r, starting at U_0=C_Ah³, bounded by 2||L_root^-1|| times the
finite Faà di Bruno polynomial for F_root, with its single highest
u-derivative term removed. This is a recursive finite expression in
E_a, I_a, earlier U_a and explicit A derivatives. No derivative of
the C0 channel limit has been taken. Compose these maps with the
actual T_u and its inverse. This pays full embedding/inverse jets
and all finite path costs. Large high-Cj values are allowed.

Use the resulting complete finite atlases and variable tubular
collars. Over the protected exposed patch the reference wall is
exactly the analytic housing and has a fixed positive tubular collar;
away from it take radius rho_h=c_m h²/(16k). These collars glue as
restrictions of the same normal-coordinate map. Separation of the
protected collar from the thin geometry makes their union injective.
For a height a, the extension is explicitly
cutoff(dist/rho(y)) a(pi(y))nu(pi(y)), extended by zero. Its Cj bound
is obtained by finite product/composition rules from tube projection
jets, reciprocal radii and height jets. Denote the resulting number
by E_j(h;||a||_Cj). It includes powers of rho_h^-1, all base atlas
constants, and fixed cutoff derivatives. The local extension uses
the fixed exposed collar instead and has h-independent constants.
The inner and outer collars are disjoint after imposing the fixed
gap reserve. These maps allow independent normal motion on both walls.

For every fixed j these are explicit finite recipes. A C6 cap does
not bound higher base/input jets; those are separately supplied when
the recursion requests them. No global Gevrey wall is manufactured.

## P4. Independent full graph neighborhoods and their physical margins

Choose nested exposed patches and collars once, containing all the
Psi_tau disks and a positive reserve inside T. Choose chi of order
gamma>1, equal to one on a still larger source collar and supported
in the largest exposed patch. Its full cutoff jets are fixed input
constants. All source, output and commutator cutoffs used later have
support strictly within chi=1. Decompose the complete normal graphs
as in (3). The map Theta=Id+V_L+V_R takes both complete base walls
to exactly the prescribed graphs. If a+b_R<eta_0, t<=1, and eta_0
is small, ||DTheta-I||<1/4; hence the global map, equal to the identity
at infinity, is a diffeomorphism with inverse Lipschitz bound <=4/3.
The same holds along the entire straight graph path. Its inverse
jets are obtained by the finite recursion in P9 below.

The support of V_L is in a fixed separated collar, so its C0/C1/C2
smallness preserves the local embedded wall and its fixed reach
margin. On the thin pieces only V_R acts, with C2 bound eta_0 t²;
the differentiated normal-tube map and its nonlocal separation keep
reach >=c'_m h²/k. This follows directly by dividing the C1 tube
perturbation by the baseline normal-inverse margin, or by the local
graph/inverse estimates in fact 9c6765dbbdd8695f. Choose the original
h_0 also so t_h²/h² is below their fixed bound. Across the two
regions the original positive separation supplies the remaining
nonlocal bound. Channel inradii are at least 3/4 of their baseline
values by the global bi-Lipschitz map. All topology and shell/fluid
connectedness are preserved by this one ambient diffeomorphism.
Choosing the C0 displacement less than delta/8 gives gap >=delta/2.
The support leaves a fixed distance to 44/k and the full sphere.

Thus (3) is a proved positive full-wall neighborhood at each base,
not a conditional list of required geometric outputs. In particular
g_D=g_B=0 has all its graph reserve at every parameter, including
the three states identified in P2. A large global displacement along
the base-parameter path is already paid in P3 and is not tested as
one tiny graph from its initial member.

## P5. The weighted two-factor estimate for the COMPLETE operator

Use the bilinear symmetric full outgoing form B^0 on the reference
H1 space truncated at 45/k, and the three fixed pulled-back moments.
The complete zero-moment space is W. Be009 and P2 give, uniformly
over the compact parameter family,

 ||Q^0||<=Q_0, ||w^0||_H1<=W_0,
 ||w^0||_H1(N)+||gamma_R w^0||_H1/2<=L_0 t,
 Z^0=t²M^0, ||M^0||<=M_0, ||(M^0)^-1||<=R_0=2/(kg_0). (P5.1)

Here w^0 has all THREE columns and full unit moments. The local and
sphere small factors follow from the COMPLETE bounded aperture
measures (P2.2) and the separated physical Poisson kernel. They are
not inferred by dividing an absolute field approximation by t.
The truncation sphere is freely fixed at 45/k; restriction and outgoing
extension across its source-free exterior give the same physical lifts.

Write a_1=||V_L||_C1, b_1=||V_R||_C1 and z=a_1+b_1/t².
The exact pulled coefficients det DTheta and
det DTheta DTheta^-1 DTheta^-T are holomorphic for small complex C1
inputs. Split their difference first by V_L and then by V_R. The
matrix-series/product bound, including overlap terms, gives

 |Delta B(u,v)|<=C_F[a_1||u||_H1(N)||v||_H1(N)
                                  +b_1||u||_H1||v||_H1]. (P5.2)

The fixed sphere form and load are unchanged. Choose eta_0 so
Q_0 C_F eta_0<=1/4. The ENTIRE complement has inverse Q<=2Q_0.
The exact difference equation for the moment-normalized lifts gives

 ||w-w^0||_H1<=2Q_0 C_F(t L_0 a_1+W_0 b_1)
                                            <=C_w t z.  (P5.3)

Thus ||w||_H1(N),||gamma_R w||_H1/2<=L t and ||w||_H1<=W,
where L,W are independent of h after taking t<=1 and z<=eta_0.
Fixed moments and symmetry give the exact two-sided identity

 Z-Z^0=Delta B(w,w^0),
 ||M-M^0||<=C_F[L L_0 a_1+W W_0 b_1/t²]<=C_M z.         (P5.4)

Choosing R_0 C_M eta_0<=1/4 proves a holomorphic bound
||M^-1||<=2R_0. No constraint keeps Re M fixed; it is the actual
matrix of the new full domain. For real inputs the physical Gram
identity also holds with all transported moment sources. From (P5.3)
and the full sphere receiver, normalized far-field columns change
by <=C z. Shrink eta_0 so their Gram stays >=g_0/4. This is an
independent real-geometry energy check, not deletion of an imaginary
or a real matrix term.

For ANY full zero-wall weak source F the exact solution is

 R F=Q(F|W)+w t^-2 M^-1(F(w_j))_(j=1)^3.                (P5.5)

The complement's moment forcing and the lifts' moment forcing cancel
exactly, leaving F. This proves (P5.5) as a physical full inverse.
It gives ||R||_(H1' -> H1)<=C(1+t^-2). For a local source with
|F(v)|<=d_F||v||_H1(N), its moment vector has norm <=L t d_F.
The receiver on N or the sphere has the other factor t, so

 ||RF||_H1(N)+||RF||_Yplus<=C_loc d_F.                   (P5.6)

For a general global source the same calculation costs C/t into
these restricted outputs. This distinction is essential.

The trace-to-Yplus constant is paid directly: differentiate the full
Green representation from the sphere 45/k to the annulus46-54/k
through order two, and the FULL FF4 plane kernel through two angular
derivatives. The distance is at least 1/k; the H1/2 and H-1/2
pairings with the complete sphere DtN give a finite C_obs. Thus no
C0 far-field estimate is silently replaced by H² or by a truncated
angular norm. The same construction supplies X by restriction.

For the original-plane sphere load a_p=partial_r p-T_R p,
|F_p(w)|<=C t||a_p||. Equations (P5.5)-(P5.6) therefore give

 ||U_D||_H1(N)+||U_D-p||_Yplus<=C_p,
 ||U_D||_H1(full truncated fluid)<=C_p(1+t^-1).          (P5.7)

The total field is identified by its exact load and exterior
uniqueness; no incident amplitude or cavity source has been selected.
All these maps are holomorphic in the independent complex weighted
ball. Cauchy estimates on a smaller ball give complete mixed
derivatives of orders one through three, bounded by j!C times the
inverse weighted radius to the jth power. This proves (8), with
all load, receiver, complement, real Schur and Gram derivatives
inside the map. It is NOT an assertion about infinite source jets.

The complete B inverse costs <=2K_B after its own coefficient Neumann
test; it has no small channel factor. Because its normal extension
is in V_R, this test is included in eta_0. Its actual full field and
all required finite conormal derivatives follow by the local finite
elliptic induction with its recorded geometry jets. No conormal on
an old B or continuation of an inner field is substituted for q_B.

## P6. Actual q charts, local Gevrey bounds and physical area

First use (P5.7) and Cauchy differences for a local H1 Lipschitz
bound on the pulled total fields. On the smaller exposed chart the
remote extension is identically zero; its coefficients depend only
on the local graph. The difference equation is
L_f(U_f-U_0)=-(L_f-L_0)U_0 with zero boundary trace. Local H4 estimates
with nested cutoffs give the finite C1 conormal bound

 ||Q_(kappa,g)-Q_(kappa,0)||_C1<=C_q(a+b_R).             (P6.1)

The constants use local coefficient derivatives through six and
the H1 entrance just proved, not the global O(t^-1) field. This is
the localized finite-order argument of fact 9c6765dbbdd8695f with
its actual entrance supplied by (P5.7).

Shrink eta_0 so C_q eta_0<=lambda_min r_s/256. Combining (P1.9),
(P1.10),(P2.7),(P6.1), on |z|<=r_s gives

 Q(z)=lambda_tau z+E(z), |E(0)|<=lambda_tau r_s/8,
                              ||DE||<=lambda_tau/8.    (P6.2)

For |w|<=lambda_min r_s/8, z -> (w-E(z))/lambda_tau
contracts the disk |z|<=r_s/2 strictly into itself. Integration of
DQ along segments gives injectivity and singular-value floor
7lambda_min/8. Thus a common W_plus is this image disk; reduce to
W with half its radius and fix annuli strictly inside it. The
surface-coordinate metric of Psi_tau has fixed lower/upper bounds
after n is fixed. This translates the singular-value bounds to any
chosen fixed local atlas. Its constants may be very large powers
of s^-1 and are retained. On reference circles outside the small
zero the same estimate gives positive winding and nonzero-q margins.
The inverse preimages of the annuli have positive physical separation
from T's edges and all mouths, by (P6.2) and the initial reserves.

We give the all-order argument needed for source widths. Fact
aa9b6ba2ea9d515f proves a local Gevrey Dirichlet induction for
coefficients bounded by H B^n(n!)^gamma on a half ball, with actual
H1 entrance E and forcing pair J B_F^n(n!)^gamma. The proof depends
only on those local inputs once E is supplied. Its carrying estimates
are as follows. Freeze the principal matrix on a small ball to obtain
the cutoff H² estimate with ellipticity floor lambda_ell. Choose
R_ell so the first-coefficient perturbation times R_ell and the
lower-order perturbations times R_ell² are <=lambda_ell/4. After
tangential differentiation, the factorial-normalized maxima satisfy

 N_n<=C_5[J R_ell²(B_F R_ell)^n+N_(n-1)+N_(n-2)
                         +sum_(i=1)^(n+2)(B R_ell)^i N_(n-i)].  (P6.3)

The base indices -2,-1,0 are bounded by the initial local H² estimate.
Binomial coefficient times
the two lower factorial powers divided by (n!)^gamma is <=1.
Taking Lambda_PDE=16(1+C_5)(1+B R_ell+B_F R_ell) closes induction
N_n<=C(E+J)Lambda_PDE^n. Solve the equation for the second normal
derivative and induct on the number of normal indices, choosing its
extra growth factor larger than 80 times the divided-coefficient
bound. A fixed local Sobolev step gives

 ||D^n U||_infinity<=A_U B_U^n(n!)^gamma,                (P6.4)

where A_U is linear in E+J, while B_U is independent of E+J. All
normal coefficient derivatives are included. This is the accepted
R18 local proof, now applied to an independently PROVED uniform
local entrance (P5.7). No remote factorial regularity is required.

For completeness the coefficient pairs are generated from the input
(rho,M) by matrix adjugate, positive determinant and reciprocal, and
the fixed analytic exposed chart. A derivative pair (A,B) means
||D^n f||<=A B^n(n!)^gamma in component-summed norms. Products use
(A_1A_2,B_1+B_2); a safe real composition rule is
(A,B) composed (H,C) -> (2A,2C(1+2BH)). It follows by the normalized
Faà di Bruno formula and k! product(j_i!)<=n!.
A derivative uses (A B D_1,2B), where
D_l(gamma,z)=sup_(n>=0)((n+l)!/n!)^gamma z^n<infinity for 0<z<1.
Reciprocals and square roots use the analytic scalar series on disks
of half the known positive lower bound. In d coordinates the norm
is bounded by m_out A(1-Br)^-d, Br<1; the component count is retained.
These are explicit recipes for every local width and constant.

For Q, take J=0 in (P6.3) and the actual entrance (P5.7), then take
the physical normal derivative. If its pair is (A_Q,B_Q) and
L_inv bounds ||DQ^-1||, a real inverse majorant is

 g=L_inv z+L_inv A_Q(B_Q g)²/(1-B_Q g),
 a_inv=min(1/4,1/[16(1+L_inv A_Q B_Q)]),
 r_inv=a_inv/(2B_Q L_inv).                             (P6.5)

On the corresponding disks the scalar equation is a contraction.
Its coefficients majorize the normalized REAL inverse jets. This
proves a positive same-order radius for Z=Q^-1 with amplitude and
growth both paid. It is not complex continuation of a Gevrey map.

Writing X for the actual surface chart, x_D=X composed Z and
mu_D=sqrt(det(DX^T DX)(Z)) |det DZ| gives exactly (5). Indeed the
surface area factor is between m_X² and M_X², and |det DZ| is between
L_q^-2 and sigma_q^-2. The sign of det DZ is constant. All metrics,
densities and their positive reciprocals follow the finite pair rules.
Physical mean zero in (6) is the exact change-of-variables identity;
on its support q_D(x_D(w))=w_1+i w_2. Division is confined to the
positive inner radius of the protected annuli, never to the zero.

## P7. Complete localized DtN and ALL source derivatives on this family

For b supported on the exposed patch, a fixed local trace lift l_b
has H1 norm <=C_L||b||_H1/2 and support in N. The exact solution is
E_D b=l_b+R(-B l_b). The forcing is local in (P5.2), so (P5.6)
proves the local and Yplus estimates in (7). Its complete cavity field
is allowed to have norm O(t^-1). For a Gevrey input subtract the
normal-constant local lift b_0. In flattened coordinates its forcing is

 -sum_(a,b<=2)a^ab partial_ab b_0-sum_(a<=2)b^a partial_a b_0-k²b_0.

The conormal includes BOTH sqrt(a^33)partial_t u and
sum_(a<=2)a^3a/sqrt(a^33) partial_a b_0. Use (P6.3) with
input-width r_b/2, and forcing amplitude
H[1+2r_b^-1 D_1(gamma,1/2)+4r_b^-2 D_2(gamma,1/2)]|b_0|.
This proves the supported full DtN bound at a positive width, with
linear dependence on the trace amplitude. No arbitrary remote-trace
uniformity is asserted.

Construct the auxiliary complete housing C_f by extending the local
graph with its fixed exposed cutoff. Its full inverse is <=2K_C by
its own small C1 coefficient test. Its finite global jets come from
the local Gevrey input where available, the separately reported finite
smooth caps outside U_l, and the fixed remote housing. Near the phase and source
collars it agrees EXACTLY with the actual D wall and fluid: V_R is
zero there and the thin geometry is separated. It is an auxiliary
solver, not a replacement for D.

Choose a cutoff zeta_c equal to one around the source/output patches,
with transition T_c inside the protected collar and U_l, separated
from them. On a bounded slice these gaps have a positive floor; after
l is reduced in reentry their new values and cutoff costs are selected
again from the new input l, before any subsequent phase construction.
For an arbitrary functional psi on H1(T_c), solve the whole housing
zero-wall problem. Its norm is bounded by 2K_C||psi||. Near the source
patch it is homogeneous and zero-Dirichlet. Equations (P6.3)-(P6.4)
give all its source conormal derivatives <=A_aux B_aux^n(n!)^gamma
||psi||. Bilinear Green reciprocity, checked by a trace lift supported
away from T_c, identifies those derivatives as the transpose of the
housing Poisson map into H1(T_c). Therefore

 ||D_y^beta P_(C_f)(.,X_f(y))||_H1(T_c)
                              <=A_aux B_aux^|beta|(|beta|!)^gamma. (P7.1)

The complete separated kernel exists by fact 9c; the next derivative
bound gives its strong Banach-valued differentiability. This duality
argument never bounds a boundary pole in a global trace space.

For v_y=P_(C_f)(.,X_f(y)), define the EXACT physical commutator source

 F_y(z)=integral_Tc A_f[z grad v_y·grad zeta_c
                                   -v_y grad zeta_c·grad z].     (P7.2)

Both terms and the Jacobian coefficient A_f are retained. Every y
derivative has the SAME support T_c and local dual norm <=C_chi
A_aux B_aux^|beta|(|beta|!)^gamma. Applying the COMPLETE (P5.5) gives
the same factorial bound for R F_y in H1(N) and Yplus, because
F_y(w)/t is bounded. On the source patch the output R F_y is
homogeneous with zero trace. A second use of (P6.3) in the OUTPUT
variable gives

 |D_x^alpha D_y^beta partial_nu(R F_y)(X_f(x))|
 <=A_S B_out^|alpha| B_aux^|beta|
                         (|alpha|!)^gamma(|beta|!)^gamma.        (P7.3)

The output growth is independent of beta because the recurrence
growth is independent of its entrance amplitude. Uniqueness proves
the exact full-wall identity

 E_D b=zeta_c E_(C_f)b+R F_b,
 Lambda_D=Lambda_(C_f)+S_D                              (P7.4)

on the localized patches with physical dS. The moment/complement
sources in RF_b cancel; nothing in the remote domain was deleted.
At the observer zeta_c=0, so its physical Poisson/FF4 kernel is exactly
Obs(RF_y). This proves ALL source derivatives into Yplus, independent
of finite shape Taylor derivatives. Composition with (P6.5), and
multiplication by the actual area and annular reciprocals, gives a
positive common source width r_K. Its value includes A_Q,B_Q,L_inv,
rho,M, all support gaps and C_loc. No comparison with rho_r is claimed.

For the finite symbol estimates used by R18, use the COMPLETE housing
atlas and its full inverse. With E_0 its finite principal single-layer
parametrix, R=I-E_0 S_+, and E_40=sum_(j=0)^39 R^j E_0, the exact
identity is

 Lambda_(C_f)=E_40(-I/2+C_+)+R^40 Lambda_(C_f).           (P7.5)

The remainder is retained. The finite backward derivative request in
the accepted R18 proof requests at a composition node of order m_1,
output seminorm r and truncation J at most
L=J+2r+ceil(|m_1-J|)+4 and max(r+J,r+2L) input derivatives.
Iterate this finite tree to the explicit layer kernels; enlarge its
leaves for the coordinate changes paid by (P6.5). Request the order-one
seminorm 40 and order-minus-forty seminorm 28. The remainder kernel
is Lambda_(C_f),y[r_40(x,.)](y); the complete housing finite DtN
bound pays its C12 norm. Add (P7.3) and its incoming conjugate.
This supplies the entire localized physical real and radiative
operators with the finite seminorms required by R18, including every
mixed carrier term. Equal real cutoffs preserve physical-area
transpose symmetry. No finite symbol expansion is used to infer
the infinite source bounds (P7.1)-(P7.3).

## P8. Same-order physical carrier with the actual widths retained

The uniform input quantities needed by fact aa9b6ba2ea9d515f have now
been proved on this independent physical family: actual q inverse,
physical area/mean, supported complete DtN, all source jets and the
complete finite remainder. Its local phase proof uses precisely these
quantities. It may therefore be applied with these new bounds, rather
than with an imagined uniform global inverse. To detail its uniform
finite choices, in q-polar coordinates write w=R exp(i theta),
J=Im(conjugate(q_D)grad q_D), b_c=mu_D^-1 partial_theta, and

 S_0=(b_c tensor b_c)/(b_c·J)+(I-J tensor J/|J|²),
 K_0=chi_phase² S_0.

The phase cutoff is radial. Since J^flat=R² dtheta and
b_c·J=R²/mu_D>0, S_0 is positive, S_0 J=b_c and div(K_0 J)=0.
Thus the positive tensor added below has ZERO current divergence.
For F=mu_D R r_D=mu_ref R rhat, choose a supported radial eta of
integral one and put

 A_r(theta)=integral F(v,theta)dv, B_r(theta)=integral_0^theta A_r(t)dt,
 V^R=(mu_D R)^-1 integral_(a_0)^R[F(v,theta)-eta(v)A_r(theta)]dv,
 V^theta=(mu_D R)^-1 eta(R)B_r(theta),
 L_r=(V tensor J+J tensor V)/|J|²-(V·J)J tensor J/|J|⁴.

The exact physical mean makes B_r periodic; the radial integral
vanishes at both support ends. Direct contraction gives L_r J=V;
the physical polar divergence gives div(L_r J)=r_D. The positive
annular floors and P6's pair rules give a uniform bound C_L M_r
for this tensor, including all area factors. Choose lambda large
enough so lambda K_0 plus/minus L_r has the positive coefficient
margins of the finite rank-one bases on the working support. The
coefficient lower bounds and their positive square roots are paid.
One can take lambda=1+2C_basis C_L M_r/gamma_basis. The result is

 sum_j a_j² |grad phi_j|^-1(I-e_j tensor e_j)=lambda K_0+sigma L_r,
 phi_j=kappa_j·Q_D, e_j=grad phi_j/|grad phi_j|.

This is the constructive divergence/tensor step of accepted R18,
with actual independent inputs and every denominator now bounded.
It gives one finite list and uniform amplitude pairs, independent
of N,epsilon and h on the bounded family slice.

One can make the compact-family finite-list step explicit as follows.
Cover the compact set of positive tensor/metric values by finitely
many open sets on each of which the accepted R18 finite positive
basis has a fixed strict coefficient margin. Take order-gamma
cutoffs psi_l on slightly smaller sets and normalize them so
sum_l psi_l²=1. Compose them with the actual tensor/metric entries;
the pair rules of P6 bound their source derivatives. Multiply each
local square-root amplitude by its psi_l. Summing their squares
reconstructs exactly the tensor. Each local positive coefficient is
extended only where its margin holds, so square roots never cross
zero at a cutoff edge. A fixed sufficiently small generic perturbation
of the finitely many covectors preserves all these margins, makes
distinct signed covectors distinct, and supplies positive finite
carrier-gap constants. All cutoff and gap costs enter the amplitude
pair and c. This step chooses no frequency- or output-dependent list.

The complete weak quadratic calculation in R18 uses the actual
physical-area transpose of the real DtN and its full radiative kernel.
Testing against arbitrary bounded Hilbert duals of the Yplus-valued
kernel from P7 proves its error in Yplus. Its compensator is the full
g_N in (9); curvature, off-diagonal kernels, all ordered carrier pairs
and (P7.5) remain. The first jet is integrated repeatedly by parts
in q coordinates. If its pair is C sqrt(lambda)B_I^j(j!)^gamma,
choosing j of order N^(1/gamma) gives

 ||first jet||_Yplus<=C_1 sqrt(lambda)exp(-c N^(1/gamma)),
 c=(log 2)/2 (kappa_min/(2B_I))^(1/gamma)>0.              (P8.1)

All source derivatives and physical densities were paid before this
step; c is fixed BEFORE choosing the following measuring width.

Let Kappa=max||kappa_j||_1. The component-summed Gevrey norm of
exp(iN kappa·w) is at most exp(gamma(r_h N||kappa||_1)^(1/gamma)),
because sum_n x^n/(n!)^gamma<=exp(gamma x^(1/gamma)). The bound
follows by putting x=z^gamma and comparing the sum of the gamma
powers of z^n/n! with its total sum to that power. Thus if
b=gamma(r_h Kappa)^(1/gamma),

 |h_N|_(gamma,r_h;q)<=C_h sqrt(lambda)exp(bN^(1/gamma)).  (P8.2)

Compose into the actual reference surface chart FIRST. If Q has pair
(A_Q,B_Q), a permissible trace growth is
B_in=2B_Q(1+2A_Q/r_h). Set r_in to half the minimum of B_in^-1,
the q width, coefficient width, cutoff width and 1. The complete
H1/2 norm of this supported trace is bounded by its C1 norm and
physical area; its constant includes 1+2/r_in. Apply the FULL
supported DtN recurrence of P7 at this input width. Its forcing
amplitude includes the explicit r_in^-1 and r_in^-2 terms there;
its dependence on the trace amplitude is linear. Consequently

 |Lambda_D(q_D h_N)|_(gamma,r_Lambda)
          <=C_Lambda(r_h)sqrt(lambda)exp(bN^(1/gamma)).   (P8.3)

The output radius is positive and independent of N,epsilon. At half
the minimum of these radii, curvature and annular reciprocal radii,
the ENTIRE compensator obeys

 |g_N|_(gamma,r_ph)<=C_g(r_h)lambda exp(2bN^(1/gamma)),
 P_G:=|u_ph|_(gamma,r_ph)
 <=C_h sqrt(lambda epsilon N)exp(bN^(1/gamma))
                    +(C_g/2)lambda epsilon N exp(2bN^(1/gamma)).  (P8.4)

All widths and large constants remain in (P8.4). Finite local
Dirichlet induction also gives, for each fixed j,

 P_j:=||u_ph||_Cj<=C_j[sqrt(lambda epsilon)N^(j+1/2)
                                  +lambda epsilon N^(j+4)].     (P8.5)

The full third derivative bound of P5 applies to supported local
normal heights after their fixed local C1 extension. The exact
second boundary jet is the one in R18, now on the actual current
wall. In its Taylor remainder, with z=sqrt(lambda epsilon N), all
terms are bounded by
C[z³N^5+z^4N^8+(zN+z²N^4)³]. Under zN³<=c_T this is <=C z³N^5.
Dividing by epsilon yields exactly the third term of (10), with
N^(13/2). The first and second terms follow from (P8.1) and the full
quadratic weak calculation. This checks that mixed h_N/g_N and
pure g_N Hessian terms are not absent from (10).

Now let Delta=1/2-alpha, A_log=max(1,2/c), L=log(1/epsilon),
N=ceil((A_log L)^gamma). For L>=1, N^(1/gamma)<=2^(1/gamma)A_log L.
The choice of r_h in S gives 2bN^(1/gamma)<=Delta L/2. Therefore

 P_G<=C_G(r_h)lambda L^gamma exp(-L/2+Delta L/2).

For L>=max(1,(2gamma/Delta)²), gamma log L<=Delta L/2.
This proves (11), at the SAME order gamma. Shrinking r_h leaves
c unchanged because (P8.1) used the fixed derivative pair, not the
carrier measuring norm. It can drastically shrink r_in,r_Lambda,
r_ph and increase C_G; those costs have not been removed. The
epsilon threshold also pays (10), the local Taylor radius and the
finite C6 support/geometry budgets when those are requested.

## P9. Complete new-state regraph, local support law and actual reentry

Fix any current member with strict graph headroom in (3). Let
X_i(y)=y+g_i(y)nu_i^0(y) be the current embeddings over the complete
base walls i=D,B. For ordinary heights a_i and phase height u_ph
on D, write u_D=a_D+u_ph,u_B=a_B, and
Y_i=X_i+u_i^# nu_i. Let Pi_i,H_i be the ACTUAL base tubular
projection and signed height in the variable collars of P3.
In base coordinates set

 F_i=Pi_i(Y_i), T_i=F_i^-1, g_i^+=H_i(Y_i) composed T_i.  (P9.1)

The required projection/inverse conditions are obtained from the
following exact differences, not from assuming reentry:

 F_i-id=u_i^# integral_0^1 DPi_i(X_i+v u_i^#nu_i)nu_i dv,
 H_i(Y_i)-g_i=u_i^# integral_0^1 DH_i(X_i+v u_i^#nu_i)nu_i dv,
 T_i-id=-(F_i-id) composed T_i,
 g_i^+-g_i=[H_i(Y_i)-g_i] composed T_i
   +(T_i-id)·integral_0^1 Dg_i(y+v(T_i-id))dv.            (P9.2)

Use the fixed local tubular radius on the phase region and rho_h
on the remaining wall. Require each displacement to stay within a
quarter of the corresponding tube, ||DF_i-I||<=1/4, and the local
coordinate displacement <=l/8. These are explicit sufficient tests
on (P9.2). They guarantee an inverse T_i on the complete wall and,
locally, T_i(U_(l/2)) subset U_(3l/4); a contraction on balls of
radius l/4 proves the latter. The final U_(l/4) leaves real reserve.
The phase support has a fixed extra buffer from the set where chi
is not one. Require both projection displacements to be below one
eighth of that buffer. Outside its enlarged core, the perturbed
embedding and its regraph then depend ONLY on a_D, not u_ph.

Here are explicit finite budgets, including high orders. For each
map v record c_j(v)=sup||D^j v||/j! in entry-sum norms on its full
compact range. Product jets use convolution; composition jets are
bounded by coefficients of

 sum_(n=0)^(j+1)c_n(outer)[sum_(l=1)^(j+1)c_l(inner)z^l]^n. (P9.3)

For an inverse with ||DF^-1||<=L, its positive jet series is determined
consecutively from

 T_jet=Lz+L sum_(n=2)^(j+1)c_n(F)T_jet^n.                (P9.4)

Matrix reciprocals and normals use adjugate, positive determinant,
and the derivative polynomials of reciprocal and square root. Apply
(P9.3)-(P9.4) to the DIFFERENCES (P9.2), then to the explicit local
and remote extensions of P3 and multiplication by chi,1-chi.
The resulting maxima through degree six define R_L,6 and R_R,6.
They depend on recorded base/input jets through order eight and
control jets through order seven, inverse floors, tube radii and
cutoff jets. Every term has at least one factor of the control.
This is a finite recursive formula, not an unnamed constant or an
assumption on the unknown new heights. Repeating it to degree j
pays every fixed Cj cost and the corresponding inverse-map costs.

For R_R,6 perform the recursion on the complement of the enlarged
phase core, where u_ph is identically zero even after the reparameter-
ization by the buffer condition. Thus R_R,6 is bounded using a_D,a_B
alone, with its base jets held as input. In particular if a_D=a_B=0,
R_R,6=0 EXACTLY. Generic ordinary controls retain the potentially
large extension/atlas factors E_j(h) and the factor t^-2 in (12).
The local budget can use all ordinary and phase terms, including
their nonlinear composition. This justifies (12) without charging
a purely exposed phase motion to the thin global tubular radius.

For same-order regularity, report an ordinary local pair with norm
A_G at width r_a, and let U=A_G+P_G<=1. Use the pairs in P6 for
X_D,nu_D and the analytic exposed projections Pi_D,H_D. The explicit
u_D factor in (P9.2) bounds the amplitudes of F_D-id and
H_D(Y_D)-g_D by C U at positive widths whose constants are independent
of U. Apply the real inverse majorant (P6.5) to F_D with its actual
derivative-inverse bound <=4/3; use its resulting pair for T_D in
(P9.2). The pair rules give

 |g_D^+-g_D|_(gamma,r_ref;U_(l/4))<=C_ref U.              (P9.5)

Choose r_ref as half the minimum of all the resulting positive
pair reciprocals, rho,r_a,r_ph, the analytic projection margins and
l/4. This finite recipe precedes the update; it is not fitted to a
successful output. Formula (13) follows. The large/small values in
this recipe remain part of the new state. Higher remote jets are
finite by (P9.3), without any remote Gevrey assertion.

If the strict budget (12) and the explicit tube/projection tests hold,
the ACTUAL g_i^+ satisfy the same independent class definition. The
full weak inverse is again the exact (P5.5), now with the new actual
coefficients. Solve each complete original-plane problem for U_i^+;
for its physical map Theta_i and material base normal nu_i^0,

 q_i^+ composed Theta_i
       =|DTheta_i^-T nu_i^0| partial_nu_i^0(U_i^+ composed Theta_i),
 J_surface=det(DTheta_i)|DTheta_i^-T nu_i^0|.             (P9.6)

These are DIFFERENT factors: the scalar conormal has no surface
Jacobian multiplier. The zero-trace chain rule proves (P9.6), and
it is also the transformation in fact 9c6765dbbdd8695f. Applying
P6 to this new field gives the new inverse Z^+, embedding x^+ and
density mu^+. The next support is x^+(A_1), with the same q-image
annular reserve. It need not be the material image of the old support.
For a new independent profile, r_next(x^+(w))=mu_ref rhat_next/mu^+
has exact zero physical mean. The actual outgoing q_B^+ is computed
from its own new B problem. The complete kernels and DtN are obtained
from P7 with the new (l^+,rho^+,M^+) data. This proves more than
persistence of a zero: it gives the new actual operator/input state.

The local margin is quartered and the width can shrink severely.
Nothing here gives an infinite sequence with positive limiting
width or summable deformation. Nor does membership represent the
next actual residual in an affordable independent profile ball.

## P10. Actual remote sensitivity, complete mixed error, and the boundary

The weighting in (3),(8) is not merely an artifact of a generic
inverse norm. Fix one calibration member, beta fixed, at its actual
root. Vary ONE real direction v of the original six tuning controls
and do not retune anything else. Its support is remote from the
phase patch, and its ambient Cj cost is fixed independent of h.
Choose v=L_root^-1 I, identifying Sym(3) with its six coordinates.
The exact physical original-plane exterior field is

 U(u)=v_bg(u)+H_h(u)c_h(u),
 H_h(u)=w_h^phys(u)/t, c_h(u)=M_h(u)^-1 bnorm_h(u),
 M_h=t^-2 Re Z(u)-ik Ghat_h(u).                         (P10.1)

The full holomorphic control-ball bounds of be009 on |u|<=c h²,
including the complete aperture measures, give
||D_v H_h||_X+|D_v bnorm_h|+||D_v Ghat_h||<=C h^-2.
They follow by Cauchy estimates for the actual traces and the
separated full observer kernels. The complementary background has
a bounded holomorphic H1 entrance, so ||D_v v_bg||_X<=C h^-2
is a safe bound. None of these differentiates a C0 limit in beta.
At the root D_v Re Z=L_root v+o(1)=I+o(1). Differentiating the
finite EXACT coefficient equation in (P10.1), multiplying by t²,
and using t²h^-2->0 gives

 t² D_v U -> -H(A-ikG)^-1 c in X and Yplus.             (P10.2)

Here c=rho c0!=0. The limit is nonzero: G>=g_0 I makes H injective
already in the complete far field, and A-ikG is invertible. Therefore
for sufficiently small h,

 ||D_v U||_X>=c_m t^-2.                                (P10.3)

This is a concrete same-domain remote wall direction with the
actual cost scale in the SAME physical observer norm. It refutes a
uniform unweighted full-wall C1 response estimate. It does not say
that every remote motion has this cost, that a specially correlated
control cannot cancel it, or that any optimal target price has a
t^-2 lower bound. In particular the radius/retuning base corridor is
a separately paid correlated physical path, covered by P1-P3.

For arbitrary ordinary controls, compute their actual ambient
extensions and use A_w=||V_a,L||_C1+t^-2||V_a,R||_C1, including
the extension factors of P3/P9. Apply the full second derivative
bound of P5 to the exact two-parameter map (ordinary,phase).
Subtract its pure phase value, and integrate the Hessian along the
ordinary segment. This gives

 ||O(a+u_ph)-O(u_ph)-DO(0)a||_X
                            <=C_mix(A_w²+A_w P_1).     (P10.4)

For a difference of inner and outer observations, their separate
complete maps give the same inequality after adding constants.
The linear ordinary residual term is
E_D(q_D a_D)-E_B(q_B a_B); the inner phase enters with its actual
negative residual sign. Both original total fields are retained.
No artificial cross-domain Hessian is required for a difference of
two independent physical maps; all ordinary/phase terms on D are
already in (P10.4).

If a future target consumer sets epsilon=theta B(e), e=||U_B-U_D||_X
before preparation, the three unnormalized phase bounds are

 C_1 sqrt(lambda) sqrt(theta B(e)N)exp(-cN^(1/gamma)),
 C_2 lambda theta B(e)/N,
 C_3 lambda^(3/2)(theta B(e))^(3/2)N^(13/2).             (P10.5)

They must be paid against the original e together with (P10.4),
the full geometric budget (12), all tube/support tests and actual
ordinary local Gevrey costs. We include 0<theta<=1; without that
restriction the residual assembly uses |1-theta|, not 1-theta.
This incorporates the R21 advice correction without modifying R21.

The present proof supplies actual interior membership of the three
finite R22 states in one independently defined physical class and
the response/regraph mechanism on that class. It supplies no next
target representation, no feasible B(e), no simultaneous fixed-
fraction price ledger, no H claim, and no exact equal-far-field pair.
All conclusions in this file remain AUTHOR until a whole authorized
verification accepts them.

<!-- END P.md -->

<!-- BEGIN RESULT.md -->

# R40 result and precise boundary

AUTHOR_RESEARCH / UNVERIFIED. No new fact and no gate this round.

The complete S/P proposes an affirmative geometric/operator family theorem
for the actual initial R22 state and both actual endpoints. The existing
finite path is now accepted as fact affc6ad13adab66d; the family extension
in this packet is not accepted.

The main additions are substantive input constructions and paid costs:

- A full-dimensional independent rectangle in far strength, all other
  free strengths, a two-real feedback defect, and six symmetric-A offsets.
  The two balancing physical strengths are solved by an explicit source
  contraction. Its image in raw strengths/A is curved; the large enclosing
  Cartesian box is NOT asserted to have q zeros everywhere.
- Actual all-rectangle q margins and same-root physical transfer, followed
  by open complete-wall graph neighborhoods around each parameter member.
  This includes both R22 endpoints without putting the entire large Cj
  path into one tiny graph over its initial state.
- Two honest scale choices: a joint initial h for a fixed rectangle, or
  a fixed-h construction using the explicit Q_par(h) cost to reduce only
  extra parameter widths and interval padding. The second keeps the exact
  already selected R22 h and all three actual bodies.
- A weighted complete-operator argument. Exposed motion has a fixed local
  allowance; generic remote ambient motion has a t_h² allowance. The exact
  Schur identity retains its local two transmission factors and its remote
  global factors. Full inverse and arbitrary-source costs remain explicit.
- Uniform complete local DtN and physical-area Poisson/FF4 source kernels,
  all source/output factorial derivatives, actual q inverse/area/mean,
  and the exact finite DtN remainder, on bounded local Gevrey slices.
- An inline same-order carrier-width calculation and actual full-wall
  regraph. The new real-patch margin, radius, norm, q fields, area and
  supports are recomputed. All three R18 errors and ordinary/mixed costs
  survive in the same master norm.

There is also a concrete cost diagnosis, stronger than just a large full
inverse upper bound. For one of the EXISTING cavity-tuning directions,
P10 gives

 t_h² D_v U -> -H(A-ikG)^-1 c !=0 in the master X norm.

Thus an unweighted h-uniform complete-wall response estimate is false.
The weighted neighborhood is a paid sufficient class. This derivative
lower bound is not a lower bound for an optimized target price and does
not refute a specially correlated channel/retuning controller.

The actual R22 states have g_D=g_B=0, positive parameter margins and the
whole graph reserve. At an arbitrary perturbed member, the original root
equation is only its base label: ordinary motion is permitted to leave
that equation, and its true normalized Schur matrix is bounded directly.
No uncharged retuning or extra spare cavity knob is introduced.

What remains unproved is the affordability of the NEXT actual target in
the common physical profile norm, including the ordinary inner Gevrey
cost and the large remote extension/response prices. No actual B(e),
simultaneous fixed-fraction price instance, H, universal invariant update,
positive limiting width, infinite exact tail or exact legal pair is claimed.
The current R24 finite-controller branch is separate and is not used here.

Route worth continuing: yes. The next useful action is a whole independent
read of the new parameter extension, weighted physical inverse and exact
regraph support split, then comparison of this ledger with N51's actual
target costs. No gate or extra actor is requested by this packet.

<!-- END RESULT.md -->

<!-- BEGIN SELF_AUDIT.md -->

# R40 self-audit

AUTHOR_RESEARCH / UNVERIFIED. A self-audit is not a verifier verdict.

1. The new class is defined by finite source data, independent coordinate
   bounds and actual full graph input norms. It is not defined as successful
   outputs. The coordinate map has full physical dimension: the feedback
   defect supplies the two otherwise balanced strengths, and E supplies
   all six symmetric-A entries. Raw-coordinate rectangularity is explicitly
   NOT claimed. The broad enclosure supplies transfer, not all-box q zeros.

2. All three R22 states are identified algebraically by tau=0,3/4,15/16,
   all transverse coordinates zero and g_D=g_B=0. Their six roots agree by
   uniqueness, not a source-field replacement. The path costs come from
   the actual rounded domain and complete root/moment derivatives. No
   fixed-mouth derivative or differentiated C0 asymptotic is imported.

3. The late source audit found accepted affc6ad13adab66d. It is now cited
   for the finite path; frozen R22 remains author history. The source/path
   formulas in P1-P3 record accepted inputs and the new extensions, rather
   than claiming a second new proof of the finite descent. R40 itself is
   still unverified. R21/R39 and advice are never predecessors.

4. The single-scale issue is explicit. Joint initial selection can intersect
   eventual geometry tests. If h is already frozen, the separate Q_par(h)
   construction shrinks transverse input widths and the outside tau padding.
   It does NOT silently replace h. On that version the tau margin is
   delta_tau(h)>0, not automatically 1/16. The entire [0,1] path is retained.

5. The infinite-dimensional ambient ball is NOT called compact. Uniformity
   on it comes from the form bounds and the coefficient/regularity ledger.
   Only the finite parameter enclosure uses compactness for transmission.
   Higher finite remote jets are independent input caps. C6 does not bound
   all higher derivatives or imply Gevrey regularity.

6. The actual complete inverse is written as complement plus full moment
   block. Local source and receiver each contribute t_h. A remote form
   perturbation instead contributes its actual ambient size/t_h². The
   ordinary remote radius and normal-extension costs are retained. The
   full global cavity field is O(t_h^-1); the full weak inverse is O(t_h^-2).

7. P10 tests unweighted uniformity on an actual existing knob direction.
   Its derivative uses the accepted complex control ball to bound receiver,
   load, Gram and background derivatives. The leading t_h^-2 term remains
   nonzero in the full master X. This is a scoped countertest, not an
   optimal-price impossibility and not a refutation of the finite corridor.

8. Arbitrary perturbations are admitted off the base root equation. The
   actual real Schur part is allowed to vary. There is no unnoticed retuning,
   no use of the six controls twice, and no assumed A relabeling bound.

9. All-source Gevrey bounds are proved by a local PDE recurrence plus
   auxiliary-housing duality and the exact physical commutator correction.
   They are not inferred from C3 shape derivatives or a finite symbol
   parametrix. The complete R^40 Lambda housing remainder is retained.
   Actual physical dS and both source/output derivatives are included.

10. The master observer remains H²(50-52/k) plus full FF4 H²(S²), with
    Yplus on46-54/k. The fixed45/k sphere representation pays every spatial
    and angular derivative. No inward continuation or old C0 norm conversion
    is used. The physical supported trace norm is fixed in the exposed atlas.

11. The Gevrey slice has small C6 geometry but arbitrary reported finite
    M at positive rho. This resolves the R21-output/R39-small-input mismatch.
    A smaller new radius and larger new M reenter the predetermined UNION,
    not the original fixed-radius ball. Finite smooth caps outside U_l pay
    the auxiliary atlas; new collars are selected from the new positive l.

12. The same-order calculation fixes decay c before choosing r_h. The
    input trace is composed through actual Q before applying the COMPLETE
    DtN. Widths r_in,r_Lambda,r_ph,r_ref and C_G(r_h) are all retained.
    Neither an order-loss formula at equal orders nor a free regularity
    reset is used. The positive tensor added in the phase construction
    has zero phase-current divergence, as explicitly shown in P8.

13. Exact regraph formulas retain inverse projection and the Dg composition
    term. Their finite jet recursion asks for base order j+2 and control
    order j+1. The phase buffer, not an informal support assertion, is
    what makes its remote regraph contribution exactly zero. Every ordinary
    remote term still receives its extension and t_h^-2 charge.

14. New fields are solved on new physical domains; q is not transported as
    a scalar density. The normal factor is distinguished from the physical
    surface Jacobian. New support is x_D+(A_1), new mean is integral
    mu_ref rhat_next, and q_B+ comes from U_B+ independently.

15. The all-phase error retains N^(13/2), the mixed Taylor bound uses the
    actual weighted ordinary size, and theta is restricted to (0,1]. No
    inference from these conditional inequalities to target affordability
    or H is made. The true new target remains N51's obligation.

16. The finite-endpoint floor in accepted affc is compatible with this
    finite geometry theorem; it is not silently extrapolated to full-wall
    controls. No infinite fixed-housing exact-tail class is imposed. Positive
    first widths do not prove positive limiting widths or summability.

Priority for a whole mathematical read: P1.4-P1.10 (full-dimensional input
rectangle), P2.8 (already-frozen-scale alternative), P5.2-P5.7 (remote
weighted inverse), P7.1-P7.5 (all-source and finite remainder), and
P9.1-P9.6 (complete regraph and new slice), then P10.2 (actual sensitivity).

No native fact_submit, mathematical computation, subagent dispatch,
protected Goal action, model/account change or outward publication occurred.
No other worker's private local_memory was read. Frozen R21/R22/R39 files
were not edited; all new work is in the requested new packet.

<!-- END SELF_AUDIT.md -->

<!-- BEGIN CONSTANT_SELECTION_LEDGER.md -->

# R40 constant and selection ledger

AUTHOR_RESEARCH / UNVERIFIED. This ledger belongs to the whole S/P.
All inputs are selected before successful outputs. All complete physical
fields use the fixed coefficient-one plane and master X/Yplus.

| Order | Input/selection | Paid formula or margin | Scale dependence |
|---|---|---|---|
| 0 | Fixed k,d,p; master observer, support, weak sphere | 50-52/k, 46-54/k, full FF4 H²; support44/k, sphere45/k | None |
| 1 | Accepted finite path source and construction | fact affc6ad13adab66d, with be009/0344; all n² rows, same cavity and six knobs | n fixed before h |
| 2 | Baseline source chart constants | s=2pi/n, e=s³/k, lambda_min>=c s², r_s=kappa_s s³; (P1.8)-(P1.9) | Can be expensive in n; no cross-n bound |
| 3 | Two positive balancing coordinates | B_s inverse <=C, contraction <=1/4, |x|<=2C_xs²<1/8 | Finite source inputs only |
| 4 | Full-dimensional rectangle | tau in [-1/16,17/16], m-3 free strengths, two-real defect, six symmetric offsets | Curved image in raw strengths/A, not a successful-output set |
| 5 | Source widths eta_v,eta_xi,eta_A | (P1.5), (P1.10); C_src from explicit kernels, quotient rules, inverse4/3 and 1/(kg_0) | Positive; fixed before h in the joint-selection version |
| 6 | Broad enclosing strength/A box | Positivity and G>=g_0 I, A bounded; no all-box zero claim | Used for full transfer/geometry only |
| 7 | Complete six roots | |u_h|<=C_Ah³, ||(D_u Re Z)^-1||<=2||L_root^-1||; (P2.1) | Same branch for every parameter; roots not reselected per update |
| 8 | Actual same-root mass/field moduli | M_TV,e_mass,d_ap,Delta_b,Delta_G,e_c,E_plus,E_q,j in (P2.2)-(P2.7) | Uniform compact-parameter limits; no rate in h asserted |
| 9a | Joint initial h selection | All accepted R22 tolerances plus E_q,1 chart slack; Gram, radii, mouth reserves and t_h²/h² geometric test | One positive h_* selected BEFORE updates |
| 9b | Already frozen h alternative | Q_par(h) in (P2.8); transverse widths <=lambda_min r_s/[512(m+6)(1+Q_par)]; delta_tau=min(1/16,lambda_min r_s/[512(1+Q_par)]) | Keep h_* exactly; only independent parameter widths/padding shrink |
| 10 | Complete base maps and inverses | Radius velocity C_jh^(2-2j)|beta'|; flow partition recursion (P3.3); full root/moment inverse recursion (P3.4) | Large finite global Cj costs retained |
| 11 | Complete geometry | channel>=c h/k; reach>=c h²/k; base gap>=delta; protected local tube fixed | All legal topology from actual ambient maps |
| 12 | Ordinary height-to-ambient cost | Explicit normal extension and finite product/composition jets E_j(h;A_j) | Remote collar radius rho_h=c h²/(16k) gives real inverse powers of h |
| 13 | Complement and baseline physical lift constants | Q_0,W_0,L_0,T_0,M_0,g_0 from complete measure/receiver; R_0=2/(kg_0) | Independent of h on the compact base family |
| 14 | Preliminary weighted form ball | z=||V_L||_C1+t^-2||V_R||_C1; Q_0 C_F z<=1/4 | Remote allowance O(t²), local allowance fixed |
| 15 | Actual normalized matrix | exact Delta Z=Delta B(w,w0); Delta M<=C_M z; R_0 C_M z<=1/4 | C_M includes local LL_0 and remote WW_0, not two local factors remotely |
| 16 | Real physical Gram check | normalized far fields change <=C_FF z; choose (2F_0+C_FF z)C_FF z<=g_0/4 | All modes and cross terms |
| 17 | Final graph radius eta_0 | Further min of geometry/support/gap, outer inverse Neumann, and C_q eta_0<=lambda_min r_s/256 | All constants evaluated on preceding larger balls, so no circular smallness |
| 18 | Full versus restricted resolvent | full H1'->H1 <=C(1+t^-2); arbitrary global source ->Yplus/local <=C/t; supported local source <=C | Three different estimates, not identified |
| 19 | Actual q image and inverse | (P6.2); W_plus radius lambda_min r_s/8; sigma_q=7lambda_min/8 in Psi coordinates; coordinate conversion paid | Uniform positive margins; not a transported old q |
| 20 | Complete outer field | inverse<=2K_B; local finite elliptic induction on actual B graph | Smooth finite jets reported, no fabricated B Gevrey class |
| 21 | Local bounded slice | gamma>1; positive l,rho; finite M; separately supplied finite jets outside U_l | Uniformity on bounded slices, not compactness of an infinite-dimensional ball |
| 22 | Local factorial/source recurrence | (P6.3)-(P6.5), coefficients/ellipticity/forcing widths, actual local H1 entrance | All source orders; growth independent of entrance amplitude |
| 23 | Physical density and mean | mu_min=m_X²/L_q², mu_max=M_X²/sigma_q²; mu_ref from actual initial base at h_*; r=mu_ref rhat/mu | Same independent physical mean-zero profile format |
| 24 | Complete local DtN/observer kernels | exact housing plus full commutator-source correction (P7.1)-(P7.4); both source/output factorial factors | Uniform at bounded local inputs, with remote ball already paid |
| 25 | Finite physical symbol/remainder | Complete housing inverse/finite atlas; backward requests; retain R^40 Lambda_Cf; add full S_D | No global physical thin-wall Gevrey assumption |
| 26 | Actual phase tensor and finite phases | J, divergence-null K0, L_r J=V; lambda=1+2C_basis C_L M_r/gamma_basis; finite gaps | Chosen before frequency/epsilon |
| 27 | First-jet decay | c=(log2)/2[kappa_min/(2B_I)]^(1/gamma) | Fixed BEFORE measuring-width shrink |
| 28 | Same-order carrier width | r_h<=min(r_cap,Kappa^-1[Delta/(4gamma 2^(1/gamma)A_log)]^gamma) | Small r_h costs r_in,r_Lambda,r_ph and C_G(r_h) |
| 29 | Exact phase amplitude/finite jets | P_G in (P8.4), P_j in (P8.5); N=ceil((A_log log(1/epsilon))^gamma) | All cross terms; no equality-of-orders shortcut |
| 30 | Actual Taylor/phase errors | weighted C3; sqrt(lambda epsilon)N^(7/2)<=c_T; all three (10) terms including N^(13/2) | Remote raw first/second/third costs t^-2,t^-4,t^-6 plus extensions |
| 31 | Complete new reference graph | Exact Pi,H,F^-1 and Dg composition (P9.1)-(P9.4); R_L,6,R_R,6 | Base jets through8 and control jets through7 explicitly needed at order6 |
| 32 | Membership headroom | a+b_R+R_L,6+t^-2 R_R,6<eta_0; local/remote tubes and phase buffer paid | Pure local phase has R_R,6=0; full ordinary motion pays its remote cost |
| 33 | New local regularity slice | l/4, rho^+=min(rho,r_ref,r_a,r_ph,1)/2; M^+=max(1,M+C_ref U) | Positive first output only, no limiting width claim |
| 34 | New actual field/area/support | Solve actual original-plane problems; scalar q factor versus surface factor (P9.6); x^+(A_1), mu_ref rhat_next/mu^+ | No substitution of old q or fixed material support |
| 35 | Actual remote sensitivity test | v=L_root^-1 I, t² D_v U -> -H(A-ikG)^-1 c !=0 in X | Genuine raw tuning cost >=c_m t^-2, not optimal-target price necessity |
| 36 | Future actual-target affordability | epsilon=theta B(e), 0<theta<=1; (P10.4)-(P10.5), all geometry and local ordinary G costs | UNPROVED; belongs to N51/common consumer |

The joint-selection and fixed-h versions are distinct quantifiers. The first
produces one h-independent compact coordinate rectangle and one common
eventual h interval. The second proves inclusion at the literal previously
chosen h by paying Q_par(h) in the extra coordinate widths. Neither changes
h during an update. Neither identifies the next source width with the
price lane's input width, or compares the actual residual with its cost.

At all three specified R22 states, g_D=g_B=0. Their local regularity costs
are zero in the geometric reference charts, at every declared positive
radius on the fixed source core. The actual q, kernel and area costs are
not zero; they are the paid values in rows 19-25. The channel-path velocity
is also identically zero on the protected exposed patch, but its remote
costs are the full rows 10-12. It is not reclassified as a cheap phase step.

<!-- END CONSTANT_SELECTION_LEDGER.md -->

<!-- BEGIN SOURCE_READINGS.md -->

# R40 source reading and correctness scope

TASK.md was read first and again during the final audit. Its SHA256 at
the audit was 297f9cdcfe4198541679165335a6adcff0c0e4f3ef370a559651b983c21c4762.
The requested no-fact-submit instruction and sole gate owned by r2a were
obeyed. No helper or other actor was created.

Indexed global-memory recall retrieved whole author objects R22
a49311ab90df2291 and R21 2faab954466567e5. Their exact evidence was saved
under sources/R22_GM.md and sources/R21_GM.md. Relevant source/path/root,
geometry, same-order carrier and exact regraph sections were read, along
with their statements and scope audits. These are awareness, not bricks.

Own R39 S, proof P1-P8 and phase formulas P9, constant ledger, interface
snapshot and complete natural report 20261022T194917Z were read. Its frozen
S/P hashes remain 2f0c82763a97628787b0167702e720617936d60dd2f12c6e8b358c47a85bf4f8
and 47e1456ec6162a83841c23e3a2da11c61337e87bafc20419bfd957b55b0b1d4f.
The R22 natural report 20261022T201137Z was read in the explicitly requested
shared worker-report location; no other worker private memory was accessed.

Fresh native fact_get calls confirmed the statements of:

- be009316fe50f7a8: actual finite cavity/channel construction, complete
  complement, six roots and full transmission. Its P4 and P7 holomorphic
  trace estimate were reread from the existing bound source copies.
- 0344a2af43a272ae: actual exposed conormal zero construction and complete
  off-diagonal kernel/source ingredients, at its fixed-design scope.
- edd0edcc980e8fcc: physical local two-factor mechanism, used only at its
  actual full-source/prebranch scope; not an arbitrary remote estimate.
- aa9b6ba2ea9d515f: actual independent Gevrey response, local factorial
  calculus, finite full DtN machinery and complete three-term response.
  The new family entrance and same-order absorption are proved here.
- 9c6765dbbdd8695f: full outgoing inverse/kernels and actual finite-order
  local shape regularity, normal transformation and geometric continuity.
- edce6d1507222d53: full outgoing/shape identities and normalization;
  no shortened angular or free-source interpretation is used.

During the final interface read, native acceptance of the R22/R23 whole
object was announced. Fresh native fact_get with proof retrieved
affc6ad13adab66d. Its complete statement and carrying P6 passage were
read, and the entire native S/P saved under sources/affc6ad13adab66d/.
The source formulas and same-root inputs agree with the frozen source
recipe used here; the accepted statement supplies precise norm, cavity,
rounding, tuning and weak-form definitions. It is now the direct accepted
path predecessor. P1-P3 keep constructive formula detail to specify our
new rectangle and weighted extension, not to claim the path as new work.
The final novelty search for a remote tuning derivative/full-wall compact
response returned the existing accepted local and seed facts, no matching
accepted family extension or actual t^-2 response theorem.

The COMPLETE named activation advice files were read:
R39_UNIFORM_RESPONSE_WHOLE_ADVICE.md (no substantive scoped gap found),
R21_REENTRY_WHOLE_ADVICE.md (theta correction), and the newly integrated
ACTUAL_REENTRY_INTERFACE_ADVICE.md. The latter's seven interface points
are addressed by the curved admissible rectangle, higher-jet caps,
off-root convention, distinct uniformities, fixed-h alternative, same
physical source/observer norms, and finite first-reentry scope.
Advice is not a predecessor. Frozen advice/author files were not edited.

The latest shared INTERFACE was read through its 04:24UTC acceptance
entry. It leaves the exact target, master norms and N51 task unchanged.
Indexed memory also showed the new R24 finite-controller author branch;
that separate controller/eligibility result is neither duplicated nor
used in this packet. No universal invariant-update obligation is imposed.

Applied procedures: query-memory; obtain-immediate-conclusions for the
weighted Schur split; direct-proving for the full family chain;
construct-counterexamples for unweighted full-wall response. No external
literature theorem was needed beyond the native verified fact sources,
and no new external reference is claimed. No mathematical computation
was run; file/hash/evidence checks are bookkeeping only.

<!-- END SOURCE_READINGS.md -->


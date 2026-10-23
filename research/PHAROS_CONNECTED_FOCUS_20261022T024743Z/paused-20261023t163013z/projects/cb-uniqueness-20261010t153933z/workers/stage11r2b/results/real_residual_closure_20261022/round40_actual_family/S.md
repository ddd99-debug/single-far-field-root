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

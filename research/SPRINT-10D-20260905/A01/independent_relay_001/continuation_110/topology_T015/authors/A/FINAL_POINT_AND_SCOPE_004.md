# A / final sufficient point, normal restriction and topology check

AUTHOR_RESEARCH, append-only final qualification of002–003. This file completes the prospective selection and fixes its constants before author closeout. It introduces no new branch. Original S0=s*/4 remains unmodified and unverified for C109's new far threshold. The actual selected earlier point below is only APPLICATION_TO_OLD_LOCAL_STATE. Model request gpt-6-astra/ultra; backend UNKNOWN; NATIVE_MEMORY_UNAVAILABLE.

## 1. Larger normal pair first, then strict restriction

Keep002's Hret=(Hinfty+Dbar)/2, Delta=Hret-Dbar, sigma=Delta/8, rho=Delta/4. There is no need to restrict sigma to an unspecified historical preferred interval: the exact old Hilbert completion covers EVERY positive sigma, with uniform constants on each fixed compact positive interval, as checked below. Normal restriction uses the larger original C105 pair before any optional high inversion at this sigma.

From C105 U4/U5 and PartIV on the existing retained E_Hinfty domain, the actual normal coefficients are bounded at the outer width Hinfty and the inner width Hinfty-D(s), with the indicated polynomial orders. Choose the FIXED smaller pair

    beta_plus=Dbar+7Delta/8 < Hret < Hinfty,
    alpha_plus=3Delta/4,

and restrict only after requiring |D(s)-Dbar|<Delta/8. Indeed beta_plus-D(s)>=3Delta/4 and the existing inner width is larger still. The reciprocal series for b_R-alpha and the same inner estimate for a_R-gamma are then used on these smaller fixed spaces. No new forward inverse is inferred from this restriction.

For the Laurent statement take the common normal domains

    alpha_L=Delta/2, beta_L=Dbar+3Delta/4.

Then beta_L-D(s)-alpha_L>Delta/8. This is normal-and-reciprocal analyticity, not just geometric annulus inclusion. The U4/U5 convergence supplies b_R^-1 on beta_plus; its restriction to beta_L has an additional Delta/8 reserve. The inner normal restriction from alpha_plus to alpha_L has Delta/4 reserve. Constants C_a,C_b below are chosen at alpha_plus,beta_plus, so all smaller domains inherit the same margins. The shifted argument w/Q in C's formula is inside the same fixed outer reciprocal domain. C's Laurent proof needs only a_R not identically zero, but the stronger reciprocal margin is also available here.

Centering is exactly Phi^c=Phi-z, z=tZ from C105 PartIX. M,J and their derivatives are unchanged because the constant cancels in divided differences and differentiation. In every estimate replace the map factor C_Phi by C_*=C_Phi+C_z. The actual normal coefficients ALSO contain exp(-iz) and the actual shifted incidence q_z; these are included in C_a,C_b. No coordinate operation creates a state or parameter-region increment.

## 2. Optional old high inverse on this exact compact width interval

Fix J_sigma=[sigma/2,2sigma]. In the complete embedded C095 proof, an:hilbert-inverse conjugates the full tail by exp(tau n)(n+1)^(-1/4). Forward shifts have exponentially nonincreasing weights, backward shifts carry at most exp(3tau) times superfactorially small coefficients. Uniformly for tau in J_sigma and u in the compact source interval, one sufficiently late FULL tail has off-diagonal row sum<.1 and column sum<1.2. Its Hilbert norm is <sqrt(.12)<1/2. The bounded full solution from the existing complete seed inverse agrees with the weighted tail solution by uniqueness, retaining finite-to-tail and tail-to-head terms. This proves the high inverse, not merely an l-infinity inference. Its finite certificate and all-degree estimates are inherited at their frozen scope, not recomputed here.

Define the actual finite constant

    M_J=sup_(tau in J_sigma,lambda in K_lambda)
                       ||B_seed(lambda)^-1||_A_tau^p < infinity.

C105 U8–U10, followed by its exact row identification, gives the COMPLETE actual high-operator estimate in these fixed identified spaces

    sup_(tau in J_sigma)||B_S(t,lambda)-B_seed(lambda)|| <= C_BJ t.

C_BJ is the supremum of the actual t derivative of this composite on the fixed compact box; equivalently it is the full product estimate's fixed constant times the already bounded geometry/source perturbation per t. It includes the centered phase, Q-dependent normalization, exact shifted rows, both reflected fields and every infinite tail term. It is not reset to a favorable number. Requiring M_J C_BJ t<=1/4 yields

    ||B_S^-1||<=4M_J/3

throughout that compact width interval. This is an early-point application of the OLD high inverse. The low rows, weighted constant and permitted u/chi core remain unsolved off the known arc. No Q_j rate is made legal by the analytical augmented-section proof.

## 3. Explicit minimum threshold

Choose K and K+ as in002, with an old compact arc segment theta([0,s_c]) inside K's interior. Let tau_K>0 be the t-radius of its box. Define all constants on these fixed sets, at the fixed widths above, once. For any nonnegative C write C^+=1+C, only to avoid division by zero. Keep the separate reference inverse norms K_A*,K_B* and perturbation constants C_form,A,C_form,B from002.

Let C_rad bound the actual two centered radial-wall displacements divided by t in C2, C_Q bound |Q-qbar|/t, and C_D=2C_Q/qbar. Let C_z bound |z|/t. The first two physical radial comparison radii are a_seed,b_seed. Put gap_*=b_seed-a_seed>0. Choose fixed cutoff functions for the two radial graph maps with support separated from0 and the outer sphere, and let C_cut be the larger radial derivative norm. Let j_*>0 be their fixed small C2 chart margin, for instance chosen below both min(a_seed,b_seed)/16 and 1/[8(1+C_cut)] after the chart units are fixed. These constants are fixed before t is chosen.

For the actual source representation choose a fixed eta_src>0 inside the proven old radial analytic width and a fixed A_src>a_seed close enough that R_conv=A_src exp(-eta_src)<a_seed. Set R_gen=(R_conv+a_seed)/2 and src_*=a_seed-R_gen>0. C105's embedded an:source proof supplies a fixed radial-graph smallness allowance eps_src>0 at those particular source widths; let C_srcgeom bound the actual graph perturbation per t in its required complex norm. The entire source compact can be enlarged once to contain |x|<=2A_src exp(eta_src) and002's lens images. Its analytic norms remain finite. No source is exposed or newly added.

At outer width beta_plus set C_b for ||b_R-alpha||_sup<=C_b t, C_a at alpha_plus for ||a_R-gamma||_sup<=C_a t, and C_J for ||j_B-b_seed^2||_sup<=C_J t. For t<=1, define

    C_W=4pi[(b_seed^2+C_J) C_b+|alpha| C_J],
    W_*=4pi alpha b_seed^2 !=0,
    C_L=(pi/2)exp(Hret).

The following single explicit minimum is sufficient:

    T_budget = min{
      tau_K/2, 1/2,
      qbar/(4 C_Q^+), (1-qbar)/(4 C_Q^+),
      Delta/(16 C_D^+),
      b_seed/(16 C_L C_*^+),
      |gamma|/(8 C_a^+), |alpha|/(8 C_b^+),
      |W_*|/(4 C_W^+),
      1/[4 (1+K_A*) C_form,A^+],
      1/[4 (1+K_B*) C_form,B^+],
      1/[4 (1+M_J) C_BJ^+],
      a_seed/(8 C_rad^+), gap_*/(16 C_rad^+),
      src_*/[8(C_rad^++C_z^+)],
      j_*/(4 C_rad^+), eps_src/(4 C_srcgeom^+)
    } > 0.

The use of C^+ only makes the conditions stronger. Each entry has its declared norm/coordinate units. The forward and high inverse thresholds contain their ACTUAL fixed constants. None is a freely assigned radius. If an extra old parameter or source compact has been fixed, its pre-existing positive distance divided by the corresponding actual derivative bound is included in the same minimum, rather than presumed satisfied.

Take s_Taylor>0 within the fixed old arc on which t(s)<=3kappa s^m/2 and t_s>0. Let s_lambda>0 ensure theta([0,s_lambda]) is in K; both exist by the fully read C105 arc/common-domain proof. Put

    s_limit=min{s*/4,s_c,s_Taylor,s_lambda,
                         (T_budget/(3kappa))^(1/m)}.
    N=min{n integer>=2: 2s_c 2^-n <= s_limit},
    s_base=s_c 2^-N, S_base=S_C105(s_base).

This finalizes002's prospective dyadic selection with an explicit sufficient t threshold. All points 0<s<=2s_base satisfy t(s)<=T_budget/2 and all margins strictly. The original s* and original S0 are not redefined. The minimum defines an actual positive point existentially, without a decimal coordinate, root solver, simple-root premise or new interval certificate. B/C should use THIS selection and the fixed alpha_L,beta_L domains when identifying the shared state.

## 4. Explicit topology proof, uniformly for every real level

The strengthened map threshold implies on Kret both |psi|/(b_seed|w|)<1/8 and |psi'|/b_seed<1/8, with psi=Phi^c-b_seed w. For real r in the complete level range, Phi^c(r exp(i theta)) is nonzero and

    |w(Phi^c)'/Phi^c-1| <= (r|psi'|+|psi|)/|Phi^c| <2/7.

Thus the derivative of its polar angle with respect to theta is Re(w(Phi^c)'/Phi^c)>5/7. The polar angle runs from0 to pi, the poles have the proper signs, and the meridian is a positive radial graph. The same inequality and compact-level derivative bounds give a uniform small C2 radial graph over radius b_seed r. The two main centered walls have radii R_i(omega)=r_i*+zeta_i(omega), with r_A*=a_seed,r_B*=b_seed, and ||zeta_i||_C2<=C_rad t.

For each i choose the already fixed cutoff chi_i(r), equal1 near r_i*, zero near0 and outside a slightly larger collar, and define

    Psi_i(r omega)=[r+chi_i(r)zeta_i(omega)]omega.

For t<=T_budget, 1+chi_i'(r)zeta_i(omega)>1/2. The radial factor stays positive away from0, equals r near0, and is the identity beyond its collar. On each ray this is a strictly increasing bijection, with angle unchanged. Its inverse and derivative are smooth, so it is an ambient diffeomorphism carrying the reference ball to the actual material. This directly proves simple connectedness, connected full boundary, and connected full exterior for both materials. It also supplies the separate fixed-domain charts used for F_A and F_B. The same construction works uniformly for the continuum of other real lens levels using their compact radial chart bounds.

The actual two-wall gap is at least gap_*-2C_rad t>0. The generating ball's relative clearance is positive by the explicit source entry of T_budget. The common translation does not change nesting or distances. The global conformal injectivity and positive level normal speed from002 additionally show all intermediate/far real levels are ordered outward and fluid; the radial diffeomorphism proof supplies topology without appealing to an unstated sphere-bounds-ball theorem.

## 5. Nonlinear budget scope and final boundary

003 is the completed downstream test. Its fixed-lens coefficient necessity and actual-geometry high Laurent sequence test an operator implication only; that sequence is not claimed source-compatible. Its polynomial shrinking-width schedule is conditional on complete permitted-real residual solves at the paid widths. It does not create iterates, enlarge OLD SECTION, give a new zero state, or prove nonexistence. Constants in a nonlinear convergence majorant would also require the whole real high/core response, full curvature/transport/area terms and all second/higher source constraints. No upper forward estimate supplies those missing quantities.

No further branch or local variant is pursued. First open arrow: a controlled actual permitted-real solution of the complete nonlinear residual/core loads transverse to the known C105 arc, on a protected region beyond what OLD SECTION already supplies. This is missing evidence, not a false physical claim. No new carrying result is submitted for review or verify_proof_service.

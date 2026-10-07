# Critical bright resonances: radiation control and a real-linear moment bridge

AUTHOR CANDIDATE UNVERIFIED. Date: 2026-09-09.
This is a new bounded original-route subtask. No native request, recursive worker, installation, or modification of earlier frozen files was made. The actual incident field remains the coefficient-one plane wave. The real-linear transformation below is used only to test the two real zero equations of that physical field.

## 1. Complete scoped theorem and dependencies

Use the two equal geodesic disk windows and the notation of the complete synchronous-pole theorem. Thus k>0 and d are fixed, beta is the second positive j_1 zero, alpha is its first, R_*=beta/k, r_*=alpha/k, and omega_1,omega_2 are fixed nonparallel directions. Set

    q = omega_1 dot omega_2 in (-1,1),
    C_* = 3/(4 pi R_*^2),
    g_i = g_(R_*)(R_* omega_i),
    Im(conjugate(g_1) g_2) != 0.

The two windows have common physical geodesic radius epsilon. Let U_epsilon be the exact finite-energy Dirichlet-screen total field with the prescribed incident plane wave. Suppose

    (R_epsilon-R_*)/epsilon^3 -> s_*,
    s_* in { -kappa C_*(1+q), -kappa C_*(1-q) }.             (1.1)

Then there exist h>0 and epsilon_0>0 with

    0 < r_*-h < r_*+h < R_*

such that, for every 0<epsilon<epsilon_0, a direction theta_epsilon has

    U_epsilon(r theta_epsilon) != 0
    for all r in [r_*-h,r_*+h].                            (1.2)

Consequently no nonempty open whole-zero-boundary domain Omega of U_epsilon can satisfy

    B_(r_*-h) subset Omega,
    closure(Omega) subset B_(r_*+h).                       (1.3)

The theorem includes q=0, when both leading bright shifts coincide. No boundedness of the effective vector t_epsilon, no nonalignment assumption on its component phases, and no finer detuning expansion are imposed. The conclusion concerns all sufficiently small epsilon in the stated family. The selected direction may depend on epsilon; h does not.

For each fixed epsilon the same exclusion passes to sufficiently thin smooth physical thickenings, with thickness chosen last, using the full fixed-screen convergence theorem. That imported thickening theorem must be included with any submission claiming the physical-thickening consequence.

The other dependencies to be supplied in full are the synchronous pole-removed screen formulation and its uniform aperture moment/radiation facts, and the complete finite-jet phase classification for the regular spherical transfer. The latter is used for arbitrary finite jet order. No previous PASS label substitutes for these inputs. Sections below prove the additional bridge, including its phase-aligned branch.

## 2. Exact bright denominators and their imaginary scale

Write

    p_+ = (omega_1+omega_2)/sqrt(2(1+q)),
    p_- = (omega_1-omega_2)/sqrt(2(1-q)),
    n   = (omega_1 cross omega_2)/|omega_1 cross omega_2|,
    P   = span(p_+,p_-).

These vectors form a real orthonormal basis. The exact regular inverse is S=A_R^(-1) on the aperture space, and

    M = E_R^* S E_R,    b = E_R^* S g_R,
    (sigma_R I+M)t=b,   E_R^* h=sigma_R t,
    h=S(g_R-E_R t),
    sigma_R=(R-R_*)+O((R-R_*)^2).                          (2.1)

Reflection in P fixes both windows, makes the n basis load odd, and makes the two planar loads even. Reflection in the plane perpendicular to p_- swaps the two windows and makes p_- odd, while p_+ and n are even. Both preserve A_R and its restricted inverse: the underlying spherical multipliers are invariant under the full orthogonal group. These two parities make M exactly diagonal in the basis p_+,p_-,n, at every R and epsilon under consideration.

Put e_±^R=E_R p_± and

    d_± = sqrt(C_*) sqrt((1±q)/2).

The center values of e_+ tend to (d_+,d_+); those of e_- tend to (d_-,-d_-). The uniform aperture moments give

    M_±±/epsilon^3 -> kappa C_*(1±q),
    b_±/epsilon^3  -> kappa d_±(g_1±g_2).                  (2.2)

Both limiting numerators are nonzero. Otherwise g_1=±g_2, contradicting the assumed nonzero imaginary cross product.

Let J_R=Im T_ext,R, using its real smooth physical-surface kernel. Its spherical multipliers are

    j_l^rad(R) = 1/[k R^2 |h_l^(1)(kR)|^2] > 0.            (2.3)

The exact variational identity gives

    Im M_±± = <J_R S e_±^R, S e_±^R>.

The measures epsilon^-3 S e_±^R dS converge to kappa d_±(delta_(q_1)±delta_(q_2)), with bounded total variation. Write

    J_0 = J_(R_*)(R_*omega_1,R_*omega_1),
    J_12= J_(R_*)(R_*omega_1,R_*omega_2).

Then

    Im M_±± / epsilon^6 -> gamma_±,
    gamma_± = kappa^2 C_*(1±q)(J_0±J_12) > 0.             (2.4)

The two-point J matrix is positive definite because all harmonic weights are positive and a nonzero finite atomic distribution has a nonzero harmonic coefficient. Its diagonal entries agree by spherical symmetry, so J_0±J_12>0. Since sigma_R is real, (2.4) is also the actual imaginary part of each exact bright denominator sigma_R+M_±±. It is not an estimate of an unspecified real pole shift.

At a critical sign in (1.1), (sigma_R+M_±±)/epsilon^3 ->0, while b_±/epsilon^3 tends to a nonzero number. Hence that exact component |t_±| tends to infinity. If q=0, this holds for both signs. Also

    |t_±| <= |b_±|/Im M_±± <= C epsilon^-3.                (2.5)

The normal component is harmless on this nonzero detuning scale. The n basis load is O(epsilon) on the windows. The regular inverse estimates give ||S e_n||_1=O(epsilon^4), and hence M_nn=O(epsilon^5). Directly, b_n=integral e_n Sg_R is O(epsilon^4). Since sigma_R/epsilon^3 -> s_*<0, the exact n block gives t_n=O(epsilon). The stronger O(epsilon^2) estimate from odd-load moments is not needed here.

We have therefore proved, uniformly along the critical family,

    |t| <= C epsilon^-3,    |t_P| -> infinity,    t_n ->0.  (2.6)

## 3. Finite exterior forcing and a real coercive operator

Write

    A_R = C_R - i J_R,
    C_R = Re A_R.

C_R has real spherical multipliers. The same small-support estimate as for A_R gives uniform real coercivity, since its quadratic form is precisely Re <A_R h,h>. Also C_R-B_0,R is uniformly L2 bounded. Its inverse S_C on the same aperture space is a real operator.

The standard coercivity calculation gives, for a bounded load f on the windows,

    ||S f||_1 <= C epsilon^3 ||f||_infinity,
    q_0(S f) <= C epsilon^3 ||f||_infinity^2,              (3.1)

and the same estimates hold for S_C. Apply these to h=S(g_R-E_Rt), using (2.6):

    ||h||_1 <= C.                                        (3.2)

Every fixed derivative of J_R h on the whole sphere is uniformly bounded, because J_R has a jointly smooth kernel and its derivatives are bounded for R in a fixed interval around R_*. In fact the kernels are real analytic, with harmonic coefficients decaying faster than every exponential. This is the finite smooth exterior forcing bound needed below; the energy norm of h itself need not remain bounded.

For each epsilon, choose one of p_+,p_- whose component of t has greatest modulus. Denote its index by p, set

    T_epsilon=|t_p| -> infinity,
    eta_epsilon=conjugate(t_p)/|t_p|,
    t^R=Re(eta_epsilon t),    t^I=Im(eta_epsilon t),
    h^R=Re(eta_epsilon h),    h^I=Im(eta_epsilon h).

Thus t_p^R/T_epsilon=1 and t_p^I=0 exactly. The index p has two possible values and can be fixed after taking a subsequence. The vectors t^R/T_epsilon are bounded, and every limit a lies in P with a_p=1.

Separating the exact equation C_R h=g_R-E_Rt+iJ_Rh into real and imaginary parts after this phase rotation gives

    C_R h^R=Re(eta g_R)-E_R t^R-J_R h^I,
    C_R h^I=Im(eta g_R)-E_R t^I+J_R h^R.                  (3.3)

These are identities of the actual physical trace, not a change of incident wave. By (3.2), both radiation terms are uniformly smooth and bounded.

Since the first smooth forcing in the real equation is O(1), division by T_epsilon and the usual real-operator aperture moment limit show that, along a subsequence with t^R/T_epsilon -> a,

    nu_epsilon^R := h^R dS/(epsilon^3 T_epsilon)
        -> mu_R = -kappa sum_i E_*(omega_i)a delta_(omega_i)    (3.4)

on the unit sphere. The measures on the left have uniformly bounded total variation. Here and below the physical surface measure is pulled back to the fixed unit-sphere source coordinates.

The real atomic distribution mu_R is nonzero. V^T is injective on the real plane P, and a is a nonzero vector in that plane. At every source where its atomic coefficient is nonzero, the real degree-one function E_*a is also nonzero.

## 4. A parity lemma for the incident forcing

The following lemma prevents the subleading imaginary load from disappearing into a radiation correction.

**Lemma 4.1.** Let beta=kR_* and let J_*^u denote the outgoing imaginary DtN as a unit-sphere multiplier with the positive eigenvalues (2.3). For every unit complex eta, every distribution nu on S^2, and every degree-one function Z,

    Im(eta g_*) + J_*^u nu != Z                            (4.1)

as distributions. The same conclusion holds after any fixed nonzero real scalar is inserted in front of J_*^u. In particular it holds for radiation corrections produced by finite measures.

**Proof.** Align the spherical polar axis with d. The exact closed-sphere normal derivative has the Legendre expansion

    g_*(theta)=sum_(l>=0) (2l+1) [-i i^l k/(beta^2 h_l^(1)(beta))]
                                      P_l(d dot theta).   (4.2)

This follows by differentiating the exact closed-sphere solution and using j_l h_l' - j_l' h_l=i/beta^2. For l>=2, equation (4.1) would prescribe the l block of nu after division by j_l^rad=k/[beta^2|h_l|^2]. Apart from a fixed nonzero real scalar, its coefficient is

    (2l+1) Im[-i eta i^l conjugate(h_l^(1)(beta))].         (4.3)

Write h_l=j_l+i y_l, both j_l,y_l real. On even l, the absolute real part of -i eta i^l is |Im eta|; on odd l it is |Re eta|. At least one of these two numbers is at least 1/sqrt(2). On that parity subsequence, fixed-argument asymptotics give

    |Im[-i eta i^l conjugate(h_l)]| >= c |y_l(beta)|,
    |y_l(beta)| ~ (2l-1)!! beta^(-l-1).                    (4.4)

The j_l term is negligible compared with y_l. The L2 norm of the prescribed harmonic block is consequently bounded below by c sqrt(l)|y_l(beta)|, since ||P_l||_2^2=4pi/(2l+1). This grows faster than every power of l. Harmonic blocks of a distribution on the compact sphere have at most polynomial growth. This contradiction proves the lemma. The degree-one right side affects none of these large degrees. QED.

The physical-surface J kernel introduces R_*^-2 when acting on unit-sphere measure distributions. That factor is absorbed by the last sentence of the lemma. Both g_* and J_*nu for a finite measure are real analytic; the coefficient estimates just used give uniform analyticity on compact parameter sets.

## 5. Normalize the imaginary load without assuming its size

Let

    D_epsilon=max(1,|t^I|),
    fbar_epsilon=
      [Im(eta g_R)-E_R t^I+J_R h^R]/D_epsilon.             (5.1)

The exact imaginary trace is

    h^I = D_epsilon S_C fbar_epsilon.

The fbar_epsilon have uniformly bounded derivatives of every fixed order. To identify all possible smooth limits, take subsequences with

    D_epsilon^-1 -> d_0 in [0,1],
    t^I/D_epsilon -> b_0,
    eta_epsilon -> eta_0,
    h^R dS -> nu

weakly as finite real measures. Such subsequences exist by (3.2); their source measures are supported at the two limiting centers. Smooth-kernel convergence gives

    fbar_epsilon -> fbar_0
      = d_0[Im(eta_0 g_*)+J_*nu]-E_*b_0                 (5.2)

in every fixed smooth norm. If d_0=0, then |b_0|=1 by the definition of D_epsilon, so fbar_0=-E_*b_0 is a nonzero degree-one function. If d_0>0, its identical vanishing would contradict Lemma 4.1. Thus every cluster limit is nonzero and real analytic.

This is a compact family of smooth limits. At either fixed center, an analytic nonzero function has some nonzero finite jet. A finite-cover/contradiction argument therefore supplies a single J and c>0 such that, for every sufficiently small epsilon, the largest Taylor coefficient of fbar_epsilon of order at most J at the two centers has magnitude at least c. The physical geodesic coordinate frames are fixed; their dependence on R is smooth. All higher fixed derivatives stay bounded. This conclusion also follows by assuming its failure, taking an epsilon sequence whose first n jets tend to zero, and obtaining a nonzero analytic limit with all jets zero at a center.

Write these physical Taylor coefficients as c_(epsilon,i,alpha), and set

    L_epsilon=max_(i,|alpha|<=J)
                    epsilon^|alpha| |c_(epsilon,i,alpha)|.

Then L_epsilon >= c epsilon^J>0. In rescaled physical disk coordinates y,

    fbar_epsilon(Theta_(epsilon,i)(y))/L_epsilon
       =sum_(|alpha|<=J) p_(epsilon,i,alpha)y^alpha+o(1),
    p_(epsilon,i,alpha)=epsilon^|alpha|c_(epsilon,i,alpha)/L_epsilon.
                                                               (5.3)

The error is O(epsilon) in every fixed smooth norm, and the coefficient vector is bounded with maximum magnitude one. Every subsequence has a further limit consisting of a nonzero pair of real polynomials P_i of degree at most J.

## 6. Real disk inversion and a nonzero imaginary finite jet

On window i put

    H_(epsilon,i)(y)
       = h^I(R Theta_(epsilon,i)(y))
                           /(epsilon D_epsilon L_epsilon).

Uniform coercivity gives bounded supported H^(1/2) norms for this pair. The rescaled principal form for C_R converges to 2|D|. Its uniformly L2-bounded remainder has relative size O(epsilon), independently of the sizes of D_epsilon and L_epsilon. The local metric and distant-window errors are the same as for the regular complex operator. Hence along a subsequence

    H_(epsilon,i) weakly -> H_i,
    2|D| H_i=P_i on the unit disk, H_i=0 off the disk.     (6.1)

The functions H_i are real. At least one of their polynomial moments of degree at most J is nonzero. Otherwise sum_i integral H_i P_i would be zero, although (6.1) makes it the strictly positive energy of the nonzero pair. Compactness of normalized polynomial coefficients makes this moment lower bound uniform.

Use the exact area Jacobian j_(epsilon,i), and define

    m_(epsilon,i,alpha)=integral y^alpha H_(epsilon,i)(y)
                                      j_(epsilon,i)(y) dy,
    N_epsilon=max_(i,|alpha|<=J)
                 epsilon^|alpha| |m_(epsilon,i,alpha)|/alpha!,
    zeta_epsilon=epsilon^3 D_epsilon L_epsilon N_epsilon>0.

The unweighted moments and L1 norms are bounded, while N_epsilon>=c' epsilon^J. Taylor expansion of a unit-sphere smooth test psi gives

    nu_epsilon^I[psi]
       :=zeta_epsilon^-1 integral h^I(R theta)psi(theta)dS_R
        =sum_(i,|alpha|<=J)
          [epsilon^|alpha|m_(epsilon,i,alpha)/(alpha!N_epsilon)]
                                     D_(i,R)^alpha psi(omega_i)
          +O(epsilon)||psi||_(C^(J+1)).                   (6.2)

The coefficient vector has maximum magnitude exactly one. The derivative evaluation functionals at the two distinct points form a linearly independent finite jet basis and depend continuously on R. Thus nu_epsilon^I is uniformly bounded in (C^(J+1))*, and every subsequence has a further limit mu_I which is a NONZERO real finite jet distribution of order at most J. Its normalized coefficients belong to a compact set separated from zero. No total-variation bound for nu_epsilon^I is used.

For completeness, the remainder in (6.2) is bounded by C epsilon^(J+1)/N_epsilon, hence by C epsilon. The multiplicative factors D_epsilon and L_epsilon cancel exactly before this estimate. Weak disk convergence gives moment convergence, and the exact Jacobians tend to one; these justify every step of the second normalization.

## 7. Exact compatibility controls the imaginary resonant coefficient

The exact aperture identity E_R^*h=sigma_R t is real-linear after the phase rotation. Therefore

    E_R^* h^I=sigma_R t^I.

Since sigma_R/epsilon^3 -> s_* !=0, (6.2) implies that

    z_epsilon := epsilon^3 t^I/zeta_epsilon
         = (epsilon^3/sigma_R) nu_epsilon^I[E_R]            (7.1)

is bounded. Along a subsequence it has a real limit z. The selected component satisfies (z_epsilon)_p=0 exactly, hence z_p=0. Meanwhile

    a_epsilon=t^R/T_epsilon -> a in P,   a_p=1.            (7.2)

Thus if z!=0, the two real vectors a and z are linearly independent. No assumption about the relative phases of the two original bright components is needed. A possibly tiny imaginary load has been normalized at its own actual moment scale, and its resonant amplitude is bounded by an exact matching identity at that same scale.

## 8. A zero-preserving real-linear transformation

Let U^R=Re(eta U) and U^I=Im(eta U), and define

    F_epsilon=U^R/T_epsilon+i epsilon^3 U^I/zeta_epsilon.

For each fixed epsilon this is an invertible real-linear transformation of the two real components of U. Thus F_epsilon(x)=0 if and only if U_epsilon(x)=0. It is not asserted to be a new physical field with the original incident normalization.

The exact interior formula and the reality of the regular interior Poisson kernel give

    F_epsilon(r theta)
       =j_1(kr) Y_epsilon(theta)+epsilon^3 W_epsilon(r theta),
    Y_epsilon=E_R(a_epsilon+i z_epsilon)/[k j_1'(kR)],
    W_epsilon=P_R^reg(nu_epsilon^R+i nu_epsilon^I).         (8.1)

Here P_R^reg acts on the normalized source distributions through its physical-area kernel. The nu^R measures have bounded total variation by (3.4), and nu^I have the dual bound (6.2). The kernel and its derivatives converge in mixed C_x^m C_source^(J+1) norms on each fixed compact inner ball. Hence, along every selected joint subsequence,

    W_epsilon -> W_0 in every fixed C^m inner norm,
    Y_epsilon -> Y_0=E_*(a+i z)/[k j_1'(beta)].             (8.2)

At r=r_*,

    W_0(r_*theta)=R_*^-2 T(mu_R+i mu_I)(theta),
    T_1=0,   T_l=j_l(alpha)/j_l(beta) for l!=1.             (8.3)

The factor R_*^-2 converts the physical-area source convention to the unit-sphere multiplier convention. All other angular denominators are nonzero, and the large-degree adjacent multiplier ratios tend to alpha/beta and beta/alpha, as required by the finite-jet classification.

## 9. Both rank-two and phase-aligned limits have a nonzero residual

We prove for EVERY possible joint limit that

    Im(conjugate(Y_0) T(mu_R+i mu_I)) is not identically zero.   (9.1)

First suppose z!=0. By (7.2), a and z are independent, so the complete finite-jet phase classification applies to Y_0. If (9.1) failed, the distribution mu_R+i mu_I would have to be supported at the two zeros of Y_0, with the classified polar-jet form.

But mu_R has a nonzero atom at at least one source where E_*a is nonzero, by (3.4). At that source Y_0 is nonzero as well. The imaginary real distribution i mu_I cannot cancel its nonzero real atomic part. Thus the complex source has a nonzero part away from the zeros of Y_0, contradicting the classification. This argument allows another source to be at a polar zero; it does not incorrectly require every source to avoid the zero set.

Now suppose z=0. The limiting degree-one function Y_0 is real and nonzero. The residual in (9.1) is then simply

    Y_0 T mu_I.

It cannot vanish identically. If it did, T mu_I would vanish on the dense open set where Y_0!=0, and then everywhere by continuity. Since T_l is nonzero for all sufficiently large l, a distribution in its kernel is a finite spherical-harmonic sum and is smooth. A smooth distribution supported on a finite set is zero, contradicting the nonzero mu_I obtained in section 6.

This second argument treats the fully phase-aligned limit explicitly. It is the retained subleading imaginary forcing, certified by the parity lemma and moment normalization, that prevents the rank-one limit from losing the second zero equation.

## 10. One fixed annulus and the physical ray obstruction

All relevant limit parameters range over compact sets: p has two choices; a_epsilon and z_epsilon are bounded; the imaginary jet coefficient vector is normalized in a fixed finite-dimensional space; and the real atomic coefficients depend continuously on a. The interpolation constraints a_p=1 and z_p=0 persist under limits. Section 9 proves nonvanishing for every cluster member, including z=0.

The sphere sup norm of the phase residual is a continuous function of these parameters. A subsequence contradiction therefore supplies gamma>0 such that, for all sufficiently small epsilon,

    sup_theta |Im(conjugate(Y_epsilon(theta))
                       W_epsilon(r_*theta))| >= 2 gamma.  (10.1)

The same dual bounds and kernel smoothness give a uniform radial derivative bound for this residual on a fixed annulus about r_*. Choose theta_epsilon achieving (10.1), and then choose one h>0 small enough that the radial variation is at most gamma throughout [r_*-h,r_*+h]. Choose h also to keep that interval strictly inside (0,R_*). The residual has absolute value at least gamma along the entire selected segment.

The resonant term cancels EXACTLY in the phase projection of (8.1), because j_1(kr) is real:

    epsilon^-3 Im(conjugate(Y_epsilon(theta)) F_epsilon(r theta))
       =Im(conjugate(Y_epsilon(theta)) W_epsilon(r theta)).

Thus F_epsilon, and hence the original physical U_epsilon, is nonzero on that whole segment. This proves (1.2). A domain satisfying (1.3) would have a first boundary exit on that ray between the two radial bounds, contradicting its complete zero trace. No boundary regularity is used.

For each fixed epsilon, the continuous original field has a positive minimum of |U_epsilon| on its nonzero compact segment. The supplied fixed-screen convergence under thin smooth thickening preserves this minimum once the thickness is chosen sufficiently small. No uniform thickness rate follows and none is asserted.

## 11. Scope and first remaining arrows

This candidate closes the critical bright epsilon^3 scales for the stated two-equal-window spherical screen family, conditional on the full declared dependencies. It derives the epsilon^-3 amplitude ceiling from actual outgoing radiation and handles both the q=0 double-bright case and phase-aligned limits by a separate imaginary moment scale. It does not locate a resonance using only its leading real shift.

The result is an annular whole-zero-boundary exclusion, not unrestricted obstacle uniqueness. It does not cover arbitrary moving outer walls, domains lacking the concentric sandwich, other source geometries, or all dark unbounded regimes. The latter are being treated independently by the parent team. No second obstacle or equal-far-field counterexample has been constructed here.

Before acceptance, this complete bridge and all declared dependencies require independent review. No native verification result is claimed by this file.

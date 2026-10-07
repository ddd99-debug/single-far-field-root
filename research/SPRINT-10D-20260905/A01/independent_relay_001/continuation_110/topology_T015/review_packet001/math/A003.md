# A / downstream nonlinear annulus and actual-source test

AUTHOR_RESEARCH; append-only. Same S_base selected in002, same actual g=(1-t)q_z+t p, no Q_j controls. NATIVE_MEMORY_UNAVAILABLE. This is a budget diagnosis and a conditional scale repair, not a new nonlinear existence result or a physical counterexample.

## 1. A concrete mismatch in a proposed fixed-lens iteration

Write D=log(1/Q), H=sigma+D, delta=eta=rho/8 and bfar=H+rho/2 at S_base. The C109 lens controls the complete transfer from inner width sigma to outer width H, using geometry out to the POSITIVE meridian log radius

    Lplus=bfar+eta=H+5rho/8.

The actual reconstruction of a real wall-speed pair h_A,h_B is not an independent geometric operation. Divide by the exact nonzero gauge factors:

    g_A=h_A/(Q sqrt(J_Q)), g_B=h_B/sqrt(J_1),
    g_A=sum A_n w^n, g_B=sum B_n w^n,
    A_-n=A_n, B_-n=B_n on the real slice.

For f=Xi/(w Phi'), the complete Laurent equations, including the means, are

    Q_dot=Q(A_0-B_0), f_0=B_0,
    f_n=2(B_n-Q^n A_n)/(1-Q^(2n)),
    f_-n=2(Q^n A_n-Q^(2n)B_n)/(1-Q^(2n)), n>=1.

These follow by taking real parts on |w|=Q and |w|=1. They retain both actual walls and variable modulus. Norm control of h_A at sigma and h_B at H yields f holomorphic at most on a symmetric annulus of width H, with a small strict loss for twelve derivatives. It gives no control at Lplus>H.

In particular, any actual correction maintaining the FIXED current lens with bound ||f||_sup(K_lens)<=M must satisfy the NECESSARY coefficient inequalities

    |B_n-Q^n A_n| <= (1-Q^(2n)) M exp(-Lplus n)/2,
    |Q^n A_n-Q^(2n)B_n| <= (1-Q^(2n)) M exp(-(H+eta)n)/2.

The actual source-compatible pair might have this stronger cancellation, but the base-width norm and complex-forward inverse do not establish it. These tests are about the actual A_n,B_n, not freely selected boundary traces.

The four-small-width reserve in C109 H-full007 cannot by itself fill this gap. That estimate requires 4r<min(eta,bfar-H-2delta)=rho/8. Thus 4r<rho/8, whereas fixed-lens positive-radius reconstruction needs an additional 5rho/8 BEFORE derivative loss. Also applying the SAME far-fluid theorem at input sigma+L requires L<bfar-H-2delta=rho/4. It cannot be reapplied on this fixed lens at the needed L>5rho/8. This is an explicit failed downstream implication, not a false claim that C109 itself fails.

## 2. Exact operator-domain countertest on the actual geometry

The absence of a bounded base-width reconstruction into the fixed lens can be checked without a physical surrogate or a numerical scan. At the ACTUAL Phi let f^(N)(w)=c_N w^N, Xi^(N)=w Phi'(w)f^(N), Q_dot=0. Its true real normal speeds are

    h_B^(N)=sqrt(J_1)c_N T_N(mu),
    h_A^(N)=Q sqrt(J_Q)c_N Q^N T_N(mu),
    c_N=exp(-H N)(N+1)^(-p-2), p=1/4.

T_N(cos(theta))=cos(N theta) is a polynomial. Its ordinary zonal L2 norm is bounded and its degree is N, hence ||T_N||_A_tau^p<=C exp(tau N)(N+1)^p. Actual geometric multipliers are bounded on the declared widths. Therefore the two wall-speed norms are bounded (in fact decay polynomially), while

    |f^(N)(exp(Lplus))|=(N+1)^(-p-2) exp((5rho/8)N) -> infinity.

The two Laurent means vanish exactly. If desired the genuine barycenter translation can be subtracted; its bounded constant meridian term cannot remove this growing high Laurent component. Each finite N gives a real infinitesimal geometric variation. This is NOT asserted to solve the actual source equation or to be a zero-control tangent. It disproves only the operator-norm inference from base wall widths to a fixed larger lens, precisely the inference an unqualified nonlinear application would need. No physical obstruction or finite-mode approximation is claimed.

## 3. A shrinking-domain schedule that avoids the preceding mismatch

The mismatch does not force loss of all analytic width. A possible iteration must account for its domain losses instead of freezing the same far lens. The following is a concrete budget, CONDITIONAL on actual real residual solves.

Fix initial sigma0 from002 and choose 0<r0<=min(rho,sigma0/16). For n>=0 set

    r_n=r0/(n+1)^2,
    H_n=H0-sum_(j<n) r_j, H0=sigma0+D0,
    delta_n=eta_n=r_n/8, b_n=H_n+r_n/2,
    sigma_n=H_n-D_n, D_n=log(1/Q_n).

Require the actual modulus corrections to obey |D_n-D0|<=sigma0/4. Since sum_(j>=0)(j+1)^-2<2,

    sigma_n >= sigma0-2r0-sigma0/4 >=5sigma0/8>0.

The current map must be analytic beyond [-H_n-eta_n,b_n+eta_n]. Suppose its real wall solve has enough regularity for the exact Laurent estimate with loss epsilon_n=r_n/24:

    ||Xi_n||_(12,H_n-3epsilon_n) <= C_L,n epsilon_n^-15 V_n,
    V_n=||h_A,n||_A_sigma_n^p+||h_B,n||_A_H_n^p
                           + absolute parameter/mean rates.

C_L,n includes the actual Q gap, gauge/inverse bounds and pole constants. The exponent15 is the full Fourier conversion, Laurent summation and twelve-derivative cost already derived in C105; it is not supplied by a shape inverse. The next required outer edge satisfies

    b_(n+1)+eta_(n+1)
      =H_n-r_n+5r_(n+1)/8
      <=H_n-3r_n/8 < H_n-r_n/8=H_n-3epsilon_n.

There is at least r_n/4 of strict spare domain. The next negative edge also lies within this reconstructed symmetric annulus. Thus the new map can support its OWN smaller far lens without assuming the current correction extends to the old far radius. At the start all these domains lie inside002's Kret.

Use q_n=r_n/128 for the actual first/second field derivative budget; 4q_n<min(eta_n,b_n-H_n-2delta_n) as required in H-full007. A real solve at sigma_n+3q_n, H_n+3q_n is sufficient for that quadratic-source estimate; reconstructing at the smaller H_n-r_n/8 is then harmless. This is an explicit regularity requirement on the real solve, not an assertion that it exists.

These schedules are bookkeeping for a possible nonlinear method. A shrinking far-lens parameter is not a shrinking physical material, changed incidence or new state. Initial Hret remains a known input domain, while each proposed next state must satisfy all actual normal, area, pole and source conditions afresh.

## 4. Actual source, second load and parameter-cost budget

For the legal tangent put theta_dot=(t_dot,u_dot,chi_dot,z_dot), all real, and Dsrc=partial3-i. The true source and its quadratic part are exactly

    f1=t_dot(p-q_z)+(1-t)(q_z,u u_dot+i q_z chi_dot+Dsrc q_z z_dot),
    fquad=-2t_dot(q_z,u u_dot+i q_z chi_dot+Dsrc q_z z_dot)
       +(1-t)[2i q_z,u u_dot chi_dot+2Dsrc q_z,u u_dot z_dot
                -q_z chi_dot^2+2i Dsrc q_z chi_dot z_dot
                +Dsrc^2 q_z z_dot^2].

Define Csrc,j as the supremum of the displayed entire source derivatives through order j on the explicit compact of002 and a fixed larger compact. They are finite from the solid-mode series, including the full plane. Then ||f1||<=Csrc,1(|t_dot|+|u_dot|+|chi_dot|+|z_dot|) and ||fquad||<=Csrc,2(|t_dot|+|u_dot|+|chi_dot|+|z_dot|)^2. These are upper bounds on the ACTUAL source; there is no free complex loading.

Let W=f1+P_A[-f1_A-a_A h_A] be the same complete first total field. With actual material-outward mean curvature Hcurv,i and normal a_i=partial_nu_i U, the exact second-order matching load is

    R_i=2h_i partial_nu_i W-Hcurv,i a_i h_i^2,
    R2=R_B-E R_A,
    L_phys(j_A,j_B)+M f2+R2=0.

The actual normal/area conversion in002 and the paid q_n give complete norm bounds for R2 quadratic in V_n and source rates. The true barycenter row is

    int_Awall [x3 j_A+(nu_A,3+Hcurv,A x3)h_A^2]dS=0.

The weighted flux eliminates the constant only AFTER full first compatibility, including the two low rows, holds. It uses the actual b_R and area; it is not a spherical redundant row. Neither upper bound asserts that this load lies in the legal real range. In particular c_sec, dot c_sec and ddot c_sec must all be zero in a physical zero-control iteration.

For an actual sequence let d_n bound its strong map displacement, |Delta Q_n|, true normal/radial movement and |Delta z_n|. Sufficient finite physical budgets are sum d_n below fixed fractions of: the b_seed/4 divided-difference slack; the actual minimum radius; the current Euclidean A/B gap divided by2; the generating-ball clearance; the inverse-chart margin; the normal reciprocal and weighted-integral margins after their actual Lipschitz constants; and the separate A/B variational perturbation radii. Parameter sums must stay within K's margin and keep the specified source domain. These conditions use C_L,n epsilon_n^-15 V_n, not merely a C2 wall norm. Gap>=gap0-2 sum physical wall displacement and clearance>=clearance0-sum relative source/wall displacement hold directly by the triangle inequality. Normal speeds alone require their exact integration/reparametrization constants to yield these displacements.

## 5. Why polynomial width losses were chosen, and the unresolved quantity

C109's explicit constant contains exp(theta_max L), with a high-output threshold L proportional to a full coefficient multiplier bound. When eta_n decreases geometrically, this displayed majorant can grow faster than ordinary Newton double-exponential decay; convergence cannot be presumed from the phrase quadratic residual. If geometry coefficients remain uniformly bounded on the actual paid domains, its explicit sums are at worst powers of eta_n^-1 (with further powers from polar estimates if used). Polynomial r_n therefore makes these PARTICULAR forward constants grow no faster than exp(C(n+1)^M) for finite M. Their logarithms divided by 2^n are summable.

For a recurrence e_(n+1)<=A_n e_n^2, setting x_n=-log e_n gives x_(n+1)>=2x_n-log A_n. Thus a sufficient positive convergence budget is

    -log e0 > sum_(n>=0)2^(-n-1) log^+(A_n),

together with the displayed summable geometry/source/parameter costs. This observation does not bound A_n for the real problem. Its missing factor is the complete real source-dependent solve, including high kernel/cokernel and actual finite core, and its norms at the PAID widths. C109 bounds only forward pieces. No new actual iterates or endpoint are claimed.

## First unsupported arrow and scope

The concrete failed implication is fixed-lens nonlinear preservation from only the base two-wall analytic norms; sections1–2 refute that implication without refuting physical solvability. Section3 shows a legal possible domain schedule, and section4 keeps the actual nonlinear sources. The single first unresolved carrying arrow is an actual permitted-real solve of those residual/second-source loads with strong-width cost sufficient for the displayed summable budget, outside protection inherited from OLD SECTION.

Nearest predecessors: C105 an:conformal-correction and its old augmented analytic iteration already provide Laurent loss/geometry budgets; C037 section5 and C109 H-full003/007 already provide complete two-source formulas and source-domain bounds. The present contribution is the explicit fixed-far-lens budget test and its qualified repair. NOVELTY_UNRESOLVED; no independent review or proof-service submission; original CB/SC unresolved.

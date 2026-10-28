# Actual compensation and complete response — AUTHOR_RESEARCH

This file is the integration interface for the root and AUTHOR ONE. It uses the same E_*=D_src(1), beta(1), u1 and constant target Re Z_*; no alternate instance is available here. Definitions and proofs are in PROOF.md P1-P6. No nonauthor review has occurred in this lane.

## Exact entrance direction

Use the original six real Frobenius coordinates, with all physical k factors:

    X_alpha=(R chi_rad(r) chi_cav(omega)
                 (Y_cav^T T_alpha Y_cav) omega) composed T_u1^-1,
    M_alpha,beta=tr[T_alpha Re (B'_[X_beta](w_i,w_j))_(ij)],
    g_alpha=tr[T_alpha Re (B'_[W](w_i,w_j))_(ij)],
    xi_alpha=-sum_beta (M^-1)_alpha,beta g_beta,
    X=sum_alpha xi_alpha X_alpha.

This is the exact xi of the actual fields, not a new root solve or a numerical approximation. BE009 4.2-4.5 and AFFC 6.2-6.3/8.5 supply its retained inverse range and ||M^-1||<=2||L^-1||. The limiting L is the negative R^3 q0^2 weighted six-quadratic Gram; it is not the complex three-by-three radiation Gram.

    |xi| <= ||M^-1|| c_W E_W^2
         <= ||M^-1|| c_W 3 Q_*^2 C_lift^2(h^(3/2)+C_A h^3)^2,
    ||X||_Cm <= |xi| (sum_alpha ||X_alpha||_Cm^2)^(1/2).

Here Q_* transports physical H1 norms, c_W includes stiffness and k^2 density variations, and ||X_alpha||_Cm includes all original cutoff derivatives and T_u1^-1. In z=k(x-x0), D_x^r H_alpha=k^(r-1)D_z^r(k H_alpha(x0+z/k)). These quantities have not been set to unit constants. The estimate prices entrance cavity motion only.

## Loaded identity with all coupled terms

All hats below normalize by the same fixed t=h^3 exp(-mu_ch/h): H=w/t, F=ordinary_far_field(w)/t, P=Obs(H), G=F*F, K=(Z/t^2)^-1, gamma=t alpha, b_hat=4pi F(-d). Bobs=Obs(v_bg-U_C). Then

    dot gamma=K[4pi dot F(-d)+ik(dot F*F+F*dot F)gamma],
    D_comp=-V0-dot Bobs-dot P gamma-P dot gamma.

The equation is at the entrance along W+X. No constant finite-lambda detuning is assumed. dot P and dot F contain BOTH collar and actual root variation, dot Bobs retains the complementary background, and -V0 is the outer reference variation. The complete weak-operator equivalent is O B_*^-1 B'_[W+X] U_*-V0.

The real cancellation removes only Re dot Z. It cannot remove dot b_hat, the real symmetric dot G, or their linkage. gamma has all three components. Plane incidence is unchanged; FF4=4pi times ordinary far field. The two derivative terms in dot G use conjugate-first adjoints; the Schur form and its transpose adjoint remain bilinear.

## Attempt 1: source-correlated inverse reciprocity

With J_infty=FF4/(4pi),

    D_comp=-V0-dot Bobs-(I+ik P K F*J_infty)dot P gamma
                  -P K[4pi dot F(-d)+ik dot F*F gamma].

For these actual columns, (I+ik F K F*) is contractive in ordinary-far-field L2. The exact defect is k^2(F K F*)*(F K F*). The full inverse transpose expansion in P3 independently reconstructs this cancellation and retains its mixed/background blocks.

P4 yields a concrete sufficient bound using the source constants, fixed-u complex ball, complementary inverse and physical observation map:

    L_P=C_O tau c_W H1c + C_Pan |xi|/d_u,
    L_B=C_O tau c_W B1c + C_Ban h^3 |xi|/d_u,
    A_corr=||V0||_Y+L_B
       +(1+k C_P kappa C_F/(4pi)) L_P C_gamma
       +C_P kappa L_P[C_ev+k||F gamma||_L2/(4pi)].

kappa=2/(k g_K), C_P=H_K+e_H^+, C_gamma=C_c+e_c, C_F=C_P/(4pi). The norm ||F gamma|| may be retained exactly or bounded by C_F C_gamma. C_ev is point evaluation on spherical H2, never on L2. H1c and B1c have the explicit original-source bounds in P4. C_Pan and C_Ban come from uniform analytic coefficient estimates on the ORIGINAL housing only. d_u is the actual root-to-complex-boundary margin, not an added physical control.

Result of this attack: the ordinary-far-field contraction is established algebraically, but no full Y gain is priced. Direct collar derivatives still enter L_P,L_B. The source bracket, background and outer-reference terms remain. Fixed-housing C0 transfer errors are never differentiated in a housing direction.

## Attempt 2: physical shape derivative and complete adjoint

For the full zero-wall adjoint B(z_zeta,v)=zeta(Ov),

    zeta(D_comp)=int_all_walls [(W+X).nu] q_U q_zeta-zeta(V0).

This is a different physical estimate. For individual lifts the formula would also contain the volume terms

    -int {[(W+X).grad w_i] sum_j Z_jl sigma_j
          +[(W+X).grad w_l] sum_j Z_ji sigma_j}.

They are absent only after complete source cancellation in U and z. Physical moment derivatives are -div((W+X)sigma_j); right-inverse derivatives are -(W+X).grad e_j. Omitting them is not a legitimate pure-collar-to-root transfer.

Cauchy-Schwarz gives A_wall=||V0||+E_U E_ad. A forward price is

    A_adj=||V0||_Y+||W+X||_C0 C_q^2 kappa_0^2 ||L_p|| C_O,
    A_raw=||V0||_Y+C_O kappa_0^2 c_V ||L_p||,

where c_V=||C'_[W+X]||_inf+k^2||div(W+X)||_inf and
kappa_0<=Q_*^2 C_design(1+2/(k g_K t^2)). C_q is the actual finite full-wall Dirichlet derivative price; it retains the small physical channel and rounding scales. No uniform-in-h trace price is invented.

Result: finite complete prices, no bound of the signed pairing minus V0 at S/(48a). In particular a large value of any of these upper bounds is not a no-go result.

## Reported A1 and budget outcome

    A1=min(A_corr,A_adj,A_raw),
    a A1/S = (a/S) min(A_corr,A_adj,A_raw).

This is the reported exact symbolic sufficient upper price on this actual instance. Its ingredients have been defined by physical operators and the original retained constants; it is not a numerical evaluation or a verified small price. The comparison a A1/S<1/48 is UNPROVED. No positive numerical or symbolic portion of the full S/48 budget has been paid. No positive remainder reserve has been certified. A different sharp estimate could still succeed on the same fixed path.

# Actual compensation and complete source/response calculation

AUTHOR_RESEARCH. CHECKPOINT / D. This companion uses exactly the xi_* of PROOF (3.2)–(3.3). It does not select a second target, load or compensation direction for the response calculation.

## 1. The six coordinates and complete loaded equation

All following quantities are evaluated at beta(1), u1, lambda=0. In particular they are not evaluated at D_in or at u=0. The exact coordinates are

    xi_*,alpha=-sum_(beta=1)^6 (M^-1)_(alpha,beta) g_beta,
    M_(beta,alpha)=sum_ij (T_beta)_ij Re B_Xalpha(w_i,w_j),
    g_beta=sum_ij (T_beta)_ij Re B_W(w_i,w_j).        (1.1)

M is invertible within the original same-root thresholds, as reconstructed in PROOF §3. No numerical coordinates are specified by the existentially selected source instance in the supplied originals; (1.1) is its exact six-coordinate functional formula. Replacing it with -L_root^-1 g, or retuning toward V0, is not permitted and has not been done.

Set t=h3 exp(-mu_ch/h), alpha=Z^-1 b, gamma=t alpha,

    Zhat=Z/t2, bhat=b/t, Hhat=O(w/t),
    Fhat=ordinary far field of w/t, Ghat=Fhat^*Fhat.

The actual identities, derived using the complete outgoing DtN and the original plane wave, are

    Zhat=Re Zhat-ik Ghat, bhat=4pi Fhat(-d),
    Zhat gamma=bhat, U_*=w alpha+v_bg.              (1.2)

The radiation term is k||Fordinary||L2^2=k||FF4||L2^2/(16pi2). The normalization t is constant along this W9 direction. Differentiating in dot=partial_lambda+D_u[xi_*], Re dot Zhat=0 and therefore

    dot gamma=Zhat^-1(dot bhat+ik dot Ghat gamma),
    D_comp=-V0-dot Hhat gamma-Hhat dot gamma-dot B_bg,
    B_bg=O(v_bg).                                   (1.3)

The derivative of B_bg is outgoing; its total-field incident part is fixed. Equivalently one can differentiate O(v_bg-U_C), since U_C is fixed for this expression. All observations include the annular field and the complete FF4 H2 term. The background and reference are not omitted.

Let the inherited full Gram reserve and column/coefficient bounds be

    ghat=lambda_min(Ghat)>=g_K/2,
    H_*=H_K+e_H^+(h)>=||Hhat||,
    Gamma=C_c+e_c(h)>=|gamma|,
    J_Z=2/(k g_K)>=||Zhat^-1||.                     (1.4)

They are used only at the old entry. No extension of (1.4) to positive lambda is asserted.

## 2. Source-correlated bound from the first attack

For the genuine fixed-housing complex coefficient family,

    C_X=H_hol |xi_*|/d_u,
    P_X=(C_ev+k H_* Gamma/(8pi2)) C_X,
    C_ev<=1/sqrt(2pi).                              (2.1)

PROOF §5 proves that C_X bounds D_u Hhat[xi_*] and P_X bounds
D_u bhat[xi_*]+ik D_u Ghat[xi_*] gamma. The load and Gram here are derivatives of the SAME actual normalized columns. The estimate keeps every far-field angular mode and all three columns. It is stronger than estimating the compensator part by an unnormalized resonant inverse, but it is only one contribution to the new full source.

For a similarly explicit background bound let A_out be the physical area of the full outer aperture caps on Gamma_C, tau_out the ambient H1-to-L4 trace norm on Gamma_C, and Q_C=||partial_nu U_C||L-infinity(Gamma_C). Define

    rho_out=tau_out Q_C A_out^(3/4),
    e_bg=M_W rho_out,
    B_hol=K0^+ M_W tau_out^2 Q_C A_out^(3/2).        (2.2)

The zero extension of U_C lies in N, and T_u is identity on its nonzero support. Its complement residual is exactly the full aperture functional. Holder and M_W give ||v_bg-U_C||H1<=e_bg in the untuned reference, on the same complex coefficient ball. A second cap Holder bound and the unchanged Poisson operator give ||O(v_bg-U_C)||Y<=B_hol. Consequently

    ||D_u B_bg[xi_*]||Y<=B_hol |xi_*|/d_u=:C_bg,X. (2.3)

This establishes a control/background derivative price without pretending that the C0 housing error is differentiable in lambda.

For the DIRECT collar direction define C_obs as the bounded outgoing extension/observation map from the H1 trace space at the truncation sphere to complete Y. The derivative sources are compactly supported inside that sphere; this operator observes their outgoing solutions. The physical complement inverse is at most P2 M_W, by the reference-to-physical norm change in both the solution and test function. The supported-mode part vanishes on supp W. Therefore the differentiated exact complement equations give

    C_H,W=C_obs P3 M_W c_W^+ e/t >=||partial_lambda Hhat||,
    U_bg=||U_C||H1(B_T)+P e_bg >=||v_bg||H1,
    C_bg,W=C_obs P2 M_W c_W^+ U_bg >=||partial_lambda B_bg||.
                                                               (2.4)

These are genuine complete weak-equation bounds at the entry. The factor 1/t is retained in (2.4); it is not converted into a favorable O(h) by a fixed-housing Cauchy argument. Here e, P, c_W^+ are the explicit quantities in PROOF §4, and U_C has its zero extension inside C.

Set

    C_H=C_H,W+C_X,
    C_bg=C_bg,W+C_bg,X,
    P_total=(C_ev+k H_* Gamma/(8pi2)) C_H.           (2.5)

The same linked plane/Gram argument as in PROOF (5.4), now applied to the real total entry derivative, proves ||dot bhat+ik dot Ghat gamma||<=P_total. Combining (1.3) yields the explicit complete majorant

    A1_sep=||V0||Y+C_bg+Gamma C_H+H_* J_Z P_total.
                                                               (2.6)

In particular this is a price for the whole source and response, not just xi. It includes the direct collar, background and reference variation. Its potentially exponential term is an upper bound. It is NOT a lower bound or an obstruction.

## 3. A second, full-inverse bound and the reported A1

To expose every field factor in a fallback that avoids separated load/Gram majorants, put

    W_H=P(N_phi+e),
    K_full=P2 M_W+W_H^2 J_Z/t2,
    U_H=U_bg+W_H Gamma/t,
    x1=||DX||infty,
    c_V=c_W^++(5+3k2)x1.                           (3.1)

Indeed |div X|<=3||DX|| and ||(div X)I-DX-DX^T||<=5||DX||. For any full weak right side ell, solve n=N_inv ell and c=Z^-1[ell(w_i)]_i; then n+w c is the exact full solution. This gives K_full in (3.1). It uses the entire complement inverse, not merely a matrix inverse. All physical norm changes and t2 factors have been retained.

Equation (2.3) of PROOF now gives

    A1_full=||V0||Y+C_obs K_full c_V U_H,
    A1=min(A1_sep,A1_full) >=||D_comp||Y.            (3.2)

This is the A1 reported by this author: an explicit symbolic upper bound built from actual-instance source/geometric/operator constants. It is finite and its validity follows from the entry equations. No claim is made that it is quantitatively small. It does not define a constant as the norm of the desired successful answer; every constant has been reduced to an original coefficient, trace, inverse, source bound or fixed field.

With b_outer=a v0/S, the EXACT reported normalized expression is

    a A1/S=(b_outer/v0) min(A1_sep,A1_full),
    b_outer<=33/128, v0=||V0||X.                    (3.3)

There is no numerical evaluation of (3.3) and no proof that it is <1/48. The original selector imposes neither (3.3)<1/48 nor a signed substitute. Since ||V0||Y>=v0, even the external-reference term alone in these absolute-value bounds consumes b_outer; the inherited upper bound 33/128 is not the needed 1/48 upper bound. This observation shows why this majorant cannot be consumed from the existing predicates. It does NOT establish a positive lower bound on the actual signed D_comp: the inner response may cancel V0.

## 4. Distinct signed attack, and where it stops

The second attack is not a repetition of (2.6). PROOF §6 differentiates constrained Schur lifts, combines the source before applying an inverse, and pairs against every observation dual. It obtains

    zeta(D_comp)=B_(W+X)(U_*,z_zeta)-zeta(V0),
    B(t,z_zeta)=zeta(Ot).                            (4.1)

For the same actual fields, the lift equation has Lw=Z sigma. Its root-control stress has the body corrections

    dot Z=C_wall-H^T Z-ZH,
    q=q_wall-ZK,
    dot gamma=-t Z^-1 q_wall+tK.                    (4.2)

The omitted moment/body terms are identified explicitly rather than guessed to vanish. The imaginary lift/lift contribution, the three complement cross pairings, and -zeta(V0) survive after the six real equations have been canceled. For the recombined FULL fields, L U_*=L z_zeta=0, so the body terms do cancel and (4.1) equals the all-wall stress minus zeta(V0). This is a different statement from a homogeneous lift formula. PROOF (6.8)–(6.9) evaluates it as

    R_W(zeta)-R_control(zeta) M^-1 g-zeta(V0),
    R_control,alpha(zeta)=integral_all_walls (X_alpha.nu)q_U q_zeta.

The supremum of this expression retains the signed cancellation for the SAME physical source and xi_*. No auxiliary dual field is an available physical control. A sufficient signed consumer would be

    sup_(||zeta||Y*<=1) |B_(W+X)(U_*,z_zeta)-zeta(V0)|
                   <S/(48a),                        (4.3)

with a positive remainder reserve. No estimate establishing (4.3) on the actual instance was found. There is no sign-definite energy identity that follows from Re dot Z=0 and implies it: (4.1) is a bilinear scattering pairing. This records an unresolved implication, not a proof that no such estimate exists.

## 5. Finite response remains unpaid

No K2 has been paid on an interval reaching a. Accordingly a2 K2/(2S) is UNPAID, not zero. Local smoothness at the entry permits a sufficiently short Taylor expansion, but neither a small interval nor a finite constant is class B.

On every legal lambda, the physical residual is exactly

    R_phys(lambda)=F^c_lambda-Q_tail(lambda),
    Q_tail(lambda)=Obs(U_Blambda-U_Ba).

Only at lambda=a is Q_tail=0. No earlier half-level is certified. If a later root-adjudicated calculation establishes legality through a and

    a A1+a2 K2/2<=S/48,

then the inherited scalar interface gives ||R_phys(a)||X<=5S/96 and e_in/2-5S/96>=S/1280. This is a conditional arithmetic implication only. This author's outcome is D, with no second halving, no new endpoint eligibility, and no global CB claim.

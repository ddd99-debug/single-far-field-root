# B003/B004 against the actual strong and nonlinear threshold

AUTHOR_RESEARCH; final bounded comparison. B002, B003 and B004 were read in full and their substitutions below reconstructed. Same S_b, same fixed labels and including-c U. This is author cross-checking, not independent nonauthor acceptance. No additional trial is proposed.

## Outcome first

No actual available estimate in the read material instantiates C002(S14) with a complete strong/margin budget BEYOND the whole old coverage. B003 does supply exact recovery of both CURRENT Q directions and a correctly paid old-domain approximate control matrix. Neither property gives a small correlated high defect for the actual endpoint load. The remaining failure is lack of a useful quantitative certificate, not impossibility of the true motion.

## 1. Reconstructed matrix and source substitutions

Use B's T,V,L,qQ and full Hilbert sum norm. The original physical convention gives the reduced map [T V;L qQ] with PLUS k columns. With A0=[T0 0;L0 Id], theta=||A0^-1||D<1/2 and m0=||T0^-1||, direct multiplication verifies

    Khat=L T0^-1 V-qQ,
    Khat+Id=-Ectl A0^-1(A-A0) Ictl+(L-L0)T0^-1 V,
    ||Khat+Id||<=theta+m0 D^2<3/4.

Thus B003's <4 bound follows under the SAME old norm margin, without assuming that the invertible true K forces Khat invertible. Its difference from K is L T^-1(T-T0)T0^-1 V and is genuinely second order in the old deformation size. This statement concerns a two-dimensional matrix, not the wall error.

The stable physical endpoint source is

    F=R*/t_b^2=-Rhat_B+E Rhat_A,
    Rhat_i=H_i N_i Vsrc-H_i Lambda_i uhat_i
                                   -Tbar_i.grad_i uhat_i+Jhat_i,
    Vsrc=p-q0+d_b.Q,
    uhat_i=int_0^1 grad U0(R_i omega+s rho_i omega).(rho_i omega/t_b) ds,
    Jhat_i=int_0^1 s Hess U0(R_i omega+s rho_i omega)
                             [rho_i omega/t_b,rho_i omega/t_b] ds.

This follows from the exact endpoint remainder and the own-exterior trace of U-U0. It divides the actual vanishing seed trace by t_b using its integral, never a non-small term by t_b^2. Only explicit U0 is evaluated on the radial segments. Its bound is the old C117 lead002 one:

    ||F||<=C_R[Zstrong^2+Zstrong V_*], V_*<=C_source(1+|d_b|). (B-C1)

Using the current-low trial on F, rather than separately on rbar and W, gives

    khat=Khat^-1(L T0^-1 v_F-q_F),
    hhat=T0^-1 qcorr_F,
    qcorr_F=v_F-V Khat^-1(L T0^-1 v_F-q_F),
    jhat=b_R^-1 Rcoord(exp(-i chi)[E(a hhat)-F+Gamma khat]),
    eta=(T0-T)hhat, xi=0.                               (B-C2)

The rbar trial is W+(hhat,jhat),khat, so its canceled target is exactly (hhat,jhat,khat). No strong estimate of W is added separately. Its physical defect is

    e_F=exp(i chi)zeta/c0 [H_Q eta-mu_S(H_Q eta)].         (B-C3)

This independently checks B004's source conversion: reduced load f_F=f_r-A(W_A,0), and current outer recovery adds W_B exactly. It eliminates a gratuitous (T-T0)W_A comparison term, but it does not prove the remaining eta is small on F.

## 2. The exact weighted constant does not improve this high-defect norm

In the specified unnormalized Legendre Hilbert norm, H_Q eta has only degrees >=3 and 1 has degree0. They are orthogonal even though the physical weighted average mu_S uses nonconstant b_R dS. Consequently

    ||e_F||_H^2=|zeta/c0|^2
         [||H_Q eta||_H^2+|mu_S(H_Q eta)|^2 ||1||_H^2].  (B-C4)

Thus the current high-induced constant is paid in full. At the seed its weighted mean is zero, while at S_b it need not vanish. Its old O(epsilon_b) weight variation can make that constant second order in a first-order eta; the complete high part remains first order. This is a direct norm calculation for the prescribed B003 trial, not a surrogate counterexample or general obstruction.

C003(P6) bounds the high lifting above. The corresponding old-domain lower factor is

    k_D=Q_b exp(3H) inf_n |d_n(u)|[(n+4)/(n+1)]^(-1/4)>0,

using the finite nonzero denominators and complete old tail. Therefore

    |zeta/c0| k_D ||eta|| <=||e_F||_H
                              <=C_def ||eta||,          (B-C5)

where C_def includes the actual weighted mean, current area and both phase factors as in C003(P7). This explains precisely why a small 2x2 matrix error or a scalar flux bound cannot replace the whole high defect in S14.

## 3. Actual substitution into S14, not an unevaluated assertion of success

At a proposed physical step s and its own proved path radius r_path, let

    B_res(s)=e_cap-2M_R(s/r_path)^2.

C002(S14) requires B_res(s)>0 and

    t_b s C_def ||eta|| <= B_res(s).                    (B-C6)

Equation (B-C5) also gives the necessary restriction t_b s |zeta/c0| k_D||eta||<=B_res(s). Thus there is no cancellation of the high defect against its weighted constant that can save a failing high-norm budget.

Here is the strongest substitution AVAILABLE from the read estimates without a new source-specific enclosure:

    ||eta||<=D m0[||v_F||+||V|| ||Khat^-1||
                                    (||L||m0||v_F||+|q_F|)]
       <=D m0[1+||V|| ||Khat^-1|| (||L||m0+1)]
                                      C_g C_R(Zstrong^2+Zstrong V_*). (B-C7)

The first line is B004's exact correlated bracket replaced by its triangle bound. The second is precisely U7 and (B-C1). All D,C_g,C_R and current reconstruction constants are paid only inside old U1's full complex/state domain. The C111 finite plane-column/dual bounds do not enclose v_F,q_F,V,L or (T0-T)hhat at S_b. Its ell-infinity inverse is not a weighted Hilbert/meridian inverse. No number from that certificate can instantiate (B-C6) on this target source.

There is also a complete STRONG trial cost, absent from a control-only test. Use actual Fourier coefficients A_n(hhat),B_n(jhat) of their metric-divided profiles in C002(S1):

    S_trial=K_Phi sum_(n in Z) p_12(|n|,xi)|f_n(hhat,jhat)| exp(h|n|).

This retains f0=B0, qdot=Q(A0-B0), both poles and the thirteenth-map-derivative width payment. With B003's Ewall=C_wall||eta||, the normalized strong wall allowance is

    S_trial+C_geo delta^-15 C_wall||eta||.              (B-C8)

No current coefficient array plus rigorous all-tail bound for S_trial was supplied. Bounding it by generic weak-to-strong recovery gives

    ||hhat||<=m0[1+||V||||Khat^-1||(||L||m0+1)] C_g||F||,
    |khat|<=||Khat^-1||(||L||m0+1) C_g||F||,
    ||jhat||<=r_h||hhat||+r_k|khat|+r_F||F||.

All r_h,r_k,r_F use CURRENT b_R^-1, E,a and BOTH Gamma columns. The resulting (B-C8) is just C_old delta^-15 C_R(Zstrong^2+Zstrong V_*). It supplies no strict numerical or exact coefficient improvement over the old full-response bound. Nor is there evidence that the ACTUAL trial is worse; its correlation is unknown.

For comparison C003's whole reduced-seed trial makes the generic summation completely transparent. If theta=M0 D then

    M0||z||+[M0/(1-theta)]D M0||z||=M0||z||/(1-theta).

This is exactly the old majorant. A useful improvement requires the actual canceled strong trial and actual defect, not another application of that triangle inequality. B003's exact control-source calibration improves a source CLASS test; it has not changed this conclusion for F.

## 4. Physical budgets preserved in the comparison

The tested physical tangent is Htrial=h^rho/t_b-t_b(hhat,jhat), chat=d_b+t_b khat. Its source is p-q0+chat.Q, not p-q0 alone. It gives R'_0=-t_b e_F at the complete anchor, not -e_F and not a quadratic e_F^2. The finite curve must retain Phi_s(Q_s) acceleration, R_x r_chart, current Lambda_B R, outer value/tangential residual, actual area/normal derivatives and the entire C112 second derivative. C002 already bounds these by the ACTUAL residual-map Cauchy remainder on a paid complex tube; the exact-state trial identity is insufficient off zero.

Recover the trial center from its actual inner moment BEFORE taking norms. The error center is bounded by C_center times its inner error; subtract it from BOTH walls and add its single (partial3-i)I_z source term. The cb.Q part persists. Both means, modulus, real/complex omega.nu factors, two poles, phase/flux denominators, reach, gap, outer channel and source compact are charged by the cumulative C002 sums. None is refunded because xi=0 or the Q calibration is exact.

The first quantitative failure remains the substitution of available data into (B-C6) AND (B-C8) with useful margins. Outside U1 there is additionally no proved r_path/M_R/full-inverse tube for the required correction. It would be circular to define these constants there by assuming the sought response family.

## 5. Whole old coverage, not tau_old alone

The comparison retains (i) C095 full seed inverse and C105's complex-u strip, including the explicit 1/1000 seed disks where used; (ii) C105 whole paired complex state neighborhood, current normals/forward transfer and full real augmented inverse; (iii) the C095 X_L SECTION input ball and C105 common external t,u,chi domain; (iv) C111's smaller root/sign disks and tau; (v) any later shrunken fixed-label disk. The actual t_b is never changed. Exceeding tau_old, the real u interval, or a later label disk would not on its own exceed (i)–(iii).

No greatest numeric boundary for the full old SECTION was supplied, so an unevaluated positive step cannot be labeled an extension of it. No actual new geometry, augmented state, zero-control state, protection range or I=p is certified here. CB and SC remain separately unresolved.

## First unpaid arrow and stopping decision

Enclose the correlated all-mode defect (T0-T)T0^-1 qcorr_F AND its actual canceled strong trial cost tightly enough to satisfy (B-C6)/(B-C8) with the complete physical nonlinear and cumulative margins beyond the whole old sufficient coverage.

This is the one first unpaid arrow. The fixed-source trial and its old-domain matrix hypotheses have been checked; the decisive quantitative input is missing. Further generic preconditioning or a small isolated guard would not pay it. Stop at this researched boundary, retain the numbered failures, and return to the lead for actual close. No reviewer/service dispatch, acceptance or impossibility claim is made.

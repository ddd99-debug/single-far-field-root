# B004 — stable actual endpoint source and the completed cost comparison

AUTHOR_RESEARCH; follows the user's two steering messages and B003. No further generic preconditioner iterations were attempted. Current owner linear trial002 and lead002/003/004 were read in full, as were C001 and A001. Their formulas below are independently checked by substitution; no author text is an accepted premise.

## 1. Stable source, with no separate t^-2 estimates

Set t=t_b, Z_i=rho_i/t, H_i=Z_i omega.nu_i, Tbar_i=Z_i omega-H_i nu_i and V=p-q0+d_b.Q. Only explicit U0 is evaluated on the old-to-new radial segment; its central singularity remains inside A. Define

    uhat_i=U0|i/t
      =integral_0^1 grad U0(R_i omega+s rho_i omega).(Z_i omega) ds,
    Jhat_i=J_i/t^2
      =integral_0^1 s Hess U0(R_i omega+s rho_i omega)
                                         [Z_i omega,Z_i omega] ds.

On each own exterior, the actual Dfield=U-U0 has incident tV and trace -U0|i. Consequently the exact STABLE endpoint remainder is

    Rhat_i=r_i/t^2
      =H_i N_i V-H_i Lambda_i uhat_i
                    -Tbar_i.grad_i uhat_i+Jhat_i,
    F=R*/t^2=-Rhat_B+E Rhat_A.                          (B4.1)

No bound separately divides a non-small source/shape term by t^2. The normalized source uses the whole fixed coefficient-one plane and both actual controls. Neither q0 nor V is zeroed on either wall. The own B exterior equality is lawful at the complete zero by outgoing uniqueness on the common exterior; it is not extended inside B.

Formula B4.1 gives the same OLD-LOCAL bound as C117 lead002,

    ||F||_(H,1/4)<=C_R[Zstrong^2+Zstrong V_*],
    V_*<=C_source(1+|d_b|),                             (B4.2)

after actual higher-input conormal, source composition, gradient and chart costs. This already has no (1-t)^-1 denominator. No sharper value for its correlated difference has been enclosed here.

## 2. Endpoint versus reduced source for the CURRENT-low trial

Let Ahat=[T0 V;L qQ], whose inverse is exactly B003's seed-high/current-column trial, and let wvec=(W_A,0). This is an auxiliary reduced matrix, not a seed physical inverse. The current reduced loads satisfy

    f_F=f_r-Acal wvec.

Therefore the endpoint trial xhat_F=Ahat^-1 f_F and reduced-source trial xhat_r=Ahat^-1 f_r obey

    xhat_F-(-wvec+xhat_r)
       =Ahat^-1(Ahat-Acal)wvec
       =Ahat^-1((T0-T)W_A,0).                           (B4.3)

In contrast to the whole-seed comparison, the raw matrix difference here has NO low-row or control-column component, because these are current in both matrices. This is an exact comparison, not a favorable norm inequality. Its inverse still returns both wall motion and controls.

Equivalently, choose vhat=W+(hhat_F,jhat_F), khat=khat_F for the rbar equation, where jhat_F uses CURRENT recovery with source F. Current real recovery for rbar gives exactly W_B+jhat_F. The canceled target trial is then (hhat_F,jhat_F,khat_F), and the COMPLETE defect is

    eta_F=(T0-T)hhat_F,
    hhat_F=T0^-1[v_F-V Khat^-1(L T0^-1 v_F-q_F)],
    xi_F=0,
    e_F=e^(i chi)zeta/c0 P_w H_Q eta_F.                 (B4.4)

Thus unnecessary (T-T0)W terms can be avoided by using the stable endpoint source directly. This is not a discovery of a smaller original endpoint source: B4.1–B4.2 are the already known source comparison, and B4.4 still needs its full correlation measured. No repeated Richardson, Taylor-jet or Neumann trial was run.

## 3. Test the proposed source-specific gain

At a fixed H, sigma and positive spare width, define the actual correlated vector

    zeta_F=v_F-V Khat^-1(L T0^-1 v_F-q_F).

This is real high-coordinate data; the name zeta_F here is unrelated to the scalar zeta=u+iv. To avoid ambiguity in downstream use it may be called qcorr_F. The relevant source-dependent quantity is

    epsilon_corr=||(T0-T)T0^-1 qcorr_F||_Xsigma.          (B4.5)

B003's exact physical-control calibration gives qcorr_F=0 for F in the actual Gamma span, but F in B4.1 is not known to be in or quantitatively near that span. In particular the explicit H_i N_i Q_j terms become -D_H Gamma_j+H_B Lambda_B Gamma_j, not scalar Q-column multiples (B3.12). The DtN term is the actual off-zero separate-Q outer trace, and cannot be deleted at the complete zero of the SUM I. This is the source-specific point where the proposed exact-control advantage does not by itself estimate the endpoint load.

Using only the available OLD U1 constants gives

    epsilon_corr<=||T-T0|| m0 ||qcorr_F||
      <=D m0[||v_F||+||V|| ||Khat^-1||
                                       (||L||m0||v_F||+|q_F|)]. (B4.6)

This is a valid all-tail bound, but it replaces the very correlation that could improve the result by a triangle bound. U7 plus B4.2 then returns the old polynomial source/geometry majorant, multiplied by old perturbation/recovery constants. It does not establish a strict improvement at the unchanged positive anchor.

The C111 exact data inspected concern two spherical plane phase columns, their u derivatives, finite dual defects and a parameter-core determinant. They do not enclose v_F,q_F, current V, current L, or the action T-T0 on qcorr_F. The C111 high inverse bound 8 is an ell-infinity seed bound, not the required actual weighted Hilbert/strong bound. C117 B007's finite-dual residual becomes infinite at S_b. No finite old output, support40 statement, scalar N>108 or F'<0 supplies B4.5. None was rerun or transferred outside its source class.

## 4. Explicit comparable budget, and what is still unknown

Use B003's exact errors from eta_F, with Ewall and Ectl defined there, and let G_S be the actual two-normal Laurent recovery. Let beta_H=|integral_B b_R dS|>0 and nu_density=b_R(dS/dOmega). For nonconstant f,

    |mu_S(f)| <= ||nu_density-mean(nu_density)||_(L2(dOmega))
                                    ||f||_(L2(dOmega))/beta_H.

Hence the high-induced constant is paid by the CURRENT nonconstant weight; it is O(epsilon_b) times the physical high trace on the old chart, not identically zero. Conversion from analytic coefficient norm to L2 and the phase factor |zeta/c0| is retained. The physical defect norm can be bounded by

    ||e_F||_(H,1/4)
       <= |zeta/c0| ||P_w H_Q||_(Xsigma -> A_H^(1/4))
                                                epsilon_corr=:C_def epsilon_corr.

This uses the whole high lifting and current weighted mean, with fixed normalization constants. It does not assert any small operator bound after discarding Q^-N.

| Quantity | Complete candidate bound at S_b | Comparison outcome |
|---|---|---|
| Normalized strong wall response | ||G_S(hhat_F,jhat_F)||_(12,H-3delta)+C_G delta^-15 Ewall | Trial term and correlated error not enclosed more tightly than old bound |
| Normalized control response | |khat_F|+Ectl | Both current columns retained; no useful new upper value |
| Recovered center error | C_center ||dh|| with C_center=Vol(A)^-1 ||y3-z||_L2 times the actual area/norm embedding factor | Old finite bound; exact trial moment retained before taking absolute value |
| Centered wall error | Ewall+|ds| (||nu_A,3||+||nu_B,3||) | Current geometry and the same width required |
| Center source error | |ds| ||(partial3-i)I_z|| plus real two-control error | Contains c_b.DQ_j and (1-t_b)Dq_z; plane invariant |
| Radial normalized rate | Current multiplication by -(omega.nu_i)^-1 on the full wall response | Both full complex reciprocals and their norm costs remain |
| Prospective physical step residual | |s|t_b C_def epsilon_corr+(s^2/2)K2(delta) B_trial^2 | Linear defect term; not an e_F^2 estimate |
| Full nonlinear re-solve | Old delta^-15 correction and delta^-40 residual iteration on successive smaller widths | No new-domain constants or interval proved |
| Poles, J branches, phase projection, flux, gap, reach, channel and source clearance | Existing actual positive margins minus the full cumulative geometry/source costs | No cumulative new protection certificate |

All entries are exact expressions for quantities that a certificate must pay; this table is not a claim of evaluated strict inequalities. In particular B3.3's finite matrix bound <4 is insufficient to pay the first line.

For the physical step put Jhat=(hhat_F,jhat_F), Dhat=khat_F, Htrial=h^rho/t_b-t_b Jhat, chat=d_b+t_b Dhat and ftrial=p-q0+chat.Q. Directly substituting MI_b=0 gives

    M ftrial+L_phys Htrial=-t_b e_F.

An actual candidate path therefore has first residual -s t_b e_F plus the full integral of its changing second derivative. The C112 Lambda_B R correction, endpoint value and tangential residual, area, normal, chart acceleration, source and center derivatives all remain. At off-zero B one has a_B=N_B I+Lambda_B R; this alone is not a complete off-zero endpoint formula. No same-space iteration, free width reset, or e_F^2 first residual was used.

## 5. Bounded comparison with the linear physical trial

The owner's vhat=H/(1-t_b), khat=0 gives known target -Dgeom and defect F-L_phys Dgeom. Substitution of N_i I=a_i gives its denominator-free complete V source. This is correct at the complete zero. The direct endpoint estimate B4.2 already had no such denominator, so that cancellation supplies no independent improvement. The comparison is between the ACTUAL quantities

    direct: C_full ||F||,
    linear physical trial: ||G_S Dgeom|| + C_full ||F-L_phys Dgeom||,
    B current-low trial: ||G_S(hhat_F,jhat_F)||
                                  +C_G delta^-15 Ewall,

with the corresponding complete control/source/center costs appended in the same norms. No ordering follows from the separate bounds available. A claim that either actual candidate is worse, or necessarily better, would exceed the evidence.

## 6. Failure record and surviving scope

The genuinely source-resolved feature of B003 survives: exact treatment of BOTH actual Q directions and an O(epsilon_b^2) comparison of its approximate and true 2x2 control matrices, under the explicitly paid old norm margin. It does NOT survive as a second-order error for both walls on F. The entire geometry error in B4.4 remains first order in T-T0, and the target-specific contraction/cancellation needed to improve it is UNKNOWN.

No different available complete-source estimate has been identified in the read exact material that closes B4.5 and the canceled strong trial cost without reverting to U1. This is the concrete mechanism boundary for this author. Stop generic iterations and preserve the failure; it is not a general impossibility result.

Exactly one first unpaid arrow: a quantitatively useful enclosure of the actual correlated all-tail defect B4.5 together with its canceled strong trial cost, sufficient for the complete physical step budget above. New geometry, new augmented or zero-control states, broader protection, I=p, CB and SC all have zero claimed increment.

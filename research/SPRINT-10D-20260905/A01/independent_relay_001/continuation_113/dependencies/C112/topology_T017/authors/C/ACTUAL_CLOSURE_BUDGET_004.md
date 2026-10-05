# Full physical correction test and cumulative budget

The result of this test is a precise unresolved input, not a new chart theorem. The complete old iteration already passes this test inside its original seed neighborhood. The formulas below identify what a genuinely new current-state estimate must replace. They do not relabel ordinary Newton bookkeeping as M3.

## Exact proposed correction at the same S0

Work temporarily in the actual UNcentered frame of S0, recovered by the inverse of its single exact translation and phase. For each fixed external (t,u,chi), the incident during the internal correction is (1-t)q0(u,chi)+t p+sum c_j Q_j(u,chi), with c_j REAL. Its u,chi are held fixed only during that internal correction. Center the resulting walls and fields by their actual moment map. This is a gauge choice for the same physical equations, not an expanded domain or a new free center control. If one instead iterates in centered coordinates, equations (7)--(14) in OFF_ZERO_FULL_PDE_DERIVATION_002 must be retained at every step.

At each trial geometry recompute the complete outgoing A field and its whole outer residual F=e^-i chi U|B, with actual phase-normal derivatives a,b. Set

    Rproj f=(zeta f^#-conjugate(zeta)f)/(2iv),
    Sproj f=(f-f^#)/(2iv), b_R=Rproj b, b_S=Sproj b,
    J_b f=Sproj f-(b_S/b_R)Rproj f,
    F_j=e^-i chi Tr_B U_A[Q_j].

Use the exact full projected system

    P_nonconstant {J_b E(a h_A)-sum d_j J_b F_j}
                        =P_nonconstant J_b F,
    h_B=-Rproj[F+sum d_j F_j-E(a h_A)]/b_R.                (1)

All equations are real on the physical slice. The constant factor v alpha/gamma of C095 may be included on both sides without changing this system. The two low coordinates are retained; P_nonconstant does not discard an independent physical row, because its weighted constant is treated by the actual shell flux. The exact normalized high rows and both low rows have their current Q factors as in C105 (T1), not the seed modulus powers.

The operator in (1) is NOT the complex transfer E. Its inverse requires the actual reflected phase-normal composition and actual full control response columns. A finite core inverse cannot solve (1). The source-space Gamma of C111 is not an inverse of (1).

Given a solution of (1), realize BOTH normal velocities in the same meridian map. With g_A=h_A/(Q sqrt(J_Q)), g_B=h_B/sqrt(J_1), and their even real Laurent coefficients A_n,B_n,

    dQ=Q(A_0-B_0), f_0=B_0,
    f_n=2(B_n-Q^n A_n)/(1-Q^(2n)),
    f_-n=2(Q^n A_n-Q^(2n)B_n)/(1-Q^(2n)), n>=1,
    Xi=w Phi' f.                                        (2)

Both means are present, Q is geometric modulus, and Q_j are distinct entire incident controls. The real update is Phi+Xi,Q+dQ,c+d. Re-solve the actual exterior on the updated A. Its residual F_new is not obtained by substituting a finite field jet. The polar divided differences, true area and normal factors are retained by the actual meridian embeddings.

## Conditional bound with the missing data exposed

To certify a new domain, one needs on a whole ACTUAL trial-state ball:

1. A full real inverse bound K for (1), on the complete critical spaces with H-D>=sigma_min>0, including both low rows; a full-ellipse multiplier bound for b_R^-1; and actual normal/control multipliers.
2. A meridian reconstruction bound B_step<=C_L K delta^-15 e, e=||F||_(H,1/4), where B_step includes Xi in E_(H-3delta), dQ and both d_j. Constants also pay the chosen normalized rows.
3. A bound M_R for the COMPLETE physical residual map into A_(H-4delta)^(1/4), on the complex path disk |eta|<r_* delta/B_step. r_* must pay actual A and B forward inverses, complex chart and branch margins, source compact, log-modulus clearance and pole disks. Existence of a real forward inverse alone does not give this disk at the large angular width.
4. A tangential remainder bound C_T K delta^-10 e^2; and a lower bound beta_*>0 for |integral Im(conjugate(zeta)b_new)dS|, with L1 norm of b_new bounded by B_flux on the actual updated surface.

For B_step=0 no update is needed. Otherwise require B_step<=r_* delta/2. Cauchy's formula on a radius at least 2 yields for the second-and-higher physical remainder at eta=1

    ||E_Taylor|| <= 2 M_R B_step^2/(r_*^2 delta^2)
                 <= 2 M_R(C_L K)^2 r_*^-2 delta^-32 e^2.  (3)

The radius may be approached from below if only an open disk is available. One can require a strictly larger than 2 radius without changing the argument. Add the tangential term from (2). The real projected equations leave exactly zeta c_*+E2, with c_* real. The actual shell flux then gives

    |c_*|<=B_flux C_emb beta_*^-1 ||E2||_(H-4delta,1/4).

Here C_emb is the explicitly required embedding into C0 on that positive width. Therefore, with the norm of the constant function retained,

    e_new <= [1+||zeta 1|| B_flux C_emb/beta_*]
       [2M_R(C_L K)^2/r_*^2+C_T K] delta^-40 e^2,          (4)

measured on H_new=H-8delta, for 0<delta<1. Passing to that smaller width also pays all chart conversions in the old argument. Equation (4) is a closed estimate for ACTUAL recomputed physical residuals, conditional on the listed data. It never assumes R lies in a two-column Gamma class. These are quantitative current-state inputs, not supplied values.

Inside the exact old domain, C095 an:real-inverse/an:complex-Q and C105 U1--U18 supply precisely such uniform data from seed perturbation. Outside it, neither C109 nor C111 supplies item 1, and C111's short collar alone does not supply item 3 at the required H. Thus substituting new letters for these constants is not progress on the missing estimate.

The actual first open arrow is item 1 on a useful new protected state domain (with the matching critical-width physical input). This is earlier than any finite-parameter predictor contraction. If A supplies that arrow with actual constants, items 2--4 and their geometry domains must then be verified on that same ball; they are not automatic global consequences.

## Quantities that cannot be reset

For sequential correction steps with losses 8delta_n,

    H_remaining=H_start-8 sum_n delta_n,
    sigma_remaining>=H_remaining-sup_path log(1/Q)>0.      (5)

The C095 initial pass already used H0-Hinf=8delta0. At S0 a restart starts from the actually retained Hinf (or an explicitly smaller width with recorded cost), not from H0. Any later analytic regain requires a separate smoothing proof on its stated domain. Re-expanding about a different spatial center is no such proof.

Let s_A,s_B bound actual SUP displacements relative to the previous walls along the whole path. Then

    gap_new>=gap_old-s_A-s_B.                             (6)

If a generating ball of fixed radius is tracked in centered coordinates, its center is -z e3. Relative to the previous frame a safe clearance bound subtracts s_A+|Delta z|. A synchronized common translation does not change the intrinsic clearance; use either the uncentered bookkeeping or the centered bound, not both as independent physical motion. Any change of generating radius costs that change additionally.

Embedding, ball-like topology and reach need their own controls. A sufficient topological test is a compactly supported ambient displacement V with ||DV||<1. To retain a specified reach margin, fix an embedded normal tube of the old surface, restrict to half its radius, and retain the actual local derivative-invertibility and separated-pair injectivity margins of its normal map. The new normal map depends on the first two wall derivatives. Small C2 change with those margins protects a positive tube. A gap bound or mere sup displacement does not establish this check. No numerical reach is asserted here.

Source and field budgets are distinct: equations (7)--(9) in derivation002 include all t,u,chi,z,c derivatives, and the full pulled-back exterior inverse must bound the resulting fields. The unchanged outer DtN is imposed on scattered remainders; total fields keep the full incident forcing. A fixed finite far-field or angular cutoff cannot pay these terms.

On a genuinely new section one may only conclude a geometric correction cost K_G E/t from a bounded D_lambda G. The old O(E) gain additionally used D_lambda G=t D_lambda W_G; it cannot be copied without proving that factor for the new selected map. At t>=t0/2 division by the ORIGINAL t is legal but gives only a finite factor 2/t0, not cancellation. The parameter/source/field budgets keep that distinction.

## Outcome

There is no newly instantiated K,r_*,M_R,beta_* on a domain beyond old sufficient coverage in this author record. The calculation is a concrete test of the proposed full correction and its actual nonlinear class, with the failed substitution located. It supports a CHECKPOINT, not NEW_LOCAL_CHART, M3, or an original-p endpoint. No original target is weakened and no physical impossibility is claimed.

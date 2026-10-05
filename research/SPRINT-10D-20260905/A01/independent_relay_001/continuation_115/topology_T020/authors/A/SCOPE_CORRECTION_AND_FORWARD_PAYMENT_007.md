# A007 — ambient complex-ball adjudication and paid old-neighborhood predictor

Date: 2026-10-05 UTC. SAME Author A, same bounded attack and frozen anchor. This is an additive scope correction and follow-through, not a new discovery branch. A001-A006 and the earlier return records remain intact.

## 1. Adjudication of the exact original text

C105 PROOF Part III.1 explicitly fixes a complex neighborhood of the real u interval, a complex chi strip, and the complexified real coefficient coordinates. Part III.7 fixes ONE complex t disk and proves uniform summability and holomorphy on that common external parameter domain. C111 packet001 PROOF section 5 first invokes precisely this result, then states: "Choose disjoint Euclidean parameter balls about the two seed points, with radius2r inside the old common domain."

The relevant ambient domain is therefore the already established complex domain. There is no original definition in these passages restricting those ambient balls to a real slice. The subsequent smaller complex contraction ball is used to obtain analyticity of the root graph; it does not reduce the domain on which the preexisting selected geometry and W are holomorphic.

**Adopted scope:** the frozen radius-2r_lambda complex balls are inside U. A006 section 4's treatment of the d_lambda/r_lambda comparison as the principal missing premise was too conservative and is withdrawn as the adopted gap. A006's conditional calculation becomes applicable here. No new ball, smaller tau, moved anchor, or altered complex domain is selected.

This conclusion follows from the exact original statements, not from the root's or lead's agreement. The root countercheck in prompt_lineage/020_ROOT_COMPLEX_BALL_SCOPE_RECEIVED.txt and the two subsequent same-role steering messages caused this reread but are not mathematical premises.

## 2. The exact majorants and the SAME norm

Use T for the original C105 complex t radius and U for its complex lambda neighborhood; tau_old<=T and t0=tau_old/4. Let

    Gnorm(xi-xi_seed)=||Phi-bw||_(12,H_infty)+|Q-qbar|.

This is the actual C105 logarithmic-derivative geometry product norm. Restriction to a fixed smaller permitted H_f only decreases it. Do not replace it by A004's divided-by-bw norm without its conversion constants.

Let B_xi denote the actual nonnegative uniform SUMMED geometry majorant in U18 at the retained norm, bounding sum ||Delta Phi_n||+sum |Delta Q_n|. Let

    B_src = sup_(|t|<T,lambda in U)
        [||t(p^+-q0^+(lambda))||_L
                       +||t(p^--q0^-(lambda))||_L].       (7.1)

All initial sources have c=0. Let B_ctrl>=0 be the separately reserved majorant for the source changes caused by the accumulated controls. The actual last smallness choice in U17-U18 places these nonnegative geometry/source majorants strictly inside half the COMPLETE eps0 neighborhood. In particular the inherited comparison used here is

    B_xi+B_src <= B_xi+B_src+B_ctrl < eps0/2.      (7.2)

This is the U18 half-reserve in the SAME norm defined in III.1, namely geometry plus BOTH source differences, not a new smallness choice. A006's displayed coarse upper bound involving delta^25 can be larger than the particular majorant used to implement (7.2). One must not replace B_xi in (7.2) by that enlarged displayed bound and infer that the half-reserve still holds. The exact delta^25 summation is retained as a valid estimate; the old actual reserve, rather than that extra enlargement, is used for the present comparison.

The c=0 predictor does not consume B_ctrl. This uses a nonnegative triangle-inequality budget, not the generally false assertion that deleting a control term decreases the norm of a sum with cancellations.

The complete eps0 neighborhood is the original one from C105 Part I/III.1: its fixed complex Q disk, positive sigma_min, source compact with margin, branches, rotated variational/Green neighborhoods and embedding conditions have already been chosen. This argument uses that complete neighborhood, not a scalar eps bound detached from those choices. It does not enlarge eps0 or select a new inverse.

## 3. The actual parameter clearance and predictor geometry are paid

At the old root lambda_* =lambda(t0), C111 gives

    |lambda_*-lambda_seed|<=r_lambda/2,
    t0 |v_lambda|<=r_lambda/8,   v_lambda=lambda'(t0).

The distance to the boundary of the ambient complex radius-2r_lambda ball is at least 3r_lambda/2. Thus directional Cauchy estimates for the ALREADY HOLomorphic W may use this distance, by taking smaller circles and passing to the limit:

    d_lambda>=3r_lambda/2,
    kappa=t0|v_lambda|/d_lambda<=1/12.             (7.3)

For xi(t,lambda)=xi_seed+t W(t,lambda), the common-domain bound and holomorphic division give ||W||<=B_xi/T. Cauchy in t and the actual lambda direction gives

    ||W_t||<=B_xi/[T(T-t0)],
    ||D_lambda W v_lambda||<=B_xi |v_lambda|/(T d_lambda).

The actual v_xi is W+t0 W_t+t0 D_lambda W v_lambda. Hence, for the unchanged affine predictor xi_s=xi_*+s v_xi and R=4t0,

    sup_(|s|<=R) Gnorm(xi_s-xi_seed)
      <= (B_xi/T)[5t0+4t0^2/(T-t0)+4t0 kappa]
      <= B_xi[5/4+1/3+1/12]
      =5B_xi/3.                                  (7.4)

This explicitly pays the total t0 W'(t0) term. It neither differentiates unproved analytic iterates nor substitutes the curved graph at t0+s for the affine predictor. All coordinates, including Q, are retained.

Furthermore, on this same complex disk,

    |lambda_s-lambda_seed|
       <=r_lambda/2+4t0|v_lambda|<=r_lambda.       (7.5)

Thus the source is evaluated inside the SAME ambient complex 2r_lambda ball, with at least r_lambda of remaining parameter clearance. No analyticity radius of the root graph at t0+s is required to evaluate this explicit affine predictor.

## 4. Both actual source differences and the combined half-reserve

For both continued signs, with c_s=0,

    q_s^+-=(1-t_s)q0^+-(lambda_s)+t_s p^+-,
    q_s^+--q0^+-(lambda_s)=t_s[p^+--q0^+-(lambda_s)],
    t_s=t0+s.

Define D_src=sup_(lambda in U)(||p^+-q0^+||_L+||p^--q0^-||_L). Because these differences are exactly linear in t on the original product domain, B_src=T D_src, with suprema interpreted as limits if the disk is open. Equations (7.5) and |t_s|<=5t0<=5T/4 therefore imply

    sup_(|s|<=4t0)
      [||q_s^+-q0^+(lambda_s)||_L
                           +||q_s^--q0^-(lambda_s)||_L]
           <=(5/4)B_src.                         (7.6)

The source may have |t_s|>T; that does NOT assert a section value at this t. It is its explicit polynomial formula, whose actual input norm is bounded by (7.6). The forward small-state hypotheses depend on the geometry and source difference, not on an independent requirement that this affine source's t lie in the section-construction disk.

Combining (7.2), (7.4) and (7.6), in the exact III.1 norm,

    eps_pred <=(5/3)B_xi+(5/4)B_src
             <=(5/3)(B_xi+B_src)<5eps0/6<eps0.    (7.7)

Thus the old COMPLETE small-state forward neighborhood IS paid on the unchanged predictor for |s|<=4t0. In particular there are real predictor segments with 3t0<S<4t0 protected by this old forward geometry/source neighborhood. A006(6.7), when epsilon_geo is the corresponding geometry component of this complete common reserve, is no longer the adopted first open arrow.

If a separately chosen smaller physical norm/chart radius is desired, it must be compared with its own norm conversion; (7.7) specifically pays the original common neighborhood. We make no claim that every optional explicit sufficient CFIE or radialization inequality in A004 has separately passed. Those more conservative extra guards are unnecessary for using the already proved complete C105 forward theorem on (7.7).

## 5. Fixed smaller positive-width full norm from the paid old operators

Choose ONE fixed smaller output width H_f<H_infty in the jointly permitted old positive-width range, with H_f-D(Q)>=sigma_min'>0 for Q in the same protected disk; retain the old strict source and pole margins. No new large width or critical-endpoint claim is made. Put sigma_s=H_f-D(Q_s), p=1/4. Use the normalized Y_l0 convention

    ||f||_Y^2=sum_(l>=0) exp(2H_f l)(l+1)^(1/2)|f_l|^2.

All l including zero occur. On the real slice Y is regarded as a real Banach space. The complexification is for holomorphic bounds only.

C105 III.2 U2-U3 and IV.1 supply the COMPLETE actual outgoing transfer

    K_s=Q_s^-N M_1,s^(1/2) E_s Q_s^-1/2 M_Q,s^-1/2,
    E_s=Tr_(B_s) P_(A_s),

uniformly on A_(sigma_s)^p and at p+4. The p+4 passage uses the corrected conormal signature A_(H_f)^(17/4) -> A_(H_f)^(13/4), not an undifferentiated p input. U2's rotated variational inverse, pole disks and finite twelve-derivative coefficient estimates are protected by (7.7). The complex Q phases are diagonal unitary factors in norms; finite low Hankel denominators and the complete high tail remain inside the original Q disk.

The exact rearrangement is

    E_s=M_1,s^-1/2 Q_s^N K_s Q_s^1/2 M_Q,s^1/2. (7.8)

Q_s^N is an isometry in absolute norm from A_(sigma_s)^p to A_(H_f)^p, since H_f+log|Q_s|=sigma_s. The scalar Q_s^1/2 has magnitude |Q_s|^1/2. Every M multiplier is the actual meridian factor. There is no input/output t rescaling.

The X_L source derivative estimate on the OLD fixed larger compact gives bounded trace maps

    T_A,s:X_L -> A_(sigma_s)^p,
    T_B,s:X_L -> A_(H_f)^p.

The same assertion at p+4 follows from the source's finite derivative bounds on that compact; the compact was chosen before eps0. No real H1-to-analytic inference is involved. Denote their original uniform bounds by C_A,C_B, the two multiplier bounds in (7.8) by C_MQ,C_M1, the full K bound by C_K, and Qmax=sup|Q_s|<1. The physical total trace operator is M_s=T_B,s-E_s T_A,s, so

    ||M_s q||_Y <= C_F ||q||_L,
    C_F=C_B+C_M1 C_K Qmax^(1/2) C_MQ C_A.         (7.9)

This derives the full analytic-output bound from the actual old forward/source maps. The constants are the finite uniform constants of the already fixed complete neighborhood; no CFIE radius or new inverse is supplied as an assumption. The normal formulas in C105 IV.1 retain (Q sqrt J_Q)^-1, J_1^-1/2 and both actual areas, and bound their p+3 spaces. At both poles the same removed divided differences and fixed pole disks apply. U4-U7 keep the means, the whole source/phase columns and all high/low couplings. Thus none of those factors was dropped to obtain (7.9).

Let B_0=sup_(lambda in the old parameter compact)||q0^+(lambda)||_L, finite for the actual regular templates. Since chi_* is real,

    ||Rpred(s)||_Y <= B_Y,
    B_Y=[exp(4t0|omega|)/|zeta_*|]
                                  C_F [B_0+(5/4)B_src],         (7.10)

where omega=chi'(t0). This is the shared raw normalized residual e^(-i chi_s) M_s q_s^+/zeta_*. The minus family is used for the complexified real estimates but is not substituted for the physical outgoing plus field.

The source values and derivatives required in A006's actual boundary Green formula are likewise bounded by this same X_L compact with its reserved margin. Its conormal includes j_A and its test wave is the full regular solid mode. Hence its coefficient formula remains an exact representation of the current field. Here (7.8)-(7.10) sum the all-degree propagation directly; it is unnecessary to claim that an arbitrary independently chosen A004 tuple (eta,L0,L1,H_e,A) has passed. Both are old methods, and the actual current applicability of the C105 route is now paid.

Norm holomorphy into the fixed Y follows from C105 IV.3's complex-center fixed-space construction and overlap uniqueness, or the same local variational resolvent and analytic compositions on the protected compact. The varying sigma_s above is a norm-estimate device, never claimed to be a holomorphic scalar. The strict reserve in (7.7) and parameter clearance in (7.5) give a neighborhood of the closed predictor disk for these maps.

The real material chart and once-only center are C105 Part V and A003: both full walls remain in their real geometric neighborhood, the source compact survives the synchronized translation, volume stays nonzero, and only the scattered field is outgoing. For real s the centering phase preserves the residual norm; its effect on a fixed real core map is still included as in A003. A complex centered bound, if used, also includes the bounded analytic center phase and is not silently equated to the raw one.

## 6. Paid finite Q3 bound, unpaid useful signed return

Rpred(0)=Rpred'(0)=0 at the actual old root and tangent. For R=4t0, the complete holomorphic map just established and (7.10) give the exact remainder bound

    ||Q3(s)||_Y <= B_Y/[R^3(1-|s|/R)],  |s|<R.   (7.11)

This is A005's coefficient estimate, now with its domain paid through the original complete forward neighborhood. It concerns exactly the third physical derivative in A003, including P_A[g3] and all mixed wall/source/phase terms. It is not only the direct third derivative of the source. All norms are at the fixed smaller positive H_f.

For the actual old real compatibility map K_* and invertible G_* at a common permitted width, the signed base identity K_* Q2=(t0/2)G_* lambda''(t0) gives the EXACT finite old-core demand

    a_req(S):=t0^-1 G_*^-1 K_* Rpred(S)
       =(S^2/2)lambda''(t0)
                          +(S^3/t0)G_*^-1 K_* Q3(S).          (7.12)

This demand is only the correction predicted by the old linear core coordinates, not an actual nonlinear correction at the changed geometry. Its cubic part has the honest unsigned bound

    ||a_req(S)-(S^2/2)lambda''(t0)||
      <= [(S/R)^3/(1-S/R)] ||G_*^-1 K_*|| B_Y/t0. (7.13)

No favorable sign, cancellation with the quadratic term, small factor t0, or full real recovery follows from (7.13). The full cubic mixed identity and exact flux constraints in A003 remain, and the changed current columns/whole moving-wall return must still be used in any finite correction. The lead's secant beta factor is not present in this affine predictor and has not been used.

**Exactly one remaining first open arrow:** obtain a useful signed bound for the complete demand (7.12), with the actual finite changed-geometry/real-recovery error controlled, that fits the remaining true source and chart budget for some 3t0<S<4t0. In the old core coordinates its first size comparison is

    ||G_*^-1 K_*[S^2 Q2+S^3 Q3(S)]||
                                     < t0 B_core(S),          (7.14)

where B_core(S) is the actual remaining allowance from the full source/geometry/width/flux correction budget, including the predecessor's R_x r_chart restriction. It is not a freely supplied constant. Even (7.14) alone would not be a nonlinear recovery theorem; the current derivative, range, flux and remainder bounds must realize that allowance. Neither a favorable bound for (7.12) nor such realization has been proved here. This is missing useful quantitative correction, not a physical obstruction or an artificial unscaled 1/t0 impossibility claim.

## 7. What this changes and what it does not

The forward predictor is now protected on |s|<=4t0 INSIDE the old complete small-state neighborhood. Thus a real forward segment can reach t=t0+S>tau_old without changing tau_old. This is a genuine applicability correction to A006 and to the initial RESULT.md, and a useful domain payment for the full remainder estimate.

It is not an enlarged complete inverse regime: (7.7) stays inside the already proved eps0 neighborhood. It need not extend the old sufficient SECTION t radius T; the texts do not compare 5tau_old/4 with T more sharply. When 5tau_old/4<=T all these absolute t values are already inside that old t disk. When they exceed T, the affine input can still fit the old small-state norm ball, but no section value or new matched zero at that t has been obtained.

Actual new matched states: zero. Useful signed finite return: unpaid. Complete nonlinear real correction: unpaid. G2/M3/original-plane endpoint/CB/SC resolution: none. The terminal verdict remains CHECKPOINT, with the first open arrow advanced from the erroneously retained ambient-radius guard to the complete signed return and real recovery.

Reproduction: reread C105 III.1, III.7, IV.1/IV.3 and V plus C111 section 5; use the same nonnegative U18 half-reserve, verify (7.3)-(7.7), reconstruct (7.8) in all degrees and apply the original X_L trace bounds. Then use Banach Cauchy on the actual fixed-width forward map to obtain (7.11). No new numerical certificate, model, service, inverse, anchor or tau was used. The earlier drafts remain historical; this dated addendum controls their ambient-domain applicability conclusion.

## 8. Endpoint-estimate versus smaller-output clarification

Keep the OLD uniform-estimate width interval exactly as written in C105 III.1, H>=H_infty. To implement section 5 without extending that interval, take H_g=H_infty and sigma_g(s)=H_g-D(Q_s) in (7.8)-(7.9) and in the definitions of C_A,C_B,C_MQ,C_M1,C_K. These are estimates in A_(H_g)^p supplied by the original endpoint theorem on the original E_(H_g) geometry ball. Then restrict contractively to the requested fixed Y=A_(H_f)^p, H_f<H_g. Thus the same B_Y in (7.10) bounds the smaller output.

For norm holomorphy and parameter Cauchy, use only the fixed smaller H_f, through C105 IV.3 with an actual positive spare delta between H_f and H_g. The local sigma_c there is fixed at a complex center and its reserved terminal width remains below H_g. This proves local norm holomorphy into Y; overlap uniqueness identifies the actual forward map throughout the protected predictor disk. The endpoint uniform bound and the smaller-width holomorphy together justify (7.11).

Accordingly, the appearances of H_f as the estimation width of U2-U3 in section 5 should be read using this endpoint-then-restriction implementation. No uniform theorem below its stated width interval is imported, and no norm-holomorphy assertion at an unreserved critical endpoint is needed. This clarification preserves the preceding draft and does not change its paid predictor budget or its final open signed-return arrow.

# C119 author C — signed nonlinear compatibility and complete payment boundary

AUTHOR_RESEARCH, append-only draft005. This closes the already pursued nonlinear/signed alternative; it introduces no predictor, new physical state or generic inverse variant. Same actual S_b,t_b,c_b,V,Dcal,F throughout. The canceled F is never reduced by the old geometric W again.

## Actual K check, including a retained signed radiation term

Read lead/005_K_COMPATIBILITY_AND_FINITE_TEST.md and refs/ROOT_ANALYTIC_TEST_002.md in full. On their actual local Cartesian radial/source test, write t=t_b and

    R_0=0, R'_0=-t F, R''_0=-2F+t K.

K=K_B-EK_A has the complete explicit U0 third derivative, actual Hess Dcal and -2 Z.grad P_A[Rhat_A] terms stated in ROOT_ANALYTIC_TEST002. This use is at the anchor; no extension of Dcal into solid and no zero trace for its separate off-zero continuation is assumed. This record independently checks the nonlinear flux consequences, rather than independently certifying every analytic norm premise of that K representation.

For the ACTUAL material pullback let m=kappa_B H_B+div_B tau_B, where Z_B=H_B nu_B+tau_B is the actual radial endpoint velocity, kappa_B=div_B nu_B. Put

    Phi_b(z)=integral_B Im(conjugate(z)b)dS.

The shell identity integral_Bs Im(conjugate(R_s)b_s)dS_s=0 is true because each U_s solves its own actual exterior and has zero inner trace. Its first derivative at zero gives Phi_b(F)=0. Its second derivative is

    0=Phi_b(R''_0)+2 integral_B Im(conjugate(R'_0)(dot b+m b))dS,

so, with the displayed R''_0,

    Phi_b(K)=2 integral_B Im(conjugate(F)(dot b+m b))dS.   (N1)

All R_0 terms vanish only at this anchor. dot b is the MATERIAL derivative of the A-field normal on B, not the normal of the independently zero-wall B-field on a nonmatched path. Thus K has not been granted homogeneous anchor compatibility.

There is a concrete signed source substitution in N1. At the zero anchor C112's full normal derivative gives

    dot b=partial_nuB W_A-kappa_B H_B b+tau_B.grad_B b.

On B's WHOLE exterior, W_A has incident V and actual value

    W_A|B=-b H_B-tF.

Own-exterior uniqueness therefore gives, without evaluating a B-field in its solid,

    partial_nuB W_A=N_B V-Lambda_B(b H_B)-t Lambda_B F.

Adding the actual area term cancels curvature but retains tangential transport:

    dot b+m b=N_B V-Lambda_B(b H_B)-t Lambda_B F
                                             +div_B(b tau_B).  (N2)

Combining N1–N2 with record004's actual outgoing energy q_B(F) yields

    Phi_b(K)=2 J_actual-2t q_B(F),                       (N3)
    J_actual=Im integral_B conjugate(F)
                   [N_B V-Lambda_B(b H_B)+div_B(b tau_B)]dS,
    q_B(F)=Im integral_B conjugate(F)Lambda_B F dS
           =||K_B^far F||_L2(S2)^2>=0.

Here K_B^far denotes the far-field map, NOT the boundary quantity K_B in the definition of K. Consequently Phi_b(K)<=2 J_actual on the real slice. The sign of the radiative term is fixed: it is MINUS 2t q_B(F). This is the combined actual signed/nonlinear calculation of this lane. Its tangential term may also be written -Im integral_B b tau_B.grad_B conjugate(F)dS; the surface is closed and the actual area is used. The integration by parts does not delete that term or its derivative cost.

The entire source is exactly V=p-q0+d_b,1 Q1+d_b,2 Q2. Neither Q column nor the plane's high modes are removed in N2/N3. No Helmholtz real-part positivity is assumed. On complex states use the C105 paired bilinear continuation; the real inequality in N3 is not an estimate on complex geometry.

## What the signed calculation pays, and what it does not

The available direct source bound is, for instance,

    |J_actual|<=||F||_L2(B)
       (||N_B V||_L2+||Lambda_B(b H_B)||_L2
                                      +||div_B(b tau_B)||_L2).  (N4)

Every factor in N4 is the actual field or multiplier. The conormal and tangential terms require the correct higher input or a positive width loss. Estimating them by old forward/normal constants gives the same old products. No source-specific estimate of their signed correlation with F was found. Dropping the negative term in N3 only bounds one scalar compatibility defect, not the full K or F. Using N3 to bound q_B(F) would require quantitative control of BOTH J_actual and Phi_b(K); and even a radiation bound is not a strong analytic response bound.

Thus the unsupported substitutions are precise: assuming K is compatible because it has a prefactor t; dropping -t Lambda_B F from the normal derivative; or using this scalar signed relation as a bound for the entire normalized high load. None is used. Missing estimates do not show that this F or continuation is impossible.

## Concrete finite-step comparison on the same test, without a new predictor

Suppose the local radial test has independently paid a common complex disk |s|<=r_path, the same smaller residual space Y_h, and M_R=sup||R_s||_Yh. Ordinary real forward solvability or convexity of the old meridian ball is not a proof of those radial-path premises. In that case the exact third-and-higher Cauchy remainder obeys, for |s|<=r_path/2,

    ||Rem3(s)||_Yh<=2M_R(|s|/r_path)^3,
    R_s=-(ts+s^2)F+(ts^2/2)K+Rem3(s).                  (N5)

The first two terms stay correlated. For positive s, the F coefficient is -(ts+s^2), not a reduced linear coefficient. A necessary certificate target for the old correction mechanism is a bound

    e_trial(s):=||-(ts+s^2)F+(ts^2/2)K||_Yh
                                  +2M_R(s/r_path)^3 <= e_cap. (N6)

The correction must use the ACTUAL residual at the new actual geometry. It may not apply the anchor complete response inverse to K as a free load; N1–N3 identify the missing compatibility term. Nor are the separate Taylor summands each assigned the current physical weighted constant.

No such improved full-vector bound, independently paid new disk or new e_cap was produced by N3/N4. The unchanged old bounds may certify sufficiently small old-domain steps; those are already covered by the original section. No positive s outside its whole actual coverage is certified here. No decimal or exact new endpoint is fabricated.

For the affine product-coordinate alternative, use record003's CORRECT sign F=-R'_ch(1)/t^2+L(delta h/t^2), delta h=h_ch-h_rho. Its precise inner product term deltaQ deltaPhi' is retained. Any useful bound for the chord derivative must also pay G(delta h)/t^2 in the SAME correlated strong response. It is not a free coordinate change. A full radial chord and an affine meridian chord are different paths with different accelerations and remainders.

## Full physical payment retained

Let D_Phi,D_Q,D_c denote the total strong meridian/modulus/control costs of an actual test followed by all nonlinear corrections. The following conditions are retained, not asserted to pass for a new step.

| Quantity | Exact dependency/payment still required |
|---|---|
| Path radius and residual | r_path and M_R on one actual complex path, source and output space; real legality alone is insufficient |
| Radius, nesting and gap | C0 wall displacements smaller than remaining radius and both-wall gap; positive actual radial functions throughout |
| Reach and embedding | C2 and distant-chart separation bounds; a C0 gap does not protect reach |
| Entire fluid exterior | Source/seed singularity remains inside A, support compact remains internal, fixed enclosing-sphere clearance paid; full outer DtN forcing retained |
| Sources | Both real controls and their full Q_j responses; complete p-q0; moving labels/center retain c_j Q'_j, c_j Q''_j and 2c'_j Q'_j |
| Normal and area | Own-exterior N_i, actual a,b, current J and dS; off-zero b=partial_nu U_B[I]+Lambda_B R and derivatives |
| High/low solve | Whole normalized high inverse, both Q high returns, both low rows and current weighted constant; no finite-mode or diagonal substitute |
| Flux scalar | beta(S)=int Im(conj(zeta)btilde)dS, or paired complex scalar, remains nonzero with actual moving normal/area/source bound |
| Strong geometry | Both Laurent means, dot Q, poles and M,J branches; thirteenth Phi derivative paid by spare width; actual full coefficient sum or unchanged C delta^-15 recovery |
| Chart acceleration | Radial Cartesian acceleration0 does not imply normal-graph acceleration0; affine Phi,Q inner acceleration includes 2(dot Q/Q)D Xi+(dot Q/Q)^2(D^2 Phi-D Phi); retain R_x r_chart |
| Cumulative width | Original delta^-40 nonlinear cost and exactly 8delta0 iteration loss, in addition to all source/transport/strong-recovery losses; no restored width |
| Center | z'=Vol(A)^-1 int(y3-z)H_A dS in the uncentered frame; z'' includes the quotient -2(V'/V)z' term; translate BOTH walls and ENTIRE source with phase once |

For the unchanged iteration, A_*=max(1,C_N)delta0^-40 2^80 and the residual cap includes 1/(2A_*), c_step delta0^16 2^-16, remaining geometry divided by its complete summed recovery constant, and source/modulus/control/flux/branch caps. The summed strong correction is bounded by C_G delta0^-15 2^15 e_trial/(1-2^-25), and the summed modulus/control cost by C_c e_trial/(1-2^-40). These are the original paid comparisons, not new numerical constants. All quantities need one simultaneous width and domain binding before N6 is executable as a new step.

## Whole old coverage and closest precedents

C095 central.tex local-section statement/proof covers a WHOLE X_L input ball around q0 for the full real parameter cylinder, with all selected controls and geometries. C095 an:conformal-correction/complex-Q/iteration proofs retain both means, complete tails, full nonlinear flux and the total width budget. Those used proofs were read at the exact manifest aliases.

C105 PROOF III.1–7 gives the WHOLE small complex state neighborhood, not merely the selected t disk: epsilon=||Phi-bw||_(12,H)+|Q-Qbar|+||q^+-q0^+||_L+||q^--q0^-||_L, with fixed positive sigma, poles and log-Q margins, full U1/U11 inverse, both source slots and actual Q returns. IV.1–3 fixes the endpoint input orders, complete high and low normalization, and equality across widths. V gives physical/source/center recovery. VII keeps high response and both Q columns. IX.7–8 already supplies protected finite actual local motion inside its paid parameter and state region. These sections were read in full as used; their remaining seed/certificate dependencies were not re-audited here. No acceptance is inherited.

C117 lead004 already identifies the source-specific normalized section derivative and its old strong-space cost. C118 C002 already pays the full Laurent and finite-step budget. Neither t_b=tau_old/4, a chosen root box, u=0.09 nor a smaller output width is a maximal boundary of the old result. Recentring or moving to another test parameter within these domains is not new protected coverage.

Current comparison: A003/A004, read in full AFTER record004, contains the stronger two-real-component stress and rank-safe moment lower bounds; record001's scalar and record004's stress pairing overlap that interface and are not counted again. A's result supplies no evaluated positive lower bound or strong upper bound. B002, read in full, proves an old-wider-domain two-width range statement; its same-source substitution has no stronger estimate than direct solving at that old wider width. These are author derivations, not nonauthor acceptance or new premises about physical impossibility.

## Decision and single first open arrow

No executable NEW finite step or improved complete strong estimate remains in this lane's calculated evidence. The signed N3 is a useful exact omission check but does not pay N6 or the full wall cost. Close this energy/nonlinear method at this researched boundary; do not continue it through generic higher Taylor orders or smaller-step relabeling.

Single first open arrow: a quantitatively useful bound on the SAME actual correlated residual AND complete strong real response -> simultaneous finite-step caps on a protected region exceeding the WHOLE old state/complex/input coverage. It remains unproved, not refuted.

Reproduction: differentiate the real shell flux twice; substitute the complete B trace of W_A in its own-exterior normal formula; cancel curvature only after adding area; apply outgoing imaginary flux for the signed term; compare N5/N6 and every table row with the read old domains. No new mathematical computation, external search, verifier, numerical scattering, optimization, helper or state was requested.

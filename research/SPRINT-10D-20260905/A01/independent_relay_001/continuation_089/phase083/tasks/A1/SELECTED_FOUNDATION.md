# Selected physical foundation for the width-4 departure

RH_MODE=RETHLAS_ONLY. Author mathematical foundation, extracted from the reviewed full A1 derivation without its first-step calibration claims. Selected physical inputs are MINIMAL_WIDTH4_INPUT.json; full numerical statement and proof binding are FINAL_DEPARTURE_PROOF.md. Original target remains unresolved.

Source PROOF.md SHA256: 94af414eee8007a149551f63beabbff9165499db7e377e74197d7418ddbda113. The only textual specialization in the extracted sections is the selected input-file sentence.

## 1. Exact geometry, normalization, and hypotheses

Choose an orientation-preserving orthogonal O with O e3=d and y=k O^T x. In y coordinates use k=1 and p(y)=exp(i y3), coefficient exactly one. The two complete obstacles have centers c±=±2e3 and boundaries c±+r±(mu) omega, mu=omega3, with r=6+sum beta_j B_j^8((mu+1)/2). The selected current and new beta are the exact finite-decimal strings in MINIMAL_WIDTH4_INPUT.json, sides.plus/minus.current_control and new_control. Current/new primal and selected derivative coefficients are in the same compact fixture. All controls in this proof are exact rational differences newbeta−oldbeta, not the separately rounded optimizer eta.

Every coefficient is in [-1/5,9/5]. Thus 29/5≤r≤39/5 and |grad_S r|≤8. About its own center, (y−c)·nu=r²/sqrt(r²+|grad r|²)>29/10 and |y−c|<8. Area A<512 pi: the density r sqrt(r²+|grad r|²)<128. The original uniform geometry proof also gives reach>3/20, support inside B10, connected exterior, and fixed exclusive balls with own clearance≥1/20 and opposite clearance≥29/20. These are scope restrictions for this candidate family only. The coefficient segment stays in this box. The obstacles have substantial overlapping material, including B_(19/5). There is no separately prescribed disconnected fixed common component C_bg; neither obstacle is a component of the other. Each complete direct solve retains all its own material and wall.

Use s(r theta)=exp(ir)f(theta)/(4 pi r)+O(r^-2), so f=4pi FF1. Physical far fields at fixed original k,d are k^-1 f(O^T theta). Norms and point errors below divide by k; physical normal velocities divide by k. Actual geometry and the coefficient-one plane transform exactly under this change of variables. No change of the target k is made.

Let q_j=partial_nu U_j denote each COMPLETE physical total-field Neumann trace. For a given current obstacle, F maps outgoing Dirichlet boundary data to its f-normalized complete far field. It is used on arbitrary data solely for forward error estimates; physical shape controls below are real and retain the prescribed source −h q.

## 2. Exterior foundations and exact derivative

The complete C087 SUBMITTED_PROOF_REQ3.md Appendix A was read, including the outgoing representation, Rellich argument, connected-exterior uniqueness, combined-layer existence at every real k, and smooth parameter dependence. The complete phase074 SUBMITTED_PROOF_REQ2.md Appendix F0 §§1–3 was read for its explicit multiplier; its proof is summarized with all constants in §3 below. No verifier label is a mathematical premise.

For a smooth real vector field V supported near a complete wall, use T_t=Id+tV, identity near a fixed enclosing sphere. Pulling the total-field variational problem back to the fixed exterior gives coefficient matrices det(DT_t) DT_t^-1 DT_t^-T and det(DT_t), unchanged outer outgoing DtN, and unchanged incident forcing on that sphere. The fixed exterior inverse exists by the complete combined-layer/uniqueness construction. A norm-small perturbation Neumann series proves local differentiability, indeed analyticity in t, of the pulled field. Local boundary regularity then identifies the Euler derivatives on the whole wall. This existence argument is not used to claim a quantitative uniform inverse or remainder constant.

Differentiating U_t(x+tV(x))=0, using grad U=q nu on the complete wall, yields

    v|Gamma = −h q,  h=V·nu,  (Delta+1)v=0, v outgoing.

For the current radial coordinates, V=eta omega and

    h=eta a,  a=omega·nu>0,  partial_r U=a q,
    v|Gamma=−eta partial_r U=−h q.

Hence the two-sided real Jacobian is exactly

    J(eta+,eta−)=F+(−h+q+)−F−(−h−q−).

Both traces and both full direct problems are retained. No opposite-wall value is read inside material and no independent complex loading is optimized.

For later use, differentiating again along this straight material path gives

    z|Gamma=−2 V·grad v−V^T(D²U)V.

Put tau=V−h nu, H=div_Gamma nu, and II(a,b)=a·(D_b nu). On the wall,

    U_nunu=−Hq,  D²U(tau,nu)=tau·grad_Gamma q,
    D²U(tau,tau)=q II(tau,tau),  grad_Gamma v=−grad_Gamma(hq).

Substitution cancels the two tangential derivatives of q and proves

    z|Gamma=−2h Lambda_ext(−hq)
      +[Hh²+2tau·grad_Gamma h−II(tau,tau)]q.                 (2.1)

This is the actual Euler second derivative at the nonspherical current wall. The tau terms cannot be omitted when radial coordinates are used. For a pure fixed normal graph tau=0, (2.1) reduces to the familiar normal formula. Each Lambda_ext is the complete exterior map, including all feedback. A pointwise Hessian formula alone is not a uniform Taylor remainder estimate.

## 3. An explicit reciprocal response bound, including the forward point

For an outgoing solution w with complete boundary value b, the full multiplier from the cited Appendix F0 gives

    ||partial_nu w||_2 ≤ C1 ||grad_Gamma b||_2+C0||b||_2,
    C1=2R/a0+sqrt(R/a0),  C0=2(1+R)/a0.

Here R bounds |y−c| and a0 bounds (y−c)·nu below. The real vector multiplier

    Q=2Re[((y−c)·grad(conj w)+conj w+i|y−c|conj w)grad w]
      −(y−c)(|grad w|²−|w|²)

has divergence |w_r−iw|²+|grad_tan^r w|²≥0. Its integral on a large sphere tends to zero by the outgoing expansion. Decomposing grad w into its normal and tangential parts on the entire wall gives H0²≤R G²+2 B H0, where H0²=integral ((y−c)·nu)|partial_nu w|² and B≤[R G+(1+R)||b||]/sqrt(a0). The positive quadratic root yields the constants above. In the complete box C1<8 and C0<7.

For every observation theta, let P_theta(y)=exp(−iy·theta) and let U^theta=P_theta+s^theta be its full physical sound-soft solution on the SAME obstacle. This is a reciprocal testing field, not a replacement incidence or extra matched measurement. Its normal trace Q_theta obeys

    ||Q_theta||_2 ≤ ||partial_nu P_theta||_2
       +8||grad_Gamma P_theta||_2+7||P_theta||_2 ≤16 sqrt(A). (3.1)

The exact outgoing representation gives

    f_w(theta)=integral_Gamma [b partial_nu P_theta−P_theta partial_nu w].

The outgoing Green identity between w and s^theta has zero infinity term and gives integral b partial_nu s^theta+P_theta partial_nu w=0. Thus

    f_w(theta)=integral_Gamma b Q_theta.                    (3.2)

Equations (3.1)–(3.2) prove, for every smooth b,

    |f_w(theta)|≤16 sqrt(A)||b||_2,
    ||f_w||_L2(S²)≤16 sqrt(4pi A)||b||_2.                  (3.3)

These constants are uniform throughout the frozen coefficient box, including every observation theta=d. A complete wall value bound sup|b|≤b0 therefore gives

    sup_theta|f_w|≤8192pi b0,
    ||f_w||_2≤8192pi sqrt(4pi)b0.                          (3.4)

Unlike a finite angular fit, (3.3) bounds all omitted physical modes simultaneously.

An optional explicit H² estimate is also available. Let L_i be the three rotation vector fields in theta. Because |y|<10, incident derivatives satisfy |L_iP|≤10, |grad_y L_iP|≤11, |L_iL_jP|≤110, and |grad_yL_iL_jP|≤131. Applying the same complete DtN estimate to these differentiated incident fields gives bounds 169sqrt(A) and 1949sqrt(A) for the corresponding derivatives of Q_theta. With the spectral norm ||f||_H²²=sum_(lm)(1+l(l+1))²|f_lm|², the rotation identities give

    ||f_w||_H²≤5862 sqrt(4pi A)||b||_2.                   (3.5)

Indeed 16²+6·169²+9·1949²=34359031<5862². Consequently the physical error beyond global angular degree L is at most the right side of (3.5) divided by 1+(L+1)(L+2). No L²-to-point implication is used.

## 4. Certification of the actual Jacobian from finite outgoing trial fields

The exact decimal-rational trial total field V_j has the complete original plane plus a finite outgoing expansion with its only singularity at c_j inside its own obstacle. Thus V is a valid trial on the entire actual exterior. Write b=V|Gamma, e=U−V. Then e is outgoing with trace −b. If q0=||b||_2 and G=||grad_Gamma b||_2, §3 gives

    ||partial_nu e||_2≤8G+7q0.

Crucially V does NOT have exactly zero trace. Retaining the tangential residual yields

    partial_r e=(omega·nu)partial_nu e−omega_T·grad_Gamma b,
    ||partial_r e||_2≤9G+7q0.                             (4.1)

Let W be any outgoing trial for the selected derivative and let

    d0=sup_Gamma |W+eta partial_r V|.

The actual derivative v has trace −eta partial_r U. Thus its difference from W has full boundary trace

    −(W+eta partial_r V)−eta partial_r e.

The norm of this trace is at most sqrt(A)d0+||eta||_infty(9G+7q0). For axisymmetric complete wall residual bounds sup|b|≤b0, sup|d_mu b|≤b1, the exact metric gives G≤sqrt(A)(5/29)b1 and q0≤sqrt(A)b0. Therefore define

    B=d0+||eta||_infty[(45/29)b1+7b0].                   (4.2)

The complete ACTUAL derivative discrepancy is bounded by

    sup_theta|f_v−f_W|≤8192pi B,
    ||f_v−f_W||_2≤8192pi sqrt(4pi) B.                    (4.3)

The pair's J-error is the sum of the two single-side errors. Its C=(a++a−)/2 error is at most half that sum. These estimates control the actual sources −h_j q_j, not just a collocation derivative, and require no numerical inverse bound.


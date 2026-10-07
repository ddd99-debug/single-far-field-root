# B008 — M004 normalization check and its effect on the actual selection problem

AUTHOR_RESEARCH on the same corrected M003 action. M004 was read FULL, lines1–31, SHA256 b50b51c977963632118d6f47f53da915c517c1fe485f38e64ea1af295bbda3e8. This note does not propose a new scalar-data problem.

## Source and normalization check

With L Phi=-delta and H=S q, the actual scattered field is s=-H. In the task's normalization s(r theta)=exp(ikr)f(theta)/(4pi r)+O(r^-2), one has

    f(theta)=-integral_Gamma exp(-ik theta.y)q(y)dS_y,
    f(-d)=-integral_Gamma p q.                         (8.1)

Apply Green's second identity to p and the actual total U on B_R minus closure(D), using the inner-domain normal -nu. Since U=0 on Gamma, the inner contribution is +integral_Gamma p q in the convention U partial_n p-p partial_n U. The outer contribution is integral_Sigma(s partial_r p-p partial_r s). Thus it equals -integral_Gamma p q=f(-d). Bilinear symmetry of the WHOLE outgoing DtN gives integral_Sigma g s=f(-d), with g=(partial_r-Lambda_out)p. No 4pi factor remains because it was placed in the far-field denominator.

Consequently M004's

    J=-(f2(-d)-f1(-d))/2

has the correct sign and normalization. It also agrees with B007's J=(1/2)integral_Gamma2 U1 q2. To check that agreement independently, apply the exterior bilinear Green identity in G2 to outgoing s1 and U2=p+s2: the outgoing/outgoing Wronskian at infinity is zero, and integral_Gamma2 s1 q2=f1(-d). Combining with (8.1) yields integral_Gamma2 U1 q2=f1(-d)-f2(-d).

The lawful common translation U_j^a(x)=exp(ik d.a)U_j(x-a) therefore sends J to exp(2ik d.a)J. This changes neither the incident coefficient nor the actual normals' identity. At a matched state J=0, so this covariance gives no sign contradiction there.

## Actual critical-point selection test

The scalar form does NOT discard the whole shape equations in B006. Minimizing |J|^2 would change the task: its differential is 2 Re(conjugate(J) delta J), so J=0 makes it stationary regardless of the complete source residuals. In the SAME hypothetical actual configuration used in B007, every resonant v_t=t U1|Omega has J=0, hence is a zero of |J|^2, while the full source residuals in (7.3) remain nonzero unless t=+1 or -1.

Thus even an exact zero and a minimum of the proposed scalar objective would not select the actual shell amplitude/phase. This is not a claim that a presently unknown physical pair has been found; it is an exact conditional test of the proposed variational inference. A minimax, degree or constrained critical-point argument for J itself still needs separate proof.

## Tested physical sign route

The Hermitian momentum balance on a complete zero-wall shell uses the outward shell normals -nu1 and +nu2. It gives

    integral_Gamma2 |a|^2 nu2 = integral_Gamma1 |b|^2 nu1.

One direct derivation uses the divergence-free stress tensor

    T_ij=Re(partial_i v conjugate(partial_j v))
              -delta_ij (|grad v|^2-k^2|v|^2)/2.

On a zero wall its traction is (1/2)|partial_n v|^2 n. The displayed balance follows by integrating div T=0. Substitution of the FULL squared-source conditions gives equality of the two actual force vectors, not the vanishing of each. Opposite shell normals cannot be dropped. A positive individual actual force, if separately established, is therefore compatible with this balance. This is a reused physical conservation law tested and rejected as an incompatibility route, not a new positivity theorem.

The bilinear action samples backward complex amplitude; the Hermitian momentum identity contains conjugates. Neither can be substituted for the other to manufacture a fixed sign. No source sign, zero-mode removal, coercive functional or nonzero critical geometry results from their combination.

## Boundary reached

The corrected functional identifies exactly the desired nested physical return when FULL stationarity is attained. Its field-critical value, square residual scaling, translation covariance and complete momentum balance do not furnish a nonautomatic existence or exclusion step. The remaining arrow is the same full nonzero resonant-field/off-diagonal real-geometry critical-point problem. No numerical search, state, protected range or original-p endpoint is asserted.

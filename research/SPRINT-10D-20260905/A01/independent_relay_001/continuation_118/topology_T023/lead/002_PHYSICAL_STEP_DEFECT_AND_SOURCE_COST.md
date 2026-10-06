# From the normalized trial to a physical candidate step

AUTHOR_RESEARCH / direct reconstruction. This checks author C001 against the complete actual source and makes explicit what a small normalized defect would have to pay. It does not construct a new state.

At the fixed attained anchor let Jhat=-W+vhat, Dhat=khat, e=L Jhat-Gamma Dhat+R*/t_b^2. Define a prospective physical tangent

    Hhat=h^rho/t_b-t_b Jhat,
    chat=d_b+t_b Dhat,
    fhat=p-q0+chat.Q.

No damping or prescribed law is imposed on the true response: these are trial rates only. From M I_b=0 and c_b=t_b d_b,

    M(p-q0)+Gamma d_b=-M q0/t_b.

Consequently M fhat+L Hhat=-t_b e exactly. This retains the complete plane and BOTH actual Q columns. The sign is opposite to e because normalized geometry evolves by minus X*/t_b^2, whereas d evolves by plus k*/t_b^2.

For a physical candidate path using the old Laurent realization of Hhat and a complete A-forward re-solve at each parameter, its pulled-back full outer residual obeys

    R(step)=-step*t_b*e + integral_0^step (step-r) R''(r) dr.

This statement requires the whole candidate path to be lawful. R'' is the current C112 full second derivative, not the base zero-wall expression. If B_trial is the strong meridian/control/source rate norm and K2(delta) bounds the ACTUAL path Hessian in a common smaller space, then

    ||R(step)|| <= |step| t_b ||e|| + (step^2/2)K2(delta) B_trial^2.

The first defect is linear in step; no residual squaring is justified for an approximate trial. The extra t_b is real, but natural scaling of the normalized response does not make the defect a new higher-order residual.

Suppose, only where already paid, M_response(delta) bounds full real response and C_rec(delta) the weak-to-strong recovery. The correction cost is at least tracked by

    C_rec(delta) M_response(delta)
       [|step| t_b ||e|| +(step^2/2)K2(delta) B_trial^2].

This is a budget interface, not proof of convergence: complete nonlinear iteration must keep positive common analytic width and all margins. The old estimates pay delta^-15 for recovery and delta^-40 in residual squaring. Merely taking step smaller inside the old domain reproduces old local existence, not expanded coverage.

## Full source and the center once

Uncentered fixed labels give the exact trial incident derivative fhat above. Centering uses s_c=Vol(A)^(-1)int_(partial A)(y3-z)Hhat_A dS. Centered normal velocities are Hhat_i-s_c nu_i,3 on BOTH walls, and the source derivative becomes fhat_z+s_c(partial_3-i)I_z. The latter includes (1-t_b)Dq_z+sum c_b,j DQ_j,z. No new source parameter is free.

If Jhat carries only a translation, that translation can simplify the centered NORMAL component but still contributes its source-center rate and the actual source norm. The true original incidence defect remains I-p=(1-t) (q0-p)+c.Q, transformed in the same frame. A trial with small k does not eliminate this entire field.

## First actual obstacle of the candidate step

C117 and the full C105 proof bound the above quantities on the whole old complex state/input neighborhood. Neither the t_b multiplier nor the residual formula supplies a useful new correlated e bound or a new path-wise K2/M_response bound outside it. The explicit trial must first improve the complete vector budget, including Jhat, the residual correction and both source columns. Finite step inside the old SECTION is a legitimate old consequence, not a C118 new region.

Dependencies read: C112 OFF_ZERO_FULL_PDE_DERIVATION_002 in full; C110 CENTER_FRAME_MATH_REPAIR_007 in full; C105 Part III.1-7 and VII plus IX.7-8; C095 an:conformal-correction/an:complex-Q in full. Author C001 is an independent author calculation, not review evidence. Reproduce by substitution of M I_b=0 and twice integrating the full moving trace derivative.

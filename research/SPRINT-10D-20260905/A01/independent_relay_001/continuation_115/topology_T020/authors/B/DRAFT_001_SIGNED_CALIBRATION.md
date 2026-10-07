# B draft 001: raw signed compatibility and finite source split

Saved before further testing. Author research, HISTORY_AWARE, RH_MODE=RETHLAS_ONLY; no independent verification or new physical state claimed. This file is immutable after creation; repairs go in later files.

Use exactly the shared ACTUAL_RESIDUAL_AND_FRAME.md. All operators below are at the actual old anchor unless a geometry subscript is shown. W is the entire complex trace space treated as real. The C114 packet002 DEFINITIONS hypotheses (including full normalization, bounded real augmented inverse, its actual normal/gauge domain, and the differentiable real section) remain mandatory; they are not proved on a new domain here.

Let F=N P_ge1 T0, T(h,c)=F[-E(a0 h)+C_c c], K=pi_c T^-1 F. At a full zero, a real geometry derivative with actual inner/outer normal speeds h,k has D_xi R=-E(a0 h)+b0 k: tangential terms vanish only because the whole trace is zero. Therefore F D_xi R=T(h,0) and K D_xi R=0. Differentiating the actual augmented section at fixed t0 gives T(h_lambda,c_lambda)+F C_lambda=0. Hence K D_lambda R=-D_lambda c=-t0 G, with G=D_lambda(c_sec/t0). No complex linearity of K is used.

For the actual graph X(t), J v+R_t=0 and J a+2 Q2=0, with Q2=R_XX[v,v]/2+R_Xt[v] and R_tt=0. Applying the fixed K gives K Q2=(t0/2)G lambda''. This is old-graph calibration only.

Set P_xi=e^(-i chi*) M_xi p/zeta*, H_xi=M_xi h/zeta*, Z_xi=M_xi[(1-t0)(m+zeta* h)+t0 e^(-i chi*)p]/zeta*. Then Z_*=0. For real delta u=u-u*, delta chi=chi-chi*, beta=(1-t)/(1-t0), alpha=t e^(-i delta chi)-beta t0, the exact raw residual is

    R=beta Z_xi+alpha P_xi+(1-t)delta u H_xi.

Each M_xi is its own actual complete outgoing solve and current B pullback. In particular Z_xi is retained on changed walls.

Write alpha=a+i b. Then the exact whole return is

    K R=beta K Z_xi+a K P_xi+b K(i P_xi)
                         +(1-t)delta u K H_xi.

This is real-linearity, not commuting i through K. At the anchor, the actual phase column C_chi=-i t0 P_* and u column C_u=(1-t0)H_* imply

    K(i P_*)=G e_chi,
    K H_*=-t0 G e_u/(1-t0).

Also R_t=P_*/(1-t0), so the actual graph tangent yields

    K P_*=t0(1-t0)G lambda'.

Writing Delta P=P_xi-P_*, Delta H=H_xi-H_* and s=t-t0 now gives the finite source-specific identity

    K R/t0 = G{[s+(1-t0)t(cos(delta chi)-1)]lambda'
                 -(t/t0)sin(delta chi)e_chi-beta delta u e_u}
              +[beta K Z_xi+a K Delta P+b K(i Delta P)
                         +(1-t)delta u K Delta H]/t0.

The second line is the full geometry return, not an error that may be dropped. All high-to-low returns are within K. A finite dual approximation must estimate its defect against the complete T^-1 F R, with the full forcing norm and all tail coefficients.

Next test: determine whether the explicit source vector and this entire geometry return admit a finite signed cancellation beyond the local second-order identity. The displayed identity alone provides no favorable bound or new-region inverse.

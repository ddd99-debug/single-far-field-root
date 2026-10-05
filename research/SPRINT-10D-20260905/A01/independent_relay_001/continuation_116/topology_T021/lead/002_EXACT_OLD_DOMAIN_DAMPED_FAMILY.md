# Exact damping can be implemented inside the old attained section

Status: OLD_LOCAL_COROLLARY and mechanism test. This is a complete local nonlinear family calculation, not a new protected range. It does not revive either frozen C115 predictor.

## Actual domain and target controls

Use C111's actual common parameter ball B_r(lambda_seed), its old tau=tau_old, t_b=tau/4, and the full C105 selected section with c_sec=t d. Write B*=D_lambda d(0,lambda_seed), M=1/10 as an upper bound for ||B*^-1||, and retain

    ||D_lambda d-B*||<=5,
    M B_t tau<=r/4,
    |d(t,lambda_seed)|<=B_t t.

These are the OLD proved real domain estimates. The physical fields and recovered walls are the actual complete section, not finite approximations. Fix one old root lambda_b=lambda_pm(t_b). Let K be a finite upper bound for ||D_lambda d(t_b,lambda)|| on this same compact ball. Shrink the INITIAL label disk V only if needed so that it remains wholly in the ball and

    K rho<=r/(8M).

This optional shrinking is an old-domain choice, not increased coverage. For a label eta in V set c_b(eta)=t_b d(t_b,eta), epsilon_b=1-t_b. For t in [t_b,tau] (tau<1 as in the old small section) prescribe

    c_target(t,eta)=(1-t)c_b(eta)/epsilon_b,
    y(t,eta)=c_target/t=(1/t-1)c_b(eta)/epsilon_b.       (1)

The scalar factor multiplying d(t_b,eta) is t_b(1-t)/(t epsilon_b) in [0,1]. Hence |y|<=K rho<=r/(8M).

## Complete nonlinear realization within that domain

For each (t,eta), solve d(t,lambda)=y(t,eta) by the genuine finite-dimensional contraction

    T(lambda)=lambda-B*^-1[d(t,lambda)-y].

Its derivative norm is <=1/2 on the convex ball. Its value at lambda_seed is within r/4+r/8=3r/8 of lambda_seed. Thus it maps the closed r-ball strictly into itself (radius <=7r/8) and has a unique fixed point lambda(t,eta). Dependence is as regular as the old real analytic d, and at t=t_b uniqueness gives lambda(t_b,eta)=eta. The old physical section at (t,lambda(t,eta)) is therefore an EXACT augmented two-wall family with controls (1), all full modes and all original section geometry conditions. This does not create a new geometry outside the old attained set.

For each t<1 in this domain the label-boundary control map is a positive scalar multiple of c_b. Its degree is the old -1 and its boundary margin is

    m(t)=(1-t)m_b/epsilon_b>0.

Its zero labels are the same as those of c_b; their realized physical states are precisely the already attained C111 zero-control roots. No further zero branch is obtained.

The parameter velocity is the complete identity

    lambda_t=(D_lambda d)^-1[-c_b/(epsilon_b t^2)-partial_t d].

The old inverse bound <=1/5 gives

    |lambda_t| <= (1/5)[|c_b|/(epsilon_b t^2)+B_t].    (2)

This is finite on [t_b,tau]. Composing with the OLD fixed-width C105 wall/source derivatives supplies only OLD finite local costs; it does not pay a new domain or reset a width. The complete c-dependent I_u,I_chi and actual normals are retained because the construction uses the full section at its exact parameters. Both means, Q, real center recovery and the physical outgoing field come from that same section.

## What this test settles and what it does not

The suggested damping c_s=-c, t_s=1-t can indeed be realized in the old domain when lawful parameter feedback is retained. Rejecting it solely by setting parameter rates to zero would overstate an obstruction. Its exact implementation, however, is just an inverse reparameterization of the already proved old section. The contraction above has no hypothesis beyond tau, and (2) cannot be exported there. Continuing (1) formally to t=1 would make every label control vanish, but would presume precisely the missing physical family. This proves no terminal pair and no boundary gap at t=1.

First unsupported implication: extend the complete physical section / source-specific solve with new paid geometry and analytic margins beyond its whole old sufficient domain. Neither the damping identity nor its old-domain nonlinear implementation supplies that extension. No new theorem submission is appropriate for this corollary.

# E2 one-page frontier — saved 2026-10-13T03:16:32Z

Exploratory candidate only; no fact_submit. Fixed general strictly nested actual
CB pair, Omega=D_+\closure(D_-), U=U_-, U=0 on both original walls,
q=partial_nu- U, r=partial_nu+ U. No handle or critical-stratum deletion.

**Saved formula.** For U=a+ib, S=|U|^2,
 alpha_e=(a db-b da)/(S+e^2),
 d alpha_e=2e^2 da wedge db/(S+e^2)^2.
Thus for every oriented smooth two-chain Sigma and smooth real f,
 integral_boundarySigma f alpha_e
 =integral_Sigma df wedge alpha_e
   +2e^2 integral_Sigma f da wedge db/(S+e^2)^2.
The zero extension 1_Omega U is Lipschitz, so the same finite-e identity
can use ambient spanning chains: handles are paid by physical-wall layers,
not declared absent. All critical/vortex contributions remain in the last term.

**Complete wall regulator.** In the inward collar U=t A(y,t), A(y,0)=q
on Gamma_- and A(y,0)=-r on Gamma_+. On t=delta,
 alpha_e|t=delta=Im(bar A_delta d_Gamma A_delta)/
                       (|A_delta|^2+(e/delta)^2).
For e=lambda delta and delta->0, this tends to
 Im(bar q dq)/(|q|^2+lambda^2), respectively
 Im(bar r dr)/(|r|^2+lambda^2), INCLUDING their critical zeros.
Taking delta->0 at fixed e instead gives zero: the limit order matters.

**New critical trace calculation.** On the exact simple divisor patch of
accepted e1a550f65eb9c368, U=n b(s,t,n)(t-zeta(s,n)),
 zeta=x_c-i eta, eta=gamma(s)n^2+O(n^3), |gamma|>0.
The tangential one-form on n=constant converges distributionally to
 Im(d_Gamma r_0/r_0) - pi sign(gamma) delta(t) dt.
The second term is a one-sided HALF-turn charge at the real divisor;
replacing the actual collar phase by Im(dq/q) off q=0 loses it.
This is additional local scope only, not a classification of every critical set.

**First unpaid arrow.** The complete regulator has no proved sign or uniform
weighted-mass estimate on arbitrary spanning chains. Neither CB nor accepted
amplitude energy makes its critical/vortex part vanish. Need a source-specific
estimate of the FULL relative defect to contradict the component periods.

Dependencies: e1a (independent component-period clause and separately its exact
local simple-divisor factorization); a47c11bc04d476f2 (full amplitude measure,
including both physical walls, no mass on its critical sets). d293f2d5cf2747e2
was inspected: it is an exact X formal-log theorem, not an N topological theorem;
no N conclusion is imported. MCP search/get all returned errors; local exact
accepted files were read at these scopes. No sibling draft read yet.

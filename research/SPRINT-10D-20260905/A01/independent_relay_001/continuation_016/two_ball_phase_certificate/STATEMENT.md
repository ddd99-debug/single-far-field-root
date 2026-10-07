# Physical two-ball phase: exact scoped statement

Status: CANDIDATE, independent fresh verification pending. The original fixed-incidence inverse obstacle problem remains UNRESOLVED.

Fix k=1,d=e_z, with incident field exactly exp(i z), coefficient one. For

 g0=2710564338967/10^12,
 mu0=7894904058377/10^13,
 epsilon=1/100000,
 D_g=B_3(0) union B_3((6+g)e_z),

let U_g be the genuine physical outgoing sound-soft total field and let q_g(mu)=partial_r U_g(3,mu) on the first ball, with exterior normal orientation. For EVERY real g in [g0−epsilon,g0+epsilon] and mu in [mu0−epsilon,mu0+epsilon], the claim is

 q_g'(mu) != 0,
 Im(q_g''(mu)*conjugate(q_g'(mu))) > 0,
 hence Im(q_g''(mu)/q_g'(mu)) > 0.

In particular, at every actual q_g(mu)=0 in this rectangle, the complete smooth spherical second-wall phase theorem applies: for that fixed g there exist positive delta,eta such that U_g(r,nu) != 0 for 3<r<3+eta and |nu−mu|<delta. By axial symmetry this applies around the entire critical latitude. The statement excludes all sufficiently nearby exterior zeros, not merely graphs. It is local and does not assert a quantitative universal neighborhood size.

The preceding root certificate supplies existence of at least one such critical circle. The present phase certificate does not need to assume a floating root is exact; its inequalities are uniform on the full parameter rectangle. Scaling by 1/k and rotating e_z to any already fixed d preserves coefficient-one plane incidence and the sign of the ratio, so the same scoped physical conclusion transfers to the original fixed k>0,d.

This is not a pair of distinct equal-far-field obstacles, not a global uniqueness theorem, and not a claim excluding other configurations or roots outside this rectangle.

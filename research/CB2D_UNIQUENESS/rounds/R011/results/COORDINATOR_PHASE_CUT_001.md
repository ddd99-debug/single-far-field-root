# Actual phase quotient: retained interior level boundaries

2026-10-19 current R011 coordinator calculation. AUTHOR_RESEARCH diagnostic only, not an independent review or a new source estimate. It does not exclude X0, N2, X2, M or the original problem.

Let Q be one complete R001 comparison cell and let u,v be two real projections of its SAME actual field. Thus Lu=Lv=0 in Q, u=v=0 on its complete boundary, and both original phases are retained. Choose a positive regular value epsilon of u and set Q_epsilon={x in Q:u(x)>epsilon}. Since u is continuous on the compact cell closure and zero on its whole boundary, the level set is compactly inside Q. Interior regularity and regularity of the value make its boundary smooth. No boundary-corner or original normal-zero data are suppressed; this exhaustion avoids them rather than identifying them with zero interior terms.

On Q_epsilon set h=v/u. Direct differentiation gives

    u^2 grad h=u grad v-v grad u,
    div(u^2 grad h)=u Delta v-v Delta u=0.

Multiply by h and integrate. The outward normal to {u>epsilon} is -grad u/|grad u|. Therefore the EXACT level-boundary identity is

    integral_Qepsilon u^2 |grad(v/u)|^2
      = integral_{u=epsilon} [v^2 |grad u|/epsilon
                              - v (grad v dot grad u)/|grad u|] ds.

This is a direct integration by parts for the actual two phases, not a newly chosen physical incident field or density. On a compact patch of a regular interior zero curve of u where v is nonzero, the first boundary term has positive order 1/epsilon; the second term is bounded there. Thus one cannot set the limiting right side to zero merely because the ORIGINAL exterior boundary traces are both zero. The corresponding local positive energy also has that singular size. No conclusion about a regular zero patch's existence in every geometry is required for this diagnosis; absent such a proof, all level terms must still be retained.

A rigorous bounded-quotient/finite-energy continuation condition could in principle turn the equality into phase rigidity, but no such condition has been derived here from the original source or from X0. In particular absence of bounded common fluid is not absence of internal scalar nodal sets. A conditional phase-rigidity conclusion cannot be registered as a new source exclusion. This note supplies an explicit check on a tempting cancellation, not the missing general theorem.

# Author checks (not independent review)

The following checks were performed while deriving RESULT and verifying the new code:

1. The identical one-half trace jumps cancel in the pulled-back density-operator difference; the full Helmholtz weak kernel remains.
2. The normal secant numerator is expanded before estimating it; near and far estimates cover every source/target pair.
3. Both kernel row and column integrals use the same global chord majorant, justifying the normalized sphere L2 Schur bound.
4. The source-area/normal factors are combined before differencing: R² j_n', lambda R D j_n and -j_n gradR·gradP_n all remain.
5. Sphere Dirichlet moment norms use normalized Legendre orthogonality; the reference sphere need not lie inside the physical obstacle.
6. The auxiliary sphere field is never asserted to have a full trace on the too-large B0 circle. Finite moments are first extracted where the full expansion converges.
7. The complete n>=320 tails, including strictly positive outgoing odd-part bounds, are added; no physical tail is zero-padded.
8. Shared actual source intervals match the predecessor. P_star in the W moment is not silently replaced by P_g; their difference is retained by the source-defect term.
9. The average radial derivative, the finite representation Delta, W(R_star)-W(b), and powers of R_t/b and B/B0 all enter the root comparison.
10. The original dotu column is retained. The interval for nu_256 is symmetric but is narrow enough to prove 1-nu_256>0; no signed midpoint is claimed.
11. The inverse is only of the exact rank-one factor. The full continuous/machine-array transfer, high feedback, RHS and nonlinear closure remain unaccepted.
12. Both new programs ran twice; every exported numerical object has a complete run1 copy. Logs and comparisons reflect those actual runs.

Finite exact regression checks support implementation identities but do not replace the general analytic arguments or independently validate inherited PDE claims.

# E2 — regularized phase-current and complete boundary pairing

Status: exploratory candidate, not a verified fact. Native helper; no submission.
Absolute stop: 2026-10-13T03:33:50.871359Z.

## First concrete formula (saved before source synthesis)

For any smooth complex field U=a+ib, put rho=a^2+b^2 and, for epsilon>0,

    alpha_epsilon=(a db-b da)/(rho+epsilon^2).

Then the exact smooth identity is

    d alpha_epsilon = 2 epsilon^2 da wedge db/(rho+epsilon^2)^2.       (E2.1)

Consequently every oriented compact smooth two-chain Sigma and real C^1
weight f obey

    integral_boundary(Sigma) f alpha_epsilon
      = integral_Sigma df wedge alpha_epsilon
        + 2 epsilon^2 integral_Sigma f da wedge db/(rho+epsilon^2)^2. (E2.2)

This formula includes every zero and critical point, without deletion and
without a claim that the epsilon->0 defect current exists in full generality.
The proof is d(a db-b da)=2 da wedge db and
 d rho wedge (a db-b da)=2 rho da wedge db, followed by Stokes.
The next task is to bind the complete actual q/r wall traces and specify
which relative chains, limits, and nonzero components are legitimate.

Pinned MCP fact_search/fact_get was attempted before this derivation;
all four calls returned tool errors. Exact local accepted files will be read.

# C1 continuation01: a regularized actual-phase compact connection

AUTHOR DERIVATION IN PROGRESS. Not an accepted fact. The frozen earlier theorem is unchanged and preserved in version_snapshot/. Max36 alone owns its native review. The direct continuation override and LIVE_STAGE.json were actually read; the original wallclock stop is cancelled, with no replacement deadline.

Fix the original physical pair and, for the collar consumer, the ENTIRE f8b1ea68664329c2 part 6 / 8648267cb5989c98 entrance. Write X_0=d (the zero transverse cylinder), take eta_s=1 near the closed prescribed collar and supported in the full small crossing tube, and take a fixed compact cutoff kappa=1 on a ball containing both entire original walls and supp eta_s. On each OWN fluid set

    S_j=|U_j|^2, J_j=Im(conjugate(U_j) grad U_j), D_j=S_j+epsilon^2,
    H_j=J_j/(k D_j),
    C_j=eta_s(V_loc-d)+(1-eta_s)kappa(H_j-d),
    a=eta_s a_loc, X_j=d+C_j.                              (P1)

The rule is field-dependent, and the two own fields remain separate outside E. For fixed epsilon>0 it is smooth up to each own wall. A smooth extension through the material makes an actual global multiplier; that extension does not enter its own-fluid budget. No mathematical material field is asserted to solve Helmholtz.

First exact derivatives on each own fluid, before any bound:

    partial_i H_l=(partial_i J_l)/(kD)-J_l partial_i S/(kD^2),
    div H=-J.grad S/(kD^2),
    partial_i J_l=Im(conjugate(partial_i U) partial_l U
                                    +conjugate(U) partial_i partial_l U).
                                                               (P2)

Put b=1-kappa+kappa eta_s and c=(1-eta_s)kappa. Then

    X=b d+eta_s V_loc+c H,
    DX=d tensor grad b+eta_s DV_loc+V_loc tensor grad eta_s
                                      +c DH+H tensor grad c,
    M=2sym DX+(a-div X)I,
    W=k^2(div X-a)-(a_loc/2)Delta eta_s.                 (P3)

Every eta/kappa/current derivative occurs in P2--P3. The complete C2.27 source expansion will be evaluated with these ACTUAL source-dependent coefficients; it is not a fixed quadratic operator when q is varied.

A new concrete effect to calculate: on a noncritical original wall patch, U=nq+O(n^2), J_T=n^2 Im(conjugate(q)grad_Gamma q)+O(n^3). The transition H from zero at the wall to its phase value creates a mixed normal/tangential strain. Its complete negative-part layer cost must be retained even though X has no negative wall trace. Main02's measured phase quantity is the natural comparison for precisely this cost. Full calculation and all compact residual estimates follow in this same body.

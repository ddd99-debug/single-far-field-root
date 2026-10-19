# R010 B — phase-one key formulas

RH_MODE=RETHLAS_ONLY; fresh author B; same problem `cb2d/CB2D-R001-20261016`. Author calculations only. Verdict: **CHECKPOINT**. T=0, S=0, I=0; D=two completed attacks and exact abstract checks. Newly excluded actual classes: **0**.

**Actual objects.** With the original unit p, two true q_j, filled-envelope q_*, and all cells/hidden fluid retained, set lambda_j=q_j delta_Gamma_j, lambda_*=q_* delta_partialOmega, eta_j=W_j-W_*, mu_j=lambda_j-lambda_*, h=W_1-W_2, sigma=lambda_1-lambda_2. Then L eta_j=mu_j and Lh=sigma. On own hidden edges, g_V=-q_j; on the other exposed edges, g_V=q_l. Hidden common fluid contributes U_1-U_2 to h.

**Attack I: product test, fully calculated.** For v=exp(-ik theta·x), |theta|=1,

    <sigma,pv>=k^2(2d·theta-1) integral_Omega pvh,
    L(ph)=p sigma+2ik p d·grad h-k^2 ph.

This is exactly sigma_hat(xi)=(k^2-xi·xi)h_hat(xi) at xi=k(theta-d), not an extra zero moment. Its RHS contains both material differences and integral_hidden pv(U_1-U_2). The cross-source relation is

    <mu_1,bar eta_2>=integral_hidden(k^2 U_1 bar U_2-grad U_1·grad bar U_2)
                    =overline(<mu_2,bar eta_1>).

It is Hermitian, not a modulus square. Explicit two-phase square-cell tests give a nonzero product moment (40/3)(1+i), and a purely imaginary cross pairing -i pi/2. These are declared abstract tests, **not physical instances**.

**Attack II: complete source radiation and reversal.** The two-source-variable J0 form on lambda_1,lambda_2,lambda_* is

    R_ab=(1/(2pi)) integral F_a bar F_b,
    [R_ab]=M (all-ones 3x3 matrix),  M=||F||^2/(2pi)=4 Im F(d)>0.

The three source distributions are independent in X2, but R has the exact two-dimensional nullspace span(mu_1,mu_2). The original p-pairing -F(d)(1,1,1) annihilates that same space. Let CF(theta)=bar F(-theta), H[a]=integral exp(ik theta·x)a(theta)dtheta. The full kernel calculation yields

    bar W_j=P^T-S_j bar q_j,
    P^T=bar p-(i/(4pi))H[CF],
    T^2(p,F,q_1,q_2)=(p,F,q_1,q_2).

The correction does not vanish identically on either complete original wall: integral bar q_j overline(H[CF])=-||F||^2. It cannot be removed to obtain a pure opposite incidence. Repetition gives only span(U_j,bar U_j); adjoining all conjugate sources gives radiation rank at most two. Thus this exact closure does not generate a new source-rank contradiction.

**Increment and next unused input.** D only: explicit complete-graph nullspaces, retained body/overlap terms, and a closed source-reversal calculation; no new qualitative source exclusion is claimed. The still unused geometric information is the full higher tangential jet coupling along each original smooth wall through every switch and nonexposed return arc. Both attacks consume only weak conormals and then conjugate them. A next step must use that extra coupling or another actual-wall input; rerunning either balance will not provide it. M/N2/X2/original target remain open. This is a phase-one handoff, not the end of R010 or authorization to start a new round.

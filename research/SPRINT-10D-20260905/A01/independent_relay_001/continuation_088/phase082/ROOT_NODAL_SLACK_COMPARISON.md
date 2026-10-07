# Joint nodal comparison with a controlled logarithmic slack

AUTHOR_RESEARCH integration of R4/R6, not covered by REQ1 and not a new independent route. Root read both complete NODAL_MOVING_CUTOFF_RETURN_PROOF and NODAL_FULL_TAIL_RETURN_PROOF.

R4 correctly leaves R6's precise optimized choice D_N>=eta^(-1/2) outside its uniform spectral condition. One must not apply R4 to that cutoff. But the same whole-error power 2 can be attained with a different explicit cutoff whose spectral condition DOES hold; this is a useful comparison, not exclusion of the omitted optimized sequence.

Let K_* exceed all fixed exponential constants in the actual nodal displacement, R4 spectral remainder, and R6 full restored-tail bounds. For L_eta=log(1/eta)>1 choose the largest N>=6 with

    eta K_*^(2N) D_N^2 <= 1/L_eta.

For eta sufficiently small such an N exists and tends to infinity. The next cutoff fails, and the consecutive ratio is K_*^2(2N+1)^2. Hence D_N^2 is between

    [eta L_eta K_*^(2N+2)(2N+1)^2]^-1
and [eta L_eta K_*^(2N)]^-1.

As before N=o(log(1/eta)). R4's exact spectral smallness tends to zero, so the COMPLETE shell E is simple and the complete mixed-plane far fields are unequal. R6's true nodal graph bound is at most C sqrt(eta/L_eta) after taking K_* large enough; in particular its known upper budget squared is o(eta). Its true full residual bound becomes

    ||Delta|| <= eta^(2-o(1)),

because eta K^N/D_N^2 <= eta^2 L_eta K_*^(2N+2)(2N+1)^2 K^N and the other term is eta^2 K^N. All logarithmic/exponential-in-N factors are subpowers.

Thus one can explicitly exhibit the same limiting residual power with a proven NONZERO complete response and preserved physical spectral control. This reinforces the need not to call the upper-bound sequence a near root. It does not show R6's exact minimal-D optimized sequence is nonmatching, does not give a lower residual bound here, and does not reach eta=1. It is a direct integration for route assessment, not a reason to add another standalone angle/cutoff theorem cycle.

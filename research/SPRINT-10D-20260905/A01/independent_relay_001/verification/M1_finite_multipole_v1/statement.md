Fix any real k>0 and d in S^2, retaining the incident field p_d(x)=exp(ik x·d) with coefficient one.

(1) Let c in R^3, y=x-c, r=|y|, let N be a nonnegative integer, and let P(y_1,y_2,y_3,r) be a complex polynomial. Suppose q(y)=P(y,|y|)/|y|^N is O(|y|^-1) uniformly as |y| tends to infinity. Then p_d(x)+exp(ik|x-c|)q(x-c) cannot vanish identically on any nonempty embedded C^1 two-dimensional surface patch disjoint from c.

(2) In particular, p_d plus an arbitrary finite sum of outgoing spherical multipoles h_l^(1)(k|x-c|)Y_lm((x-c)/|x-c|) has no such nodal surface patch. Consequently, for every nonempty bounded open C^infinity sound-soft obstacle D with connected exterior, with neither D nor its boundary required to be connected, its physical plane-wave far field F_D satisfies: for every c in R^3, exp(ik theta·c)F_D(theta) has nonzero spherical harmonic coefficients in infinitely many degrees. Here the far field convention is u_D^s(r theta)=exp(ikr)F_D(theta)/r+O(r^-2); multiplying this convention by one fixed nonzero scalar does not change the assertion.

(3) This finite-sum exclusion does not pass to smooth limits, even with the same coefficient-one plane wave and exact outgoing Helmholtz scattered fields. More precisely, for every a>0, put s=k|x|, mu=x·d/|x|, and
U_L(x)=exp(ikx·d)-sum_(n=0)^L (2n+1)i^n [j_n(a)/h_n^(1)(a)] h_n^(1)(s) P_n(mu).
Each U_L solves Helmholtz on R^3 minus {0}, has the required incident wave and an outgoing scattered field, and has no embedded C^1 two-dimensional nodal patch there. Yet U_L converges in C^infinity on every compact subset of R^3 minus {0} to an exact Helmholtz field U. The scattered part of U is outgoing, U=0 on |x|=a/k, and the restriction of U to that sphere's exterior is its physical sound-soft total field. For each annulus 0<s0<=s<=S, the absolute value of its nth outgoing term is at most
exp(S) a^(2n+1)/[s0^(n+1)(2n-1)!!],
with (-1)!!=1. Thus the asserted convergence is exact and does not rely on numerical truncation evidence.

These are scoped realization and approximation statements. They do not prove original alternative A or construct a pair for original alternative B. General infinite outgoing expansions, multiple centers, and the compatibility of two distinct complete sound-soft boundaries remain outside the no-surface exclusion.


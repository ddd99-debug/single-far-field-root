# A106-W: aligned Gaussian-web finite-width exclusion candidate

AUTHOR_RESEARCH. Independent nonauthor review and service acceptance have not occurred. This is a diagnostic for one complete finite SC family, not P1/P2 and not general CB/SC uniqueness.

Fix the original k>0, d in S2 and incident p_d(x)=exp(i k d dot x), coefficient one. Choose O in SO(3) with Oe3=d and normalize only by x=Oy/k. Fix finite b,H,h>0 and c in (0,1). For delta>0 define

    R_1,delta(omega)=b+H exp(-((omega_3-c)/delta)^2),
    R_2,delta(omega)=b+h+H exp(-((omega_3-c)/delta)^2),
    D_j,delta={r omega: omega in S2, 0<=r<R_j,delta(omega)}.

Let D_j,delta^phys=k^(-1)O D_j,delta. Let f_j,delta^phys be its actual full complex sound-soft far field for this same p_d, in the convention s(r theta)=exp(i k r) f(theta)/(4pi r)+O(r^(-2)).

For every such fixed b,H,h,c there are constants delta_*>0 and epsilon_*>0, depending on these fixed data and k, such that

    ||f_1,delta^phys-f_2,delta^phys||_(L2(S2)) >= epsilon_* >0
    for every 0<delta<delta_*.

At every positive delta these are distinct bounded smooth ball-like materials; EACH whole material is connected and simply connected, EACH whole boundary is connected, and EACH own exterior is connected. The closures are strictly nested. There are no shared walls, independent peripheral components, omitted seams or hidden fluid cavities. The complete actual equations, all modes, and every new web wall are retained.

The constants are existential for fixed finite b,H,h,c. No computable threshold, numerical lower bound, uniformity as h tends to zero or H tends to infinity, exclusion for all positive widths, or theorem about other swept-web/finite-tube designs is asserted. The zero-width screens occur only in the proof; every excluded physical pair has positive finite width.

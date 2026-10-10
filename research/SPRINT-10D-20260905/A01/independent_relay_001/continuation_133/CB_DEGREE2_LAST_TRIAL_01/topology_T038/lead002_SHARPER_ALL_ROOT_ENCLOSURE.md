# M002: stronger all-root enclosure from existing physical estimates

AUTHOR_RESEARCH; complete conditional use of C001, which is independently reconstructed here. Fixed family unchanged. This is not a degree-two decision and does not assert uniqueness of Z1.

## Whole-field correction projected before taking norms

The exact Green functional for a fixed Legendre output uses psi_l(y)=j_l(|y|)P_l(d.y/|y|), keeping both e partial_nu psi_l and psi_l partial_nu e. At l<=2 and r in [a-1/8,a+1/8], direct j0,j1,j2 formulas give |psi_l|<=2/a and |grad psi_l|<=3/a. The old true-current-wall bounds ||e||<=3a C_* Z5, ||partial_nu e||<=72a C_* Z5 and area^1/2<=4sqrt(pi)a therefore give

    |A_l(e)| <= 100(2l+1) a C_* Z5.

This agrees with C001 and improves fixed outputs only. In the old map G it yields |G_e|<=700a² C_*Z5. The fixed-k scaling is unchanged. No physical source or infinite mode is discarded.

## Elementary degree-zero/one column gain without the old very large C_B

For every integer degree with lambda=j(j+1)/(2a)<=36, the finite product proof (also printed in old A008) gives

    |t_j-exp(-i lambda)|<=E36/a, E36=234 exp(36).

The j=0 case is exact. For degree j<=2J, the two neighbor parameters stay within 36. Their exact moments are E Delta=1/a and E Delta²=2lambda/a+1/a². Thus

    |E t_neighbor-t_j| <= (2+36+2E36)/a.

Here the exponential remainder is bounded by E Delta²/2, not by separate absolute first moments. Since |t1-1|<=1/a and all |t_j|<=1, the physical column satisfies

    |D(A1+3A0)[P_j]| <= D/a,
    D=3(39+2E36)=117+1404 exp(36).

The exact j=0 column obeys the same inequality. Repeat the old quadratic derivation with this D in place of C_B; all source terms and the outgoing-imaginary part remain. A valid new quadratic constant is

    C2small=R2+D+216 exp(36)=R2+117+1620 exp(36).

The old complete cubic and quartic bounds are unchanged. Hence, throughout the frozen whole coefficient ball,

    |G-G0-Jz| <= C2small Z²+7aR3 Z³+7aR4 Z4+700a² C_*Z5.

Set M1=16C2small+448R3+1792R4+1. Because the immutable a>8192000 pi C_*, one has 716800 C_*/a<1. For EVERY z in Z1,

    |z-zN|1 <= 8M1/a².                                   (M2)

This is still only a value enclosure, not a derivative bound or a proof of a unique root. It includes every component and every boundary root. It makes the old extremely conservative C_B unnecessary for locating this existing zero set more sharply, without changing the family chosen using that old C_B.

## Finite numerical scale, certified only with rational inequalities

Using e<3 gives M1<10^23 by fixed integer arithmetic. Using e>8/3 and pi>3 in the OLD frozen lower threshold gives

    a>8*pi*16*3888*exp(108)>1492992*(8/3)^108>10^50.

The exact rational checks are scripts/root_constants001.py and calculations/ROOT_CONSTANTS_001.json. These bounds are deliberately coarse; no floating approximation to the frozen n, a, degrees or PDE is performed. They make subsequent finite error comparisons possible but supply no missing degree-two remainder.

First remaining arrow: complete K=H2+5H1+10H0 polynomial response at all roots (M2), including the quadratic S_a term and cubic term, with explicit constants small enough at this SAME a.

# M003: exact source anchor and finite all-root substitution costs

AUTHOR_RESEARCH. This does not complete a separating proof. Same frozen family and all physical conventions.

Write K=H2+5H1+10H0, v=ab, s=a+b and Qx=x²+3ix-3. Direct exact common-denominator subtraction gives

    K(0)=15*pi*N/[Qa Qb (a+i)(b+i)],
    N=-3s²-5v+12+i*s*(2v-12).

With u=1/a, b=a+pi,

    N/a³=4i+(-17+6i*pi)u+(-17*pi+i*(2*pi²-24))u²
                  +(12-3*pi²-12i*pi)u³.

The normalized denominator is

    D=(1+3iu-3u²)(1+(2pi+3i)u+(pi²+3i*pi-3)u²)
                  *(1+iu)*(1+(pi+i)u).

For the frozen a>=100000, pi<4 gives |N/a³-4i|<=300u and |D-1|<=23u: bound the four factor deviations by4u,12u,u,5u and expand their product, or use exp(22u)-1<=23u. Also |D|>=1 by the exact all-degree Hankel denominator bound and |a+i|>=a, |b+i|>=b. Therefore

    |a³ K(0)-60i*pi|<=24000/a.                         (M3.1)

This is actual finite rational source algebra, not an assumed asymptotic sign.

## All-root vector substitution

Old threshold binding gives ||J_a-J_inf||<=L/a+56/sqrt(a), ||J_a^-1||<=8 and |aG0-(0,3pi)|<=132/a. With z_inf=(1,0,1,0), J_inf z_inf=-(0,3pi). Combining with M002's improved enclosure, every z in Z1 obeys

    |az-z_inf|1 <= (1056+16L+8M1)/a+896/sqrt(a)=Ew.     (M3.2)

No continuous selected root or uniqueness is used.

For the candidate leading column Phi(lambda)=exp(-i lambda)(-60+60i lambda+(15/2)lambda²), on[0,6] one has |Phi|<=690 and |Phi'|<=840. The exact rounded lambda differs from its target by<2/sqrt(a). Consequently, IF the outstanding linear module proves

    |a² DK(0)[epsilon_j P_j]-Phi(lambda_j)|<=Elinear(a),

then throughout ALL Z1,

    |a³ DK(0)z -[Phi(0)+Phi(pi)]|
         <=690 Ew+6720/sqrt(a)+4 Elinear(a).            (M3.3)

The target sum is -60i*pi-(15/2)pi². Thus (M3.1)-(M3.3) isolate a negative-real candidate -(15/2)pi² with actual root-location costs already paid; the hypothesis on Elinear and the complete nonlinear terms are NOT filled by this implication.

M002 proves M1<10^23 and frozen a>10^50 using exact rational checks. L is the old explicitly fixed P3 constant. These observations explain why reasonably explicit new remainder constants can be compared at the original radius; they do not authorize enlarging it.

First remaining arrow: explicit linear Elinear and quadratic/cubic correlated bounds, joined with the already paid quartic and actual-current-wall Green correction. Until then no INFEASIBLE statement.

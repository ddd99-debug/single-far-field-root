# A04 failed implementations and exact remaining comparison

AUTHOR_UNVERIFIED. These are diagnoses inside the whole manuscript, not
verifier outcomes and not refutations of a source-specific physical bound.

## Paired full H/J test

The full equations are C_R a=-K b and C_R b=K a, with
K rho=k d rho+J(nu rho). The weighted equations contain BOTH [H,h]
and [J,h]. The complete 12-column matrix on each own wall and the
24-column joint radiation matrix are in Sections 3-4 of the whole body.

In the intended antisymmetric weight trace, tangential/curvature/incidence
terms have multiplier hg and cancel. The surviving J term is a same-phase
Gram entry, whose weight skew is zero; the skew of [J,h] is also zero.
The [H,h] term expands to the original left side. Using the other real
equation gives the transposed same row. This implementation is exactly
dependent, rather than merely missing a numerical constant.

Replacing C_i b_i by zero would drop the actual derived conjugate-incident
column. Sections 3.8-3.9 retain P_sharp, the full original F and the two
own outgoing compensations. The source signs (1,-lambda) remain distinct
from the own-trace signs (1,lambda); lambda=-1 keeps the SUM source.

## Full cross-wall radiation absorption

The real factorization is B=E_H+R_J, not B=R_J. Section 5.5 defines every
term. The full positive-J formula (6.5) pays R_J by an explicit product
of the original compact-field test and full Poisson radiation norms.
It proves |R_J|<=C epsilon^(N+2). All common, material-filled and hidden
fluid terms remain in (5.6)-(5.8). No such estimate for E_H is proved.

The physical bound |B|<=C epsilon^(N+2) is NOT REFUTED. In this fixed
source expansion it would be equivalent to p_nm=0. No physical pair
with p_nm nonzero has been constructed or assumed to exist.

## Different quantitative test completed in this round

For N_T with multiplier exp(-|xi|/T)/|xi|^2 and exact kernel
arctan(T|x|)/(2pi^2|x|), the SAME weighted physical sources obey

 |B^(T)-epsilon^(N+2)L_AB log T|
 <=C epsilon^(N+2)+C epsilon^(N+4)T^2+C epsilon^(N+6)T^4,

provided T>=1 and epsilon T<=c_* for a fixed positive c_*. The v1-v2
global-supremum estimate with T^5,T^7 is preserved; the current body
improves it by a complete midpoint parity estimate of the actual fibers.

The original full real resolvent differs from the Newton test by
O(epsilon^(N+2)), with its complete kernel difference
(cos(k|x|)-1)/(4pi|x|) estimated in Section 9. The fixed Fourier pole
and all bounded spectral neighborhoods also contribute at that finite
scale. Thus T=epsilon^(-eta), 0<eta<1, gives eta and 1-eta portions
of the ORIGINAL log coefficient. It is the unchanged p_nm coefficient.
This is a comparison of the defect itself, not just its source norm.

Ordinary positivity of N_T gives a T^2 cost on the actual four columns.
The full normalized leading Gram matrix is block diagonal with two
positive weight Gram matrices whenever A,B are independent. It has no
hidden null direction available for cancelling that leading cost. If
the weights are dependent, the original skew is identically zero.
Subtracting the leading T^2 energy would require a new positivity result;
the subtraction is not justified by positivity of the original form.

## Exact logical stress tests and limits

The sign test was reconstruction of the entire Green identity, not a
freely assigned density example. The paired cancellation was evaluated
both from (3.7) and from the full matrix (4.2). The radial kernel and
its positive-energy constant were integrated directly. The source
moment calculation checks the lowest j=2 case by the same signed parity
and retains the first even correction and the surface Jacobian. The
near/intermediate-region audit retains the longitudinal odd cancellation
needed to avoid a false epsilon loss.

No physical counterpair, root, donor, radius experiment or arbitrary
replacement source was used. These tests refute only the suggested
algebraic deletion or automatic positivity inference. They do not
refute the actual source-specific bound or the original uniqueness goal.

## Consumer and recommendation

The original interface is still
D9 C1+D1 C9=R_nm+p_nm. The complete A07 two-pole collapse is unaccepted.
Conditional on that WHOLE assertion, the needed simultaneous rows remain
R_nm+p_nm=0 and D9 C0-8C9=0. Even p_nm=0 would leave R_nm and the
second row, including C0=C1=C9=0. All definitions and lower sources
are copied unchanged in SOURCE_INTERFACE.md and the whole Appendix A.

Route worth continuing: uncertain. Do not repeat the paired skew or the
positive N_T Cauchy estimate as a new restriction. Any next implementation
must use an additional actual two-wall source relation to cancel/control
the full H contribution, equivalently the two off-shell portions in
(2.5), and connect it with R_nm and the other complete rows. The new
spectral comparison gives an explicit test for such a proposed estimate:
it must pay both fractions for every 0<eta<1, while the full fixed-k
radiation contribution is only of finite scale. General P-zero and
general N/X/CB/SC remain OPEN.

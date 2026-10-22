# Complete seed inverse: an actual negative tail response

AUTHOR_RESEARCH; RH_MODE=RETHLAS_ONLY; HISTORY_AWARE; gpt-6-astra/ultra requested, actual backend UNKNOWN. This is a structural countertest of an order argument, not a nonvanishing certificate for C_seed. No numerical experiment or abstract replacement operator is used.

## Statement and hypotheses

Use EXACTLY C110 B003's real T(u)=Dstar^-1 P_high A(u) on l-infinity, u in I=[2/25,9/100], with v=1/10 and the actual seed radii a,b. Write q=a/b and theta=-alpha/beta>0. Let e_j denote the normalized high-output coordinate vector, indexed from zero. Then

    lim_{n->infinity} (T(u)^-1 e_{n+2})_n = -c2 < 0,

uniformly in u in I, where

    c2=(3/5)(q^2+theta q^3)/(1+theta q^3),
    c4=(3/5)(q^4+theta q^3)/(1+theta q^3),
    c6=(q^6+theta q^3)/(1+theta q^3).

In particular this ACTUAL complete inverse is not order preserving on real coefficient l-infinity. The nonnegative coordinate load in this test is a test of the operator; it is NOT the physical source W1 and is not offered as an admissible new incidence.

## Dependencies

Frozen packet002/dependencies/C095_infinite_inverse.tex: the exact A, M coefficients, radial recurrence, all-degree tail proof, and full high inverse. Frozen C105_B_SEED.md sections 4-5 and C105_B_CHORD.md equation (8): fixed Dstar convention and uniform ||T^-1||<8. Only their explicit arguments are used; no historical verdict. The old certificate bounds .100<q<.101, -.21<alpha<-.20, 8<beta<9 imply theta>0. Complete certificate specification and the relevant actual proofs were read. No new run of the certificate.

## Proof

Let er_l=Re E_l and ei_l=Im E_l. The exact recurrence for R_l(r)=r(-y_l(r))/((2l-1)(-y_{l-1}(r))) is

    R_{l+1}(r)=1-r^2/[(2l+1)(2l-1)R_l(r)].

The frozen tail proof bounds R_l away from zero, hence R_l(r)->1 for r=a,b. Its exact quotient formula for er_l then gives, for every fixed integer s,

    er_{l+s}/er_l -> q^s,     ei_{l+s}/er_l -> 0.

The second limit follows from the proved superfactorial ratio bound; fixed negative s are allowed once l is large. These radial quantities are independent of u. The M entries on shifts +3,+1,-1,-3 converge respectively to 5/16,3/16,3/16,5/16.

Physical row n+3, normalized row n, has only columns n-3,...,n+9. Every diagonal-ei or double-M-ei term, and every u-dependent one-M-ei term, divided by er_n tends to zero, uniformly for bounded u. Its real one-M terms have columns n,n+2,n+4,n+6. Their coefficients before normalization are

    v M[n+3,n+2j] (alpha er_{n+3}-beta er_{n+2j}), j=0,1,2,3.

The frozen denominator satisfies

    Dstar[n]/er_n -> (5v/16)(alpha q^3-beta) != 0.

The same remains true although Dstar is frozen at u=.085: the term depending on that u is imaginary-radial and vanishes in this ratio. Thus the entire normalized row converges, uniformly in u, to the row of the bilateral operator

    T_infty = I+c2 S^2+c4 S^4+c6 S^6,
    (S y)_k=y_{k+1},  k in Z,

with exactly the three positive constants displayed above. This is a proved limit of the physical T, not a substitute in its definition. The existing complete-tail bound and D/Dstar->1 give c2+c4+c6<.04 (a weaker <=.04 also suffices). Therefore Q=c2 S^2+c4 S^4+c6 S^6 has norm <1 on l-infinity(Z), and T_infty^-1=sum_{j>=0}(-Q)^j.

For any sequence n->infinity and any u_n in I, put x^(n)=T(u_n)^-1 e_{n+2}. The actual full inverse bound gives ||x^(n)||_infinity<8. Shift to y^(n)_k=x^(n)_{n+k}, defined for k>=-n. A diagonal subsequence converges at every integer k to a bounded y. Each original row has finite fixed bandwidth; passing to its exact equation gives

    T_infty y = e_2 on Z.

The bilateral contraction makes this bounded solution unique. Since Q uses only the positive shifts 2,4,6, (Q e_2)_0=c2 and (Q^j e_2)_0=0 for every j>=2. Hence

    y_0=(T_infty^-1 e_2)_0=-c2.

Every subsequence admits the same unique coordinate limit. This proves the stated full limit. Allowing arbitrary u_n proves uniformity on I by the same contradiction/subsequence argument. In particular for all sufficiently large n, uniformly on I, the actual inverse entry is less than -c2/2. No value of n is asserted or generated.

## What is refuted, and what is not

Refuted implication: the physical full seed inverse can be treated as order preserving in its actual real coefficient space to make a signed source pairing automatically nonnegative. A positive normalized coordinate forcing already has a negative actual response coefficient. Full backward entries and finite-head influence are retained throughout the limiting proof; they are not set to zero at finite n.

This does NOT evaluate W1, ell0 T^-1 W1, any entry of C_seed at a root, the projected quadratic coefficient, or a positive-t inverse. It is not a counterexample to rank one, CB, or SC. Coefficient order positivity is different from outgoing-energy positivity; neither may be substituted for the other.

## First open arrow and reproducibility

The remaining source-specific arrow is a signed bound on the ACTUAL ell0 T^-1 W1 with the two chord correction terms and full residual. Reproduce this structural calculation from the four exact M formulas, radial recurrence, frozen denominator and actual <8 inverse bound; no executable scattering calculation is required. This is an author derivation, with corpus novelty UNKNOWN and review/service NOT_SUBMITTED. It is a diagnostic supporting the main attack, not a mature M1 result.

Terminal verdict: CHECKPOINT.

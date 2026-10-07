# Phase049 Section 5 and certificate audit

RH_MODE = AUDIT_RH. History visibility: the supplied phase049 statement/proof, current-run artifacts, and local verification instructions only.

Terminal verdict: CERTIFIED_NUMERIC.

This verdict concerns the five full-tail rational enclosures and the analytic validity of the all-mode inequalities used to complete them. It does not adjudicate the whole statement S(A)-(D); that decision remains with the root verifier.

## Statement and hypotheses

For k=a=1 and real t>=1, verify the two explicit bounds in C, and verify the supplied program's enclosure of the actual complex series at t=2,8,32,128,512. The applicable coefficient is a_l=i(2l+1)j_l(1)/h_l(1), and the series is summed against P_l(t).

## Sequential mathematical checks

1. Equation (22): the ratio between successive absolute summands in (1), at argument 1, is 1/[2m(2l+2m+1)] for the mth step. It is less than one. The first correction is at most 1/6, and the remaining alternating contribution is strictly positive after subtracting that correction. Hence (5/6)/(2l+1)!! < j_l(1) <= 1/(2l+1)!! for every l>=0.
2. Equation (23): dividing -y_(l+1)=(2l+1)(-y_l)-(-y_(l-1)) by (2l+1)!! gives exactly the displayed normalized recurrence, including the denominator (2l+1)(2l-1). The starting values follow from the displayed y_0,y_1.
3. Equation (24): telescoping the recurrence and using Y_(j-1)<=Y_1 gives Y_l >= Y_1[1-sum_{j=1}^{l-1}1/((2j-1)(2j+1))]. The sum is 1/2-1/[2(2l-1)]. The positive lower bound closes the induction that Y_l decreases for l>=1. Since Y_1=cos(1)+sin(1)>4/3, this bound is >1/2. The separate l=0 claim follows from cos(1)>1/2; the upper bound 2 follows from sin(1),cos(1)<1.
4. Bounds on r_l: combining the j_l bounds with 1/2<Y_l<2 yields the displayed lower and upper bounds with constants 5/12 and 2. Since (2l+1)[(2l-1)!!]^2>=1, the upper bound also gives r_l<=2.
5. Equation (25): from -Re(a_l)=(2l+1)r_l/(1+r_l^2), the lower bound is (2l+1) times the lower bound on r_l divided by 5, giving exactly 1/[12((2l-1)!!)^2]. Also |a_l|=(2l+1)r_l/sqrt(1+r_l^2) <= (2l+1)r_l. Every real part is negative and every imaginary part is positive.
6. Explicit full-series bounds: multiplying the coefficient lower bound by the positive last term in (16) gives [2(t-1)]^l/[12(2l)!]; summing yields the stated cosh lower bound. Multiplying the upper bound by (2t+1)^l and using (14) gives 2 sum (2l+1)(2t+1)^l/(2l)!, exactly the stated cosh-plus-sinh upper bound. The inequality -Re(f_1)<=|f_1| follows from the sign and the modulus inequality.
7. Omitted tail: for T_l=(2l+1)X^l/(2l)!, the exact ratio is X(2l+3)/[(2l+2)(2l+1)^2]. Its bound by 3X/[2(2N+3)^2] holds for every l>=N+1 because (2l+3)/(2l+2)<=3/2 and 2l+1>=2N+3. Thus 2T_(N+1)/(1-rho_N) bounds every omitted complex term in absolute sum whenever rho_N<1. The code's first term and cutoff indices exactly match this rule.

## Program checks and exact reproduction

- `trig_interval` brackets the alternating sine and cosine sums by two successive partial sums using Fractions.
- `j_interval` uses the correct relative-term recurrence, exact odd double factorial normalization, and successive partial sums through m=60 and m=61.
- The unnormalized -y_l interval recurrence subtracts the opposite endpoint of the previous interval, so its enclosure direction is correct. Every required positive endpoint is checked during execution.
- Every Legendre value is calculated as an exact Fraction by its recurrence. The sample t values exceed 1, so P_l(t)>0; the code also checks this positivity.
- With all quantities positive, denominator lower/upper squares and numerator endpoint products give valid real and imaginary coefficient intervals. Correlation between numerator and denominator can only widen these enclosures.
- The partial sums enclose modes 0 through N. The complete omitted tail is added to each upper endpoint. The lower endpoints require no subtraction because all omitted contributions to -Re and Im are positive.
- `Decimal(int)` is exact. The sole division in the decimal endpoint conversion uses ROUND_FLOOR for a lower endpoint and ROUND_CEILING for an upper endpoint. The positive tail is also rounded upward.
- The scaled logarithms use rounded midpoints and are correctly labeled diagnostics; they are not used as inequalities or as proof of an asymptotic limit.

The exact supplied code was executed with the permitted installed interpreter and exited 0. `compare_author_output.py` compares every metadata field, every cutoff, every decimal endpoint, every tail bound, and every diagnostic string against the supplied author output. It exited 0 and reports exact structural JSON equality for all five records.

## Dependencies and scope

The analytical audit uses the supplied defining series (1), the real/imaginary coefficient formula (11), the elementary central-binomial bound (14), and the positive Legendre expansion (16)-(17). Their application in Section 5 is correct. The root audit independently verifies the preceding sections establishing the actual physical far field. No external-paper theorem is used in this delegated section, and no floating-point corroboration is promoted to proof.

Critical errors: none detected. Gaps: none detected. First unsupported implication within this delegated scope: none. The full proof's acceptance is outside this delegated scope.

## Reproduction

From the verification workspace, run the following commands with the already-installed interpreter:

```powershell
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' results/20260918T033352Z_2817cfe8f1ea/certificate_audit/growth_certificate.py
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' results/20260918T033352Z_2817cfe8f1ea/certificate_audit/compare_author_output.py
```

The exact source, generated JSON, raw stdout/stderr, comparator source, comparison report, dependency graph, state delta, and hashes are retained beside this report. No package installation or environment change was performed.

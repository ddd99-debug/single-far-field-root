# All-index proof of the two single-carrier asymptotics

This independent supplement supplies the uniform summation details for section 2 of the frozen `ACTUAL_PRODUCT_REDUCTION.md`. It does not change that source. It proves the stated asymptotics for each fixed R in {a,b}; no assertion uniform in varying R or about the reflected factor or full product defect is made.

## 1. Statement

Fix R>0, A>0, z>0. Put c_l=(2l)!/[2^l(l!)^2], the leading coefficient of P_l. Suppose

`alpha_l=A(-i)^l z^l/(2l-3)!! (1+eta_l)`, l>=2,

where eta_l=O(1/l), possibly complex. Define

`K(t)=sum_{l>=2} alpha_l P_l''(t)`.

Let real C_l satisfy `C_l=-(l+1)/R+O(1/l)` at large l, with finite values for all l>=0. Define D on this series by

`D(P_l'')=2 sum_{0<=j<l, j=l mod 2}(2j+1)(C_j-C_l)P_j`.

Then, as T tends to positive infinity,

`K(iT)=-2Az^3 T exp(zT)(1+O(1/T))`,

`DK(iT)=-(4Az^2/R) exp(zT)(1+O(1/T))`.

All constants may depend on the fixed data. The second quotient follows:

`DK(iT)/K(iT)=2/(RzT)(1+O(1/T))`.

The assumptions hold for the actual infinite coefficients and real outgoing DtN values in the frozen candidate, as checked in `AUDIT.md`. Factorial decay makes these series and their products locally uniformly convergent as entire functions.

## 2. Positive polynomial bounds on the imaginary ray

For T>=1, write

`P_n(iT)=i^n c_n T^n E_n^0(T)`,

`P_l''(iT)=i^{l-2}l(l-1)c_l T^{l-2} E_l^2(T)`.

The alternating real coefficients of a Legendre polynomial are made positive by these phases. The exact coefficient formula gives the ratio of the p-th lower term to the preceding term in P_n as

`(n-2p+2)(n-2p+1)/[2p(2n-2p+1)T^2]`.

For P_l'' the numerator is instead `(l-2p)(l-2p-1)`, with the same denominator at n=l. Each ratio, when its term is present, is at most n/(2pT^2), respectively l/(2pT^2). Thus

`1<=E_n^0(T)<=exp(n/(2T^2))`,

`1<=E_l^2(T)<=exp(l/(2T^2))`.

These estimates hold for every index, including indices much larger than T. In particular one need not discard a high-index region or interchange an uncontrolled saddle limit.

The exact leading-coefficient relation also yields, for 0<=j<=m,

`c_j/c_m <= B 2^{j-m} sqrt((m+1)/(j+1))`

with a universal constant B. Indeed

`c_j/c_m=2^{j-m} product_{n=j+1}^m [n/(n-1/2)]`,

and its extra logarithm is at most `sum_{n=j+1}^m 1/(2n-1)`. Comparing this decreasing sum with an integral gives a bound `1+(1/2)log[2(m+1)/(j+1)]`. Hence B=e sqrt(2) suffices; j=m is immediate.

## 3. Sum for K, with both errors controlled

By enlarging the constant in the asymptotic, `|eta_l|<=M/l` may be assumed for all l>=2: finitely many initial coefficients cause no problem because their leading comparison coefficients are nonzero.

Set x=zT and s=1/(2T^2). Using `c_l/(2l-3)!!=(2l-1)/l!`, the exact leading sum is

`-A T^-2 sum_{l>=2}(2l-1)l(l-1)x^l/l!`

`=-A T^-2(2x^3+3x^2)exp(x)`.

This identity follows either by applying x d/dx to exp(x) three times or by the factorial moments of the exponential series; no saddle approximation is involved.

Replacing E_l^2 by 1 introduces an absolute error bounded by A T^-2 times the difference between this positive polynomial-exponential sum at u=x exp(s) and at x. Since u-x=O(1/T), and u/x=1+O(1/T^2), the relative error is O(1/T).

The coefficient error is bounded by

`AM T^-2 sum_{l>=2}(2l-1)(l-1)u^l/l!`.

This is O(T^-2 u^2 exp(u)), compared with a leading magnitude of order T^-2 x^3 exp(x), so its relative size is O(1/T). It also controls the product of the coefficient and polynomial errors. Hence the first claimed asymptotic follows. The finite starting-index adjustments, if separated instead, would only be polynomials and exponentially negligible.

## 4. Uniform bound for the lower terms of D(P_l'')

The C_l hypothesis implies the two bounds

`C_{l-2}-C_l=(2/R)(1+epsilon_l)`, `|epsilon_l|<=M/l`, l>=2,

and

`|C_j-C_l|<=M_R(l-j+1)`, 0<=j<=l.

The finitely many small indices are included by increasing the constants. No sign of an individual small-index difference is assumed.

Put m=l-2 and

`B_l(T)=(4/R)(2l-3)c_m T^m >0`.

The highest j=m summand in D(P_l'')(iT) is exactly

`i^m B_l(T)(1+epsilon_l)E_m^0(T)`.

For each lower summand j=m-2n, n>=1, divide its magnitude by B_l(T). The coefficient-ratio bound above, `|C_j-C_l|<=M_R(2n+3)`, and

`[(2j+1)/(2m+1)]sqrt((m+1)/(j+1))<=2`

give an upper bound

`M(2n+3)(4T^2)^(-n) exp(ms)`.

For T>=1, the sum over every n>=1 is at most `M' T^-2 exp(ms)`, since the positive geometric series and its first moment converge uniformly when 1/(4T^2)<=1/4. Thus for all l>=2,

`D(P_l'')(iT)=i^m B_l(T)[(1+epsilon_l)E_m^0(T)+r_l(T)]`,

`|r_l(T)|<=M' T^-2 exp(ms)`.

This is an all-index bound. In particular it covers the entire weighted tail that was only briefly mentioned in the author text.

## 5. Exact exponential summation for DK

The key identity is

`(2l-3)c_{l-2}/(2l-3)!!=1/(l-2)!`.

Consequently the ideal highest-monomial sum, after multiplication by the leading alpha_l and its phase, is exactly

`-(4A/R) sum_{l>=2} z^l T^{l-2}/(l-2)!`

`=-(4Az^2/R)exp(x)`.

Using m=l-2, the full expression is

`DK(iT)=-(4Az^2/R) sum_{m>=0} x^m/m!`

`  * (1+eta_{m+2})[(1+epsilon_{m+2})E_m^0(T)+r_{m+2}(T)]`.

Both coefficient corrections are O(1/(m+2)); their product satisfies the same bound. Their sum, including the E factor, is controlled by

`M sum_{m>=0} u^m/[m!(m+2)] <= M exp(u)/u`,

where the inequality follows by writing the sum as `integral_0^1 t exp(ut) dt`. Since u=x exp(s), this is O(exp(x)/T).

The E_m^0-1 contribution is at most `exp(u)-exp(x)=O(exp(x)/T)`. The all-index lower-j remainder sums to at most `M T^-2 exp(u)=O(exp(x)/T^2)`. All sums here are positive absolute majorants over the complete index range. This proves the second asymptotic, including uniform control of its infinite tails.

The K leading term is nonzero, so K(iT) is nonzero for all sufficiently large T, even with complex errors. Dividing the two asymptotics proves the quotient assertion.

## 6. The precise omitted factor in the original abbreviated ratio

For the highest j=l-2 term compared with the full P_l''(iT), the exact ratio is

`[2(C_{l-2}-C_l)/(2l-1)] * [E_{l-2}^0(T)/E_l^2(T)]`.

The first bracket alone is the exact ratio of highest monomial coefficients. In a window l comparable to T, the second bracket equals 1+O(1/T), so its omission does not change the claimed asymptotic. Sections 4–5 supply a proof that does not need to choose such a window at all.

## 7. What this supplement does not infer

Neither the O(1/l) coefficient asymptotic nor the one-ray estimates control K#(iT), D K#(iT), their bracket in the exact product formula, or the output-coefficient transfer between the two radii. Those expressions involve alternating sums and potential cancellation. No slowly-growing-conjugate premise is accepted here. No numerical probe is used in this proof. There is no conclusion about failure of the actual second-order outgoing range or about the original obstacle conjecture.

# Independent audit of localized and carrier transfer

Run: `20260908T214907Z_910f372823f4`.

Role: independent analytic-transfer helper, configured GPT-6 Astra / ultra; `RH_MODE=AUDIT_RH`. Allowed history: the submitted statement/proof and root assignment only. No previous verification verdict is a premise. Input binding: `prompt.md`, SHA-256 `6b779099ecd097e8eed68df9f034a7cdd9d0cdb7d08440fc722d33a140abc66b`.

Scope: the main localized proof, Sections 2–6, and the complete M37 carrier/kernel/phase-transfer proof and special-carrier identity. I read these in their written order. The root is independently checking the physical carrying construction, external sources, computational replays, and the complete submitted packet. No code replay or external-source check is claimed by this helper.

Finding: no substantive mathematical error or gap was found in the assigned analytic arguments. The details below give independently reconstructed checks, rather than relying on the submitted finite arithmetic outputs. This component finding is not a verdict on unreviewed portions of the packet or on the original physical conjecture.

## Frozen hypotheses and target scope

The main actual application fixes the radii, physical first-order construction, and the finite real output convention. For the analytic localized formula only a fixed positive radius is needed; for the quotient and transfer only fixed `0<a<b`, the eventual Neumann ratio, and a fixed finite real extension are needed. Thus the first-two-root assumption is legitimately unused in the universal analytic parts, while it remains part of the actual application. No low Neumann denominator is divided by. Physical output degrees are `l=n+1>=1`; an `l=0` assertion in the scalar quotient formula refers to a finite extension and does not introduce a physical mode.

## Main Section 2: localized normalized-Neumann moments

1. The normalization and exact series agree. At `l=0`, the left side is `cos R`, matching `0F1(1/2;-R^2/4)`. The full M37 derivation supplies the general half-integer identity and has no zero Pochhammer denominator.
2. Re-indexing the proposed density by `m=j+1` gives `A_R x^(-3/2) sum_j [A_R(1-x)/x]^j/[j!(j+1)!]`. This is exactly the displayed `I_1` expression. It is analytic at `x=1` with value `A_R`, and the square-root notation is removable in its series interpretation.
3. For `1<=m<=l`, the `m` Pochhammer factors are negative. The factor `(-A_R)^m` cancels their sign. The beta integral has parameters `l-m+1/2>0` and `m>0`, and gives precisely the reciprocal product from `l-m+1/2` to `l-1/2`. This includes `m=l`.
4. On `[0,delta]`, discard `(1-x)^(m-1)<=1`, integrate `x^(l-m-1/2)`, and use `1/(l-m+1/2)<=2`. This yields (2.5) with the factor `2 sqrt(delta) delta^l`. Its remaining sum is finite for every fixed positive `delta`.
5. For `m=l+s`, the absolute Pochhammer is `(1/2)_l(1/2)_s`. The factorial inequality `(l+s)!>=l!s!` gives (2.6). Also `(1/2)_l>=l!/2^l`, so its `l`-dependent prefactor is bounded by `(2A_R)^l/(l!)^2`. Dividing this by any fixed `delta^l` remains bounded over all nonnegative integers.
6. On `[delta,1]`, the positive density series converges uniformly. Dropping `x^l` and `(1-x)^(m-1)` gives the bound in (2.7). The consecutive term ratio is `D/[m(m+1)]`, where `D=A_R/delta`; it is eventually at most `delta/2`. Hence its tail is bounded by a constant times `delta^l`.
7. The three controlled differences are exactly the missing beta-integral segment, the full signed series tail beyond `l`, and the added density tail on `[delta,1]`. No uncontrolled integral at zero is used. The finitely many starting cases, including `l=0`, are absorbed into the constant.

Theorem 2.1 therefore passes all modes and retains the necessary localization limitation.

## Main Section 3: Volterra resolvent and quotient

1. Under `x=exp(-y)`, the correct Laplace density is `rho_R(y)=x f_R(x)`. Substitution into the preceding series gives exactly `A_R exp(y/2) sum_j [A_R(exp(y)-1)]^j/[j!(j+1)!]`.
2. The series is locally uniformly convergent for complex `y`, because `exp(y)` is bounded on each disk and the denominator has two factorials. The density is entire and real on the real axis. Differentiating at zero gives `rho_R(0)=A_R` and `rho_R'(0)=A_R/2+A_R^2/2`.
3. Complex segment convolution of entire functions is entire. Its iterates are simplex integrals, with the `n`-fold integration volume `|y|^n/n!`. The proposed resolvent series is therefore locally uniformly convergent on every complex disk. The same factorial estimate applied to the homogeneous equation proves uniqueness. There is a single consistent entire function `m`, rather than unrelated solutions for each `L`.
4. With `delta=exp(-L)`, Theorem 2.1 gives the two truncated Laplace expressions with errors bounded by constants times `exp(-lL)`.
5. Expanding `(1+A_l)(1+M_l)-(1+B_l)` leaves `A_l+M_l-B_l+A_l M_l`. The Volterra equation cancels exactly the convolution contribution in the triangle `y+v<=L`. The remaining integral is the complementary triangle in the square, as displayed in (3.7).
6. The complementary triangle has finite area, bounded integrand factors, and `exp[-l(y+v)]<=exp(-lL)`. This proves its error estimate including `l=0`.
7. The finite Laplace integral of `m` is bounded uniformly over all nonnegative integer `l`. Thus replacing `1+A_l` and `1+B_l` by the normalized radial coefficients does not increase the error scale.
8. The normalized coefficient `u_l(a)` tends to one: the localized integral tends to zero by dominated convergence, and the error tends to zero. Consequently it is bounded away from zero in the tail. Division is valid precisely where the actual Neumann ratio is prescribed.
9. Multiplication by `xi^(l+1)` changes the error to a constant times `(xi exp(-L))^l`. Fixed finite output differences are also bounded at that scale after increasing the constant, since its base is positive. There is no uniformity claim over changes in the finite convention.
10. Let `D=b^2-a^2`. At zero, `m(0)=D/4`. The first derivative of the convolution contributes `rho_a(0)m(0)`, so `m'(0)=D/8+(b^4-a^4)/32-a^2D/16=D/8+D^2/32`. The stated second coefficient is correct.
11. Standard finite-interval integration by parts, with an endpoint at positive `L`, gives the stated inverse-`l` expansion. On replacing `l` by `n+1`, its second coefficient becomes `D^2/32-D/8`, agreeing with the independently checked M37 expansion.

Theorem 3.1 passes without a complex-degree reciprocal, a quotient-zero hypothesis, or a global Mellin measure.

## Main Section 4: completed Gegenbauer transfer

1. The measure `(2/pi)sqrt(1-u^2)du` has total mass one and even moments `(1/2)_r/(2)_r`; its odd moments vanish. The coefficient identity `(3)_(2r)(1/2)_r/[(2r)!(2)_r]=(3/2)_r/r!` is correct.
2. Expanding the generating function near its origin gives `(1-zt)^(-3) [1-z^2(t^2-1)/(1-zt)^2]^(-3/2)=(1-2tz+z^2)^(-3/2)`, using the branches analytic at `z=0`. Thus the integral polynomial is exactly `C_n^(3/2)` with the stated factor `(3)_n/n!`.
3. The identity is polynomial in `t` degree by degree. Changing the square root is absorbed by `u -> -u`. The locally uniformly convergent sum is therefore entire, including at `t=+1,-1`; this does not require a contour crossing argument.
4. Independently from Rodrigues projection, the coefficient in `t^(n+2r)` is `L_n^(-1)(n+2r)!/[n!4^r r!(n+5/2)_r]`, where `L_n=2^n(3/2)_n/n!`. Multiplying by `(3)_n/n!` gives exactly the displayed generator formula (4.3a), including its inner `n!` denominator. There is no missing or duplicated normalization factor.
5. Entire exponential type implies a Taylor coefficient bound `|a_n|<=CB^n/n!` after choosing a sufficiently large fixed `B`. Inserting this into the exact projection and using `(n+5/2)_r >= (n+5/2)^r` gives (4.3).
6. Consequently the generator coefficients are bounded by `(B/2)^n/n!` times a fixed polynomial in `n`; the polynomial ratio is `(3)_n/(3/2)_n=O((n+1)^(3/2))`. This proves that `J_f` is entire and has type at most `B/2` in the stated limiting/enlarged-constant sense.
7. For complex `t`, `|t+u sqrt(t^2-1)|<=2|t|+1`. Combining this with the coefficient estimates bounds a multiplier of size `C_0 s^n` by an entire function of type at most `Bs`. Polynomial coefficient factors can be absorbed by an arbitrarily small enlargement of the type. This is sufficient for every later epsilon estimate; the proof does not require a sharp constant at the exact endpoint type.
8. The sums used in the angular identity and projection are locally uniformly absolutely convergent. All coefficients belong to the completed input function, so the identity introduces no factorization of a product transform.

## Main Section 5: actual substitution and global small-type error

1. At physical degree `l=n+1`, `S_s` has multiplier `s^(l+1)`. Thus `exp(y)(xi exp(-y))^(l+1)=xi^(l+1)exp(-ly)`. The factor `exp(y)` in (5.1) is necessary and correct.
2. On the finite `y` interval, `m` is bounded and the angular series are uniformly controlled on each compact `t` set, since `s` ranges in a fixed compact subinterval of `(0,1)`. This justifies summing and integrating and proves (5.1) exactly.
3. The remainder multiplier at `l=n+1` is bounded by a constant times `(xi exp(-L))^n`. Section 4 therefore bounds its type by `B xi exp(-L)`, with arbitrary small enlargement. Choosing this strictly below the desired epsilon leaves room for absorbing every polynomial factor. Any fixed finite-mode contribution is a polynomial and satisfies the same global epsilon bound after increasing the constant.
4. Substituting into the exact carrying identity (1.2) gives exactly (5.3) with `r_epsilon=-Im_# Pi R_L A`. Reflection/conjugation preserve the modulus bound and `Pi` subtracts a constant. This remainder is real-entire. The bound is global, not merely sectorial.
5. The integral density and output multipliers are real and parity preserving. Assuming the supplied exact even carrying reduction, the same reasoning applies to its four completed mixed products and the even remainder.
6. The imaginary-ray angular expression has argument `i s[T+u sqrt(T^2+1)]`, correctly accounting for a square root of `-T^2-1`. The `#` operation requires the separate generator of `A#`; it is not a numerical imaginary part at `iT`.
7. Allowing a different `L` for each epsilon does not put one fixed error into `E_2`, and the text explicitly avoids this inference. It also does not prove that the remaining exact integral is nonzero or carries a particular endpoint type.

## Main Section 6: endpoint coefficients and nonclosure

1. The exactly geometric multiplier has the M37 radial correction `D=0`. Inserting this into the verified Poisson/angular formula gives `g_1(s)=z(s^2-1)/(4s)` and `g_2(s)=g_1(s)^2/2+3(1-s^2)/(8s^2)`. The interval for `s` has a positive lower bound for fixed `L`, so its Poisson mean is uniformly comparable to `T`, and all the asserted remainder bounds are uniform there.
2. In the integral, the substitution `u=1-exp(-y)` gives `exp(y)s^2 dy=xi^2 du` exactly. No factor remains from this Jacobian. After factoring out `xi^2 exp(z xi T)`, the claimed integrand follows.
3. Near zero, `m(-log(1-u))=m(0)+m'(0)u+O(u^2)`. The derivative of `-log(1-u)` is one there. Its constant and linear terms integrate to `m(0)/(z xi T)` and `m'(0)/(z^2 xi^2 T^2)`. The `g_1/T` term contributes `g_1(xi)m(0)/(z xi T^2)`, while variation of `g_1` and the full `g_2/T^2` term contribute only order `T^-3`. The complementary fixed interval is exponentially small.
4. Choosing the remainder type strictly below `z xi` makes its normalized contribution exponentially small. This is possible without changing the transfer or finite convention.
5. Combining coefficients yields `c_1=(1-xi^2)(b^2-z^2)/(4z xi)` and `c_2=c_1^2/2+[D+3z^2(1-xi^2)]/(8z^2 xi^2)`. At `z=b`, `c_1=0` and `c_2=(1-xi^2)/(2xi^2)>0`.
6. The bounded-ray lemma is valid at the strict threshold. Rotate the ray to the negative real axis; choose an exponent `s` strictly between the growth exponent and `1/2`. Then `Re(z^s)>=cos(pi s)|z|^s>0` throughout the slit plane. On the cut annulus, the multiplier `exp(-eta z^s)` kills the outer boundary uniformly, does not increase the slit bound, and tends to one at the small circle. The maximum principle followed by limits in the two radii and then `eta` proves global boundedness, hence constancy.
7. If the asserted amplitude decomposition held, its value on `iT`, divided by `exp(aT)`, would make `F(iT)` bounded with limit `xi^2`. The lemma makes `F` exactly that constant. The remaining terms grow at most `exp(O(sqrt T))` plus an exponentially decaying carrier with sublinear amplitude, while the actual residual is asymptotic to the nonzero quantity `xi^2 c_2 exp(aT)/T^2`. These cannot agree.

Proposition 6.1 therefore disproves the specified strict amplitude class for the actual transfer of the test carrier. It does not establish any actual-load noncancellation.

## Independent checks of the supplied M37 supporting proof

### Projection and exact kernel, M37 Sections 1–2

Rodrigues integration has vanishing boundary terms because its weight factor is `(1-t^2)^(n+1)`. The ratio of the even beta integrals gives exactly the projection coefficient used above; low degrees and opposite parity project to zero. Substituting Taylor coefficients `w^m/m!` gives the displayed `0F1` kernel. Its factorial denominator, geometrically bounded multiplier and elementary polynomial bound make it jointly entire on compact subsets of the two complex variables. The Borel series converges outside a finite circle for exponential-type input; coefficient extraction and uniform convergence justify both projection and kernel summation under that circle integral.

### Whole radial tail, M37 Section 3

For `l=n+1`, the first `floor(n/2)` negative half-integer factors have modulus at least `n/2`; every remaining factor has modulus at least `1/2`. Thus for the long tail their product is at least `n^floor(n/2) 2^(-m)`. The stated bound by `n^(-floor(n/2)) exp(R^2/2)` follows for the complete remaining sum, not just a finite part. For the shorter tail, the exponential-series majorant is order `n^-3`. Direct expansion of the first two terms gives `1+R^2/(4n)+(R^4/32-R^2/8)/n^2`. Quotient expansion and the positive-parameter `0F1` series give the stated `A=(D-z^2)/4` and `B=(D-z^2)^2/32+(5z^2-D)/8`.

### All-index angular and Poisson bounds, M37 Section 4

The exact Gegenbauer coefficient signs align at `iT`. The ratio in (4.1) is bounded by `n/(4rT^2)` over its full finite range, giving `1<=E_n<=exp(n/(4T^2))`. The first two corrections are as displayed. In a central window `X` comparable to the Poisson mean, expansion gives `1+X/(4T^2)-3/(8T^2)+X^2/(32T^4)+O(T^-3)`, uniformly. The global majorant combines with the Poisson moment-generating identity and exponential Markov bounds to make both complementary tails exponentially small. A Taylor expansion of `1/X` with exact fourth-degree remainder and Poisson centered moments proves `E(1/X)=mu^-1+mu^-2+O(mu^-3)`; the analogous expansion proves the inverse-square formula. Multiplying all terms gives exactly (4.7), including the cross term `A/4`. This verifies the full coefficients used by the main proof.

### Completed phase-controlled transfer, M37 Sections 5–6

The ratio condition gives `c_(n+2r)/c_n<=K^(2r)n!/(n+2r)!`, so every alternating projection tail is absolutely bounded by `C_0[exp(K^2/(4(n+5/2)))-1]`. This establishes the asymptotic spectral coefficient without assuming its sign. The positive angular majorant and `C'<=KC` bound the entire positive sum by a ratio `1+O(1/T)`. Fixed coefficient errors are polynomial and the remaining relative errors are uniformly small; the lemma's growth hypothesis is exactly what makes those finite terms negligible.

For the radiation application, the differentiated Legendre coefficient at `l=n+2+2r` has the stated factorial expression. Its sign cancels the extra two-step phase, giving positive weights. Comparing the same `r` summand at `n+1` and `n` cancels a factor `2(n+3+r)` and yields exactly the displayed ratio bounded by `b^3/[4(n+1)^3]`. Complex errors remain positive weighted averages with magnitude `O(1/n)`. Multiplication by the carrier gives the stated positive convolution coefficients, their factorial ratio condition, and `d_n/c_n ->1`; the fixed finite part loses weight against the next positive polynomial-in-`n` term. All required hypotheses of the phase-controlled lemma are thus supplied.

For the radiation logarithmic limit, the leading coefficient is `4^(-l)r_l/(l!)^3`, with `r_l` bounded between positive polynomial factors as asserted. A single term at `floor(x^(1/3))` gives the lower exponential bound; the positive factorial series gives the upper bound after arbitrarily small geometric enlargement. The all-index angular factor changes `x` by `exp(O(T^-2))`, which does not affect the normalized limit. Uniformly small complex relative errors in the tail cannot cancel the positive comparison, and fixed low modes are polynomial. This also proves eventual nonvanishing of the denominator in the mixed-transfer ratio.

### Finite-cutoff reflected-ray test, M37 Section 7

The exact real transfer difference is `[j_l(b)-nu_l j_l(a)]j_l(a)/|h_l(a)|^2`, positive for sufficiently large `l` because the regular coefficients are positive and `nu_l j_l(a)/j_l(b)=xi^(2l+1)(1+O(1/l))<1`. Two adjacent permissible cutoffs therefore differ at a nonzero mode. The carrier's coefficient at that large mode is nonzero by its exact hypergeometric projection. Their difference is a nonzero polynomial, incompatible with both transforms having the same exponentially decaying relative asymptotic. This disproves only the universal inference from the common high-degree tail; it does not change the actual convention used elsewhere.

### Special-carrier product identity

Differentiating the convergent plane Legendre expansion gives the stated derivative-Legendre coefficient `(2l+1)(-i)^(l-1)j_l(z)/z`. Substituting the definition of `M_l` verifies the multiplier identity exactly, including `xi^2`. It is used only at large indices with nonzero denominators; the low resonant modes remain finite polynomials. The first regular and irregular corrections add to `R^2/(2l^2)+O(l^-3)` and their order-`R^4/l^2` terms cancel. Hence `M_l=1+(b^2-a^2)/(2l^2)+O(l^-3)`, with no inverse-first-degree term. The independently verified Poisson summation gives its relative contribution `1/(a^2T^2)+O(T^-3)`, recovering the same positive second correction.

## Limitations and integration into the root report

There is no first false or unsupported implication within the assigned analytic scope. The main actual substitution still depends on the supplied physical carrying identities and their certificate, whose independent verification belongs to the root's other audit work. No finding here converts the explicit failure of an amplitude representation into actual `N` nonrange or into any nonlinear or original fixed-plane claim. The remaining research arrow stated by the manuscript is the joint endpoint asymptotic and completed two-radius, reflected contrast for the actual generators; this helper does not attempt to close it.

Reproducibility: re-read the bound sections against the input bound by the hash above; all checks in this helper report are analytic and algebraic. The submitted exact scripts and finite Arb replay are separate evidence being handled by the root. No runtime, package, branch, control state, frozen proof, Goal, or external device was modified.

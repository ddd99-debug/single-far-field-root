# Independent angular-kernel and endpoint audit

Run: `20260908T220432Z_588a8c1209c3`  
Role: `/root/kernel_audit`, GPT-6 Astra / ultra  
RH_MODE: `AUDIT_RH`  
Visibility: supplied proof packet and current isolated verification workspace only.

## Scope and hypotheses

This audit reads main Sections 6–7 in their displayed order, then the supplied `FIRST_ENDPOINT_COEFFICIENTS.md`, and reconstructs the exact angular normalization from the coefficient definitions. It assumes the local-symbol conclusions of Sections 2–5 only at their explicitly stated interface: for each fixed cutoff, finite signed measures with mass one at 1, bounded analytic density near 1, and coefficient errors bounded by a constant times the cutoff to the index. The root audit checks that interface independently. The actual-field extension also explicitly depends on the supplied complete first-radiation A7/E7 theorem; the angular argument does not establish that antecedent by itself.

The fixed radii satisfy 0<a<b, hence all ideal scales and gamma constants are positive. Their special status as the first two j1 zeros is not required for the angular-kernel estimates once those positive constants and the exact first-radiation data are fixed. It remains relevant to the construction of the actual full field. Finite real mode changes are polynomials and are tracked as such.

## Sequential checks: Section 6

1. **Equation (6.1), angular probability measure.** The integral of `(1-u^2)^(3/2)` on [-1,1] is `3*pi/8`, so the displayed measure has mass one. Its even moments are `(1/2)_r/(3)_r`. The generating-function computation supplied in the first-radiation antecedent gives `C_n^(5/2)(t)=(5)_n/n! * integral[t+u*sqrt(t^2-1)]^n dmu`. Since `P_(n+2)''=3*C_n^(5/2)`, the displayed angular identity has the correct factor 3. The integral is independent of the square-root sign.

2. **Equation (6.1), three exponentials and beta averages.** Expanding the root-of-unity average eliminates every exponential-series power except multiples of three. The surviving coefficient is `3^(3n)/(3n)! = 1/[n!(1/3)_n(2/3)_n]`. Thus B is single-valued entire, including at zero. The beta parameter pairs are positive. Their moments multiply respectively by `(1/3)_n/(1/2)_n`, `(2/3)_n/(3/2)_n`, and `(1)_n/(3/2)_n`. Consequently the coefficient of z^n in the beta average of B is

   `1 / [(1/2)_n (3/2)_n^2]`.

   Applying the polynomial in the Euler operator multiplies this coefficient by `P_7(n)`. That polynomial vanishes at n=0 and n=1 and is positive at every integer n>=2.

3. **Equation (6.2), exact complete kernel.** Put n=l-2. The ideal coefficient has denominator `D_(n-1) D_n D_(n+1)`. Using

   `D_n=2^n(1/2)_n`, `D_(n-1)=D_n/(2n-1)`, and `D_(n+1)=(2n+1)D_n`,

   the required all-index equality reduces to

   `P_7(n) = d_n (2n-1) (5)_n (3/2)_n / [n! (1/2)_n]`.

   Since `(3/2)_n/(1/2)_n=2n+1` and `(5)_n/n!=(n+1)(n+2)(n+3)(n+4)/24`, the right-hand side is exactly the displayed polynomial of degree seven. The factors `p_(n+2)=-(-i)^n`, `x^(n+2)=x^2*x^n`, and the triple-double-factorial factor `8^n` give precisely the prefactor `-3*gamma_R*x^2` and argument `-i*chi_R^3*x*[t+u*sqrt(t^2-1)]/8`. In particular the kernel is not replaced by `K_(R,1)(xt)`.

4. **Equation (6.3), global H bound.** On each branch write q=z^(1/3). The Euler operator acts as `(q/3)d/dq`; its k-th power applied to `exp(3*omega*q)` gives a polynomial of degree at most k in q times that exponential. The degree-seven polynomial therefore costs at most `C(1+|z|)^(7/3)`. Scaling z by the beta product in [0,1] cannot increase the nonnegative root indicator h(z). The compact probability averages preserve the resulting uniform bound. The branchwise calculation extends across zero through the entire series.

5. **Equation (6.4), root-indicator perturbation.** If w^3=z+eta and v1,v2,v3 are the roots of z, then `product_j |w-vj|=|eta|`; one factor is at most `|eta|^(1/3)`. Hence `Re w<=max_j Re vj+|eta|^(1/3)`, including repeated roots. Taking the maximum and multiplying by three gives exactly (6.4).

6. **Equation (6.5), reflected sector.** For r>2, the chosen square root satisfies `sqrt(t^2-1)=t+O(1/r)` uniformly on the full circle, and therefore the angular argument is `-i*chi_R^3*x*(1+u)*t/8+O(x/r)`. For `arg t=-pi/2+phi`, the largest real part of a cube root of `-it` is `r^(1/3)*cos((pi-|phi|)/3)`. Since 0<=1+u<=2, the maximum leading indicator occurs at u=1. Equation (6.4) makes the perturbation cost at most `C*r^(-1/3)`, uniformly in x in [0,1], u in [-1,1], and the stated closed sector. This yields the exact scale `3*(chi_R^3*x/4)^(1/3)` and the displayed cosine. The polynomial bound is uniform; the extra factor x^2 can be bounded by one.

7. **Equation (6.6), interchange with the signed measure.** Triple-factorial decay times the at-most-geometric compact-set angular polynomial bound supplies absolute locally uniform convergence. The measure has finite total variation at each fixed cutoff, and x is at most one. Integration and series summation therefore commute. Disagreements at finitely many indices, including l=2,3, produce precisely a polynomial. No positivity of the signed measure is assumed.

8. **Equation (6.7), complete geometric coefficient error.** The full Gegenbauer integral gives `|P_(n+2)''(t)| <= 3(5)_n/n! * (2r+1)^n` for r>2. Consequently an explicit positive majorant of the entire error is

   `3*gamma_R*C_delta*delta^2 * H(chi_R^3*delta*(2r+1)/8)`.

   All coefficients of H from n=2 onward are nonnegative, so the positive-axis version of (6.3) applies directly. It yields `3*(chi_R^3*delta/4)^(1/3)*r^(1/3)+o(r^(1/3))` in the exponent, with the displayed polynomial prefactor. This calculation includes all lower Legendre terms and permits arbitrary signs of the coefficient remainder. The resulting function is E3 and therefore E2. Its type can be made arbitrarily small by choosing the cutoff; the error function itself varies with that cutoff. No assertion about a fixed error having zero type or lower order is needed or used.

9. **Equations (6.8)–(6.9), domination and uniformity.** Choose a single fixed delta<1/8. Then `delta^(1/3)<1/2<=cos((pi-|phi|)/3)`. Thus the geometric-error growth constant is strictly smaller than the main bound throughout the closed reflected sector. The finite signed-measure integral is controlled by its total variation and the maximum x=1 indicator. Polynomial prefactors and the finite-mode polynomial are absorbed in any prescribed positive eta times r^(1/3). This proves the quantified uniform upper bound and the two ray limsup constants. It is an upper bound and supplies no lower bound or noncancellation assertion.

10. **Full-field corollary.** Given the specifically proved E7 antecedent, its logarithmic upper bound is `O(r^(1/7))=o(r^(1/3))`, uniformly in angle. Since the main upper-bound coefficient has a positive sector-wide minimum, adding the actual E7 remainder preserves the same upper indicator and its eta formulation. This is a valid implication. The root's independent audit must certify the A7/E7 antecedent and its actual-field identification.

## Sequential checks: Section 7

11. **Hypothesis boundary.** Eventual nonvanishing, the polynomial-times-positive-exponential lower bound, and the uniform scaling-ratio upper bound are explicitly hypotheses. They are not derived from Section 6 or from coefficient asymptotics. A single cutoff is required both for the ratio hypothesis and for `3*(chi_R^3*delta/4)^(1/3)<c0`. This same-cutoff condition is sufficient.

12. **Endpoint atom and density.** The unit atom gives exactly 1 after division by `K_(R,1)`. Take a fixed neighborhood of 1 containing no other atoms and on which the continuous density is bounded. Integrating `C*exp(-c*r^(1/3)*(1-x))` against this bounded density costs at most a constant times `r^(-1/3)`. The remaining signed measure is a positive distance from 1 and has finite total variation, so it gives an exponentially small ratio.

13. **Remainder and polynomial.** The error bound from (6.7), divided by the hypothesized lower bound, is bounded by a polynomial times `exp(-(c0-3*(chi_R^3*delta/4)^(1/3)+o(1))*r^(1/3))`. Its exponent has a fixed positive gap at the very same cutoff. The finite polynomial is likewise exponentially negligible. This gives (7.2) uniformly without applying an unassumed ratio bound on a smaller interval.

14. **Actual-field ratio.** The E7 upper bound divided by the same ideal lower bound has exponent `O(r^(1/7))-c0*r^(1/3)`, plus a logarithmic polynomial term. It is exponentially negligible at the r^(1/3) scale. Thus the conditional ratio extension follows from the actual E7 antecedent. No derivative estimate is claimed, and none follows automatically from this pointwise ratio estimate alone.

## Sequential checks: FIRST_ENDPOINT_COEFFICIENTS

15. **Endpoint-density extraction.** Integrating the local Laplace integral by parts yields `z_l=c+rho(0)/l+O(l^-2)`, because rho and rho' are bounded on every fixed finite interval and the endpoint-L terms are exponentially small. The Mellin density is `rho(-log x)/x`, whose value at x=1 is rho(0). Terms with a fixed scale r<1 are exponentially small and cannot contribute a 1/l term. Convolution vanishes at y=0, so multiplication of two limit-one symbols adds their density values, inversion negates the density, and a fixed index shift preserves it.

16. **Bessel and standing rows.** The local Bessel densities give `U: R^2/4` and `J: -R^2/4`. Therefore `V: (b^2-a^2)/4`, `E*: (b^2-a^2)/4`, `B*: -b^2/4`, `v*: -(a^2+b^2)/4`, and `s*: (a^2-2b^2)/4`. The term b^2*r_l has order l^-2 and contributes no first density; the xi^(2l+1) term is exponentially small. The adjacent-difference normalization divides by `1-xi^2`, preserving the V density because the two shifted V densities are identical.

17. **First-radiation row.** In the exact six-term formula the second term is O(l^-2), the third O(l^-6), the fourth O(l^-8), and the last two are polynomially bounded times xi^(2l). Only `v*_(l-2)*s*_(l-2)/E*_l` contributes a first density. Adding its three values gives `(a^2-4b^2)/4`. The exact ideal g contains d_(l-2), so that rational factor must not be expanded again.

18. **Boundary radiation rows.** The shifted ideal ratio is O(l^-6), so h_a has the same first density as i*. The additional term in h_b is O(l^-7); multiplication by V adds `(b^2-a^2)/4`. Therefore the respective first densities are exactly `(a^2-4b^2)/4`, `(a^2-4b^2)/4`, and `-3*b^2/4`.

19. **Outer product.** Direct division by the exact stated ideal factors gives `f_b^0/f_b^id=V_l[s_l*+A_(l+2)s_(l+2)*]` and `J_b^0/J_b^id=U_l(b)^(-2)`. Their density values are respectively `-b^2/4` and `-b^2/2`, summing to `-3*b^2/4`. This is an equality of local endpoint densities of exact normalized sequences. It does not imply equality of full symbols or cancellation of an angular completed load.

## Findings and reproducibility

No critical error or mathematical gap was found in the assigned arguments. Their conclusions are subject to the two explicitly identified carrying interfaces: the actual local-symbol representation and the complete actual A7/E7 theorem. The root audit is responsible for adjudicating those separately. This report makes no global verdict on the supplied packet.

The exact normalization can be reproduced symbolically using the all-index factorial/Pochhammer equalities in items 1–3. Items 4–14 are direct entire-function and finite-measure estimates. Items 15–19 follow from integration by parts and the exact six-term identity. No finite numerical check, earlier verdict, reflected lower-growth assumption, or approximation to the actual completed defect is used as proof evidence here. No executable artifact was produced by this sub-audit.

# Material author checks and their limits

These checks are complete analytic checks of the displayed construction,
not a new independent verifier verdict. No numerical tests are needed
for the estimates proved here.

1. **Could the lower bound be merely a finite-scan extrapolation?** No.
   The interval [n^(-1/2),2n^(-1/2)] lies in (0,1/2] for every n>=16.
   On that entire interval the three exponent costs are at most
   2sqrt(n), sqrt(n), and 2. Its length supplies the exact all-degree
   lower bound. A positive term then bounds the whole E(x) from below.

2. **Could the perturbation fail some higher inverse-power order?** No.
   For each fixed N, the smooth kernel is bounded by C_N s^N on (0,1),
   and the complete integral gives C_N N!/n^(N+1). This proves the
   quantifier for every fixed order, without any scan or unproved
   uniformity of C_N. At the same time the explicit lower bound rules
   out every fixed e^(-Tn) upper bound.

3. **Could a_n vanish or acquire an inadmissible sign?** No.
   mu_n<e^(-4)<1 for every n>=1, so 1+(-1)^n mu_n has a fixed positive
   lower bound. No exceptional low degree is discarded; A_0=1 and
   W_0=0 are explicit. W_n<0 for every positive degree.

4. **Could a large negative-axis Phi term cancel the added positive
   perturbation?** The whole double-circle representation proves the
   uniform bound exp(3x^(1/3)/2). The positive perturbation is at least
   exp(3x^(1/3)-3x^(1/6)) times an explicit reciprocal polynomial.
   Their ratio tends to infinity. Absolute whole-series integration
   justifies the upper bound, and positivity justifies the lower one.

5. **Could the reflected exponential term undo the comparison?** Both
   terms are retained in M and R_test. A(r)>0, so the second term of
   R_test cannot cancel its eventually positive first term. The second
   M term contributes the explicit e^(-2br+3sqrt(s)) bound in (24),
   which tends to zero. M itself is nonzero, with coefficient 2d tau
   at w^2. This is not a comparison against an identically zero model.

6. **Could selecting good radii evade the adverse sequence?** There is
   no adverse subsequence selection: the displayed inequalities hold
   at every sufficiently large positive r. Consequently they hold on
   any unbounded good-radius subset as well. No zero at a chosen point
   is assumed or exploited.

7. **Does a smooth flat kernel already refute the analytic-germ theorem?**
   No. The unsigned mu_n has the exact smooth kernel representation,
   but its kernel is not analytic at zero. The signed perturbation
   rho_n corresponds to the negative multiplicative interval. Its
   lack of any positive-interval L1 representation is proved through
   an ordinary generating function, not asserted from its signs.

8. **Does radius of convergence 1 alone prove a singularity at +1?**
   No such inference is taken without proof. Positivity of mu_n and
   convergence of every boundary derivative are used: a hypothetical
   analytic continuation at 1, followed by Tonelli's theorem for its
   nonnegative Taylor coefficients, would force convergence at 1+delta.
   The root limit contradicts that. This gives the precise obstruction
   at -1 for the alternating sequence. A complex integrable kernel on
   a positive interval and a cutoff-exponential error instead produce
   a function holomorphic near -1, even with a polynomial in degree.

9. **Does formal all-orders agreement imply germ membership?** No.
   Section 7 first defines the complete analytic class, then derives
   its unique formal expansion. Membership would force K=0 (or K=-d
   for the ratio) on a neighborhood. It would then give an exponential
   bound contradicted by the explicit moment lower bound. This proves
   nonmembership; it does not substitute a formal expansion for one.

10. **Does the surrogate obey actual source equations?** No such claim
    is made. Neither the actual forcing-fixed recurrence nor its
    complete radial/Legendre transfer is imposed. The example refutes
    the sufficient inference from all-orders scalar data and these
    growth/sign bounds. A further actual structural theorem can exclude
    it, as the proved Mellin representation obstructions illustrate.

The final mathematical text had no correction after its complete readback
6704fe. The early exploration is preserved separately. These are author
observations, subject to independent mathematical audit.

# Independent adverse checks for M102-G1

Status: AUTHOR supplement. These checks are arguments, not a fresh verifier result.

1. **Wrong historical instance.** The exploration first suggested exp(-sqrt(n)), but the final original proof uses the exact bump moment mu_n. The original and native staged copies are compared file by file. None of the estimates substitutes the suggested sequence for the final one.

2. **Dropping a prefactor.** The original inequality n^(-1/2)exp(-3sqrt(n)-2) does NOT itself imply exp(-3sqrt(n)). Section3 independently integrates the original defining function on a shorter interval and proves the literal bound for n>=256. The original weaker proof remains supplied unchanged.

3. **Radius alone is insufficient.** Radius one does not identify a singularity at the desired boundary point. Positivity of all differentiated coefficients and the positive Taylor/Tonelli argument identify +1 for B and hence -1 for B(-z).

4. **Boundary smoothness is not analyticity.** Every differentiated series converges at the boundary; in particular the alternating ordinary generating function need not blow up at -1. The claim is failure of holomorphic extension to a neighborhood. Neither a pole nor an isolated singularity classification is used.

5. **Which generating function?** The obstruction belongs to sum rho_n z^n. The factorial-weighted A and E are entire and have no finite singularity. The ordinary generating function describes the normalized scalar correction to their coefficients.

6. **Complex positive-interval kernels.** Positivity is used for the original unsigned mu_n to locate its singularity, but is not imposed on a putative representing K. Any complex L1 kernel on a positive interval produces a function holomorphic near -1. Its singularities from 1-z exp(-s)=0 lie on the positive real axis. Thus a signed or complex K does not evade the contradiction.

7. **One cutoff versus every cutoff.** The alternating obstruction already holds for any one positive cutoff with an exponentially small remainder. The unsigned analytic-germ obstruction needs a sufficiently small cutoff in the zero neighborhood of the analytic germ; the stated every-small-fixed-cutoff hypothesis supplies it. No n-dependent cutoff or uniformity as T varies is assumed.

8. **Smooth flat kernel is a real counterexample to a weaker claim.** The original unsigned k itself provides a same-kernel representation for every cutoff with exponential tails. It is smooth and flat but not analytic. It is therefore false to infer a zero kernel from its inverse-power coefficients without the analyticity assumption.

9. **Finite heads.** A finite scalar change contributes a polynomial to the ordinary generating function and cannot remove the singularity at -1. It also does not affect any eventual coefficient estimate or the analytic-germ argument. No finite head was silently set to zero.

10. **Factorial weighting, sign and ratio.** The full original coefficient identities a_n=tau^n(1+rho_n)/(n!)^3 and w_n=-d tau^n/[n(n!)^3] make w_n/a_n+d/n exactly d rho_n/[n(1+rho_n)]. The denominator stays away from zero by mu_n<exp(-4), so the superalgebraic but nonexponential lower survives division by n.

11. **Scope of this evidence repair.** The full original all_orders statement/proof/adverse material is supplied, with all auxiliary definitions, and its broader negative-ray comparisons remain available in full. This supplement proves the precise two properties and exclusions used by native Section7. It does not re-audit B17 or claim an actual physical construction. The failed M102 remains wrong / zero critical errors / one gap until any separate future fresh process reports its own result.

12. **Computational limits.** The optional exact arithmetic checks verify elementary constants and finite positive-sum identities. No finite computation establishes the infinite singularity or Laplace lower; those are proved analytically. There is no numerical quadrature standing in for the defining integral.

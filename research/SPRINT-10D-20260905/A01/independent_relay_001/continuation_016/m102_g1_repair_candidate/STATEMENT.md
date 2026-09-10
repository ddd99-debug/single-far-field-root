# M102-G1: original flat moments and the missing instance-specific evidence

AUTHOR SUPPLEMENT, not a verifier verdict. The original M102 terminal verdict remains **wrong**, with zero critical errors and one gap. This packet supplies the missing exact original example and independent proofs; it neither edits that failed submission nor retracts or narrows its Section7 claims.

The original staged all_orders example is exactly

    k(s)=exp(-1/s-1/(1-s)) for 0<s<1, and k(s)=0 otherwise,
    mu_n=integral_0^1 exp(-ns)k(s) ds,  n>=1,
    rho_n=(-1)^n mu_n.

Its original full statement/proof/adverse material is copied byte for byte, with both the original private path and the exact native staged path recorded. In particular the original proof is 18018 bytes, SHA256 66bdaae7a875257a69ee860929271c6bb0d9ac0e28ef807f7a9b8abe6cc45309. It is the actual moment example referenced by native/PROOF_BOREL.md Section7, not the earlier suggested exp(-sqrt(n)) sequence.

The independently proved assertions are:

1. k is positive on (0,1), C-infinity and flat at both endpoints, and is not analytic at zero. For every N, mu_n=O_N(n^(-N)). The ORIGINAL precise lower bound is

       mu_n >= n^(-1/2) exp(-3 sqrt(n)-2), n>=16.

   The same original moments also satisfy the stronger literal asymptotic lower

       mu_n >= exp(-3 sqrt(n)), n>=256.

   The latter is newly derived here, without dropping the prefactor of the original inequality. Thus lim mu_n^(1/n)=1, and mu_n is not O(exp(-Tn)) for any fixed T>0.

2. The ordinary generating function B(z)=sum_(n>=1)mu_n z^n has radius one and no holomorphic continuation to any neighborhood of z=1. Consequently R(z)=sum_(n>=1)rho_n z^n=B(-z) has no holomorphic continuation to any neighborhood of z=-1. “Singularity” here means nonextendability; neither divergence of the boundary value nor an isolated pole is asserted. Indeed all differentiated boundary series converge.

3. rho_n has no representation P(n)+integral_0^T exp(-ns)K(s)ds+O(exp(-Tn)) for even one fixed T>0 and any complex integrable K on (0,T), even after finite degree changes. In particular it cannot belong to native K1's stronger class with one entire K and every fixed cutoff.

4. mu_n has no such analytic-germ representation using a kernel holomorphic near zero and exponentially small remainders for all sufficiently small fixed positive cutoffs. Its superalgebraic decay would force a zero analytic germ, which would contradict assertion1. Its genuine one-kernel smooth flat representation at every cutoff does not contradict this exclusion.

These give exactly the two instance-specific properties and the K1 exclusions asserted in native Section7. The complete original all_orders proof remains supplied, including its full auxiliary entire-function definitions; it is not replaced by this supplement. No actual signed-source lower, QTAIL result, original obstacle theorem or new acceptance is asserted by the present repair.

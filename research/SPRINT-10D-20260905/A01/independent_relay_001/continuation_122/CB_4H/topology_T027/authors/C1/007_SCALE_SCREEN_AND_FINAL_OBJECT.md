# Scale screen and final active object, C122-C1-GEOM-003

The small scale chosen in 006 must not be promoted into a new scattering test. This append-only correction records its rejection and fixes the carrying geometry for C2.

## Exact rejection of the small version as a research mechanism

In 006 every material lies in B_(17/(16k)); the shear displacement is <epsilon/4 and 1+epsilon+epsilon/4=17/16. Under equal far fields, the already-read G002 theorem gives a nonzero Dirichlet k^2-eigenfunction on a bounded discrepancy pocket Q contained in that ball. Extend it by zero into the slab |x1|<17/(16k). The one-dimensional Dirichlet Poincare inequality on each x1-line gives

    integral_Q |grad u|^2 >= (8 pi k/17)^2 integral_Q |u|^2
                              > k^2 integral_Q |u|^2,

using pi>3. This contradicts the G002 weak eigen-equation. Therefore this version is already excluded by a small-container argument. The current role does not count that old mechanism as new progress. The inequality is the elementary interval inequality, obtainable by the sine basis or the ground-state integration identity, and uses no numerical computation.

## Final selected object

Retain the complete dimensionless formulas, monotone cutoffs, epsilon=1/20, c=21/20, and hidden-cell accounting of 006. Replace ONLY its physical coordinate map x=y/k with

    ell=10 pi/k,   x=ell y,   Sigma=boundary B_(3 ell).

The original incident field is STILL p(x)=exp(ik d.x), coefficient exactly one. In y coordinates it is exp(i 10 pi y3), not exp(i y3). The physical geometry and its actual response have changed, so no old U, R, density or spectral projection is reused. The local theorem 005 applies afresh because it holds for every fixed k and every nonzero scale. All angles, topology, cell counts and the exact irrational hidden angle are invariant under this positive scaling.

This removes the specific small-container rejection just proved; it does not assert resonance, a near root, feasible matching, or avoidance of every prior exclusion. Nothing is computed at a putative scattering root.

The frozen active core arrow is now

    FIRST_OPEN_ARROW = C122-C1-EXTERIOR-TO-HIDDEN-003
    For the actual GEOM-003 pair, R=0 ==> (U_+-U_-)|H=0.

It is unproved. The exact hidden-angle theorem already gives (U_+-U_-)|H nonzero on every nonempty open subset. Proving the arrow would therefore be a subclass unequal-response theorem; it would not prove uniqueness for arbitrary CB. This single final object supersedes GEOM-001/002 for the forthcoming C2 continuation only. All earlier attempts remain preserved.

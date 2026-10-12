# max2 A30 — natural round report

Time: 2026-10-12 19:42:55 UTC
Project: cb-uniqueness-20261010t153933z
Route worth continuing: **uncertain**
Status: controlled author round30 completed; target estimate remains open.

The required principal body is
stages/20261012T174825Z/results/max2/round30/FULL_ANISOTROPIC_SOURCE_COMPARISON.md
(1047 lines, 48106 bytes), SHA256
7e124a4786b74d09665caa16868564ac884c817dffa66aadc6afe37cc70900ab.

All new A30 mathematics is AUTHOR/UNVERIFIED. The whole expanded body
is GM **8ae07494d49750cb**; native gm_get returned its evidence exactly
equal to the saved manuscript string. Earlier checkpoint
487d5ac4840c2041 is historical. The remaining obstacle is
**917091c9c07aec93**. No new fact was submitted by this worker.

## Work completed

1. Recovered the complete original-source selection and kept the same
   c_p=G^(-1)g under Delta_p=0. Reconstructed the finite joint space as
   restrictions into the full Dirichlet eigenspace on
   O_j=G_j minus closure(E), retaining all hidden common fluid and
   resonant modes. A29 was not promoted to a verified premise.
   Its old manuscript is unchanged, with the required hash
   2e71c3e61e9c74a0962948f9dd123319606b976297be397441c7458cd212b13d.

2. Wrote the COMPLETE anisotropic load matrix, with
   M=2sym DV+(a-div V)I, W=k^2(div V-a)-Delta a/2, both original wall
   terms and the whole cap. Reconstructed the collar proof on the
   exact lower-jet subspace containing the actual coefficients.
   The genuine negative-part estimate is
   L_j+C>=E_s/2-N_j, where N_j includes the negative matrix strain,
   scalar potential and full own-wall pressure. It does NOT prove
   the needed upper estimate N_j<=E_s/2+E_D/k.

3. Checked complete filled-domain derivative Green, including every
   interface via the compact difference of the two own currents.
   It gives A_1=A_2, not A_j=0. This agrees with main's Section8 and
   is explicitly recorded as overlap, not a new vanishing claim.
   No differentiation or angular shift is asserted to preserve the
   joint zero-wall space.

4. Constructed a non-scalar compact geometric test near an exposed
   second-wall annulus, using the SAME physical field and D_Z p=0.
   Its complete forcing is
   f=[Delta+k^2,Z.grad-ik Z.d]U, with every strain, Laplacian,
   tangential, normal-DZ and gauge term retained. Projection onto the
   ENTIRE filled-domain Dirichlet eigenspace gives
   Pi_fill f=-B c_p and T^T B=P_test>0 on the joint field space.
   In particular the resonant source map has full column rank and
   ||Pi_fill f||>=P_test/||U_1||_L2(O1)>0.
   A zero-Dirichlet correction cannot remove it; the least L2 source
   repair has exactly norm ||Pi_fill f||. The mass includes hidden
   fluid. The opposite common-fluid pairing is computed, not omitted:
   the real forcing costs are -P_test on O1 and +P_test on E.

5. Evaluated the FULL mixed source pairing against
   v_Y=(d.grad-ik)U+D_Z U. Its self term alone is smaller and gives the
   wrong cost. For the radial geometric test, an angular patch makes
   the complete mixed forcing have nonzero order s^(2q) for EVERY
   fixed d, while pressure is order s^(2q+3). The exact ratio to the
   original complete cap and the limit of s^3|I_full|/P_test are in
   (13.3)--(13.4). This keeps the same source-selected c_p.

6. Changed the analytic realization: chose a compact vector perpendicular
   to d, with wall value h_0[nu_2-(d.nu_2)d]. It remains source matched
   and has nonnegative pressure h_0[1-(d.nu_2)^2]|q_2|^2, without dividing
   by the vanishing factor. This actually reduces the full mixed cost
   to pressure order:
       I_perp=kP_perp+O(sP_perp),   I_perp/(kP_perp)->1.
   The entire leading angular current is canceled by a complete-circle
   identity; it is not assumed zero.

7. Carried the second test through the first signed correction:
       I_perp-kP_perp
         =4 tau j_0 K_chi(q) G_d s^(2q+4)+O(s^(2q+5)).
   Here j_0=Im(conjugate(Q)Q') is the constant current of the ACTUAL
   leading normal coefficient Q, K_chi(q)>0 is the displayed radial
   cutoff moment, and G_d is evaluated explicitly for cosine frequency
   r=1,2,3 and is zero for r>=4. The exact leading row of accepted
   652aba28e912217b supplies the real angular ODE, after the physical
   analytic entrance of accepted 24e75b775030b033. Both first higher
   nonresonant radial coefficients are retained and proved real
   multiples of Q; all later actual kernels remain in the remainder.
   The sign at this order is tau j_0 G_d, not an adjustable new state.

## What this pays, and what it does not

The new result evaluates unavoidable resonant and mixed costs for two
specific anisotropic adjoints. The first has cap-scale source cost.
The second improves it to unit leading pressure cost and an explicit
signed next term. If that next term is negative, it gives a small
strict gain for this LOCAL pressure pairing; it is not absorption of
the full forward loss.

The full negative load N_j and the complete original-wall current in
(10.6) still have no independent bound strong enough for
L_j>=-C-E_D/k. The source equations, all cap contributions, filled
resonances and opposite interface terms have been retained.
No A1/A2, strict Delta_p>0, exact-collar pair exclusion or general
N/X/CB/SC uniqueness is claimed.

## Accepted inputs and read depth

The newly accepted source/current fact **edce6d1507222d53** was retrieved
by native fact_get and used at its full statement scope. It is B29's
accepted result, not an A30 submission. Accepted inputs also include
8648267cb5989c98, 24e75b775030b033 and 652aba28e912217b as identified in
the principal body. The detailed honest reading/dependency record is
results/max2/round30/READING_AND_SCOPE.md in the same stage.

B28 Sections4--7 and MAIN01 Sections7--8 were actually read as advice.
No new external paper was searched or cited. Old incoming-channel and
finite-trace-space failures were not repeated.

## Route assessment and recommended next step

**Uncertain.** The calculations yield new source-sensitive estimates
but leave the global comparison open. The useful next task is a joint
adjoint or complete-wall estimate which retains the nonzero Pi_fill f
and the full mixed source pairing while bounding N_j-E_s/2 by E_D/k.
Another local cutoff or a pseudoinverse omitting the resonant block
would repeat an explicitly evaluated loss. The sign in (16.2) is
available for a downstream argument only together with a proved
transfer of the unchanged full-wall load; no such transfer is supplied.

This is the requested natural release of controlled author round30,
not an early freeze of Stage07 or a claim that the source route is
impossible. Main retains the next decision within the original
21:48:25.925401 UTC deadline. No automatic round31 is started.

Counters: fact_submit 0; helpers 0; mathematical compute 0; external
publication 0. No model/account/protected-file changes or original-pair
counterexample/root/radius/donor search. Ops owns publication.


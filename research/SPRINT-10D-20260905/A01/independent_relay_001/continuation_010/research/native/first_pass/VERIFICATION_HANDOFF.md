# Independent verification handoff

This is a frozen author-side packet, not a verifier result. There is no
full proof of the original alternatives and no original verified blueprint.

The current input explicitly says: “The controller performs separate fresh
verification on complete scoped mathematical packets; do not duplicate
controller verifier requests.” Accordingly no scoped call was sent to
`verify_proof_service`. The service must not be called on the assembled
`blueprint.md` as if its final original-target section had a proof.

The complete scoped packets available to the controller are:

1. `analytic_gauge.md`: exact canonical all-jet analytic annular
   realization. Check D1--D8 against the actual sources, the off-constraint
   fixed-sphere gauge, the analytic Sobolev frame, all five Hadamard
   entries, the n=1 onward uniqueness induction, and the common bounded
   annulus. Check that no exact-two multiplicity or global incidence is
   asserted.
2. `global_cauchy_attack.md`: whole-space coefficient criterion with all
   angular multiplicities; constructive outgoing patch and radiation;
   the specific field's cross-product obstruction; the entire nearby
   kernel's monopole/dipole inequality; the resulting actual local
   plane-far-field separation; exact return to fixed k,d. The unresolved
   estimate (16) is explicitly outside the proved scope.
3. `original_target_attack.md`: the independent original-target
   topological reduction and its precisely scoped countertests. Audit
   the discrepancy-region construction without nesting or smooth-cell
   assumptions, phase lifting, the cutoff/energy limit, and the absence
   of a sound-soft surface in the explicit radiation diagnostic.

The actual Arb JSON is a finite computation certificate for the supplied
seed, not an author-side proof-verifier JSON. The Fraction outputs include
a preserved rejected initial expectation and the corrected successful
run. Author mathematical agreement does not replace independent audit.
Source and candidate hashes are in `PRE_REVEAL_FREEZE.json` and
`CHECKSUMS.sha256`; runtime-managed logs are snapshotted rather than falsely
represented as immutable while the native worker is running.

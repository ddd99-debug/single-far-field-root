# Reproducing the frozen author evidence

The supplied scripts use Windows path conventions and extended-length paths.
The observed producer runtime is Python3.12.14 and NumPy2.3.5, with two BLAS
threads per numerical process. At most two long surface processes were run
concurrently; each processed three families serially. These observations
are recorded in RUNTIME_OBSERVATION_051.json and the actual run headers.
They are not proofs of compiler, library or hardware conformance.

The proof assumes the specified finite operation graphs execute with the
stated binary64 arithmetic, classical real dot-product and exact integer/
Fraction semantics. No extra accuracy is inferred from the package name,
the observed version, a fitting residual, or an agreement between programs.
All trigonometry used in certificate evaluations is the supplied explicit
polynomial graph. Candidate fitting is not rerun or required by the proof.

## Read-only exact reconstruction

The packet's payload directory preserves the generation workspace's relative
paths. From that directory, on Windows, the standard-library Python command

    python results/c158/scripts/recheck_band_037.py 11

and the same commands with12,13,14,15,16 reconstruct every saved physical
certificate and compare the complete resulting JSON object with the saved
one. This checks exact inputs, source geometry and coefficient budgets,
analytic constants, complete node-index sets, raw log consistency, point
coefficients, code/proof bindings and the exact final G,T,b,margin. It does
not recompute the floating surface or point evaluations and needs no NumPy
for the exact reconstruction itself. No frozen output is written.

The final ledger is independently reconstructible from the displayed
closed-interval formulas in COVERAGE_PROOF.md and the original1122 cells.
The actual producer coverage_union_029.py writes a new numbered ledger;
run it only in a writable research copy with a fresh output revision.

## Reproducing numerical production

All actual numerical commands, executable paths, output destinations,
parent/PID creation-time identities, log paths and terminal statuses are
recorded in OWNED_COMPUTATIONS_FINAL.json. The completed raw logs accompany
the packet. Input and code hashes bind the actual current source/evaluator/
audit graphs; PAYLOAD_BINDINGS.json and the final manifest identify the
supplied bytes.

For a new numerical run, inspect the producer and create a new authorized
workspace/output revision before execution. The actual stages were the six
analytic and operation audits, all six continuous observation grids, the
two serial surface lanes, exact per-band assembly, and exact closed-band
union coverage. Source fit construction is optional because the exact
dyadic candidate functions are supplied directly. Never execute an old
C157 output entry point or overwrite an immutable C158 result.

The full carrying proof bodies are supplied byte-for-byte. Their dated
pending-work statements are historical; the final canonical proof uses
the completed objects and actual margins. Hash equality identifies a proof
body; it does not replace reading its assumptions and mathematical argument.
Independent native review, publication and Goal status belong to the root.

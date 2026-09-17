# Replaying the round18 feedback work

## Acceptance scope

The exact Python programs certify the saved **finite rational array Schur complements**,
not the physical infinite Schur matrix. The one new physical scalar bound (filled-domain
`P_u b_-`) is conditional on the inherited, hashed PDE certificate. The full physical
matrix error, complete primal/dual high residuals, Newton convergence and `F=0` remain
uncertified. Read `RESULT.md` sections 3 and 7 before using a matrix output.

The parent round17 inverse `<22.318` is the full high inverse in its stated two-channel
`max(l2/8,l2)` norm. The finite inverse checks use ordinary finite `infinity` norms and
their own validated finite high inverses; those constants are not interchanged.

## Exact replay from saved arrays (Python standard library only)

From this version directory, set `B` to its absolute path:

```sh
B="$PWD"
python code/certify_finite_feedback.py --input run1/feedback192 --out replay/check192
python code/certify_finite_feedback.py --input run1/feedback256 --out replay/check256
python code/check_feedback_scope.py --root "$B" --cert-root "$B/replay" --out replay/scope
python code/verify_identities.py --out replay/identities
```

All products in these acceptance programs are integer/rational products. Decimal displays
are secondary; JSON stores exact numerators/denominators. Scope replay checks direct input
hashes and verifies that each Schur subblock is exactly the indexed decimal subblock of
`run1/mixed384/mixed_matrix.txt` and its right-hand side.

`X` contains primal columns. The file `Y` contains the transposes of the dual rows used in
`S_stat=L-BX-Y_rows(C-A X)`. In the mathematical full high norm, a dual row is measured by
`8*norm(first,l2)+norm(second,l2)`, not by the primal max norm.

## Regenerate replaceable floating candidates (GCC + libquadmath)

These are new round18 generators. No inherited solver/predictor/root main is executed.
They reuse the old stored phase nodes and finite field coefficients; they do not turn
those data into an exact physical endpoint.

```sh
g++ -O2 -std=gnu++17 code/assemble_mixed_feedback.cpp -lquadmath -o /tmp/round18_mixed
g++ -O2 -std=gnu++17 code/schur_candidates.cpp -lquadmath -o /tmp/round18_schur
g++ -O2 -std=gnu++17 code/invert_saved_high.cpp -lquadmath -o /tmp/round18_high_inverse
mkdir -p regenerated/mixed384 regenerated/feedback192 regenerated/feedback256
/tmp/round18_mixed "$PWD/inputs/generator_input.txt" "$PWD/inputs/head128_source_outgoing.txt" \
  384 1024 "$PWD/regenerated/mixed384/mixed"
for R in 192 256; do
  /tmp/round18_schur regenerated/mixed384/mixed_matrix.txt regenerated/mixed384/mixed_rhs.txt \
    128 "$R" "regenerated/feedback$R/schur"
  /tmp/round18_high_inverse "regenerated/feedback$R/schur_A.txt" \
    "regenerated/feedback$R/schur_A_inverse.txt"
  python code/certify_finite_feedback.py --input "regenerated/feedback$R" --out "regenerated/check$R"
done
```

The combined scope checker deliberately binds the original frozen `run1` arrays; do not
silently replace them with regenerated or different-platform data. A fresh candidate must
have its own hashes and scope checks. Regeneration stability is not a PDE error bound.

The source `dotu` particular is `phi3 P3`, equal to the original `b_inc` plus a known
outgoing mode3; the low source-column shear is proved in RESULT. The amplitude row uses
`-P_u f/P_u b_-`, equivalent to the original radial amplitude only when the **whole** inner
reality equation is enforced. All high amplitude feedback must therefore be retained.

## What is and is not replayed here

`REPLAY.json` records four final JSON/stdout pairs compared between run1/run2. The successful
floating generator and each Schur-support generation ran once, not twice. Two earlier
foreground attempts timed out before final matrices; their partial stdout/source are in
`development/`. An unused zero metadata placeholder for a root residual was corrected to
`outer_root_nodes_reused_NOT_RECOMPUTED`; the original metadata is preserved. No numerical
array was changed by that label correction.

The full archive includes the original round17 ZIP unchanged. It recursively retains the
needed parent chain. No old solver is needed to rerun this round's exact array acceptance.
`python code/verify_archive.py /path/to/round18.zip` verifies CRC and all archive hashes.
This is author replay, not an independent audit.

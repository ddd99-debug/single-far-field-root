# Computation ledger

Only mathematical run planned: independent exact all-parameter reconstruction of the frozen reference-germ finite recursion through relative degree eight. Concrete question: do the complete first and second inverse states, all six source entries at eta degrees one and three, the absence of every other residue degree, and the normalized divided-difference polynomial equal the printed identities for symbolic n and K=k^2?

This is a finite symbolic identity check, not a physical search, interpolation, root/radius/donor/counterpair search, or a proof of the physical entrance/jet transfer. The latter are audited textually. The implementation will use sparse Laurent polynomials, retain all eta/t/K powers generated, and rebuild states after each inverse. No author's scripts are inputs.

Invocation will be `pharos compute computation/stage11_b_cubic_sub43_audit.py` from the original project, without `--heavy`. Script and raw output stay in project `computation/`. Run status and hashes will be appended after the actual invocation.

## Actual native invocations

1. The first invocation returned exit code 1 before any mathematical check: the installed SymPy `FracField` has no `.convert` attribute. This was a checker implementation/API mistake, not a candidate failure. Preserved exact script: `computation/stage11_b_cubic_sub43_audit_attempt1.py`, SHA256 `ca17124c227d8bccbecd050b9d040b487ca3442bebdbfe7b52e81763421f039e`. Preserved complete error output: `computation/stage11_b_cubic_sub43_audit_attempt1.out`, SHA256 `53d37150a57e3d44a335f37ab4a55baa3c42c6e397cff978f642b0ceecc1c244`. Read in full. The error was corrected by using the domain's coefficient conversion, without changing any mathematical recurrence.
2. The second invocation, same native DEFAULT command, returned exit code 0. Actual script clock: start `2026-10-14T03:38:38.212198+00:00`, complete `2026-10-14T03:38:38.667301+00:00`. Script: `computation/stage11_b_cubic_sub43_audit.py`, SHA256 `28a21e3bf3a5d9cf2125fad31b8123bcf9806a484261e6ab254bea4056a08d83`. Complete output: `computation/stage11_b_cubic_sub43_audit.out`, SHA256 `f21c6e8c27a4b0002667355b3469b4b034921c4527437880955cfa265a379bbd`. All 76 output lines were read.

Both shell commands were exactly `pharos compute computation/stage11_b_cubic_sub43_audit.py > computation/stage11_b_cubic_sub43_audit.out 2>&1`, in the original project. The first script/output were preserved before correction/rerun. No bare interpreter, inline mathematical script, heavy tier, author script, numerical sample, origin interpolation or physical search was used.

## What passed and what the computation does not establish

- Leading row R2, entire Z1, entire Z2 (including B0), and both rebuilt R4/R6 vanishings: lines 3–26.
- All twelve printed entries (six at eta^1, six at eta^3), no other residue powers per entry, and all zero bulk projections: lines 27–66.
- Sum of the complete row is exactly S1 in the rational field Q(n), with K=k^2 independent: lines 67–68.
- Exact generated angular supports and eta powers through degree eight; every scalar parity checked: lines 69–74.
- Full cross-product difference and positive shifted numerator of S3: line 75.

The recurrence uses no t/eta/K cutoff. It starts from the normalized leading sine, obtains Z1 and Z2 by dividing every generated Laurent coefficient by its noninteger transport eigenvalue, then reconstructs both lower states before the final row. Expected formulas enter only the equality assertions. The physical entrance, uniqueness of the inverses on smooth Laurent germs, absence of lost signed modes, and actual fourteen-jet transfer are textual mathematical checks in `AUDIT_REPORT.md`; a successful program is not substituted for them.

# Frozen author trial reproduction

Run from an existing PowerShell session with Node.js available:

```powershell
& 'G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_097/native/generation/results/c018_topology/T016/authors/A/reproduce_frozen_004.ps1' -Name 'review01'
```

The name must be fresh. The wrapper is supplied for future reproduction and
was NOT executed by author A after the lead froze the trial; no wrapper-run
receipt is claimed. The actual successful original calls were `node
.../recurrence_trial_002.js` and `node .../check_trial_003.js`, each exit0;
their real JSON outputs are frozen. The lead separately reported a
byte-identical replay, but this author has not inspected its files and does
not count that report as independent mathematical review.

The wrapper verifies original code hashes, copies unchanged code and the
exact old CERT into a new directory within this author's output directory,
then executes with that directory as cwd. This mirrors the original relative
input layout. All new JSON/stdout/stderr/receipts stay inside the new replay
directory. It neither overwrites frozen results nor runs the old certificate
solver. It refuses existing output directories and performs no deletes or
moves. No installation or service/config/account operation is used.

Carrying code is exactly trial_core_002.js plus recurrence_trial_002.js.
The only file input they consume is C095_CERT.json; all mathematical source
definitions/proofs for the imported inverse, tail and analytic root facts
are separately included under frozen_dependencies. The author self-check
consumes the new JSON, the same code and CERT, and is optional to the proof.

Expected recurrence output SHA256:
`c339002d14754b02b2c878c070ed2180c48c1f3d0668b7e752822f8996025f7e`.

The original program's mathematical arrays are location independent. The
recurrence JSON records no absolute source pathname, so its whole bytes are
expected to match. The older failed DIRECT_TRIAL_001.json does contain an
absolute source pathname; it is preserved as a failure record, not replayed
by the wrapper. The self-check output references the recurrence digest and
is likewise an author check, never an acceptance verdict.

Do not run the original programs in frozen_trial_002/ itself: their output
uses `__dirname`, which would overwrite frozen JSON. Use a fresh replay
directory or the wrapper above. The original C095_seed_interval.py is included
for exact definitions and dependency reconstruction only; it must not be
invoked as part of this small-trial reproduction.

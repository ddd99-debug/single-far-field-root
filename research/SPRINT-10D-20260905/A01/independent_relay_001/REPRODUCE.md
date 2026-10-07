# Reproduce and audit

CHECKSUMS.sha256 lists every published file except itself with paths relative
to this directory. No checksum cycle is used. EXPORT_INVENTORY.json binds
copied native source bytes to exports. Old A/B evidence uses immutable Git
SHA/path/hash references. All new files stay inside this relay directory.

1. Check ORIGINAL_INPUT.md SHA256
   a3dce1f6ee5e58e2d8a39dfbe625f27e3612517e48ca055b517552fb403dcce3 and the
   source-order records before interpreting independence or novelty.
2. Read every verification directory's complete statement.md, proof.md and
   verification.json. Check request fields and native prompts using the
   precise EOL/EOF/template rule in runtime/CANDIDATE_INPUT_BINDING_CHECK.json.
   Run IDs bind actual native records, not fabricated receipts. Private log
   hashes are local provenance; full private logs are not published.
3. Read research/FAILURE_SYNTHESIS.md and both COVERAGE.md files. Extra
   finite-cell results beyond M3 require independent verification. Scans do
   not certify the original physical problem.
4. For exact point replay, copy sphere_test/scan.py, highfreq.py,
   certify_false_root.py and highfreq_diagnostic.json to a new directory
   under ignored .runtime/. From that scratch directory use the existing
   interpreter, without installation:

   C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe -B certify_false_root.py

   Existing flint/Arb reconstructs exact binary inputs via as_integer_ratio.
   The written false_root_enclosure.json must have SHA256
   d65211234e80268019b0cfe46376f852b6618c66b920533e9ae8e5d1284e7dde.
   The controller already replayed this: exit 0 and byte equality, recorded
   in runtime/SPHERE_REPLAY.json and its raw log. The analytic tail is
   included; no neighboring region is certified.
5. Native re-verification uses an authorized native endpoint and the exact
   request.json with statement/proof fields. This run used localhost:8093,
   one fresh session per request. Do not install a replacement or silently
   change the model. New verification consumes shared quota and is not
   needed merely to reproduce deterministic artifact checks.
6. Existing policy regression passed 21 tests (runtime/POLICY_REGRESSION.log).
   VALIDATION.json records input, JSON, hash, syntax and path checks. The
   unchanged PR policy also runs against the actual committed head and
   metadata before publication.

Do not rerun native assembly scripts into frozen exports. Native research
snapshots preserve their original internal paths/statuses; root RESULT.md,
RESUME.md and VERIFICATION_INDEX.md govern current scope. No model output is
a kernel proof; see FORMALIZATION_BOUNDARY.md. No runtime upgrade, purchase,
reset, B activity, canonical edit or merge is authorized by these instructions.

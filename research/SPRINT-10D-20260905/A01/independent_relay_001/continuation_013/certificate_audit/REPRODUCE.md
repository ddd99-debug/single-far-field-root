# Reproduce without writing to the author's directory

Use the existing interpreter and a new output directory basename:

```powershell
& 'C:\Users\dell\src\Rethlas\agents\generation\.venv-win\Scripts\python.exe' 'G:\RH_A01_20260908_001\publication\research\SPRINT-10D-20260905\A01\independent_relay_001\continuation_013\certificate_audit\reproduce.py' rerun_02
```

The wrapper rejects an existing destination. Use `rerun_03` for another run. It copies only the captured inputs, replaces the two BASE path literals, executes the sphere, finite-interval, and exact postprocessing checks in that order, preserves all stdout/stderr, and requires byte equality with all three captured certificate JSON files. Do not use Python `-O` because the certificates use assertions.

The independent rational corroboration can be repeated with:

```powershell
& 'C:\Users\dell\src\Rethlas\agents\generation\.venv-win\Scripts\python.exe' 'G:\RH_A01_20260908_001\publication\research\SPRINT-10D-20260905\A01\independent_relay_001\continuation_013\certificate_audit\independent_checks.py'
```

This second command refreshes only this audit's `independent_checks.json`. Capture its stdout if a new raw log is needed. The tests corroborate the explicit proof in RESULT.md; sampled checks do not prove universal interval arithmetic correctness or an infinite theorem by themselves.

No source of the author candidate needs to be edited or overwritten. The initially executed rerun is `rerun_01`; its three exit statuses are in RERUN_RUNS.json, full logs in that directory, and source path edits in RERUN_MANIFEST.json.

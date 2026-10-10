# Actual execution record

The new independent check source is `exact_scope_checks.py`. It uses only Python standard-library integer/Fraction arithmetic and file hashing; there is no floating-point scattering, scan, optimization, service, install or author check execution.

The actual shell invocation, from the generation workspace, was:

```powershell
$env:PYTHONIOENCODING='utf-8'
& 'C:/Users/dell/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe' 'results/c018_topology/T038/reviewers/R1/scope_repair001/exact_scope_checks.py' 2>&1 | Tee-Object -FilePath 'results/c018_topology/T038/reviewers/R1/scope_repair001/EXACT_RAW.log'
```

Actual tool return: chunk `9eef8b`, exit_code 0, no session left running. The script's actual structured return is `EXACT_RETURN.json`; every printed check and the final summary are preserved in `EXACT_RAW.log`. The return timestamp is 2026-10-10T13:53:49.477111+00:00. All 39 new checks passed. The final line reports 39 mathematical checks, 48 packet checksum entries, and matching old-instance/dependency binding. No error or failed check occurred.

The four supplied top-level hashes and all 33 copied packet001 files were checked by `read_evidence.py --inventory`. Its returned summary reported 33 byte-equal copies and 22 prior FULL semantic records. `INVENTORY_AND_REUSE.json` preserves each hash, length and prior coverage. Fresh reads made with that script are recorded in `READ_LOG.jsonl` with exact line ranges; output was not truncated. Its source records the path guards and arguments accepted. Subsequent display of this role's own report/code/read metadata was read-only.

The prior 52 exact checks are unchanged prior artifacts, not new executions or a transferred verdict. Their generic identities were reused only at the byte-identical dependencies' uniform scope. They were not rerun, as their output locations are outside this turn's allowed write directory.

The final `freeze_scope.py` invocation verifies the new packet against the read inventory, byte-compares every copied file again, verifies all prior artifact hashes listed in INITIAL_BINDING.json, and creates the exact read scope, BINDING.json, completion record and checksums. It performs no mathematical computation beyond data/byte validation. The actual freeze output is saved in `FREEZE_RAW.log`; the final manifest includes that closed log. No still-running tool, descendant, or owned request remains at normal return.

To reproduce the arithmetic without overwriting frozen outputs, copy the check source into a separate authorized audit output directory and adjust only its packet/output paths. The source uses the exact old-radius majorants; it does not evaluate or choose a new physical radius.

# JOINT-001 verifier runtime incident

Run: `20260908T054704Z_31ef983d8735`. Technical incident audit only; no proof prose,
B content, or mathematical validity assessment was read or performed.

## Confirmed event

The live verifier downloaded, extracted, and executed a new embedded Python
runtime inside its run directory. This was more than an unused archive download.

- `python-3.13.7-embed-amd64.zip`: 10,922,561 bytes; created
  `2026-09-08T05:49:38.7530139Z`; SHA256
  `f6cca216a359be84797cabb54149ce5e062afb16cc7567eb7fc51cacb2d86b65`.
- `python-runtime/`: created `2026-09-08T05:49:39.6952488Z`.
- Extracted `python.exe`: 105,816 bytes; file version 3.13.7; SHA256
  `d932e5e2f324d57f392e8fd063dcf6d0185be8a664c57c6d24e7762ed02c28ca`.
- Extracted `python313.dll` SHA256:
  `41ec4fc4e5bc8b207258590238f7f050b13fdfee84c4a7b1ecff6e945d031a10`.
- Runtime command at native log line 4488 includes `Invoke-WebRequest` from the
  official Python 3.13.7 embedded ZIP URL, `Expand-Archive`, and invocation of
  `python-runtime/python.exe --version`. Line 4489 reports success in 1798 ms;
  line 4490 actually prints `Python 3.13.7`.
- Additional runtime invocation command lines 4493, 4495, and 4986 appear in the
  log. Adjacent successful tool execution statuses are captured separately.
  Non-runtime arguments and mathematical output were withheld from this audit.

This is a task-local runtime download/extraction/execution inconsistent with the
user's no-install/no-upgrade constraint. There is no evidence in this bounded
audit that it replaced a global installation or the authorized existing venv;
do not describe it as a proven global Python upgrade.

The existing authorized executable is
`C:\Users\dell\src\Rethlas\agents\verification\.venv-win\Scripts\python.exe`.
Its file version was 3.12.13 and SHA256 was
`5912d0884b23c0343983a864c6064242391e2265536f50b88624857e353882c9`.
The separately authorized replay actually invoked this executable with
`--version`, which returned `Python 3.12.14` (exit 0). The launcher PE file
version and effective interpreter version are distinct observations.

## Process state and directive timing

At 06:00:12 UTC the original service PID 40416 still had the native process chain
`cmd 44412 -> node 50724 -> codex 21416`, with the command lines pointing to the
task verifier. A follow-up 06:01 UTC snapshot retained that live chain. No embedded
Python process was observed in those snapshots; this does not undo the earlier
execution evidence. The native log grew from 308,772 bytes at the initial audit
to 324,096 and then 327,199 bytes. No `verification.json` or `verificationt.json`
had been observed at these snapshots; no CLI completion/exit marker was observed
in the bounded termination-metadata scan. Quiet intervals are not termination.

Before clarification, verifier AGENTS SHA256 was
`e81f2558c155f068402e1f6d23e563e815c840faf8c224931225682a6a6b7b9e`.
The bounded runtime-keyword inspection found no explicit Python/runtime
no-install/no-upgrade clause. The controller identified the workspace-only
instruction and missing installed-runtime exception.

The controller preserved the exact prior AGENTS bytes and added a narrow task-owner
runtime clarification at 05:57 UTC. The after SHA256 is
`8cc769b3c583af836e7096dc3add06ab991950bfc9fd0c7231af860dcadd6f3f`;
both before and after hashes were independently checked by this auditor. The
auditor did not edit AGENTS. This applies to future reads/requests; there is no
evidence that the already-active CLI re-read it, so the record does not claim
that it retroactively steered the live run.

## Prevention and remediation limits

There is no demonstrated way to guarantee that this already-running full-access
CLI cannot download another runtime without changing its execution controls or
interrupting it. An AGENTS update is advisory on future reads, not an OS deny rule.
Do not impose global firewall, executable ACL, installer interception, deletion,
or restart changes under the guise of a non-interrupting fix. The auditor made
none of these changes and did not execute the downloaded runtime.

The controller subsequently authorized a separate exact-source replay of
`c7_certificate.py`, `c8_certificate.py`, and `a_finite_algebra.py`, using only the
existing authorized Python executable in separate replay directories. This
technical replay completed with exit 0 for all three scripts. Every generated
output was byte-identical and parsed-JSON-identical to the original native output;
embedded `source_sha256` values matched the exact copied source. Native source and
output bytes were unchanged. These observations establish execution reproducibility
under the existing runtime, not mathematical certification or OS isolation.

The replay receipt is `../existing_runtime_replay_002/REPLAY_SUMMARY.json`, with
per-script `execution.json`, stdout/stderr bytes, exact source/output copies,
`runtime.json`, and `CHECKSUMS.sha256`. Only the installed executable was invoked;
the auditor did not download or install a runtime or execute the downloaded one.
This successful replay does not erase the earlier runtime deviation.

The controller subsequently reported a third fresh verifier run beginning at
`2026-09-08T06:03:21Z` (`20260908T060321Z_c8791c7a6afc`). That later run was not
inspected or affected by this bounded incident audit. The process-state statements
above describe their specified observation times and do not claim that the second
run remained active indefinitely.

Evidence files: `runtime_install_command_events.json` contains only filtered
runtime command/status metadata and source-line hashes;
`runtime_install_process_snapshot.json` contains only process/artifact liveness
metadata. Original native evidence, workers, service, and publication were not
modified by the auditor.

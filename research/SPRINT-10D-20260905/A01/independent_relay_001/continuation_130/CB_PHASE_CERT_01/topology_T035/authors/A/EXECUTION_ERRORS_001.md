# Actual launch failures before computation

At 2026-10-08 approximately06:01Z, `python angular_certificate.py` with PowerShell redirection failed before execution: `StandardOutputEncoding is only supported when standard output is redirected.` Removing redirection exposed the actual PATH alias failure: `C:\Users\dell\AppData\Local\Microsoft\WindowsApps\python.exe` could not be accessed. Both returned exit_code1. Neither produced a mathematical computation. No approval denial occurred.

Workspace-only inspection of prior execution records found the already installed executable `C:/Users/dell/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe` in results/c018_topology/T025/reviews/R2/exact_identity_checks.explicit_python.run.json and records/ROOT_EXECUTION_SUPPORT005.md. No external file was read, runtime installed, service changed, or model/account tested. The pending corrected command invokes that executable directly; its outcome will be separately retained.

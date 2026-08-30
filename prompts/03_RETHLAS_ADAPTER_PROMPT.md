# ONE-TIME CODEX PROMPT — CONNECT THE PROJECT TO LOCAL RETHLAS

Inspect the actual repository at `~/src/Rethlas` and the current math-project repository. Do not guess Rethlas entrypoints.

Create a thin adapter inside the math-project repository under `tools/rethlas_adapter/` that:

1. reads a Markdown task packet path;
2. invokes the existing Rethlas generation lane using its real documented/local interface;
3. invokes the existing Rethlas verification lane separately;
4. preserves raw prompts, stdout, stderr, exit codes, timestamps, and model/tool configuration;
5. writes standardized outputs under `rounds/<ROUND_ID>/rethlas/`;
6. computes SHA-256 checksums;
7. never edits `control/` files;
8. has a dry-run mode and at least one smoke test;
9. documents the exact run command in `tools/rethlas_adapter/README.md`.

Do not rewrite Rethlas core algorithms. If the current Rethlas interface is incomplete, implement the smallest wrapper compatible with the repository and report the exact missing interface. Run the smoke test before finishing.

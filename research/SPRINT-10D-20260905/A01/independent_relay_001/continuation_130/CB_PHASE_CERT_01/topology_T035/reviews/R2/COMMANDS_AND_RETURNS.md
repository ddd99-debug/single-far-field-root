# Computational commands and read scope

Actual exact interpreter/script argument arrays, UTC start/end times and process exit codes are in REPLAY_COMMANDS_AND_RETURNS.jsonl. Raw stdout/stderr was redirected to each named .raw.log. The full copied scripts and all reproduced returns remain under corpus/. The independent script runs only fixed exact checks and writes inside R2. Its second run added outward error summaries; the first raw return remains preserved.

Preparation used Get-Date -AsUTC -Format o, Get-ChildItem on the packet and assigned R2 directory, Get-Content -LiteralPath ... -Raw on the fully enumerated text/code files in READ_SCOPE_AND_BINDINGS.json, Get-FileHash -Algorithm SHA256 on the binding and every listed file, and Copy-Item -LiteralPath <packet>/corpus -Destination <R2>/corpus -Recurse. The copy was performed after the exact binding match. No original packet file was written. Initial directory inspection returned shell exit 1 because R2 did not yet exist; no numerical computation had run. The directory was then created inside the assigned boundary. All actual computation launches exited 0.

One later rg -n query searched only PROOF.md, GEOMETRY.md, M002_RADIAL_SERIES_PROOF.md and the packet T034 ACTUAL_RESPONSE_AND_FAILURE.md for normalization/exposure terms. It was supplemental to the complete reads, not a substitute for them. No proof or code output was truncated; only a path-column inventory was visually shortened by PowerShell formatting, which did not affect the full binding reads.

No author PowerShell optional N24/n12 computation was executed or imported. No forbidden tool retry, external source retrieval, model probe, configuration change or numerical scan was performed.

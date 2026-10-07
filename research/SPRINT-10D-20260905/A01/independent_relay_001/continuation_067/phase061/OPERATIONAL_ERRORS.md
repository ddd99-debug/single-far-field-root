# Actual operational records

- 2026-09-20 approximately07:30UTC: PowerShell did not expand the rg path glob phase_0*/S*.md; rg returned os error123. This was a read-only targeted history search, not a mathematical rejection. Repaired by rg -g 'S*.md' against the existing results directory. No research bytes changed.
- 2026-09-20T07:34:28Z: apply_patch preflight rejected a delete/add of PROGRESS.json in one batch: "invalid patch: multiple operations target .../phase_061/PROGRESS.json". No part of that batch applied, and its later directory read did not execute. Repaired with one Update File operation. This was status-writing, not a mathematical rejection or proof change.

# Actual verifier slot release

Observed 2026-10-10T16:47:59Z: Pharos sub4 launcher pid26606 and sub5 launcher pid28766 had both exited; both launcher logs returned actual actor/log ownership. Their completed reports were read and distilled to global memory. The former built-in helper trees are completed/interrupted and cannot resume.

The single verifier slot is now physically available for max2 only AFTER its current round ends, main reads that latest report, and pharos assign successfully installs tasks/max2_verify_20261010T1632Z.md. This file alone does not override the still-current queue-only TASK. Main may resume max on the N monotonicity probe with NO submission turn, yielding main + two authors + at most one verifier.

No other author or helper is authorized to launch a verifier. No extra helper may consume this reserved slot while max2 has an active turn. This is an operational record, not a Pharos permit API or mathematical result.

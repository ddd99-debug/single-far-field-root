# Visible errors and tool status

No memory_init, memory_append, memory_search, branch_update,
search_arxiv_theorems or verify_proof_service request was made by E1.
The current assignment and common object explicitly report prior denial
and prohibit retrying memory/search/fresh calls. Local append-only records
are the authorized fallback. Tool metadata discovery is not a request.
FRESH_NOT_SUBMITTED; NOT_FORMALIZED. No cold reviewer is claimed.

Visible local errors:

* One rg command was given a literal Windows directory ending roles/I*.
  Raw message: `rg: .../roles/I*: IO error for operation on .../roles/I*:
  文件名、目录名或卷标语法不正确。 (os error 123)`.
  The subsequent read used the observed exact roles/I path. No files
  were changed by that error.
* The initial filename search for I002/FILLED produced no matches and
  combined command exit1. This meant the filename differed, not that
  the source was absent. The exact file subsequently read was
  roles/I/DERIVATION_002_COMPLETE_SOURCE_CURRENT_INTERFACE.md.
* Several batched outputs were visibly truncated. Carrying C044/C084
  and T030 texts were recovered by subsequent bounded, overlapping
  reads. Partial historical packets stay PARTIAL in the source ledger.

No computational claims depend on shell exit status or these navigation
outputs. No fabricated model cancellation, account/quota attribution,
independent acceptance, backend identification or pending-request closure
is asserted. All synchronous owned calls returned before handback.

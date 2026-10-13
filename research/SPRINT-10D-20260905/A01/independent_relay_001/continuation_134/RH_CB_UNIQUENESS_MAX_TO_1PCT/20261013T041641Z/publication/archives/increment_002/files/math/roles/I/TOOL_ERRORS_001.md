# Role-I actual tool errors and output limitations

1. Read-only Python stdin JSON inspection command returned exit_code=1, empty output, chunk 4a8f2a. No exception or cause was observable. No environment repair, installation or configuration change was attempted. PowerShell's existing ConvertFrom-Json was used for ordinary local-file inspection, not to bypass any denied service.
2. An initial PowerShell index-inspection command serialized excessive output at depth 2, emitted serialization-depth warnings, and its displayed result was truncated (chunk b82712). No claim of a full cognitive read of those indexes is made. Subsequent selective structured reads recovered the required exact map entries.
3. A parallel proof-read exec output was truncated by the aggregate output limit. Full B33 and A32 proofs were subsequently read separately (chunks c36bf1 and cc0331). The B29 long result omitted 298 tokens in Section 5; that entire section was reread separately (chunk 91c910). The full-body read claim includes those repairs.
4. A targeted local rg --files query for Hunter/CWGLS/SKS and the two predecessor fact identifiers returned no filename matches (exit_code=1, chunk 6c60e3). This is a no-match search result, not proof that a generically named file is absent. Exact mapped required paths are checked individually by BUILD_EVIDENCE_001.ps1.

No memory, theorem-search, fresh-review or verifier refusal was retried in this role. Those prior refusals/unavailability are user-supplied operating constraints, not new observed tool returns here. FRESH_NOT_SUBMITTED; NOT_FORMALIZED.

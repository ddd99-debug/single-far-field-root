# Actual native verification history

Scope throughout: explicitly normalized scoped results only. Original A/B
remain unresolved. No scoped verdict is an original-target proof or a Lean
kernel certificate.

| Candidate | Bundle | Actual status | Critical errors | Gaps |
|---|---|---|---:|---:|
| 001 | Earlier L1–L6, tests 1–3, IC and transforms | wrong | 0 | 1 |
| 002 | Repaired L4; all L1–L6, IC, TR, GL, X0–X8 | correct | 0 | 0 |

Candidate 001 was the supplied completed native request. Its original proof,
statement, verification.json and request_receipt.json remain unchanged at
feedback/candidate_001/. The proof hash matches the supplied receipt. The
statement file uses CRLF, while its receipt hashes the same text with LF;
normalizing only those line endings exactly reproduces the receipt hash.

The actual gap: H¹₀ membership and continuity on an arbitrary bounded open
set do not imply zero continuous values at all boundary points. The repaired
standalone L4 explicitly requires pointwise zero values. Its application to
physical chambers already obtains that fact from L2. X0 gives the explicit
punctured-ball cutoff proof of the failed inference. This is not a refutation
of the winding conclusion. The dependency map records the corrected scope.

The older response did not cover the later topology, singular incoming
density, reciprocal auxiliary kernel, heat-kernel operator and unitary
results. Candidate 002 submits all of them with the entire repaired chain.

Candidate 002 request directory: verification/candidate_002/. The exact
statement and proof were saved before invoking the installed native MCP
verify_proof_service tool. Its implementation has timeout_seconds=3600;
the exposed MCP interface takes statement and proof and forwards them to
that default. No parallel duplicate request is authorized by this record.

Candidate 002 completed at 2026-09-07T23:24:21.151Z, after submission began
at 2026-09-07T23:10:49.341Z. The actual response accepts all 18 scoped
assertions, their consequences and the complete dependency map. It expressly
excludes original alternatives A/B and the general physical compatibility
question. No further mathematical repair was requested.

The exact installed-native-MCP response is preserved in
verification/candidate_002/verification.json, including its statement and
endpoint fields; keys and report structure were not changed. The complete
MCP wrapper and returned text are also retained as tool_response.json and
response_text_0.txt. request_receipt.json records submission setup and
completion_receipt.json records actual completion. The result-directory
verification.json is a byte-identical copy of this genuine native response.
No raw HTTP status, unexposed Run_id, or backend model route is invented.

No verifier service error occurred. Local
artifact-generation CLI failures (unavailable Python launcher and a corrected
text anchor) were handled with the installed Node runtime; they were not
verifier errors and did not require installation or model changes. No
duplicate or overlapping verifier request was made by this continuation.

# Real execution and editorial chronology

- Initial combined tool output and the first native memory-search display were truncated. The complete native memory result was retained in MEM_SEARCH_RAW.json. Relevant proof/source sections and actual compact reports were subsequently read in bounded calls. No claim of inspecting private verifier files is made.
- A first attempt to print the old JSON field `report` displayed no report, because its actual key is `verification_report`; the keys were displayed and the complete correct field was read in the subsequent call. This was an author read-key error, not a proof or service failure.
- Public web opening of the guessed arXiv HTML v3 address returned a cache-miss tool error. Direct permitted PDF retrieval succeeded. The local filename `2206.15006v3.pdf` was chosen before retrieval, but the actual downloaded PDF header explicitly says v1, 30June2022. The bytes/URL/hash and filename are preserved; all source attribution uses ACTUAL v1, not the filename's suffix. No uninspected v3 proof is claimed.

No mathematical submission or rejection has occurred at this record's creation. Later actual request status is recorded separately.

## Later actual operational records

- Two bounded file reads printed the intended old shape proof, then a plain `rg --files` pipeline returned exit1 because the runtime files are ignored by default. `rg --files --hidden --no-ignore` displayed the existing phase040 files. No absence of that directory/proof was inferred.
- The native memory search started during req1 returned after the service completed. This observed delay had no error return and was not treated as quota/service failure. No settings or timeouts were changed.
- The first apply_patch rendition of each exposed response text has an appended LF. The exact text remains in the returned wrapper string and is extracted losslessly by bind_return.py into the separate `respN_text.exact_utf8.txt`. The original rendition is preserved and the one-LF difference is recorded, not called byte-equal. Structured JSON formatting is not raw HTTP provenance.
- S2's first author formulation was strengthened before its sole submission so every target lies in the actual full N(E)⊥. The earlier S2/P2_PRECOMPAT_UNSUBMITTED texts are retained. This was not a service rejection or resubmission. The global finite-rank correction is explicitly not pointwise perpendicular, while the localized leading oscillation and test functional retain their needed properties.


## Final readback 2026-09-20T18:11:15.616938+00:00

The combined req2 return-binding/final-report save/memory call completed, but its displayed output exceeded the available model context. A small subsequent readback confirmed the actual req2 binding, RESULT and accept files. This display truncation was not a mathematical rejection, transport failure or missing verifier return. PROGRESS_PRE_FINAL.json preserves the previous pending snapshot; final PROGRESS records actual2/2 with pending0.

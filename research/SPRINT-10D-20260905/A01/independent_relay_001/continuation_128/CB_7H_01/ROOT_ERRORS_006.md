# Read-output qualification

ROOT's first full-body request for final_candidate002/DEP_C090_C091.md returned an output-wrapper truncation (about 2,110 tokens in the C090 beginning). ROOT did not treat that as a complete read. Explicit numbered reads of lines270-400 and220-269 recovered the omitted span; combined with the visible beginning/end, the full dependency has now been read. This is a read-output limit, not a mathematical rejection or permission denial. No verifier request was made or retried.


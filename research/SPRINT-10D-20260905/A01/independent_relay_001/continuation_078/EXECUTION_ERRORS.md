# C078 execution observations

No preparation error observed at initial setup. Actual later errors, if any, are recorded separately from mathematical rejection; no frozen source or verdict changes.

## Root dispatch-observation helper, 2026-09-22 05:11–05:12 UTC

The first invocation omitted the required request ordinal and returned IndexError. The next invocation used ordinal 1 but encountered an assertion because the current native status stores both `request: req1.json` and nested `requests` counts, whereas the reused helper expected an older schema. These were read-only observation failures, not verifier failures or mathematical rejections. The helper was adapted to the actually observed schema, then successfully recorded the original native tool start and frozen request at 05:12:01 UTC, while the actual return was still pending. No verification request was repeated and no native status or mathematical input was changed.

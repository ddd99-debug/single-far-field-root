# C079 execution observations

Initial batched read output exceeded the display budget. The omitted substantive predecessor output was then read separately; no full reading of truncated material is claimed. No mathematical rejection or duplicated dispatch. Further actual errors will be recorded here or in their native records.

At 07:53 UTC, the inherited dispatch-observation helper expected a per-request status key not present in this native phase. Its read-only attempt raised KeyError before writing a dispatch observation. The actual PROGRESS record independently identified req1 as in flight and matched all cumulative request counts. The helper was adapted to check that real association plus the actual native tool-start event, and wrote the observation at 07:53:24.201779Z. No verifier was called or repeated by the helper. A read probe for the optional CALL_RECORD_REQ1 file also returned file-not-found; this stage instead has DISPATCH_REQ1 and INPUT_BINDING_REQ1. These are operational schema/read observations, not mathematical rejections.

The native log also exposed an earlier `rg: unrecognized file type: Format` search error. No mathematical conclusion is inferred from that command error.

An 08:05 UTC read probe occurred after the tool-completion event but before native serialization of resp1_structured.json, and returned file-not-found. No verdict was inferred then. The actual files were subsequently frozen and read in full. The first root version-difference display hit the inherited Windows GBK output encoding; rerunning the same read-only comparison with Python UTF-8 mode succeeded. No submitted byte was changed. Req2's dispatch observation also uses its actual PROGRESS association, because its status wording differs from the older helper schema.

One later read-only observation command mistyped the existing Python runtime directory as codex/runtimes instead of codex-runtimes. PowerShell rejected that nonexistent executable path; the corrected existing-runtime read succeeded. No process, service, environment or mathematical evidence was changed by this typo.

# Actual execution errors — explicit evidence format

These entries transcribe actual exposed tool results in this turn. They are not claimed to be byte copies of an unexposed transport or contemporaneously saved stderr file. Failed scripts/source remain available; no error is relabeled as a mathematical rejection.

1. exec_command chunk738b71, exit1: Get-Content could not find phase_062/S_REQ2.md. Actual replacement read was SUBMITTED_STATEMENT_REQ2.md.
2. exec_command chunkad91d7, exit1: Get-Content could not find phase_062/VERIFICATION_BINDING.json. Actual existing RESPONSE_BINDING_REQ1.json was later read.
3. exec_command chunk075507, exit1 with empty output: ordinary rg --files respected the ignored runtime. The corrected rg --files -uu listing succeeded (chunk32fef2).
4. apply_patch preflight failed with: `Failed to find expected lines ... P2_CORE.md: This proves exactly F1-F2.` The source's sentence continued on the same line. Actual inspection in chunk442c46 showed neither S2 nor P2_CORE was changed by the failed batch; the complete-context patch succeeded.
5. exec_command chunkc296f0, exit1, actual stderr ending:

```text
  File ".../continuation_002/clarify_request2.py", line 6, in <module>
    old=b'Let P'; assert s.count(old)==1
                         ^^^^^^^^^^^^^^^
AssertionError
```

The ellipsis here deliberately abbreviates the workspace prefix; this display is not a claimed exact raw byte artifact. The script failed before writing revised files. Actual inspection found the two phrases `Let P₁,...` and `Let P be their union`; clarify_request2_v2.py used the first exact phrase and succeeded (chunkb0948d).

6. A large native memory result was display-truncated. Its complete exposed returned object was retained via the exec store and written to tube_memory_response.json. No missing historical proof was inferred from truncation, and no full read of the truncated historical payload is claimed.

No verification transport error, quota rejection, model fallback, service change or package installation has occurred in this continuation as of this record. Actual mathematical return req1 is correct0/0; the second actual request is separately tracked.

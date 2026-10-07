# Reproducibility

The mathematical proof is analytic. Read S/P in full, including the exact C foundation. No finite cutoff, floating result or numerical certificate supports an infinite claim here.

The materialization source is build.py, which used write_bytes. It is preserved as source, not a command to overwrite this completed packet. The unsubmitted wording drafts and exact submitted req1 are retained separately. The frozen request can be checked without rerunning the model by decoding req1.json and asserting its strings encode to S.md and P.md. Both returned representations in resp1.json must agree, and their statement must equal the request. BINDING and BUILD_LOG record those checks. No unchanged service call should be rerun merely for deterministic evidence.

C.md equals ../phase_031/C.md byte-for-byte and is included in P. The primary text ../phase_031/L.txt remains inside the workspace and carries the full relevant Lemma2.5 proof. The self-contained specialization is in P, so no hash substitutes for a carrying mathematical argument.

finish.py records the exact binding and checkpoint artifacts with write_bytes. Like build.py, it must not be executed over a later frozen packet. CHECKSUMS covers the completed phase032 files, except CHECKSUMS itself. The native append-only memory contains the complete statement/proof, actual response, author tests, failures, literature records and checkpoint state.

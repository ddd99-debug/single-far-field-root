# R1 computation and evidence account

The review used direct symbolic reconstruction and complete packet reading. No all-mode or physical claim is certified by a PASS log.

## Integrity verification

The supplied manifest, S/P, synthesis and BINDINGS anchors matched. Every one of the 64 manifest payload entries matched its SHA256. Each of the 63 BINDINGS entries matched byte length and SHA256; the additional manifest entry is BINDINGS.json. Original source paths recorded by the packet were not followed.

INPUT_BINDING.json contains all observed hashes and sizes. The frozen manifest was rechecked after reproduction and report writing. Only own files were written.

## Exactly executed mathematical checks

Each script was first read for scope and side effects, copied byte-for-byte to a new R1 reproduction directory, and hash-compared with its frozen source. Only those copies were executed, in separate returned command calls.

| Copy | Actual tool chunk | Exit | Exact output match |
|---|---|---:|---|
| reproduction/A.ps1 | d01fe6 | 0 | Yes, A frozen stdout |
| reproduction/B.ps1 | 4b8c49 | 0 | Yes, B frozen stdout |
| reproduction/C1.ps1 | a314f4 | 0 | Yes, C first check's exposed output string |
| reproduction/C2.ps1 | 4d3f50 | 0 | Yes, C moment check's exposed output string |

SOURCE_MANIFEST.json binds original and copied source hashes. EXEC_RESPONSES.json contains the actual exposed tool response objects, including CRLF output strings, exit codes and chunk IDs. RUN_MANIFEST.json binds each output alias and records comparisons. The .output.txt aliases were written directly from those parsed strings with UTF-8, preserving line endings. C's frozen files are tool-response JSON wrappers, so the text comparison is against their output member, not the wrapper bytes.

No unexposed native stdout/stderr stream is claimed. The actual exposed response output is the evidence retained.

## Strength and weakness of the checks

* A checks exact small polynomial/phase identities. Its translation test uses already-substituted numerator arrays and zero expressions. The Hankel terminal coefficient is tested only for l=0,...,4. The all-l amplitude recurrence, analytic compactness and weakly null sequence argument were checked in the proof.
* B checks the cleared quadratic and hyperbolic polynomial identities and one scalar product. Its claimed seed-ratio check is a tautological integer equality; I independently evaluated (1/100)/(81/10000+1/100)=100/181 from the written formula. The scalar determinant is directly derived from the displayed 2 by 2 system, not certified by the script's printout.
* C1 checks a radial polynomial identity, rational comparisons and odd sums at four finite N. P3 derivatives and the 4/7 translation coefficient are printed annotations, not automated assertions. The sign +4/7 refers to K=i-partial_3 in that derivation; R=partial_3-i has the opposite coefficient. Their signs were checked from the full recurrence.
* C2 performs small exact integer polynomial integrals. It checks the algebra underlying the moment table, not Herglotz normalization, boundary-adjoint realizability or an actual physical obstruction.

No old Python failure was repeated; no Python interpreter was sought. The historical failed attempts remain exposed only through the permitted accounts. B/PROOF.md's old instruction pointing at exact_checks.py is superseded for this reproduction by the packet README and its supplied PowerShell source.

## Other operations and request state

Other operations were read-only Get-Content, bounded Select-Object reads, rg file/text inventory, Get-FileHash, and writes/copies confined to R1. One initial combined display was truncated; the affected derivations were subsequently reread in bounded chunks. No unresolved execution failure remains from an R1 mathematical check.

There were zero new scattering/optimization/scan/large-interval runs, no external retrieval or download, no theorem-search request, no memory operation, no verifier/formalization, no child/model role, and no Goal/Git/GitHub/service/account/configuration/database/install action. No frozen script was run in place.

All calls returned. No owned running command session, background process, child, reviewer/verifier request or pending response remains. Upstream queues and actual backend identity are UNKNOWN, not claimed independently empty or verified.


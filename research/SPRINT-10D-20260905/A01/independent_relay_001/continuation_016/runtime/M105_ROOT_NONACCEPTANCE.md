# M105 root nonacceptance — 2026-09-10T21:57:39.624282+00:00

Status: **NOT_ACCEPTED**. Original target: **UNRESOLVED**.

The actual native run `20260910T213953Z_72acfb11afe8` finished at `2026-09-10T21:53:46.939767+00:00`. Outer handle 97186 returned actual terminal `4d1793`, exit0. Its complete response is **wrong / 1 critical error / 0 gaps**. Process success does not override that mathematical verdict.

The one error is PROOF Section2, equation(11): its stated range includes j=m=0, where the last strict inequality reads 0<0. The following original sentence also includes both zero cases, so the endpoint was not excluded by context. Root agrees with this exact counterexample. Every actual tail use has j>=128; the correction is the global non-strict comparison, strict for j>=1, with the separate zero endpoint. The full algebraic repair was independently identified in conditional_affine_composition/ENDPOINT_NOTE.md before this result was read. That does not alter the failed submitted text.

Root read the complete native result, both independent analytic reports, all 24 statement records, 5 reference records and the failed record. Exact hashes are in M105_ROOT_REPORT_READBACK.json. The verifier reports that it restored all15 sources and independently replayed the unchanged code, with all630 head rows and123 m5 rows checked. Its numerical comparison found all7158 non-timestamp scalar leaves identical, with only the two permitted timestamps changing. These are reported fresh checks, not a new arithmetic execution by this root record.

The reports found no additional defect in the all-m inverse, kernel, scalar source invariance, used forced-field construction or conditional branch argument. This is not a whole-packet acceptance. A new full M105R input is being prepared from the exact corrected text and unchanged complete arithmetic records; it will need its own actual independent verdict. The original request, false line and wrong response remain preserved.

No unconditional auxiliary branch exclusion, original uniqueness proof, same-plane physical pair or Lean verification is asserted. M104 is a separate run and its result is not a premise of this record.

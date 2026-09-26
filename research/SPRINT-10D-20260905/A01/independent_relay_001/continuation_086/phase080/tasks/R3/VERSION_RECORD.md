# Proof version preservation record

Preservation completed: 2026-09-26T15:35:30.970504+00:00

- PROOF_v1.md SHA256: 635b28450d358495770360d8c68eeb947f608987d6d12a11942da0fd28ac71fd
- Current PROOF.md SHA256: e62dc4f9e4d8a9140621373018aec949e561d78275121f789a43a126a7f8a953
- V1 hash was observed by the worker tool at 2026-09-26T15:32:19Z and sent to the lead before its independent cross-review dispatch.
- Current hash was observed after the additive remainder clarification at 2026-09-26T15:33:59Z. The exact edit timestamp was not separately logged; these are observation timestamps.

Recovery method: read the current file as bytes; remove only the uniquely identified additive block beginning `This also controls the actual local trace remainder.` and ending immediately before `If D=0, then A=`; retain every other byte. The reconstructed candidate hash matched the previously recorded V1 hash EXACTLY before it was written as PROOF_v1.md. No encoding or newline normalization was performed.

Reason for change: the added block states an explicit local full-trace remainder lower bound following the existing quartic obstruction. It was additive clarification, not a replacement of the source field, coefficient solution or claimed scope. No further mathematical change was made during this preservation task.

Current PROOF.md was not modified and was re-hashed after recovery. Lead reports reviewer R1 has the current e62dc4... bytes and will bind its review there. The earlier dispatched 635b2845... version is now preserved separately for audit continuity. No reviewed input will be mutated further by this worker.

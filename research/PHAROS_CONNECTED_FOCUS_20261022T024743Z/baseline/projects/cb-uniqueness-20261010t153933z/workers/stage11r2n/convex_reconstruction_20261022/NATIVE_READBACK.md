# Native evidence fidelity receipt

UTC: 2026-10-22 02:33:45.
Worker: stage11r2n. Native source id: **556d79b8cf99fcd9**.

gm_add published one complete proof_attempt and gm_get returned it with:

- author: stage11r2n;
- kind: proof_attempt;
- status: unverified;
- fact_id: null;
- claim exactly equal to the submitted claim: true;
- evidence exactly equal to the submitted evidence: true;
- complete evidence length: 66,183 characters.

The evidence contains the complete S.md, P.md, RESULT.md, AUDIT.md,
SOURCE_SCOPE.md, and EXTERNAL_REFS.json, in that order with explicit
BEGIN/END delimiters. It is not a summary-only publication. The exact
comparison used the returned native entry, not a locally regenerated copy.

| File | SHA-256 at publication and readback |
|---|---|
| S.md | 95566a2bc919d1c2c6232f3135eb94fe3f57bf8d2565078d27a5c1c81a05ead9 |
| P.md | 28dbc8abea7a698602039bea9d57f272326755097211ee1aa5e9807f394b8900 |
| RESULT.md | b6bae4c74c72902be991cd955d16436ba1ca1ec21d9fc5cccbc7199acaeea575 |
| AUDIT.md | d476eb7e9947790c00d58519a6b84b02d422872833d38b641d6a1e95be3746ac |
| SOURCE_SCOPE.md | 933b9acfd10cbfffd5906f5a8a1b72e3ad34c90fa1375c1a47d43fe870178450 |
| EXTERNAL_REFS.json | 1146ca1160db54daec9fccd42ba8a5212362e874558389ccd0a107fa86de2a95 |
| NATIVE_INPUTS.json | 01249a4e6b3f76cbada8523a95e9aad9145d87ba405dd366c4766dc0a396d326 |

NATIVE_INPUTS.json preserves the two complete accepted statements and
the carrying native f0504 Part R actually read. It is supplemental to
the six complete files embedded in the native proof_attempt.

The examined original source a49597edbc8a3010 was also retrieved by
gm_get. Its status remains unverified and fact_id null. All six original
embedded bodies matched the task-supplied files character for character,
including trailing newlines, and its evidence length is 68,403 characters.

These receipts establish evidence fidelity, not mathematical correctness.
No fact_submit or verifier call occurred.

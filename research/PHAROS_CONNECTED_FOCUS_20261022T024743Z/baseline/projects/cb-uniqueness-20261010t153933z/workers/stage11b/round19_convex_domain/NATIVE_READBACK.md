# Exact native shared-evidence readback

UTC: 2026-10-22 02:01:32.
Native finding id: **a49597edbc8a3010**.
Native tool: gm_get, with the returned entry envelope unpacked.

- author: stage11b.
- kind: proof_attempt.
- status: unverified.
- fact_id: null.
- claim equals the submitted claim: **true**.
- complete evidence equals the submitted evidence character for character:
  **true**.
- complete evidence length: **68,403 characters**.
- All six BEGIN/END file boundaries were returned, in order:
  S.md, P.md, RESULT.md, SOURCE_SCOPE.md, SELF_AUDIT.md,
  EXTERNAL_REFS.json.

This checks publication fidelity, not mathematical correctness.
No fact_submit or verifier call occurred.

The local file SHA-256 bindings at publication/readback were:

| File | SHA-256 |
|---|---|
| S.md | ae323f0caa93f366727c96878b05f65096e450a4772cb405a97799e82f90b4f3 |
| P.md | ed9385ae1c596933cf1c994f6d7d81e686741b527079dadf475e2349478f0c35 |
| RESULT.md | ce3f562fc10deacb4eaf86fc4593837a09c0486af1030fd1ad404222ebd005e6 |
| SOURCE_SCOPE.md | 137266dbdfbdf9ff0c763fb5c0cff777fb422c8455b56b081cc9bcc8ddefc9b0 |
| SELF_AUDIT.md | 3438ec33305e17dfc83cb5edb5d7ac3fd461ddc123a1e12d775ceb65affb2fb7 |
| EXTERNAL_REFS.json | 575cca95b1d0965e8fb2a6ec61ee88a0c1328e05e43e7e6cfc8f18b84359ac4d |
| NATIVE_INPUTS.json | 8c75a174b677b7580e492f7dffd195a333d9ab954ab7a7509eed19cb0220ccdc |

NATIVE_INPUTS.json saves the two complete accepted input statements; it
was not duplicated in the GM evidence, which already identifies their
native fact ids and scopes. The six author files themselves are carried
in full, not as links or summaries. The native finding retains
gate_authorized=false and the convex-competitor-only scope.

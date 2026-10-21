# Independent P001 stage result

**CHECKPOINT** — RH_MODE=RETHLAS_ONLY, TERMINAL_DUAL_TRACK.

The independent derivation is in [PERSONAL_DERIVATION_001.md](PERSONAL_DERIVATION_001.md).
No current C/main/R draft was received before this freeze. Original k,d,
the unit plane, both phases, all walls, full kernels, all angular tails and
hidden fluid are retained.

Two general attacks were executed:

1. Every complete bounded comparison cell must make Re(exp(-i alpha)bar p U)
   change sign for every alpha. Thus the actual scattered field must have
   Re(bar p s)<-1 somewhere in every cell. The proposed closure |s|<=1 is
   false: an exact all-mode rational certificate for the original disk
   B_(2/k) gives Re(bar p q)/k in [-0.04734456,-0.04153556] at its forward wall,
   proving nearby |s|>1. This is a single-obstacle diagnostic.
2. Full angular analyticity, reciprocity, unitarity and even trivial
   far-field kernel do not propagate one known directional column. An
   explicit infinite-rank countermodel also satisfies the known strict
   single-column radiation inequalities. It has no asserted physical
   obstacle realization.

Both are author results, not independently accepted terminal mathematics.
The disk source code, exact rational output, complete tail derivation and
unsuccessful first arithmetic run are preserved.

**One first open arrow:** derive additional information from the actual
complete spatial source and wall geometry that rules out the
phase-surrounding comparison cell, despite the certified physical overshoot
and the surviving operator countermodel. Neither failed shortcut provides it.

| Target | Status |
|---|---|
| U | OPEN |
| B | OPEN; no exact pair |
| certified near-root | NONE |
| general N2 | OPEN |
| general X2 | OPEN |
| X0 | Unchanged; no new completion |
| M | Unchanged; no new completion |

No whole-problem verification or Lean check was invoked. No verified
blueprint exists. This stage does not end R016; its inherited deadline
remains 2026-10-21 07:27:25 UTC. Coordinator review, allocation, publication
and shutdown remain outside this author stage.

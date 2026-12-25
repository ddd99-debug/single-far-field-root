# How the research was run

[Research timeline](../history/README.md) · [Workflow implementation](system.md) · [Reproduce the review](replay.md)

The project owner split construction and adversarial review into separate stages. That separation made it possible to ask a precise question after a reader found a fault. Which version did each review cover?

## Decisions with a record

| Stage | Owner's role | Evidence of what followed |
| --- | --- | --- |
| C093 · construction | Set a bounded task and authorize a private addition to the research record. | The [control record](../examples/limits.json) distinguishes authorization from the setting that disabled automatic redispatch. The observed dispatch count rose from zero to one. One return completed the request. |
| C094 · adversarial reading | Authorize a separate review of the submitted work and keep distribution private. | [Five reports](../examples/c093.json) address that submission. The review exposed the [derivative error](../paper/erratum.md). |
| December edition | Select the disconnected construction for presentation, keep the connected problem separate, and require the computations and formal checks to be reported at their actual scope. | The [proof map](construction.md), [finite checks](../verification/README.md) and [Lean declarations](../formal/FiniteData.lean) have different inputs and different conclusions. These editorial choices date to December. |

The October decisions have fingerprints in [limits.json](../examples/limits.json). The first two rows report the scope the owner authorized and the outcomes recorded by the system. The last row describes how the owner scoped this edition.

## What changed during review

1. **Check the claim as well as the bytes.** A C080 file answered a different question. A reader caught the mismatch. A second delivery recovered 36 inputs from C035. Inspect [the first three events](../examples/c093.json) and [the checks](../replay/core.py).
2. **Separate drafting from challenge.** A lead Codex session linked 14 subordinate contexts over three stages. Roles included construction, analysis, review and editing. Two complete readings and one Rethlas service response concerned the original submission. The later audit split the argument by mathematical responsibility. Some readers had seen earlier context.
3. **Bind each verdict to its input.** The revised estimate changed the proof. [Version checks](../replay/revision.py) and [failure tests](../tests/test_revision.py) keep a verdict on the submission from being counted as a verdict on the revised text.
4. **Rerun finite claims.** The [interval programs](../verification/README.md) produce two byte-comparable outputs. A separate [translation](../formal/bind.py) turns selected decimal bounds into integer statements for Lean.

## Attribution

The owner directed the stages above. The mathematical construction and reviews were AI-assisted project work. The [historical scheduler](system.md) supplied role locks, isolated worktrees and review tracking. Its source locations establish which mechanisms existed. The case record identifies which actions occurred. Individual authorship of those functions and of particular estimates is unresolved.

The offline replay, timeline checker and tests were prepared with AI assistance on 25 December 2026. They run against a reduced record. They make no model calls. The October model reviews were internal checks. External specialist assessment is still open.

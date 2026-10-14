# Round06 dependency and source audit

This is the single N04-derived whole theorem. Mathematical scope and proof
are unchanged; only the two statement clarifications in COMPLETE_DIFF.patch
are applied. Historical round04 preparation/status headers are intentionally
preserved in the frozen bodies. They describe that preparation, not the
current authority or the eventual native outcome. Current authority is
TASK_FROZEN.md; current outcome is to be recorded separately.

The only predecessors are:

- a47c11bc04d476f2: assertion 5 and proof §§9.1–9.3 give the complete
  amplitude measure, both walls, regular sheets, no additional critical
  measure, integrable volume density, and compact Lipschitz extension.
  Its proof §0.3 gives the entire real Dirichlet spectrum and energy
  completeness.
- ccec61f8b1a236b2: the actual common field, original complete fluids,
  smoothness, every-real-frequency outgoing Dirichlet map, Green symmetry,
  trace/lift and continuation, dense nonzero conormals and their nonconstant
  phase on nonzero patches.
- 2abf707933a28273: analytic addendum A–B, supporting trace/lift,
  exterior local H1 continuity and regularity at the smooth-domain scope.
  Its main single-layer operator and finite-codimension conclusions are
  not imported.

Fresh native with-proof getters succeeded and are saved in native/.
The three complete actual graph files are copied in source_evidence/.
Their unchanged hashes are recorded by FROZEN_OBJECT.json. The complete
N04 dependency/source registers are preserved in inherited_round04/.

The sources' hypotheses match fixed positive k, a preassigned direction,
a coefficient-one plane, original strict nesting, connected own exteriors,
and smooth complete walls. No spectral nonresonance, analytic wall,
simple divisor or source variation is introduced.

CWGLS2012 and Hunter2014 are inherited through these accepted inputs.
Their exact statements, definitions, source locations, normalization and
applicability are recorded in inherited_round04/DEPENDENCIES.md and
source_evidence/SOURCE_AUDIT.md. No newly imported external theorem is
used: external_refs in the native request is the explicit empty array.
This is not a claim that the inherited sources are unnecessary.

In particular the CWGLS weak normal theorem requires an L2 Laplacian.
The present source is only shown L1 and ambient H^-1. Proof §4 therefore
uses Q(v_a,.)-F_a on the entire trace quotient, with the specific literal
all-H1 functional constructed in §2; it does not misapply that theorem.

Every new analytic or minimization step remains internally proved in
the complete proof. N04 authorship, main advice, sub47 and sub49 are
provenance, not predecessors. N05 and MAIN20 are absent. The prior
GM proof_attempt is not used as an accepted lemma.

Native overlap searches were performed before submission. The saved
targeted result contains no accepted duplicate of this complete canonical
source/all-H1/varying-minimizer statement. This is a scoped graph check,
not an exhaustive literature novelty certificate.

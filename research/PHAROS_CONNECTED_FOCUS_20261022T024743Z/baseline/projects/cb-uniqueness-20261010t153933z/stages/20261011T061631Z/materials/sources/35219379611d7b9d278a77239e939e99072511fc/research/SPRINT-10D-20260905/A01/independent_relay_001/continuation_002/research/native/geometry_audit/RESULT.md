# Continuation 002 geometry and Cauchy helper

Terminal verdict: **CHECKPOINT**.

RH_MODE = RETHLAS_ONLY. Allowed history was the original problem,
continuation_002 packet, selected M3 statement/proof/verification and
prior-art note, plus fresh primary literature and this helper's work.
The existing Astra/ultra policy was retained. No subagent, runtime change,
B contact, control edit, verifier call, or modification of frozen outputs
was made.

The proposed geometric and Cauchy portions survive independent proof and
hostile testing. The full exact derivation is `GEOMETRY_CAUCHY_PROOF.md`.

- Distinct smooth one-sided obstacles with connected individual exteriors
  have an exposed boundary patch, even when the obstacles are nested,
  disconnected, or one is empty.
- A finite union of smooth basis boundaries admits a smaller ordinary
  patch inside every selected candidate boundary patch. Finite relative
  frontiers are discarded; fat-Cantor intersections need not disappear
  globally or have zero surface measure.
- Both one-sided derivative traces use the same normal. Every physical
  extension satisfies the quadratic and cubic product constraints.
- A line through two distinct physical extensions cannot satisfy both
  constraints for all parameters and all ordinary patch points. Their
  coefficients force zero value and normal derivative for a nontrivial
  physical field on an open patch, contradicting Cauchy continuation.

No first flaw was found in these steps. The exact countertests identify
which hypotheses cannot be dropped: a shell versus its filled ball
defeats the exposed-patch lemma without exterior connectivity; smooth
fat-Cantor graphs defeat all-point regularity; local sine/cosine fields
show that neither polynomial constraint can be omitted. None is a
physical equal-data obstacle pair.

The single first open integration arrow is: **the root's arbitrary-family
affine-subspace counting lemma plus these local constraints and line
exclusion yields the proposed 3^(n-1) finite-span bound**. The helper
neither proves that independent counting step nor asserts that the
original physical family has finite span. The original alternatives A/B
remain unresolved.

Reproduce by reading the complete proof in order. The source audit and
downloaded/extracted primary Cauchy notes are preserved alongside it.
All mathematical claims here are symbolic; there is no numerical
certificate or mathematical code to rerun. `CHECKSUMS.sha256` freezes
the generated proof, source record, state delta, graph, and literature.

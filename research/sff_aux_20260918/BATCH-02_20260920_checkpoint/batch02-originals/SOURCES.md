# Sources and dependency audit

## Mathematical input actually read

1. This auxiliary project's PROBLEM.md: the exact fixed-k, fixed-d, coefficient-one, whole-boundary sound-soft target.
2. Worker ultra's TASK.md and the public batches/BATCH-02/TASK.md assignment: one finite draft round and its artifact requirements. The worker assignment was reread during the round.
3. This project's public global_memory/direction.jsonl, record 70b7db4b6dd52fec: a prior proposal to investigate phase-lift rigidity. This was strategy only, not a verified mathematical premise.
4. This project's fact graph was searched before the proof work. No facts were returned. No fact from another project was read or used.
5. Native master_guidance searches returned no record at initial recall and at a later check. No absent guidance was invented.
6. The incremental public drafts written in this round, which are reproduced in COMPLETE_PROOFS.md. They are not accepted facts.

Generic native reasoning-skill contracts were read for query-memory, obtain-immediate-conclusions, search-math-results, verify-proof, construct-counterexamples, direct-proving, and identify-key-failures. They supply procedures, not mathematical premises. No worker-private prior memory, hidden transcript, launch card, engineering audit, or other project's research was read as mathematical input.

## Literature searches actually performed

The authorized search_arxiv_theorems tool was queried for four subjects:

* single-valued phase of a complex Dirichlet eigenfunction;
* one-plane-wave sound-soft uniqueness and independence of real and imaginary parts;
* vortex rings from interference of a plane wave and an outgoing spherical wave;
* the zero-far-field implication for an exterior Helmholtz field.

The first three searches returned no directly applicable theorem. The last included a Rellich-lemma snippet in arXiv:2106.03486, but the returned domain notation was insufficiently clear to use as a complete theorem. The exact text and its proof were not acquired. The zero-far-field argument in this package was instead derived directly from spherical moments and an explicit polynomial approximate identity.

Two web-search calls supplied background search results, for these query pairs:

* "complex Laplace eigenfunction phase winding Dirichlet single valued phase" and "Gintides 2005 inverse obstacle scattering uniqueness single wave eigenvalue multiplicity";
* '"complex eigenfunctions" "phase" "Dirichlet"' and '"plane wave" "spherical wave" "vortex ring"'.

The returned items were background or off-target. Search-result text was read; no paper's full proof was read through those results. In particular the following surfaced only as discovery leads, not usable proof dependencies:

* [D. Gintides, Local uniqueness for the inverse scattering problem in acoustics via the Faber-Krahn inequality, DOI 10.1088/0266-5611/21/4/001](https://doi.org/10.1088/0266-5611/21/4/001). The available snippet concerned a two-dimensional local uniqueness result, not the unrestricted target here.
* [A new variational formulation with high order impedance boundary condition for the scattering problem in electromagnetism, arXiv:2106.03486](https://arxiv.org/abs/2106.03486). Only the theorem-search result was inspected; not relied upon.

No bibliographic claim about priority or novelty of the phase lemma is made. In particular, the draft does not claim to improve or replace any of these papers' theorems.

## Unavailable and unexamined texts

The assignment explicitly reported arXiv:1711.01174 as previously unavailable. No download was retried, no broader network permission was requested, and no statement or proof from it was used. No other paper was downloaded in this round. There are no locally read paper proofs to list and no external_refs entries in the submitted candidate.

## Proof dependencies and remaining setup assumptions

The phase-rigidity submission has an empty predecessors list and an empty external_refs list. Its full cutoff, integration, loop, and analytic-identity argument is included in its submitted evidence. It borrows no same-named fact from a different dependency root.

COMPLETE_PROOFS.md derives the interior analyticity and zero-far-field claims directly. It also gives direct constructions and computations for the two adverse examples; these are symbolic written arguments, not machine calculations.

The setup properties not proved here are boundary continuity/pointwise zero values, finite H^1 energy on bounded exterior truncations, and the uniform far-field expansion if one begins only with a weak scattering formulation and the Sommerfeld condition. They appear as exact additional hypotheses in the comparison theorem. The substantive phase-exclusion step for an arbitrary actual sound-soft comparison chamber is also unproved. None of these omissions is disguised as an external theorem citation.

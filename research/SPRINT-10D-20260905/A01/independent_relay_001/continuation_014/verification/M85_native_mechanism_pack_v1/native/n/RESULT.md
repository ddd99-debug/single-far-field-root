# C014 complete scoped-packet verification

Terminal verdict: **PROVED** (the submitted scoped mathematical claims only).

Run_id: 20260909T141112Z_1116d7f8acdc
RH_MODE = AUDIT_RH
Allowed history: the current complete user packet, isolated verifier instructions, fresh records for this run, and primary public references.
Model policy: gpt-6-astra / ultra, confirmed in local configuration and explicitly requested for both independent mathematical helpers.

## Statement and hypotheses

This audit covers the every-component phase-circulation necessary condition; M1-M4 with their stated auxiliary incidences and M3 variation assumptions; and the physical sphere report, including its intermediate formulas and all-angle normal-derivative bound.

The phase theorem retains fixed k > 0, unit d, coefficient-one common plane-wave incidence, equal complex far fields in one normalization, distinct bounded smooth obstacles, and connected individual exteriors. Disconnected obstacles and boundaries remain allowed. No regularity of the discrepancy boundary, simple spectrum, nonzero normal derivative, size restriction, or extra topology is imposed.

The helper bound retains the additional condition 0 < kR <= 1/4 and applies only to a sound-soft sphere. Its normal is outward radial.

## Dependencies and proof audit

The proof was checked in written order. Twenty-three statement records and seven final reference comparisons are preserved in AUDIT_DETAILS.json; the run memory also preserves raw theorem-search responses.

The bounded discrepancy has zero continuous boundary values inherited from the original smooth boundaries. Restriction to each nonzero component preserves finite H1 energy. Its amplitude cutoff is compactly supported in that component, even with an irregular boundary. Testing the divergence-free current with the cutoff times arctan of a phase lift forces constant phase. Unique continuation and the unit incident plane wave exclude that constant phase in the connected physical exterior. The loop/lift argument therefore gives a nonzero integer period in every component.

M1 preserves the exact incident coefficient and outgoing sign. Its zero set and local degree are correct. Positive meridians use the proof's ordered outward-radial/axial transverse coordinates. M2 has the claimed entire extension, simple roots, connected nonzero shell and winding for its auxiliary incidence. The two-sphere energy identity in M3 kills all sufficiently high angular degrees for every 0 < a < b; its deformation corollary uses the explicitly assumed exterior field variations, differentiated traces, agreement and outgoing scattered variations. M4's analytic implicit functions glue globally by compactness and uniqueness.

The helper's positive Hankel modulus coefficients, factorial convergence estimates, radiation argument, Wronskian sign and normal-derivative expansion are correct. Direct Taylor multiplication verifies both current coefficients, including the positive 2/(3R^2) coefficient at both poles. The exact relative tail bound 27/31 gives 4/(31R) uniformly in angle.

External references were searched through the native arXiv theorem tool first, then checked in primary sources. [DLMF 10.49](https://dlmf.nist.gov/10.49), [10.50.1](https://dlmf.nist.gov/10.50.E1), and [10.60.7](https://dlmf.nist.gov/10.60.E7) agree with the formulas and conventions. [Kirsch Theorem 2.1](https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf) is local shape-derivative support only. [Ikehata Lemma 2.1](https://arxiv.org/pdf/1912.05139v1) requires a strictly positive ambient supersolution and closure containment; neither is silently supplied by the physical amplitude. The relevant PDF pages were also inspected visually to check symbols lost by text extraction. The [excluded Liu version](https://arxiv.org/abs/1610.03237v8) is marked withdrawn with a main-proof gap.

## Findings and scope limitations

Critical errors: none.
Proof gaps: none.
First unsupported line within the submitted scoped derivations: none.

The source-code formulas and grid descriptions were audited. The author's reported floating-point minima and historical raw logs were not independently reproduced or authenticated. They remain explicitly heuristic and support no sign theorem or numerical certificate. No Lean/formal proof was attempted, and no formal certification is claimed.

The every-component phase result is not certified as novel. This report proves neither original unrestricted alternative and makes no change to canonical control state.

## Exactly one first open arrow for the original problem

The physical coefficient-one incident wave, outgoing condition, and complete admissible zero boundaries exclude the bounded phase-winding discrepancy configuration described in the statement.

This implication remains unproved; it is not a refuted claim.

## Reproducibility and artifacts

Read the complete supplied packet preserved by the native controller in prompt.md in its written order and compare the numbered checks in AUDIT_DETAILS.json. Native memory is at ../../memory/20260909T141112Z_1116d7f8acdc/ in statement_checks, reference_checks, verification_reports, failed_checks and events channels. A frozen copy is preserved in native_memory_snapshot/.

Primary PDFs and the inspected page renderings are in sources/. Raw web retrieval outputs are in logs/. The original supplied scan program is preserved as provided_sphere_scan.py; it was not executed by this audit. Reproducing an exploratory scan would still require a separate rounding and truncation analysis before any certification.

verification.json is the validated native output. STATE_DELTA.json records only the local audit disposition and proposes no canonical-state change. DEPENDENCY_GRAPH.mmd separates the three mathematical branches from the unresolved original arrow. CHECKSUMS.sha256 records artifact and frozen native-memory hashes using workspace-relative paths. It excludes itself and the controller-owned mutable log.md.

No runtime, package, environment or browser was installed or changed. No other workspace, frozen proof, Git branch, Goal, publication or canonical control file was modified.

# Sources and actual exposure

Initial input order: COMMON_INPUT.md, the complete original `data/c018_original/C018_NATIVE_LEAD_001.md`, and workspace-local direct-proving, construct-counterexamples and search-math-results skills. INITIAL_JUDGMENT.md and native memory were saved before targeted historical comparisons. No other current task drafts were read.

Targeted full historical reading after lead dedup messages:

1. phase010/S.md and complete phase010/P.md: actual auxiliary-atomic incidence, complete common-incidence space, whole walls and no L2 regularization. Its Lemma 2 also carries the standard outgoing and continuation proof.
2. phase027/ATTACK.md: exact conjugation involution, absent opposite-plane equality, and finite-source failures.
3. phase049/DECISION_REPAIR.md: prior duplicate all-measure regularity proposal.
4. phase013/S.md, complete phase013/P.md, and phase013/ATTACK.md: smooth-chamber current and phase-period theorem, actual failure of forward-current positivity, and physical-vortex follow-through limits. Section 6 is the old current/phase proof carrying the strategy extended here. The new claim is the direct arbitrary-pair rough-defect/global-component reduction.
5. A targeted regex scan of phase074/SUBMITTED_PROOF_REQ2.md and SUBMITTED_PROOF_REQ4.md for rough-boundary terms was performed. Only matching lines were read, and no theorem from those documents is used.
6. After the lead's final narrow dedup message, complete phase013/S2.md and Sections 5-7 of phase013/P2.md were read: the actual two-radius-5/k balls have a full-system-certified regular vortex circle, and the local rank-two estimate forbids identifying it with a whole zero wall. This is diagnostic old evidence; no vortex assertion is a dependency of the new rough-defect theorem and its certificate was not rerun. The final open arrow concerns a bounded GLOBAL component separated by whole zeros, not generic phase periods.

## Public primary reading

Hazard and Ramdani, *Selective Acoustic Focusing Using Time-Harmonic Reversal Mirrors*, SIAM J. Appl. Math. 64(3), 1057-1076 (2004), DOI 10.1137/S0036139903428732. Downloaded PDF and Poppler-extracted text are under downloads/. Sections 2 and 3, including Propositions 2.1-2.3 and their supplied proofs, were read. Definitions: Herglotz density is L2(S2); outgoing amplitude has exp(ikr)/r normalization; F is its integral operator; their focusing re-emission is R conjugation of F, whereas whole-total conjugation includes the opposite plane and a smooth correction. Their scalar reciprocity and unitarity are only diagnostic to the abandoned initial route. Their proof refers normality to another source; no uninspected normality theorem is imported into PROOF.md.

Rainer Kress, *Integral equation methods in inverse obstacle scattering*, ANZIAM J. 42 (2000), 65-78, DOI 10.1017/S1446181100011603; paper_id Kress2000, theorem_id Theorem 1, no arXiv id given. Downloaded PDF and extracted text are under downloads/. The definitions and complete Section 2 argument were read. The working presentation assumes bounded simply connected planar domains with C2 boundary and sound-soft Dirichlet scattering. Its Theorem 1 states that if two such scatterers have identical full far-field patterns for infinitely many plane waves with distinct incident directions at one fixed wavenumber, the obstacles agree. It explains why a smooth-obstacle difference set can have irregular boundary and why finite-dimensional Dirichlet eigenspaces still serve Schiffer's proof. The extra incidences supply linearly independent eigenfunctions; that missing source of arbitrarily many eigenfunctions is why it does not solve the single-plane target. No theorem from this two-dimensional presentation is transplanted as a black box; B4 gives its three-dimensional geometric/cutoff proof directly.

Native theorem searches were actually called for the reciprocity/unitarity, distributional-kernel regularity, rough cutoff, and bounded-nonzero-component claims. Results are diagnostic only. Multi-source, elastic, transmission, corner and multi-incidence results were not used because their assumptions do not match the original problem.

## Tool limitations and repaired retrieval

The first PowerShell download of the Delaware Colton-Kress review failed with `Received an unexpected EOF or 0 bytes from the transport stream.` The attempted extraction reported `ModuleNotFoundError: No module named 'pymupdf'`. No package was installed. An initial requests download of Hazard-Ramdani timed out through the inherited proxy. Repeating the public mathematical download with a requests Session having trust_env=False succeeded (HTTP 200, 356537 bytes). Existing Poppler pdftotext was then used successfully. Kress2000 downloaded the same way (HTTP 200, 683383 bytes). No environment or global settings were changed, and no runtime contents were inspected.

No independent verifier request was made. Neither a source verdict nor agreement among workers is mathematical evidence for the new statement.

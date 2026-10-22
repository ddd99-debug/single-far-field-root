# Independent verification result

Terminal verdict: **PROVED**

Run: 20260917T144309Z_bab5151a406b  
RH_MODE: AUDIT_RH  
Mathematical model policy: gpt-6-astra / ultra  
History visibility: supplied Statement/Proof, verification instructions, and independently retrieved primary reference only. Previous author verdicts and phase results are not premises.

## Theorem and hypotheses

The accepted theorem is exactly the supplied “Actual two-source capture at a positive-capacity zero-volume inner limit,” parts (A)–(C), with fixed k>0, unit direction d, and coefficient-one incident plane. The A_n are individually admissible smooth obstacles, strictly nested with compact containment and uniformly bounded. Their intersection K has zero volume, positive Newtonian capacity, and connected complement. V_K^L retains the closure condition of vanishing near K.

Parts (B)–(C) additionally assume actual admissible B_n containing closure(A_n), with the same full complex far field for the same incident plane. Existence of this sequence is a hypothesis, not a conclusion.

## Dependencies and proof audit

The sequential audit contains 23 records, each expanding its deductions in written order; see [statement_checks.json](statement_checks.json). It checks the included exact outgoing foundation, retained capacitary spaces, fixed-space invertibility and actual-field convergence, confinement, whole-wall shell identities, exact Fourier volume constant, actual mass lower bound, binary masks, strong gradients, component selection, signed sources, fixed-test survival, and full Helmholtz moments.

The external reference was searched first with search_arxiv_theorems and matched to Lemma 2.5 of arXiv:1909.05547. Its definitions and hypotheses were then checked in the [primary paper, Sections 2.2–2.3](https://arxiv.org/html/1909.05547v2#S2.SS3). The exact specialization is documented in [reference_check.json](reference_check.json); the supplied proof also establishes the needed specialization directly.

Two independent mathematical reviewers checked F/Sections 1–2 and Sections 3–7 respectively. Both found no error or gap. Their agreement is corroboration, not proof evidence replacing the root's sequential reasoning.

## Findings and scope

Critical errors: none.  
Gaps: none.  
First unproved or false line within the submitted theorem: none.

Acceptance concerns this conditional limit theorem only. It does not establish any B_n, a general absence of bounded nonzero components, a smooth admissible outer limit, erasure of residual sources on K, or the original full-class uniqueness/counterpair alternative.

One excluded downstream arrow remains unproved: the limiting nodal selection and possible residual inner source do not by themselves produce an admissible smooth whole outer zero wall. This arrow is outside the declared theorem and is not used in the proof.

## Reproducibility and output

1. Read the submitted proof preserved in this run's existing [prompt.md](prompt.md), with the statement's exact hypotheses.
2. Follow [statement_checks.json](statement_checks.json) in order and reconstruct the displayed analytic estimates.
3. Repeat the reference search identified in [reference_check.json](reference_check.json), then inspect the primary text.
4. Read [verification.json](verification.json), written by write_verification_output after schema validation.
5. Compare file hashes in CHECKSUMS.sha256.

The audit is analytic. No numerical computation, Lean proof, executable mathematical certificate, runtime installation, or canonical-state modification is claimed. Persistent tool records are in ../../memory/20260917T144309Z_bab5151a406b/.


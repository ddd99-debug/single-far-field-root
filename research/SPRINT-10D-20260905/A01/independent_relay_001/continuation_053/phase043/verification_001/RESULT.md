# Independent verification result

Run: 20260917T230807Z_ccad71fc85af
RH_MODE: AUDIT_RH
Terminal verdict: PROVED
Verification JSON verdict: correct

## Theorem and hypotheses

The verified target is the complete common-ball theorem (A)-(C) in the unchanged supplied request, archived as prompt.md in this directory. The incident wavenumber k>0, direction d, and coefficient-one plane are fixed. Obstacles are bounded, open, one-sided smooth subsets of R3 with connected exterior; the empty obstacle and all components permitted by those assumptions are included. Probe centers have positive separation from the old obstacles. The original pair equality in (B)-(C) is equality of the full complex far field. Equality along shrinking augmented-ball radii is a separate additional hypothesis only where explicitly stated.

## Dependencies and proof audit

All 29 ordered statement-check records are in audit_memory/statement_checks.jsonl. They follow the supplied text through Sections 1-6 and then Appendix F. Forward references to the supplied appendix were discharged after checking it. There are no critical errors or gaps.

Appendix F establishes the fixed smooth-domain outgoing solution map, all-mode DtN operator, compact perturbation and injectivity argument, local elliptic estimates, outgoing far fields and Rellich implication. The Hankel polynomial coefficients, Wronskian normalization, operator Sobolev weights and positive imaginary DtN coefficient agree.

Section 1 constructs the full Dirichlet Green kernel, verifies its regular diagonal and unconjugated symmetry, and proves the normalized mixed relation G_D^infinity(omega,z)=U_D(z;-omega)/(4pi). These are auxiliary operator identities and require no extra measured incidence direction.

Section 2 solves the exact added-sphere boundary equation with the full background kernel. The Newton single layer is an isomorphism L2(S2) to H1(S2) on all harmonic degrees. The remainder after its constant order-epsilon correction is O(epsilon^2) in that operator norm, because its kernel and weak first tangential derivatives satisfy uniform bounds. Its inverse gives the stated density coefficients. The constant leading density has zero first moment, so the derivative term in the far field vanishes. The resulting physical expansion has coefficient beta_D=ik+4pi H_D(z,z), with O(epsilon^3) in each fixed angular C^m norm, locally uniformly in exterior center sets.

Section 3 propagates full Green equality only through the unbounded common exterior. Regular openness and the last exit of a path give an accessible old-boundary patch disjoint from the other obstacle. The fundamental 1/(4pi t) singularity there contradicts equality if the obstacles differ. The argument needs no transversality, convexity, nesting, connected boundary or removal of common solid components.

Section 4 combines this uniqueness implication with nontriviality of the common original total field. The zero-contrast center set is closed with empty interior, giving the open dense set and the fixed-center norm lower bound in (B). Exact backscatter has the identical factor U(z)^2 on both obstacles, so the first-order and common ik terms cancel. Center-dependent shrinking-radius sequences suffice for the explicitly conditional conclusion in (C).

Section 5 has the correct distributional signs for zero extension, and retains both original-plane and point-source wall loads. The stated scope boundary is respected.

## External references

Two reference checks are in audit_memory/reference_checks.jsonl. Each first used search_arxiv_theorems with the full referenced assertion; neither search returned an exact match. Built-in web search and inspection of the cited primary papers then resolved both. Search nonmatches were not classified as false mathematics.

Ramm's contextual capacity attribution matches Section 2, equations (14)-(15), under its small-body Dirichlet assumptions and its stated normalization. [Primary paper](https://arxiv.org/pdf/math-ph/0011034).

Zhang-Guo Theorem 3.1 explicitly needs the reference-ball configuration and the plane, point-source, and superposed phaseless data. Its different scattered-field reciprocity convention is not silently substituted for the full-Green convention here. [Primary paper](https://arxiv.org/pdf/1802.03592v2).

Neither paper is a load-bearing imported theorem for (A)-(C). The raw reference-retrieval log is in reference_tool_log.json.

## Independent review and scope

The root checked the complete text independently. Two additional reviewers, explicitly configured as gpt-6-astra with ultra reasoning, checked Appendix F/Section 1 and Sections 3-5 respectively. Their findings were compared to the actual deductions; agreement was not used as proof evidence. Allowed mathematical history was only the supplied statement/proof and the contextual primary papers, without author or earlier verifier verdicts.

This is a scoped mathematical-text audit. It is not a Lean build, numerical certificate, author-side build.py execution, proof of original single-plane uniqueness, or construction of an original same-data counterpair. No canonical control state, branch, source manuscript, other workspace or Goal status was changed.

## First unproved or false line

None in the submitted common-ball theorem and its supplied proof. No first open arrow remains for this verification task. The original broader uniqueness/counterexample problem is outside this accepted scope.

## Reproducibility

Read prompt.md in order against audit_memory/statement_checks.jsonl and audit_memory/reference_checks.jsonl. The memory records contain the small deduction checks, hypothesis audit, reference queries and source locations. verification.json is the schema-validated final report produced by write_verification_output. CHECKSUMS.sha256 covers the static packet and archived memory. The live harness log.md is intentionally not hashed because it may continue to grow after this packet is finalized.

No computational mathematical claim or numerical truncation is used, so no executable mathematical certificate is asserted or required.


# Verification result

Terminal verdict: PROVED

Run: 20260908T134633Z_94460227c53b

RH_MODE: AUDIT_RH

Allowed history: supplied statement and complete proof markdown, the supplied repository contract and verification skills, and independently retrieved primary mathematical sources. No previous relay findings or canonical claim statuses were used.

## Theorem and hypotheses

The accepted theorem is exactly the three-part scoped statement in the supplied [prompt](prompt.md): fixed k>0, unit d, coefficient-one common incident plane, bounded open obstacles with smooth one-sided boundary and connected individual exteriors, physical sound-soft total fields with outgoing scattered parts, and equality of their full complex far fields. For unequal obstacles, a bounded connected discrepancy component exists and each connected component of its nonzero field has some period 2 pi n with n a nonzero integer. The explicitly specified auxiliary field has period +2 pi on every specified loop with 0<epsilon<=a/4 and cannot be an admissible obstacle total field.

No obstacle or boundary connectedness, common-exterior connectedness, current sign, zero-free condition, or topology restriction was added.

## Dependencies and proof audit

The [sequential record](AUDIT_NOTES.md) reconstructs the proof in its written order. It verifies regular openness, the component-boundary argument, the continuous zero boundary values, original-boundary regularity, nontriviality, and the amplitude approximation in H1_0. For each nonzero component, the amplitude cutoff has compact support, the clipped phase is an admissible weak test, the cutoff error tends to zero, and Fatou's lemma forces a global real phase to be constant. The physical plane-wave asymptotics exclude that constant phase. Local arguments and path integration supply the exact integer-period conclusion.

The auxiliary verification is analytic: modulus and phase give the complete zero circle; the real Jacobian has determinant +1; a nonvanishing homotopy preserves its degree for the entire specified epsilon interval. The plane factor contributes zero winding. A smooth two-dimensional obstacle boundary cannot lie in the resulting one-dimensional zero set.

External theorem search was performed before built-in web checking. The named primary-source passages match their uses: Stefanov–Uhlmann's preliminary scattering/discrepancy steps in the proof of Proposition 1, and Hunter's harmonic analyticity, continuation, and smooth-domain boundary regularity. The source's local-volume uniqueness theorem is not a premise. A supplementary primary reference confirms the precise outgoing expansion and Rellich implication.

## Scope limitations and first open arrow

This is an independent mathematical audit of a scoped necessary-condition theorem and exact auxiliary example. It establishes neither original unrestricted uniqueness nor an actual nonunique physical pair. No formal proof-assistant certificate or numerical certificate is claimed.

There is no first unsupported line within the scoped proof. The first open arrow for the original problem is:

A physical sound-soft total field and a second admissible equal-data obstacle imply that no nonzero phase period can be trapped in their bounded Dirichlet discrepancy domain.

No canonical claim or workflow file was modified.

## Reproducibility and artifacts

- [verification.json](verification.json) is the validated native verification output.
- [AUDIT_NOTES.md](AUDIT_NOTES.md) contains the ordered deductions and source applicability checks.
- [DEPENDENCY_GRAPH.mmd](DEPENDENCY_GRAPH.mmd) separates the proved dependencies from the open original-target arrow.
- [STATE_DELTA.json](STATE_DELTA.json) records this lane's scoped result without changing canonical state.
- The audit_memory directory snapshots the real statement, reference, failed-check, event, and report channels, including raw arXiv theorem-search responses.
- Run verify_artifacts.py with the already installed authorized Python interpreter to verify the checksums. The prompt is hashed without modification; the runtime-managed log.md and CHECKSUMS.sha256 itself are excluded.

The optional local PDF archival script failed at TLS retrieval and produced no PDFs. The failure is preserved in source_retrieval_log.json; primary-source checks were completed through the built-in web tool. No tools were installed or replaced. No mathematical computation depends on this script.


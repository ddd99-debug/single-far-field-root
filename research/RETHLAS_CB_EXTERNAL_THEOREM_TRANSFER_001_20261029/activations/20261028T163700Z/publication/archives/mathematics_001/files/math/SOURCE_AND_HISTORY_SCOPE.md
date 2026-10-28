# Source, history, and research-value boundary

Status: **AUTHOR_RESEARCH — pending independent review.**
Terminal verdict: **CHECKPOINT**.
Author research-value assessment: **NO_TRANSFERABLE_INPUT**.

This report accompanies the single current draft, not a second diagnostic. The current mathematics is a physical realization of one known local identity failure. It does not transfer the source's stability or uniqueness theorem to smooth CB.

## Exact assertion being tested

The sole external paper is Huaian Diao, Hongyu Liu, Longyue Tao, *Stably Determining a generalised Impedance Obstacle from a Single Far-Field Pattern*, arXiv:2604.12835v1. Local identifiers: paper_id=DLT2604v1, tested equation_id=B.2; no external theorem is imported as a proof premise.

Under outward artificial-domain normals, write \(f=u'\), \(v=u_0\), \(f=P+E\), and let \(H\) be the complete finite-remainder, polynomial-tail, derivative-remainder and cap expression in CURRENT_DERIVATION (2). The source's printed assertion is

\[
A(P,v)=\int_{S_1^h}(f-u)\partial_\nu v
       -\int_{S_1^h}v\partial_\nu f+H,\qquad u=0\text{ on }S_1^h.
\]

Direct Green instead gives \(A(P,v)=\int_{S_1^h}v\partial_\nu f+H\). The difference is exactly CURRENT_DERIVATION (5). No term of \(H\) is removed. The specific restoration claim tested is that actual physical coefficient-one plane-wave responses on a legal smooth flat patch might force this difference to vanish. The draft derives a nonzero difference for actual translated obstacles.

The local HTML confirms the prime on \(u'\) in the second anchored integral. Physical normals in source (1.4) point from material to fluid; the test-domain normals at text line 1186 and (6.20) point outward from the artificial domain. On the anchor these are opposites. The draft uses the source's artificial normals. No sign ambiguity is being resolved by silently changing convention.

The paper's Theorem 2.1 assumes admissible polygons/polyhedra as defined in Definition 3.1, fixed illumination, a small positive complete far-field error, and geometric a priori parameters. It asserts a relation involving a geometry-dependent leading ATD coefficient. Theorem 2.2 lists hyperplane exclusions under specified polygonal/polyhedral boundary regimes; Theorem 2.3 also uses the nonvanishing analysis. Their complete statements and the assigned definitions were read locally. They are not invoked to prove any step of the present diagnostic.

Section 6.1 requires a full ball outside the comparison material and explicitly presents the three-dimensional calculation at a point where \(u'(x_0)\ne0\). The draft pays both conditions on actual fluid balls. It uses ordinary Taylor degree zero, not the literal defective maximum-of-zero-limits formula (3.2). The full Appendix B was read, including its sound-hard and two-dimensional cases, but only B.2 is tested here. Section 7's sound-soft conclusion depends on its stated recursive extraction and hyperplane arguments; no part of that reasoning is imported, repaired, or claimed certified.

The global paper class and the smooth CB class remain distinct. The source's detailed Section 6.1 places the local domain outside the reference material; Remark 2.1 describes placement differently. The present construction follows the explicit outside-material common-fluid geometry in Section 6.1 and the root's candidate card. It makes no new claim about that wording discrepancy.

## One-page historical comparison

| Bound antecedent actually read | Already present | Current boundary |
|---|---|---|
| ORIGINAL_PROBLEM | Arbitrary preassigned \(k,d\), unit plane, full FF4, all CB topology and complete walls | All retained; a ball-type example is only a subclass witness |
| C087 B1, particularly §§3–6 | Complete-wall longitudinal phase-current strict sign, tensor identities, and equal-data comparison failure | None is a new mechanism here; no claim promoted from its old author status |
| C093 A3 | Same-FF4 covariant flux; exact translation covariance already used as a hostile test of intensity-only separation | The translation phase is independently rederived, not newly discovered |
| LAST_FINAL_RESULT and LAST_REVIEW | NO_NEW_INPUT despite correct limited mathematics; the strict sign already occurred in C087 | Correctness alone does not pass the novelty gate; no reversal of that decision |
| PREVIOUS_DECISION | NO_SUPPORTED_ROUTE; selectable auxiliary illumination has not paid the fixed original-input quantifier | No auxiliary physical illumination is introduced; no earlier route resumed |
| PREVIOUS_SOURCE_INDEX and PREVIOUS_DECISION | BE009 has fixed support and separation in its declared construction, but cross-precision legal geometry, response continuity and exact non-diagonal limit remain unpaid; AUTHOR_UNVERIFIED | Those original files were not newly read or re-audited; this is the exact supplied-index scope |
| Same previous baselines and task | W8/W9 full response gain, original amplitude window and remainder budget unpaid; previously screened Stefanov–Uhlmann, Liimatainen–Lin–Ola and Ikehata entries are old | No old budget computation or second source pursued; no new primary reading credit for papers merely mentioned there |
| M73 statement and entire proof, §§1–6 | Completed cone cancellation, local B.2 defect and sine witness, corrected G and changed D, curved Hessian/flattening/moment formulas | All are old. G is independently reconstructed only to compare the exact printed formula |
| M73 actual return and two complete audit reports | Historical correct is expressly local; source-audit AUDIT_FAILED concerns the source formulas; portability CHECKPOINT concerns the unresolved original target | Neither audit is a fresh review of the current physical construction or its limit |

The history is limited to these bound originals. No exhaustive repository or global-priority claim is made.

## What the current draft actually adds

Relative to the read M73 proof, the explicit witness is now two complete smooth bounded obstacles with the same prescribed coefficient-one incident wave, rather than freely chosen local sine data. It constructs the flat-patch material by an ambient diffeomorphism, proves the actual normal trace is nonzero somewhere, verifies the full translation law, retains the local incident phase, and proves the shrinking-domain estimates at \(h=\delta/2\), \(\tau=\delta^{-2}\). It obtains

\[
\delta^{-3}R_\delta\longrightarrow-\frac{6q_0}{5\sqrt3}\ne0.
\]

This closes the physical-realization gap for this particular local-rule countertest in a smooth flat-patch subclass. It does **not** close M73's global-promotion gap. The objects do not have equal far fields, and the bodies do not satisfy the paper's polyhedral class. The formula's algebraic defect is already old, as are M73's repairs G/D and curvature results.

## Research value: correctness is insufficient

There is a real distinction between a freely prescribed analytic germ and an actual exterior scattering field. The draft addresses that distinction explicitly. Nevertheless, once M73's exact residual is known, choosing an actual nonzero boundary normal trace, translating a flat patch, and applying a two-dimensional Laplace moment are routine consequences of standard direct scattering and regularity. C093 already contains the physical translation covariance.

The author therefore does **not** ask that this correct-if-reviewed realization be counted as a new transferable input. The conservative assessment is **NO_TRANSFERABLE_INPUT**, with a completed author-side physical diagnostic. A substantive increment sufficient for LIMITED_TRANSFER_OBSTRUCTION has not been independently established. The root's one fresh nonauthor review can assess both the proof and this value judgment; no review outcome is presupposed here.

In particular there is no new geometric separator for distinct equal-data materials, no curved-wall coefficient theorem, no uniform lower bound over a class, no same-data physical counterpair, and no repair of the paper's global proof. The draft neither proves nor disproves general CB uniqueness. It makes no claim that all corrected ATD methods fail.

## Actual source access and integrity

All seven bound baselines and all seven M73 bound history objects match their recorded SHA-256 values locally. That checks local bytes, not fresh remote provenance.

The primary HTML is exactly the bound 1,341,939-byte object, SHA-256:

9e99dd89ee0616133d0643698ab77bc237b8c576e5d8c31b021ad5770692a73e.

The supplied text is 177,158 bytes, SHA-256:

de22855bbe6a73969acfee8f88383140d9801685164582fb00021c03e05895b3.

Its 2,102 CRLF endings explain the difference from the external text binding. Replacing CRLF with LF and doing nothing else yields 175,056 bytes and exactly the bound SHA-256:

5af96ec0e0615ed092f58960e1dc19365d467d6a21df7d4ab4145d2e6664e331.

The local original files were not changed. READ_LEDGER.json records personal reading ranges, both hashes, truncation recovery, and the limited HTML inspection. The whole third-party text is not reproduced in this output package. No fresh external retrieval, erratum/version search, or PDF inspection was performed, as prohibited by the dispatch.

## Evidence and execution boundary

The genuine own Rethlas memory_init, memory_append, and branch_update calls write memory/TRANSFER. Memory is separate from native theorem registration. Registration remains BLOCKED and was not retried; fact_id is null. There is no new native accepted, verifier result, numerical certificate, or Lean claim.

The sole current author context completed this one draft. No other model, subagent, native verification, model-backed search, external search, publication, Goal/watch/Pharos operation, installation, shared configuration change, or next-task execution was used. Root remains sole coordinator. The author stops at this submission; no post-review repair or replacement is authorized. No next task is proposed.

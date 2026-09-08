# Scoped proof-verification result

Terminal verdict: PROVED

Run: 20260908T195431Z_6901062942b8

RH_MODE = AUDIT_RH

Allowed history: the current user-supplied statement and proof, the current verification AGENTS.md and three required skills, and the current run's independent audit records. No prior verdict, author continuation, canonical claim status, or other workspace was used.

## Theorem and hypotheses

The exact frozen statement and submitted proof are preserved in [prompt.md](prompt.md). Its SHA-256 is D9B2B6B009F73840F4089FF2E3FC6F860EC03CF0AC90F756B2771C88A87A14C5.

The theorem assumes real k>0, real unit d, bounded one-sided smooth open obstacles with connected exteriors, coefficient-one incident plane waves, full zero Dirichlet traces, outgoing scattered fields, the stated exp(ikr)F/r normalization, and equality of the complete far fields at k. Neither obstacle nor boundary need be connected. Proper nesting is used only for strict relative-intensity positivity and positive quantitative lower bounds.

## Verification and evidence

The requested schema verdict is correct. All 9 ordered audit sections and 56 hypothesis/deduction checks passed with no critical error and no gap. [SEQUENTIAL_CHECKS.md](SEQUENTIAL_CHECKS.md) records every check, including regularity of the combined-field density, all normal/Green signs, the sphere Cauchy-data cancellation, boundary-touching nesting, the exact incident phase under affine scaling, and Taylor constants. [verification.json](verification.json) is the machine-readable verdict.

The carrying identities were independently reconstructed:
- The combined-field nullspace argument gives v=-mu and partial_nu v=i eta v, so the imaginary part of interior Green's identity forces zero Cauchy data without a Dirichlet nonresonance hypothesis.
- At equal base far fields, both base Cauchy data of the scattered-field difference vanish on an enclosing sphere. Differentiating its representation therefore leaves an outgoing fixed-frequency potential.
- The finite-radius incident pairing is +4pi a(d). The scattered-wave pairing is -2ik integral a conjugate(F).
- The divergence of dot U grad conjugate(U)-conjugate(U) grad dot U is +2k|U|^2. Subtracting the two individually smooth finite-domain identities gives L_F(A)=2kQ.
- The exact scale formula is F_{j,t}(omega;k)=t exp(ik(1-t)c dot(d-omega))F_j(omega;tk). Thus B_c=kA at coincidence and L_F(B_c)=2k^2Q.
- Proper nesting gives Q=E>0 on a nonempty open set, using regular openness and connected exterior unique continuation. The functional norm estimate and analytic Taylor expansions give all four displayed bounds.

These are symbolic arguments. No numerical residual, computational experiment, formal proof, or model consensus was substituted for a deduction. Two bounded independent helper audits were requested with gpt-6-astra/ultra, and their conclusions were checked against these derivations; see [INDEPENDENT_REVIEWS.json](INDEPENDENT_REVIEWS.json).

## External dependencies

The proof cites no external paper. Its declared background is classical smooth layer-potential theory, compact Fredholm theory, the Banach inverse lemma, smooth elliptic Dirichlet regularity, Green identity, harmonic analyticity and outgoing spherical harmonics.

A supplemental check queried the complete layer/combined-field assertion through search_arxiv_theorems first. Its four returned theorems concern volume potentials or elliptic resolvents and do not match; none was used as a premise. Web fallback then checked primary papers. The indirect operator and signed jumps agree with equations (1.4), (2.12), (2.13) and Remark 1.25 of [Galkowski, Mueller and Spence](https://www.homepages.ucl.ac.uk/~ucahalk/NumericalAnalysisSoundSoft.pdf). The five continuity/jump relations agree with Appendix A, especially (A.1), (A.2), (A.5), under the outward-normal conventions of Section 1.2 in [Galkowski, Marchand and Spence](https://link.springer.com/article/10.1007/s00020-022-02715-2).

Only these background identities were compared. High-frequency and Neumann-specific results were not imported. Sobolev estimates were not silently substituted for Holder estimates: the submitted smooth-kernel/Fredholm construction was checked directly. The failed aggregate arXiv match is a retrieval limitation, not a mathematical counterexample. See [REFERENCE_CHECKS.json](REFERENCE_CHECKS.json) and [logs](logs/).

## Scope and first open arrow

No unsupported or false line was found within the stated conditional theorem. This result neither excludes a hypothetical isolated original-frequency coincidence nor establishes positivity or nonvanishing of Q for nonnested pairs. No actual pair is constructed.

Exactly one first open arrow for the broader, unproved target is recorded: rule out (or exactly construct) an isolated, scale-transverse coincidence for the original coefficient-one fixed-plane Dirichlet scattering problem.

The local verdict does not promote the unrestricted target. This verifier has made no canonical control-state edit, branch change, publication, merge, device reroute, or Goal-status change.

## Reproducibility and completion

Read prompt.md and follow SEQUENTIAL_CHECKS.md in order. Recompute the sphere pairing using the declared fundamental solution, then the two finite-ball Green identities, and finally the incident phase and far-field phase under x=ty+(1-t)c. No executable mathematical artifact is required.

The declared completion conditions are: initialize this run's memory; persist the ordered statement checks and reference checks; aggregate every finding; validate the output schema and strict zero-findings verdict rule; successfully write results/20260908T195431Z_6901062942b8/verification.json; retain this result, a local state delta, dependency graph, and checksums. The accompanying files implement those conditions. Canonical updates remain empty.


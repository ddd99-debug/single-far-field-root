# C003-LAYER-STRONG: independent scoped verification

Terminal verdict: PROVED

Native verification verdict: correct

Run: 20260908T145156Z_d7656d3dc1bf

RH_MODE=AUDIT_RH. Candidate mode: RETHLAS_ONLY.
Allowed history: the supplied statement and complete proof, current verifier instructions, and run-local audit artifacts. The two supporting auditors were explicitly configured as gpt-6-astra with ultra reasoning and received the supplied packet. This is the isolated native verifier result; it does not replace repository-level root adjudication or a separately required final nonauthor audit.

## Theorem and hypotheses

For every prescribed real k>0 and d in S², the supplied swapped two-cluster construction gives two distinct unions of disjoint balls and smooth constant-per-component densities. The incident field remains exp(ik x·d) with coefficient one. Its outgoing kernel, far-field normalization and sesquilinear self-energy are exactly the statement's definitions.

Both complete exterior Helmholtz fields have a common nonzero complex far field A and satisfy Q(ηj)=-4π conjugate(A(d)). Their global compact H¹ difference has strictly positive Helmholtz energy and only sphere-supported distributional sources. At least one complete sound-soft boundary condition fails.

## Evidence and dependencies

The root checked 71 deductions in 7 textual-order items. Every record has empty critical-error and gap lists. Full records are in SEQUENTIAL_AUDIT.md and statement_checks.json. Supporting audits reconstructed the constants, conjugations and boundary argument independently; agreement was not treated as proof.

The exact energy is q(v)=2π cot(1/2)/k and q(s1-s2)=|λ|²4π cot(1/2)/k>0.
Reflection exchanges matching density-bearing spheres and preserves the full complex double integral Q. Its imaginary part is 8πcos²(1/2)/k>0. The choice λ=-4π conjugate(F(d))/Q is therefore defined and nonzero, and multiplication by conjugate(λ) proves both scalar equalities.

For each ball, R≤1/k and Poincaré gives ||h||²≤(2R/π)²||∇h||². Helmholtz with zero trace gives ||∇h||²=k²||h||², so h=0. If both physical boundary conditions held, interior cancellation at zero would contradict s1(0)-s2(0)=λ/(2 sin(1/2)).

The reference audit queried arXiv theorem search before web fallback. The named analytic dependencies were checked against [the Helmholtz uniqueness results](https://arxiv.org/pdf/1209.0982) and [same-sign scalar single-layer jump relations](https://www.waves.kit.edu/downloads/CRC1173_Preprint_2022-75.pdf). Exact assumptions, normalization comparisons and rejected retrieval hits are recorded in REFERENCE_CHECKS.md and reference_checks.json.

## Scope and first unsupported line

No unsupported implication was found within C003-LAYER-STRONG. The scoped construction is a countertest for the auxiliary scalar conditions, not a physical equal-data obstacle pair and not a sign statement about physical total-field zero extensions.

Exactly one first open physical arrow, outside this theorem: full pointwise/whole-interior cancellation for the original prescribed plane wave -> exclusion of a distinct admissible physical equal-data pair or construction of an exact such pair.

No control file, original input, Git branch, Device B workspace or Goal status was changed. No claim is promoted in canonical state. No formal proof or numerical certificate is claimed.

## Reproducibility

Read SEQUENTIAL_AUDIT.md in order and repeat its radial differentiations, angular integrals, source-jump calculation, reflection substitution, complex scaling and Poincaré argument. Read REFERENCE_CHECKS.md for exact standard-theorem instantiations. The underlying evidence is mathematical derivation, not a sampled computation.

verification.json was schema-validated and written by the native validate_verification_output and write_verification_output tools. Raw theorem-search responses and native validation/write responses are preserved under raw/. Run verify_artifacts.ps1 from this directory to check the final JSON contract and SHA-256 inventory. This utility checks artifact integrity only and does not certify mathematics.

The checksum inventory excludes the native worker's live log.md, which is held open by the running host process. That log remains untouched. All completed audit artifacts, the native input prompt, and run-memory files are included.

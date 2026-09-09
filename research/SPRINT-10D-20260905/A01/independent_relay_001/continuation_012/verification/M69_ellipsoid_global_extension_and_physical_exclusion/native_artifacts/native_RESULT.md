# Independent scoped verification

Terminal verdict: PROVED

Run: 20260909T051722Z_2689d55a8e51
RH_MODE: AUDIT_RH
Native verification verdict: correct

## Theorem and hypotheses

For every a_1,a_2,a_3>0, real orthogonal Q, c in R^3 and k>0, each complex weak u in H_0^1(Omega) satisfying (Delta+k^2)u=0 on the stated solid ellipsoid has a unique smooth, real analytic Helmholtz extension to all real space. All eigenspace elements, multiplicities and coincident axes are covered.

For the original stipulated physical field U=exp(ik d.x)+u^s, with real unit d and outgoing u^s, in the connected exterior G of the stated bounded smooth one-sided obstacle, U cannot have zero trace on the whole boundary of an ellipsoid whose entire closed solid is contained in G.

## Proof evidence and dependencies

The supplied proof was read in textual order and independently checked in 30 statement records and 5 reference records. The detailed deductions are in AUDIT_DETAILS.md and the persisted memory snapshots.

The mathematical dependencies are smooth Dirichlet boundary regularity for an existing weak solution; the verified analytic elliptic shift theorem and analytic-class definitions; Sobolev embedding and compactness on the fixed smooth bounded domain; finite-dimensional Hermitian diagonalization; spherical harmonics and elementary finite-dimensional ODE existence; the Galerkin energy proof supplied in Section5; harmonic analyticity; and the standard outgoing far-field expansion together with the flux and spherical-harmonic proof supplied in Section7.

The analytic source applies at resonance because its estimate retains a lower solution norm. The exact boundary cancellation for K uses M nu=0 and does not divide by the normal derivative. The exterior initial slice is strictly beyond rho=1 inside the actual collar. All-order energy bounds on each finite strip give smooth existence, and the computed homogeneous residual equation with two zero Cauchy data forces the extension to solve Helmholtz globally.

Separate helpers independently reconstructed Sections3-6 and the scattering/scope argument. Their reasoning was checked by the root; their agreement was not used as a premise. The source-dependent Section2 was checked independently by the root.

## Errors, gaps and first unsupported implication

Critical errors: 0.
Gaps: 0.
First unproved or false line in the scoped mathematical proof: none found.

## Scope limitations

This verdict concerns the exact supplied theorem and physical corollary. It supplies no exponential-type bound, Herglotz representation, uniform extension estimate, arbitrary-zero-surface exclusion, hidden-component equality, or unrestricted fixed-plane inverse-obstacle uniqueness/exact-pair conclusion. The original full problem remains unresolved.

The Khavinson lecture announcement was independently viewed and its disclosed content confirmed; it is not a proof premise. Historical claims about c006/M32 comparisons, prior author chronology and files read were not independently authenticated, and no such claim supports a mathematical implication in this proof.

No numerical experiment or formal Lean proof is claimed. No branch, canonical control file, other workspace, Device B state, publication state or Goal state was modified. The root and two helpers used inherited model settings under the required gpt-6-astra / ultra policy; no model downgrade or replacement runtime was requested.

## Reproduction

1. Use the statement and complete markdown proof submitted in the user message for this run. The verification reads that text directly; no author-side verdict or separate proof artifact was used.
2. Follow AUDIT_DETAILS.md in its original section order, comparing each calculation to the supplied equation labels.
3. Consult SOURCE_COVERAGE.md and SOURCE_BINDING.json for exact source URLs, page locators, retrieval methods and actual reading coverage. The independent source copies, extracted texts and inspected page images are private literature files in this run.
4. Inspect evidence/statement_checks.jsonl, evidence/reference_checks.jsonl and the remaining memory snapshots. The reference-dependent Section2 item is expressly resolved by the final Section2 record.
5. verification.json was validated and written using the required native tools. With the existing allowed interpreter, run finalize_artifacts.py --verify to recheck JSON consistency and all hashes without installing anything.

CHECKSUMS.sha256 covers this run's generated files and private reference copies, excluding the manifest itself and the runtime-managed live log.md. A fixed raw_logs/native_log_snapshot.md is included instead. The live transcript continues to change as tools run; its first checksum comparison detected that expected change, and the manifest policy was corrected without modifying the live log. This is an artifact-integrity check, not a numerical certificate of the theorem.

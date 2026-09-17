# Scoped proof verification

Terminal verdict: PROVED

Run: 20260917T181453Z_89d2ccd5fcf0

RH_MODE: AUDIT_RH

History visibility: the supplied statement and complete proof, current verifier instructions and required skills, and independently retrieved primary literature. Previous author verdicts and historical memory were not consulted. Two bounded independent helper audits inherited the required gpt-6-astra / ultra configuration.

## Theorem and hypotheses

The audited theorem is exactly “Actual bounded-support shielding sequence for a complete second-wall residual”, clauses (A)–(E), as supplied in this run's prompt.md. It fixes k>0, d in S^2 and the coefficient-one plane wave; A and O are bounded smooth one-sided obstacles with connected exteriors, O is nonempty, closure(A) is compactly contained in O, and A may be empty. No extra geometric or spectral assumption on the fixed obstacles was added. The proof constructs a nonresonant enclosing R and permits every L>R and 0<epsilon<(L-R)/4.

## Proof and dependency audit

The entire proof was checked in written order: foundation F, then sections 1–8 and the repeated main statement. Detailed deduction checks and hypothesis uses are in audit_details.json and the run's statement_checks memory channel.

The central implication is supported: the actual zero-extension spaces converge to the fixed direct-sum space; the selected R removes its inner Dirichlet kernel; outgoing uniqueness removes the outer kernel. Fixed-space compactness and coercivity give uniform inverse bounds and strong convergence for the unchanged plane-wave load. Fixed collars then supply the trace, far-field and source conclusions. The concentric argument independently excludes two complete zero spherical traces by reducing the shell field to finitely many angular degrees and continuing that finite sum to infinity.

The cited abstract result was checked by the required arXiv-theorem search first. Its five returned results did not match. Built-in web search then located the primary publisher text, and sections 2.1–2.3, Definition 2.2, Lemma 2.5 and its proof were inspected. The reference and exact volume-space specialization are valid. See [the primary paper](https://link.springer.com/article/10.1007/s00211-021-01182-y). The proof also supplies the needed argument itself.

## Scope limitations

Acceptance concerns only the submitted theorem. The limit has disconnected exteriors before cavity filling; filling gives the same ball. Shell mass tends to zero. This audit grants no original exact counterpair, positive-parameter second zero wall, nonround nonattainment or full-class uniqueness. No canonical claim status was changed.

## First unproved or false line

None found within the audited theorem and supplied proof. There is no open dependency arrow required by this scoped verification task.

## Reproducibility and completion

Read prompt.md in mathematical order and compare the deduction records in audit_details.json. Inspect the linked primary paper at sections 2.1–2.3 and Lemma 2.5; the raw theorem-search response is in arxiv_theorem_search.json. DEPENDENCY_GRAPH.mmd records the logical dependencies. verification.json is the strict schema output, written using write_verification_output after validate_verification_output. CHECKSUMS.sha256 covers the stable input, report artifacts and memory records; the live log.md is intentionally excluded.

No numerical computation, formal proof, runtime installation or environment change was used. The proof is analytic; no executable mathematical evidence is claimed. Required completion is successful writing and readback of verification.json with zero errors and gaps.


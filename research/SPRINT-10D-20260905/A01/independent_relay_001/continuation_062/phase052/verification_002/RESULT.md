# Verification result

Terminal verdict: PROVED

Scope of this terminal verdict: the submitted supporting theorem (A)--(C) only. It is an independent informal proof audit, not a formal proof-assistant certificate or an adjudication of the original full problem.

Run: 20260918T061502Z_7fb02906fd88
RH_MODE = AUDIT_RH
History visibility: supplied task statement/proof and current verification instructions only.
Model policy: configured gpt-6-astra / ultra, inherited by both independent review helpers.

Theorem statement: the actual outgoing exterior field has the stated all-mode L2 Dirichlet-to-Neumann bound and off-boundary supremum bound; applying them to the exact difference between the physical solution and a same-plane outgoing trial gives full target feedback; the specified moving radial family has the stated uniform geometry constants.

Hypotheses: k>0; the prescribed coefficient-one Helmholtz plane; smooth bounded radial solid containing the origin with connected exterior; outward support x dot nu bounded below by a0>0; homogeneous outgoing field smooth up to the entire boundary; whole L2 trace and tangential-derivative norms; compact exterior targets with positive Euclidean separation. Part (C) uses exactly the supplied coefficient intervals at k=1 and d=e3.

Dependencies: direct multiplier differentiation; divergence theorem; outgoing far-field expansion proved in Appendix F; Green's identity; Cauchy--Schwarz and the weighted quadratic inequality; distributional integration by parts; Legendre generating-function identities; radial graph geometry; and Appendix F's fixed-domain trace, compactness, radial DtN, Fredholm, unique-continuation and regularity arguments.

Proof evidence: see [AUDIT_DETAILS.md](AUDIT_DETAILS.md), the original [prompt.md](prompt.md), and the per-item JSONL memory records. There are 22 statement records (hypothesis extraction plus 21 sequential items), with no critical errors or gaps.

Scope limitations: no executable mathematical computation was used as proof, and no Lean build or axiom audit was invoked. Sample norms and numerical search claims were not certified. This does not establish a coupled-wall right inverse, attained zero, second wall, physical counterpair, or unrestricted uniqueness.

First unproved or false line within the supporting proof: none found.
First open arrow outside its scope: a useful rigorously controlled near-root of the exact full trace map.

Reproduction: read prompt.md in order; compare the statement records in ../../memory/20260918T061502Z_7fb02906fd88/statement_checks.jsonl with AUDIT_DETAILS.md; inspect reference_checks.jsonl; aggregate critical_errors and gaps; apply correct iff both are empty; validate verification.json against the workspace schema. Verify the recorded file bytes with CHECKSUMS.sha256. No installation, numerical solver, new runtime or external model call is needed to reproduce the algebra.

The original full mathematical problem remains unresolved. No control, branch, device, or Goal state was modified.


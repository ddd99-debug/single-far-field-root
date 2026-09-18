# Verification of the actual pressure-order test

Run: `20260918T052042Z_bf9d5320d258`  
RH_MODE: `AUDIT_RH`  
Terminal verdict for this scoped statement: `PROVED`  
Proof-verification verdict: `correct`

The supplied proof establishes (A)--(D) within its declared scope. The root verifier read Sections 1--8, Appendix G, and Appendix F in their supplied order, checking each local deduction and then closing the forward dependencies. No critical errors or substantive gaps were identified. Detailed records are preserved in `audit_memory/statement_checks.jsonl`; the required machine-readable report is `verification.json`.

## Statement and hypotheses

The exact submitted statement and proof remain unchanged in `prompt.md`, whose SHA-256 is `CFCD9F86999C05871FDCC92E24C1AEEB55D4F93DFE59B0A42A9DFDC5D0A1944B`.

The fixed wavenumber is positive, the incident direction is a unit vector, and the incident plane coefficient remains one. Obstacles are bounded, open, one-sided smooth sets with connected exteriors; multiple components are allowed. The field has complete homogeneous Dirichlet trace and the stated outgoing far-field normalization. Nonemptiness is imposed where strict positivity and remote sign changes require it. Center-dependent radius thresholds are chosen after each center. Part (D) has the explicitly stated strict-nesting same-data antecedent.

## Checked proof and dependencies

1. Appendix F supplies the fixed-domain outgoing inverse, smooth boundary response, complete harmonic far-field map, differentiated asymptotics, and Rellich implication. The radial coefficient formula, large-degree estimates, positive imaginary DtN entries, compact perturbation argument, and local regularity estimates have the required signs and spaces.
2. Appendix G constructs the background Green kernel and proves its symmetry and mixed reciprocity. Its exact sphere equation is inverted on the full spaces `L2(S2) -> H1(S2)`. The kernel remainder and its first weak tangential derivatives give the asserted operator bound. The solved layer satisfies both physical walls and yields the actual small-ball far-field expansion, including the old-wall reaction.
3. The latitude average and two integrations by parts give the sphere oscillatory formula with the correct endpoint signs. The stress calculation retains the interference term; the independent optical calculation fixes its normalization. Their combination yields (A), including strict positivity for a nonempty obstacle.
4. The full angular norm expansion gives the stated real first variation. At a rational nonzero latitude, the nonzero incoming coefficient and arbitrary outgoing coefficient have distinct nonzero absolute Fourier frequencies. Their real sum is nonzero and has zero mean, so it has both signs. Repeating fixed phases at large radii and then fixing each center proves the exact finite-radius assertions in (B).
5. The smooth outward collar flow preserves admissibility and makes inclusion compact and strict. Pullback to a fixed Dirichlet space changes the volume operator by a small norm perturbation and leaves the outer forcing unchanged. Inverse and far-field continuity preserve the strict inequalities, proving (C).
6. Under (D)'s antecedent, Rellich and separation supply zero trace on both complete walls. The shell outward normals give the vector balance. The trace of the stress tensor and the full Dirichlet energy identity give the factor `2k^2` in the dilation difference. Unique continuation makes the shell mass positive. Shell connectedness is not required.
7. Distributional zero extension has the stated positive normal-source sign. The additional divergence term vanishes because the whole boundary trace is zero.

The dependency graph is recorded in `DEPENDENCY_GRAPH.mmd`. Two independent supplemental reviewers reconstructed the appendix estimates and the main stress/geometry arguments. Their agreement was not used as a substitute for these deductions.

## Reference and editorial accounting

No external-paper theorem is invoked as an unchecked premise. Consequently the conditional arXiv-theorem search requirement was not triggered. The included appendices were checked directly; earlier phase verdicts and alleged prior reading were not used as evidence.

As an optional normalization cross-check, the outgoing finite formula agrees with [NIST DLMF 10.49.1 and 10.49.6](https://dlmf.nist.gov/10.49), and the Wronskian agrees with [NIST DLMF 10.50.1](https://dlmf.nist.gov/10.50). These comparisons introduce no new proof dependency.

Appendix G's inherited phrase “prove(A), including beta” is an editorial label artifact: its displayed calculation directly gives the main proof's equation (1). Appendix F's optional reference to an omitted amplitude formula is unused, since its Wronskian argument proves the needed nonvanishing. The strict-nesting antecedent excludes the equal empty/empty pair. None of these points creates a mathematical gap in the stated proof.

## Scope and first open implication

First unproved or false line within (A)--(D): none identified.

This result establishes failure of the proposed scalar pressure-order mechanism for actual admissible fixed-plane scattering. It does not establish original uniqueness, construct a same-data pair, produce an attained zero, or supply a physical continuation. It is neither a Lean formalization nor the final original-problem audit. The original problem remains unresolved; no original-goal or canonical control status was changed.

## Reproduction and artifact integrity

Read `prompt.md` in its written order and compare each deduction against the ordered `audit_memory/statement_checks.jsonl` records. Early records retain their forward-reference status; the final dependency-closure record discharges every such dependency. Inspect `audit_memory/reference_checks.jsonl`, `failed_checks.jsonl`, and `verification_reports.jsonl`, and verify that the final error and gap lists are empty. The memory metadata contains the exact supplied statement.

`CHECKSUMS.sha256` lists the immutable input and produced audit artifacts. Recompute each listed SHA-256 with PowerShell `Get-FileHash -Algorithm SHA256` and compare the hexadecimal values. The framework-maintained live `log.md` is deliberately outside the immutable manifest because it can continue to grow. There are no numerical or computational mathematical claims, generated numerical certificates, executable proof programs, package installations, or formal proof-assistant runs to reproduce.

The task's completion conditions are met: the complete supplied proof was checked, every finding was persisted, the strict JSON schema was validated, and `verification.json` was written using `write_verification_output`.

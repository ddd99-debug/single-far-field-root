# Scoped proof verification

Run: `20260917T215454Z_25017aebc1fc`  
RH_MODE: `AUDIT_RH`  
Terminal verdict: `PROVED`  
Verification JSON verdict: `correct`

This verdict applies only to the submitted scoped candidate A-C. The original full-class fixed-incidence uniqueness target remains ACTIVE/UNRESOLVED. No canonical state, branch, source proof, or other workspace was modified.

## Statement and hypotheses

A constructs the exact reflected scattered Green kernel for the ball of radius 1/k. It has all stated separate Helmholtz, outgoing, reciprocity and smoothness properties, decays quadratically on bounded-offset parallel source rays, and nevertheless has a nonzero whole-sphere source far field when x1 is nonzero.

B identifies the physical all-order source expansion for the difference of two obstacle Green functions. The first correction is Delta_S V/(2ik) minus the transverse incident derivative. The top offset degree at order n recovers the nth incident chart differential. Vanishing all coefficients is equivalent to vanishing all incident jets; analyticity and full-sphere Rellich then yield H=0.

C proves that a strictly nested pair sharing incident far-field jets through order N supplies (N+1)(N+2)/2 independent eigenfunctions in its actual Dirichlet shell. This number cannot exceed the finite eigenspace dimension m.

Assumptions are exactly the supplied candidate's: real k>0; unit incident direction; bounded one-sided smooth obstacles with connected exteriors; coefficient-one incident waves; compact observation sets and bounded transverse offsets. C additionally requires strict compact nesting and a nonempty shell. No arbitrary-pair topology reduction is used.

## Dependencies and proof audit

The sequential record is in this run's `memory/statement_checks.jsonl`. The proof was read in its textual order, and forward dependencies were discharged after checking Appendix F.

1. Section 1: the fixed outgoing inverse and collar lift construct the actual scattered Green kernel. Bilinear Green identity gives reciprocity. The same fixed inverse preserves incident-parameter analyticity.
2. Section 2: the free source expansion has controlled remainders under that inverse. Direct differentiation gives the stated radial recurrence, with the next-index contribution -2ik(n+1). The offset polynomial degree argument, polarization, analyticity, and full-sphere Rellich are valid.
3. Section 3: the full series has geometric degree bounds with only polynomial derivative losses. The radial jump has sign -1/r^2. The reflection-odd projection and constants in (3.2)-(3.3) are correct. Its source far-field coefficient is nonzero for x1 != 0. Local series convergence is supplemented by the genuine outgoing extension from Appendix F.
4. Section 4: strict separation makes all outer boundary traces available; connected exteriors justify continuation. The shell map is injective, because a nonzero entire Helmholtz field cannot also be outgoing. Distinct top transverse monomials establish incident-jet independence and the exact dimension count.
5. Appendix F: coercivity, the B_l estimates, compact DtN perturbation, positive outgoing flux, Fredholm inverse, fixed-boundary regularity, and full-mode Rellich all check. Two independent gpt-6-astra/ultra audits reconstructed Appendix F and Sections 3-4; the decision relies on their displayed derivations and the root audit, not consensus.

No critical mathematical error or proof gap was found.

## Primary references

The required arXiv theorem search was performed first for both citations. Its results did not match. Direct primary-source inspection then verified the attributions; no theorem was inferred false from a failed search.

The [2016 author text](https://www.math.ksu.edu/~ramm/papers/661.pdf), Lemma 4 and equations (6)-(10), (13)-(14), asserts the fixed-incidence lifting described in Section 5 and assumes a connected C2 boundary. The [2024 publisher text](https://www.technoskypub.com/wp-content/uploads/2024/09/5-P5-DOI-V7N3-Inverse-obstacle-scattering-1.pdf), page 265, makes the passage from (2.2)-(2.3) to (2.4); its introduction assumes a connected C^(1,a) boundary. Neither uniqueness theorem is imported into A-C.

The preserved publisher download response is an HTML challenge, not a PDF certificate. The 2024 primary PDF was successfully read through the web PDF reader. See `sources/ramm_2024_provenance.json` and the reference-check memory for provenance.

## Computation and reproducibility

`computation/appendix_q.py` preserves the supplied code. Execute it from this workspace using:

```powershell
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' 'results/20260917T215454Z_25017aebc1fc/computation/appendix_q.py'
```

The run exited successfully and exactly reproduced the submitted degree-0-through-8 residuals and coefficient maxima. The represented Gaussian integers and intermediate operations stay below exact binary64 integer limits. `computation/stdout.log` and `computation/check.json` preserve the actual output. These finite checks are noncarrying; the all-mode conclusions follow analytically. No software was installed or upgraded.

Two editorial discrepancies do not affect any mathematical dependency: Appendix F retains an optional reference to an absent section 5, but its included Wronskian argument proves the needed fact; Section 6 mentions a numerical illustration of (3.3) which the supplied script does not print. No absent computation was accepted as evidence.

## Scope and first open arrow

There is no first unsupported implication within A-C. This audit is neither a formal Lean certificate nor a final original-scope uniqueness audit. It constructs no distinct same-data obstacle pair.

Exactly one first open arrow for the original route remains: equality V(.,d)=0 at the single incident direction implies sufficient full-source-sphere information (or all incident jets) to conclude H=0. The current candidate establishes why the displayed directional asymptotics and finite shell dimension do not supply that arrow.

All new outputs are confined to this isolated verification workspace. `STATE_DELTA.json` is a local audit record, not an application of changes to canonical control files.

The checksum manifest covers the fixed audit artifacts and memory snapshot. It excludes the runtime-owned `log.md`, which is locked and continues to change while this verifier is running; that file was left untouched.

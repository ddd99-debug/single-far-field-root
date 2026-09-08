# Verification result

Terminal verdict: **PROVED**, scoped exclusively to the supplied four unconditional conclusions and the conditional implication. Native proof verdict: `correct`.

Run: `20260908T220432Z_588a8c1209c3`. RH_MODE: `AUDIT_RH`.
The root and both independent reviewers used GPT-6 Astra / ultra. Allowed history was the supplied packet, this isolated verification workspace, and retrieved primary literature. Previous verifier labels were not premises.

## Statement and hypotheses

The target is “Actual first-radiation Mellin symbols and reflected growth,” exactly as supplied in `prompt.md`. The radii are the first two positive zeros of spherical j_1. The coefficient-one-plane first-order construction, exact tail formulas for I, w_a^0 and w_b^0, exact ideal g coefficients, and fixed finite real conventions are retained.

For every fixed delta in (0,1), the three normalized sequences have the stated signed moment representation, unit atom at 1, analytic endpoint density and finitely many positive delayed atoms. Their first density values are respectively (a²−4b²)/4, (a²−4b²)/4 and −3b²/4. The normalized outer product has first density −3b²/4.

The uniform reflected-sector upper coefficient is exactly
3(chi_R³/4)^(1/3) cos((pi−|phi|)/3), with the stated arbitrary positive slack. The same bound holds for the full actual fields by their proved E7 difference.

The Watson ratio conclusion uses eventual nonvanishing, the positive exponential lower bound, and the uniform scaling-ratio estimate as hypotheses, with one and the same cutoff satisfying the strict error inequality. These hypotheses are not proved by the packet.

## Sequential proof checks

1. The local Laplace algebra is valid with one entire density on every finite interval. Products retain the square-complement error; Volterra inversion uses the actual sequence's nonzero limiting constant. The proof only inverts the M symbols for which this is justified.
2. Both normalized complete Bessel series give the displayed densities. All three singular-series error pieces are controlled: the omitted low-x integrals, the m>l hypergeometric terms, and the added m>l density terms.
3. Exact substitution verifies the adjacent difference, all standing factors, all six normalized I terms, the shifted ideal ratio, and the outer boundary correction. Every rational factor used is bounded at infinity, and the positive geometric factors are retained.
4. The beta averages and the degree-seven Euler polynomial reproduce the complete angular kernel with its x² factor. The cubic-root distance estimate controls the full angular perturbation uniformly.
5. The entire arbitrary-sign geometric coefficient error is bounded by a positive H-kernel majorant including every lower Legendre term. A fixed delta<1/8 gives the unconditional reflected bound. The error function varies with delta; no fixed zero-type remainder is inferred.
6. The exact infinite-system comparison gives the A5 real error and A7 imaginary error through all source and diagonal terms. Full angular summation gives the required E7 remainder. Standing-times-E7 products in the completed-load discussion are retained after output transfer.
7. Endpoint integration by parts and the exact product/inverse rules give every density in the companion. The conditional ratio proof uses its hypothesized cutoff throughout.
8. The transitive range, all-azimuthal kernel, current, Borel, carrier, localized-transfer and load-countermodel arguments were reviewed in their stated scopes. The supplied uniform summation supplement includes the missing E-ratio from the preserved abbreviated carrier text and closes that estimate with all-index bounds.

No critical error or mathematical gap was found. There is no first unsupported implication within the accepted statement. Detailed steps appear in `audit_records.json`, `kernel_audit.md`, `carrying_audit.md`, `carrying_auxiliary_audit.md`, and `auxiliary_transfer_audit.md`.

## Computation and reproducibility

All five fresh replays exited zero using the existing authorized interpreter:

`C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe`

| Replay | Evidence |
| --- | --- |
| M33 Arb inverse certificate | 768-bit arithmetic, two 64-row blocks; all row enclosures retained |
| Exact angular checker | 62 polynomial identities, 64 weighted norms, Gram minors 3,3,8 |
| Exact coefficient checker | 54 projections, 11 angular cases, rational c1/c2 identities |
| Exact shifted-kernel checker | 184 identities |
| Exact localized-kernel checker | 820 beta, 41 angular, 72 density, 648 quotient checks |

The finite inverse replay is combined with the independently checked infinite operator-tail estimate and Neumann-series argument. Finite arithmetic is not a substitute for infinite-tail proofs.

The copied sources, full outputs, raw logs, exit codes and source bindings are in `carrying_replay/` and `kernel_replay/`. Their manifests contain commands and hashes. The M33 script was reconstructed from the supplied code block; its local hash is not claimed to equal an unavailable original source file. The shifted and localized checker source hashes exactly match the supplied hashes.

To reproduce, copy a replay directory into a fresh directory inside this workspace and run its scripts with the interpreter above and `-X utf8`. The M33 script also accepts `--output <fresh-certificate-path>`. The exact checkers write JSON beside their copied sources. No installation is needed or authorized.

The historical actual_N_v3 source, supplied output and analytic enclosure argument were inspected but were not freshly rerun. Their finite sign and coefficient values are contextual and are not premises of the four current conclusions.

## External references

Each external statement was searched through arXiv theorem search first. Related but nonmatching results were not accepted. Built-in web search and direct primary-source inspection then verified the exact references and their assumptions.

The complete spherical series agree with [DLMF 10.53](https://dlmf.nist.gov/10.53); the finite Hankel-square identity agrees with [DLMF 10.49.17–18](https://dlmf.nist.gov/10.49#E17). Spherical recurrences and Wronskian signs match [DLMF 10.51](https://dlmf.nist.gov/10.51) and [10.50](https://dlmf.nist.gov/10.50). The real spherical associated-Legendre convention matches the Ferrers formula in [DLMF 14.7.8](https://dlmf.nist.gov/14.7#E8).

The shape-derivative assumptions and boundary trace were checked in [Kirsch (1993), Theorem 2.1 and its proof](https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf). The packet's smooth far-field topology follows from its explicit fixed-sphere argument; it is not attributed verbatim to that theorem. The retrieved PDF, relevant text and inspected page renders are in `primary_sources/`. Failed access attempts are distinguished from successful access in `SOURCE_ACCESS.md`.

## Scope limitations and state

The accepted upper bound proves no actual completed-load noncancellation. The equal first endpoint densities prove no completed cancellation. The isolated central range result is sufficient only in its stated smoothly divisible class. Auxiliary Herglotz and artificial-load constructions are not physical coefficient-one-plane obstacle pairs.

The ideal uniform Watson hypotheses, nonzero actual completed contrast, actual second-order nonrange, nonlinear continuation and unrestricted fixed-plane uniqueness remain unproved. No control file, claim ledger, Git branch, B workspace, publication or Goal state was changed.

The final JSON is `verification.json`. `STATE_DELTA.json` records only this isolated audit. `CHECKSUMS.sha256` covers the stable evidence files; the runtime-owned changing `log.md` and the checksum file itself are excluded.

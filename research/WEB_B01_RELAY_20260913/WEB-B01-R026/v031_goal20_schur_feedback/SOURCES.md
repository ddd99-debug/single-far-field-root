# Sources and use boundaries

1. `sources/v030_RESULT_original.md`, `sources/v030_HANDOFF_original.md`, and
   `inputs/abel_high_parent.json`: locally active round17 full mixed high inverse,
   cutoff128, norm22.318. The original round17 archive is included byte-for-byte.
2. `inputs/same_phase_parent.json`: inherited source constants and actual inner radial
   error on the filled E_1.0006. Used for the new bound on P_u b_- only; no independent
   PDE re-audit is claimed.
3. `sources/v025_RESULT_original.md`, saved round12 `generator_input.txt`, source
   outgoing array, and contour diagnostics: untrusted finite generator data, NOT an
   exact replacement for the actual operator-defined endpoint. Original hashes are in
   INPUT_FILES.json and the full parent chain is retained.
4. NIST DLMF, section 10.49, accessed 2026-09-16:
   https://dlmf.nist.gov/10.49
   Exact spherical Bessel/Hankel conventions. The source-particular identity is directly
   expanded in RESULT; no DLMF theorem asserts the new Schur invertibility.
5. NIST DLMF, section 14.17, accessed 2026-09-16:
   https://dlmf.nist.gov/14.17
   Legendre integration/orthogonality convention for the physical coefficient36.
   The floating Gauss rule in the new generator is NOT independently certified by this citation.

All Schur, row-shear and dual-norm identities used for this round are proved in RESULT.
Finite algebra tests validate implementation signs only. No independent reviewer, external
research agent, local RH task, or canonical-state promotion was run.

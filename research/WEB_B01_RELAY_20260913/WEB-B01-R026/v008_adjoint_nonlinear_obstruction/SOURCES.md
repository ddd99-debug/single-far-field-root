# Sources and precise scope — R026/v008

## Exact project proofs

[S1] sources/R026_v004_RESULT_original.md. Complete original 267-line spectral-block proof; Git blob 01e0015db71a3dc7a382fae8b1f888ca6f2c90a6. Used for BF=Sm, DS onto Sym2 through actual outer shapes, spectral frame and finite-dimensional Riesz construction. No new independent validation is claimed.

[S2] sources/R026_v005_RESULT_original.md. Complete original 281-line translation/source proof; blob c619c56b35576a81fd65cab423bda6d68b7740a8. Used only for the actual four radiation columns and their proved real independence, translation covariance, original source, and centroid derivative. Pure translation exclusion is not counted again.

[S3] sources/R025_JORDAN_RESULT_original.md. Complete original Jordan full-load proof; blob 23346ddd8b1addb84dd835f9ceec8b86dc797ed3. Used only for the optional statement that an individually sufficiently small analytic member of the constructed sequence can remain in a pre-existing matched neighborhood. The real-boundary adjoint and real-norm countersequence do not depend on this proof.

[S4] Remote concurrent new proof, already published at the fixed input commit:
https://github.com/ddd99-debug/single-far-field-root/blob/14a36bc304f837a05216a0d2aff3ae30d59cfd4c/research/WEB_B01_RELAY_20260913/WEB-B01-R026/v007_resonant_radiation_gluing/RESULT.md
Git blob 3a8519509b930b1d0d20f54d377b61115b40b9df. Its real trace gluing theorem and moving-norm bounds give the final gluing-norm corollary; the new main theorems above are proved separately. Read via actual GitHub at this SHA; code was not run. Its theorem on a given analytic geometry arc is preserved, not reproved. The immutable remote text is the full source; this source list is not offered as a substitute proof.

[S5] sources/R026_v007_FIXED_INNER_original.md is the complete attached fixed-inner proof. Context only, to preserve the separate local path. Its straight-line obstruction is not used to prove the new adjoint or nonlinear sequence. It is not the remote resonant-gluing proof.

All exact local source SHA-256 hashes and byte sizes are bound by INPUT.json. The current compare from 09b6cb... to 14a36bc... changed only the new remote v007 and mutable WEB root entries; preceding versioned mathematical files were not changed.

## External primary references actually consulted

[E1] M. Costabel and F. Le Louër, Shape derivatives of boundary integral operators in electromagnetic scattering, Part I: Shape differentiability of pseudo-homogeneous boundary integral operators. arXiv:1105.2474v2 (2012).
https://arxiv.org/abs/1105.2474v2
The author abstract was checked for the distinction between potentials away from the boundary and near-boundary loss. This is background/scope confirmation only, not a substitute for RESULT section 6.1's fixed-domain second-order argument. No PDF theorem or electromagnetic result is silently imported as an acoustic geometry inverse.

[E2] NIST DLMF 10.54.2, exact spherical-Bessel/Legendre integral normalization.
https://dlmf.nist.gov/10.54.E2
Checked in the official page. Used to check c3=A3/(4pi i^3) in the full source pairing. DLMF 10.52 was also consulted for incoming/outgoing conventions; no high-mode asymptotic or target field value was inferred from it.

Basic trace duality, compact Sobolev inclusion, Green's formula, exterior Dirichlet uniqueness and finite-dimensional implicit function theory are used with their precise spaces in RESULT. No external source certifies the new PDE statement; AUTHOR_CHECKED_CANDIDATE remains the status.

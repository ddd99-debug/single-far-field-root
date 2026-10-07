# Standard-source and dependency ledger

The proof is complete for this explicit construction and does not adopt the root candidate, a previous review, or a prior PASS as a hypothesis. Source formulas below were read on their official equation-bearing NIST DLMF pages. They fix conventional special-function definitions and normalizations; the actual positivity, decay, operator identities and scope conclusions are proved in PROOF.md.

| Source actually read | Precisely used |
| --- | --- |
| [DLMF 10.53.1](https://dlmf.nist.gov/10.53#E1) | Spherical j_l power series; specialization at argument 1 gives the explicit alternating-term ratio |
| [DLMF 10.51.1](https://dlmf.nist.gov/10.51#E1) | Unmodified-function recurrence f_(l-1)+f_(l+1)=(2l+1)f_l/z for l>=1; applied to y_l at z=1 |
| [DLMF 10.49.3 and 10.49.5](https://dlmf.nist.gov/10.49) | Initial j0,j1,y0,y1 trigonometric values; signs follow since 0<1<pi/2 |
| [DLMF 10.49.6](https://dlmf.nist.gov/10.49#E6) and [10.52.4](https://dlmf.nist.gov/10.52#E4) | Outgoing Hankel finite formula and its fixed-order positive-real-radius asymptotic; no claim of uniformity in l is imported |
| [DLMF 10.60.7](https://dlmf.nist.gov/10.60#E7) | Plane-wave expansion with coefficient (2l+1)i^l j_l and ordinary Legendre P_l |
| [DLMF 14.7.13](https://dlmf.nist.gov/14.7#E13), [14.7.19](https://dlmf.nist.gov/14.7#E19) | Rodrigues formula for nonnegative integer degree and Legendre generating function; used respectively for T's exact positive eigenvalues and a compact-complex-set exponential bound |
| [DLMF 14.30.8 and 14.30.9](https://dlmf.nist.gov/14.30) | Area-orthonormal spherical harmonics and the addition formula, including the 4pi/(2l+1) factor |

The Chapter 10 pages were retrieved and read during this audit on 2026-09-10. The cited Chapter 14 formulas were read during the immediately preceding bounded operator review and are used here only as standard identities; T's full calculation is repeated, rather than imported as a prior result. The complex-variable Legendre bound follows locally from the generating-function identity by analytic continuation/Cauchy coefficients, and is stated with the required compact-set restriction.

The remaining standard tools, with their actual hypotheses, are:

- The spectral theorem for bounded self-adjoint operators on complex L2. A real spectral value lambda makes |1+i lambda|>=1, so the resolvent exists without a small-norm condition. This is not used to define its action on distributions without proof; PROOF.md constructs that extension explicitly.
- Sobolev embedding and spherical harmonic approximation on the compact smooth sphere. A finite-order distribution belongs to some H^-s; smoothing maps H^-s into every H^m, allowing the stated quadratic-form and inverse-identity limits.
- Continuous bilinear pairings of holomorphic Banach-space-valued maps. PROOF.md supplies the endpoint-kernel bound and a local power-series justification, including the absence of unintended complex conjugation.
- The direct exterior sound-soft problem for a smooth ball and its uniqueness under Sommerfeld radiation. This is direct well-posedness, not inverse uniqueness. Each harmonic incident component has the explicitly supplied separated outgoing solution, from which the physical far-field eigenvalues are computed one degree at a time.

No matrix numerical test, finite spectral truncation, interval certificate, Lean theorem, new native verification, arbitrary physical realization theorem, or M86 result is a dependency. No novelty claim is made. The source-input hash and author-side verification status are recorded separately in SOURCE_BINDING.json; that record is provenance, not a proof premise.

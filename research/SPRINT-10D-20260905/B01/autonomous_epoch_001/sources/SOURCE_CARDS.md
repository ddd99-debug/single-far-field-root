# Primary-source grounding for the new momentum-transfer test

The theorem-search service was queried for the original fixed-incidence question, momentum transfer, continuous data symmetries, and the sound-soft domain derivative. Its returned partial results concerned polyhedral, screen, Neumann, elastic, or layered-medium problems and did not supply the proposed monotonicity claim. No such result is used as a theorem here.

## Kirsch 1993

- Title: Andreas Kirsch, *The domain derivative and two applications in inverse scattering theory*, Inverse Problems 9 (1993), 81–96.
- `paper_id=Kirsch1993_DomainDerivative`
- `theorem_id=Theorem 2.1`
- `arXiv_id=not applicable`
- DOI: `10.1088/0266-5611/9/1/005`
- Primary university-hosted paper: https://www.sam.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf
- Local PDF: `Kirsch1993.pdf`; extracted text: `Kirsch1993.txt`.
- PDF SHA256: `626e3d69b0ce94f6a7f8d0584d29c048a16994e642444cfb721ea7303cd48e34`.

Complete result in the setting used here: For a C2 boundary Gamma of a bounded connected obstacle in R^N, N=2 or 3, with the exterior scattering problem well posed, fix k>0 and the incident plane exp(ik x dot d). For a C2 real boundary displacement field a, the derivative of its sound-soft far-field pattern under Gamma_epsilon={x+epsilon a(x):x in Gamma} exists uniformly in observation direction. It is the far field of the outgoing exterior Helmholtz solution v whose Dirichlet boundary value is -(a dot nu) partial_nu U, where U is the baseline total field and nu points out of the obstacle.

Context check: the paper's F maps obstacle boundaries to a single far-field pattern at fixed incidence; it is not the all-incidence far-field operator. Its derivative differentiates the geometry while keeping the incident plane unchanged. Our sphere and nearby radial graphs are connected analytic obstacles with connected exteriors, and their velocity h nu is smooth, so they meet the hypotheses. The far-field normalization may multiply every pattern by a fixed nonzero constant, which preserves the sign and equality of our quadratic functional after the corresponding common positive factor.

The entire proof of Theorem 2.1, printed pages 83–87, was read. Its fixed-annulus outgoing Dirichlet-to-Neumann formulation, coercive-plus-compact inversion, and pullback by a small diffeomorphism provide the useful technique. The new proof supplies that argument explicitly for its finite-parameter radial family and proves an O(epsilon^2) boundary-residual estimate. The external theorem is grounding, not a replacement for the new quantitative certificate.

Scope diagnosis: domain differentiability and injectivity of a shape derivative supply no global inclusion monotonicity or full uniqueness theorem. The paper itself distinguishes local derivative information from global inverse uniqueness. No new result on arbitrary obstacle pairs is inferred from it.

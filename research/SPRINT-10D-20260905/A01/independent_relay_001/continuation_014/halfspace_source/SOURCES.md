# Public primary sources actually consulted

Access date: 2026-09-09. The proof uses elementary identities from the NIST Digital Library of Mathematical Functions. The exact entries and their derivation notes were opened and read; search snippets were not substituted for their statements. DLMF reported version 1.2.7, release date 2026-06-15. No claim about priority or novelty of the classical sphere-scattering formula is made.

## Dependencies retained in the proof

1. [DLMF 10.53.1, spherical j_n power series](https://dlmf.nist.gov/10.53.E1). This is the convergent series used to bound j_l(q), and later to show that only finitely many l have j_l(kR)=0 at a fixed positive argument. The section's note derives the series from the ordinary Bessel power series and the spherical definitions. No large-order uniformity premise is needed.
2. [DLMF 10.49.1, finite coefficients](https://dlmf.nist.gov/10.49.E1) and [10.49.6, exact outgoing finite expansion](https://dlmf.nist.gov/10.49.E6). These are the inputs to the explicit upper bound on h_l and the uniform outgoing estimate. The section explains exactness by termination of the half-integer Hankel expansion.
3. [DLMF 10.49.17, positive coefficients](https://dlmf.nist.gov/10.49.E17) and [10.49.18, sum of squares](https://dlmf.nist.gov/10.49.E18). For real positive argument this finite identity gives an all-l lower bound for |h_l| from its final term. The accompanying note identifies its derivation from the ordinary Bessel modulus expansion and spherical definitions. This replaces the initially considered large-order asymptotic lower bound.
4. [DLMF 10.60.7, Rayleigh plane-wave expansion](https://dlmf.nist.gov/10.60.E7). This supplies the exact boundary cancellation on the sphere. We retain the exp(ik c_3) translation factor, so the global incident coefficient stays one.
5. [DLMF 10.49.2, finite trigonometric formula for j_n](https://dlmf.nist.gov/10.49.E2). This gives O(1/r) for each fixed regular spherical wave in the whole-sphere obstruction. Equivalent fixed-order asymptotics appear in [DLMF 10.52.3](https://dlmf.nist.gov/10.52.E3).

## Consulted but not required by the final argument

* [DLMF 10.19.1-2](https://dlmf.nist.gov/10.19): large-order Bessel/Hankel forms, with fixed nonzero argument. These were read during the first convergence approach, then replaced by exact finite inequalities in the proof.
* [DLMF 10.47](https://dlmf.nist.gov/10.47): definitions of spherical functions in terms of half-integer Bessel functions.
* [DLMF 10.50.1](https://dlmf.nist.gov/10.50.E1): Wronskian identity proving that j_l and y_l do not share real positive zeros. The final positive-modulus bound already proves the needed nonvanishing.

## Standard PDE facts explicitly instantiated

The packet states and instantiates: uniqueness of an entire outgoing Helmholtz solution, analytic unique continuation for constant-coefficient Helmholtz on a connected open set, interior elliptic regularity/derivative estimates, the exterior Green representation for smooth sound-soft scattering, and spherical harmonic expansion of a solution regular at the center of a ball. These are standard theorem dependencies, not claimed new theorems. Short proofs or the decisive argument are provided where needed in PROOF.md. The angular spectrum formula is derived directly by Fourier transform and limiting absorption, including source-distribution bounds and grazing control; no unexamined angular-spectrum theorem is invoked.

## Retrieval provenance limits

The helper read only ORIGINAL_PROBLEM.md, INITIAL_RESEARCH_STATE.md, the local RH skill, and the public entries above, besides its own fresh files. It did not retrieve prior route evaluations or another lane's outputs. A controller message later noted that the multiplicity obstruction had already appeared in earlier A work; this packet presents it only as a freshly derived boundary comparison, with no novelty claim. No native verifier output or Lean certificate exists for this helper execution.

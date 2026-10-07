# Verification of the exact factorial decomposition

Terminal verdict: **PROVED**, restricted to the six-point auxiliary theorem supplied for run `20260908T191515Z_c0d6ca07f94e`.
Native verification verdict: `correct`.

RH_MODE = AUDIT_RH. Mathematical roles used gpt-6-astra with ultra reasoning. Allowed history was the current submitted statement/proof packet and local verification infrastructure. No earlier verdict, author-side acceptance, finite diagnostic probe or model consensus was used as mathematical evidence.

## Statement and hypotheses

The verified target is the user's six numbered assertions about the actual infinite first-order solution at k=1, d=e_z and the first two positive j_1 roots a,b. The complete statement and all submitted appendices remain in [prompt.md](prompt.md). The fixed root intervals, xi=a/b, beta=b²/a, nonzero kappa_R, complete HS=q system, and specified finite comparison conventions were retained. Membership in A_s is the stated existential factorial bound for each defined sequence; no uniformity over arbitrary cutoff choices is added.

## Carrying dependencies

The complete first-order proof was reconstructed independently, including the two parity residual constants, the original j=0,1 boundary rows, bounded S, entire angular fields, outgoing identification and global pole conditions. The finite certificate was replayed with the authorized installed interpreter and existing python-flint at 768 bits. Both 64 by 64 Acb inverses, all 128 inverse row bounds below 1000, the root enclosures, nonzero finite denominators, and exact tail constants passed with exit code zero. The fresh certificate agrees with the supplied JSON.

The finite-to-infinite bridge was checked separately: all tail rows j>=130 and the two omitted finite-to-tail entries are bounded by 30·130·H_128* < 10^-200; multiplying by the block-diagonal inverse bound gives a perturbation norm <10^-197. The Neumann series therefore establishes the full inverse on ell-infinity, with norm <2000. A finite inverse alone was not treated as an infinite proof.

The actual Y asymptotic, including its phase and positive constant, follows from the exact forcing quotient and the factorially smaller S-q tail bound. The physical shape derivative and the fixed-collar C^m far-field bridge were also checked. Detailed records, supplied source, fresh certificate and complete logs are in [dependency_first_order](dependency_first_order/).

The appended Taylor/Fredholm argument, isolated smoothly divisible central outgoing range, weighted current, full real phase kernel and homogeneous invariance, artificial nonrange forcing, auxiliary Herglotz family, actual C/J/G reduction and carrier estimates were checked within their explicit scopes. The exact rational angular replay passed degrees 3–64, derivative-Legendre norms 1–64 and Gram minors 3,3,8. Detailed checks and replay artifacts are in [dependency_quadratic](dependency_quadratic/).

## Six-point assessment

| Assertion | Independently checked deduction |
| --- | --- |
| 1: factorial decomposition | The three entries per row of H-I form A_2 sequences. Bounded S first gives S-q in A_2 and S in A_1; the same exact row identity then gives S-q in A_3. Comparing the real forcing quotient gives q-S^0 in A_3. Fixed shifts and exact transfer yield every stated A_1/A_3 membership and the standing parity. |
| 2: linear radial transforms | The Wronskian signs, g-g^0 formula, polynomial radial bounds and B parity-tail closure give A_3 differences. J smoothing is coefficientwise only in its specified basis. |
| 3: radiation component | rho_l Y_l has the stated three-double-factorial asymptotic. At iT its leading phase is uniformly -i. The positive sum with x=b³T/4 has logarithm 3x^(1/3)+o(T^(1/3)); all-index Legendre bounds and uniformly small tail errors prevent cancellation. The limit is exactly 3b/4^(1/3), and spherical-harmonic uniqueness proves nonpolynomiality. |
| 4: quadratic load | The actual m=1 imaginary quotient gives Q_R with the stated signs. Direct expansion produces all twelve terms. Real comparison multipliers and parity-preserving B give odd q_R^0. No A_3 estimate is assigned to products with standing carriers. |
| 5: output transfer | Exponential type and weighted projection give q_R,l in A_1. The exact real transfer difference is A_4, hence its product with the completed output coefficient is A_5. Adding an order-1/5 function preserves the existence of an order-1/2 global bound in both directions. |
| 6: Borel remainder | Absolute Legendre coefficient bounds preserve A_3 in Taylor coefficients. Multiplication by n! gives A_2 and the stated punctured-plane Borel bound. Uniform absolute convergence on every circle justifies coefficient extraction. Nonpolynomial R_rad implies an essential singularity at zero. |

## References and corrected exposition

The prescribed arXiv theorem searches were performed first; their returned results did not match these exact references. Primary-source web checks then established the applicable formulas and assumptions.

The spherical factorial coefficients, initial values and outgoing convention match [DLMF 10.49](https://dlmf.nist.gov/10.49); the exact sign and derivative multipliers match [DLMF 10.50.1](https://dlmf.nist.gov/10.50.E1) and [10.51](https://dlmf.nist.gov/10.51). The spherical-angle Condon–Shortley convention is the Ferrers formula in [DLMF 14.7.8](https://dlmf.nist.gov/14.7.E8). Positive real radii and integer degree assumptions are satisfied; complex-radius modulus identities were not substituted.

[Kirsch, Theorem 2.1 and its proof, printed pp. 83–87](https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf) supports the real C² shape derivative with outgoing boundary trace minus normal speed times the base normal derivative. The supplied linearity and fixed-sphere argument supplies the required incident perturbation and smooth far-field topology. The downloaded primary PDF and access metadata are retained in the first-order dependency folder.

The frozen abbreviated product text omits E_(l-2)^0/E_l^2 in one full-polynomial ratio. The supplied uniform summation supplement explicitly restores this factor and proves all-index error bounds, so this is a corrected exposition issue with no remaining proof gap. In equation (27), the removed l=1 channel is P_1'=1, a constant in t; this indexing wording does not alter the identity.

## Errors, gaps and scope

Critical errors: none. Unresolved gaps in the six-point theorem: none.
First unproved or false line within the verified theorem and its carrying proof: none identified.

The first open arrow beyond this theorem is: the completed actual output-defect combination (27), retaining all terms (24), to a lower-growth bound that violates the necessary order-1/2 condition. The verified radiation component does not discharge that arrow.

No actual second-order nonrange theorem, nonlinear equal-data family, pure-plane endpoint, unrestricted uniqueness result or original same-data pair follows. The original inverse-obstacle question remains unresolved. Central-block sufficiency remains restricted to the stated smoothly divisible class.

## Reproducibility and artifacts

Run the recorded sources using only:
`C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe`.

For the first-order replay, execute `dependency_first_order/certify_complex_dipole.py --output <fresh-path-inside-this-workspace>`. The preserved logs and replay metadata record the actual invocation and source bindings. For angular checks, execute `dependency_quadratic/replay_angular.py` as documented there; it records complete stdout/stderr and exact source hashes.

[SEQUENTIAL_AUDIT.md](SEQUENTIAL_AUDIT.md) and [MEMORY_SNAPSHOT.json](MEMORY_SNAPSHOT.json) preserve the detailed statement/reference checks. [verification.json](verification.json) is the required native report. [STATE_DELTA.json](STATE_DELTA.json) records this scoped result without canonical mutations, and [DEPENDENCY_GRAPH.mmd](DEPENDENCY_GRAPH.mmd) records its dependencies. CHECKSUMS.sha256 covers the stable run artifacts; the actively written runtime log.md is deliberately excluded.

No packages, runtimes or environments were installed or changed. No branch, canonical control file, other device, publication, merge or Goal status was modified.

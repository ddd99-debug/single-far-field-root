# Sources and provenance

## Inherited project evidence, retained as author candidates

- `sources/v032_RESULT_original.md`, `sources/v032_HANDOFF_original.md`: exact round19 continuous-adjoint boundary and saved row test bounds.
- `sources/v031_RESULT_original.md`: exact stationary Schur identity, finite candidate interpretation, and remaining physical errors.
- `sources/v024_RESULT_original.md`: actual current field, filled radial-data domains, and same-phase derivative with moving output.
- `inputs/same_phase_parent.json`: complete round11 raw, not only scalar extracts.
- `inputs/true_endpoint_original.json`, `inputs/uniform_geometry_original.json`: exact original endpoint and entire-domain records; their hashes are cross-checked in the round11 raw.
- `inputs/coupled_parent.json`, `inputs/abel_high_parent.json`: complete local round16/17 raw; normalization is x+c*y and is not substituted with the remote alpha*X+c*Y variant.
- `inputs/continuous_adjoint_parent.json`: all259 test-row bounds and original finite-input provenance.
- `sources/GOAL20_original_contract.md`: original user 20-reply contract.

All exact byte identities are in `INPUT_FILES.json`. The complete predecessor ZIP remains
available in the final archive under `parents/`. None of these references is a claim that
the inherited PDE chain has received an independent audit.

## External primary sources consulted in this round

1. NIST Digital Library of Mathematical Functions, §10.49 (especially 10.49.1, 10.49.6,
   and 10.49.17–18). Exact spherical Hankel formulas and the real modulus-square identity.
   https://dlmf.nist.gov/10.49
2. NIST DLMF §14.7(iv), 14.7.19. Legendre generating function.
   https://dlmf.nist.gov/14.7

No external result is used as a black-box physical uniqueness/construction theorem.
The contour homotopy, full two-sided aliasing estimate and operator-norm bounds used
here are proved explicitly in RESULT. The exact finite regressions are not substitutes
for these proofs.

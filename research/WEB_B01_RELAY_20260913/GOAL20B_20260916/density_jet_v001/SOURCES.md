# Sources and claim boundary

## Frozen repository inputs

Repository: `ddd99-debug/single-far-field-root`.
Input commit: `bdc5b66b35475e3b9ff58c4ebe64ab176985a286`.
All paths below are under `research/WEB_B01_RELAY_20260913/`.
Exact hashes and byte lengths of all direct inputs are in `INPUT_FILES.json`.

- **[S33]** `WEB-B01-R026/v033_goal20_final_continuous_checkpoint/RESULT.md`, HANDOFF, README_REPLAY and INPUT_FILES.
  Current original route, unchanged endpoint and the unaccepted physical node/Schur errors. Git blob for RESULT:
  `14022a5f6821b87311e1b939b3e63ba5fd9cd936`, checked against the actual mounted bytes after the fixed-commit read.
- **[S24]** `WEB-B01-R026/v024_goal20_same_phase_fredholm/RESULT.md`, especially section 2, and the original
  `same_phase_parent.json` retained inside [S33]. The full complex-rotation density/domain, surface bounds and
  double/adjoint-layer kernel bound are inherited. Original RESULT Git blob:
  `c8521ae85725f386ec4c5a3daf0dc503f88f4fd1`.
- **[S30]** `WEB-B01-R026/v030_goal20_abel_normalized_high_block/RESULT.md`, sections 2 and 4, plus its raw retained as
  [S33]/inputs/abel_high_parent.json. Used for the all-mode angular norm and actual geometric factor, not for a new full inverse.
- **[S31]** `WEB-B01-R026/v031_goal20_schur_feedback/RESULT.md`, feedback256/schur_inverse.txt, schur_X.txt, schur_Y.txt
  and check256/finite_feedback_certificate.json. The old finite arrays are exact test data only. No physical-array identification
  is presumed. The same source particular/outgoing shear and full physical amplitude convention are retained.

The new recovery receipt was actually read at the frozen commit:
`RECOVERY_GOAL20_20260916_v002/READINESS.json`. Its file-completeness statements are transport facts, not new mathematical audits.
No full-archive verification was rerun.

The alternate `WEB-B01-R026/v033_goal20_continuous_tail_closeout/RESULT.md` was read for a method comparison.
Its numerical tail constants are **not used** in this increment. No equivalence with that alternate implementation is claimed.
The active parent remains the original [S33].

## External primary references

**[EXT1]** C. Pérez-Arancibia, C. Turc, L. Faria, *Planewave Density Interpolation Methods for 3D Helmholtz Boundary Integral
Equations*, SIAM Journal on Scientific Computing 41(4), A2088–A2116 (2019), DOI 10.1137/19M1239866.
Publisher abstract/bibliographic record consulted 2026-09-16:
https://epubs.siam.org/doi/10.1137/19M1239866
The abstract supports the background principle of Green-identity regularization using Helmholtz density interpolation.
No unexamined numerical theorem or error constant from this paper is used. RESULT sections 2–4 derive the exact identities,
complex-geometry bounds and this problem's row estimates directly. The method itself is not claimed as new.

**[EXT2]** NIST DLMF 10.54, spherical Bessel integral representations:
https://dlmf.nist.gov/10.54
Used to check the spherical-integral normalization. The full-plane-wave spherical moments and the first jets used here
are derived directly in RESULT; no physical admissible incident wave is replaced.

**[EXT3]** NIST DLMF 10.49, spherical Hankel finite forms and modulus-square identities:
https://dlmf.nist.gov/10.49
This is also an explicit source in [S24]/[S30]. The finite normalized coefficients and derivative bound for all modes
are derived in RESULT 4.3. The outgoing imaginary part is never set to zero.

## Review status

Every new general estimate is an author proof; the numerical program verifies its instantiated rational inequalities.
The regression program checks finite algebra and implementation conventions only.
`INDEPENDENT_AUDIT=NOT_RUN`, `LOCAL_RH_ACTION=NONE`, and all parent candidates keep their original status.
No global novelty or original-terminal claim is made.

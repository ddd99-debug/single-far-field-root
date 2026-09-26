# R2 complete v2 packet: physics review addendum

RH_MODE=RETHLAS_ONLY. NONAUTHOR PHYSICS REVIEW. Same exposure and model declarations as R2_REVIEW_v1.md. No verifier service was called.

## Binding and complete reread

Both v2 files were read in full, not only by diff. Hashes were checked before and after the review:

- `phase_079/tasks/R2/STATEMENT_v2.md`: `becc0ec654d84869a4a3bbb175d0e36549da6252a060a8992478cc52e4baf1fc`.
- `phase_079/tasks/R2/PROOF_v2.md`: `769ccb3a9439ac12e6e382952fae2dd7489a18416e41892a8fbe34d0ca8881a9`.

The full independent reconstruction and carrying-dependency assessment in R2_REVIEW_v1.md remain applicable. The frozen v1 files and v1 report are preserved. R2_v1_to_v2_line_diff.json records the actual changed lines. Apart from version labels and terminal whitespace, the proof changes are the two clarifications below. The statement's mathematical content is unchanged.

## Clarifications checked independently

1. **Joint analyticity.** After proving reciprocity, H_j is smooth on G_j times G_j, including its diagonal. It solves the homogeneous Helmholtz equation in each variable. Therefore (Delta_x+Delta_z+2k^2)H_j=0 on this six-dimensional open product. The harmonic lift exp(sqrt(2)kt)H_j is harmonic in seven dimensions, proving its real analyticity. Reciprocity itself needs only prior smoothness and Green identities, so there is no circular use of joint analyticity. Restriction to x=z proves the asserted real analyticity of R_j. This is a valid direct elaboration of the v1 regularity step.

2. **Local H1 layer regularity before physical uniqueness.** For a unit-sphere density with harmonic coefficient g_lm, the static layer has trace coefficient g_lm/(2l+1), interior harmonic radial factor r^l, and exterior factor r^(-l-1). The interior and bounded-exterior Dirichlet energies are bounded by constants times (l+1)|g_lm|^2/(2l+1)^2. Summing over l,m is bounded by the L2 density norm squared. The l=0 bounded-region L2 contribution is also bounded. Thus the static layer is locally H1 on both sides and across the sphere, with a common trace. The Helmholtz-minus-static and background kernels have bounded first derivatives locally; their contributions satisfy the same weaker H1 requirement directly. This validates use of zero weak Dirichlet trace and the fixed-domain physical uniqueness theorem. Subsequent smooth physical boundary regularity and the zero interior field still identify the actual sphere density.

These additions make two previously implicit regularity justifications explicit. They do not change any hypothesis, source, incidence, observation, operator remainder, or scope. No new mathematical gap was found.

## Calibration artifact issue resolved

The previously absent noncarrying calibration files now exist:

- `phase_079/tasks/R2/calibrate_constants.py`, SHA-256 `80ff370746339a8f42e7f204d0fc9865347f60815d2e5c29a3acb90e93055313`.
- `phase_079/tasks/R2/calibration_raw.json`, SHA-256 `3fefd37b7ea649f87627a18362c82f473636ae421885020e1131200f8be612e0`.

I read the entire script and independently executed it with the installed permitted interpreter. Exit code was 0; line-by-line comparison with the author's raw JSON found zero differences. The reviewer rerun is R2_calibration_rerun.json and the exact source copy is R2_calibration_source.py. This checks reproducibility of the recorded finite-mode floating calculation only. It supplies neither an exact certificate nor a proof of a hypothetical ambiguous pair. In particular the near-wall real Robin values show visible degree dependence; the proof's wall limit is for the imaginary part and does not rely on convergence of those numerical real values.

Reproduction command, from the generation workspace:

    C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe results/c018_original/C018_NATIVE_LEAD_001/phase_079/reviews/PHYSICS/R2_calibration_source.py

## Review conclusion and original limitation

No unsupported implication was found in the complete frozen v2 scoped theorem. The v2 statement and proof are suitable for the separate independent verification gate. There is no reviewer-authored replacement theorem or substantive repair being silently accepted.

The original first open implication remains: use separation after an added common physical ball to exclude an equal-data pair before that ball was added, at the unchanged original background. The scoped proof explicitly does not establish this implication. Original status remains UNRESOLVED.

Terminal verdict: CHECKPOINT

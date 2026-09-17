# Replaying GOAL20B round17: phase_forcing_lift_v001

## What this replay does and does not certify

It checks a new exact 259×512 forcing-response kernel T, its residual relative to explicitly selected ORIGINAL finite arrays, and the bound for T applied to the inherited COMPLETE PHYSICAL forcing r and r_f. It retains the exact continuous remainder

    E_phi = Wfin^-1 Rhat Pi(B-YD) - T P_M D.

The extracted physical matrix-feedback component is below0.025920. This is NOT the whole phase feedback. The coarse complete-remainder calculation fails its allocation; that `false` is a required, preserved output. No full physical Schur inverse or nonlinear zero is certified.

T and K in inputs/ are the exact frozen dyadic objects. K is an inverse proposal for a512×512 SAVED ARRAY, not the physical D inverse. Verification does not require re-running the floating proposal generator.

## Inputs and software

Python3.11+ and NumPy are required. The recorded run used NumPy2.3.5. All acceptance matrix operations use object arrays containing Python arbitrary-precision integers; no floating-point bound is accepted. `Fraction` and integer square roots supply rational/scalar inclusion.

INPUT_FILES.json identifies every direct source and exact hash. The three older M/Rhat/Y files must exist at their original restored repository paths under the inherited commit bdc5b66b35475e3b9ff58c4ebe64ab176985a286. This commit is not represented as a new remote HEAD read. Seven direct predecessor data/proof files are carried byte-for-byte under inputs/ or sources/ with original path mappings.

No old ZIP is nested. No missing byte source is replaced by a hash-only placeholder. Parent PDE assertions retain author-premise status; this is not an independent audit.

## Finite foreground replay

From a repository root containing the declared originals, select a new, empty writable output directory:

```sh
python research/WEB_B01_RELAY_20260913/GOAL20B_20260916/phase_forcing_lift_v001/code/replay.py --web-root research/WEB_B01_RELAY_20260913 --out ../goal20b17-phase-response-replay
```

The wrapper runs18 finite component commands and terminates. It has no watcher, network call, publisher, credential access, old research main or localRH operation. It refuses to overwrite populated stage directories.

For environments with a shorter foreground execution window, invoke the SAME output tree with `--phase prepare`, then `--phase inverse`, then `--phase response`, then `--phase finish`. Do not run the default all-phase invocation into the same populated tree. The recorded second verification used these four calls and captured all18 component exit codes.

The finish phase calculates the complete-remainder coarse bound. Its calculator exits successfully when the computation finishes, while its mathematical allocation result remains false. Do not reinterpret a zero process exit as a true feedback acceptance flag.

## Expected results

Authoritative quantities are the exact fractions and complete dyadic arrays, not these displays:

```text
FINITE_INVERSE_DEFECT 3.774484011933622728788105203989030733190821809120577E-14
FINITE_RESPONSE_RESIDUAL 5.172090342245029297105920536323200671957827494986140E-9
complete_physical_extracted_phase_component_upper 0.02591966311864763792637968257005151371812235904202850
complete_physical_extracted_phase_rhs_component_upper 8.845970970317364402984885685320283690149138706885015E-11
known_fees_stationary_plus_amplitude_plus_extracted_phase 0.4835123632189772392287130969076149111554493297629312
remaining_complete_phase_remainder_budget 0.5164876367810227607712869030923850888445506702370688
FULL_DUAL_REMAINDER_COARSE_BOUND 5696321320167.961928212184997671277895824695695486359
FULL_FEEDBACK_COARSE_BOUND 17348586957.69942859358951098356693480953059501840189
COARSE_PRODUCT_ALLOCATION_PASS False
EXACT_FINITE_CHECKS 493 PASS
```

The8 listed finite/component gates in the main certificate pass. The complete-remainder product allocation does not. Both statuses are retained.

## Complete numerical content

inputs/ contains every T/K coefficient. run1/ contains all selected interval blocks, all512×512 finite inverse-defect entries, all259×512 finite response residual entries, all259 row norms and physical forcing budgets, and the corrected full continuous test functions (inner0..383 and outer1..386) used for the failed coarse estimate.

All38 numerical files were computed twice and match byte-for-byte. Only one complete numerical copy is exported; replay logs and all second-copy hashes are retained. The first direct commands do not have fabricated subprocess exit records; the second component runs have captured zero exits, and the corresponding complete outputs match. REPLAY.json records these distinctions.

The optional `generate_proposal.py --web-root ... --out ...` produces floating proposals and exact dyadic quantizations into a fresh directory. It is not an acceptance checker. Its portable invocation reproduced the original proposal files in this runtime. Cross-platform floating proposal byte identity is not promised; the default verifier reads the supplied exact T/K bytes instead.

## Remaining mathematics

P_M is a continuous coefficient projection, not sampling. The small extracted term does not discard any mode: every omitted action remains in E_phi D^-1 r and E_phi D^-1 r_f. The inverse1.901 belongs only to the finite array; the physical high inverse and current physical state remain those of round16.

The next acceptance requires a sharper, frequency-correlated bound for the full remaining response. The finite5.173e-9 residual cannot be substituted for that bound. The physical geometry/source have not been updated, and F=0, all c_fin=0, nonlinear closure and the pure-plane-wave terminal remain unresolved.

## Export

WEB_GIT_PAYLOAD_V1 is used. Only the existing local sole publisher handles writes. This export is EXPORT_READY / PUBLISH_PENDING, with no new GitHub data commit or fixed-SHA readback claim.

# Replaying GOAL20B round11: inner_phase_continuous_v001

## Exact scope

This increment bounds the comparison centre's **continuous inner-realness phase on all259 original stationary trials J=[I;-X] and the original x_f**, against the inner rows of the ORIGINAL771-dimensional machine array. It includes a legal phase annulus, the complete functions and original source probes, node-position errors, directed integer FFT arithmetic, direct original-array comparison, and both complete Laurent alias tails.

It does not certify arbitrary infinite-high-input feedback, the remaining outer table-to-machine evaluation, a full physical Schur or DF inverse, a nonlinear zero, all c_fin=0, or the original pure-plane-wave terminal. The physical point P_* is unchanged and still has strictly nonzero complete outer trace. The explicit comparison geometry is not P_*.

## Declared inputs

INPUT_FILES.json contains24 entries with exact paths, sizes and SHA256. Fourteen old files are pinned to inherited restored commit
`bdc5b66b35475e3b9ff58c4ebe64ab176985a286`. This is an inherited input commit, not a newly read remote HEAD.
Ten immediate prior-export data/proof files are carried unchanged at their original paths, as listed in CARRIED_PRIOR_FILES.json.
There is no nested parent ZIP and no hash-only substitution for missing numerical content.

The checker binds X, x_f, Y, Rhat and all four L/B/C/A_high blocks to the original finite certificate; binds the inherited continuous test energies to the same X/Y/Rhat; and binds the preceding accumulated budget to the same arrays and rank-one output. It checks131840 exact rational original inner-array/block identities.

## Finite foreground commands

Python3.11 or newer, standard library only. From a repository root containing the declared bytes:

```sh
python research/WEB_B01_RELAY_20260913/GOAL20B_20260916/inner_phase_continuous_v001/code/replay.py --web-root research/WEB_B01_RELAY_20260913 --out ../goal20b11-inner-phase-replay
```

Use any fresh writable output directory. The wrapper executes finite component commands in the foreground, captures stdout/stderr and exit status, stops on a failed stage and exits. It has no watcher, network call, publisher, credential access, package installation, old research main, fitted density/field, old root iteration, or localRH operation.

Individual components can instead be invoked as follows; choose a single fresh output tree and do not run the wrapper into that populated tree:

```sh
python research/WEB_B01_RELAY_20260913/GOAL20B_20260916/inner_phase_continuous_v001/code/certify_inner_domain.py --web-root research/WEB_B01_RELAY_20260913 --out ../goal20b11-inner-phase-replay/domain
python research/WEB_B01_RELAY_20260913/GOAL20B_20260916/inner_phase_continuous_v001/code/certify_inner_nodes.py --web-root research/WEB_B01_RELAY_20260913 --bounds ../goal20b11-inner-phase-replay/domain/inner_domain_certificate.json --out ../goal20b11-inner-phase-replay/nodes_0000_0063 --start 0 --count 64
```

The remaining direct node blocks `(start,count)` are `(64,64),(128,64),(192,64),(256,32),(288,32),(320,32),(352,32),(384,32),(416,32),(448,32),(480,32),(512,1)`; names are `nodes_START_END` using four-digit labels. This covers0..512 exactly once. The other511 representative labels are supplied by the exact coefficient-Schwarz relation; the old file's reflection defects are recorded separately.

After the nodes, execute the nine Fourier blocks `(0,64),(64,64),(128,64),(192,64),(256,64),(320,64),(384,64),(448,64),(512,3)`:

```sh
python research/WEB_B01_RELAY_20260913/GOAL20B_20260916/inner_phase_continuous_v001/code/certify_inner_fourier.py --web-root research/WEB_B01_RELAY_20260913 --bounds ../goal20b11-inner-phase-replay/domain/inner_domain_certificate.json --nodes-root ../goal20b11-inner-phase-replay --out ../goal20b11-inner-phase-replay/fourier_000_063 --start 0 --count 64
python research/WEB_B01_RELAY_20260913/GOAL20B_20260916/inner_phase_continuous_v001/code/assemble_inner_acceptance.py --web-root research/WEB_B01_RELAY_20260913 --bounds ../goal20b11-inner-phase-replay/domain/inner_domain_certificate.json --nodes-root ../goal20b11-inner-phase-replay --fourier-root ../goal20b11-inner-phase-replay --out ../goal20b11-inner-phase-replay/acceptance
python research/WEB_B01_RELAY_20260913/GOAL20B_20260916/inner_phase_continuous_v001/code/verify_identities.py --out ../goal20b11-inner-phase-replay/identities
```

For the omitted Fourier commands change `--start`, `--count`, and the three-digit inclusive output directory name to the listed block. The wrapper performs that exact list automatically.

## Expected complete outputs

Exact fractions and directed integer rectangles are authoritative, not the displayed decimal strings.

```text
new_inner_phase_channel_before_rankone 1.73116988089525651140571128341981208476421383525E-12
new_inner_phase_channel_after_rankone 2.44819976762322448752339984749102183782154394200E-12
known_connected_channels_after_rankone 0.457592696850698523097023452501034342654725050613
new_stationary_inner_rhs_after_rankone 1.74467448086746645644631292203829387521755803976E-28
maximum_original_saved_w_error 9.92430871602677376041859863520696463335246422821E-34
maximum_original_saved_r_error 5.77245630204256389544458144515895715663328983994E-34
EXACT_ORIGINAL_ARRAY_ENTRY_IDENTITIES 131840
STRICT_GATES 5
EXACT_FINITE_CHECKS 2540 PASS
```

The domain stage has9 additional listed scalar gates. All direct node domain/tail checks must also succeed. General infinite-tail/PDE statements follow from RESULT and the declared author-candidate inputs, not from the number of implementation checks.

## Full content and actual repetition

The exported run1 contains every one of the513 direct node records, all515 complex basis rectangles per label, the nine full Fourier outputs, all original machine comparisons, complete mode/domain/alias bounds, and all259 centre/RHS budgets. The FFT processes all1024 frequencies; only the tested0..255 coefficient range is exported. Neither the negative-frequency alias sum nor physical infinite unknowns are set to zero.

The domain, all nine FFT outputs and final acceptance were actually computed twice and their11 JSONs are byte-identical. The second FFT deliberately reads the same complete first-run node records. Labels0,64,128,192,256,320,384,448,512 were separately re-evaluated directly; their entire node records and515 values agree exactly. This is513 direct labels plus9 direct replays, not two complete513-node computations.

The final integer-only regression was run twice separately; both outputs agree. Its earlier4-point reference used exactly representable small complex integers in the host complex type; the final source uses integer pairs throughout, and the final two runs are the exported regression evidence.

Both sets of actual logs and exit codes are retained. The first Fourier stderr includes external timing instrumentation and is NOT claimed identical to replay stderr. Numeric JSON equality and each captured exit status are separate facts. REPLAY.json records the exact comparisons and identifies one full numeric copy; omitted identical duplicates are not a replacement for missing numerical content.

The new full wrapper has been syntax/--help checked. Its individually executed component programs, not an asserted second full-wrapper invocation, produced the recorded research evidence. Final delivered code hashes are included; they are not mislabelled as a historical code snapshot captured before every old component run.

## Remaining mathematics and export

The new `<2.449e-12` channel and updated known `<0.457593` budget are NOT the total Schur error. Outer table-to-machine evaluation and continuous primal/dual/high-RHS feedback remain. Fixed-trial amplitude and inner evaluation do not delete the amplitude/inner action of arbitrary high inputs in `s_dual D^-1 r`. The prior RHS allocation remains unmet; this is not a verified Newton step.

All checks are same-author checks, not an independent PDE audit. No physical update or terminal construction is certified.
The ZIP follows WEB_GIT_PAYLOAD_V1. Only the existing user-authorized local publisher writes to GitHub; EXPORT_READY/PUBLISH_PENDING is not a data commit or fixed-SHA readback.

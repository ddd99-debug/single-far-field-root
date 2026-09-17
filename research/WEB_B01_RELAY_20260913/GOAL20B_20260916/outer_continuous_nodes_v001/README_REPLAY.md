# Replaying GOAL20B round06: outer_continuous_nodes_v001

## Exact acceptance scope

This increment bounds **one continuous exterior evaluation channel for the fixed 259 trial fields** at the exact projected root of the old192 background with saved source parameters. It does not certify the actual physical endpoint's full Schur matrix, the true-root/source transfer to this comparison root, an infinite-input sampling operator, or a zero.

`RESULT.md` defines A_g and A_tab. A_tab uses stored scalar background data but exact trial functions, exact original physical constants, and exact unit-root Fourier weights. It is deliberately NOT identified with the old 771-dimensional machine array.

The wider A_10.7 root is proved to be the same explicit Bg projected root as in round05. No wider domain is assigned to the physical true root h_*.

## Dependencies

Python 3.11 or newer; standard library only. `INPUT_FILES.json` and `ROW_INPUT_FILES.json` list 15 exact direct dependencies with size and SHA-256. Old files are pinned to `bdc5b66b35475e3b9ff58c4ebe64ab176985a286`. Four prior-export direct dependencies are carried unchanged at their original repository paths because their local publication receipts were not read in this reply. See `CARRIED_PRIOR_FILES.json`.

The old192 coefficients, node files, Rhat/X/Y/xf and the parent finite-array hashes are checked before acceptance. No matrices are reinverted, no source or density is fitted, and no previous research main is invoked. The imported round01 helper supplies only exact parsing and scalar primitives.

## Full finite replay

From the repository root, with all declared existing old dependencies available:

```sh
python research/WEB_B01_RELAY_20260913/GOAL20B_20260916/outer_continuous_nodes_v001/code/replay.py --web-root research/WEB_B01_RELAY_20260913 --out /tmp/goal20b-outer-node-replay
```

Replace `/tmp/...` with any writable new or empty output directory. The wrapper runs finite synchronous child computations and exits. It starts no service, watcher, publication process, local model or RH. It records actual child exit codes. `REPLAY_RUN.json` is written only after all stages complete.

The direct stage evaluates 15 finite blocks covering labels0..512. All1024 labels are then assembled by exact Schwarz symmetry with the stored reflection discrepancies included. Do not claim that513 direct evaluations are1024 independent evaluations.

To replay only the new row and quadrature calculations from the archived direct node certificates:

```sh
python research/WEB_B01_RELAY_20260913/GOAL20B_20260916/outer_continuous_nodes_v001/code/merge_reflected_nodes.py --web-root research/WEB_B01_RELAY_20260913 --blocks research/WEB_B01_RELAY_20260913/GOAL20B_20260916/outer_continuous_nodes_v001/run1/direct_blocks --out /tmp/goal20b-r06-post/assembled
python research/WEB_B01_RELAY_20260913/GOAL20B_20260916/outer_continuous_nodes_v001/code/certify_node_data_channel.py --web-root research/WEB_B01_RELAY_20260913 --nodes /tmp/goal20b-r06-post/assembled/all_outer_nodes.json --out /tmp/goal20b-r06-post/row
python research/WEB_B01_RELAY_20260913/GOAL20B_20260916/outer_continuous_nodes_v001/code/certify_finite_outer_quadrature.py --web-root research/WEB_B01_RELAY_20260913 --row-certificate /tmp/goal20b-r06-post/row/node_data_channel.json --out /tmp/goal20b-r06-post/quad
python research/WEB_B01_RELAY_20260913/GOAL20B_20260916/outer_continuous_nodes_v001/code/verify_node_identities.py --out /tmp/goal20b-r06-post/identities
```

Each generated output directory must be new/empty. The direct numerical commands used in this conversation were executed as separate bounded foreground stages; the new convenience wrapper was syntax/help checked, not used to claim an additional all-node replay.

## Final archived outputs and expected displays

- `run1/direct_blocks/`: all15 accepted direct certificates, including complete exponential/radial tails.
- `run1/assembled_final/all_outer_nodes.json`: all1024 node/root/data enclosures, including reflection defects.
- `run1/row_accepted/node_data_channel.json`: all259 exact row bounds, all256 trial-mode bounds and the source/position terms.
- `run1/quad_complete/finite_outer_quadrature.json`: complete root extension, phase annulus, two-sided aliasing, RHS and trial-tail evidence.
- `run1/identities/identity_checks.json`:2715 finite exact regression checks; not a PDE proof.

Final exact fractions/interval integer endpoints, not shortened displays, are authoritative:

```text
root_w_error_upper 9.46445998910932753755E-33
root_radius_error_upper 5.17612153446476219927E-33
sampled_background_data_channel_upper 0.00702066929426937992263
sampled_node_position_channel_upper 2.03341861718193816011E-10
whole_continuous_outer_finite_trial_quadrature_error 2.72680825489347318562E-8
root_and_table_and_quadrature_channel_upper 0.00702069676569379057556
complete_stationary_outer_rhs_node_and_quadrature_channel 1.32086680587051701190E-12
```

## Recorded author replay, not independent review

`REPLAY.json` records the actual evidence. All513 direct labels were evaluated once. Eight specified labels were directly reevaluated, with every per-node interval field equal. The four final aggregation/row/quadrature/regression JSONs and their stdout/stderr were computed twice and byte-compared. The second aggregation reuses the original direct blocks; this is not a second full513-node calculation. The inherited PDE chain was not independently audited.

## Required scope distinctions

The upper bounds on stored background data are not lower bounds proving those data are actually wrong by that amount. Entire Hankel functions, outgoing imaginary parts, auxiliary radial and exponential tails are retained. Coefficient Schwarz reflection is not ordinary pointwise conjugation at complex angles.

The fixed-trial quadrature theorem does not extend the1024-point rule to all infinite high inputs. The physical amplitude row is unchanged, not silently sampled on the exterior phase nodes. The previous cumulative0.232 channel and this0.007025 channel still have the unclosed physical-root/source bridge between them; neither closes full feedback or the complete Schur.

Publication remains `EXPORT_READY/PUBLISH_PENDING`. Only the already-authorized local publisher writes to GitHub; no publisher or guessed publisher command is included.

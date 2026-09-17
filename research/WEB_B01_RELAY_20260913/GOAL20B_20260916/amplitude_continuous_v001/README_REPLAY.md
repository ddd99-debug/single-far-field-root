# Replaying GOAL20B round10: amplitude_continuous_v001

## Exact scope

This increment encloses the **continuous physical-Legendre36 amplitude row at the existing comparison centre**, acting on every original finite stationary trial J=[I;-X] and the original x_f, against the ORIGINAL771-dimensional saved machine amplitude row.
It includes exact Gaussian quadrature, all node/weight errors, whole-function evaluation and the direct difference to the saved row. The incoming plane wave and outgoing Hankel functions are not truncated into a different source model.

It is NOT a full continuous inner-phase or outer-machine evaluation certificate, an arbitrary-high-input amplitude feedback bound, a complete Schur inverse, nonlinear zero, or pure-plane-wave solution. The physical endpoint is not changed.

## Inputs

INPUT_FILES.json records the original paths, byte counts and SHA-256 values. Old GOAL20 arrays are pinned to bdc5b66b35475e3b9ff58c4ebe64ab176985a286. Three numerical predecessor outputs and two predecessor proof texts are carried unchanged because their publication receipts were not read here; see CARRIED_PRIOR_FILES.json. No previous ZIP is nested.

The checker identifies the old machine amplitude entries exactly with the last rows of feedback256's L and B, and binds X/x_f/Rhat to the original finite certificate. It does not use a newly fitted inverse or fabricate a machine-to-function identity.

## Executable finite replay

Python3.11 or newer, standard library only. From the repository root with declared input files present, use a fresh writable output directory:

```sh
python research/WEB_B01_RELAY_20260913/GOAL20B_20260916/amplitude_continuous_v001/code/replay.py --web-root research/WEB_B01_RELAY_20260913 --out ../goal20b10-amplitude-replay
```

This foreground entry point performs the domain proof, nine finite node blocks covering0..511, complete assembly/array comparison and finite identity regression. Each stage terminates, records stdout/stderr and exit status, and stops on failed validation. It does not watch directories, publish, install packages, make network calls, execute old research mains, refit a field/density, iterate the old auxiliary root, or start localRH.

The individual commands are:

```sh
python research/WEB_B01_RELAY_20260913/GOAL20B_20260916/amplitude_continuous_v001/code/certify_amplitude_bounds.py --web-root research/WEB_B01_RELAY_20260913 --out ../goal20b10-amplitude-replay/domain
python research/WEB_B01_RELAY_20260913/GOAL20B_20260916/amplitude_continuous_v001/code/certify_amplitude_nodes.py --web-root research/WEB_B01_RELAY_20260913 --bounds ../goal20b10-amplitude-replay/domain/amplitude_domain_certificate.json --out ../goal20b10-amplitude-replay/nodes_000_015 --start 0 --count 16
```

The remaining node blocks are(16,64),(80,64),(144,64),(208,64),(272,64),(336,64),(400,64),(464,48). Their directory names are nodes_START_END with three-digit labels, as in replay.py. After all blocks:

```sh
python research/WEB_B01_RELAY_20260913/GOAL20B_20260916/amplitude_continuous_v001/code/assemble_amplitude.py --web-root research/WEB_B01_RELAY_20260913 --bounds ../goal20b10-amplitude-replay/domain/amplitude_domain_certificate.json --nodes-root ../goal20b10-amplitude-replay --out ../goal20b10-amplitude-replay/acceptance
python research/WEB_B01_RELAY_20260913/GOAL20B_20260916/amplitude_continuous_v001/code/verify_identities.py --out ../goal20b10-amplitude-replay/identities
```

Do not run these individual commands into directories already populated by the full entry point. Nonempty stage outputs are refused.

## Expected numeric records

Fractions and1024-bit directed integer intervals are authoritative; displays are not input:

```text
AMPLITUDE_BEFORE_RANKONE 5.47447802987822363249029596824703682763710668882E-14
AMPLITUDE_AFTER_RANKONE 5.47448002902455179979457464113325866119425980035E-14
KNOWN_CONNECTED_AFTER_RANKONE 0.457592696848250323329400228013510942807234028775
NEW_STATIONARY_RHS_AFTER_RANKONE 2.93858829091640645892707705479537907332389464394E-30
EXACT_FINITE_CHECKS 672 PASS
```

The full domain certificate includes all256 mode bounds and all515/259 integrand bounds. Every node block contains its complete515-entry partial integral and every node's polynomial/root/weight/background record. The final raw contains all515 exact continuous amplitude intervals, all original saved entries, all259 trial differences and all259 preconditioned budgets. No scalar-only certificate substitutes for those arrays.

## What was actually repeated

All512 labels were directly evaluated once. Two entire node blocks,0..15 and464..511, were directly re-evaluated:64 additional labels. Both block JSONs match their first full copies.
The domain calculation, aggregation/array comparison and finite regression were repeated; their numerical outputs match. The second full aggregation deliberately reuses the same full512 first-run node records. It is not represented as another full direct node computation.

The full entry-point wrapper was syntax/help checked; its component commands, not a second end-to-end wrapper invocation, generated the recorded evidence. REPLAY.json lists exact comparisons and actually captured subprocess exits. All checks are same-author checks, not an independent PDE audit.

The original coarse1e-30 root brackets already proved all512 nodes existed, but gave too broad a weight-error majorant for the reserved1e-10 channel. The failed source and stderr are retained. Residual/derivative mean-value refinement on those same records passes without changing inputs, stored nodes or the target. A foreground combined replay driver timed out; uncaptured exit status is not fabricated, and the needed stage was rerun separately.

## Mathematical distinctions

E_1.1 is a domain of the explicit comparison polynomial geometry and finite background only. The inherited physical configuration receives no new analytic width.
The amplitude remains physical Legendre36. Modes beyond255 vanish only in the DEFINITION of these saved finite trials; their complete Schur/high-feedback effects have not been removed or certified here.
The new error is added once to the previously connected rank-one-preconditioned budget. The final number<0.457593 is not the total Schur error. The prior background RHS trial1e-9 remains unaccepted.

## Export

PUBLISH_MANIFEST.json at ZIP root covers every other nondirectory entry at its final authorized WEB path. Only the existing user-authorized local publisher writes to the branch. No new publisher is provided. EXPORT_READY/PUBLISH_PENDING is not a claim of a data commit or GitHub readback.

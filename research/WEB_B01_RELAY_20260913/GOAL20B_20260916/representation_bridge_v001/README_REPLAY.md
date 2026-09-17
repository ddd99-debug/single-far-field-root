# Replaying GOAL20B round04: representation_bridge_v001

## Exact scope

This program certifies a **finite-background representation transfer channel** at the SAME actual endpoint.
It compares the original 512-mode representation with the saved 192x3 coefficients after the exact
A^(-n)*sqrt(n+1/2) basis conversion. The original incident field cancels. The physical total field is unchanged
when its full correction is changed from W to W-Delta. The latter identity is proved in RESULT, not inferred
from a small finite residual.

The stationary-center channel includes inner realness, physical amplitude, exterior radial/zeroth-order
source terms and moving output. It is NOT the full physical Schur error, root/coordinate transfer, or a zero.
The unchanged actual endpoint still has a strictly nonzero complete exterior trace.

## Inputs

INPUT_FILES.json lists 19 direct files with exact byte length and SHA256.
Old files are pinned to bdc5b66b35475e3b9ff58c4ebe64ab176985a286.
The primary program additionally binds the four original source/interval inputs to the actual S24 certificate,
the 192x3 coefficient file to S31's original input manifest, and xf to its exact finite-array certificate.
It checks equality of the inherited actual-source intervals and the predecessor raw hashes.

Seven direct prior-export files are carried unchanged because no publication receipt was read here.
CARRIED_PRIOR_FILES.json gives their actual paths and identities. There are no nested old ZIPs.

## Commands from repository root

Python 3.11 or later, standard library only. The two inherited modules are used only for scalar/array
primitives; their previous main functions are not executed.

```sh
python research/WEB_B01_RELAY_20260913/GOAL20B_20260916/representation_bridge_v001/code/certify_representation_bridge.py --web-root research/WEB_B01_RELAY_20260913 --out /tmp/goal20b-representation-replay/acceptance
python research/WEB_B01_RELAY_20260913/GOAL20B_20260916/representation_bridge_v001/code/verify_bridge_identities.py --out /tmp/goal20b-representation-replay/identities
```

An arbitrary writable output directory may replace /tmp/.... Both programs perform finite work and exit.
They do not fit a field or density, recompute a root, invert an old matrix, install software, publish,
start a watcher or invoke local RH.

Expected primary displays (JSON exact fractions/interval endpoints are authoritative):

```text
INNER_VALUE 4.45123919819905599438677708693111780508278689106E-20
INNER_RADIAL 1.23231426840560543792673519234385766527851118076E-17
NEW_REPRESENTATION_CENTER 0.00000636738383509184036028414937303607417260424158159
COMBINED_CENTER_CHANNELS 0.228287773594560180821835945142023330769733546346
STATIONARY_RHS_REPRESENTATION 1.12915703495616010182519603488757546011049665028E-17
NEW_HIGH_INVERSE 22.3181739669590556013016382417672058895461315169
STRICT_COMPARISONS 23
```

The second program has 610 finite exact regression checks. They check algebra, not the infinite PDE
or an independent review. General proofs and all scope restrictions are in RESULT.

## Required distinctions

- U192 is the OLD coefficient file evaluated on the TRUE geometry and source, not the generator's rounded center.
- Its restored physical field is exactly the same U. The uncorrected U192 need not have either zero trace.
- The same-geometry shadow M192* is not the old 771x771 sampled matrix.
- The new <0.228288 bound includes the previous <0.228282 bound; do not double count it.
- The new RHS representation bound does not repair round03's unaccepted 1e-9 background allocation.
- Zero coefficient tail n>=512 concerns only Delta, not the full outgoing correction or physical unknowns.
- All original source coordinates, phase widths, amplitude feedback, (DE)r and moving-output terms remain.

run1/run2 hold the actual two-directory comparison. REPLAY.json reports exact hashes and exit codes.
Development records include a rejected manifest-shape access and a finite diagnostic, not accepted physics.
The final increment follows WEB_GIT_PAYLOAD_V1. The local authorized publisher alone writes to GitHub.
EXPORT_READY/PUBLISH_PENDING does not claim a remote data commit or readback.

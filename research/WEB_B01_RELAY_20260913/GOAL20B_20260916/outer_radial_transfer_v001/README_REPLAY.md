# Replaying GOAL20B round 2: outer_radial_transfer_v001

## Exact scope

This increment bounds the replacement of the two radial background jets, at the **same actual geometry, source and true outer root**,
in the stationary Schur center. The true zeroth-order quantities `m`, `g`, `g'`, the phase curves and the moving-output term remain unchanged.
It is not a full physical-Schur certificate, a new physical derivative inverse, a new zero or a plane-wave endpoint.

The new bound includes the round01 inner-realness/amplitude channel, which must not be counted twice.
The additional high-block inverse belongs to the expressly defined radial-shadow operator, not to the entire physical Schur.
All inherited PDE statements retain their author-candidate status. No independent audit is asserted.

## Inputs and publication boundary

`INPUT_FILES.json` lists 16 actual dependencies with exact size/SHA-256. Old repository inputs are pinned to
`bdc5b66b35475e3b9ff58c4ebe64ab176985a286`. No archive recovery or old research solver is run.

Five small but direct round01 dependencies are carried byte-for-byte in this incremental ZIP because its publication receipt has not
been read in this round: its proof, input manifest, scalar helper code, full raw and replay description. These are the original bytes,
not regenerated originals. `CARRIED_PRIOR_FILES.json` gives their precise identities. The new manifest includes them at their original
repository paths, so a publisher can skip identical existing blobs. No previous ZIP is nested.

## Finite executable commands

Use Python 3.11 or later, standard library only. Run from a repository root with the declared original inputs:

```sh
python research/WEB_B01_RELAY_20260913/GOAL20B_20260916/outer_radial_transfer_v001/code/certify_outer_radial.py --web-root research/WEB_B01_RELAY_20260913 --out /tmp/goal20b-outer-radial-replay/acceptance
python research/WEB_B01_RELAY_20260913/GOAL20B_20260916/outer_radial_transfer_v001/code/verify_outer_identities.py --out /tmp/goal20b-outer-radial-replay/identities
```

Replace `/tmp/...` with any writable absolute output directory as needed. Both programs do finite deterministic work and exit.
They do not publish, watch directories, install packages, execute a density/PDE fit, rerun a root finder, or start local RH.
The imported previous helper is used only for exact-array parsing and outward scalar primitives; its old main is not called.

The main checker performs exact integer row products and 512-bit outward interval polynomial evaluation. It retains
all 256 reference radial ratios, the exact 259 exterior row weights, eleven contour bounds, every finite trial-column bound,
the full radial continuation errors, and all 259 stationary-center row budgets. It includes complete background layer-potential
bounds, rather than declaring a finite output-mode truncation to be the physical field.

Expected displays (exact rational JSON endpoints are authoritative):

```text
OUTER_RADIAL_CENTER 0.0431399752112085997935498545220210823689798922108
COMBINED_RADIAL_CENTER 0.225038093855143427279966677204314587569608262578
RADIAL_SHADOW_HIGH_INVERSE 22.3181739657706086388145116901407025727396151217
RADIAL_DATA_CHANNEL_ONLY; FULL_SCHUR_RHS_NONLINEAR_AND_PLANE_WAVE_NOT_CERTIFIED
```

There are 323 strict scalar comparisons, including 256 nonzero polynomial-denominator checks. The second program contains 2457
finite exact regression checks. Counts and byte agreement do not prove the inherited PDE assumptions or an independent review.

## Remaining acceptance

The radial contribution is `<0.225039`, not the full `eta_center`. A total test must still include
`Rhat*(S_stat(M_flat)-hatS)` and the complete primal/dual feedback and right-hand-side errors in the same norms.
The actual root, `m,g,g'`, finite-generator center and the old 192-term field representation have not been identified with the radial shadow.
The background/moving-domain nonlinear map has not been closed. No `F=0` or `c_fin=0` is certified here.

## Recorded replay and unsuccessful attempts

`run1` and `run2` contain two byte-identical complete primary JSONs, two identical regression JSONs and their actual standard outputs.
See `REPLAY.json` for all identities. One preliminary descending-Horner interval evaluation was too broad and did not pass; its code/output
is preserved. The stable increasing-power implementation computes the same exact polynomial without relaxing a threshold.
A bounded foreground replay call was interrupted before the second result; it was not accepted and was subsequently run to completion.
No claimed PDE node grid, continuous residual matrix, or new physical point was produced by these scalar calculations.

Export follows `WEB_GIT_PAYLOAD_V1`. Only the authorized local publisher performs writes; the web-side state remains
`EXPORT_READY / PUBLISH_PENDING` until a real local data-commit and fixed-SHA readback receipt are supplied.

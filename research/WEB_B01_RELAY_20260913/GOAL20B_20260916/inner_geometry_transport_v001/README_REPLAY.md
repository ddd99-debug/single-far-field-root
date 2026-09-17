# Replaying GOAL20B round05: inner_geometry_transport_v001

## Scope and exact objects

This increment certifies a stationary-centre **inner geometry/source channel**, including physical amplitude and
changing equal-phase coordinates. The comparison operator changes only the inner realness/amplitude rows;
its exterior rows retain the actual endpoint. It is NOT the old 771-dimensional sampled matrix.

It also gives a complete contraction construction of the original 192-coefficient background's projected outer
root at the saved central source. This root only satisfies `Pu B192 = 0`; it is not a complete complex zero,
not a true inner-Dirichlet total field, and not a new physical double-zero configuration. Its node values and
coefficients have NOT been numerically generated. The actual physical endpoint remains unchanged and `F != 0`.

The original exact `a,b,alpha,beta` are retained. The rounded constants and finite radial Taylor polynomials
used by the old generator are a separate, still-unaccepted array-evaluation channel.

## Dependencies and preservation

`INPUT_FILES.json` names 18 actual files, exact sizes and SHA256s. Original GOAL20 files are pinned to
`bdc5b66b35475e3b9ff58c4ebe64ab176985a286`; that is inherited input, not a newly read branch HEAD.
Six immediately used prior-export files are included byte-for-byte. `CARRIED_PRIOR_FILES.json` identifies them.
Earlier mathematics retains its author-candidate status. A successful hash check is not an independent audit.

The main program checks the actual endpoint, S13 geometry gap, stored central source, old192 coefficients,
X and xf bindings. The older rounded source-gap expression differs from direct interval-minus-exact-decimal
subtraction at about 1e-124 in the z coordinates; the program recomputes the latter exactly and records both.
It does not replace that difference by zero or require unjustified equality between independently rounded expressions.

## Commands from repository root

Python 3.11 or later; standard library only. No installation, density solve, PDE fit, root finder, old main,
matrix inversion, RH service, watcher or publishing action is executed.

```sh
python research/WEB_B01_RELAY_20260913/GOAL20B_20260916/inner_geometry_transport_v001/code/certify_inner_geometry.py --web-root research/WEB_B01_RELAY_20260913 --out /tmp/goal20b-inner-geometry-replay/acceptance
python research/WEB_B01_RELAY_20260913/GOAL20B_20260916/inner_geometry_transport_v001/code/verify_transport_identities.py --out /tmp/goal20b-inner-geometry-replay/identities
```

Choose empty, writable output directories; a different absolute path can replace `/tmp/...`.
Both programs perform finite deterministic work and terminate. The original round01 helper is imported only
for exact rational/array/scalar primitives, not its main research procedure.

Expected displays (exact JSON fractions are authoritative):

```text
INNER_GEOMETRY_SOURCE_CENTRE 0.00317838321118288981538572349200966973052250567101
COMBINED_CENTRE_CHANNELS 0.231466156805743070637221668634033000500256052017
NEW_STATIONARY_RHS_CHANNEL 7.27717154656366200368019579358608969979446068375E-21
BACKGROUND_ROOT_ETA 1.25196674755988616878031817614197168262985827490E-12
BACKGROUND_ROOT_Q 0.0000400589113056227742866432102903053049172788973705
BACKGROUND_ROOT_SELF_IMAGE 1.25204686538249741432889146256255229323969283269E-12
STRICT_COMPARISONS 20
```

The acceptance JSON contains all 256 inner mode majorants in both required domains, all259 trial bounds and
stationary rows, the original xf action, all192 outer mode bounds, complete plane-wave/Cauchy bounds and root
contraction constants. No finite sample is substituted for an infinite physical tail.

`verify_transport_identities.py` has216 finite exact regressions. These test algebra/indices and geometric-sum
identities, not the full PDE. Two-directory raw/stdout/stderr byte agreement is recorded in `REPLAY.json`.

## Acceptance boundary

`<0.232` includes the earlier `<0.228288`; do not add it twice. Exterior root/geometry transfer, continuous
array evaluation and full primal/dual feedback remain unaccepted. No full physical Schur or DF inverse, no
nonlinear physical contraction, no `c_fin=0`, no plane-wave endpoint is certified.

The new RHS inner-transfer bound does not repair the original round03 unaccepted `1e-9` RHS allocation.
The background-root construction does not claim that old stored nodes are already accurate instances of that root.
Any nonlinear physical proof must retain the full corrector and all moving/source terms.

## Export only

The root manifest is `PUBLISH_MANIFEST.json`, format `WEB_GIT_PAYLOAD_V1`, exactly covering all other ZIP members
at their authorized repository paths. Only the existing local sole publisher may write GitHub; no new publisher
or guessed invocation is included. Until an actual local data commit and readback receipt are provided,
`EXPORT_READY / PUBLISH_PENDING` remains the publication status. Import increments in campaign order.

# Replaying GOAL20B round 1: density_jet_v001

## Scope

This increment certifies one **physical stationary-Schur-center error channel** at the inherited actual endpoint:
the complete inner Dirichlet correction's radial derivative, and its effect on all 259 preconditioned inner-realness
and physical-amplitude rows. It does not certify the remaining stationary center, primal/dual feedback, a full
Schur inverse, a Newton contraction, a new zero, or the pure-plane-wave terminal.

The inherited PDE evidence retains its author-candidate status. These programs are author replay, not an independent audit.

## Inputs already published

`INPUT_FILES.json` lists 13 exact existing repository paths with byte lengths and SHA-256 hashes, pinned to
`bdc5b66b35475e3b9ff58c4ebe64ab176985a286`. The original data commit recorded by the restoration receipt is
`eda206f4b266806c2687d5b7bf6786d12ba5ea28`.

The new ZIP deliberately does not recursively contain old ZIPs or duplicate the already published matrices.
All direct dependencies are real files, not hash-only placeholders. The checker fails if any required bytes differ.
The manifest includes the original R/X/Y arrays, their exact finite-array certificate, two parent PDE JSONs, and the
load-bearing parent proofs/replay instructions. No missing dependency is replaced by a summary.

## Commands from repository root

Python 3.11 or newer, standard library only. No package installation or old solver is required.

```sh
python research/WEB_B01_RELAY_20260913/GOAL20B_20260916/density_jet_v001/code/certify_density_jet.py --web-root research/WEB_B01_RELAY_20260913 --out /tmp/goal20b-density-jet-replay/acceptance
python research/WEB_B01_RELAY_20260913/GOAL20B_20260916/density_jet_v001/code/verify_identities.py --out /tmp/goal20b-density-jet-replay/identities
```

An absolute `--out` path writable by the user may replace `/tmp/...`; the programs perform finite deterministic work and exit.
They do not start services, watch directories, publish to GitHub, or run local RH. They read the repository but do not edit inputs.

The new primary program performs exact decimal-to-rational parsing, integer dot products for all Rhat/Y row combinations,
outward 512-bit scalar square roots, and full-remainder rational exp/log/pi bounds. It does not compute any PDE node grid,
new density, old root, field fit, or matrix inverse. Using a midpoint solely in an interval energy bound does not redefine
the physical endpoint or choose a parameter midpoint as a solution.

Expected central displays (JSON fractions are authoritative):

```text
complete_radial_correction_upper 3.52261933481105568188660206320327310556435939691E-13
stationary_center_inner_background_channel_upper 0.181898118643934827486416822682293505200628370367
ACCEPTED_INNER_BACKGROUND_CHANNEL_ONLY; FULL_SCHUR_AND_F_ZERO_NOT_CERTIFIED
```

Compare the generated `density_jet_certificate.json` with `run1/density_jet_certificate.json`.
`run1` and `run2` record the actual same-author two-directory replay. The exact finite regression has 166 checks;
it does not prove an infinite-dimensional PDE theorem. General proofs are in RESULT.md.

## Important error split

The bound applies to
`Wfin^-1 Rhat [S_stat(M)-S_stat(M_tilde)] Wfin`, where `M_tilde` replaces **only** the inner radial background data
at the same actual geometry and source. It is NOT an error bound between the full physical Schur and the old saved finite array.
`S_stat(M_tilde)-hatS`, `s D^-1 r`, the full right hand side, and nonlinear closure remain separate obligations.

The physical amplitude's high feedback is retained. The output rows use continuous coefficient norms; no unfiltered
fixed-node formula is extended to infinitely many modes. The interpolating entire Helmholtz field is subtracted and fully
added back in Green's identity; it is not an extra permitted incident field.

## Export, not publication

The ZIP has `PUBLISH_MANIFEST.json` at its root; every other entry is a final repository path under the authorized WEB root.
The local sole publisher may import it using the existing `local_publish.py` protocol with explicit index-update authorization.
No command for that publisher is invented here. Until the local data-commit/readback receipt is provided, this increment's
status remains `EXPORT_READY / PUBLISH_PENDING`.

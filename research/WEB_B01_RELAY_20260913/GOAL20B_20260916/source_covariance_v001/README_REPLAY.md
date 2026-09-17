# Replaying GOAL20B round07: source_covariance_v001

## Exact scope

This increment bounds the **complete exterior source-base transfer at the unchanged TRUE outer root** in the
stationary Schur centre for the original259 fixed trials and259 preconditioned rows. All source-base dependencies
are changed together: background, projector, the x+(u+iv)y outgoing basis, Hc, m, g' and off-zero source terms.
The comparison source is the saved exact decimal source; it is not accepted as a new physical point.

The resulting M_src keeps h_star, not h_g. It is an algebraic error-splitting operator, not the saved771 machine
matrix or a new physical derivative. The root-only transfer, continuous machine-array error, full feedback,
physical Schur/DF inverse, nonlinear zero and pure-plane-wave terminal remain unaccepted.

## Exact dependencies

INPUT_FILES.json lists13 direct files, their final repository paths, sizes and SHA256 hashes.
Four old source/trial files are pinned to bdc5b66b35475e3b9ff58c4ebe64ab176985a286. Nine direct prior-export files
are carried unchanged because their publication receipts have not been read; CARRIED_PRIOR_FILES.json lists them.
No old archive is nested. Every numerical input must have actual matching bytes; a hash-only placeholder is rejected.

The loader checks physical source identity across three parent outputs, X/xf against the original finite-array
certificate, the continuous row inputs against original X/Rhat/Y identities, and the old192 and previous-result bindings.
Inherited PDE proofs retain their author-candidate status. These calculations are same-author verification, not an independent audit.

## Executable finite work

Python3.11 or newer, standard library only. From a repository root with the declared inputs, choose a fresh writable
output directory. All three programs terminate and reject a nonempty stage-output directory.

```sh
python research/WEB_B01_RELAY_20260913/GOAL20B_20260916/source_covariance_v001/code/certify_principal.py --web-root research/WEB_B01_RELAY_20260913 --out /tmp/goal20b-round07-replay/principal
python research/WEB_B01_RELAY_20260913/GOAL20B_20260916/source_covariance_v001/code/certify_source_transfer.py --web-root research/WEB_B01_RELAY_20260913 --principal /tmp/goal20b-round07-replay/principal/principal_source_certificate.json --out /tmp/goal20b-round07-replay/transfer
python research/WEB_B01_RELAY_20260913/GOAL20B_20260916/source_covariance_v001/code/verify_identities.py --out /tmp/goal20b-round07-replay/identities
```

Replace `/tmp/...` with any writable path. The programs read old files but do not modify them. They do not run old
research mains, fit a density/field, recalculate root nodes, invert a matrix, publish, install software, start a watcher,
or invoke local RH. The two imported previous modules supply scalar/array primitives only.

The principal calculation forms continuous Laurent coefficients and exact signed row/trial combinations, with512-bit
outward intervals for irrational parameters. It is not node sampling. The full259x259 interval matrix is retained.
The transfer calculation includes all14 contour bounds, all256 finite-trial modes, full radial remainders, the original
entire source probes, every nonprincipal moving/source term and all259 centre/RHS row budgets. Physical background
infinite corrections are NOT set to zero: their previously certified contribution remains in the cumulative budget.

## Expected outputs

Exact integer/fraction records, not displayed decimals, are authoritative.

```text
PRINCIPAL_SOURCE_CHANNEL 0.00683606762396169587574812336829278762648083283474
SOURCE_TRANSFER 0.00730610095437973581762602872299484218087611006897
COMBINED_KNOWN_CENTRE 0.238772257760122806454847697357027842681132162086
NEW_STATIONARY_RHS_SOURCE 7.54261674916738527543618693149752547501373623216E-13
STRICT_GATES 76
EXACT_FINITE_CHECKS 1817
```

There are also2 principal-stage gates. The finite regressions test algebra and implementation; they do not independently
prove the inherited PDE chain. General arguments and their assumptions are in RESULT.md.

Compare the generated3 JSON files with the matching paths under run1/. Both complete computations actually ran in
separate output directories. REPLAY.json records all3 JSON and6 stdout/stderr comparisons. To avoid duplicating large
identical output, only the first full JSON copies are exported; both sets of logs are included. There is no missing
numerical content behind a hash: the full run1 objects are present.

## Do not promote this partial acceptance

The combined `<0.238773` already includes the preceding `<0.232` channel. It does NOT include the missing root-only
h_star -> h_g transfer, nor does it incorporate round06's separate `<0.007025` evaluation channel across that missing link.
The new RHS `<7.543e-13` is a separate source-transfer expense; the previous physical-background1e-9 trial allocation
remains unmet by its saved bound. It is not a Newton correction norm.

The complete formula S=S_stat-s D^-1 r and its RHS counterpart retain continuous primal/dual/high-RHS feedback.
No full inverse, physical update, F=0, c_fin=0 or original pure-plane-wave endpoint is certified here.

## Export boundary

PUBLISH_MANIFEST.json at ZIP root covers every other nondirectory file at its final authorized repository path.
The existing authorized local sole publisher handles writes and index updates. No new publisher or guessed publishing
command is supplied. EXPORT_READY/PUBLISH_PENDING persists until an actual data-commit and fixed-SHA readback receipt.

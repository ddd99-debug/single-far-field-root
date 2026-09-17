# Sources and exact dependency scope

All project-specific statements are used with their declared inherited author-candidate premises, not independently audited. Mathematical constants from distinct implementations are not interchanged.

## Prior proof texts (relative to the authorized WEB root)

- **B1** `GOAL20B_20260916/density_jet_v001/RESULT.md`
  SHA-256: `2b5a5a5af42d5b45ad1403a703d89cf1c6ae19d2d9985a36cc56362a14be0dd2`.
- **B2** `GOAL20B_20260916/outer_radial_transfer_v001/RESULT.md`
  SHA-256: `3178b44624566ff527a2086b3756ae1d62750a29862c9b65eec96e9357507ed7`.
- **B3** `GOAL20B_20260916/zero_trace_moments_v001/RESULT.md`
  SHA-256: `a0fce168710176d0406fe24d87a0992c9e555f88ee68f098cfac822d02203bd7`.
- **B4** `GOAL20B_20260916/representation_bridge_v001/RESULT.md`
  SHA-256: `3b031667563c3864fb49fd076d31473b23a68a852a254515e888efc1ad69b162`.
- **B5** `GOAL20B_20260916/inner_geometry_transport_v001/RESULT.md`
  SHA-256: `32944761419674de0259da012417a87e9fede44b3e4273f5fe123c8c6d5c6ae4`.
- **B6** `GOAL20B_20260916/outer_continuous_nodes_v001/RESULT.md`
  SHA-256: `b9e605cac09f490cd6b399f8477f7bf23e3be778fa5ebbb78b6f551fdb767f4b`.
- **B7** `GOAL20B_20260916/source_covariance_v001/RESULT.md`
  SHA-256: `7fb9a5f1324dcc35c835d848ed8feed26ed2ab2d36961f06ab6c3fdfd041db7f`.
- **B8** `GOAL20B_20260916/root_transport_rankone_v001/RESULT.md`
  SHA-256: `5a4cbb58a73e3256dc8d76a24d46c1d40f78bfa0d2265f2a30d81f48bc53cdb9`.
- **B9** `GOAL20B_20260916/rankone_resolvent_v001/RESULT.md`
  SHA-256: `ad62b7843a0c381657dbf358cda5843cc39d669805e09dba058842c4b16830c6`.
- **B10** `GOAL20B_20260916/amplitude_continuous_v001/RESULT.md`
  SHA-256: `5e58d505584c84f674881f4f71656de4fec406547c38546d0a4715bd553f5f85`.
- **B11** `GOAL20B_20260916/inner_phase_continuous_v001/RESULT.md`
  SHA-256: `5cc30c7993dfe253e477b9c29f44ce1af73449b4015c9f7a764015c73d6ce6a0`.
- **B12** `GOAL20B_20260916/outer_table_machine_v001/RESULT.md`
  SHA-256: `3c8c44323cc7c977e38f7cac85df5a2083ca7f52194e1e481c36242fc23e5cf7`.
- **B13** `GOAL20B_20260916/full_amplitude_feedback_v001/RESULT.md`
  SHA-256: `6ccc757a24deda449605c7597daaa062c8f6e43cc346dade080bbed1de08f7cc`.

B1–B5 provide complete physical-background/representation/inner-geometry bounds; B6 and B11 provide the comparison analytic annuli and full fixed-trial point errors; B7 supplies exact source covariance; B8 supplies the complete root coefficient kernel and original source-column extraction. B9–B12 establish the exact rank-one and stationary-centre predecessors. B13 supplies the complete physical amplitude-dual gain. New full-output estimates and absolute feedback are proved in this RESULT.

## Immutable original arrays

The original `schur_X.txt`, `schur_xf.txt`, and `finite_feedback_certificate.json` are pinned to commit `bdc5b66b35475e3b9ff58c4ebe64ab176985a286`. INPUT_FILES contains their exact final paths, sizes and SHA-256 identities. No missing array has been replaced by a synopsis or regenerated candidate.

## Public standard identities

- NIST DLMF §10.49, explicit spherical Hankel finite formulas: https://dlmf.nist.gov/10.49
- NIST DLMF §14.17, Legendre orthogonality/integrals: https://dlmf.nist.gov/14.17
- Parseval, Cauchy coefficient bounds and geometric-series identities are used with the explicit normalization and derivations in RESULT §§2–5. No external source is offered as evidence for a newly computed project-specific constant.

## Numerical inputs and copied implementation

`INPUT_FILES.json` enumerates every raw scalar/array, original node interval block and twiddle-reference file needed by replay. The two prior node collections are reused without new PDE evaluations. The new 192-bit `code/fft_intervals.py` is byte-identical to the previous verified integer FFT kernel; it is copied as an implementation dependency, not described as a new algorithm.

Copied FFT SHA-256: `df58a134b1d98274940190b5757ae822547fa05f8bce901e305d77f3f33e7433`. Exact parent matches: `GOAL20B_20260916/outer_table_machine_v001/code/fft_intervals.py`, `GOAL20B_20260916/inner_phase_continuous_v001/code/fft_intervals.py`.

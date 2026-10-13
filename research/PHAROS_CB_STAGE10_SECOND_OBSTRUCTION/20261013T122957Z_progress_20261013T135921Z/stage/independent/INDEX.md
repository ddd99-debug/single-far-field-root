# Independent scripts and results index

All paths below are relative to the project root unless otherwise stated.
Mathematical sources and outputs originated in `computation/stage10_independent/`.
Byte-identical archival copies are under this directory's `computation/`.

- `FIRST_FORMULA.md`: preserved early formula; exact write 12:51:24 UTC.
- `PROOF.md`: full finite coefficient formula (7.3), all-n proof, endpoint,
  constants/normalization, and explicit limitations.
- `READ_LOG.md`: reads, exposure status, actual timestamp bounds.
- `RESULT.md`: distilled independent findings and comparison entry points.
- `HASHES.sha256`, `FROZEN.json`: operational integrity/freeze record.
- `computation/reconstruct.py`: fresh exact Q(i)(n) and finite-Taylor-jet
  implementation; no previous script or author material was used.
- `computation/result_constant_all_n.json`, `run_constant_all_n.log`:
  exact indeterminate-n test at constant local geometry coefficients.
- `computation/result_varying_all_n.json`, `run_varying_all_n.log`:
  exact indeterminate-n test with nonconstant geometry jets.
- `computation/result_varying_n2.json`, `run_varying_n2.log`:
  endpoint n=2 with independent Cartesian PDE, both walls, and projection.
- `computation/FIRST_ATTEMPT_LOG.md`: retained initial checker failure and
  correction; no mathematical formula was altered in that correction.

All final JSON results record the SHA-256 of the same mathematical source.
The final `completed_utc` in the endpoint JSON is the core-check completion;
the optional Cartesian audit follows, and total `seconds` includes it.

Reproduction commands, from the project root, all default tier:

```sh
pharos compute computation/stage10_independent/reconstruct.py --geometry constant
pharos compute computation/stage10_independent/reconstruct.py --geometry varying
pharos compute computation/stage10_independent/reconstruct.py --geometry varying --numeric-n 2 --cartesian-audit
```

The probe geometries are local algebra tests. They do not assert global D0
realizability and do not establish the generic identity by sampling; that
identity and the denominator bound are proved in PROOF.md.

# R014 C — execution and failure record 003

The stage began with the same identity and unchanged deadline.
Clock reads in this stage include 2026-10-20T16:27:39Z,
16:31:16Z, 16:34:56Z, 16:38:10Z, 16:47:40Z,
16:51:51Z, 16:57:04Z, 17:01:06Z and 17:02:11Z.
They do not reset the original R014 clock.
The hard deadline is 2026-10-20T21:03:52Z.

## Runtime and actual failure

The initial command attempting to print the Python version and import
mpmath/numpy/scipy exited with code 1 and empty output. It did not
establish that any package was available. Metadata showed that
`python.exe` resolves to the WindowsApps launcher.

There was no repeated Python/package attempt, installation, environment
change or alternate service endpoint. The already available Node
runtime returned `v24.21.0`. Its built-in exact BigInt arithmetic and
local file/crypto facilities suffice for the supplied calculation.

## One specified mathematical trial

Every computation used normalized radii \(2,6\), the original
coefficient-one plane wave, and the same complete qplus-based equation.
The finite input/output resolutions were 32/64 and 64/96, with output
checks through 110. These are resolution checks for one fixed operator,
not a shape, radius or illumination scan.

The first binary64 complex division used a squared denominator and
overflowed at high order. The original raw output is preserved as
`two_field_probe_initial_003.json`. The code was corrected first to
scaled division and then to normalized Hankel recurrences.
That failure never supplied a proof bound.

Finite least squares suggested the rational dual vector. The canonical
vector in `dual_exact_003.json` is frozen as an exact definition; the
carrying interval script does not read or trust floating-point Bessel
values, QR factors, winding samples, or a claimed near-null vector.

The exact interval script checks constants from convergent formulas,
the complete Bessel series, the finite rational dual pairings, and
proved infinite coefficient/output tails. Its raw output is
`interval_run_003.log`; the structured output is
`interval_certificate_003.json`.

During development, an interval-output formatting change initially
omitted fractional digits when the requested precision equaled all
80 digits. This affected display only, not BigInt predicates. The
formatting was corrected and the final certificate rerun; all 80 digits
are now exported. No truncated decimal is used as a proof input.

## Reproduction

Carrying check:

```text
node results/R014_C/interval_certificate_003.cjs
```

Non-carrying discovery:

```text
node results/R014_C/two_field_003.cjs
node results/R014_C/real_system_003.cjs
node results/R014_C/dual_functional_003.cjs
```

The exact input vector is not rewritten by these discovery commands.
No external package is required. A nonzero exit from the carrying
script means its stated certificate predicates did not all pass.

## File-boundary correction

One newly created placeholder ledger was mistakenly addressed to
`READ_LEDGER_003.md` at the isolated cwd root. It was immediately moved
into `results/R014_C/READ_LEDGER_003.md` and replaced by the actual
ledger. The stray path was removed. No preexisting file was changed.
This transient output-path mistake is disclosed; all retained outputs
are in the requested directory.

All 001/002 content files are checked against their frozen manifests,
and both old manifest hashes are recorded. No operation wrote to an
001/002 file. No canonical-state/store, Git, Goal, configuration, service,
memory/theorem-search, nested-model, verifier or Lean action occurred.

The final preservation check found all ten old content hashes matching
their frozen manifests and confirmed that the stray ledger path is
absent. The receipt is `preservation_receipt_003.json`.
The final structured artifact check parsed the state/certificate/vector,
confirmed all certificate predicates, and confirmed that the canonical
exact vector agrees with the recorded finite discovery vector. That
last agreement is provenance only; the proof uses the canonical vector
as an exact definition.

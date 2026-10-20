# P006 — direct execution completion of the P005 reconstruction

Verdict: **CHECKPOINT**. The bounded execution task is complete.
Same P identity; RH_MODE=RETHLAS_ONLY; TERMINAL_DUAL_TRACK.
This remains a participating nonauthor check of C003/C004.

## Execution result and provenance

Both unchanged copied certificates ran once through the ordinary
supported exec tool, with `sandbox_permissions="use_default"`,
in their respective existing directories under `replay_005/`.
Both returned exit code 0. No child-process wrapper, escalation,
replacement executable, alternative environment or permission change
was used. There was no direct-tool permission barrier and no retry.

The precheck at 2026-10-20T17:55:34.6376379Z confirmed:

- All six exact copied program/module/JSON inputs still matched
  REPLAY_BINDING_005.json and their delivered source files.
- Neither target output existed.
- All 86 content entries listed by the P001–P005 manifests remained
  unchanged, including the original P005 failures and first report.

The direct runs occurred after that precheck and before the completed
output comparison at 2026-10-20T17:57:04.226Z. These timestamps bound
the runs; exact start times not supplied by the exec returns are not
invented.

| Program | Direct tool chunk | Exit | Reported wall time | Predicates |
|---|---|---:|---:|---:|
| `C_003/interval_certificate_003.cjs` | `723b2f` | 0 | 0.4287816 seconds | 12/12 true |
| `C_004/range_certificate_004.cjs` | `030097` | 0 | 8.4828615 seconds | 20/20 true |

The full outputs are byte-identical to the authored frozen outputs:

| Newly generated output | Bytes | SHA256 |
|---|---:|---|
| `replay_005/C_003/interval_certificate_003.json` | 42573 | `ed73877a0a1b8bd67c389b38bc4c5b27dec36bb1fcfc5d9e481cad0d028cb8de` |
| `replay_005/C_004/range_certificate_004.json` | 7505 | `3aaffbf8eb56202f681d845b19a9da56fbf977c58bb53b505ad56dab1fa0f105` |

The new exact receipts are `DIRECT_C003_TOOL_RECEIPT_006.json`
and `DIRECT_C004_TOOL_RECEIPT_006.json`. They retain the complete
tool invocation and return, including exit code, chunk identifier,
wall time and process output. The ordinary tool combines process
output; the receipts do not pretend that separate stdout/stderr
streams were supplied. Exact copies of the returned output strings
are also saved as `DIRECT_C003_STDOUT_STDERR_006.txt` and
`DIRECT_C004_STDOUT_STDERR_006.txt`.

`CHECK_REPLAY_006.cjs` did not rerun either certificate. It compared
the complete output bytes, every predicate, the reported bounds
against the direct tool output, and all prior content hashes. Its
exact return is `CHECK_TOOL_RECEIPT_006.json`; its detailed record
is `REPLAY_CHECK_006.json`. The C003 output includes all 161 adjoint
coefficient intervals; the full byte comparison includes them.

## Integration with the complete P005 mathematical review

The successful arithmetic runs complete P005's one open execution
arrow. They do not replace its mathematical/code reconstruction.
The exact continuing review dependencies are:

- `C003_C004_RECONSTRUCTION_005.md`: complete actual-source
  reduction, all-order special-function/source estimates, dual tails,
  full low/high operator assembly, and scope.
- `REVIEW_SCOPE_005.md`: exact spaces, constants and acceptance
  boundary.
- `READ_LEDGER_005.md` and `READ_METADATA_005.json`: actual full,
  partial and prior reading scopes.

The C003 proof hash remains
`3d436ba910c1114545bb7ac20cc9999f77252df887ae67449bb33b73fcffc5a4`;
the C004 proof hash remains
`e5267c87585907aa04d14b435c9843525537be979c9e0876f677801264899cec`.

In particular, the reviewed C004 matrix is still the exact
400-by-581 rational matrix. Its product checks all input columns
through 680, including the cross columns beyond the discovery
cutoff 480. The high-row Laurent argument, minimum intermediate
index, both Fourier signs, commutator, reciprocal defect, complete
source tails and orthogonal assembly retain the full P005 scope.
A passing finite product alone is not the whole-operator proof.

The reproduced enclosing expressions give

\[
\|L^*w\|<1/32,\qquad \langle w,f\rangle<-71,\qquad
\|f\|<800,
\]
\[
\frac{\sigma}{1-\eta}
\le 1.85984914778495486135379529460947368326039022048064956456477929484352267152237419
<1.86.
\]

Together with the unchanged analytic proof, these support the scoped
conclusion that the actual equation

\[
E(hq_2)-gq_6=T
\]

at the original unit-plane disks of radii 2/k and 6/k has no real L2
pair h,g. Indeed its even part would satisfy both
\(\|h_e\|>2272\) and \(\|h_e\|<1600\).
All sources are actual, no normal division occurs, and all original
Fourier modes remain present. Physical shape-length bounds divide
the normalized bounds by k.

The optional exact adjoint correction and its phase-norm distance
bound \(39200/1693\) retain precisely the same P005 proof scope.
They are not an unweighted far-field separation theorem.

No new analytic or code defect appeared. No repair, new theorem,
new proof contribution or additional mathematical route was introduced.

## Preserved failure and review boundaries

P005's two `spawnSync ... EPERM` failures remain unchanged, including
the wrappers, empty logs, return records, first report and complete
report. Their cause is **UNKNOWN**. The inspected records show the
OS error and do not show an automatic-approval rejection. Today's
successful direct runs neither explain the old cause nor relabel
those failed attempts as successful.

FIRST_REPORT_005 remains frozen at its original hash
`0cf36248a482cc0c2a4f1588e025d38e4538074be28922a29213db14ff99b08d`.
Its pre-repair boundary is preserved. The entire P005 manifest is
unchanged; only the two previously absent outputs were newly
created in the explicitly authorized replay directories.

There is now no remaining execution limitation for this narrow
reproduction. The scoped linear exclusion survives the completed
participating nonauthor reconstruction. Main must adjudicate its
use from this exact report.

This is not original U/B/N, a general N2/X2/X0/M result, a nonlinear
pair exclusion, the fresh two-review terminal gate, a whole-problem
verifier result or a Lean result. No moving-geometry stability radius
or nonlinear neighborhood exclusion has been supplied. P004's
separate NEW_AUTHOR_WORK remains unchanged, independently unchecked
and unused here.

One consequence for main: the exact 2/6 seed cannot be treated as
having an exact full Newton correction for its actual residual,
even with arbitrary-size real controls. This does not forbid a
different seed or a separately justified nonlinear construction.
The finite P006 completion does not close R014.

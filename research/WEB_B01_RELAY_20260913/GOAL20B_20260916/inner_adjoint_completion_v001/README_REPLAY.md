# Replaying GOAL20B round18

## Scope

This package constructs an explicitly infinite inner-adjoint tail, certifies its norm via a finite Parseval energy identity, and pays its action on the inherited complete physical inner forcing. It also certifies a completed **auxiliary reference** functional on every high input mode. The physical-minus-reference bridge, complete phase feedback, physical Schur inverse and nonlinear zero are **not certified**.

The original T is carried unchanged. All new polynomial coefficients are exact 192-bit dyadic numbers; the infinite sequence is specified by the exact finite sine/cosine moment formula, not by a finite tail sample or an unspecified density. Physical source/geometry and high space remain unchanged.

## Dependencies

Python 3.11 or newer and NumPy. In the accepted programs, NumPy object arrays contain Python integers; no floating BLAS arithmetic is used. No network, installation, publisher, watcher, old PDE root/density solve, old FFT, old inverse or local RH is invoked.

Every direct input byte is carried in this version and verified through INPUT_FILES.json. Parent hash cross-bindings identify the same physical forcing, rank-one bounds, corrected tests and T. There are no hash-only placeholders for necessary local numerical data.

## Finite foreground command

From any directory, use a fresh output directory:

```sh
python research/WEB_B01_RELAY_20260913/GOAL20B_20260916/inner_adjoint_completion_v001/code/replay.py --out /tmp/goal20b18-replay
```

The wrapper executes five terminating components and captures their real exits and stdout/stderr. Nonempty stage directories are rejected. For resource-limited foreground tools, the exact same stages can be executed sequentially, using one output directory:

```sh
python research/WEB_B01_RELAY_20260913/GOAL20B_20260916/inner_adjoint_completion_v001/code/replay.py --out /tmp/goal20b18-replay --phase construct
python research/WEB_B01_RELAY_20260913/GOAL20B_20260916/inner_adjoint_completion_v001/code/replay.py --out /tmp/goal20b18-replay --phase completion
python research/WEB_B01_RELAY_20260913/GOAL20B_20260916/inner_adjoint_completion_v001/code/replay.py --out /tmp/goal20b18-replay --phase reference
python research/WEB_B01_RELAY_20260913/GOAL20B_20260916/inner_adjoint_completion_v001/code/replay.py --out /tmp/goal20b18-replay --phase accept
python research/WEB_B01_RELAY_20260913/GOAL20B_20260916/inner_adjoint_completion_v001/code/replay.py --out /tmp/goal20b18-replay --phase identities
```

Choose either the complete invocation or the five phased invocations; do not run both into a populated directory. The two recorded computations used all five phased calls in each fresh directory, not two uninterrupted wrapper invocations.

## Expected values and complete output

Exact dyadic endpoints and fractions, not printed decimals, are authoritative.

```text
COMPLETE_TAIL_AFTER_RANKONE 256.7287544290079358832203833775243339083765431144557
FULL_ACTUAL_FORCING_FEE 0.00001741331570278209702080245030305306747195244622632104
FULL_ACTUAL_RHS_FEE 9.637711635614639974329389562374899877522501425422503E-22
FINITE_MATCHING 2.340867158730018141747961136841056926239237377048608E-48
FULL_REFERENCE_DUAL_AFTER_RANKONE 20.66458964350588429099874788256460450396879916670725
REFERENCE_ON_ACTUAL_HIGH_SOLUTION 0.06293560531886675297531773698267387426124753040150844
REMAINING_PHYSICAL_BRIDGE_BUDGET 0.4535346181464532256989483636594081615158311873893341
FINITE_EXACT_CHECKS 5134 PASS
```

`run1/` contains one complete numerical copy: all259 polynomials, all low exact-moment intervals, finite matching errors, all259 infinite-tail energies, all128..511 reference radial records, the three complete outer coefficient matrices, both completed reference coefficient matrices, every all-mode tail/row budget, and finite identity checks. `replay_logs/` contains the second run's actual logs. REPLAY.json maps original execution directories to exported paths and records all16 numeric byte matches. No missing numerical object is replaced by its hash.

The output reference radial stage retains positive outgoing odd tails. Infinite inner tails are bounded by an identity, not by stopping the sequence at512. The remaining physical bridge is separate and must not be set to zero. New output does not certify F=0 or all c_fin=0.

## Export

WEB_GIT_PAYLOAD_V1; only the pre-existing authorized local publisher performs GitHub writes. EXPORT_READY/PUBLISH_PENDING is not a data commit or a readback receipt. Increment contains no old ZIP, credentials, cache or publisher.

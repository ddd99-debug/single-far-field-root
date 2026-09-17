# Replaying the round20 final checkpoint

## Scope

This is the budget-end unresolved checkpoint. It is NOT a plane-wave construction,
not a certified physical Schur inverse, and not an independently reviewed proof chain.
The new calculation certifies an operator-norm quadrature/truncation channel for the
same actual endpoint, conditional on the hashed inherited author PDE evidence.
It does not evaluate the finite node values or assemble a physical matrix.

## New calculations only

From this version directory:

```sh
python code/certify_inward_coefficient.py --root "$PWD" --out replay/acceptance
python code/verify_contour_identities.py --out replay/identities
```

These commands use the Python standard library. The copied round19 helper is imported
only for exact fraction interval and outward square-root primitives; its old main is
not executed. Every direct input is SHA-256 checked before use. Two parent endpoint
JSON identities are additionally checked against the full same-phase certificate.

The first command evaluates 28 strict scalar gates. Powers with large integer exponents
use repeated upward dyadic rounding at 512 bits; they do not construct or evaluate a
million-point PDE matrix. Output includes all collar/domain bounds, the complete
positive/negative alias sums, the full outgoing-mode tail, row-evaluation amplification,
and the source compactification interval. Q and L specify a proven exact-node formula,
NOT the number of node values or field modes numerically evaluated in this round.

The second command runs 830 exact finite regression checks. They test identities, not
an infinite-dimensional PDE, and do not constitute an independent audit.

## Remaining acceptance boundary

The selected full-row error is

    4e-24 + 7.767e8 * epsilon_node.

epsilon_node is still uncomputed. It must bound the finite-node value error as an
operator on the original weighted high-input unit ball, including background true-field
and true-root errors. For node coefficient errors, the relevant norm is
8*norm(e_y,2)+norm(e_x,2). A single mode's scalar error is not that norm.

The original physical amplitude functional remains separate and exact in the derivation;
its own numerical evaluation is not certified here. The whole primal/adjoint residuals,
physical stationary Schur center, nonlinear closure and original terminal remain open.

## Integrity and earlier work

The final ZIP carries the original round19 ZIP byte-for-byte, including its nested
round18 package and preceding campaign recovery materials. The package preserves proof,
code and raw output; it is not just a scalar certificate. Earlier package hashes and
nested-parent edges are listed in CAMPAIGN_ARCHIVE_INDEX.json. Such byte checks do not
independently validate the inherited mathematics.

```sh
python code/verify_archive.py /absolute/path/to/WEB_B01_GOAL20_ROUND20_FINAL_CHECKPOINT.zip
```

The final status is CAMPAIGN_STATUS=BUDGET_EXHAUSTED_UNRESOLVED. No further automatic
research round is authorized by this checkpoint. Local RH remains paused. Publication
facts, distinct from mathematical status, are in publication/REMOTE_STATE_READBACK.json.

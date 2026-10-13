# Independent complex-monomial reconstruction — working proof

Advice only. Accepted input: fact 5c672a0e2a039ba2, as carried by the allowed
complete statement/proof. No Stage10 author material has been read. This
document is intentionally saved early and will be completed before freeze.

The reconstruction begins with the formulas in FIRST_FORMULA.md. It works
with finite one-sided jets of the original coefficient-one plane-wave fields
on the exposed common-fluid quadrant only. It does not construct an actual
field from formal data, extend equality to hidden common-fluid components,
or replace either full original boundary condition. Every actual wall
coefficient through degree seven is retained; later coefficients cannot enter
the row being computed.

## Current gaps at the early save

1. Write and prove the explicit finite complex coefficient recursion.
2. Supply a complete finite formula for the lower load, with no unspecified
   collection of remaining terms.
3. Audit Q0–Q4, transport normalization, and the C-shift propagation.
4. Prove an all-n rational denominator bound and handle the n=2 collisions.
5. Run exact coefficient checks only through `pharos compute`, default tier;
   distinguish those checks from the mathematical proof.

The frozen version must explicitly state whether any of these remain open.

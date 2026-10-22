# Author audit, not independent review or native verification

The full derivation has been checked against these potential failure points.

1. **Second-wall signs and low origins.** U2 divides the actual wall
   shift by sigma_n h_n. At n=2 this sign is negative. The finite
   complex-monomial check found an audit-code omission of this sign,
   now corrected with the failed version preserved. Coincident signed
   modes and zero sine modes remain included.

2. **C propagation.** Keeping C4 fixed does not keep the old function
   y_n fixed. Its precise change is eta z_(n+2)(0), with the full
   primitive and all subsequent derivatives. This makes the complete
   six-section difference the shifted second-row chain. The exact
   equal normalization denominator is c_(n+6)h_(n+6).

3. **C4 propagation.** Its full origin n+4 chain includes the degree
   n+6 canonical second section and degree n+7 response. The period
   is its first obstruction, zero on D0.

4. **Local versus integrated formulas.** No removable factor from an
   integrated Stage10 rational expression was cancelled in a pointwise
   source. All local E1/E2 functions are generated from the full finite
   recurrence. All primitives are retained before further differentiation.

5. **Delays in the all-degree recursion.** The degree d free sine
   function is transported by the terminal degree d+2 row. Its period
   has nonzero diagonal at constant b_(d-4), namely O2_(d-4);
   the nearer b_(d-2) response is the zero first period.
   This is the reason one new constant can pay for each non-root row.

6. **Interval columns are not admissible periodic columns.** They are
   finite algebraic devices with primitives based at 0. When an earlier
   period fails, that column may be nonperiodic. The matrix implementation
   carries it as a linear expression and imposes all accumulated rows.
   The smooth-periodic sufficiency induction is made only after lower
   sections and their derivatives are periodic. Endpoint value matching
   alone is not asserted sufficient for nonperiodic forcing.

7. **Finite kernel, not asserted rank.** Non-root substitution is
   performed in every previous section and primitive. Root equations
   are retained without assuming their independence. The explicit
   finite path sum has denominators only at non-roots. After the last
   root every new period determines a still-pending constant, so no
   further constraint on the retained root parameters appears.
   This sufficiency step is the main target for an outside whole review.

8. **Physical scope.** Actual-field injection uses the freshly read
   finite-order and two-real-phase accepted inputs. Formal construction
   asserts neither convergence nor realization. Nonzero K/Schur pairing
   is an additional geometric test; it has not been deduced from the
   original equal-data assumption. General CB remains open.

All statements on this page are author checks. They do not replace
fact_submit, and no release for that action has been received.

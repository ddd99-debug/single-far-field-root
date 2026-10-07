# C098 AUTHOR A result

Terminal verdict: CHECKPOINT

The complete fixed K=40 sphere field is nonzero on BOTH axial rays for
every dimensionless radius **5 <= t < 40**, by the accompanying all-mode,
outward-rounded numerical certificate. This is a source-specific finite
interval exclusion, pending independent code/proof review. It is not a
whole-ray exclusion or a decision of the inner-wall seed.

The exact coverage is699 closed rational cells[j/20,(j+1)/20],j=100,...,798,
followed by a separately certified quotient collar[799/20,40]. The quotient
removes the known outer factor t-40 analytically; only t<40 is excluded for
F itself. Both axes passed every cell. Retained orders0..700 are accompanied
by a bound on ALL orders>=701 and a complex-disk Taylor remainder; exact
BigInt rounding encloses every numerical operation. See
CERTIFICATE_STATEMENT.md, DERIVATIONS.md and the raw certificate files.

At the isolated radii t=1 and t=1/2, a separate1000-decimal,7601-order
rounded calculation with all derivative tails certifies F_+,F_- nonzero
and Im(F'' conjugate(F'))<0 in the positive-radial convention. These are
point certificates only. They cover no interval between those points.
On the negative physical axis the signed adjacent-derivative product has
the opposite sign; the zero condition remains invariant.

Every zero order, including odd degenerate orders, is excluded on the
certified interval because the field itself is nonzero. Outside it, all
finite odd orders and the full phase condition remain open. No root has
been fabricated, and no common two-phase zero has been identified.

## Exact analytic work

1. A normalized complete series avoids underflow of actual source
   coefficients and provides all derivative formulas and full tails.
2. Independently checked entire-function and outer-quotient formulas agree
   with the focused lead material. Both summed axial functions have a
   complex essential singularity at0; no highest finite multipole applies.
3. The exact radiation difference
   (F_+-conjugate(F_-))/(2i) has a cubic-factorial singular series with
   explicit positive absolute-tail controls. Its bounded diagnostics
   explore t down to1/32, but they do not bound either full axis separately
   there or constitute an endpoint asymptotic theorem.
4. An explicit entire-function counterexample shows why exponentially
   small relative errors in individual high-order coefficients can
   dominate an oscillatory sum. The naive endpoint shortcut is rejected.

## First open arrow

Obtain a uniform summed nonvanishing or full odd-order phase exclusion on
at least one actual ray for **0<t<5**, including t decreasing to0.

No claim about another author's equatorial mechanism enters this result.
On the lead's closeout request, no further branch or precision enlargement
was started. All owned computations have finished, with actual failures
preserved. No verifier, nested agent, formalizer, Goal, Git, service,
account or archive action was taken. CB/SC and the whole seed are not
adjudicated by this author return.

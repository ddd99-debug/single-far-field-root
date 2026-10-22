# Author checks and limits of verification

Status AUTHOR_SELF_CHECK only, not independent or native verification.

The frozen statement/proof pair is the simple-zero residue exclusion.
It has these SHA-256 values:

- STATEMENT.md: b9a41fc67cd0b041b8a831322fc8f7b8e98d809c1c679d1bf7500e17869dac09
- PROOF.md: 97a510a2e8f4520b9f7a89493d9f3f6d2323d100411dd86918b7becf39125dc9

Checks performed while deriving the entire object:

1. Converted old normal coordinates and twist sign explicitly; the
   leading ratio is accepted baseline, not a newly submitted theorem.
2. Rebuilt the gauged tube operator through every term reaching degree
   n+4; no transverse cut-off of an actual field is imposed.
3. Removed all divisions by A and tau from the raw forcing. It is a
   smooth second-order linear expression in A at the actual zero.
4. Included both wall substitutions, the whole odd response of the free
   degree n+2 coefficient, and the still-free degree n+4 harmonic.
5. Checked n=2 explicitly in the angular projection formulas: H0=0,
   C0 projection=1/3, and no denominator n-2 occurs.
6. Checked the full k^2 contribution separately against the geometric R.
7. Used a signed integer-power local weight, so two-sided signs cannot
   be lost by inserting an absolute value into the ratio h_n/h_(n+2).
8. Defined residues through finite real Taylor coefficients, without
   requiring analytic geometry or complex continuation.
9. Proved complete local homogeneous and forced smooth matching; the
   same free constant joins both sides, and no flat solution is omitted.
10. Used finite boundary order of every actual real projection to make
    the local jet map injective and the origin cancellation finite.
11. Distinguished simple-zero local solvability from periodic/global
    solvability; the former does not imply the latter.
12. Proved that global leading arithmetic alone permits either zero or
    infinitely many origin indices. It is not an at-most-one consumer.

No computation was run: the new scalar matching and residue operations
have written proofs, and the complete finite-row algebra was reconstructed
from the full accepted5c derivation. The main-owned sub39 advice audit
was reported started; its result is not claimed here. No native verifier
was invoked and no new fact_id exists.

DERIVATION.md is a separate continuation beyond the frozen simple-zero
scope. Its full-tower flatness argument needs targeted checking before
promotion. It explicitly retains simultaneous flat tau/delta as open,
and states only necessary residue conditions at multiple zeros.

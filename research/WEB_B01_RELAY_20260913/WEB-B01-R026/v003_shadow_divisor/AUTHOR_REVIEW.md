# Author review — not independent

Completed checks: shadow boundary is compactly inside the existing outer domain, and its filled interior remains there;
Schwarz conjugation uses coefficients, not pointwise conjugation off the real axis;
real common zeros cancel in the phase quotient; boundary common zeros are handled by the meromorphic identity;
constant phase is excluded using the same full-boundary Helmholtz solution and the nonzero plane component;
no conjugated field is called outgoing; Blaschke quotient has no numerator/denominator cancellation;
the rational degree is 2*nu, not nu; the derivative numerator has degree at most 4*nu-2;
axis critical orders are doubled plus one, while each interior stationary point has two simple preimages;
source z!=0 is essential; derivative roots at common zeros cannot be counted before cancellation.

Main remaining independent-review obligations: the full-shadow topology, the exact boundary phase identity,
the constant-phase PDE step, and the phase-critical multiplicity transfer. The code tests only explicit algebra.
No actual unknown divisor or zero-point certificate was computed. No local RH or independent review was run.

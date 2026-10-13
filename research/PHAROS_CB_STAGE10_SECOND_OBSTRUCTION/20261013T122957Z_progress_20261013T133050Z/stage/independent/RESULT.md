# Frozen independent Stage10 result

Advice only, pending any future native verification by the main actor. The
first complete independent calculation is frozen before author exposure;
actual freeze UTC and all hashes are in FROZEN.json. No descendants or
submission were made. No OS isolation was available.

## Main reconstruction

For every positive even n, including n=2, PROOF.md gives an explicit finite
complex-monomial formula (7.3) for the entire degree n+6 lower load. Its
finite partition sums include all actual wall coefficients through seven;
Q0--Q4 are derived from the accepted exact conjugate operator. The complete
forced z_n(C), every descendant through n+5, and new y_n are retained.

With a7,b7 the actual seventh coefficients of f1,f2 in (t,f1),(-f2,t),

    G_n(C)=a7+b7+L_n(C),
    raw residual at y=0 = n(n+6)h_n G_n(C),
    Lambda_(n+4)y_n=-n(n+6)h_n G_n(C),
    P2_n(C)=[n(n+5)/(n+4)] int_0^L (w^2/tau)G_n(C).

The highest seventh-wall sign is a SUM. Each coefficient has normalized
weight one. The complete finite formula for L_n(C) is (7.3) with a7=b7=0
in its double wall sum; no other term changes.

The free-constant change is exactly

    G_n(C+eta)-G_n(C)=eta(n+2)/(n w) F_(n+2),
    P2_n(C+eta)-P2_n(C)=eta O_(n+2)=0 on D0.

A periodic degree n+4 representative change chi adds
(chi/h_(n+4))' to the normalized residual. These statements include all
descendants and the representative coboundary, rather than setting C=0.

## All-n structure

With n-independent geometry/primitive coefficients,

    G_n(0)=P(n)/[(n+1)(n+2)(n+3)(n+5)],  deg P <= 9,
    G_n(C)=G_n(0)+C(n+2)/(n w) F_(n+2).

This is proved directly from the finite monomial coefficients. The n+4
factor cancels when the terminal odd wall response is evaluated. No n-2
pole or double pole is needed. The n+2 factor must not be silently dropped:
the explicit local probes retain it. No interpolation in n was used.

## Actual checks

Exact indeterminate-n checks at two local geometry jets verify terminal
elimination, both walls through n+5, agreement with the accepted first load,
C propagation, the new y_n transport normalization, and the seventh-wall
sign. A separate n=2 Cartesian audit verifies every PDE row through degree
7, both actual graph substitutions, and the degree-8 residual projection.
Coincident monomials are merged; nonzero constant angular terms are retained.
All runs use the default `pharos compute` tier. Final source hashes and
full actual outputs are archived in `computation/` here.

For the varying probe the exact C=0 load at s=0 is

    (512n^7+9344n^6+48560n^5+33344n^4-422984n^3
       -1342496n^2-1570039n-688677)
          /[192(n+1)(n+2)(n+3)(n+5)].

At n=2 both implementations give -1966327/16128. These are error-detection
probes, not assertions of a realizable global D0 geometry.

## Exact limits

The generic lower load is supplied as a complete finite coefficient formula,
not as a coefficient-expanded partial-fraction numerator. The sharper
degree-seven numerator bound observed in the probes remains unproved.
No formal-to-actual realization, nonvanishing on an allowed family, new
uniqueness statement on D0, or native correctness acceptance is claimed.

The initial arithmetic check stopped at an equality assertion comparing a
rational-field element with a Python integer; the exact difference was one.
That comparison was corrected without changing the mathematical formula.
The failure record is retained. The actor now exits without opening author
material, comparison files, or launching a further stage.

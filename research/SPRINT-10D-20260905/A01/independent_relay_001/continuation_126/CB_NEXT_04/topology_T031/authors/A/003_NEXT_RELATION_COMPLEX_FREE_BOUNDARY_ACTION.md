# A003 — exact next mechanism: complex two-wall free-boundary action

Author research; same nested sufficient subclass of J031 as A001. A001/A002 phase filtering is now marked OLD/PREPARATION by the exact T028/T029 predecessor reads, not a new T031 result. No additional phase-lift proof is pursued. Zeros, circulation and every chamber resonance remain allowed below.

## Concrete correlated field/geometry mechanism

Take two unknown strictly separated nested lawful materials, closure(D1) subset D2, and a fixed large enclosing sphere Sigma=boundary(B_R). Let Omega=D2 minus closure(D1), A=B_R minus closure(D2). Unknown complex fields are v on Omega and u on A, zero on all their material-facing walls. The whole outer condition is

    (partial_r-Lambda_out)u=g,
    g=(partial_r-Lambda_out)p,

with the fixed coefficient-one p. Lambda_out is the full outgoing DtN on Sigma, no mode deletion. The unknown v is an arbitrary complex Dirichlet chamber field, not a chosen real mode or nonvanishing amplitude. Normal derivatives on Gamma2 in the common orientation nu2 are a=partial_nu2 v from Omega and q=partial_nu2 u from A. A successful construction requires a=q, not equality of their magnitudes.

The proposed nonmultiplicative construction is simultaneous field/geometry stationarity of the complex bilinear action

    E = (1/2) integral_Omega (grad v.grad v-k^2 v^2)
        +(1/2) integral_A (grad u.grad u-k^2 u^2)
        -(1/2) integral_Sigma u Lambda_out u
        -integral_Sigma g u.                                 (3.1)

All products are bilinear, with NO conjugation. This choice pays the complex outgoing DtN and the exact incident forcing. It is not a minimization claim, a physical load assignment, or an assertion that a critical point exists. Field variations yield the full Euclidean Helmholtz equations and the stated whole outer condition. Real wall variations must make both real and imaginary parts of E stationary.

## First nonautomatic relations

For independent real normal wall velocities h_j nu_j, evaluated at a field-stationary configuration, the full shape derivative is

    delta E = (1/2) integral_Gamma1 b^2 h1
              +(1/2) integral_Gamma2 (q^2-a^2) h2,             (3.2)

where b=partial_nu1 v. Therefore free outer-wall stationarity imposes the complex equation a^2=q^2. Free inner-wall stationarity imposes b^2=0. The latter kills the chamber Cauchy data and is the first concrete countertest: the unforced two-free-wall action cannot produce the original-plane pair.

This is stronger than the warning that a real energy only sees a norm mismatch. It identifies the unpaid *inner-wall work term* even when a complex action has been chosen to retain phase. The full derivation and the test of volume/real-geometric constraints are queued in A004. No arbitrary new shape, finite matrix, high-mode truncation, inverse, near-root or computed residual is introduced.

## First unpaid quantity, precisely

If one tries to rescue (3.1) by adding a geometry term B(D1), it must supply

    delta B[h1] = -(1/2) integral_Gamma1 b^2 h1

at an actual critical configuration, while keeping the full outer square relation and then the actual Cauchy gluing. A real geometric term times a single complex constant supplies a fixed complex phase; that phase condition is being tested against the original traveling plane. A phase-dependent term cannot be prescribed from an unknown actual b and then declared to solve the construction.

## Scope

This is a concrete finite mechanism test on unknown whole geometries and fields. It neither replaces J031 by a toy model nor covers nonnested geometry. It has not produced a pair. The tested stationary construction may fail even though the original nested or general J031 problem remains possible. No independent acceptance is inherited from any predecessor.

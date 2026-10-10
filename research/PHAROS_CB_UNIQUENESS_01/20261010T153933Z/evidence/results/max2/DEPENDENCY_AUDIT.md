# Dependency and coverage audit for the queued orthogonal-loop candidate

Status: candidate only, no accepted fact_id. Current payload version: v2.

| Step | Input | Status and exact use |
|---|---|---|
| Equality on E | Full complex outgoing far-field equality; spherical harmonics and interior continuation | Included in proof; no hidden-component equality |
| Smooth common boundary jets | Own-wall smooth Dirichlet regularity and equality on the local exposed quadrant | Included; no homogeneous extension through material |
| Some finite jet | Signed-frequency finite-boundary-order proof from R007/R033 | Reproduced as an internal proof, not cited as a fact |
| All possible leading orders | Homogeneous normal polynomials, exact tube metric | Computation is written out, with no numerical or finite-order cutoff |
| First higher resonance | Degree m+1 solution and degree m+2 angular solvability | Main new proposed calculation; no fact status |
| Closed-loop restriction | Real scalar ODE, nowhere-zero twist | Explicit added hypothesis; phase and order conclusions confined to it |
| Twist-zero tests | Regular-singular scalar ODE at a simple zero; multiplication equation on a zero arc | Explicit narrower alternatives; multiple/flat isolated zeros remain open |
| Physical phase rank | Every real projection of the original plane response is nontrivial at infinity | Actual same p used; no incident derivative or new measurement |

All hidden fluid, original walls, source densities, and kernel multiplicities
remain present in the two original forward fields. They are not decomposed or
removed by this local argument. CB is not used to force a local invariant or
to assert reachability through hidden fluid.

The allowed new object coverage, if the candidate is accepted, is precisely
the orthogonal exposed-loop subclass failing one of the displayed geometric
tests. Rational pi/2 angles survive the old finite leading-jet screen, so
these tests do not merely restate irrational-angle exclusion. They do not
assume a simple Dirichlet eigenvalue. World novelty is UNKNOWN.

The first open mathematical arrow is exclusion of the full actual source for
the remaining compatible geometries, including every nonorthogonal loop.
The source direction and coefficient-one normalization have not produced a
global separation functional. Neither the original CB theorem nor SC is
claimed proved.

Submission scheduling: TASK and global finding ff0df62d53027d12 reserve the
initial verifier turn to max. max2 has not called fact_submit. After a later
explicit TASK grants a turn, rerun fact_search, retain or replace the
internal finite-order module with an actually accepted predecessor, submit
the complete payload, and perform the required fact_get(with_proof=true),
write-error check, verify-log preservation, and predecessor readback.

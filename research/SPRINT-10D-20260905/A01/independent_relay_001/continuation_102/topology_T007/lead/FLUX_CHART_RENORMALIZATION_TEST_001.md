# Lead test: repairing the scalar flux chart does not repair the full range

AUTHOR_RESEARCH. This is an exact diagnostic of the proposed projection change,
not an off-chart existence theorem or a new terminal exclusion.

Let (A0,B0,g0) be an ACTUAL full-zero state with smooth real walls, and suppose
its actual outer normal b0=partial_nuB U0 never vanishes on the real wall.
Use a fixed normal chart X0+r nu0 and fix mu=conjugate(b0) on the reference
wall. At the base, partial_r Re(mu U)=|b0|^2>0. Compactness and continuity
give local real root intervals with opposite endpoint signs. Whenever the
corresponding forward map is analytic on the declared complex neighborhoods,
the scalar analytic implicit construction applies there also, after taking
a sufficiently small neighborhood. This is a local result at a GIVEN state;
it does not produce an actual state or an angular width uniform along a path.

On the resulting complete real-component zero wall write

    mu U=i G, G real, hence U=i G/mu.

The physical shell flux, inner trace exactly zero, is

    0=Im integral_boundaryB conjugate(U) partial_nuB U dS
     =-integral_boundaryB G Re[(partial_nuB U)/conjugate(mu)] dS.

After pullback the exact Jacobian is included. At full zero its weight is
exactly 1, since conjugate(mu)=b0. Its linearization gives the weighted
mean-zero compatibility for the actual reduced derivative; if a nonlinear
reduced residual is constant in this chart, nearby positivity of the weight
forces that constant to vanish. These are the true deleted-row obligations.

This proves that a failing OLD flux coordinate is not by itself a physical
obstruction when an admissible new chart exists. But the new multiplier can
consume angular width and changes the normalization and all finite/tail blocks.
A real lower bound on |b0| does not bound the reciprocal on a preassigned
complex ellipse, nor the normalized inverse there. This test establishes
neither a uniform restart constant nor a fixed cokernel count after transition.

The limitation has an actual source-specific countertest. At the old round
seed u=.08, b0=e^(i chi)(alpha+beta zeta P3), with alpha,beta real and
zeta=u+i v, v=.1. For real s,

    |alpha+beta zeta s|^2
       =|zeta|^2 (beta s+alpha u/|zeta|^2)^2
            +alpha^2 v^2/|zeta|^2.

Thus b0 is uniformly nonzero on the entire real wall. This chart has strictly
positive radial derivative and a nondegenerate scalar flux weight. Nevertheless,
the true unit-plane variation has nonzero remaining two-row compatibility for
every chi at this parameter, as shown by the complete physical countertest in
PHYSICAL_FLUX_RANGE_COUNTERTEST_001.md. A lawful invertible change of residual
coordinates cannot change that physical non-solvability without Q controls.

Conclusion for this attempted repair: a new scalar phase chart can locally
repair the flux coordinate, but supplies no new solution of the remaining
full real phase equation. Treating its positive scalar derivative as a bound
on A_TT or its Schur core is the first unjustified arrow. This diagnostic does
not exclude other charts, exact local zero-control states at compatible lambda,
or global original-plane pairs. No new carrying theorem is adopted here.

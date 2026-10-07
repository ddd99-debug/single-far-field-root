# Complete proof audit in textual order

The full current statement and proof are frozen byte-for-byte in INPUT_PROMPT.md.
The exact attachment bindings are in ATTACHMENT_BINDINGS.json. No previous
verification verdict or private proof history was consulted.

The root first extracted the fixed k,d, coefficient-one physical normalization,
indicated original smooth one-sided bounded obstacle class with connected
exteriors, and the different scopes of Claims 1 and 2. The two obstacles in
Claim 1 are hypothetical equal-data obstacles; the two balls in Claim 2 are
components of one obstacle. No condition on discrepancy topology, boundary,
connectedness, or spectral multiplicity was introduced.

The root checked the Definitions, Lemma 1, Lemma 2, Lemma 3, the two parts of
Lemma 4, Lemma 5, Lemma 6, the arithmetic discussion, and the original-problem
scope in that order. Computational attachments were then read in their supplied
order and replayed in their declared dependency order. Supplemental independent
reviews ran concurrently; their chronological memory entries do not replace
this sequential root audit.

1. Definitions: current identity, local phase formula, integer degree, physical
   far-field normalization, and precise dependency scopes all match.
2. Lemma 1: regular-open relabelling yields a nonempty open subset of E. E is
   open and bounded. Equality is used only on G-infinity. Each boundary point
   of E is handled either on the original D2 boundary or on D1 via approach
   through G-infinity. Original-boundary regularity gives uniform C2 bounds.
   Connected-exterior analyticity and coefficient-one asymptotics exclude U
   and J vanishing on any exterior open set.
3. Lemma 2: the zero extension is Lipschitz by the segment argument, weakly
   divergence free by the level-set derivative property, and compactly
   supported. Unique complete flow makes E and its zero-free part invariant.
   Mollification transfers volume preservation; finite-volume recurrence
   applies on an invariant ball. Positive phase speed during recurrent visits
   produces unbounded lifted phase. Short closures inside a local phase chart
   then give an actual nonzero integer period.
4. Lemma 3: mean-L2 area normalization, scalar/vector harmonic estimates,
   outgoing finite polynomial, positive square, radial-gradient identity,
   monotonicity, and all-degree tail bounds check exactly. Independent rational
   reconstruction reproduces all finite/tail/total/margin data.
5. Lemma 4, finite boundary part: W is an exact plane-plus-outgoing field.
   Node residuals are outwardly enclosed. The ellipse avoids every singularity
   and branch cut; finite majorants bound incident and cross-center terms.
   Chebyshev aliasing and cardinal-polynomial bounds yield a uniform continuous
   residual on the complete spheres, including poles.
6. Lemma 4, physical transfer: cross-trace maps contract in the specified
   product mean-L2 norm. The Neumann inverse constructs exact exterior
   corrections; smoothness of separated cross-kernels gives smooth densities
   and classical zero trace. Outgoing uniqueness identifies the physical
   solution without any interior nonresonance assumption. Full-box radius
   comparisons and extension constants give the stated field/gradient errors.
7. Lemma 5: the exact preconditioner and full-box analytic derivative intervals
   yield the strict mapping and contraction inequalities. Banach gives a
   unique interior zero, and the determinant homotopy fixes its positive sign.
   Axisymmetry makes its rotation a simple nodal ring. The current
   linearization and cylindrical divergence yield a streamfunction with
   definite Hessian. A local normal form gives closed regular ovals and
   finite periods; their rotations fill a positive-volume open solid torus
   apart from the stationary ring. Transverse linking loops have degree +1.
8. Lemma 6: the orthogonal coordinate map and k scaling preserve the exact
   incident amplitude, Helmholtz equation, sound-soft trace, outgoing
   normalization, periodic trajectories, positive volume and phase period.
9. All accompanying source: real/complex interval operations, Taylor bounds,
   Hankel/Legendre values and derivatives, node geometry, ellipse estimate,
   pi/exponential comparisons and exact postprocessor assertions are sound
   for the supplied data. The source-by-source audit is INTERVAL_AUDIT.md.
10. Scope: neighboring periodic tori have nonzero trace. No additional complete
    complex-Dirichlet boundary, equal-data second obstacle, unrestricted
    uniqueness resolution, global novelty, Lean proof or backend attestation
    follows or is claimed.

The full deductions behind points 1-3 are retained in helpers/claim1/RESULT.md;
points 4-8 in helpers/analytic/REPORT.md; point 9 in INTERVAL_AUDIT.md. The root
read and independently checked these reconstructions. A source match,
successful process, model agreement, residual size or author status string is
not the basis of acceptance.

No first unsupported line was found in the two scoped claims. Critical errors
and gaps are both empty. The one first open original arrow remains exclusion
or exact realization of a bounded discrepancy region with full complex zero
trace for an original physical equal-data obstacle pair.

# Author audit of the final candidate

This is a same-author read-through, not an independent verifier run. It records the final checks before freezing.

1. The sphere coordinate chart is used only near the equator for distributions. The complex-s generating function is defined by the Bessel power series, so there is no branch assertion about a globally chosen sqrt(1-s^2).
2. The finite Taylor formula integrates exactly to the displayed factorial weights. The Cauchy bound controls the tail from n=201 onward on [-1,1]; integration cannot increase the sup bound. Odd powers vanish on integration.
3. The complex plane-wave vector on |s|=2 has Euclidean norm at most 3. The same factor controls the full spatial-gradient norm. The exponential bound uses 2|z|+sqrt(5)rho<=3|x|, not the false estimate 2+sqrt(5)<=3.
4. Both zero collars lie inside the chosen R ball; the elementary derivative bounds have been recomputed with exact rational arithmetic. The radial derivative remains nonzero, and uniqueness patches the analytic root graphs globally.
5. Negativity is proved on the entire annulus using the two collars plus the interval between them. No conclusion about its sign is based solely on closeness at two surfaces.
6. The nonmeasure test has all lower normal derivatives zero at s=0 and the top derivative nonzero. Its C^199 norm tends to zero, giving exact distributional order 200. All equatorial arcs can be tested, so support is the full equator.
7. The physical difference-kernel injection uses the inner obstacle's field on the annulus. Equality of far fields is first used outside the outer obstacle, where both are defined. The zero trace at the outer boundary then follows by continuity. No equality in a hidden component is needed for this nested pair.
8. The quotient proof of eigenspace dimension uses strict positivity and the verified nonzero gradient at both boundaries. No unproved spectral simplicity is inserted.
9. The strict-hemisphere assertion remains unresolved. The negative-current ball is not a zero-boundary domain. The equatorial example is not strict-hemisphere-supported and is not a finite measure.
10. The entire-physical-field gap is stated explicitly; the constructed two obstacles distinguish every original coefficient-one single plane wave. No original uniqueness theorem or equal-data counterpair is claimed.

No further arithmetic run is required by the last prose clarification of order 200; the retained run covers all numerical inequalities used.

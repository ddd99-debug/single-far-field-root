# Retained L72 escape-step accuracy limitation

The executed ESCAPE_L72_PHYSICAL_ENCLOSURES.json certifies strict actual endpoint decrease. Its derivative slope enclosure is (−1168.406,617.790), so this L72 error budget does not certify the sign of the actual derivative. The JSON field `strict_first_order_descent:false` means **the strict-sign certificate did not pass**; it does not assert that the physical derivative is nonnegative or that no direction exists.

The actual J error bound is approximately4.9194, dominated by the current plus trial's complete-wall derivative error b1≈2.88354e−5. The finite remainder enclosure is correspondingly loose; its negative lower endpoint is merely a reverse-triangle lower estimate and may be replaced by zero. No negative norm is asserted.

This is a missing-accuracy finding, not a false mathematical claim, optimizer failure, or impossible physical correction. The endpoints and every old L72 source/output are preserved. The executable repair uses L96 outgoing trials on exactly the same two endpoint geometries and integrated complete-wall L² residual norms; no incident, parameter, target or shape family is changed.

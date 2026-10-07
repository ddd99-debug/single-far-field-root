# Original-problem working blueprint: phase 002

This file is an unverified working record for the original target. It was not submitted as a complete proof. The two independently verified proofs are explicitly scoped and live in first_order_verification/ and second_order_verification/.

# Supporting result: full first-order insertion

## statement
For the complex dipole on its first two zero spheres, the exact plane insertion direction admits smooth real velocities and a common outgoing first field, including all angular modes and critical poles.

## proof
The complete proof, interval source, infinite-tail estimates, exact scaling and real native verifier response are preserved in first_order_verification/blueprint_verified.md and RESPONSE.json. This is a theorem about an auxiliary incidence and its first derivative.

# Supporting result: exact second-order range criterion

## statement
For the affine incident path, complete smooth second-order physical jets exist exactly when the explicit self sequence x_l is rapidly decreasing. All homogeneous first-order freedoms, paired sectors, poles, interior source reproductions and full far-field jet identities are included. The exact sequence satisfies x_20>7e14; any such jet has normalized inner acceleration exceeding 7e13.

## proof
The complete selected statement and proof, corrected interval programs and actual native verifier response are preserved in second_order_verification/blueprint_verified.md and RESPONSE.json. This theorem does not decide the rapid-decay condition or assert a nonlinear family.

# Main target: original complete problem

## statement

# A fixed-incidence inverse obstacle problem

Fix the already specified real number k > 0 and direction d in S^2. Work in R^3.

An admissible obstacle is a bounded open set D with C-infinity boundary and connected exterior G_D = R^3 \ closure(D). Do not assume that D itself or its boundary is connected. There is no convexity, analyticity, star-shapedness, symmetry, nesting, diameter, spectral-multiplicity or finite-parameter restriction.

The incident field is exactly p_d(x) = exp(i k x dot d), with coefficient one. For each admissible D, let U_D = p_d + u_D^s be the physical sound-soft solution: (Delta + k^2)u_D^s = 0 in G_D, U_D = 0 on boundary(D), and u_D^s satisfies the outgoing Sommerfeld radiation condition. Use the same far-field normalization for every obstacle. The measured data are the full complex function U_D^infinity(hat_x; d, k) for every observation direction hat_x in S^2.

Resolve either of these exact alternatives:

A. For every admissible D1,D2 at these fixed k,d, equality of their full complex far-field functions implies D1 = D2.

B. Construct two distinct admissible D1,D2 for these same fixed k,d and this same coefficient-one plane wave with exactly identical full complex far fields.

A real-analytic counterexample is acceptable because it belongs to the stated smooth class. A theorem restricted to a special class is only a scoped result, not alternative A. Coordinate rotations or scaling may be auxiliary normalizations only if their exact transformation back to the fixed target, including incident amplitude and far-field equality, is proved.

No replacement by a different incident field, several incidences, several frequencies, arbitrary boundary data, near-field measurements, intensity-only data, approximate equality, finite-mode matching or floating-point residual is a terminal solution. Auxiliary models may be used to test a mechanism but must be labeled as auxiliary and not substituted for the physical problem.

## proof

The original alternatives remain unresolved. No complete proof of A or exact admissible counterpair for B has been obtained. The first open arrow on the researched continuation route is to determine whether the exact self sequence belongs to the two explicit dipole-tilt Hankel sequences plus rapidly decreasing sequences. TILT_REPAIR.md gives that endpoint-preserving repair and the full formula. A resolution of this local second-order question would still leave the actual nonlinear path and original endpoint obligations. No scoped verifier pass is promoted to the original theorem.


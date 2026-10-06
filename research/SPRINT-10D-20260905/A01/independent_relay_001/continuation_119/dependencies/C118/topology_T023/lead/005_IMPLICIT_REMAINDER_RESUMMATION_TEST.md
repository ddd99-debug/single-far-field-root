# Different direct attempt: retain the implicit own-exterior remainder transport

AUTHOR_RESEARCH / attempted analytic mechanism, not a new inverse theorem. This starts with the same actual S_b and explicit U0, not a hypothetical new state. It tests whether the t times remainder transport in A009 can be used BEFORE the full real response, instead of merely estimating it by old constants.

Let H_i=h_i/t, Tbar_i=T_i/t and Rbar_i=r_i/t^2. The original own-exterior identity, before the real/imaginary split, is

    r_i=t h_i N_i V_b-h_i Lambda_i(a_i h_i-r_i)
                  -T_i.grad(a_i h_i-r_i)+J_i.

Here V_b=p-q0+d_b.Q, each Lambda_i is outgoing on its OWN exterior, and separate U0 traces have NOT been zeroed. Dividing by t^2 gives the complete boundary equation

    [Id-t H_i Lambda_i-t Tbar_i.grad] Rbar_i
       =H_i N_i V_b-H_i Lambda_i(a_i H_i)
                      -Tbar_i.grad(a_i H_i)+J_i/t^2.       (L5.1)

The left acts on the actual complex trace. All operators remain full angular operators; the imaginary outgoing part has not been discarded. Combining Rbar by -Rbar_B+E Rbar_A gives the physical R*/t^2, with its compatibility inherited from the whole source/shape identity. Individual Robin-type equations are not replacements for that matching equation.

## Attempted gain and exact failed estimate

The tempting step is to invert the left by a Neumann series using the small factor t. This is not justified by the paid conormal estimate: Lambda is order one, and tangential differentiation is order one. At a fixed analytic width it maps a higher-order trace space to a lower-order one, rather than having a bounded small norm on A^(1/4). For width loss delta the elementary Cauchy estimate costs a reciprocal delta (plus the actual multiplier/geometry costs). Repeated terms cannot each consume the same spare width. Small real displacement t||H|| does not repair this same-space mismatch.

As an EXACT calibration of the failed inference, on a round sphere Lambda P_l=(H_l'(R)/H_l(R))P_l and the physical outgoing eigenvalue has leading -(l+1)/R for large l, from the full C095 radial expansion. A constant nonzero real H therefore makes t H Lambda unbounded at fixed polynomial analytic order, however small tH is. This only refutes 'small coefficient gives a bounded same-space Neumann perturbation'. It is not a counterexample using the actual generated H at S_b, not a statement that Id-tH Lambda is noninvertible, and not a new stage theorem.

For some signs a Robin-type inverse could instead gain a derivative. But the actual H_i is a generated wall profile, not a prescribed positive constant; no sign condition or complex elliptic/zero-free margin for this operator is supplied by the current full state proof. Even a real-slice sign would not establish the exact critical-width analytic bound and both-pole behavior. The prospective inverse must be built from the actual coefficients and outgoing problem, with source-specific right side and full norms, rather than declared from a principal symbol. No such bound has been obtained in this attempt.

This is distinct from applying the seed reduced inverse, and it directly tests the explicit t transport in A009. Its first unsupported substitution is the SAME-space Neumann inversion of L5.1. Preserving the terms reveals a possible Robin-type research problem, not an obstruction to the original physical response. The old forward estimate of r_i via U-U0 already avoids this inversion and supplies only the known old-domain bound.

No public theorem, new computation, altered source, new geometry, or physical state is imported. The radial calibration is read from the complete C095 outgoing recurrence and large-degree bounds, not a finite highest multipole.

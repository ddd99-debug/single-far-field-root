# Normalized scoped candidate: physical backflow

Fix any prescribed real k>0 and d in S^2. There exist positive radii a, epsilon and a unit vector e perpendicular to d such that the two closed balls with centers 0 and a(e+d) and radii a and epsilon are disjoint.

For D=B_a(0) union B_epsilon(a(e+d)), the exact physical sound-soft total field U=exp(ik x·d)+u^s with coefficient-one incidence, wavenumber k, and outgoing scattered field u^s satisfies
Im(conj(U) grad U)·d<0
on a nonempty open subset of R^3 minus closure(D).

D is bounded and open, its boundary is real analytic, and its exterior is connected. The construction does not assume a connected obstacle or boundary. The proof uses exact boundary integral equations and controlled analytic operator remainders with sequentially chosen radii; its floating scans are not certificates and are not premises.

Complete proof: helpers/physical_flux_test.md, Lemmas 1--4 and Theorem 6. That file also contains a separate proof that real and imaginary parts of any physical total field are independent on every nonempty exterior open set.

This theorem refutes unconditional pointwise forward-current positivity. It does not construct a bounded exterior region with zero total-field boundary, does not refute positivity conditional on such extra geometry, and constructs no equal-far-field pair. The original inverse problem remains unresolved. This is an author candidate for the controller's fresh native verifier, not an already verified result.


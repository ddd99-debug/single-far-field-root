# Author-level endpoint scaling check for the two-scalar inverse

This is a root derivation and research-control interpretation, not a separately submitted fresh theorem. It is not added to the frozen native request's acceptance scope.

On any fixed finite-dimensional admissible geometry chart r, write z(r)=Q G(r) and J(r)=||z(r)||^2/2. The actual smooth response derivative gives

    |DJ(r)[h]| = |Re <z(r), Dz(r)[h]>|
                <= sqrt(2 J(r)) ||Dz(r)|| |h|.

For the selected two-coordinate map F=(J,M), the smallest singular value of DF is at most the Euclidean norm of its first row (apply the minimum characterization to DF* and the first coordinate vector). Hence

    sigma_min(DF) <= ||DJ|| <= sqrt(2 J) ||Dz||.

At an exact zero with bounded smooth response derivatives, DJ=0 and the two-scalar derivative has rank at most one. Thus a recommendation to continue the local rank-two inverse toward zero must NOT demand a positive uniform lower bound for that unscaled smallest singular value all the way through J=0. Such a demand is incompatible with the quadratic definition of J.

The unresolved useful estimate would instead control a suitably scaled right inverse or the integrated geometry cost for the remaining residual reduction, together with the legal endpoint geometry and complete physical fields. The native finite-step inverse gives local control but does not supply this continuation estimate. This check does not prove a descent path or an obstruction to every path.

For example, a bound of the form sigma >= c sqrt(J), if actually proved on a constrained path with the appropriate uniform response and geometry estimates, would have a different implication from sigma >= c>0. Neither lower bound is established here; no hypothetical path is assumed to represent arbitrary original pairs.

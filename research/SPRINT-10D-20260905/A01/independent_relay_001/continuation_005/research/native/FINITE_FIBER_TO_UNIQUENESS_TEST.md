# Testing the new finite-fiber result against a global inverse argument

RH_MODE=RETHLAS_ONLY; root continuation005 derivation while the complete global-structure packet undergoes native verification. This file is a route diagnostic, not an added premise of that frozen packet or a claim of original uniqueness. It has not received a separate native verification call.

## Proposed physical route

The new bound on every boundary-component stratum suggests trying to upgrade finite ambiguity to uniqueness by local shape injectivity and continuation in a connected shape space. The concrete hoped-for implication was:

    injective infinitesimal shape response + finite fibers
    + connected shape parameters (even adding properness)
       => no two distinct obstacles share the full fixed-incidence far field.

There are two separate issues: proving the physical regularity/properness needed by a global inverse theorem, and whether the stated abstract implication is true at all.

## Conditional infinitesimal calculation

Let a smooth obstacle deformation have continuous normal velocity a on the full boundary. Assume its scattered-field derivative w exists and satisfies the usual differentiated problem

    (Delta+k^2)w=0 in G_D,
    w= -a partial_n U_D on partial D,
    w outgoing.

This differentiated problem is an explicit hypothesis here; existence of a differentiable shape map in a particular topology is not imported without a proof.

If the far-field derivative is zero, outgoing uniqueness gives w=0 in G_D. Hence a partial_n U_D=0 everywhere on partial D. The normal derivative g=partial_n U_D cannot vanish on an open boundary patch: since U_D itself is zero there, zero extension through that patch is a weak Helmholtz solution in a full ball (both the value and normal derivative jumps vanish). Interior elliptic analyticity/unique continuation then gives U_D=0 near the patch, and connected exterior continuation contradicts the coefficient-one plane wave at infinity. Thus {g!=0} is dense in the boundary. Continuity of a gives a=0 on the entire boundary.

This establishes an infinitesimal injectivity consequence under the displayed differentiability hypothesis. It does not show that the image of the shape map is a manifold, that the derivative is onto, that the inverse is continuous in an unrestricted topology, or that different remote shapes cannot have the same image.

## Exact counterexample to the proposed abstract implication

Define the real polynomial map

    T:R -> R^2,  T(t)=(t^2-1, t(t^2-1)).

Its derivative is

    T'(t)=(2t, 3t^2-1).

It is never zero: if its first coordinate is zero then t=0 and the second coordinate is -1. Consequently the derivative is injective at every point, and the map is locally injective (at every point one coordinate has nonzero derivative and is strictly monotone in a small interval).

Every fiber has at most two elements because its first coordinate determines t^2. The map is proper: for a compact subset C of R^2, boundedness of the first coordinate on C bounds t^2 on T^{-1}(C); the preimage is also closed, hence compact in R. Its domain R is connected and simply connected. Nevertheless

    T(-1)=T(1)=(0,0).

All of analyticity, injective derivative, local injectivity, properness, connected and simply connected parameter domain, and finite fibers therefore coexist with distinct equal-data parameters. At the repeated point the two branches have different tangent directions, T'(-1)=(-2,2) and T'(1)=(2,2), and the image is not locally a single embedded one-dimensional manifold there.

## Scope and first failed implication

This exact polynomial example refutes the displayed abstract global-inverse step. It is not an obstacle, does not claim realizability by a scattering map, and does not refute physical uniqueness. It explains why the new finite-stratum theorem and the conditional local calculation cannot by themselves finish the original target. A valid physical upgrade needs an additional global restriction on the scattering image or the admissible continuation branches; none is proved here.

The original first open arrow remains exclusion or exact physical realization of two different admissible fillings behind the finite possible exposed envelopes. Finiteness, even with local injectivity, is not that exclusion.

## Reproducibility

Check the two polynomial coordinates, their displayed derivative, the first-coordinate fiber bound, and compactness of closed bounded preimages. No floating-point computation, external theorem search result or numerical certificate is used. The conditional PDE calculation states its differentiated-boundary hypothesis explicitly and does not assert an unproved shape differentiability theorem.

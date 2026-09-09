# Ellipsoidal Dirichlet eigenfunctions have global regular Helmholtz extensions

Complete scoped author candidate. No verification outcome is a premise.

For any positive real numbers a_1,a_2,a_3, any orthogonal matrix Q, any center c in R^3 and any k>0, define the solid ellipsoid

    Omega={x: sum_(j=1)^3 [(Q^T(x-c))_j]^2/a_j<1}.

The numbers sqrt(a_j) are the semiaxes. For EVERY complex weak solution

    u in H_0^1(Omega),       (Delta+k^2)u=0 in Omega,

there exists a unique function E in C-infinity(R^3) such that

    (Delta+k^2)E=0 throughout R^3,       E|Omega=u.

Thus E is regular and real analytic at every real-space point. This includes the entire eigenspace at k^2, all multiplicities, all three unequal axes, both kinds of spheroids, and the sphere. It does not require a separated representation, a simple spectrum, or a limiting argument in the axes. If k^2 is not an eigenvalue, the statement contains only the zero solution.

The proof establishes global regular extension in real space. It makes no claim of an exponential-type bound, a Herglotz density, or an extension-norm estimate uniform in shape or eigenvalue.

As an ORIGINAL-PHYSICAL-CLASS consequence, let D be any bounded one-sided C-infinity open obstacle with connected exterior G=R^3 minus closure(D). Fix the original k>0 and real unit d, and let

    U=exp(ikd dot x)+u^s,
    (Delta+k^2)U=0 in G,       U=0 on the whole boundary of D,

where u^s is outgoing. There does not exist any solid ellipsoid Omega of positive semiaxes, any center or orientation, for which

    closure(Omega) is contained in G
       and U vanishes on the whole boundary of Omega.

This conclusion requires containment of the entire closed solid ellipsoid, not merely its surface. It puts no symmetry, convexity, star-shapedness, connectivity of D itself, or connectedness of any pairwise common exterior into the original obstacle hypotheses. It does not exclude arbitrary closed zero surfaces, prove equality on hidden overlap components, or solve the original fixed-plane uniqueness/exact-pair alternative.

The complete proof uses:

- Standard analytic Dirichlet boundary regularity, with the full applicable primary theorem, definitions and proof read and precisely located.
- A polynomial-coefficient operator K commuting with the Laplacian and preserving every element of the fixed finite-dimensional Dirichlet eigenspace.
- Self-adjoint finite-dimensional diagonalization, replacing any unproved separation-completeness assumption.
- A smooth hyperbolic Cauchy construction beyond a genuine analytic collar, with finite-strip existence, uniqueness and all-order estimates proved by Galerkin approximation.
- The exact commutator equation propagating the Helmholtz residual from zero initial data.
- Ordinary Helmholtz analytic continuation and the impossibility of a nonzero globally regular outgoing solution.

The underlying ellipsoidal extension assertion was previously announced, with an exponential-type strengthening, in Khavinson's Seattle 2019 lecture, PDF page 17, crediting K–HSS and H. Render as unpublished. This known announcement is acknowledged; it is not used as a proof or claimed as a new discovery here. The present proof and scoped physical application are supplied in full in PROOF.md.

Tags: UNCONDITIONAL_FROM_STANDARD_ELLIPTIC_REGULARITY; ORIGINAL_PHYSICAL_CLASS_WITH_AN_EXPLICIT_SOLID_ELLIPSOID_IN_THE_EXTERIOR.

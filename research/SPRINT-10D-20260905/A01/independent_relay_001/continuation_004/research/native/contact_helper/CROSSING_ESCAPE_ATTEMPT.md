# Can exposed crossings be converted into a smooth nested pair?

RH_MODE = RETHLAS_ONLY. Bounded continuation helper; configured Astra/ultra. This is a new append-only attempt and does not modify CONTACT_REPORT.md or its completed artifact set. No additional agent or verifier was used.

## Exact question

Assume the original full physical equal-data hypotheses for D_1,D_2, and assume at least one exposed transverse intersection curve. The already developed contact argument makes its angle rational and constant along each connected exposed curve. Can union/intersection, sheet replacement, or analytic continuation produce a *new admissible C-infinity nested equal-data pair*, with the same k,d and coefficient-one incident plane wave?

The answer obtained is an exact nonsmooth nested reduction and a physical obstruction to local smooth repair. A smooth nested reduction is not established.

## Dependencies and visibility

The original problem is `data/relay001/original.md`. The load-bearing contact results and their precise PDE dependencies are in CONTACT_REPORT.md: exposed tangencies force identical boundary germs and normals, and an exposed common patch propagates over an entire connected boundary component. The parent's transverse-angle proof is needed only to label the crossing angles rational; none of the obstructions below depends on rationality.

Standard facts used are Rellich uniqueness, interior analytic continuation, local boundary graph geometry, smooth-boundary trace regularity, and uniqueness for the outgoing exterior Dirichlet problem. The explicit entire auxiliary Helmholtz example below is proved by elementary differentiation and is not imported from a paper.

# 1. Filled union gives an exact nested pair outside the smooth class

Let G_infinity be the unbounded component of G_(D1) intersect G_(D2), and put

    D_plus = R^3 minus closure(G_infinity).

Then D_plus is bounded and open, contains D_1 union D_2, and has connected exterior G_infinity. Its boundary is locally Lipschitz under the exposed contact classification already obtained.

To check the last assertion and the regular-open identity, take a point of partial G_infinity. It belongs to at least one original boundary. If only one original boundary is present, it is locally a smooth one-sided boundary. At an exposed common tangency, the two germs coincide with the same exterior side. At an exposed transverse point, a direction having positive dot product with both outward normals allows both exteriors to be written as upper graphs. Their local intersection is the epigraph of the maximum of two smooth functions. Its exterior side is connected and belongs to G_infinity, and its complementary interior is a Lipschitz hypograph. Thus locally there is no isolated slit or boundary piece of zero thickness, and

    closure(D_plus) = R^3 minus G_infinity.

This proves the claimed exterior identity. Filling the bounded complementary chambers is exactly what makes the exterior connected.

The common field U on G_infinity is the restriction of each U_j. At every boundary point its trace is zero because at least one original physical zero trace applies. It solves Helmholtz on the complete exterior and has exactly the same coefficient-one plane-wave incident term and outgoing scattered field near infinity. It is H^1 locally up to this Lipschitz boundary: near any point its restriction is controlled by the smooth one-sided original field. Consequently it is an actual sound-soft solution for the Lipschitz obstacle D_plus and has the original common far field.

This is an exact physical reduction:

    distinct crossing smooth equal-data pair
        -> nested equal-data pair (D_1,D_plus),

where the larger member is Lipschitz. At a transverse exposed curve, max(f,g) has different one-sided gradients, so partial D_plus is not C^1. The first failed line in the proposed *admissible smooth* union reduction is therefore the assertion that D_plus is C-infinity. It is false at precisely the crossing curves being tested.

This construction changes neither the incident field nor the full pointwise boundary condition. Its only failure relative to the target class is the new boundary regularity.

# 2. Exact physical obstruction to attached corner smoothing

Call a connected component Gamma of partial D_1 *crossed by D_2* if Gamma meets partial D_2 transversely somewhere. Then Gamma contains points in D_2 and points outside closure(D_2).

## Common upper bounds must leave every crossed component strictly inside

Suppose E is an admissible C-infinity obstacle with the same original far field and

    D_1 union D_2 subset E.

Then partial E is disjoint from every connected component Gamma of partial D_1 crossed by D_2, and likewise with indices reversed.

Proof. If p were in partial E intersect Gamma, containment D_1 subset E forces their tangent planes and outward normals to agree at p. Their common exterior is G_E, since G_E subset G_(D1), and is connected. Hence p is exposed for the equal-data pair (D_1,E). Tangency rigidity gives a shared open patch, and component propagation makes the whole Gamma an identical boundary component of E. But Gamma has a point in D_2, which lies in the interior of E. That point cannot also belong to partial E. Contradiction.

In particular the compact sets Gamma and partial E have positive distance, and all of Gamma lies in E. Thus any smooth physical common upper bound must enclose the *whole* crossed component with a positive collar; it cannot touch it and then depart.

This rules out the proposed operation of smoothing D_plus only in small neighborhoods of its corner curves while retaining exposed patches of crossed components elsewhere. Such an operation retains a nonempty open patch of some Gamma. If it preserved the exact far field, propagation would retain all of Gamma, contradicting enclosure of the other crossing obstacle.

The conclusion is about the complete physical boundary condition, not about the smallness of a shape perturbation or a far-field residual. An approximation to D_plus may have arbitrarily similar far field, but an exact equal-data smoothing of this attached kind is impossible.

## Common lower bounds have the analogous strict-separation requirement

Suppose E is admissible C-infinity with the same far field and E subset D_1 intersect D_2. If partial E met a crossed component Gamma of partial D_1, containment would again give a tangent contact. The common exterior of E and D_1 is now G_(D1), which is connected. The contact is exposed, and propagation would make all Gamma a boundary component of E. A point of Gamma outside closure(D_2) could not then belong to closure(E). Thus partial E is also disjoint from each crossed Gamma.

This does not prove that a smooth common upper or lower bound does not exist. It proves that either would need genuinely new closed zero surfaces separated from the crossed original components. It cannot be obtained by retaining old patches and rounding their joins.

# 3. Intersection has a separate field-compatibility gate

The natural complete candidate exterior for a set intersection is

    G_(D1) union G_(D2)
        = R^3 minus (closure(D_1) intersect closure(D_2)).

This union is connected because the individual exteriors are connected and have a common neighborhood of infinity. One would like to define U=U_1 on the first exterior and U=U_2 on the second. This is a valid single-valued solution if and only if the two fields agree on *every* component of their overlap G_(D1) intersect G_(D2). Equality on its unbounded component alone does not supply equality on bounded components by the identity theorem, whose domain must be connected.

The first unsupported intersection line is therefore:

    equality on G_infinity -> equality on every bounded common-exterior chamber.

It is recorded as missing evidence, not as a refuted statement for an actual original physical pair. No admissible original counterexample to this implication is claimed.

There is a precise conditional reduction. If the fields agree on all overlap components, and if D_minus=D_1 intersect D_2 has Lipschitz boundary and closure(D_minus)=closure(D_1) intersect closure(D_2), then the two fields glue to a physical solution on the complete connected exterior of D_minus. Its trace is zero on the entire intersection boundary, its incidence and radiation are unchanged, and its far field is the common original one. In particular overlap compatibility is automatic if the common exterior itself is connected. Even then, a transverse intersection gives D_minus a corner and the result is still outside the original C-infinity class. Arbitrary hidden tangencies can create additional regular-open or cusp issues, so those hypotheses of the conditional construction are explicit.

# 4. Recombination of the existing sheets cannot smooth a transverse switch

Locally, a C^1 embedded hypersurface contained in the union of two transverse smooth hypersurfaces must follow one sheet. It cannot enter along one and leave along the other: continuity of its tangent plane would require the two distinct limiting tangent planes to agree. Points lying only in the intersection curve cannot fill an open two-dimensional surface patch.

Consequently no smoothing of an exposed union/intersection corner can stay inside the union of the already known zero sheets. In the especially simple permitted geometric case where each original boundary is connected and *all* mutual intersections are transverse, a compact embedded smooth boundary assembled from the original sheets must choose an entire original component. It cannot select both intersecting components and remain embedded. Thus sheet recombination produces neither a third smooth obstacle nor a nested replacement in that configuration.

For multiple original components, whole-component selection can work only if the selected components do not cross and the complete exterior field and zero traces are independently supplied. The mere existence of crossing components does not give such a combinatorial selection. Hidden tangential identifications are not silently ruled out in this paragraph; the stronger physical attached-smoothing obstruction in Section 2 applies whenever the proposed new obstacle is a genuine same-data common bound.

# 5. Entire analytic continuation still does not supply a rounding zero surface

Here is an exact auxiliary test with a *closed* rational-angle crossing curve and an entire complex Helmholtz solution. It tests only the local analytic-continuation/smoothing implication, not the prescribed physical incidence.

Put

    N(t) = (3-t^2) sin(t) - 3t cos(t),
    F(r) = 15 N(kr)/(kr)^5 for r>0,  F(0)=1,
    V(x,y,z) = (x+i y) z F(sqrt(x^2+y^2+z^2)).

Taylor expansion gives N(t)=t^5/15+O(t^7), with only odd powers. Thus F is an entire function of r^2 and V is entire real analytic. Direct differentiation gives

    F''(r) + (6/r)F'(r) + k^2 F(r) = 0.

The polynomial H=(x+i y)z is homogeneous harmonic of degree two. The product identity

    Delta(H F(r)) = H [F''(r)+(6/r)F'(r)]

therefore proves (Delta+k^2)V=0 everywhere, including the removable origin.

Since N(pi)=3pi>0 and N(2pi)=-6pi<0, choose a root rho in (pi,2pi), and set R=rho/k. Every positive root of N is simple. Indeed N'(t)=t(sin(t)-t cos(t)); simultaneous N=N'=0 would first give sin(t)=t cos(t), then -t^3 cos(t)=0, which forces both sin(t) and cos(t) to vanish, impossible.

Near the entire compact circle

    C = {z=0, x^2+y^2=R^2},

the factor x+i y is nonzero and F has exactly its one simple radial zero. Hence the complete complex zero set of V in a sufficiently small tubular neighborhood of C is exactly the union of the plane z=0 and the sphere r=R. They intersect orthogonally on C, so the dihedral angle is the constant rational angle pi/2. The real and imaginary parts of V are independent on open neighborhoods away from its zero sheets, so this example also does not use local constant phase.

There is no smooth zero-sheet rounding between the plane and sphere in that tubular neighborhood: their union is the entire zero set there, and the tangent-switch argument applies. The field already has single-valued analytic continuation on all of R^3, so further continuation cannot generate the missing local zero surface.

This example has no physical pair of bounded obstacles and has the wrong far-field structure: V is O(1/r) at infinity, whereas a physical total field has its coefficient-one nondecaying plane-wave term plus an outgoing O(1/r) correction. It refutes only the auxiliary inference

    analytic continuation across a rational closed crossing
        -> a local smooth zero-surface rounding.

It does not refute original uniqueness or the possible existence of some distant new physical closed zero surface.

# 6. Strongest exact reduction and first open arrow

The full physical equation gives an exact nested equal-data *Lipschitz* upper obstacle D_plus. Any admissible smooth equal-data upper replacement must move completely off every crossed component and surround it with a positive collar. A common lower replacement likewise must avoid all crossed original components. Attached local smoothing and transverse sheet recombination cannot preserve the full physical condition. Global intersection gluing has an additional bounded-overlap compatibility gate, and even compatible intersections retain corners.

The first remaining open arrow for this attempted reduction is:

    the physical field of a crossing equal-data pair admits a new complete smooth closed zero boundary, separated from its crossed original boundary components, that supplies an admissible common upper or lower obstacle.

Neither rational-angle closure nor single-valued analytic continuation proves this arrow. The exact auxiliary construction shows why continuation alone does not provide local rounding. An actual proof of existence of the separated closed zero boundary, or a physical argument excluding all crossing pairs instead, is still required.

## Reproducibility and search record

There is no numerical claim or computational certificate. All formulas in Section 5 can be reproduced by differentiating the displayed elementary trigonometric expression and the homogeneous-polynomial product formula. Every geometric step is local graph geometry followed by the earlier explicitly scoped physical contact theorem.

Native theorem searches were executed for union/intersection obstacle reductions and entire Helmholtz spherical-wave zero sets. The first returned different measurement settings or medium/elastic problems. The second returned a spherical expansion lemma, arXiv:2111.13886 Lemma 2.3, but it was not imported: the explicit example is derived directly above. Built-in web fallback found general scattering identities and partial geometry results; none supplied the missing smooth nested reduction, and no result was used without its hypotheses. No new paper result is imported into this attempt, and no additional download, installation, model change, external workspace read, or verifier run occurred.

Terminal verdict: CHECKPOINT

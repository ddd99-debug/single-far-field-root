# Routes left after the nested shared-wall obstruction

Status: lead derivation and selection record. This is not an accepted construction or a replacement main theorem. It separates what the selected obstruction excludes from what a future attempt would actually have to solve.

## 1. What retuning can and cannot repair

The fixed-old-shell min–max argument raises each ordered comparison eigenvalue when a positive connector deletes an open part of the comparison fluid. This is a diagnostic at fixed old radii, not an obstruction to all shape retuning. The CB author's exact eight-mode calculation shows that independent real deformations of both old spherical walls span all 36 symmetric matrix coordinates on the explicit l=0 and l=3 resonant sector. Its exact integer rank computation and radial identities are retained in authors/CB/RETUNING.md and its evidence directory. No absence of additional old resonances or nonlinear finite-connector inverse follows from that calculation.

Even a complete restoration of a comparison eigenvalue is insufficient. For an actual coefficient-one plane total field U=p+s on a connected exterior, Re U and Im U are independent over R on every nonempty open fluid subset. Otherwise a nonzero real combination would vanish there, hence everywhere by continuation, whereas on x=rd it equals A cos(kr)+B sin(kr)+O(r^−1), nonzero along an unbounded sequence. Therefore a comparison Dirichlet realization of this field needs at least two real eigendirections. Membership in H₀¹ of a cusped comparison domain must first be established; this observation never supplies that membership.

The stronger T/P theorem makes all such spectral repairs irrelevant *within its precise class*: if proper nesting, connected smooth materials and exteriors, and an open common wall survive, the full original-plane port root remains empty. This conclusion includes changes of cylinder radius, both central radii, common remote-node parameters, and every resonant hidden mode. An algebraically equivalent port elimination preserves emptiness. It is not legitimate to eliminate a compatibility condition or replace the plane load by a chosen eigenfunction.

## 2. The remaining topological alternatives are real but not yet matched

A pair can escape T by moving every wall so that no open patch remains common, or by becoming nonnested. Small smooth global normal deformations preserve each material's diffeomorphism type and connected exterior. Thus this is a real geometric option in both the ball class SC and the genus-one CB class; it is not a proof of equal scattering.

For nonnested pairs, Rellich gives equality only in the unbounded common-fluid component. The explicit pair of smooth balls in authors/TOPOLOGY/ATTACKS.md has a bounded hidden common-fluid component; its intersection retracts to a circle and its union has disconnected exterior. Consequently neither intersection/union nor filling/splitting is an automatic reduction of an arbitrary original pair to T's class. Any such reduction would have to prove topology, every new wall trace, and equality of the actual outgoing field independently. The old fill/split sources absent from INPUT_MANIFEST are not audited or assumed here.

For SC, the capped-ring family is a concrete positive-thickness escape from retaining a complete torus: it is a ball, but both real caps and rims change its full response. The author's cap theorem excludes self-matching by arc length and proves that its actual central illumination and far field contain arbitrarily high azimuthal orders. Curving the caps or moving both devices globally may leave that theorem's hypotheses, but supplies no matched base point and no full nonaxisymmetric section. The old axisymmetric two-real-variable cokernel count and analytic coefficient norms cannot be carried over by nomenclature.

## 3. A direct physical test at the only automatic matched base point

There is always the diagonal D1=D2=D, but it is not the target. Here is a useful check on trying to bifurcate a non-diagonal pair from it. Let D be any fixed smooth bounded obstacle with connected exterior, p the same unit plane, U its actual field and g=∂nU on the material boundary. For a smooth real normal displacement h, the shape derivative w of the *actual* scattered field solves

    (Δ+k²)w=0 in G,  Tr w=−h g on ∂D,  w outgoing.

The trace follows by differentiating U_t(x+t h(x)n(x))=0 at t=0; tangential derivatives of U vanish on the wall. Differentiability follows on this fixed smooth family by pulling back the exterior variational problem to a fixed truncated domain, differentiating its boundedly invertible Fredholm operator, and retaining the unchanged exact outgoing operator on a remote sphere. This is a local fixed-geometry derivative, not a uniform inverse through a topology change.

Its far-field derivative is injective in h. If w∞=0, all-mode Rellich and connected continuation give w=0 in G, so h g=0 on the boundary. The zero set of g has no relatively open subset: together with U=0 such a subset would give zero Cauchy data, zero extension through a smooth patch as a weak constant-coefficient solution, and then U≡0, contradicting p+O(r^−1). Hence {g≠0} is dense. Continuity of h yields h=0.

For two moving copies of the same D, differentiating their far-field equality therefore forces h1=h2 at first order. Independent phases or independent incident waves would change this calculation and are not allowed. If an actual sufficiently smooth same-data family first differs at a finite Taylor order, the same argument at that first differing order forces that coefficient to vanish. This observation does not exclude a flat-in-parameter family or a pair with no path to the diagonal.

Primary source crosscheck: A. Kirsch, *The domain derivative and two applications in inverse scattering theory*, Inverse Problems9(1993),81–96, paper_id=Kirsch_1993_domain_derivative, theorem_id=Theorem2.1, arXiv id=not applicable, https://www.sam.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf . Its complete used statement is that for a C² obstacle boundary Γ and C² real deformation vector a, at fixed wavenumber and incident plane, the far-field domain derivative exists uniformly on the observation sphere and is the far field of the outgoing Helmholtz solution with boundary data −(a·n)∂nU. The fixed-domain variational proof pp83–87 was read, and the formula page was visually inspected after imperfect OCR. Our deformation is the pure normal a=h n in the smooth category. This is a standard diagnostic, not claimed as a new carrying result. The source's following injectivity discussion for vector deformations is not used to assert injectivity for tangential vector fields.

Crucially injectivity is not a lower bound. The far-field map smooths boundary data and has no asserted bounded inverse onto the desired response class. Thus this calculation does not prove local nonlinear uniqueness, nor does it create a usable off-diagonal matched seed. It identifies why an implicit-function invocation at the automatic diagonal base is not an established construction mechanism.

## 4. Reasoned selection and one first open arrow

The mature carrying contribution is the complete nested shared-wall obstruction, tested by exact edged-port gluing, together with the separately checked finite SC cap response. No topology-compatible positive-thickness matching mechanism has been established.

The one first open arrow is: obtain an exact full original-plane matching mechanism for a genuinely non-diagonal topology-compatible pair outside the nested shared-wall class, retaining every real wall, every angular order and all resonant port modes. The next decision is to abandon the nested shared-wall connector ansatz and require such a full response construction before any further topology surgery. This stage does not launch that continuation.

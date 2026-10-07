# Exposed tangential-contact rigidity

RH_MODE = RETHLAS_ONLY. Role: bounded history-aware helper, Astra/ultra. This report is an independent mathematical derivation for parent consolidation, with no helper verifier call. Its terminal status is CHECKPOINT because the original fixed-plane-wave alternative remains unresolved.

## Scope and inputs

The authoritative target is `data/relay001/original.md`, with the original fixed positive k, direction d, coefficient-one incident plane wave, bounded one-sided C-infinity obstacles, connected individual exteriors, whole Dirichlet boundaries, and exact full complex far-field equality. No new physical hypotheses are imposed below. Read access was limited to the four assigned problem/contract inputs, native memory, the three authorized local reasoning skills, public primary sources, and the parent's newly authorized Garofalo--Lin source text.

The proof gives a new necessary geometric constraint on any actual equal-data pair. A counterexample using a different incident field is neither constructed nor asserted. No computational claim is used.

## Elementary dependencies

1. A C-infinity function on a closed smooth half-neighborhood has a local C-infinity extension across its boundary. This extension is used only to define Taylor jets and compositions; it is never assumed to solve Helmholtz on the added side.
2. Hadamard division: if a smooth F vanishes on the graph z=f(y), then F(y,z)=(z-f(y))a(y,z) for a smooth a. In flattened coordinates the quotient is the integral of the normal derivative along a segment.
3. Constant-coefficient Helmholtz solutions are real analytic in the interior. A nonzero solution on a connected neighborhood therefore has a finite first nonzero Taylor term at each point.
4. A physical sound-soft field is C-infinity up to its C-infinity boundary. Equal full complex far fields give equality of total fields on the unbounded component G_infinity of the common exterior, by Rellich uniqueness and interior unique continuation.

The one non-elementary boundary finite-order input is stated and instantiated in the next lemma. Standard smooth extension, elliptic boundary regularity, and scattering uniqueness are distinguished from that input.

# lemma finite-order-boundary-jet

## statement

Let Omega lie locally on one side of a C-infinity embedded hypersurface through p. Let U be C-infinity up to this hypersurface, solve (Delta+k^2)U=0 on the Omega side, and have zero Dirichlet trace there. If U is nonzero on the connected ambient solution domain, it cannot have all one-sided derivatives zero at p. Its first nonzero Euclidean Taylor term P_m is homogeneous and harmonic, with m at least one.

## dependencies

Imported strong unique continuation statement: for a connected open Omega' in R^n, n at least 3, let A be a real symmetric matrix with Lipschitz entries satisfying lambda|xi|^2 <= xi^T A(x)xi <= lambda^(-1)|xi|^2 for some lambda in (0,1). If v is an H^1_loc weak solution of div(A grad v)=0 and, at an interior point x0, the integral of |v|^2 over B_r(x0) is O(r^N) for every positive integer N, then v is identically zero in Omega'.

Source: Nicola Garofalo and Fang-Hua Lin, *Monotonicity Properties of Variational Integrals, A_p Weights and Unique Continuation*, Indiana University Mathematics Journal 35(2), 1986, pp. 245--268. paper_id = GarofaloLin1986; theorem_id = Theorem 1.2(i); arXiv id = not applicable; primary URL = https://www.jstor.org/stable/24893906 . The parent's downloaded primary text `../sources/garofalo_lin_1986.txt` was read at the hypotheses and statements on pp. 245--247, the frequency setup in Section 2, and the doubling/SUCP proof on pp. 255--257. Infinite order here is the L2 condition (1.7), not a claim inferred from a numerical residual. The proof derives a local doubling inequality from an almost-monotone frequency, then iterates doubling against arbitrarily high-order decay.

## proof

If all complex derivatives vanish, choose a real component w of U that is not identically zero. Introduce a real auxiliary variable s and the harmonic lift v(x,s)=exp(ks)w(x). It satisfies Delta_(x,s)v=0 in four dimensions and has zero trace on the cylindrical smooth boundary.

Use boundary normal coordinates x=r(y)+t nu(y), with t>0 the solution side, and retain s as a tangent coordinate. The Euclidean metric in these coordinates has no mixed normal/tangential entries. The divergence-form coefficient matrix A=sqrt(det g)g^(-1) is smooth, symmetric, uniformly positive on a sufficiently small closed coordinate box, and block diagonal between t and the tangential variables (y,s).

Extend each of these diagonal blocks evenly across t=0 and v oddly. The resulting coefficients are Lipschitz and uniformly elliptic. The reflected function is H^1_loc and is a weak solution across t=0: the Dirichlet trace is zero, and the odd reflection makes the normal flux continuous; equivalently one may test using reflected test functions. There is no distributional surface source. All original boundary jets zero imply |v|=O(r^M) for every M in the reflected box, hence the imported theorem's infinite-order L2 condition. The theorem gives v=0 locally; interior unique continuation then gives w=0 on its connected solution domain, a contradiction.

Thus U has a finite first nonzero Taylor term. Take any smooth extension solely for writing this Taylor polynomial. Because the Helmholtz equation and every derivative of it hold on one side and extend continuously to p, its lowest-degree part gives Delta P_m=0. The zero trace gives m>=1.

## physical applicability

A physical coefficient-one plane-wave total field is not identically zero: otherwise its scattered field would equal -exp(ik x dot d) near infinity, which does not satisfy the outgoing Sommerfeld condition. Hence this lemma applies at every physical boundary point. It does not imply analytic continuation of U through an arbitrary smooth boundary.

# lemma no-repeated-tangent-factor

## statement

A harmonic polynomial P(y,z) divisible by z^2 is identically zero.

## proof

Write P=sum_j z^j p_j(y). Divisibility gives p_0=p_1=0. Harmonicity gives (j+2)(j+1)p_(j+2)=-Delta_y p_j for each j. Induction sets every p_j to zero. This proof applies to complex coefficients componentwise.

# lemma no-separated-tangent-zero-patches

## statement

Let f,g be real C-infinity functions near 0 in R^2 with f(0)=g(0)=0 and Df(0)=Dg(0)=0. Let F be C-infinity on z>=f(y), zero on z=f(y), and have a finite first nonzero homogeneous harmonic Taylor term P_m at (0,0). There cannot exist an open set E of base points, with 0 in its closure, such that g(y)>f(y) and F(y,g(y))=0 for every y in E.

The same conclusion holds for a smooth F on a full neighborhood if g>f is replaced by g!=f.

## proof

Take a smooth extension of F across the first graph, retaining its zero trace, and divide:

F(y,z)=(z-f(y))a(y,z).

The smooth function b(y)=a(y,g(y)) is zero on the open set E, because the factor g-f is nonzero there. For every multi-index alpha, D^alpha b is zero on E. Taking any sequence in E tending to zero and using continuity proves D^alpha b(0)=0. Therefore b is flat at zero. No positive density, interior cone, finite contact order, or analyticity of E is required.

Let Q_(m-1) be the first nonzero homogeneous Taylor term of a. Such a term exists and has degree m-1: since f has no constant or linear term, the first nonzero term of the product is z Q_(m-1)=P_m. In the composition b(y)=a(y,g(y)), the degree m-1 term is Q_(m-1)(y,0), because g(y)=O(|y|^2). Flatness makes this polynomial zero. Thus z divides Q_(m-1) and z^2 divides P_m, contradicting the preceding lemma.

## infinite-order and shared-patch cases

This proof also covers a nonzero gap g-f that is flat at 0 or supported in an arbitrarily thin cusp. It only uses an open departure set accumulating at 0. If f and g agree on an open patch and start to separate at its edge, that edge has equal tangents, and any departure set accumulating at it triggers the same contradiction. Coincidence on a patch is not itself a forbidden configuration; departure from that patch is.

# theorem full-neighborhood-smooth-zero-sheet-rigidity

## statement

Let U be a nonzero real or complex Helmholtz solution on a connected full neighborhood of p in R^3. If U vanishes on two embedded C-infinity hypersurface germs through p having the same tangent plane, then those germs are identical.

## proof

Write the germs as graphs f,g over their common tangent plane. Interior analyticity gives a finite nonzero first harmonic term of U. If the germs differ, the open set {f!=g} accumulates at the base point. Apply the full-neighborhood version of the preceding lemma. This yields a contradiction.

This direct proof needs no Malgrange theorem. As secondary background only, Lebl's primary arXiv:0710.3801, Section 2, Theorem 2.1, does state that a C-infinity submanifold contained in a subanalytic set of the same dimension is real analytic. Its statement, definitions, and proof were read from the downloaded PDF/text under `sources/`. None of this theorem is used in the present dependency chain.

# theorem exposed-physical-tangency-rigidity

## statement

Let D_1,D_2 be admissible obstacles with the original fixed k,d and coefficient-one incident wave, and suppose their complete complex far fields agree. Let G_infinity be the unbounded component of G_(D1) intersect G_(D2). If

p belongs to partial D_1 intersect partial D_2 intersect partial G_infinity

and the tangent planes of the two obstacle boundaries at p are equal, then their outward normals are equal and the two boundary germs at p coincide.

## proof: equal outward normals

Translate and rotate locally so that p=0 and the common tangent is z=0. For equal outward normals, write the two exteriors as z>f(y) and z>g(y). Shrink to a coordinate cylinder in which both graphs are well below the top. The local common exterior z>max(f,g) is connected: move vertically to a common top slice and connect there. Since p is in partial G_infinity, this connected local region intersects and hence is contained in G_infinity.

If {g>f} accumulates at 0, take E={g>f}. At every y in E the second graph lies in the first physical exterior and is approached from G_infinity. Equality U_1=U_2 there and the second field's zero trace imply U_1(y,g(y))=0. The boundary finite-order lemma and the separated-tangent-patch lemma give a contradiction. If {f>g} accumulates, reverse the roles. Distinct germs would force at least one of these two open sets to accumulate, so the germs coincide.

## proof: opposite outward normals

Write the exteriors as z>f(y) and z<g(y). Their local common exterior consists of the vertical intervals f(y)<z<g(y), which may have several connected components. Let E_infinity be the projection onto the base of the part of this local common exterior lying in G_infinity. This is open, and 0 is in its closure because p is exposed. For each y in E_infinity the entire vertical interval belongs to G_infinity, since the interval is connected. Consequently U_1(y,g(y))=0 by its continuity at the upper endpoint and the second physical boundary trace. Also g>f on E_infinity. The separated-tangent-patch lemma again gives a contradiction. Thus opposite normals are impossible.

## scope limitation

Exposure means membership in the boundary of the *unbounded* common-exterior component. A point merely on both physical boundaries need not satisfy that condition. The proof never identifies fields in a bounded common-exterior component without an argument. It excludes exposed tangential bifurcation, but allows identical exposed boundary germs and does not exclude rational transverse crossings, disjoint obstacles, strict nesting, or hidden intersections.

# corollary exposed-coincidence-propagation

## statement

If an actual equal-data pair has any exposed common open boundary patch, then the whole connected boundary component containing that patch is an identical connected component of both boundaries, with the same outward normal, and every point of that component is exposed.

## proof

On the connected component Gamma of partial D_1, let C be the set of exposed points at which the two boundary germs coincide with equal outward normals. It is nonempty. It is relatively open because locally coincident boundaries have a connected common exterior on their common exterior side, which is joined to G_infinity at the given point.

If p_n in C tends to p in Gamma, compactness/closedness of partial D_2 gives p in partial D_2. Continuity of the two outward normal fields gives equality of the normals at p, and closedness of partial G_infinity gives exposure. The preceding theorem therefore puts p in C. Thus C is relatively closed. Connectedness gives C=Gamma. Inclusion of one embedded hypersurface in the other is locally open, and Gamma is compact; therefore Gamma is an entire connected component of partial D_2 as well.

No global uniqueness follows merely from one such component, because the original obstacle may have other components.

## Further geometric deduction checked for the parent

Assuming the parent's transverse rational-angle argument, exposed noncoincident intersections form a compact smooth one-dimensional manifold, hence a finite disjoint union of closed curves. Indeed, a limit of exposed transverse points remains on both boundaries and on partial G_infinity. If its tangent planes agree, the tangency theorem makes the boundary germs identical in a neighborhood, inconsistent with the approaching transverse points. Thus the limit remains transverse. Locally, the common-exterior wedge at a transverse point is connected, so exposure persists along the local smooth intersection curve. This proves both closedness and the absence of endpoints.

Constancy of a rational dihedral angle along each connected exposed curve does not, by itself, force a shared component or eliminate crossings. For example, two open unit balls with center separation sqrt(2) have smooth connected exteriors and meet transversely along one exposed closed circle. Their outward unit normals are orthogonal everywhere on that circle. This is an exact countertest to a *purely geometric* compactness/constant-rational-angle contradiction; no same-plane-wave far-field equality is asserted for these balls. Likewise disjoint or strictly nested balls have no exposed intersection and satisfy every contact conclusion vacuously.

## First unsupported global implication

The first open arrow remains: the complete fixed-plane-wave physical equations plus these exposed contact constraints imply that no distinct admissible equal-data pair exists, or permit constructing one exactly. The contact constraints alone do not remove rational transverse, disjoint, or nested configurations.

## Reproducibility and verification status

All proofs above are symbolic. Reproduction consists of checking the finite-order boundary reduction, the elementary polynomial recurrence, the smooth quotient/composition argument, and the explicit local component geometry. The parent source text supplies the only imported non-elementary theorem used here. Native searches were made for nodal hypersurface tangency, Malgrange regularity, and divergence-form strong unique continuation; their returned unrelated/partial items were not used as proof authorities. The Lebl background PDF and extracted text are preserved locally. No numerical evidence, formalization, native proof-verifier result, or global resolution is claimed by this helper.

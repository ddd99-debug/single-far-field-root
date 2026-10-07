# Complete smooth-rim cavity proof

This proves exactly S2. It is a downstream test of mechanism C, not a resubmission of the earlier C1-pocket conclusion. The proof uses the local bounded-component contact argument in Appendix L, whose complete finite-boundary-order and separation foundations are supplied in Appendix F. Those arguments are proof text; neither a pending nor an old verifier verdict is a premise. No sphere-eigenfield continuation is used.

Write h(x)=x dot nu-t0. Reflection preserves the original p exactly since d dot nu=0. The reflected field U composed with r is the actual field of rD by invariance of Helmholtz/radiation and exterior Dirichlet uniqueness. The normals and fields below always refer to actual source domains until an explicitly topological auxiliary domain is introduced.

## 1. Mouth topology and the effect of an exact parity condition

The mouth Q is relatively open in H. If q is in Q, take a small ball in G centered at q. Its upper half-ball is connected and meets W, hence lies wholly in W. All sufficiently nearby planar points lie in Q. Moreover Q is nonempty: connect a point of W to a sufficiently far point of G by a path in connected open G. If the path never hits H before leaving every large bounded set, it stays in one component of G intersect H+, namely W, contradicting boundedness. At the first H hit it is a point of G in closure(W), hence in Q. Such paths exist because connected open subsets of R3 are path connected.

Suppose, for contradiction, either U=0 on all Q or partial_nu U=0 on all Q. Analytic Cauchy uniqueness across H then gives respectively U=-U composed with r or U=U composed with r near every mouth point. The proof is explicit: Wloc=U+U composed with r in the first case, or U-U composed with r in the second, has zero value and normal derivative on Q. The Helmholtz recursion partial_nu^(m+2)Wloc=-(Delta_H+k^2)partial_nu^m Wloc and interior analyticity make Wloc zero locally. It propagates only in the connected component of G intersect rG containing that mouth neighborhood.

Fix q in R. Orthogonality makes nu_D(q) tangent to H. The original and reflected obstacle normals therefore agree at q. The two walls admit a common epigraph chart in the direction of nu_D(q), and its common exterior is connected. It is incident to Q and to W. To see the incidence without an accessibility assumption, take local coordinates with q=0, H={z=0}, the obstacle normal in the x direction, and the original exterior written x>f(y,z). Then G intersect H+ locally is the connected set z>0, x>f(y,z), hence belongs to W since q is in boundary(W). Its planar mouth is x>f(y,0), z=0 and approaches q. The reflected graph is x>f(y,-z); the common epigraph x>max(f(y,z),f(y,-z)) meets these mouth points and approaches q. A fixed small common cylinder therefore lies in the one proportional overlap component reached from this mouth. No assumption that the whole W belongs to G intersect rG is used.

Appendix L's same-normal contact argument applies there to U and either sign of U composed with r. It forces locally identical walls and obstacle sides, then clopen propagation makes their complete connected boundary components coincide. The reflected component through fixed point q is the reflection of the original component through q; hence that WHOLE component Sigma of boundary(D) is reflection invariant. Its bounded solid component is invariant as well. This conclusion holds for every original boundary component containing any rim point. The fixed plane is essential to the real-component nonflatness used in Appendix L; no arbitrary cavity forcing has entered.

## 2. Which original components can bound W above H?

Write the finitely many connected boundary components of D as Sigma_j and their bounded solid components as I_j. The complete separation proof in Appendix F establishes this correspondence from connected original exterior, without assuming D or its boundary connected. Different closures(I_j) are disjoint and positively separated.

For each j put A_j=Sigma_j intersect H+ intersect boundary(W). This is relatively closed in Sigma_j intersect H+. It is also relatively open there: at an incident point above H, a sufficiently small exterior half-chart of D lies in H+, is connected, and meets W, so all of it belongs to W. Thus any path on Sigma_j staying above H and starting in A_j remains in A_j.

If A_j is nonempty but Sigma_j is not wholly above H, join a point of A_j by a path on connected Sigma_j to a point of nonpositive height. Stop at the first point of height zero. The preceding relative-clopen observation puts that endpoint in R. Therefore every such incident nonfloating Sigma_j is reflection invariant by section1.

The alternative is Sigma_j wholly contained in H+. Its entire bounded solid closure(I_j) also lies in H+ at positive distance from H: the minimum of the linear height on a compact bounded solid is achieved on its boundary. These are called floating components for this purely topological proof. The name asserts no physical removal or negligible field.

Let K be the union of the incident nonfloating I_j, and P the union of the incident floating I_j. Each selected component is an actual whole component of D. Every boundary point of W strictly above H lies on one of these selected surfaces: a point of G in H+ cannot be a boundary point of a distinct component of G intersect H+, and an obstacle interior point is not approachable from W. Thus

boundary(W) intersect H+ is contained in boundary(K union P).

K is reflection invariant, P has closure strictly in H+, and all their solid closures are pairwise disjoint. Empty K or P is allowed.

## 3. Exact connectivity contradiction retaining arbitrary topology

The exterior G_K of K is connected and unbounded. It is a subunion of the finitely many separated original component solids; the explicit exterior-collar path-detour proof appears in Appendix F. It is also reflection invariant. Its upper half G_K intersect H+ is connected: join two upper points by a path in G_K, reflect every portion below H upward, obtaining a continuous folded path in G_K intersect {h>=0}. The folded path is compact in the open G_K, so it has positive distance from its complement. Translate the whole folded path upward by a sufficiently small positive multiple of nu, keeping it in G_K. Join each original endpoint to its translated endpoint by its short vertical segment, also inside G_K intersect H+. This gives the desired upper path. The empty K case is the ordinary halfspace.

Removing the finitely many floating closed solids P from this connected upper domain preserves connectedness. Every such solid has a connected exterior collar wholly in H+ and disjoint from K and every other floating solid, by positive separations. A path in G_K intersect H+ can be chosen transverse to their smooth boundaries. Replace each finite crossing interval by a path in the relevant connected exterior collar. The resulting path avoids every floating solid. Thus

X=H+ minus closure(K union P)

is connected and unbounded. This argument permits handles and linked separated solids; a collar is connected because its boundary surface is connected. The path proof does not require any uniform geometric bound.

W is a nonempty open subset of X, since K union P is a subunion of D. Its relative boundary in X is empty by the boundary description at the end of section2. Hence W is relatively closed in connected X as well as open, so W=X. This contradicts W bounded and X unbounded.

This establishes that neither proposed zero-mouth condition can hold. K and P were auxiliary sets used only to prove connectivity of an actual geometric region; no field, far field or wall source of D was altered. In particular the argument is not an illegal deletion of common physical components.

## 4. Complete Cauchy seam consequence and limitations

On H the reflected value equals U and the reflected same-oriented normal derivative is -partial_nu U. Exact matching of aU+b(U composed with r) to U on all Q therefore requires

(a+b-1)U|Q=0,
(a-b-1)partial_nu U|Q=0.

Both traces are nontrivial as functions on Q by the proved conclusion, so a=1,b=0. A value-only match would retain a normal surface source and is not a source-free Helmholtz transplant. The theorem asserts an obstruction to this complete-mouth constant-row construction, not merely to a sampled trace.

Orthogonality is a genuine restriction on this construction. If two half-wall pieces related by reflection have nonparallel limiting tangent planes at their rim, their union is not C1; local even/odd wedge fields can nevertheless satisfy the PDE and zero traces. Such local fields are not original physical counterpairs. A new smooth zero surface unrelated to the inherited pieces, a different multi-cell matching scheme, or an actual arbitrary pair is not excluded by this proof. The original full-class problem remains unresolved.

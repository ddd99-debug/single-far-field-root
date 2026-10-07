# C082 B2: exact filled-hull conversion and a smooth-wall obstruction

RH_MODE=RETHLAS_ONLY. Exposure=HISTORY_AWARE. Configured mathematical role: gpt-6-astra / ultra; backend identity unverified. This is author research, without a verifier dispatch or final nonauthor audit. Original full-class problem remains unresolved.

## 1. Statement, hypotheses and dependency boundary

Fix the original k>0 and d in S^2. Let D be any original-admissible bounded one-sided C-infinity open obstacle, with connected exterior G=R^3\closure(D), and actual total field U=exp(ik x.d)+s for the coefficient-one plane, with s outgoing. Suppose V is a bounded GLOBAL connected component of {x in G: U(x) is nonzero}. Neither V nor its boundary is assumed smooth, connected-boundary, simply connected, finite-perimeter or transverse to the old wall.

Define

    K0 = closure(D) union closure(V),
    E  = the unbounded connected component of R^3\K0,
    H  = R^3\E,                  D_V = interior(H).

The following exact conclusions are proved below.

**(A) Canonical rough conversion.** H is bounded, closed and regular closed; E=R^3\closure(D_V) is connected. D_V contains D and V, so D_V differs from D. Its complete boundary lies in the union of the old wall and the zero set of U in G. U restricted to E solves the same Helmholtz equation, has zero continuous whole-boundary trace and the same coefficient-one incident plane and outgoing scattered field at infinity. H is the smallest closed enlargement of K0 with connected complement containing infinity.

**(B) Exact legal conversion.** If E has one-sided C-infinity boundary, then D_V is original-admissible and (D,D_V) is an exact original alternative-B pair. A sufficient local check for this smoothness is:

1. grad U(x) is nonzero as a complex vector at every x in boundary(E) intersect G;
2. h_D(x)=partial_nuD U(x) is nonzero at every x in boundary(E) intersect boundary(D).

These are sufficient, not necessary, conditions. They apply only on the COMPLETE exposed hull boundary. No connectedness of D, D_V or either boundary is imposed.

**(C) Comparison-origin information.** For any hypothetical original-admissible same-data pair D1,D2, let E12 be the unbounded common exterior and H12=R^3\E12. It is the filled closed union of the two old obstacles. Its exposed boundary is smooth away from the common-wall intersection. If, at every exposed common-wall point, at least one of h1,h2 is nonzero, then its whole boundary is smooth and interior(H12) is an admissible same-data enlargement of both. A genuine change of exposed wall from one old wall to the other can occur only where both old physical normal derivatives vanish. No proof that such simultaneous critical contacts are absent is supplied.

**(D) Exact hostile test.** There is an entire complex Helmholtz field at any prescribed k with a bounded GLOBAL nonzero component, two independent real phases and nonzero phase winding, but its entire zero set contains NO nonempty compact boundaryless C1 embedded surface. Thus the Helmholtz equation, bounded global component, H01 eigenfield structure and phase circulation do not alone imply a smooth complete zero wall. This countertest is auxiliary and fails the original single-plane/outgoing condition explicitly.

Dependencies actually read: phase075/tasks/B4/PROOF.md, Sections1-3 and the complete statement; its CARRYING_FOUNDATIONS.md, F1-F4; phase075/tasks/B2/global_followthrough/PROOF_REPAIRED.md and REPAIR.md. Required contents are only: smoothness of an actual field up to its own smooth wall; its locally Lipschitz zero extension W into D; interior analyticity/unique continuation; Rellich equality on the unbounded common exterior; uniqueness of the smooth outgoing Dirichlet direct problem; and U=0 on the boundary of a global nonzero component. The last fact is proved again below. No old verdict is used as a premise. Native theorem search and web search did not supply a wall-conversion theorem with these hypotheses. No newly retrieved paper result is imported.

## 2. The canonical filled hull: all topology and old walls retained

Because D and V are bounded, K0 is compact. Its complement contains the complement of a large ball, which is connected; consequently there is exactly one unbounded component E. Components of open sets in Euclidean space are open. Thus H is closed and bounded.

Every point of H is either in K0 or in a bounded component of R^3\K0. The latter components are open subsets of H, while

    K0=closure(D union V)

is contained in the closure of interior(H), since D union V is an open subset of H. Hence H is the closure of its interior. Therefore closure(D_V)=H and G_(D_V)=E is connected. This proves regularity as an open set, not boundary smoothness. It also proves that D and V are subsets of D_V. Since V is nonempty and lies in G, D_V is distinct from D.

For minimality, let K be any closed set containing K0 whose complement is connected and contains the exterior of a large ball. Its complement is a connected subset of R^3\K0 meeting E, so it is contained in E. Taking complements yields H subset K. Thus filling every bounded complementary pocket is forced for this enlargement route; retaining only D union V can leave an inadmissible disconnected exterior.

We next show boundary(E) subset boundary(K0). If x is off K0 and on boundary(E), a small connected ball about x is contained in R^3\K0 and meets E; the whole ball then belongs to E, a contradiction. If x lies in interior(K0), it cannot be a limit of E. Hence x is on boundary(K0). The elementary boundary inclusion for a finite union of closed sets gives

    boundary(E) subset boundary(D) union boundary(V).

Here boundary(closure(V)) subset boundary(V); D is regular open because its wall is one-sided smooth.

Extend U by zero into closure(D), obtaining the continuous locally Lipschitz function W from F1. At any x in boundary(V) intersect G, if U(x) were nonzero, a small connected ball of nonzero values would meet V and therefore lie in its same global component. That would make x an interior point of V. Thus U=0 there. At boundary(D), W=0 by the sound-soft trace. Consequently W vanishes on the COMPLETE boundary of E and D_V. In particular all retained old-wall components are included; no choice of an outer nodal component replaces the entire boundary.

The restriction U|E is legal without analytic continuation through any solid, because E subset G. It satisfies Helmholtz and has zero continuous boundary trace. Near infinity E equals G, so its decomposition is exactly the same coefficient-one plane plus the same outgoing s. The zero extension of U|E into H is locally Lipschitz: for points both in E use the Lipschitz estimate for W, and for x in E,y outside E use a first segment-boundary point to obtain |U(x)|<=C|x-y|. This supplies a genuine rough zero-trace field, but we do not call the rough D_V an original-admissible obstacle unless its boundary is smooth.

If the boundary is one-sided C-infinity, all original admissibility conditions now hold. Uniqueness for the original smooth outgoing Dirichlet problem identifies U|E as its actual physical solution. Equality of the complete scattered fields near infinity gives equality of every far-field direction with the fixed original normalization. This proves (A) and the first part of (B), without changing k,d, amplitude or radiation convention.

## 3. Why noncritical exposed zeros suffice for a smooth hull

### 3.1 Free frontier points

Take x in boundary(E) intersect G with grad U(x) nonzero. Multiplying U by a constant unit complex number if necessary, f=Re(cU) has nonzero real gradient at x. The implicit-function theorem supplies a small smooth coordinate box Q about x in which f=0 is the coordinate middle sheet M and the two sides Q+ and Q- are connected. On either side f is nonzero, so U is nonzero.

The point x is on boundary(V), by Section2 and x in G. Since V is open, at least one of Q+ or Q- meets V. Each side is connected and entirely inside the global nonzero set; therefore any side meeting V is contained in V. Both sides cannot be contained in V, because then Q is contained in closure(V), contradicting that x is approached by E. After relabeling, Q+ is contained in V and Q- is disjoint from V.

Some point of E lies in Q-. Indeed E meets Q and is open; it cannot meet Q+, and an open set cannot be contained in M. Q- lies in R^3\K0 and is connected, so it lies entirely in E.

If U were nonzero at any point of M, a small ball of nonzero values through that point would join Q+ to Q-. They would belong to the same global nonzero component, contrary to one being V and the other lying in E. Therefore U vanishes on all of M. The whole local boundary of E is exactly M, with E on Q-. Thus the exposed frontier is a smooth zero wall. This also shows that a rank-two regular complex zero cannot lie on this separating frontier; the local common zero wall here has rank one.

This argument does not assert that every noncritical complex zero is a wall. It uses both V and the open unbounded side E. An isolated vortex line is not such a separating frontier.

### 3.2 Points on an old physical wall

Take x in boundary(E) intersect boundary(D) with h_D(x) nonzero. In a smooth boundary chart let t>=0 denote the exterior normal coordinate. The own-wall trace gives

    U(y,t)=t a(y,t),       a(y,0)=h_D(y).

After shrinking the chart, a is nonzero. Hence its connected exterior half-box contains no zeros of U. If that half-box met V, all of it would lie in V, contradicting the presence of E arbitrarily near x. Thus it is disjoint from V and closure(V) in its open part. It is a connected subset of R^3\K0 meeting E, so it lies in E. Locally boundary(E) is exactly the old smooth wall.

The complete boundary is compact. Applying these local descriptions at every boundary point proves one-sided C-infinity regularity, with no global boundary-connectedness assumption. This proves the sufficient criterion in (B).

It follows contrapositively that an actual bounded component failing this particular smooth-hull test must expose a critical free zero or an old-wall critical normal derivative. This is only a localization of the unproved regularity step: criticality alone does not prove nonsmoothness or prevent a different legal hull.

## 4. What a hypothetical comparison origin gives, and what it does not

Let D1,D2 be a hypothetical original same-data pair and E12 its unbounded common exterior. Rellich and connected continuation give U1=U2 there. E12 is exactly the unbounded component of R^3\(closure(D1) union closure(D2)); thus H12 is its filled union. The same regular-closed/minimality proof as Section2 applies.

At a point of boundary(E12) in Gj, equality on E12 and the other field's continuous own-wall zero trace give Uj=0. At its own wall Uj=0 directly. This proves a complete zero boundary for the common restriction, with every old wall accounted for. It does not evaluate Uj inside Dj.

Away from boundary(D1) intersect boundary(D2), the exposed boundary is locally a piece of one smooth old wall, and E12 occupies that wall's exterior side. This follows from connectedness of the local exterior half-box and the absence of the other obstacle there.

Now take an exposed common-wall point x where, for example, h2(x) is nonzero. Section3.2 gives a zero-free exterior collar for U2. No exposed boundary point of E12 lying inside G2 can occur in that collar, since every such point has U2=0. All remaining boundary points in a smaller box lie on boundary(D2); points inside D2 cannot be approached by E12. The connected exterior half-box is therefore wholly in E12: its intersection with E12 is nonempty and has no relative boundary. Thus the exposed boundary is locally the smooth wall of D2. Interchange indices if h1 is nonzero. This proves (C)'s nonsimultaneous-criticality criterion.

In particular, suppose exposed free pieces of both walls approach x. Applying the preceding zero-free-collar argument separately to each field forces h1(x)=h2(x)=0. At a transverse intersection this can also be seen by derivatives: on the exposed part of wall1 in G2, grad U2 is normal to wall1; its smooth limit at x is also h2 times the normal of wall2. Nonparallel normals force grad U2(x)=0. The identical argument gives grad U1(x)=0. This is a necessary compatibility condition, not an impossibility theorem for such critical contacts.

The original smooth class does not supply h1 or h2 nonzero everywhere. Boundary unique continuation would exclude zero Cauchy data on an OPEN wall patch, not isolated points or a seam. Treating these distinct assertions as equivalent would be the first invalid step in an unconditional smooth-hull proof.

For a geometry-only hostile test take the two unit balls centered at (-1/2,0,0) and (1/2,0,0). Both are admissible. Their union has connected exterior (it is star-shaped about zero), but at their intersection circle x1=0, x2^2+x3^2=3/4 its exposed boundary has two different unit normals with scalar product 1/2. It is not C1. This is NOT a same-data pair; it refutes only the inference from smooth separate obstacles to smooth filled union. Actual same-data compatibility adds the critical-Cauchy condition proved above, whose impossibility remains unproved.

## 5. Exact auxiliary Helmholtz countertest: no smooth wall exists anywhere

First use normalized frequency sqrt(6), and set

    u(x,y,z)=sin(x)sin(y)sin(2z)+i sin(2x)sin(y)sin(z)
            =2 sin(x)sin(y)sin(z) [cos(z)+i cos(x)].

Each displayed real trigonometric product solves (Delta+6)v=0. The two real fields are independent: u(pi/2,pi/2,pi/4)=1 and u(pi/4,pi/2,pi/2)=i. The executable exact Fourier check records all sixteen modes and verifies their squared lengths equal six using rational arithmetic. At original prescribed k, replace every coordinate by alpha times itself, alpha=k/sqrt(6); then (Delta+k^2)u_alpha=0. No scattering normalization is claimed by this auxiliary scaling.

The full zero set is precisely

    Z = {x in pi Z} union {y in pi Z} union {z in pi Z}
        union {x in pi/2+pi Z, z in pi/2+pi Z},

where the final sets are straight lines parallel to the y-axis. Indeed the first three factors give the grid planes, and away from those planes the complex last factor is zero exactly when both cosines vanish.

Let Q=(0,pi)^3 and L={(pi/2,y,pi/2):0<y<pi}. Then V_*=Q\L is connected: it is ((0,pi)^2 minus one point) times (0,pi), after reordering coordinates. It is a connected component of the GLOBAL nonzero set, since every continuous path leaving Q must cross a grid zero plane. It is bounded, and its closure is the closed cube. The canonical filled hull for this component in the entire-field setting is the cube, with nonsmooth edges.

There is a nonzero winding period. With y=pi/2, x=pi/2+epsilon cos(t), z=pi/2+epsilon sin(t), 0<epsilon<pi/2, the positive real sine prefactor changes no argument. The remaining factor is

    -sin(epsilon sin(t))-i sin(epsilon cos(t)).

Replacing sin(epsilon a) continuously by epsilon a never creates a zero of both real and imaginary parts, because they could vanish together only if sin(t)=cos(t)=0. The limiting curve is -i epsilon exp(-it), with winding -1. Hence the exact field has winding -1 around the removed line. Its real and imaginary restrictions are H01 Dirichlet eigenfields: the cube sine products belong to H01(Q); removal of the zero line retains H01 membership by the same bounded-gradient/distance-cutoff proof as the read B4 result. The line has u=0 and the full gradient is bounded. No boundary regularity assumption on V_* is being inserted.

Nevertheless **Z contains no nonempty compact boundaryless C1 embedded surface**. To prove this, suppose S were such a surface. Around any point, Z is a finite union of coordinate planes through that point, possibly together with a y-parallel line. A point lying only on a line cannot lie in a two-dimensional embedded C1 surface. At every other point the tangent plane T_x S is a two-dimensional vector subspace contained in the union of the finitely many coordinate tangent planes and the possible line. A vector space cannot be covered by finitely many proper linear subspaces: for example, choose a line in it with generic direction, on which each proper subspace meets in at most one point. Thus T_x S equals one of the coordinate two-planes.

On each connected component of S the continuous tangent-plane map takes values in a discrete three-element set, so it is constant. The coordinate normal to this fixed tangent plane has zero derivative on S and is constant along every C1 path; connected manifolds are path connected. Thus the component lies in one affine plane. Its inclusion in that plane is a local C1 diffeomorphism, so its image is open in the plane, while compactness makes it closed and bounded. No nonempty subset of the connected plane can be both open and compact. This contradiction proves the claim.

This test blocks even replacing the cube boundary by some other smooth compact zero wall. Rounding an edge must leave Z, and selecting a different zero sheet cannot assemble a compact C1 wall.

The example is expressly NOT an actual physical total field: u is zero along the entire plane y=0, at arbitrarily large radii. If u=exp(ik x.d)+s with outgoing s=O(1/|x|), that plane would instead have |s|=1 at those points. This is impossible for every d. It therefore refutes a PDE/topology-only bridge, not the original physical bridge or original uniqueness.

## 6. Complete source accounting for a successful conversion

When the hull boundary is smooth, write W_D=1_G U and W_V=1_E U, each zero on its respective solid. Let nu_D and nu_V point out of the old and new obstacles, and h_D,h_V be the corresponding exterior normal derivatives. Distributionally,

    (Delta+k^2)W_D = h_D delta_boundaryD,
    (Delta+k^2)W_V = h_V delta_boundaryD_V.

Their compactly supported difference is U on G\E and zero elsewhere, so

    (Delta+k^2)(W_D-W_V)
       = h_D delta_boundaryD - h_V delta_boundaryD_V.

Every buried old wall remains in this identity. On retained coincident old-wall pieces the identical traces cancel. A new free zero wall contributes the new term with the displayed minus sign. The difference includes all newly filled fluid pockets, not merely one selected V. Vanishing far-field moments of this complete signed source are a consequence of compact support, not a contradiction and not permission to erase the old source.

## 7. Failed attempts preserved and terminal effect

1. **Naive D union V.** It need not be regular open, smooth, or have connected exterior. Repaired by the exact filled regular hull. Smoothness remains an independent condition.
2. **Take only an outer nodal component.** It may omit enclosed old walls and other boundary pieces. Repaired by using the complete hull boundary and the signed source identity in Section6.
3. **Smooth a rough zero boundary.** Exact Dirichlet zero is lost under smoothing. Section5 gives a Helmholtz field with no compact C1 zero surface anywhere, so a general exact repair of this kind is false.
4. **Nonzero complex gradient everywhere on a separator.** It would suffice by Section3, but is not supplied by boundedness, H01 membership, phase winding, or physical smoothness. The auxiliary cube edges have critical zeros; actual same-data seams would also force critical normal data. We do not infer criticality is absent from boundary unique continuation.
5. **Comparison origin makes the union smooth.** The balls refute the geometry-only implication. Same-data supplies zero Cauchy compatibility at nontrivial seams, but no contradiction has been derived there.

The strongest new conversion is exact and complete under checkable whole-frontier regularity/noncriticality hypotheses; its conclusion really is an original-admissible same-plane same-full-far-field pair. The hypotheses have not been obtained from an arbitrary actual bounded global component. Nor has any such physical component been constructed.

Exactly one first open arrow for this lane:

    An actual bounded GLOBAL complex-nonzero component of an original physical
    field yields some complete one-sided C-infinity zero wall after retaining
    or legitimately burying all old obstacles and ensuring connected exterior.

The canonical filled hull reduces this to exposed-frontier regularity for one explicit candidate. It does not prove that candidate is smooth or that every alternative candidate fails. Comparison-origin adds smooth caps and critical seam constraints, but does not close this arrow. Original alternatives A/B remain unresolved.

Reproduction: run exact_countertests.py with the installed authorized Python interpreter. Its rational Fourier and ball-normal calculations are supplementary exact checks; the topology, wall-conversion and no-compact-surface arguments are the complete analytic proofs above. No descendant, model session, verifier, service/configuration change, Git or Goal action was performed.

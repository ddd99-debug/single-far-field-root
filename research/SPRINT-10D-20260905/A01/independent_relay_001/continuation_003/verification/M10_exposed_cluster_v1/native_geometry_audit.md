# Independent geometry audit

RH_MODE = AUDIT_RH.

Allowed history visibility: only the supplied bounded task packet and the local sequential-verification skill. No author files, prior runs, canonical control files, other workspaces, external literature, or retrieval helpers were inspected. The root verifier owns persistence to the run memory and the final proof verdict.

## Statement and hypotheses audited

Let finitely many bounded open sets D_j in R^3 have smooth one-sided boundaries, with every G_j = R^3 minus closure(D_j) connected. Suppose the D_j are not all equal. Let G_infty be the unbounded component of the intersection of the G_j. The supplied proof claims that some ball centered on the boundary of G_infty contains a single common boundary germ for a nonempty proper subset I of the obstacles, with common interior and exterior sides, both connected, exterior side contained in G_infty, and the ball contained in G_j for each j outside I.

## Dependencies

Only elementary topology and calculus are needed: connected open subsets of Euclidean space are path connected; a smooth hypersurface transverse to a coordinate direction has a local graph representation; boundaries of relatively closed sets have empty interior; and connected subsets of an open set lie in one component. The final small-ball assertion is reconstructed explicitly below using a bound on second derivatives. No external theorem from a paper is invoked.

## Sequential reconstruction

1. **Regular openness.** A one-sided smooth boundary gives each boundary point a neighborhood containing a nonempty open exterior region disjoint from closure(D_j). Therefore no boundary point belongs to the interior of closure(D_j), and D_j equals that interior.

2. **Finding an omitted obstacle and a starting point.** If both D_l minus closure(D_i) and D_i minus closure(D_l) were empty, openness and regular openness would imply D_l is contained in int(closure(D_i)) = D_i and conversely. Hence distinct sets yield, after swapping indices if needed, a nonempty open D_l minus closure(D_i). Its point q lies in G_i and in the interior of D_l, so q is outside even the closure of G_infty.

3. **The unbounded component exists and is unique.** All obstacles fit inside one ball. The exterior of that ball is connected and contained in every G_j. Every unbounded component of their intersection meets that exterior, so only one exists.

4. **Reaching an exposed boundary inside G_i.** Since G_i is connected and open, a continuous path in G_i joins q to a point x beyond all obstacles. The path starts outside closure(G_infty) and ends inside G_infty. The component containing its final parameter of the inverse image of G_infty has a left endpoint strictly after its initial parameter. The image of that endpoint lies in boundary(G_infty) and, because the whole path lies in G_i, also in G_i. This supplies p.

5. **Boundary inclusion.** Every p in boundary(G_infty) lies on at least one original boundary. Indeed p cannot be interior to any obstacle because it lies in closure(G_infty). If it lies on none of the boundaries, it belongs to every G_j and has a connected ball contained in their intersection. This ball meets G_infty, so lies in that component, contradicting that p is a boundary point of the open set G_infty.

6. **Common graph cylinder.** Choose an ambient neighborhood of p contained in G_i. A boundary not containing p can be excluded by shrinking, because the finitely many boundaries are closed. A direction avoiding the finitely many tangent planes is transverse to every remaining boundary. Local graph representations in that direction and one-sidedness give a common cylinder in which the remaining boundaries are exactly t = f_j(y), with each obstacle occupying one fixed strict side. Finiteness permits a common height h and smaller base with every absolute value |f_j| less than h/4. The entire cylinder stays inside G_i.

7. **Choosing a robust exterior starting point.** Since p is a boundary point of G_infty, the cylinder contains a point (y_0,t_0) of G_infty with |t_0| less than h/2. Openness of G_infty allows a sufficiently small perturbation of y_0 at this fixed height. For any one retained graph, one of the heights plus or minus 3h/4 lies in its obstacle at every base point; call that height t_1.

8. **Coincidence versus strict ordering, including infinite contact.** For each pair, Z_jl = {y : f_j(y) = f_l(y)} is relatively closed. Its relative frontier Z_jl minus int(Z_jl) is relatively closed with empty interior. The complement of finitely many such frontiers is open dense. Choose the perturbed y_* there. At y_*, each pair either belongs to int(Z_jl), hence agrees on a neighborhood, or lies outside Z_jl, hence is strictly ordered on a neighborhood by continuity. Intersecting finitely many neighborhoods makes these alternatives hold simultaneously. Infinite-order contact causes no exception: any zero not locally interior to the zero set was excluded as a frontier point.

9. **First exit.** Parameterize the vertical segment from (y_*,t_0) to (y_*,t_1). It starts in the open set G_infty and ends in an obstacle interior. Its first parameter outside G_infty is positive and is attained because the inverse image of the complement is closed. Every preceding parameter lies in G_infty. The exit point q_* therefore lies on boundary(G_infty). By step 5 and the cylinder construction, its height is one of the f_j(y_*). No assertion about the entire vertical fiber of G_infty being connected is needed.

10. **A single coincident group.** Let I contain exactly the indices whose graph passes through q_*. It is nonempty. Step 8 says that their graphs agree on a common neighborhood of y_*; every other retained graph has strictly separated height there. A sufficiently small ball centered at q_* lies in that neighborhood and meets exactly the boundaries indexed by I.

11. **Common side.** Points on the vertical segment immediately preceding q_* lie in every G_j. At their fixed base y_*, they lie on the same strict side of the common graph. For each j in I, that side must be the exterior side. Opposite assignments for two members of I would leave neither strict side exterior to both, contradicting those preceding points. Thus all members of I have the same interior and exterior sides throughout the ball.

12. **Connected sides in an actual Euclidean ball.** This is a valid sufficiently-small-ball consequence, with the following direct justification. Recenter q_* at zero and write the common surface as t = f(y), with f(0) = 0, in local orthogonal coordinates. Bound the operator norm of its Hessian by K on a small convex base. For 0 <= lambda <= 1, convexity of f(y) + K|y|^2/2 gives

   f(lambda y) <= lambda f(y) + (K/2) lambda(1-lambda)|y|^2.

   Choose r with Kr < 1 and the radius-r ball contained in the graph neighborhood. For any (y,t) in this ball with t > f(y), its segment to a = (0,r/2) stays in the ball by convexity and stays strictly above the graph: its height minus f(lambda y) is bounded below by

   lambda(t-f(y)) + (1-lambda)(r/2 - (K/2)lambda|y|^2),

   which is positive, including the endpoints by the respective strict inequalities. Hence the upper side is star-shaped with respect to a. Applying the same argument to -f proves that the lower side is star-shaped with respect to (0,-r/2). Both sides are connected and nonempty. This justifies the proof's sufficiently-small-ball choice and is not an additional hypothesis.

13. **Absent obstacles are exterior throughout the ball.** For j outside I the ball meets no boundary of D_j. The ball is connected, and its partition into its intersection with D_j and with G_j consists of disjoint open sets. It contains a pre-exit segment point in G_j. Consequently the entire ball is contained in G_j.

14. **Exterior side belongs to G_infty.** The common exterior side is connected by step 12, contained in all G_j by steps 11 and 13, and meets G_infty along the pre-exit segment. It therefore lies in the same component G_infty.

15. **Properness.** The full construction, including the final ball, takes place inside G_i. Thus the boundary of D_i is absent and i is outside I. The set I is nonempty by step 10 and is proper as required.

## Findings and scope

Critical errors: none.

Gaps: none. The given proof's small-ball connectedness assertion is a routine rigorous consequence of smoothness; step 12 makes it explicit and does not repair a false statement. The first-exit and finite-frontier arguments also need no new assumptions.

The boundedness and connected-exterior hypotheses have concrete uses in steps 3 and 4. Only the selected G_i needs connectedness after the distinct pair has been chosen; this does not cause an assumption mismatch. Smoothness stronger than C^2 is unnecessary for this argument, but the claimed hypotheses supply it.

First unproved or false line: none in the supplied geometric lemma.

Reproducibility: verify steps 1-15 directly from the stated hypotheses; no computation, software package, numerical evidence, or external mathematical citation is needed.

This audit addresses only the isolated geometric lemma. It makes no assertion about any PDE argument, any later use of the lemma, or the original full mathematical problem.

Terminal scoped verdict: PROVED.

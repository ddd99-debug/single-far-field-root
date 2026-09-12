# Executed downstream tests of the finite-menu route

This is phase008 author research, separate from the frozen req1. S1/P supplies the finite menu and infinite homogeneous filled-hull reduction. Its actual verifier is still pending when this draft is written. No assertion below uses a PASS as a premise.

## 1. Why an exterior code does not yet identify an obstacle

For an actual competitor D and anchor A, let E be their unbounded common exterior and let H be the union of their bounded common-exterior components. Up to their smooth measure-zero boundaries,

 G_A minus closure(E) = (D minus closure(A)) union H.

These are disjoint in measure. The left side is coded by finitely many actual nonzero cells of U_A. It is a FILLED difference: the cavity term cannot be discarded. The equality of U_A and U_D has only been proved on E. In H their two Helmholtz solutions need not be identified by that argument. Repeating unique continuation on a disconnected overlap simply repeats the missing premise. I did not construct a physical example with unequal branches; the inference is unsupported, not refuted for actual same-plane pairs.

Even if H is empty for one pair, a fixed anchor's code may contain many smaller obstacles: if D subset A, the code is empty and E=G_A for all such D. Thus a code is not universally an obstacle label. The finite upper-fiber theorem bypasses this ambiguity only because E=G_D when A subset D.

## 2. Finite inner anchors are not obtained by descent alone

A finite list of actual same-data anchors below every competitor would finish finiteness using S1(3). I tested the obvious descent argument. Strictly nested equal-data differences have positive eigenvolume, so within a containing ball descent cannot pass through arbitrarily many strict inclusions. It can reach minimal physical members. This gives no bound on how many minimal members exist: neither intersection of two admissible obstacles nor their filled union has been proved to remain an admissible same-data member. Intersection can change connectivity or produce corners; filling gives a known exterior field but a possibly nonsmooth boundary. No smoothing preserving the complete exact plane/outgoing field has been constructed. Abstract poset examples are not used as physical countermodels or proof of failure.

The useful replacement for this failed counting step is the ACTUAL homogeneous-family construction in S1(4). It gives one fixed filled hull for every pair in a hypothetical infinite subfamily. I then tested that family using actual field energy rather than inventing an arbitrary load.

## 3. Normalized actual fields on the fixed hull

Let D_i be the homogeneous subfamily and E its common unbounded exterior. Write K=R^3 minus E and Omega=int(K). This is one bounded regular closed hull, with boundary contained in the union of the two smooth obstacle boundaries for any fixed pair. Each D_i is contained in Omega. Except possibly one member equal to Omega, G_i intersects Omega in a nonempty open set. The physical U_i is nonzero there by unique continuation and plane asymptotics.

Define z_i=U_i on G_i intersect Omega and zero on D_i and outside Omega. The region removed from G_i to form E is a union of bounded components of the ACTUAL nonzero set of U_i, modulo its zero set. The modulus cutoff proof in P makes each restricted component H_0^1, including all critical zeros. There are finitely many such components. Therefore z_i belongs to H_0^1(Omega), is nonzero, and

 integral |grad z_i|^2 = k^2 integral |z_i|^2.

Normalize f_i=z_i/||z_i||_2. All functions have norm 1 and gradient norm k. Their zero extensions belong to H_0^1 of a fixed cube containing B_R. Expanding in the cube's product sine basis gives a uniform tail bound k^2/Lambda above eigenvalue Lambda. Each finite head lies in a finite-dimensional bounded set. A diagonal argument gives an L^2-convergent subsequence. The limit has norm 1 and is in H_0^1(Omega), with energy at most k^2 by weak lower semicontinuity. We have NOT proved that it satisfies Helmholtz on all of Omega: zero extension across the moving inner obstacle carries a normal-derivative surface source.

## 4. The actual cavity-volume consequence

Pass to an infinite tail of that convergent subsequence on which ||f_i-f_j||_2<1/2 for every i!=j. Let H_ij be the union of bounded components of G_i intersect G_j. Because its unbounded component is E, the overlap of the nonzero supports of f_i and f_j is contained in H_ij. Thus

 integral_(H_ij) |f_i|^2 > 3/4.

For ANY normalized H^1 zero extension f with ||grad f||_2=k, split its unitary Fourier transform at |xi|=2k. The low part has pointwise square at most (2k)^3/(6pi^2), by Cauchy--Schwarz. The high part has L^2 square at most 1/4. For a measurable set H,

 integral_H |f|^2 <= 2 |H| (2k)^3/(6pi^2) + 2(1/4)
                 = 8 k^3 |H|/(3pi^2)+1/2.

Consequently EVERY pair in the chosen infinite subfamily satisfies

 |H_ij| > 3pi^2/(32 k^3).

This is a necessary condition on ACTUAL physical pairs in any infinite same-plane fiber. It excludes an infinite fiber all of whose pairwise common exteriors are connected, and more generally one with all pairwise bounded-overlap volumes at most that threshold. It says total bounded-cavity volume, not the volume of one selected cavity. It is not a hypothetical example and does not import the arbitrary perforated-domain comparison from C015.

## 5. Attempt to close the remaining physical step

I tested whether the nonzero compact limit forces a contradiction with the exterior plane. It does not follow: f_i are normalized INTERIOR restrictions, and their normalization factors ||z_i||_2 are not bounded above or below by the argument. Their common exterior field is deleted when defining z_i. On Omega their equations include the actual moving obstacle's boundary source, so the nonzero weak limit is not an entire outgoing field and is not an already established source-free eigenfunction. Applying Rellich to this compactly supported limit would silently remove that source.

I also tested transferring Liu--Zou's flat reflection step to these actual smooth walls. If T is reflection in normal coordinates across a smooth wall, then for a Helmholtz solution u

 (Delta+k^2)(u composed with T)
 = Hess u(T):(DT DT^T-I)+grad u(T) dot Delta T.

For a plane, T is a Euclidean isometry and both defects vanish. For a curved normal reflection, on the wall DT is orthogonal but Delta T=-2 H nu, where H=div nu is the sum of principal curvatures. At a regular Dirichlet point the remaining defect is -2 H partial_nu u. Thus the flat transport step does not provide a Helmholtz continuation for the actual curved field. No original no-go is inferred: another continuation mechanism could exist, and no claim is made that this reflection is the only one.

The researched first open implication of this route is exclusion (or exact realization) of the homogeneous actual same-data class with macroscopic bounded common-exterior cavities and the above normalized-field concentration. The new estimates do not exclude it. They narrow an infinite-fiber degeneration to a concrete actual geometry/PDE configuration, rather than obtaining compactness of the obstacles. A finite fiber would still leave the original two-member uniqueness question.

The full first-field affine/exponential-gap constructions from phase007 remain unexcluded. Their fixed-nonzero-parameter entire incidence is neither repaired nor disproved here. The original fixed k,d, coefficient-one plane, whole boundaries and outgoing conditions remain unchanged.

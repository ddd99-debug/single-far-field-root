# Static physical branch selection and attachment restrictions

This is a complete scoped theorem about a specified static construction from a HYPOTHETICAL original same-data pair. It neither proves original uniqueness nor constructs an original counterpair.

Fix k>0 and d in S2 FIRST, and p(x)=exp(ik x dot d) with coefficient one. For j=1,2 let D_j be bounded open one-sided C-infinity obstacles in R3, with connected exteriors G_j=R3 minus closure(D_j), arbitrary permitted components/topologies, and actual total fields U_j=p+s_j. Each U_j solves (Delta+k^2)U_j=0 on G_j, vanishes on WHOLE Gamma_j=boundary(D_j), and s_j is outgoing. Assume their complete complex far fields agree. Let E be the unbounded component of G_1 intersect G_2. A common-fluid component H is called an agreement component when U_1=U_2 identically on H; let Q be the union of all such components, including E. Otherwise H is a disagreement component. Equality on H is not presumed.

Let A be a separately specified bounded open one-sided C-infinity obstacle with connected exterior G=R3 minus closure(A), Sigma=boundary(A). A is not supplied by the pair hypothesis. For parts A-B assume the true-domain cover G subset G_1 union G_2 (COVER). Put O_j=G intersect G_j. A component of O_j is forced when it is unbounded or meets the other original OPEN solid D_(3-j); V_j is the union of all forced components. A static selection means a C2 homogeneous Helmholtz field F on G which almost everywhere equals one of the available U_j, with availability requiring x in G_j.

## A. Geometry forces the complete selected field

V_1 union V_2=G. Every non-forced component of O_j is bounded, contained in a unique forced component of O_(3-j), and has no other opposite component overlap. Every static selection must equal U_j on V_j. Such a homogeneous selected field exists if and only if

    V_1 intersect V_2 subset Q.                              (MATCH)

When it exists it is unique. Set S_j=Sigma intersect closure(V_j). Then S_1 union S_2=Sigma, S_j subset closure(G_j), and the selected F is smooth up to the entire candidate wall. It is the actual sound-soft total field of A if and only if

    U_j=0 on ALL of S_j, j=1,2.                              (WALL)

Under MATCH and WALL it has the same original coefficient-one p and complete complex far field. With W_A equal to F on G and zero in closure(A), W_j the analogous original zero extensions, and normals pointing from material into fluid, the complete distributional identities are

    (Delta+k^2)W_A=(partial_nu_A F) delta_Sigma,
    (Delta+k^2)(W_A-W_j)=(partial_nu_A F) delta_Sigma
                           -(partial_nu_j U_j) delta_Gamma_j.

No material normal source is deleted; there are no artificial fluid-seam sources.

## B. Exact retained disagreement geometry

Under MATCH let K be a connected component of G intersect H for an original disagreement component H. Exactly one label j occupies K. With ell=3-j, K is a bounded NON-forced component of O_ell and is contained in one forced component of O_j. Its nonempty relative boundary partial K intersect G lies in Gamma_ell intersect G_j and contains an open old-wall mouth through which fluid continues into D_ell using U_j. Also closure(K) intersect Gamma_j subset closure(A). Thus the rejected branch's routes to infinity and to D_j are actually cut, while global exterior connectivity can persist through the foreign old material. This does not assert WALL.

## C. Own-wall and joint-contact attachments are forbidden in a disagreement pocket

For this part one may replace the stronger cover by the following explicit weaker hypotheses. Let F be the actual physical total field of A for the SAME p, and assume

    G intersect D_1 intersect D_2=empty,
    F=U_2 on G intersect D_1, and F=U_1 on G intersect D_2.

The displayed open sets lie in the indicated true domains by one-sidedness. Fix a disagreement component H. Let M_j be ANY relatively open subset of Sigma intersect H such that every point has an open exterior half-neighborhood where F=U_j. No connectedness or finiteness of M_j is required. Then

    closure(M_j) intersect Gamma_j=empty.

Consequently, IF its closure reaches partial H, the attachment lies on the EXCLUSIVE foreign wall Gamma_(3-j) intersect G_j. This includes exclusion of own-wall attachment at joint original-wall contacts, not merely exclusive contacts. For fixed nonempty M_j, compactness gives a positive distance between closure(M_j) and Gamma_j; no uniform bound over candidates or pockets is claimed. If both M_1 and M_2 are nonempty, their closures are disjoint and have positive distance. Their complete material boundary may still connect outside H. These statements do not impose equality of normal derivatives across genuine material or prove that every face exits H.

## D. A separator cannot close entirely inside the hidden fluid

For ANY connected open H subset R3 and ANY admissible A as above, if every complete connected component of Sigma that meets H is contained in H, then nonempty H intersect G is path connected. Thus disconnecting retained H-fluid requires a complete candidate boundary component to meet both H and its complement. Neither simply connected H nor ball-shaped material is assumed. The bounded solid behind a boundary component need not lie in H; the proof uses its full exterior collar.

## E. An actual split forces a foreign attachment for every retained component

Assume the physical static selection of A-B (MATCH and WALL), fix a disagreement component H, and suppose H intersect G has at least two connected components. For EVERY retained component K, with its selected label j, there is a complete connected component Sigma0 of boundary(A) not contained in H and a connected component S of Sigma0 intersect H whose exterior half-neighborhoods lie in K. Its closure reaches partial H, and every such exit lies on the exclusive foreign wall Gamma_(3-j) intersect G_j. Thus at least one maximal genuine j-face actually exits H for each K under this additional split hypothesis. Arbitrary small face subpatches need not exit. No uniform geometric bound or existence of such a candidate is asserted.

## Exact limitations

COVER, pure selection, the separately specified A, and WALL are construction hypotheses, not consequences of an arbitrary hypothetical original pair. Parts C-E restrict this operation and do not rule out foreign-wall completion, equality pockets, fields newly constructed through original common solid, or arbitrary original pairs. The endpoints A=D_1,D_2 remain valid controls. No nonendpoint candidate, complete-wall realization, original general uniqueness, formalization, or numerical certificate is claimed. Old finite-boundary-order/contact, smooth regularity, Rellich/continuation, and component topology are supplied as complete carrying dependencies in the proof; they are not new contributions.

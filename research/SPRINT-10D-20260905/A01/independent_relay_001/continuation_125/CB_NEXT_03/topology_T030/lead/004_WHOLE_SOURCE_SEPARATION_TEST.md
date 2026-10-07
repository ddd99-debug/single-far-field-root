# M004 — whole-source separation test for connected compact defect

AUTHOR_RESEARCH candidate; independently reconstruct before carrying. No general uniqueness or realized same-data pair is claimed. This follows the same actual hypothetical distinct CB pair and does not add a geometry restriction.

## Precise conditional statement

Assume the exact original-p CB hypotheses of OBJECT_AND_SCOPE, same full far field, and the separately proved whole-wall inclusion
  Gamma1 union Gamma2 subset S:=supp(V), V=W1-W2.
Then S is connected, whether the two walls meet or are disjoint. The inclusion is the nontrivial local-to-whole-boundary input of A004, grounded in the complete C033 finite-order proof. It is NOT the assertion supp(LV)=Gamma1 union Gamma2.

## Complete separation proof

V is H1loc with compact support. If S were disconnected, it has a separation S=S_A disjoint_union S_B into two nonempty relatively open and relatively closed subsets. Since S is compact, S_A,S_B are disjoint compact sets at positive distance. Choose a smooth compact cutoff chi equal to1 on a neighborhood of S_A and0 on a neighborhood of S_B. Put V_A=chi V, V_B=(1-chi)V. Each is compactly supported H1 and nonzero as a distribution: any point of either support part has a neighborhood on which V is not zero, and the cutoff is constant there.

Every transition derivative of chi lies in an open set where V=0, hence also all distributional derivatives of V vanish there. The exact product rule gives
  L V_A=chi L V,   L V_B=(1-chi)L V.
No source at a newly drawn interface is introduced.

Each connected complete Gamma_j is contained in S, so it lies wholly in S_A or wholly in S_B. If both original walls lie in the same side, the other V-piece solves homogeneous Helmholtz throughout R3 and is compactly supported. Interior analyticity/unique continuation gives that piece zero, contradicting nonempty support.

Therefore the walls must lie in different sides. Interchanging names, Gamma1 subset S_A and Gamma2 subset S_B. The equations are exactly
  L V_A=q1 delta_Gamma1,   L V_B=-q2 delta_Gamma2.
For the convention L Phi=-delta, the actual scattered field s1=-S1 q1 is outgoing and has global distributional source +q1 delta_Gamma1. Thus V_A-s1 is an entire homogeneous outgoing solution and is zero. The global outgoing uniqueness used here can be seen directly from its regular spherical expansion inside a ball: each regular j_l mode has a nonzero incoming Hankel coefficient unless its coefficient vanishes; the outgoing exterior expansion forces all coefficients to vanish. There is no truncation of l,m.

Consequently s1=V_A is compactly supported. It vanishes in an exterior open set, and unique continuation in the connected OWN exterior G1 gives s1=0 throughout G1. The actual Dirichlet trace then says p=0 on all Gamma1, impossible because |p|=1. This contradiction proves S connected.

This step uses the actual normal-source identity s1=-S1q1 for the original plane, not arbitrary nonradiating layer densities. It also uses ENTIRE boundary connectedness to allocate whole sources. Individual density cancellations on coincident patches cannot affect the proof: if the walls are assigned different support sides, those walls are disjoint automatically.

## Consequence and exact remaining limitation

A hypothetical distinct same-plane CB pair cannot have its ACTUAL compact difference split into two spatially separated nonzero parts. A construction that promises the actual mismatch is confined to independent separated compact devices must either fail this description or fail one of the physical hypotheses. This is a conditional construction constraint, not proof that all devices fail.

Connected S does not imply connected int(S), a connected filled active block, a legal CB regrouping or a uniform positive neck width. The support could join through contact sets. No nonradiating-source coercivity, quantitative gap or full-source matching estimate follows. The complete actual pocket/Cauchy system remains unresolved.

## Old/new boundary

The outgoing uniqueness and cutoff product rule are standard. Whole-wall inclusion uses old finite-order/common-patch machinery plus its known-equality-component application; no hidden equality is presumed. C084 gives connected FILLED comparison K for connected original materials, not immediately connected S. The exact relationship to all read priors must be reported; this note makes no worldwide or whole-corpus novelty claim. It may be a new explicit support corollary rather than a new method or new uniqueness coverage.

## Reproduction

Check the support separation is a clopen decomposition of the whole compact set (not an arbitrary component with zero distance to others); use a cutoff constant near both parts; retain complete surfaces in the distributional equation; compare with the actual own scattered field. No executable computation or new numerical certificate is used.


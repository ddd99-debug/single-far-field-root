# C086 R4 V2: direct original-pair rank and component-permuting symmetry

RH_MODE=RETHLAS_ONLY; HISTORY_AWARE; original target UNRESOLVED. Complete scoped author proof. V1 PROOF.md is preserved at SHA256 c2c8863263aba0b68cc7a62c63efafd1551dc9900ff007867f1a15aa50c24c0d.

## Repair scope

The one-active reduction may destroy a symmetry that originally permuted several differing filled components. V1 is correct for the one-active pair it explicitly assumes, but its symmetry premise cannot silently be inherited from an arbitrary pair before recombination.

This V2 applies DIRECTLY to the original arbitrary hypothetical matched pair. No recombination, replacement, deletion, added probe, physical deformation or auxiliary incidence is used in its return to the supplied plane. Complete obstacles, common material and all hidden fields remain unchanged. Finite direction responses are used only when equality is either separately hypothesized for the rank statement or rigorously derived from an actual symmetry of the complete original pair.

## 1. Exact selected theorem

Fix the original real k>0 and direction d in S2. Let D_1,D_2 be bounded open obstacles in R3 with complete one-sided C-infinity boundaries and connected exteriors G_j=R3 minus closure(D_j). Their physical unit-plane fields are

    U_(j,e)=exp(ik e dot x)+s_(j,e), e in S2,

with only s_(j,e) outgoing and U_(j,e)=0 on EVERY physical wall. Assume D_1 and D_2 are distinct and that their full complex far fields match at the original supplied direction d.

Let E be the unbounded component of G_1 intersect G_2, K=R3 minus E, and K_alpha its finite compact connected components. Define the true individual defects

    Omega_(j,alpha)=int(K_alpha) intersect G_j,
    E_(j,alpha)={v in H_0^1(Omega_(j,alpha)):
                (Delta+k^2)v=0 weakly},
    m_(j,alpha)=dim_C E_(j,alpha).

Empty defects have dimension zero. For a finite direction set S with N distinct members, put I=S intersect (-S) and define

    N_(Dj)(I)={a in C^I:
      sum_(e in I)a_e exp(ik e dot x)=0 on WHOLE boundary(D_j)}.

A. If the actual far fields of the ORIGINAL pair match separately for every e in S, then N_(D1)(I)=N_(D2)(I). Writing the common dimension as r, every nonempty original defect satisfies

    m_(j,alpha)>=2N-r.                                      (A)

In particular r=0 if I is empty or lies in an affine direction plane.

B. If a finite Euclidean isometry group permutes the two COMPLETE original obstacles as an unordered pair, equality at the ONE supplied d propagates to its actual direction orbit S. Thus A holds on every original defect without passing to a recombined pair. An affine-plane orbit gives m_(j,alpha)>=2|S|. A reflection or central inversion with Qd different from d gives m_(j,alpha)>=4 on every genuine defect, even if the symmetry exchanges obstacles or permutes their filled components.

C. Suppose both COMPLETE original obstacles are individually invariant under g(x)=o+R(x-o), where R in SO(3) has order N and d is not on its rotation axis. Set

    Omega_j^tot=int(K) intersect G_j
               =disjoint union_alpha Omega_(j,alpha),
    M_j=number of nonempty Omega_(j,alpha).

Let E_j^tot be the complete weak Dirichlet eigenspace on Omega_j^tot, centered at o, and let T v(y)=v(R^-1 y). For omega=exp(2pi i/N), define the complete sector

    E_(j,q)^tot={v in E_j^tot:T v=omega^q v}.

Then for every q modulo N,

    dim_C E_(j,q)^tot >= 2M_j.                              (C)

More locally, on the union of one rotation orbit of L nonempty original defects the bound is 2L in every character. An individually invariant original defect is the case L=1, giving dimension at least two per character. No character action is assigned to a single component that is merely permuted to another one.

These are necessary static restrictions. The original assumptions do not themselves imply the group symmetry or a deficient multiplicity/sector, so full original uniqueness is not concluded.

## 2. Physical and geometric dependencies

The fixed-obstacle physical foundations are the same as the carrying C085 Module0b/B4 foundations: actual solutions are smooth up to their original smooth walls, their zero extensions are Lipschitz on bounded sets, Helmholtz fields are analytic in their true open domains, and outgoing fields have uniform expansion

    s(r theta)=exp(ikr) f(theta)/r+O(r^-2).

A zero outgoing far field gives a zero field outside a ball and then on the connected true exterior. Exterior Dirichlet uniqueness follows from the imaginary Green identity and this Rellich argument. These statements are recalled with proofs in the carrying input and are also restated in V1 PROOF.md sections 2-3. No radiation condition is imposed on a total plane-plus-scattered field.

The exact topological input is Module0a, proof Lemmas 1-3 in

    staged_continuation/terminal_stage_20260926f/carrying_inputs/C085_PROOF.md
    SHA256 7b29df9d480b0ab4736fe3cb0275c6b8a517ab0ea8d4c5a18a5d62150c1f027a.

Only those elementary topological conclusions are used; the symmetry-sensitive recombination is not used. The required proof is reproduced next.

Each admissible obstacle has finitely many complete material components with pairwise disjoint compact closures. Indeed a compact smooth boundary manifold has finitely many connected components, and the material half-chart at each boundary point belongs to one material component; this assignment is locally constant along a boundary component. Every bounded nonempty material component has a boundary component, so there are finitely many. Two material closures cannot meet because the connected material half-chart at a meeting point would join the components.

Let F=closure(D_1) union closure(D_2). Outside a containing ball the common fluid belongs to E, so K is compact. If H is a bounded connected component of R3 minus F, then boundary(H) is contained in F: a point off F has a small connected ball in the common fluid and hence cannot be a boundary point of a different fluid component. Its closure is connected, is contained in K and meets F. Every point of K is either in F or in one such H. Consequently each K-component contains at least one complete original material closure. There are only finitely many such closures; hence finitely many K_alpha. They are compact and mutually positively separated. Each bounded hidden common-fluid H remains wholly in its own K_alpha.

For every alpha,

    boundary(K_alpha) is contained in F and in closure(E).    (4)

If a boundary point were outside F, its open common-fluid component would make it either an exterior point of K or an interior point of that K_alpha, a contradiction. Positive separation from the other K-components shows that every point just outside K_alpha sufficiently near its boundary is outside all K and therefore in E. This proves (4). These arguments require no smoothness, finite perimeter, transversality, or finite decomposition of the intersections of the original walls.

A distinct matched pair is automatically nonempty in both members: if one were empty, its scattered field would be zero, so the other's scattered field would also vanish by Rellich; its total plane is nowhere zero and cannot satisfy its nonempty complete Dirichlet wall.

## 3. Actual rough-defect membership on EVERY original filled component

Assume for this paragraph that matching holds for one actual plane e. The actual total fields agree on E by Rellich and analytic continuation there. They are not identified in bounded common-fluid components.

Fix a nonempty Omega=Omega_(j,alpha). A point x of its boundary either lies on the original boundary of D_j, or lies on boundary(K_alpha) in the true open G_j. To see this, use the boundary inclusion for int(K_alpha) intersect G_j; points strictly inside D_j cannot lie in the closure of G_j, and points already inside both open sets cannot be boundary points.

The first case has zero actual trace. In the second case (4) says x belongs to the other original material closure. It is not an interior point of that material, since that would put it inside K_alpha; hence x is on the OTHER physical wall. Choose points x_n in E tending to x. The other actual field tends to zero on its smooth wall, while U_(j,e) is smooth through x because x belongs to its true G_j. Equality on E therefore gives U_(j,e)(x)=0. This proves the whole boundary value is zero, including all rough intersections.

Extend U_(j,e) by zero into its OWN obstacle only. Smooth original-wall regularity and zero trace make this extension W locally Lipschitz on a ball containing K. No homogeneous equation through its material is claimed; its genuine normal-wall source remains. The restriction to Omega obeys

    |U_(j,e)(x)| <= L dist(x,boundary(Omega))

for a finite L. A distance cutoff eta_epsilon equal to zero for distance<=epsilon and one for distance>=2epsilon has gradient O(epsilon^-1). The H1 difference between eta_epsilon U and U tends to zero: every error is supported in the shrinking interior boundary layer; the product U grad eta_epsilon is uniformly bounded there by the displayed distance estimate, and that layer's measure tends to zero. Mollification of each compactly supported cutoff inside the open Omega proves U|Omega belongs to H_0^1(Omega).

The actual equation in G_j proves the weak Helmholtz equation on Omega. The conjugate belongs as well because all coefficients and the boundary condition are real.

For any bounded open Omega, its H_0^1 zero extension into a containing cube has compact embedding into L2, by the ordinary cube Fourier-tail estimate. An infinite orthonormal family of k2 eigenfunctions would have identical gradient norm k, contradicting compactness. Thus each complete E_(j,alpha) is finite-dimensional. No artificial smooth boundary or finite-mode truncation enters.

The finite positive separation of the K_alpha gives

    H_0^1(Omega_j^tot)=direct sum_alpha H_0^1(Omega_(j,alpha)),
    E_j^tot=direct sum_alpha E_(j,alpha).                    (5)

For example, choose smooth cutoffs equal to one near each K_alpha and supported in pairwise disjoint neighborhoods. Multiplication splits compactly supported approximants in the total open domain; conversely, zero extension of each component approximant lies in the total H_0^1 space. Norms and weak equations split, proving (5). This fact will justify component localization in the sector count.

## 4. Exact finite-incidence relation kernel

Fix one actual nonempty D with connected exterior and a finite S. For any nonempty open O in that true exterior,

    dim_C span{U_e|O, conjugate(U_e)|O:e in S}
      =2|S|-dim_C N_D(S intersect (-S)).                     (6)

Here is the full argument. A finite sum P=sum c_e exp(ik e dot x) over distinct directions cannot be O(1/|x|) at infinity unless every c_e=0. Its mean squared modulus over B_R tends to sum|c_e|2 because every nonconstant exponential cross term has mean tending to zero. O(1/r) decay makes that same mean tend to zero. This proves the assertion.

If

    sum_(e in S)a_e U_e + sum_(e in S)b_e conjugate(U_e)=0

on O, analyticity continues the relation through connected G_D. Apply the preceding plane-separation assertion to the incident part, since the scattered part is O(1/r). With I=S intersect (-S) one obtains a_e=b_e=0 off I and b_e=-a_(-e) on I.

The remaining scattered relation is outgoing A=sum a_e s_e plus incoming B=sum b_e conjugate(s_e). Their expansions give

    exp(ikr)A_infty(theta)+exp(-ikr)B_infty(theta)+O(r^-1)=0.

Along r=2pi n/k and r=(2pi n+pi/2)/k both amplitudes must vanish. Rellich applied to A and conjugate(B), followed by continuation, yields A=B=0. The full wall condition now says P_a=sum_(e in I)a_e p_e is zero on WHOLE boundary(D).

Conversely, if P_a is zero on that wall, its actual outgoing scattered field sum a_e s_e is zero by exterior uniqueness. The conjugate entire incident polynomial is

    conjugate(P_a)=sum_(e in I)conjugate(a_(-e)) p_e,

and also has zero whole-wall trace, so its scattered field is zero. Conjugating shows the incoming part with b_e=-a_(-e) is zero as well. The plane parts cancel identically. Thus all field relations are in a linear bijection with N_D(I), and rank-nullity proves (6).

If I lies in an affine direction plane, choose t nonzero and beta real with t dot e=beta for all its directions. Then every P_a satisfies

    P_a(x+s t)=exp(ik beta s)P_a(x).

A nonzero such entire analytic polynomial is nonzero at some interior point x0 of the nonempty open D. Follow the ray x0+s t to its first exit from the bounded D. The displayed formula remains nonzero there, contradicting its zero whole-wall trace. Thus N_D(I)=0. If I is empty this is immediate.

For two actual obstacles matching separately at all e in S, a vector a belongs to N_(Dj)(I) if and only if sum a_e f_(j,e)=0, by the actual scattered solution and Rellich. Their full matched columns therefore identify the two nullspaces. By section 3 all 2N fields restrict into each nonempty E_(j,alpha), and their restriction rank is (6), since any relation continues through their own connected G_j. This proves A on EACH ORIGINAL component without recombination.

## 5. Complete-pair symmetry propagates the original equality directly

For g(x)=Qx+b, the actual unit-plane field and far field obey

    U_(gD,Qe)(x)=exp(ik (Qe) dot b) U_(D,e)(g^-1 x),
    f_(gD)(theta;Qe)
      =exp(ik (Qe-theta) dot b) f_D(Q^T theta;e).              (7)

Indeed the first expression has incident part exactly exp(ik(Qe) dot x), satisfies the complete transformed wall and has an outgoing scattered part. Physical uniqueness identifies it. The expansion |x-b|=|x|-theta dot b+O(1/|x|) gives the second formula, including its translation phase.

If g permutes the original unordered pair, the common phase factor in (7) sends original equality at d to equality at Qd, regardless of whether labels are preserved or exchanged. Every element of a finite group gives equality on its direction orbit S. This proves the data premise for A directly on the ORIGINAL pair.

The group preserves F and therefore its unbounded exterior E and total filled K. It may permute the K_alpha. Nothing requires an individual K_alpha to remain fixed for the separate rank bound A. A two-element reflection or inversion orbit with Qd distinct from d has two directions and affine-plane support, so each original genuine defect has dimension at least four. If Qd=d, only the inherited two-phase bound follows.

This proves B, avoiding the precise symmetry-loss issue of one-active recombination.

## 6. Cyclic sectors on the total actual defect, allowing component permutation

Assume C's complete individual invariance. In centered coordinates y=x-o, let d_l=R^l d and

    W_(j,l)(y)=exp(-ik d_l dot o) U_(j,d_l)(o+y).

The orbit has exactly N distinct directions because d is not on the axis. All directions lie in the affine plane a dot e=a dot d. Thus all 2N fields W_(j,l) and their conjugates are linearly independent on EVERY nonempty original defect by (6).

The complete geometry symmetry maps each K_alpha to K_(pi(alpha)). Since each D_j is individually invariant, it maps Omega_(j,alpha) to Omega_(j,pi(alpha)); it also preserves which defects are empty. It acts on their total union and on the complete H_0^1 eigenspace. In centered coordinates (7) gives exactly

    T W_(j,l)=W_(j,l+1),   T v(y)=v(R^-1 y).                 (8)

For each nonempty alpha define a function in the total eigenspace by component localization:

    F_(alpha,l)(y)=W_(j,l)(y) on Omega_(j,alpha)-o,
                 =0 on the other defect components.

By the finite H_0^1 direct sum (5), F_(alpha,l) and its conjugate are legitimate members of E_j^tot. They are NOT asserted to be global physical fields on G_j or homogeneous zero extensions across physical walls. Localization is used solely inside the complete Dirichlet eigenspace.

These 2NM_j localized functions are linearly independent: restrict a proposed relation to each component and apply the already proved actual field independence on that nonempty open set.

Equations (8) and the geometry action imply

    T F_(alpha,l)=F_(pi(alpha),l+1),
    T conjugate(F_(alpha,l))=conjugate(F_(pi(alpha),l+1)).    (9)

The permutation of the MN basis indices (alpha,l) is FREE under the cyclic group of order N. A power h that returns an index must have l+h=l modulo N, so h=0 modulo N; conversely the Nth power is the identity. It therefore has exactly M_j index orbits, each of length N. The independent conjugate family gives a second M_j such orbits.

On an index orbit choose a representative basis vector B and form

    B_q=(1/N)sum_(h=0)^(N-1) omega^(-qh) T^h B.

Then T B_q=omega^q B_q. The discrete Fourier matrix is invertible on each N-element independent orbit, so for each q one obtains exactly one nonzero eigenvector from each of the 2M_j independent orbits. The resulting 2M_j vectors are independent, being invertible combinations within disjoint parts of an independent basis. Hence the complete q-sector has dimension at least 2M_j, proving C.

Restricting this proof to the invariant union of one orbit of L nonempty defect components gives dimension at least 2L in every character. When a component itself is invariant, L=1. If a symmetry only exchanges D_1 and D_2, it maps their two spaces instead of acting on either one; no individual sector statement is then made.

## 7. Hostile audit, exact scope, and first open arrow

- The repaired assembly issue is real: an original finite group can permute active K_alpha, and a one-active selection can break that group. V2 never performs that selection.
- A finite direction polynomial can vanish on a complete smooth compact wall when its support is not restricted as above. R2's exact finite cosine construction with actual retained C gives nonzero N_D(S) for each single obstacle. It supplies matching only for the combined auxiliary incidence, NOT separately for every constituent plane. Thus it attacks unconditional independence, not A with all its premises.
- Every rank statement uses actual complete physical responses and their true connected exteriors. Hidden common fluid is retained, and equality of the two fields is only used on E to transfer boundary values.
- The stronger total-sector bound uses valid eigenspace localization (5). It does not reinterpret localized eigenfunctions as new physical illuminations or erase their possible global boundary sources.
- Common material, arbitrary components and topology are retained. The basic A has no symmetry assumption; B and C explicitly impose symmetry on the complete original obstacles, not on a selected active body alone.
- Schiffer finite-eigenspace counting and finite-group character decompositions are classical/previously used methods. Phase070's sparse angular argument and phase071's local C3 projectors are credited in TERMINAL_FOLLOWTHROUGH.md. No worldwide novelty claim is made.
- Original geometry admits no automatic useful symmetry. The exact coordinate-covariance test in TERMINAL_FOLLOWTHROUGH.md shows that jointly moving geometry and plane, then pulling back to the fixed original defect, gives only scalar multiples of U; conjugates return exactly the inherited two-dimensional span.

First open original arrow: obtain a further independent actual response or a restrictive property of the complete defect eigenspaces for an arbitrary unchanged one-plane matched pair WITHOUT an additional symmetry or geometry premise. Neither V1 nor V2 proves that arrow.

## 8. Reproduction

Read the exact original input, then verify sections 2-3 against the carried full topology and original-wall regularity arguments. Check the relation-kernel bijection in section 4 and all translation phases in (7). Finally verify the finite direct-sum localization and free index permutation (9), which is an exact finite algebraic argument. No numerical computation or verifier verdict is a premise. V1 remains frozen; this distinct V2 is submitted to root for independent review. Original full-class alternative remains UNRESOLVED.


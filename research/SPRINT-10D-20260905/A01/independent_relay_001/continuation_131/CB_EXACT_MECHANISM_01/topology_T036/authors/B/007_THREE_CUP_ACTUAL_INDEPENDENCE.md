# B007 — same-cup three-copy actual independence and filled-envelope restriction

AUTHOR candidate, bounded M004 followthrough, no new radius or material formula. Method status: OLD analytic continuation and complete C033 tangent-sheet tool, applied to the actual A003 cups. No novelty, new matching state or CB terminal conclusion.

## Exact object and source

Use precisely A003's cup with its fixed R>0, original k>0 and d=e3. Let e(t)=0 for t<=0 and exp(−1/t) for t>0, sigma(t)=e(t)/(e(t)+e(1−t)), eta(s)=2sigma(4s−2). Let

    T(s)=2R+(R/8)s, m(s)=(R+T(s))/2, h(s)=(T(s)−R)/2,
    D={r>0: ((r−m(s))/h(s))²+eta(s)<1}, s=n.e1.

Take rotations Q_j about e3 by 2pi j/3, j=0,1,2, and a_j=Q_j e1, D_j=Q_j D, U_j(x)=U(Q_j^(-1)x). These are the ACTUAL own-exterior responses to the same coefficient-one p. No chamber eigenfunction or wall normal is prescribed independently.

The base geometry has eta=0 for s<=1/2, eta>0 for s>1/2, and material present exactly for s<5/8. Its radial endpoints where present are

    r_±(s)=m(s)±h(s)sqrt(1−eta(s)).

In particular r_−=R and r_+=T(s) for s<=1/2. The outer endpoint is strictly BELOW T(s) for 1/2<s<5/8; its difference from T is flat to every order at1/2.

The defining boundary is smooth: away from r=m its radial derivative is nonzero; at r=m, s=5/8 the derivative eta'(5/8) is positive and the angular gradient of s is nonzero. The direction set s<5/8 is a disk. The two radial boundary sheets join along its rim, giving a connected full boundary, and the interval fibers give connected material. The complete fluid consists of an inner radial region and an outer radial region joined through the nonempty opening s>5/8; both can be joined radially to that opening. Thus the own exterior is connected. All thicknesses are finite positive on compact interior directions. The argument below uses these CB properties, not an inferred graph topology.

## 1. Complete inner-sphere trace independence

Put f_j(n)=U_j(Rn), taken as the smooth trace from the actual common ball. It vanishes when n.a_j<=1/2 because that sphere point belongs to the actual complete inner wall of D_j. The NONZERO set of f_j is contained in C_j={n:n.a_j>1/2}. The closed supports may touch at cap boundary points; disjoint closed supports are not claimed.

For i!=j, |a_i+a_j|=1. If n belonged to both C_i and C_j, then n.(a_i+a_j)>1, impossible. Consequently f_i conjugate(f_j)=0 pointwise. Rotation preserves their common norm.

Each f_j is nonzero. Here is the full fixed-radius proof, including all resonances. If f_0=0, the actual regular field in B_R has the expansion

    U(rn)=sum_(l,m) b_lm j_l(kr)Y_lm(n),
    b_lm j_l(kR)=0 for EVERY l,m.

Only finitely many l can satisfy j_l(kR)=0. For t=kR fixed, use the convergent series

    j_l(t)=t^l/(2l+1)!! [1−t²/(2(2l+3))+t^4/(2²·2!(2l+3)(2l+5))−...].

Successive absolute term ratios are t²/[2(n+1)(2l+2n+3)]. For sufficiently large l the first ratio is below1 and all later ratios are smaller; the alternating bracket is strictly positive. Thus every nonzero b_lm belongs to a finite set of angular degrees, retaining all m and any resonant multiplicities.

That finite spherical sum extends to an entire Helmholtz solution: regular j_l(kr)Y_lm has a power series in r² times a homogeneous harmonic polynomial. Each fixed j_l is O(1/r) on the real large-radius axis, so the finite sum is uniformly O(1/r). On the connected OWN exterior G_D this entire field and actual U agree in B_R and hence everywhere by analyticity. This contradicts actual U=p+O(1/r), |p|=1. Therefore f_0 is nonzero, and so are its rotations.

It follows EXACTLY that

    ||sum_j c_j f_j||²_L2(S²)=||f_0||²_L2(S²) sum_j |c_j|²,

where ||f_0||²>0 but no numerical lower bound is claimed. Thus all three full traces, and their actual fields on every open subset of B_R, are linearly independent over C. This is not an inverse for arbitrary target Cauchy errors.

## 2. Additional source-specific check: exterior independence at the actual flat transition

Fix i and define

    n_i*= (1/2)a_i+(sqrt(3)/2)e3,
    x_i*= (33R/16)n_i*.

At this point s_i=1/2, s_j=−1/4 for the other two indices. Cup i has its outer wall at radius T(1/2)=33R/16. Both other cups have outer radius T(−1/4)=63R/32. The exact separation is3R/32. Hence a small ambient ball B_i about x_i* lies wholly in the OTHER TWO actual exteriors. Its outer side beyond the i-wall belongs to the unbounded common exterior E of all three copies, by the radial path to infinity. No unknown field is evaluated through another solid.

Suppose sum_j c_j U_j=0 on E and choose i with c_i nonzero. On B_i define the analytic ACTUAL two-survivor combination

    A=−sum_(j!=i) (c_j/c_i)U_j.

It equals U_i on the outer fluid half-neighborhood by the presumed relation. On the part s_i<1/2, the actual i-wall coincides with the analytic reference surface r=T(s_i), and U_i=0 there. Thus the restriction of analytic A to that connected analytic reference surface vanishes on an open set. The real-analytic identity theorem gives A=0 on the whole nearby reference surface, including s_i>1/2.

For s_i>1/2 close to1/2, the ACTUAL outer wall is r=r_+(s_i)<T(s_i); the reference surface lies in the actual fluid. The exterior neighborhood of this single smooth wall is connected. Since A=U_i in an exterior open subset, they agree throughout it, and in particular U_i=0 on that reference surface portion.

At x_i* the actual wall and reference wall are tangent, their jets even agree to all orders, and the strictly positive gap occurs on an open side accumulating at x_i*. Apply the fully read C033 tangent-secondary-sheet lemma to Re U_i on its actual smooth outer wall. Re U_i is nonzero on every own-fluid open set because of the original plane at infinity. The lemma forbids the second zero sheet. Contradiction.

Every possible nonzero coefficient c_i therefore gives a contradiction. The actual three fields are linearly independent on the unbounded common exterior. This is a full-field assertion, with no finite far-field sampling or free-source argument. It also applies to every subset of these three fields by setting omitted coefficients to zero.

## 3. What this pays at actual handoffs

A regular availability handoff at a patch where one donor disappears and the others survive yields a nonzero constant linear relation among the involved ACTUAL fields on the adjoining common-fluid component, by full value and normal matching. Section1 rules out such a relation on the common inner ball; section2 rules it out on a component reaching the far exterior. Neither conclusion rests on the row sum being1 in a bounded cell.

For these specified cups, every pair of opening caps is disjoint. At every direction at least one cup in any pair has eta=0 and hence the full radial interval (R,T). Every other present interval overlaps it: its lower endpoint is <=m<=25R/16, whereas the full interval reaches >=15R/8. Thus each pairwise or triple material union has one radial interval starting atR in every direction. Its fluid intersection has exactly the inner B_R and the unbounded radial exterior. This pays the component-access alternatives for the active subsets; it is not inferred from connected own exteriors alone.

At the inner sphere, two surviving copies are never BOTH available through a single donor-wall patch: that would require two disjoint caps simultaneously. Shared inner-wall portions lose at least two same-sided donors together. If a proposed regular glued crossing nevertheless exists, its full trace equation produces a dependence of the available inside-ball fields, excluded by section1. Actual simultaneous corners and proposed target smoothness still require their own geometry checks; this is not an assertion that any rough partition is automatically covered.

## 4. Exact filled-envelope consequence for this SAME three-copy object

Set K3=R³ minus E, where E is the unbounded common exterior of the three actual cups. Suppose a lawful CB target T is contained in K3 and has a finite constant-cell representation using just these fields, full source-free seams, all physical walls zero, and exterior row U0.

Take a small relatively open outer patch P of Gamma_D0 around x_0*. It is strictly outside D1 and D2, exposed to E, and K3 locally equals closure(D0). No point of P can be interior to T.

If P lies in closure(T), the two smooth walls coincide on an open same-sided exposed patch. The full C033 common-patch theorem gives T=D0.

Otherwise choose z in P intersect G_T and a small ambient ball B contained in G_T and both surviving donor exteriors. On the inward half B intersect D0, U0 is unavailable. An open cell there therefore has V=c1 U1+c2 U2. Source-free analyticity extends this equality throughout B. On its outer half V=U0, so U0−c1U1−c2U2=0 on an open part of E, hence throughout E. Section2 forbids this nontrivial actual dependence. Thus this second case is impossible.

Therefore T=D0. This excludes a distinct smooth exact target INSIDE THE FILLED THREE-CUP ENVELOPE, with all whole/partial material swaps and bounded pockets retained. It is a scoped old-method application with new exact checks for this supplied object, not a global finite-orbit theorem.

## 5. First remaining arrow and acceptance boundary

The supplied same-cup three-copy field palette cannot supply the proposed inner or outer full-Cauchy dependence, and cannot give a distinct envelope-contained CB target. A target protruding outside K3 or a different genuine source structure is not excluded by section4. Such a proposal must provide the actual complete zero wall and full source/Cauchy closure; no arbitrary port, local odd reflection or graph conjugacy pays it.

This does not make all coefficients globally constant for arbitrary orbit geometry. It does not change the original CB/SC question, produce a matching state, or establish worldwide novelty. Author proof only; independent nonauthor reconstruction and verifier submission have NOT occurred. The exact carrying source is the full C033 proof, not the correctness labels of A003 or M004.

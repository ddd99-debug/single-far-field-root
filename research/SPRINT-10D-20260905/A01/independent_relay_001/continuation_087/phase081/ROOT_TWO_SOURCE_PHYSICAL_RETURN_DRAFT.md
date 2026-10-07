# Root proposed removal of the straight-disk enclosure hypothesis

AUTHOR_RESEARCH, not independently reviewed or fresh accepted. This is a concrete follow-through after reading the complete C1 two-source attempt and STRATEGY/TWO_SOURCE_ENCLOSURE_V2. It concerns ONLY that fixed two-center outgoing source family, not arbitrary original counterpairs. The original problem remains UNRESOLVED.

## Proposed stronger conclusion

For the two nonzero coefficients A,B and the two disjoint radius-one disks centered at (+/-2,0,0) in z=0, with imaginary displacement i e3 and p=exp(iz), the displayed full far field cannot be that of ANY nonempty admissible sound-soft obstacle D. Do not assume the full straight disks lie in D. One-zero-coefficient cases are covered separately by the already submitted one-center theorem, not by equatorial discreteness.

The proposed route uses only necessary inclusion of the two singular RIMS, then the boundary of the unbounded PLANAR fluid component. It does not identify the principal-branch field with the actual field in every hidden fluid component.

## 1. Local continuation and necessary rim containment

Assume an actual scattered field s_D has the prescribed far field. Rellich identifies s_D with the two-source expression outside a large ball. The only real zeros of R_plus^2 and R_minus^2 are their disjoint rim circles L_plus,L_minus. Off those curves, each square root admits local analytic branches, and the formula analytically continues along any chosen real path avoiding the rims. Every branch still solves Helmholtz locally. The entire explicit disk cut is a representation cut, not an additional true physical source-free equality premise.

The connected open three-dimensional true exterior G_D, after removing finitely many smooth curves, remains path connected: polygonal paths in an open connected set can be locally perturbed to miss curves of codimension two. Thus any point of G_D off the rims is reached from the far region by one such path. Local uniqueness/analytic continuation identifies the continued expression along this path with s_D. No evaluation through material occurs. Global single-valuedness of a chosen square root is NOT assumed.

At a point y of L_plus, R_minus^2(y) is nonzero because the rims are disjoint. Along any small fluid approach with R_plus tending to zero, either continued branch has

    A exp(i R_plus)/R_plus = A/R_plus + i A + O(R_plus).

The other summand stays bounded on either local branch, so no cancellation of the 1/R_plus singularity is possible when A is nonzero. The same applies to L_minus and B. If y is a true fluid point, s_D is bounded in a neighborhood. If y lies on the smooth original wall, s_D is bounded up to that wall; use a short outward normal ray in G_D, connecting its initial point to infinity as above. The squared radius on that ray is nonzero for sufficiently small positive ray parameter (if the linear coefficient vanishes, its positive quadratic term does not), tends to zero, and hence still yields divergence. Both cases contradict boundedness of s_D. Therefore each entire rim is contained in the OPEN material D. Compactness gives positive distance from each rim to the complement of D.

This step needs careful independent checking of path continuation, the fluid normal approach, and the absence of cancellation. It does NOT prove that the full straight disk is in D and does not require that assertion.

## 2. The unbounded planar fluid component sees the principal branches

Let Pi={z=0}, O=D intersect Pi, and E_P be the unbounded connected component of Pi minus closure(O). O is bounded and open and contains neighborhoods of BOTH complete rim circles. The Jordan separation of each circle implies E_P lies outside BOTH closed disks: any planar path from the interior of either disk to infinity crosses its rim contained in O. The uniform rim collars also imply closure(E_P) has positive distance from each disk.

Every point of E_P can be joined to the far planar region within E_P, staying in actual fluid and outside both cuts. Along this path the roots are the principal positive real radii, so the actual field s_D equals the displayed principal-branch two-source expression there. This identification is made ONLY on that accessible planar component, not on all of G_D intersect the branch domain.

The compact planar boundary boundary_Pi(E_P) lies on the actual boundary of D. Indeed a point of that boundary outside closure(O) would have a small connected planar neighborhood in the complement and hence belong to the same open component; a point inside O cannot be approached by E_P. Continuity from E_P and the true zero-wall trace give U=0 on this entire planar boundary. It is a compact subset separated from the disks.

## 3. Equatorial discreteness gives the contradiction

Use the complete Lemmas 1--3 of STRATEGY/TWO_SOURCE_ENCLOSURE_V2, not a numerical zero search. They prove that the principal-branch zero set in Pi minus the disks is locally discrete for ANY two nonzero A,B, by the strict similarity invariant I(r)=1/r+4/r^3 of exp(ir)/r. Its intersection with a compact subset separated from the disks is finite.

However boundary_Pi(E_P) is infinite. For example choose x0 in O and, for each planar unit direction v, let t_*(v) be the largest t>=0 with x0+t v in closure(O). Boundedness and openness at x0 give 0<t_*<infinity; compactness gives the endpoint in closure(O). Every point of the ray beyond t_* lies in the unbounded planar fluid component, so x0+t_*v lies in boundary_Pi(E_P). Distinct directions give distinct points. This contradicts finite intersection with the equatorial zero set.

If these steps survive hostile checking, they remove the enclosure assumption for this source family's physical far-field exclusion. They do not exclude multiple arbitrary complex centers, finite multipoles at both centers, infinite source distributions, or actual general obstacle fields. The two-center candidate still would not constitute a same-data obstacle pair.

## Verification obligations and attribution

The root proposes the rim-containment and unbounded-planar-component argument. The strict spiral invariant and zero-set discreteness are the existing current STRATEGY/lead proof, whose FULL exact statement and derivation are required dependencies. Request a nonauthor check before promotion, especially of the branch-cut/hidden-fluid distinction. Any new fresh submission must include this full return proof and the full spiral proof; it cannot inherit the one-center or relative-energy verdicts.

## Immediate root hostile-test correction: planar tangencies must be retained

The ORIGINAL definition of E_P in section 2 is insufficient: closure(D intersect Pi) need not equal closure(D) intersect Pi. A ball tangent to Pi from one side has a physical wall point on Pi but an empty open planar section. Therefore Pi minus closure(O) need not consist entirely of true fluid. This is an actual flaw in that definition, not a failure of the proposed conclusion. The original text above is retained as rejected draft evidence.

Corrected definition throughout sections 2--3:

    F_D = closure(D) intersect Pi, a compact planar closed set;
    E_P = the unbounded component of Pi minus F_D.

This E_P consists only of true fluid and includes the planar exterior of a sufficiently large ball. The rim neighborhoods in D still separate E_P from both full disks by Jordan separation and positive collars. Thus its closure stays a positive distance from those disks. Every point of E_P connects to the far region through actual planar fluid, giving the principal-branch equality there exactly as before.

For a point y in the planar boundary of E_P, if y were outside F_D, a small connected neighborhood in Pi minus F_D would place y in the same open component as its nearby E_P points. Hence y belongs to F_D. It cannot belong to the open D since E_P approaches it, so y is on the actual boundary of D. The zero trace and principal-branch continuity therefore hold there, including all tangencies.

Choose x0 in D intersect Pi and redefine the last-exit parameter as

    t_*(v)=max {t>=0 : x0+t v belongs to F_D}.

Compactness of F_D, boundedness, and the open material neighborhood of x0 give a finite positive maximum. Beyond it the ray lies in Pi minus F_D and connects to infinity, so it lies in E_P. The endpoint is on its boundary. Distinct v give distinct endpoints, proving the same infinite compact boundary contradiction. This corrected formulation does not discard tangent material points or hidden planar components.

Independent review must use this correction; no acceptance is claimed for either draft version.

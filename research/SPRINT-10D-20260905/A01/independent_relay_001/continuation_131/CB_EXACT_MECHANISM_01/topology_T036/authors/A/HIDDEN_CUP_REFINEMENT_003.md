# J036/A003 — remove exposed common walls; retain an actual hidden component

Author refinement of A002. A002's equal outer spherical surfaces would share exposed wall patches and are not retained as the principal candidate. D intersect SD is also NOT adopted as an admissible final target. No fields for A002 are transferred to the changed material below: U is redefined as the actual original-p solution for this D.

## Exact smooth geometry, chosen before its actual field

Let e(t)=0 for t<=0 and e(t)=exp(-1/t) for t>0. Let sigma(t)=e(t)/(e(t)+e(1-t)), and eta(s)=2 sigma(4s-2). Thus eta=0 for s<=1/2, eta=2 for s>=3/4, eta=1 only at s*=5/8, and eta'(s*)>0.

Fix a positive inner radius R once, put T(s)=2R+(R/8)s, m(s)=(R+T(s))/2 and h(s)=(T(s)-R)/2. With r=|x|, s=x1/r, define

    D={ r>0 : ((r-m(s))/h(s))^2 + eta(s) <1 }.

Let SD be its reflection in x1=0. This is a real Euclidean smooth cup, not a graph model or limiting tube. Both cups have positive thickness. D has an opening towards +e1; SD towards -e1. Each cup is ball-like, with connected boundary and own exterior. Smoothness and topology are to be checked directly from the displayed defining function.

On every direction at least one eta(+-s) vanishes. Consequently the union contains a full collar outside r=R. The two radial material intervals overlap whenever both are present: each lower endpoint is <=m(+-s)<=25R/16, whereas a full partner interval reaches at least15R/8. Their union has precisely one radial interval (R,tau(s)). Hence the common fluid consists of the hidden H=B_R and the unbounded radial exterior r>tau(s).

The inner spherical pieces common to D and SD face H and are NOT exposed to the unbounded common fluid. The upper complete radial surfaces T(s) and T(-s) agree only when s=0. The rounded lip portions occur in opposite disjoint caps. Potential intersections of a lip with the other outer surface are curves, not open common walls. Thus these actual orbit copies avoid shared exposed open walls.

## Nonautomatic check, including resonances and source normal data

Try the M002 disappearing-field handoff through an inner-sphere patch adjacent to H and one of the two actual openings. Both value and normal data would force actual U_S=lambda U in H, lambda nonzero; H reflection invariance forces lambda=+-1. Together with the actual own-wall zero data this forces U=0 on all of boundary H.

NEW substantive input: a spherical chamber Dirichlet eigenspace at a fixed positive k is finite but need NOT be simple. Every member has an entire regular spherical-wave extension decaying like1/r on real rays. If the actual cup solution U coincided with such a germ in H, connectedness of its OWN exterior (via its actual opening) would continue this entire germ to infinity, contradicting U=p+outgoing and |p|=1. This is an actual illumination obstruction to the hidden-port realization, not exterior-overlap propagation.

For a nonvacuous resonant instance one may fix kR=zeta, where zeta is the unique zero of sin z-z cos z in (pi,3pi/2). The l=1 eigenspace already has dimension3. No radius scan, optimization or assumption of a simple eigenvalue is involved, and no old spherical-obstacle interior-zero test is resumed. The pending proof will handle every kR and all its resonant angular degrees at once.

## Exact current boundary

The remaining work is to write the complete finite-eigenspace continuation proof and verify every geometry/source-normal statement above. If successful, this rejects this specified hidden-component mechanism only. It does not exclude general hidden chambers whose eigenfunctions have no entire continuation through the material, and it supplies no CB/SC terminal theorem.

# Exploratory rational variant: outside the T1 fresh target

AUTHOR_ONLY. Preserve this already-written exploration separately; it is not a required verification target and no further extension is pursued.

## 6. Exact periodic variant: nonnested and disconnected physical pairs

This optional strengthening does not alter the grid or proof above. Let Q=2^20. For each northern grid point (i<M/2, all j), put

    a=tan(theta_i/2)cos(phi_j), b=tan(theta_i/2)sin(phi_j),
    p=floor(Qa+1/2), q=floor(Qb+1/2), A=Q^2+p^2+q^2,
    nu_ij=(2pQ,2qQ,Q^2-p^2-q^2)/A.

For its antipodal southern partner assign minus nu_ij; retain all the weights w_ij. The inverse stereographic map

    S(a,b)=(2a,2b,1-a^2-b^2)/(1+a^2+b^2)

has derivative operator norm 2/(1+a^2+b^2)<=2, as is verified by taking the two column inner products of its derivative. The rounding error in (a,b) is at most sqrt(2)/(2Q), so |nu_ij-omega_ij|<=sqrt(2)/Q<2/Q for each pair. Consequently the modified finite sum V_rat obeys (1) with delta replaced by delta+2/Q. The exact bound remains

    8(delta+2/Q) < 528/28672+1/65536 <1/50.

The same monotonicity construction gives an exact real-analytic star-shaped zero-wall interior E contained in B_(4/k)(0). The modified angular measure g_rat is still positive, normalized and finitely atomic, even if coinciding directions are combined. Its field is nonzero since V_rat(0)=1.

Every nu_ij has rational Cartesian coordinates. Let L be the positive integer product of the displayed denominators A over the northern half-grid. This is an exact finite definition; there is no need to expand this integer or to publish a table. Every L nu_ij has integer coordinates. Hence, with

    T=(20pi L/k)e1,

one has V_rat(k(x+T))=V_rat(kx) exactly. In particular all translates E+mT have full zero boundaries. Their enclosing balls of radius 4/k are pairwise disjoint because |T|>=20pi/k>8/k.

The pair E and E+T is disjoint and nonnested and has identically zero scattered fields for g_rat. Alternatively choose

    D_A=E union(E+T), D_B=E union(E+2T).

These are different and neither contains the other; each has two components and its complete boundary is the disjoint union of two real-analytic zero walls. Their exteriors are connected: a point inside one enclosing ball but outside its radial graph can exit that ball along the center's outward ray without entering any other ball; the complement of the finite disjoint enclosing balls is path connected (a polygonal path can be rerouted along the finitely many encountered ball boundaries). Thus all original geometric admissibility conditions hold, including connected exterior despite disconnected obstacle and boundary.

The single same v_(g_rat) is the total field for both obstacles, with scattered part zero. This proves T1b. The phase periodicity belongs to the alternate finite standing incidence; no step turns it into a single incident direction.

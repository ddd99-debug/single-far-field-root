# C005 — an actual Hausdorff witness and a precise cost for the finite antipodal family

AUTHOR_RESEARCH. This responds to A's finite-N antipodal reassignment. It checks geometry and increasing-N costs, not a new Borsuk-Ulam theorem or a general nonexistence result.

## 1. A genuine Hausdorff estimate, including angular shifts

Let R>0 and h be a real C1 function on the unit sphere, in PHYSICAL length units, with H=||h||_infty<R and L=||grad_S2 h||_infty. Let D_+ and D_- be the solid radial graphs R+h and R-h about the same center. Put r_min=R-H>0. Then

 2H/[1+pi L/(2r_min)] <= d_H(closure D_+,closure D_-) <=2H.   (1)

The upper bound follows by comparing points on the same radial segment. For the lower bound, exchange + and - if necessary, and take omega0 with h(omega0)=H. Set x=(R+H)omega0. This point is outside closure D_- since the same ray in D_- ends at R-H. A closest point y=s eta to x on closure D_- is on its boundary, so s=R-h(eta)>=r_min. Both |x| and |y| are at least r_min. The exact identity

 |x-y|^2=(|x|-|y|)^2+|x||y||omega0-eta|^2

gives |omega0-eta|<=|x-y|/r_min. Geodesic distance on the unit sphere is at most (pi/2) times chordal distance. Hence

 2H=(|x|-s)+h(omega0)-h(eta)
       <=|x-y|+L*(pi/2)|omega0-eta|
       <=[1+pi L/(2r_min)]|x-y|.

This proves the lower bound. It explicitly pays the possible angular displacement of the closest wall point; the generally false identity d_H=2||h||_infty is NOT used.

## 2. A concrete finite coefficient sphere

Consider h_c(mu)=epsilon sum_(l=0)^Q c_l P_l(mu), where sum c_l^2=1 and epsilon>0 is a PHYSICAL length. All c_l are real actual wall parameters, and the incidence is still the original coefficient-one plane. Orthogonality gives

 epsilon/sqrt(2Q+1) <=||h_c||_infty<=epsilon sqrt(Q+1).       (2)

For the lower bound, (1/2)int_-1^1 h_c^2=epsilon^2 sum c_l^2/(2l+1)>=epsilon^2/(2Q+1); the upper bound is Cauchy-Schwarz and |P_l|<=1.

The bound |partial_theta P_l(cos theta)|<=l(l+1)/2 gives the common first-derivative budget

 L_Q <=(epsilon/2) [sum_(l=0)^Q l^2(l+1)^2]^(1/2).          (3)

The derivative bound follows, for example, by writing P_l' as the sum of (2j+1)P_j over j=l-1,l-3,..., a telescoping consequence of P_(j+1)'-P_(j-1)'=(2j+1)P_j. The sum is l(l+1)/2. Multiplication by sin theta can only reduce it.

If epsilon sqrt(Q+1)<=R/2, equation(1) yields the uniform positive witness

 d_H(closure D_(h_c),closure D_(-h_c))
 >= [2epsilon/sqrt(2Q+1)]/[1+pi L_Q/R].                    (4)

Thus EVERY parameter member is non-diagonal for fixed Q, with a paid witness. This family has no missing angular points or open walls. Its materials are smooth solid radial bodies, ball-like, with connected own exteriors. Axisymmetry merely forces nonaxial output coefficients to vanish by uniqueness.

## 3. EXACT increasing-order strong-cost obstruction for this normalization

Suppose these ENTIRE coefficient spheres, at Q->infinity with amplitudes epsilon_Q, are required to lie inside one fixed smooth compact graph family. Then for each s>=1 the common spherical derivative bound M_s=sup||(-Delta_S2)^s h||_infty is finite. The sphere contains c_Q=1 and all other coefficients zero. Since -Delta_S2 P_Q=Q(Q+1)P_Q and ||P_Q||_infty=1,

 epsilon_Q [Q(Q+1)]^s <= M_s.                              (5)

For any parameter c, combine (2),(5):

 ||h_c||_infty <= M_s sqrt(Q+1)/[Q(Q+1)]^s,
 d_H(closure D_(h_c),closure D_(-h_c))
       <=2 M_s sqrt(Q+1)/[Q(Q+1)]^s.                      (6)

Already s=1 makes ALL members of this isotropic coefficient sphere converge to the diagonal at order Q^(-3/2). Every fixed s strengthens the rate. Thus ANY Borsuk-Ulam-selected zero from these particular parameter spheres also loses fixed positive differentness if the ENTIRE spheres share the common derivative bound. This conclusion concerns actual wall distances; it is not an arbitrary sequence model or a far-field surrogate.

For axisymmetric full Pi_N there are 2(N+1) real possibly nonzero outputs. Taking Q>=2(N+1) makes the parameter sphere dimension Q sufficient for the usual odd-map argument. The bounds above then directly quantify the N cost of that explicit construction. The forward equations are never truncated; only their outputs are projected.

## 4. What this does and does not establish

For each fixed N, choosing epsilon_N>0 small enough gives a finite family with a positive witness (4). Borsuk-Ulam can then produce an actual finite-output equality once complete forward continuity and geometry are proved. This is a STANDARD finite-data construction, not a complete scattering counterpair.

Equation(6) is stronger than C003 for this particular isotropic coefficient-sphere design: it forces all its potential selected zeroes to approach the diagonal when the entire input spheres obey one common derivative bound. It does NOT apply to arbitrary separately protected zeroes, anisotropically weighted families, a nonlinear reparameterization whose whole sphere is not protected, or other source-correlated existence arguments. In those cases C003 remains only a bound on increasingly high-dimensional uniformly protected odd spheres.

If only the selected zeroes, rather than all parameter members, are assumed to lie in one K, equation(5) is unavailable. One must independently prove that selection/protection fact. No inference here shows that such a protected selection is impossible.

## 5. Reach and forward boundary not silently paid

C0 positivity alone does not give a useful uniform reach. For fixed Q and epsilon small in a fixed C2 norm, strict convexity can be checked from the radial-graph second fundamental form, giving positive reach. Alternatively, compactness of a FIXED finite smooth embedding family plus the normal tubular-neighborhood argument gives a positive minimum reach; a numerical value requires its own estimates. Neither route supplies a common value as Q grows unless the relevant derivative bounds are paid.

Complete forward continuity must use the OWN exterior solution with its full exact outer DtN. The pulled-back full operator/inverse argument in the fully read C088 R6 section3 provides the relevant local method and conditions; it supplies no actual inverse value here. There is no independent density, no opponent-solid field evaluation and no changed incidence. Fixed-Q compactness/continuity are standard; their common-Q uniformization is the research gap.

Reproducibility: verify the elementary nearest-point identity, Legendre norm and derivative formulas, and the pure P_Q parameter vector. No PDE discretization, floating solve, numerical continuation or interval sweep is involved.

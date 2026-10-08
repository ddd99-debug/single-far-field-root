# A004 — explicit protected N=1 actual finite-output matching

AUTHOR_RESEARCH application of standard topology and complete sound-soft scattering. It is not a new compactness theorem, a computed root, a controlled full-field near-root, a full-data counterpair, or a final nonauthor review. The stage remains CHECKPOINT. This note implements the latest visible reassignment within J037's antipodal graph class. The radial phase-anchor investigations A001--A003 remain preserved and are not silently promoted.

## 1. Exact statement and source

Fix the original k>0, d in S^2, and exactly p(x)=exp(ik d.x), coefficient one. There exists z in the real unit sphere S^4 subset R^5 such that the two materials defined below have identical COMPLETE spherical-harmonic projections through degree one of their actual FF4 farfields. Their material, complete boundary and complete own exterior are connected; each material is smoothly diffeomorphic to a ball. Every material has boundary reach at least 1/(4k). The ordered pair has Hausdorff separation at least 1/(2000k). These constants hold on the entire explicit compact parameter family before any output matching is imposed.

The proof supplies existential finite-data matching in this specified family. It does not specify the matching parameter, bound the omitted farfield tail, or establish a nonempty zero set for arbitrarily increasing output order in this same family.

## 2. Explicit actual geometry

Use y=kx only as notation; the coefficient-one incidence becomes exp(i d.y). Let epsilon=1/1000 and, for z=(z0,...,z4) with sum z_j^2=1, put

    h_z(omega)=epsilon sum_(j=0)^4 z_j P_j(d.omega),
    rho_z(omega)=1+h_z(omega),
    D_z={ (r/k)omega : 0<=r<rho_z(omega) }.

The origin is included in this open star domain. The pair is (D_z,D_-z), with real graph motion h_z/k and -h_z/k about radius 1/k. There is no freely selected density, incident coefficient, wall load or altered wavenumber. P0=1, P1=t, P2=(3t^2-1)/2, P3=(5t^3-3t)/2, P4=(35t^4-30t^2+3)/8.

On the unit sphere, direct differentiation gives

    ||h||infinity <=sqrt(5) epsilon <3epsilon,
    ||nabla h||infinity <=sqrt(146) epsilon <13epsilon,
    ||nabla^2 h||infinity <=sqrt(3503) epsilon <60epsilon.

For the second line, the bounds on |P_j'| are 0,1,3,6,10. For the third line use Hess(P_j(t))=P_j''(t)dt tensor dt-t P_j'(t)g; bounds are 0,1,6,21,55. The slightly looser uniform bounds

    99/100 <=rho<=101/100,
    |nabla rho|<=1/50,
    |Hess rho|<=3/50

will suffice. In particular the surfaces are embedded, smooth and single-sided. The radial parameterization is injective with differential of rank two, and their interiors and own exteriors are path connected. A radial ambient diffeomorphism in section 5 proves simple connectivity without invoking a general SC-to-CB inclusion theorem.

The graphs have no common open boundary patch: equality of rho_z and rho_-z on an angular open set would force the nonzero polynomial sum z_j P_j to vanish identically. Any intersection circles or isolated contacts remain part of both complete wall problems; none are removed from the forward solve.

## 3. A genuine Hausdorff witness; radial distance is not assumed to be Hausdorff distance

Legendre orthogonality gives

    (1/2) integral_(-1)^1 h_z(t)^2 dt
       =epsilon^2 sum_(j=0)^4 z_j^2/(2j+1) >=epsilon^2/9.

Hence some omega0 satisfies |h_z(omega0)|>=epsilon/3. Swap the pair if needed so that h_z(omega0)>=epsilon/3. Set X=rho_z(omega0)omega0 and define the global radial gauge for the other body by

    g_-(0)=0,
    g_-(Y)=|Y|/[1-h_z(Y/|Y|)] for Y!=0.

Its gradient away from zero has norm bounded by

    1/rho_min+||nabla h||infinity/rho_min^2
      <=100/99+200/9801 <11/10.

It extends to a globally 11/10-Lipschitz function: integrate the gradient along a segment, splitting at the origin if the segment passes through it. The closed second body is {g_-<=1}. At X,

    g_-(X)-1=2h_z(omega0)/(1-h_z(omega0))
       >=(2epsilon/3)/(101/100).

Therefore

    dist(X,closure(kD_-z)) >=2000epsilon/3333 >epsilon/2.

Consequently d_H(closure(D_z),closure(D_-z))>=epsilon/(2k)=1/(2000k), uniformly over ALL z. This is independent of the later zero supplied by topology.

## 4. Explicit reach

Write X(omega)=rho(omega)omega and let omega(s) be a shortest unit-speed great circle from omega to eta, of length theta in [0,pi]. Along it,

    |d^2 X/ds^2| <=rho_max+2||nabla rho||+||Hess rho||
                 <=111/100 <6/5.

If n_X is a unit normal at X(omega), n_X.X'(0)=0. Taylor's integral formula gives

    |n_X.(X(eta)-X(omega))| <=(3/5)theta^2.

Also

    |X(eta)-X(omega)|^2
      =(rho(eta)-rho(omega))^2+rho(eta)rho(omega)|eta-omega|^2
      >=(99/100)^2 (2theta/pi)^2.

Using pi^2<10, these imply

    2|n_X.(Y-X)| <4|Y-X|^2

for distinct boundary points X,Y. If a point W at distance t<1/4 had two different nearest boundary points X,Y, nearest-point stationarity gives W-X=+/-t n_X. Equality of the two distances would imply

    |X-Y|^2=2|(W-X).(Y-X)|<4t|X-Y|^2,

a contradiction. Compactness supplies a nearest point. Thus every point at distance less than 1/4 has a unique nearest boundary point. This proves reach>=1/4 in y coordinates, hence >=1/(4k) physically. The proof covers both sides of the boundary and does not appeal to a plotted shape or to a local curvature bound alone.

## 5. C-infinity compactness and a supported ambient representation

For every m>=1, the explicit all-order bound

    ||nabla^m h_z||infinity <=315epsilon m^m

is sufficient. Indeed all ordinary derivatives through degree four of every P0,...,P4 are bounded by 105 on [-1,1]; higher ones vanish. Every iterated covariant derivative of t=d.omega has multilinear norm at most one, since Hess t=-tg and nabla g=0. The covariant chain rule has at most the Bell number B_m<=m^m terms; sum |z_j|<=sqrt(5)<3. For m=0 use 3epsilon. These are explicit fixed constants for all orders, not merely a finite C^{m,alpha} bound.

For an ambient description, let eta(s)=c exp(-1/(1-s^2)) for |s|<1 and zero otherwise, where c is the reciprocal of its displayed integral. This is a fixed smooth mollifier. Since its integral before normalization is at least exp(-4/3), c<=exp(4/3)<4 and ||eta||infinity<2. Let eta_delta(s)=eta(s/delta)/delta with delta=1/16, and let chi be the convolution of eta_delta with the indicator of [5/8,11/8]. Then chi=1 on [11/16,21/16], is zero outside [9/16,23/16], 0<=chi<=1, and |chi'|<=32 (the two translated bump supports in chi' are disjoint).

Define Phi_z(0)=0 and

    Phi_z(r omega)=(r+chi(r)h_z(omega))omega.

It is smooth at zero because it equals the identity there, equals the identity outside radius 23/16, and maps the unit sphere and ball to the specified graph and material. Radial derivatives stay positive. More explicitly,

    ||D Phi_z-I|| <=32(3epsilon)+(16/9)(3epsilon+13epsilon)<1/4.

The map is globally bi-Lipschitz with lower constant 3/4 and upper constant 5/4. It is a smooth diffeomorphism because it is injective, radial radii cover [0,infinity), and its derivative is invertible everywhere. All higher derivatives are uniformly bounded by the fixed derivatives of the displayed chi and the explicit h bounds; inverse derivatives follow by repeated differentiation of Phi_z^{-1} composed with Phi_z, using ||D Phi_z^{-1}||<=4/3. Physical maps are k^{-1}Phi_z(kx), supported inside 23/(16k).

The map z -> (Phi_z,Phi_-z) is continuous from the compact sphere S^4 into C^infinity on the fixed support, because it is a finite linear expression in z before inversion. Its image K_1, as ordered material pairs, is compact. All limits remain in this same parameterized lawful family and retain the reach and separation bounds proved above. This K_1 is defined independently of matching constraints and is plainly nonempty.

## 6. Continuity of the true, full forward map

Here every material independently solves (Delta+k^2)U=0 on its ENTIRE own exterior, U=0 on the ENTIRE own boundary, U=p+s, with only s outgoing. No opponent's solid is used as a field domain.

A complete boundary-integral argument establishes existence and continuity. It is enough to write it after the y=kx rescaling. Let Gamma_z be the smooth graph and G(X,Y)=exp(i|X-Y|)/(4pi|X-Y|). For a density phi set the outgoing scattered potential s=(D-iS)phi, with D using the outward material normal derivative in Y. Its exterior trace is

    L_z phi=(1/2 I+K_z-iV_z)phi=-exp(i d.X).

On C(Gamma_z), the two weakly singular operators K_z,V_z are compact. For K_z, n_Y.(X-Y)=O(|X-Y|^2) on a smooth surface cancels one power of its kernel singularity; both kernels are bounded by C/|X-Y| in two-dimensional surface charts. Splitting a small diagonal neighborhood from its continuous complement proves compactness by a uniform modulus-of-continuity estimate.

The homogeneous equation has only the zero density. Its outgoing exterior potential has zero trace and is zero by the imaginary Green identity and the all-mode outgoing uniqueness argument. The jumps give interior trace -phi and interior normal derivative -i phi, hence interior impedance relation partial_n s^-=i s^-. The imaginary part of interior Green's identity forces its trace to vanish; then phi=0. Fredholm alternative therefore makes L_z invertible. Smooth data and standard weak-kernel regularity/iteration give the ordinary smooth physical boundary solution. Interior Dirichlet eigenvalues do not obstruct this combined formulation.

Pull all operators back to the fixed unit sphere using X_z(omega). Their weak kernels vary continuously in operator norm on C(S^2): near the diagonal the difference has bound C||X_z-X_w||_{C^2}/|omega-eta|, integrable uniformly in omega; away from the diagonal ordinary uniform continuity applies. The fixed identity part does not vary. Local inverse continuity follows from the actual Neumann inverse identity once ||L_z^{-1}(L_w-L_z)||<1. This is a continuity proof, not a claimed quantitative inverse radius for matching. The right side is continuous. Thus the actual densities vary continuously.

The FF4 farfield is the full smooth function

    F_z(theta)=integral_(Gamma_z) [-i theta.n_Y-i] exp(-i theta.Y) phi_z(Y) dS_Y

in dimensionless coordinates; physical FF4 is this function divided by k. This representation implies continuity in C(S^2), hence L2(S^2). It retains all angular modes. The farfield formula and boundary equation are not evaluated using a finite density discretization.

Exterior uniqueness used above follows by applying Green's identity to the zero-boundary outgoing difference up to a large sphere. Its imaginary flux is proportional to the complete farfield L2 norm squared; vanishing flux makes every outgoing spherical harmonic coefficient zero, then unique continuation makes the field zero on its connected own exterior. These are the ordinary complete physical solutions.

## 7. All retained modes and exact finite zeros

For each z, every rotation Q fixing d preserves D_z and the original incident plane. Uniqueness gives U_z(QX)=U_z(X), hence F_z(Qtheta)=F_z(theta). Thus every m!=0 coefficient is exactly zero in the spherical-harmonic frame with polar axis d. This statement is true for all degrees of the full physical response, not just the measured projection. Projection onto all degrees <=1 is rotation invariant, so this argument pays every retained mode in any coordinate frame.

Let c0(z),c1(z) be the two complex axisymmetric coefficients of F_z, using any fixed nonzero real normalization of P0 and P1. Define

    H(z)=(Re[c0(z)-c0(-z)], Im[c0(z)-c0(-z)],
          Re[c1(z)-c1(-z)], Im[c1(z)-c1(-z)]) in R^4.

This is a continuous odd map on S^4 derived from the true full own-exterior solves. The standard Borsuk--Ulam theorem supplies H(z_*)=0. Its exact form used here is: every continuous odd map S^m -> R^m has a zero, for every positive integer m. Source: Allen Hatcher, Algebraic Topology, Corollary 2B.7, with the odd-degree result Proposition 2B.6, printed pages 174--176; paper_id=Hatcher-Algebraic-Topology-2002, theorem_id=Corollary-2B.7, arXiv_id=not applicable. The author's chapter PDF was inspected at the corresponding statement/proof; see SOURCE_SCOPE.md for exact retrieval and local-download limitation.

For context, a zero-free odd map could be normalized to an odd map S^m -> S^{m-1}. Its equatorial restriction would have odd degree by the preceding odd-degree proposition, yet extend over a hemisphere and have degree zero. This is the standard topological argument, not a new mathematical claim of this stage.

At z_* all complex l<=1 coefficients agree, including the m!=0 coefficients accounted for by actual symmetry. The geometry bounds hold for z_* independently of the output argument. This proves the finite application stated in section 1. It provides no estimate of l>=2 coefficients.

## 8. Exact boundary of the result

The full original-p residual is still a complete L2 function; its low projection vanishes but its tail is unbounded by this proof. Optical identities continue to involve the entire actual output. The parameter z_* is existential, not an evaluated response or an original-p near-root certificate. K_1 is fixed, smooth, compact and uniformly nondiagonal, but Z_N(K_1) is proved nonempty only for N=1. Nothing here implies Z_2(K_1) is nonempty, much less arbitrary N. The finite application itself is standard Borsuk--Ulam with explicit physical/geometry bookkeeping and receives no new-theorem or terminal-resolution promotion.

First unresolved carrying arrow: establish feasible higher complete projections (or a concrete separating projection) inside ONE unchanged protected compact family, with the original fixed p.

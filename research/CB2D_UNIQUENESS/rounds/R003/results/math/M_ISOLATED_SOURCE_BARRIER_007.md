# M / R003 / isolated joint-source zeros cannot carry unbounded actual sheets

RH_MODE=RETHLAS_ONLY. New author proof on the same original N2 surface. No changed incidence or free density is used. Original CB2D and complete N2/X2 remain UNRESOLVED.

## Exact statement

Let S, nu:S->C, R, V,V#,H,H# be the actual objects of R002/M004, so
  exp R=P=(z-a0)(w-conj(a0)),
  4pi V=HR, 4pi V#=H#R
on connected S. V,V# have their full one-sided C1 source traces; H,H# are entire. Fix the original physical outer point s0.

Let b be a finite point of the exterior-product closure, and suppose b is an ISOLATED simultaneous zero of H and H# in a full complex neighborhood in C^2. Then some relative neighborhood of b has a uniform bound on |R| for every point of the SAME S over it. The same bound passes to every finite angular arrival there. No coordinate properness, finite degree, boundary regularity of S, or isolated-puncture hypothesis is used.

Consequently any base accumulation point, in a compact subset of the exterior-product closure, of actual points or finite arrivals with |R| tending to infinity is a NONISOLATED simultaneous zero of H,H#. On compact source corners, |R| is unbounded if and only if the absolute actual principal-band integer is unbounded.

Combine this with M_HARMONIC_DEFECT_006, sections 1--4, which do not use the corner graph: if the particular angular measure has only corner mass, the source torus Gamma x Gamma* contains a nonisolated simultaneous zero of the two ENTIRE ACTUAL source transforms. More precisely every base cluster of its unbounded sheet tail lies in that nonisolated joint-zero set. The exact positive tail lower bound of M006 remains in force.

Thus an additional exact conditional exclusion is:
  if all simultaneous H,H# zeros near the source torus are isolated,
  then the actual angular measure has positive mixed-face mass.
Its mixed arrivals then carry the legal original-source collars from M_MIXED_COLLAR_004. No claim establishes the extra isolated-zero condition for arbitrary actual q.

## Dependencies

Only connectedness of the actual S, its one canonical logarithm and both full source equations, continuity of V,V#, and elementary compactness/path arguments are needed for the isolation barrier. The quantitative corollary uses the bounded-resolvent theorem M006 for the ANGULAR measure, not A's different exhaustion measure.

All quantities are from the original coefficient-one p and fixed k,d. The two sources are q and conjugate(q), with their actual different phase kernels. The regular E terms and all logarithmic corrections remain in V,V#.

## 1. Local isolation barrier: complete proof

Choose a closed Euclidean ball K=cl B(b,r) in C^2 so small that:
(a) P is nonzero on K and has a holomorphic logarithm L0 on a neighborhood of K;
(b) the only simultaneous zero of H,H# in K is b;
(c) nu(s0) lies outside K;
(d) V,V# are bounded on K intersect the closure of the true exterior product.

Condition (a) holds because neither coordinate of b equals its strictly interior reference point. Condition (b) is exactly the isolated-zero hypothesis after shrinking. Condition (c) follows since nu(s0) is interior to the exterior product and differs from a source-boundary b; if b is interior and equals nu(s0), choose another fixed point of the nonconstant actual component outside a sufficiently small ball. The path argument only needs one such fixed anchor. Condition (d) follows from the full one-sided source continuity on finite charts. No value of V inside material is used.

Compactness of the FULL sphere partial K and (b) give
  m=min_partial K sqrt(|H|^2+|H#|^2)>0.
Let
  M=max_{K intersect closure(Omega)} sqrt(|V|^2+|V#|^2),
  B0=max_K |L0|,
which are finite. If s is an actual point of S with nu(s) in B(b,r), connect s to the fixed outside anchor by a continuous path in S. Connected Riemann surfaces are path connected. Its continuous base projection first exits B(b,r) at a point of partial K inside Omega.

Along the connected initial path segment inside K,
  R-L0 o nu belongs to 2pi i Z.
It is therefore one constant 2pi i n. At the first exit the two FULL source equations yield
  |R| sqrt(|H|^2+|H#|^2)
    =4pi sqrt(|V|^2+|V#|^2)
    <=4pi M.
Hence
  |R(exit)|<=4pi M/m,
  2pi|n|<=4pi M/m+B0.
Back at s,
  |R(s)|<=B0+2pi|n|<=4pi M/m+2B0.                   (1.1)

This bound is independent of s, of the chosen path, and of how many connected pieces of C meet the ball. The crucial point is that every actual piece belongs to the SAME connected S and must reach the anchor through the true exterior product. It cannot exit through a source wall, because such a point is not in S. The first sphere exit supplies the actual endpoint for the bound. The logarithm is fixed on the ball before choosing the path and no integer is optimized afterward.

For an angular arrival with base in a smaller concentric ball, its sufficiently late actual radial tail remains in the larger ball, so (1.1) passes to its finite R limit. This proves the local uniform bound.

## 2. Accumulation and compact-corner consequence

Suppose nu(s_j) tends to a finite b in the exterior-product closure and |R(s_j)| tends to infinity. The same full equations and bounded V,V# imply H(b)=H#(b)=0. If that joint zero were isolated, section 1 would bound R on a neighborhood containing all late s_j, a contradiction. The argument for finite arrivals is identical, using the bound transferred from their actual radial tails. Thus every such b is a nonisolated joint zero.

On the compact source torus, Re R=log|P| and Arg P are bounded. Since Im R=Arg P+2pi N, unbounded |R| is equivalent to unbounded |N|. M006 proves, under the corner-only condition,
  limsup_{s->infinity} s mu{|N|>s}>=2g_G(z0)/pi^2>0.
In particular the essential range of N is unbounded. Choose actual good arrivals of increasing |N| and take a subsequence of their compact base points. Its limit must be a nonisolated joint source zero by the previous paragraph.

If every joint zero near the source torus were isolated, no such subsequence could exist. Equivalently, cover its joint zeros by the bounded-sheet balls from section 1 and use compactness; away from them the norm of (H,H#) has a positive lower bound and the source equations directly bound R. Therefore corner-only mass is excluded under that explicitly additional source hypothesis. The alternative is positive mixed-face mass, because the actual angular measure is supported on the union of the two source faces.

No analytic-set decomposition theorem is needed for this statement. It says NONISOLATED simultaneous zero. It does not silently promote that point into a particular globally closed common curve or prove any physical wall analytic.

## 3. A direct differential source bound

There is a further local quantitative observation, independent of corner regularity. On any fixed compact exterior-product closure chart where P stays away from zero, the actual equations differentiated along a unit tangent v to a regular point of C give
  R dH(v)=4pi dV(v)-H d(log P)(v),
  R dH#(v)=4pi dV#(v)-H# d(log P)(v).                 (3.1)
Here dR=dP/P on S, exactly, regardless of sheet. The right sides are uniformly bounded by the full one-sided C1 source bounds. Let J_H be the two-by-two complex Jacobian with rows grad H and grad H#. Equation (3.1) gives
  |R| ||J_H v||<=C.
Choose a unit orthogonal complement v_perp in C^2. The entire Jacobian is bounded on the compact chart, so
  |R| |det J_H|
   =|R| |det(J_H v,J_H v_perp)|<=C'.                  (3.2)
Regular points are dense on the actual analytic component. Continuity on S and at each finite angular arrival passes this bound to the other relevant points. In particular unbounded sheets approaching a finite base force
  H=H#=det J_H=0
there. The isolation argument is stronger: an isolated multiple joint zero is also excluded.

This calculation retains the derivatives of the ACTUAL V,V# and uses no ambient assertion that R itself is a single-valued logarithm on all Omega. Only its differential along S is used.

## 4. Exact remaining failure

The next attempted step would exclude nonisolated common zeros of H,H# from the fact that they are entire Helmholtz source transforms. That implication is not proved for the actual fixed source.

Entire Helmholtz solutions alone do not supply it. As a purely local/algebraic diagnostic, let a,b>0 with a!=b and a^2+b^2=k^2, and define
  h(x,y)=sin(a x)sin(b y)+i sin(b x)sin(a y).
Its reflected phase is obtained by changing i to -i. Both are entire in the characteristic variables, both solve the same Helmholtz equation, and both vanish on x=0 and y=0. Thus their simultaneous zero set is nonisolated and their gradients vanish at the origin. They are not constant multiples. This is not an actual scattering source, not a compact-obstacle construction, and not an auxiliary physical illumination. It only shows why the ENTIRE-PDE part of the proposed inference is insufficient. The original-source and outgoing restrictions remain indispensable and have not been paid by this diagnostic.

A second attempted step would conclude that a nonisolated joint zero supplies a closed corner circuit. No such implication follows: the source torus may meet the analytic zero set tangentially or in arbitrary nonclosed contact pieces, and the actual sheet need not follow an arbitrarily selected zero branch. The source equations, canonical R and actual component must all continue together.

First open arrow:
  the full actual coefficient-one source relations exclude the surviving mixed-collar / nonisolated-joint-source-zero arrival alternative for the general N2 component.

Reproduction: choose the fixed full ball, verify P!=0 and the full-sphere joint-zero lower bound, follow an actual path to the anchor, preserve its integer until the first sphere exit, and use BOTH source equations there. For (3.2), differentiate on regular C, use dR=dP/P and the two-column determinant bound. No numerical claim, partial verifier call, or new physical counterexample is made. Author proof pending fresh independent review.


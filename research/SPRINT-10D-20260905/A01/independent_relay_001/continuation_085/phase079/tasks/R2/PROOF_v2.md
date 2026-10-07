# Complete author proof of C085 R2 STATEMENT_v2

## 0. Dependency boundary and actual exposure

The exact original input, phase079 COMMON_INPUT, the complete current USER_ATTACHMENT, C084 proof Part II, and C084 appended fixed-obstacle foundation F were read. This is history-aware author work, not pristine blind work. No frozen old verdict is a premise. The proof does not assume a smooth filled hull, a homogeneous artificial enclosure, a third zero wall, hidden-pocket equality, a nonresonant original obstacle, or any restriction on its components.

The carrying fixed-obstacle facts are these: the outgoing exterior Dirichlet problem on a bounded one-sided C-infinity obstacle with connected exterior is uniquely solvable for smooth wall data; its solution depends continuously on these data in local Sobolev norms and the smooth far-field norms; homogeneous solutions are analytic in their actual open domains; zero whole far field implies zero outgoing field in the connected domain; smooth wall data give smooth one-sided boundary values and derivatives. The full C084 foundation F constructs the fixed-domain operator as an invertible compact perturbation of a coercive truncated-domain form using the exact outgoing spherical DtN. Its argument extends from its plane-wave right-hand side to an arbitrary smooth Dirichlet lifting: subtract a smooth collar lifting, then solve with the resulting bounded variational functional. The same fixed inverse and elliptic estimates give continuity. No uniform moving-geometry claim is imported here.

The public primary source P. A. Martin, *Acoustic scattering and the exact Green function*, JASA 152 (2022), 2038-2041, paper_id=doi:10.1121/10.0014346, no arXiv id, was downloaded and its complete four pages read. Section II equations (4)-(9) discuss outgoing exterior Dirichlet Green functions and reciprocity, but use G=-exp(ikr)/(2pi r), which is -2 times the present Phi. This source is context, not a black-box proof or a source of constants. All Green identities and normalizations needed below are proved directly. Native theorem searches returned no matching theorem supporting the new implication; actual outputs are preserved in SEARCH_RAW.json.

## 1. Full Green function, reciprocity, regularity, and mixed reciprocity

For z in the connected true exterior G_D, solve the outgoing exterior problem with boundary data -Phi(.-z), and denote its solution by H_D(.,z). Then G_D=Phi+H_D has its complete Dirichlet trace zero and satisfies L G_D=-delta_z. Every component of D enters this solve. It is not the Green function of the retained C alone, nor a free-space replacement.

On compact sets of sources at positive distance from D, the boundary data -Phi(y-z) and every source derivative are uniformly smooth on the complete physical wall. Fixed-domain solution continuity and local elliptic estimates give joint smoothness of H_D(x,z) for x,z in G_D, including x=z. They also give locally convergent source Taylor series: on a compact source ball, the separated kernel boundary data have factorial derivative bounds in the smooth wall norms, and the fixed bounded solution operator preserves those bounds. Joint real analyticity also follows without a parameter-analyticity theorem: after the reciprocity proved in the next paragraph, H_D solves (Delta_x+Delta_z+2k^2)H_D=0 on G_D times G_D, including the diagonal, because it is smooth there and separately homogeneous in both variables. This is a constant-coefficient elliptic equation in six real variables; the usual harmonic lift with exp(sqrt(2) k t) proves analyticity. In particular R_D(z)=H_D(z,z) is real analytic. All compact-source far fields are smooth in theta and source z, uniformly in any fixed number of derivatives.

For distinct sources x,z in G_D, apply the bilinear second Green identity to G_D(.,x) and G_D(.,z) in the exterior cut by a large sphere and with small balls about both sources removed. The whole obstacle-wall integral is zero because both values are zero. The outer bilinear Wronskian tends zero: the leading outgoing factors cancel and the remaining integral is O(1/R). The small spheres leave respectively the two regular evaluations with opposite signs. Thus G_D(x,z)=G_D(z,x), without conjugation. This also shows that the source-variable Green trace is zero on the physical wall.

Write b_D(theta,z)=G_D^infinity(theta,z). To derive its normalization, take a distant source r theta. Uniformly on the original wall and compact observation sets,

    Phi(x-r theta) = exp(ikr)/(4pi r) exp(-ik theta dot x)+O(r^-2).

The same expansion holds in each fixed smooth wall norm. By continuity of the exterior solution operator,

    G_D(x,r theta) = exp(ikr)/(4pi r) U_D(x,-theta)+O(r^-2).

Reciprocity changes the left side to G_D(r theta,x); comparison with its outgoing expansion yields the exact mixed reciprocity identity

    b_D(theta,z)=U_D(z,-theta)/(4pi).                         (1)

It includes the free-space Green far field as well as the scattered Green far field. When z approaches a physical wall from a fixed smooth half-chart, (1) and uniform smooth Dirichlet regularity imply b_D(.,z)->0 in C(S2), hence L2(S2). Although the proof of (1) uses auxiliary incidence directions as identities for the Green kernel, all perturbed physical obstacles below are illuminated only by the original p_d.

## 2. Exact point-source flux with the required conjugation

Fix z in G_D. Apply the first Green identity to G=G_D(.,z) and its complex conjugate in (G_D intersect B_R) minus closure(B_epsilon(z)), choosing the small ball disjoint from D. Its volume integral is real. The entire obstacle-wall contribution is zero. Therefore the sum of the imaginary parts of the outer-sphere and small inner-sphere terms is zero.

The outer term tends k integral_S2 |b_D(theta,z)|^2 dtheta. Near z,

    G(x,z)=1/(4pi r)+c_D(z)+O(r),
    partial_r G=-1/(4pi r^2)+O(1),
    c_D(z)=ik/(4pi)+R_D(z).

The domain outward normal on the small sphere is minus the radial normal. Hence

    integral_(r=epsilon) conjugate(G) partial_n G
       = 1/(4pi epsilon)+conjugate(c_D(z))+O(epsilon).

Its imaginary part tends -k/(4pi)-Im R_D(z). Consequently

    Im R_D(z)+k/(4pi)=k ||b_D(.,z)||_L2^2.                 (2)

This identity concerns one actual point-source Green response; it is not a coercivity assertion about a signed two-wall source. Both the sign and the complex conjugation are fixed by the preceding calculation.

The right side is strictly positive for every z in G_D. Otherwise b_D(.,z)=0, Rellich gives G_D(.,z)=0 outside a large sphere, and analytic continuation gives zero in G_D minus {z}. Removing one point from a connected open subset of R3 does not disconnect it: replace any path segment through that point by a small spherical detour inside an interior ball. The resulting zero contradicts the local 1/(4pi|x-z|) singularity. This argument also applies to a source point on the wall of ANOTHER obstacle when that point is interior to G_D.

## 3. A strict exposed wall exists without filled-hull regularity

Distinct one-sided smooth open obstacles have a strict open material difference in at least one direction. Indeed if a point of D2\D1 lies on boundary(D1), a ball inside D2 intersects the exterior half of a D1 wall chart. Thus, after swapping labels if needed, D2 intersect G1 is nonempty.

E is a nonempty proper relatively open subset of connected G1: it contains the far region and omits D2 intersect G1. Its relative boundary in G1 is nonempty. Choose x* in that relative boundary. An open component of R3 minus (closure(D1) union closure(D2)) has boundary contained in this closed union: a ball missing the union is connected, so if it meets the component it belongs to it. Since x* is in G1 and in closure(E), it follows that x* lies on boundary(D2), not in its interior. Thus x* is a strict point of boundary(D2) intersect G1.

Choose a small original smooth half-chart at x* entirely inside G1. Its fluid half is connected, avoids both obstacles, and meets E because x* is in closure(E). Therefore the entire fluid half belongs to E. This is the required exposed patch. It is derived from the original connected exterior; no regularity, finite-face decomposition, or accessibility assumption on the filled union has been used.

As z tends to x* from this fluid half, (1) gives b_2(.,z)->0 in L2. Since x* is an interior point of G1, b_1(.,z)->b_1(.,x*) in L2. Section 2 shows that b_1(.,x*) is nonzero. Subtracting (2) for j=1,2 proves

    Im(R1(z)-R2(z)) -> k ||b_1(.,x*)||_L2^2 > 0.          (3)

The function R2-R1 is therefore nonzero somewhere in E. Since it is real analytic and E is connected, it cannot vanish on any nonempty open subset of E. The actual common U is analytic on E and has U=p_d+O(1/r) at infinity; it likewise cannot vanish on an open subset. In every nonempty open O in E, first choose a point where R2-R1 is nonzero, then a smaller open neighborhood where it stays nonzero, and a point z in that neighborhood with U(z) nonzero. This proves the center-selection claim without any generic-geometry assumption.

## 4. Exact scaled-ball equation and its controlled inverse

Fix one Dj and let z range over a compact Z contained in E. For sufficiently small a, closure(B_a(z)) is disjoint from Dj and lies in E. Seek the correction to the original total U_j in the form

    v_(j,a)(x) = -integral_(partial B_a(z)) G_j(x,y) q_(j,a)(y) dS_y.

This correction vanishes on EVERY original wall component because G_j does. Put xi,eta in S2 and sigma_(j,a)(eta)=a q_(j,a)(z+a eta). The exact whole new-wall equation is

    V_(j,a) sigma_(j,a) = U_j(z+a xi),
    (V_(j,a)sigma)(xi)=integral_S2 a G_j(z+a xi,z+a eta) sigma(eta) dS_eta.  (4)

Define the static sphere layer V0 by kernel 1/(4pi|xi-eta|), and P sigma=integral_S2 sigma dS, interpreted as a constant function. Let c_j(z)=ik/(4pi)+R_j(z). Then

    V_(j,a)=V0+a c_j(z) P + E_(j,a),
    ||E_(j,a)||_(L2(S2)->H1(S2)) <= M_Z a^2.              (5)

Here is an elementary operator bound establishing the stated spaces and remainder. For r=|xi-eta| in [0,2],

    a Phi(a(xi-eta))=1/(4pi r)+ik a/(4pi)+F_a(r),
    |F_a(r)|+|F_a'(r)| <= C_k a^2.

The Taylor remainder formula for exp(ikar) gives these bounds, including the removable value at r=0. Tangential derivatives of r have magnitude at most one off the diagonal. Thus the remainder kernel and its first weak tangential derivatives are bounded by C a^2. The same holds for

    a H_j(z+a xi,z+a eta)-a H_j(z,z),

using smoothness on a fixed compact neighborhood: its value and first xi derivative are O_Z(a^2). Cauchy-Schwarz/Schur estimates on the compact sphere bound each resulting integral operator and its first tangential derivative L2->L2 by O_Z(a^2), proving (5). The diagonal is a measure-zero set and the bounded weak derivatives justify differentiation by approximation. No pseudodifferential assertion is needed.

The spherical harmonics diagonalize V0, with eigenvalues 1/(2l+1). For completeness, the potential of a degree-l surface harmonic is harmonic inside and outside the unit sphere, continuous across it, and equals constants times r^l Y_lm and r^(-l-1)Y_lm respectively. The normal derivative jump for the fundamental kernel 1/(4pi|x-y|), obtained by integrating its distributional Laplacian -delta across the sphere, is minus the density. Continuity and this jump give (2l+1) times the trace coefficient equal to the density coefficient. Thus V0:L2->H1 is an isomorphism, since the H1 harmonic weight sqrt(1+l(l+1)) is comparable to 2l+1. In particular V0 1=1 and V0 xi_i=xi_i/3.

Consequently V0^-1(V_(j,a)-V0) has L2 operator norm O_Z(a). Choose a small enough that it is at most 1/2. A convergent Neumann series gives an actual inverse V_(j,a):L2->H1 and a uniform bound for its inverse. Taylor expansion of the right side of (4) in H1 gives

    U_j(z+a xi)=U0+a grad U_j(z) dot xi+O_Z(a^2),
    sigma_(j,a)=U0+a[3 grad U_j(z) dot xi-4pi c_j(z)U0]+O_Z(a^2) in L2, (6)

where U0=U_j(z). The error follows by substituting the displayed trial expansion into (4), using (5), and applying the bounded inverse. Equation (6) is not a free loading: it is the controlled expansion of the exact solution to the complete new-wall equation.

## 5. Physical identification, all walls, and legal geometry

Removing a closed ball compactly contained in a connected three-dimensional open set preserves path connectedness. Given a path, replace excursions through the ball by arcs on a slightly larger concentric sphere contained in the open set; endpoint adjustments use its annular collar. Thus G_j minus closure(B_a(z)) is connected. The enlarged obstacle Dj union B_a(z) is bounded with disjoint complete one-sided C-infinity components, hence admissible.

An L2 density on the sphere has a layer potential in H1 locally on both sides with a continuous H1/2 trace. This can be checked directly for the static part from the spherical-harmonic coefficients 1/(2l+1): summing its interior and bounded exterior H1 energies is controlled by the density L2 norm. The Helmholtz-minus-static kernel and the background regular part have the smoother bounded first derivatives estimated in Section 4. Thus (4) gives the asserted zero weak trace. The field U_j+v_(j,a) solves Helmholtz in this complete exterior, has zero trace on the whole original boundary and the whole added sphere by (4), and differs from the same coefficient-one p_d by an outgoing field. Direct uniqueness identifies it with the actual physical total field.

The density in (4) is also the actual sphere normal derivative, not a resonant gauge. In the INTERIOR of B_a(z), the formula U_j-S_j q is a homogeneous Helmholtz solution with zero whole Dirichlet trace. Choose a so small that k^2 is below the first Dirichlet eigenvalue of B_a, for example ka<pi. The elementary radial/Poincare bound on a ball gives zero interior field. Alternatively the even stronger small a bound k^2<pi^2/(4a^2) follows from the one-dimensional Dirichlet Poincare inequality after extension by zero to a containing cube, and is sufficient. Hence the expression U_j-S_j q is exactly zero through the ball. Its distributional equation there is L(U_j-S_j q)=q dS. The actual physical zero extension has L W=q_physical dS with the normal pointing from the ball into fluid. Equality of these distributions yields q=q_physical. This avoids assuming any single-layer invertibility at resonances of the original Dj; only the deliberately small new sphere is nonresonant.

All altered sources on the old Dj are carried automatically by G_j. In particular every retained background C is present, interacts with the new ball, and contributes to H_j and R_j. No field is evaluated inside an original solid.

## 6. Exact backscatter expansion through order two

The outgoing far field of the actual correction is

    f_(j,a,z)(theta)-f_j(theta)
       = -a integral_S2 b_j(theta,z+a eta) sigma_(j,a)(eta) dS_eta.       (7)

By (1), at the specific observation theta=-d,

    b_j(-d,z+a eta)=U_j(z+a eta,d)/(4pi).

Thus (7) becomes the exact BILINEAR expression

    f_(j,a,z)(-d)-f_j(-d)
       = -a/(4pi) integral_S2 U_j(z+a eta) sigma_(j,a)(eta) dS_eta.     (8)

There is no complex conjugate. Insert the actual expansion (6) and the ordinary Taylor expansion of U_j. The order-a terms linear in eta integrate to zero; integral_S2 1=4pi. Therefore

    integral_S2 U_j(z+a eta) sigma_(j,a)(eta) dS
       =4pi U0^2-16pi^2 a c_j(z)U0^2+O_Z(a^2).

The O_Z(a^2) bound is a literal uniform scalar inequality obtained by Cauchy-Schwarz from the L2 remainders and bounded leading factors. Multiplying by -a/(4pi) gives

    f_(j,a,z)(-d)=f_j(-d)-a U0^2+4pi a^2 c_j(z)U0^2+O_Z(a^3).        (9)

For the hypothetical equal-data pair, Rellich and continuation imply U1=U2=U throughout E. Thus the order-a terms and the universal ik a^2 term cancel on subtracting the two actual expansions, leaving

    f_(2,a,z)(-d)-f_(1,a,z)(-d)
       =4pi a^2 U(z)^2[R2(z)-R1(z)]+O_Z(a^3).                       (10)

This is a nonlinear self-interaction effect: the O(a) point response alone cannot distinguish this observation direction, but the O(a^2) regular return through the FULL old obstacle does. The coefficient is forced nontrivial somewhere in any prescribed O by the actual flux and exposed-wall argument, rather than assumed so.

For reference, (7) also gives the usual first-order full far-field expansion

    f_(2,a,z)(theta)-f_(1,a,z)(theta)
       =-4pi a U(z)[b_2(theta,z)-b_1(theta,z)]+O_Z(a^2)

uniformly in theta. The second-order theorem does not require this first-order difference to be nonzero at any preselected angle.

## 7. Main scoped theorem and exact finite-radius separation

The complete selected statement is STATEMENT_v2.md. Parts 1 and 2 have been proved above. For Part 3 choose z in the given O with U(z)[R2(z)-R1(z)] nonzero. Write A=4pi U(z)^2[R2(z)-R1(z)], so |A|>0, and choose a compact neighborhood Z contained in O. The preceding estimates give numbers M,a1>0 such that the remainder in (10) is bounded by M a^3 for 0<a<a1. Choose a0 smaller than a1, the geometric clearance, the small-layer inverse radius, the new-ball nonresonance radius, and |A|/(2M) when M>0. Then

    |f_(2,a,z)(-d)-f_(1,a,z)(-d)| >= (|A|/2) a^2

for every 0<a<a0. Distinctness is preserved because the common ball is disjoint from both old obstacles and cannot erase their old material difference. This proves an exact conclusion for every sufficiently small finite radius, not merely an asymptotic nonzero derivative or a residual test.

## 8. What is and is not concluded

The construction adds one genuine common material component, with its actual complete zero wall and self-consistent density. It changes neither k,d nor the coefficient-one plane wave. It retains every old common/background component and includes their outgoing feedback in G_j. It does not use hidden common fluid as if it were in E.

The new pair after adding the ball has DIFFERENT data. Consequently this does not produce a first ambiguous pair and does not rule out the original hypothetical pair before the ball was added. The first unsupported original implication would be: because equality fails after a common background addition, equality was already impossible before that addition. That implication is not used and has no proof here. The original full-class target remains unresolved.

Reproduce analytically by checking (1), the small inner-sphere sign in (2), the relative-boundary argument in Section 3, the L2->H1 estimate (5), the exact physical solve (4), and the bilinear cancellation (8)-(10). The companion script is only a calibration of constants against the exact physical free-space sphere and is not proof of an ambiguous pair.


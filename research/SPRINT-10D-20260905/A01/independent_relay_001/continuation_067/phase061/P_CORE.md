# Complete proof of the scoped construction test

This is the entire proof of S(A)-(C). No old verifier verdict is a premise. The general original inverse problem remains unresolved. The proof uses no finite numerical approximation, arbitrary imposed active physical source, altered incident coefficient, continuation through a solid, or inferred physical deformation path.

## 0. Conventions and elementary PDE facts used below

Write G_D=R^3 minus closure(D). The exterior solution U_D=p+s_D is the actual smooth sound-soft response, with s_D outgoing. We use the common convention s_D(r omega)=exp(ikr)f_D(omega)/r+O(r^-2); equality is independent of a common nonzero far-field normalization. All classical smooth-obstacle forward existence is only the usual existence implicit in this physical problem; the uniqueness and continuation facts needed for the argument are justified here.

A homogeneous Helmholtz solution is real analytic locally. Indeed choose a ball compactly contained in its domain. Green representation expresses its interior values by its value and normal derivative on the surrounding sphere, with kernel exp(ik|x-y|)/(4pi|x-y|) and its normal derivative. These kernels are real analytic in x away from that sphere, uniformly on compact interior subsets, so the representation is real analytic. Vanishing on a nonempty open set therefore propagates through a connected domain.

An outgoing solution outside a ball with zero far field is zero there. Project on a complete spherical harmonic basis: each radial coefficient is a multiple of h_l^(1)(kr), by the radial ODE and outgoing condition. Its nonzero leading outgoing asymptotic makes its multiple proportional to the corresponding far-field coefficient. If the full far field is zero all multiples vanish. Analytic continuation then gives zero throughout any connected common source-free region. This is the exact all-mode form of Rellich uniqueness, not a finite truncation.

An outgoing field w on a connected exterior with zero whole Dirichlet trace is zero: Green's identity on a large truncated exterior gives zero imaginary flux through the large sphere, because the wall term is zero and the volume integral is real. The outgoing expansion makes its limit k times the squared full far-field norm. Thus the far field and then w vanish. This also proves that an entire outgoing Helmholtz solution is zero, using a large ball with no inner boundary. The argument includes all physical boundary components.

Removing finitely many points from an open connected subset of R^3 leaves it connected. An open connected subset is polygonally path connected; any path meeting those finitely many points can be detoured within small contained balls.

## 1. Two exact spherical facts, retained as classical dependencies

These facts, including punctured-space continuation of the actual ball field, are classical antecedents; they are not claimed as new sphere results. No inaccessible historical proof is assumed.

### 1.1 Every interior ball eigenfield has an entire extension

Suppose v solves Helmholtz in B_a(c), is H^1 with zero whole boundary trace. Translate coordinates for this calculation only. Expanding in spherical harmonics gives radial coefficients a_lm(t) satisfying
(t^2 a_lm')'+(k^2 t^2-l(l+1))a_lm=0,
regular at zero and zero at t=a.
Integration against the conjugate yields
integral_0^a t^2 |a_lm'|^2 dt + l(l+1) integral_0^a |a_lm|^2 dt
 = k^2 integral_0^a t^2 |a_lm|^2 dt.
A nonzero coefficient requires l(l+1)<k^2 a^2: if the opposite weak inequality holds, both nonnegative terms force zero (at equality the derivative term forces constancy and the zero trace forces zero). Thus only finitely many l occur, and regularity at zero gives a_lm=C_lm j_l(kt).

Each regular multipole extends to all real space. If H_lm is the homogeneous solid harmonic with H_lm(t omega)=t^l Y_lm(omega), then
j_l(k|x|)Y_lm(x/|x|)
 = k^l H_lm(x) sum_{n=0}^infinity
 [(-1)^n k^{2n}(x dot x)^n/(2^n n! (2l+2n+1)!!)].
This power series converges everywhere. The finite sum is the required entire solution. All ball eigenvalue multiplicities are allowed. The same argument applies to a ball with any center.

### 1.2 Actual ball scattering continues to punctured real space, but not through its center

Let U_a be the actual response of B_a(0). Separation into Legendre modes about the FIXED d gives, for |x|>a,
U_a(x)=p(x)-sum_{l=0}^infinity (2l+1)i^l
 [j_l(ka)/h_l^(1)(ka)] h_l^(1)(k|x|) P_l(xhat dot d).       (1)
The plane expansion follows by projecting exp(ikrt) against P_l(t) and Rodrigues' formula. Each scattered radial coefficient is outgoing and is fixed by the complete zero trace at r=a. For real positive z, j_l,y_l have nonzero Wronskian, so h_l^(1)(z) is nonzero.

For clarity the all-mode convergence for r<a is supplied, rather than assumed. The regular series gives
|j_l(z)| <= z^l exp(z^2/2)/(2l+1)!!.
The exact finite formula is
h_l^(1)(z)=(-i)^(l+1) exp(iz)/z
 sum_{m=0}^l [(l+m)!/(m!(l-m)!)] (i/(2z))^m.               (2)
It yields the upper bound
|h_l^(1)(z)| <= exp(z)(2l-1)!! z^(-l-1).                 (3)
To see this, divide term m=l-j in the absolute-value sum by the last term. Its ratio is
(z^j/j!) product_{q=0}^{j-1} [2(l-q)/(2l-q)] <= z^j/j!.
Sum over j.

The matching lower bound follows from the positive identity
|h_l^(1)(z)|^2=z^-2 sum_{m=0}^l
 [(l+m)!/(l-m)!] [(2m)!/(2^(2m)(m!)^2)] z^(-2m).          (4)
Here is a direct derivation of that finite identity. Put y=z h_l^(1)(z), Lambda=l(l+1), and w=|y|^2. Then y''+(1-Lambda/z^2)y=0, and differentiation gives
w'''+4(1-Lambda/z^2)w'+4Lambda w/z^3=0.
Formula(2) makes w a finite even polynomial in 1/z, with constant term1; odd terms vanish by conjugation of its powers of i. Write w=sum a_m z^(-2m). Comparing powers gives
a_(m+1)=[(2m+1)(Lambda-m(m+1))/(2(m+1))] a_m, a_0=1.
Its product is the coefficient in(4) and terminates at m=l+1. In particular its last term gives
|h_l^(1)(z)| >= (2l-1)!! z^(-l-1).                      (5)
The convention (-1)!!=1 includes l=0.

On any real compact annulus epsilon<=r<=M, using |P_l|<=1, the l-th scattered summand of(1) is bounded by
C_(k,a,M) (2l+1) (ka)^(2l+1)/
 [(2l+1)!! (k epsilon)^(l+1)].                          (6)
The ratio tends tozero. Thus the series converges locally uniformly on R^3 minus{0}. Each summand solves Helmholtz there. Passing to distributions in a uniformly convergent series gives a homogeneous distributional solution; local elliptic regularity and the preceding analytic representation give a smooth real analytic solution E_a. It agrees with U_a outside the ball by its exact angular coefficients. This avoids any unproved termwise high-derivative estimate.

E_a cannot extend smoothly through zero. Such an extension would make E_a-p an entire outgoing solution, hence zero by Section0. But E_a=0 on r=a and p is nowhere zero. This is a contradiction. No finite-order point source is assumed, and no singular multipole is discarded.

## 2. Admissibility, replacement walls, and overlap of the proposed pair

Use the eta,chi,h,D,r in S(A). The function chi is C-infinity, is zero for s<=0, one for s>=1, strictly increasing in(0,1), and chi(1/2)=1/2. Its denominator is positive everywhere. Thus h(t)=0 for t<=1/2, h(t)=1/2 for t>=3/4, and h(t)=1/4 exactly at t=5/8.

Put rho=|x|/L, t=(x dot nu)/|x|, and F=(rho-1)(rho-2)+h(t). D lies in L<|x|<2L, so the coordinate singularity at zero is separated from its closure. At F=0, either partial_rho F !=0 or rho=3/2. The latter case implies t=5/8, where h'(t)>0 and the spherical gradient of t is nonzero. Therefore grad F !=0 on the compact zero set. D has a compact one-sided smooth boundary.

A fluid point within the annulus can move radially away from rho=3/2 on its own side, increasing F, and reach either the inner ball or the far exterior. If its rho equals3/2, either radial direction increases F. Along the +nu axis h=1/2 and F is strictly positive for all rho, so the inner ball connects through an open aperture to infinity. These paths stay in G_D, including the cases r=L or2L where F>0. Hence G_D is connected. The same holds for rD.

For every t, at least one of h(t),h(-t) is zero, as their nonzero caps are disjoint. Thus
D union rD = {L<|x|<2L},
closure(D) union closure(rD) = {L<=|x|<=2L}.
This proves the overlap assertion of(A). The two obstacles are distinct: in the +nu cap D has its aperture while rD contains the full shell, and in the -nu cap the roles reverse. All rounded throat walls and both inner/outer spherical wall pieces belong to the actual boundaries; none are deleted.

Since nu perpendicular d, p composed with r=p. Physical uniqueness also gives U_(rD)(x)=U_D(rx) on its actual domain. That identifies its exact incidence, complete new zero walls, radiation, and reflected far field; equality of that far field with f_D is still an extra condition, not assumed by reflection.

## 3. Full physical exclusion of the selected pair

Suppose its complete far fields were equal. The scattered-field difference is outgoing and homogeneous on the common unbounded component {|x|>2L}. Section0 gives U_D=U_(rD) there. Every point of S_(2L) is on at least one of the two physical walls. Their exterior traces, together with equality from outside, show that their common field has zero trace on the WHOLE S_(2L).

Consequently that common field outside S_(2L) is exactly U_(2L), the actual ball field, by exterior uniqueness for the same fixed unit plane. Its punctured-space extension E_(2L) from1.2 and U_D solve the same PDE on G_D minus{0}, which is connected. They agree on its outer open subset, hence agree everywhere there. But B_L is contained in G_D. U_D is therefore smooth at0 and supplies a removable extension of E_(2L). This contradicts1.2 and proves(A).

This argument continues fields only through G_D, where the actual field is defined. It does not continue through D, replace the overlap by a connected set, or infer obstacle equality merely from field equality on an overlap. The proof is about complete actual data, not a scalar flux or seam sample.

## 4. Exact nonspherical symmetric chamber test

Choose coordinates (x_1,x_2,z) with z-axis nu. This is only an orthonormal coordinate choice; the original d and coefficient remain unchanged. Let alpha be the first positive zero of j_1, equivalently the unique solution of sin(alpha)-alpha cos(alpha)=0 in(pi,3pi/2). Existence and uniqueness there follow from the derivative alpha sin(alpha)<0 of sin(alpha)-alpha cos(alpha); its endpoint signs are positive and negative. There are no earlier positive roots since its derivative is positive on(0,pi). The root is simple, and j_1'(alpha)=j_0(alpha)=sin(alpha)/alpha<0.

Set a=alpha/k, choose R>3a, q_+=(0,0,R), q_-=(0,0,-R), and define
G(s)=cos(ks)/(4pi s),
F(s)=G'(s)/s=-(ks sin(ks)+cos(ks))/(4pi s^3),
b(r)=j_1(kr)/r, b(0)=k/3.
For a small nonzero real epsilon put
f_epsilon(x)=b(|x|)+epsilon[F(|x-q_+|)+F(|x-q_-|)],
v_1(x)=x_1 f_epsilon(x), v_2(x)=x_2 f_epsilon(x).          (7)

The regular parts x_j b(|x|) are l=1 entire Helmholtz waves. For j=1,2 the singular parts x_j F(|x-q|)=partial_(x_j)G(|x-q|), because both poles have those coordinates zero. G solves Helmholtz away from its pole, so both v_j solve Helmholtz away from the two poles. They are real, smooth near the closed ball of radius2a, and even under z-reflection. f_epsilon is also rotationally invariant about z.

At epsilon=0 the zero sphere r=a of b is simple:
b'(a)=k^2 sin(alpha)/alpha^2<0.
Choose delta>0 small enough that b' stays strictly negative in[a-delta,a+delta]. The two pole terms have uniformly bounded derivatives there. For sufficiently small |epsilon|, the radial derivative stays negative and the opposite signs at a-delta,a+delta persist uniformly in direction. Hence there is a unique positive radial root r_epsilon(omega) in this annulus. Analytic implicit-function theory supplies local real analytic graphs; uniqueness patches them over the whole compact sphere. Their derivatives of any fixed finite order converge uniformly to those of r=a as epsilon->0. Rotation and reflection symmetry follow from uniqueness.

Let Omega_epsilon be the interior of that graph. For sufficiently small epsilon it is C2 close to a round sphere and is strictly convex. One direct justification is to use the homogeneous defining function q(x)=|x|^2/r_epsilon(xhat)^2. Away from0 its Hessian is uniformly close to (2/a^2)I by homogeneity and C2 closeness on the unit sphere, hence positive definite. Its gradient extends continuously by0 at the origin. Integrating along line segments, splitting at0 if necessary, proves strict convexity of q and its sublevel set q<1. The domain is bounded, connected, has one-sided real analytic boundary and connected exterior. The whole boundary has f_epsilon=0, hence both v_j have zero trace there and lie in H^1_0(Omega_epsilon). They are independent: f_epsilon is nonzero on a small ball at0 for small epsilon, so (c_1x_1+c_2x_2)f_epsilon identically zero forces c_1=c_2=0. Thus the real Dirichlet k^2 eigenspace has dimension at least2. In particular V=v_1+i v_2 has independent real and imaginary parts and even parity.

Near q_+, for a nonzero complex coefficient vector(c_1,c_2),
c_1 partial_(x_1)G(|x-q_+|)+c_2 partial_(x_2)G(|x-q_+|)
 =-[c_1(x-q_+)_1+c_2(x-q_+)_2]/(4pi|x-q_+|^3)+O(1).
Choose a real direction with a nonzero numerator coefficient. Along it the expression is unbounded. The other pole contribution and regular parts are analytic near q_+, and epsilon !=0. Thus no nonzero combination has a removable singularity there.

If an entire Helmholtz field agreed with such a combination in the chamber, continuation on connected R3 minus{q_+,q_-} would identify them everywhere away from the poles, a contradiction. This proves the non-entire assertion. Omega_epsilon cannot be ANY round ball, whatever its center: by1.1 every ball Dirichlet eigenfield has an entire extension, whereas v_1 does not. This proves all of(B).

No explicit numerical threshold for epsilon is asserted or needed. All asserted geometries occur for some sufficiently small nonzero epsilon by the displayed uniform strict inequalities and implicit-function construction. This is an exact existence argument, not a residual-to-zero inference.

## 5. The prescribed-plane test for these explicit fields

Each v_j in(7), and every fixed linear combination, is O(1/|x|) uniformly at infinity. Indeed j_1(kr)=O(1/r), so x_j j_1(kr)/r=O(1/r); also G'(s)=O(1/s), so its Cartesian derivatives are O(1/r) for a fixed displaced pole. These are standing spherical waves, not the original unit incoming plane plus an outgoing correction.

Suppose a nonzero combination E of the displayed fields equals an actual U_D on a nonempty open subset of Omega_epsilon intersect G_D. Remove from G_D the at most two pole points contained in it; the remaining open set is connected. Analytic continuation makes U_D=E throughout that set, hence in the far exterior. But U_D=exp(ikx dot d)+O(1/r), so its modulus tends uniformly to1, whereas E=O(1/r). This is impossible. If a pole lies in the fluid its nonremovable singularity is another contradiction, but the infinity argument does not require either pole to lie in the fluid. This proves(C).

## 6. Exact scope and provenance

Parts(A)-(C) are the entire selected scoped candidate. The proof of(A) arose from an attempted exact two-copy transplantation, including an actual bounded-overlap geometry and full replacement walls. Section1 is reconstructed classical spherical-wave background, not a claimed new ball formula. Section4 is a hostile test of the attempted extension to nonspherical pockets; Section5 actually tests the proposed eigenfields against the ORIGINAL incidence.

The field-specific coordinate-flow work in U_TRANSPORT.md/U_FIELD_SPECIFIC.md, optical affine-mixture tests, finite algebra script, and other support notes are NOT part of this submitted statement and receive no inherited verdict. None is required for this proof. No previous accepted statement, source hash, external paper conclusion, numerical script or unexposed transcript is a proof premise here.

The original first open physical arrow remains the existence or exclusion of a complete second admissible zero boundary for an actual original-plane field in general comparison geometry. A nonspherical cavity eigenspace, non-entire extension, local parity or a unitary mixing matrix does not supply its full aperture Cauchy matching. No original full-class uniqueness or counterpair is claimed.

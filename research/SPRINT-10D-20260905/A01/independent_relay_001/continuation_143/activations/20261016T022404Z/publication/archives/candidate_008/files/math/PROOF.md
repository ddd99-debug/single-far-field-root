Current readable007 view: ACTUAL native correct for A/B only, exact ACCEPTANCE_PACKET_007.json. Frozen historical candidate wording below is unchanged. SOURCE_LOCATOR_CORRECTION_007.md records the noncarrying locator correction. Journals034/035 and later transport are NOT accepted by this verdict.

# Complete proof candidate: bounded entire rigidity and paid full-Green periods

AUTHOR_RESEARCH / CHECKPOINT. No previous review is a premise. All variables
below are the normalized variables for the SAME epsilon=1 quartic. The
proof is analytic; no floating computation, geometry search or Lean claim
is used. We prove the regularity input needed here rather than assume a
nonresonance condition or import an unread boundary theorem.

## 1. The full complex quartic is smooth and connected

Write Q={z in C^3:P(z)=0}. Since
P_j=2z_j(1+2z_j^2), simultaneous vanishing of its three derivatives forces
each z_j to be 0 or to have square -1/2. At such a point P=-1-m/4, with
m in {0,1,2,3}, never zero. Thus Q is a smooth complex hypersurface.

Here is a direct connectedness proof, avoiding any implicit irreducibility
assumption. Put B(z_2,z_3)=z_2^4+z_2^2+z_3^4+z_3^2-1 and
V=C^2 minus {B=0 or B=1/4}. Any two points of V can be joined on their
complex affine line with finitely many parameter values removed: the
polynomial B(B-1/4) on that line is not identically zero, since its endpoint
values are nonzero. Hence V is path connected. Over V the equation
z_1^4+z_1^2+B=0 is an unramified four-sheet cover, with roots

 z_1=+/-sqrt(u_+), +/-sqrt(u_-),
 u_+/-=(-1+/-sqrt(1-4B))/2.                         (1.1)

Its monodromy is transitive. To see actual base loops, restrict to z_3=0
and use z_2(B)=sqrt((-1+sqrt(5+4B))/2), which is single-valued near a
thin simply connected neighborhood of [0,1/4]. At a base B_* in (0,1/4),
a small loop around B=0 exchanges the two square roots of u_+ and leaves
the two roots of u_- fixed. A loop around B=1/4 interchanges the u_+ and
u_- groups. Both loops lift to CLOSED loops in the (z_2,z_3) base using
the displayed z_2(B). The first transposition and its conjugate under the
second loop, together with the second loop, act transitively on all four
roots. A cover over a path-connected base with transitive monodromy is
connected: lift a base path to a fixed fiber and then these loops to reach
each sheet. Thus Q over V is connected.

Every point of Q over B=0 or 1/4 is a limit of this connected open subset.
Indeed the critical values of B are -1,-5/4,-3/2, so B is a submersion on
these two exceptional fibers, and all polynomial roots are limits of roots
over neighboring nonexceptional B. Therefore Q is connected.

At every real point of Gamma, some P_j is nonzero. The implicit function
chart on Q with the other two complex coordinates as parameters maps the
real parameters to Gamma. A holomorphic function zero on an open real
two-parameter patch is zero on the complex chart: apply the one-variable
identity theorem successively to the two variables on a small polydisk.
Analytic uniqueness on the connected complex manifold Q now shows that
w=0 on ALL of Q if it vanishes on the stated real patch. Since dP is
nowhere zero on Q, local coordinates (P,z_j,z_l) show that

                         w=P f                              (1.2)

with f holomorphic locally across Q. Off Q put f=w/P; these local definitions
agree. Thus f is entire on C^3. This is full three-variable division, not
division merely along a scalar escape curve.

## 2. Exact exponential type and its preservation under division

Use the Fourier convention hat g(xi)=integral exp(-i x.xi)g(x) dx, with
inverse factor (2 pi)^-3. Bounded real w is tempered. Its real Helmholtz
equation gives (kappa^2-|xi|^2)hat w=0, so hat w is supported on S_kappa.
There are no normal derivatives of a sphere delta in this distribution:
in local coordinates (rho,t) with rho=|xi|^2-kappa^2, every test function
whose restriction to rho=0 is zero is rho times a smooth test function.
The multiplier equation annihilates it. A partition of unity and a radial
cutoff therefore identify hat w with a distribution a on S^2, acting only
on restriction xi=kappa theta. Compactness gives a finite order N, so its
inverse transform has the entire extension

 w(z)=(2 pi)^-3 <a(theta),exp(i kappa theta.z)>,
 |w(z)|<=C(1+|z|)^N exp(kappa |Im z|).              (2.1)

The extension agrees with the original w on real R^3 as distributions and
then pointwise. Successive one-variable uniqueness makes them identical
on C^3. No L2 or measure assumption on a is made; a plane wave is allowed.

The quotient f in (1.2) has the SAME bound (2.1), with a changed constant.
For fixed z_2,z_3 let r_1,...,r_4 be the four roots of P as a monic
polynomial in z_1, counted with multiplicity. For each z choose R in [1,2]
whose distance from every |r_j-z_1| is at least eta=1/16. Four forbidden
intervals have total length at most 8 eta=1/2, so such R exists. On the
circle |zeta-z_1|=R all four factors have modulus at least eta, hence
|P(zeta,z_2,z_3)|>=eta^4. Cauchy's formula for the ENTIRE f gives

 |f(z)|<=eta^-4 sup_{|zeta-z_1|=R}|w(zeta,z_2,z_3)|
       <=C'(1+|z|)^N exp(kappa |Im z|).            (2.2)

The bounded radius changes the exponential constant only by exp(2 kappa).
For real r=|x|>=2, sum x_j^4>=r^4/3, so P(x)>=r^4/4. Real boundedness
of w and (1.2) imply f(x)=O(r^-4). On compact sets f is smooth. Consequently

             x^alpha f in L2(R^3) for |alpha|<=2.             (2.3)

The borderline next integer moment is NOT asserted at this point.

## 3. Fourier support, H2 clamping and the full operator

For clarity the support consequence of (2.2) is proved here. Let psi be a
smooth compactly supported frequency test function in a halfspace
theta.xi>=kappa+epsilon, |theta|=1, epsilon>0. Its inverse-sign testing
kernel g(z)=integral exp(-i z.xi)psi(xi) dxi obeys, for every integer M,

 |g(x-it theta)|<=C_M (1+t)^M (1+|x|)^-M
                         exp(-(kappa+epsilon)t), t>=0.       (3.1)

This follows by integration by parts in xi; derivatives of exp(-t theta.xi)
cost only powers of t. Shift the entire integrand f(z)g(z) from real R^3
to R^3-it theta. Integrate first over finite boxes in coordinates with one
axis theta. Their vertical faces tend to zero by (2.2),(3.1), taking
M>N+4; for any fixed t the same estimates hold on the intermediate faces.
Thus the pairing is unchanged by the shift. Its shifted absolute value
is bounded by a polynomial in t times exp(-epsilon t), and hence is zero.
Any compact set outside the closed ball Bbar_kappa is covered by finitely
many such halfspaces, and a partition of unity proves

 T=hat f has support in Bbar_kappa.                           (3.2)

By Plancherel and (2.3), T belongs to H2(R^3). All Fourier normalization
constants cancel in the following equations. Multiplication by P gives

 L T=hat w,     L=sum_j partial_j^4-Delta-1,
 (|xi|^2-kappa^2)L T=0,       L T=0 in B_kappa.               (3.3)

The minus Delta and minus 1 are retained. If T_s(xi)=T(xi/s), 0<s<1,
then T_s has support strictly inside B_kappa and converges to T in H2 as
s increases to 1. Mollifying T_s with radius less than kappa(1-s) yields
compactly supported smooth approximations. It follows that the restriction
T|B_kappa belongs to H2_0(B_kappa), the closure of C_c^infinity in H2.
In particular its value and first normal trace vanish. This is a clamped
weak problem; it is not assumed to be invertible at the chosen kappa.

## 4. The exact boundary regularity needed: H4, without a spectral gap

We give the local proof used below. Its conclusion is: on a smooth bounded
domain, a weak H2_0 solution of L u=0, for this L, is H4 up to the boundary.
More generally the same proof works for smooth strongly elliptic scalar
fourth-order operators with the clamped complementing condition. Only the
specific positive principal form here is required. No assertion that the
global clamped operator L has zero kernel is involved.

### 4.1 Constant halfspace model

Rotate a boundary point so the inward normal coordinate is r>0 and the
two tangential coordinates are t. Under this real orthogonal change the
principal symbol is a(eta,tau)=sum_j ((R(eta,tau))_j)^4. It satisfies

 (|eta|^2+tau^2)^2/3 <= a(eta,tau)
                       <= (|eta|^2+tau^2)^2                 (4.1)

for real arguments. Consider A_0=a(D_t,D_r)+1, where D=-i partial, with
v|r=0=partial_r v|r=0=0. We prove that its inverse maps L2 to H4 and
H^-1 to H3 with these two traces, and is the weak coercive inverse on H2_0.
Here H^-1 on the halfspace is the dual of H1_0.

First solve in the full space by the Fourier multiplier (a+1)^-1. It maps
H^{s-4} to H^s for s=3,4 by (4.1). An L2 forcing on the halfspace has its
zero extension in L2. An H^-1 forcing has an H^-1 full-space extension:
identify H1_0 with its zero extension subspace of H1(R^3) and extend the
continuous functional by Hahn--Banach. Take a full-space particular
solution v_p and cancel its two boundary traces by a decaying homogeneous
solution h on r>0, after tangential Fourier transform.

For each real eta, the polynomial a(eta,tau)+1 has no real root, real
coefficients and degree four with leading coefficient sum nu_j^4>=1/3.
It therefore has precisely two upper and two lower half-plane roots,
counting multiplicities. The two-dimensional decaying solution space is
spanned by exp(i tau r), with r exp(i tau r) when a root repeats. The map

             h -> (h(0), lambda^-1 h'(0)),
             lambda=(1+|eta|^2)^{1/2},                       (4.2)

is invertible on that space. Indeed a decaying solution with both traces
zero has an H2 zero extension; multiplying A_0 h=0 by bar h and integrating
in r gives the positive Fourier energy of that extension, so h=0. The
two-dimensional injective map is bijective.

These inverses and decay bounds are uniform after scaling r by lambda.
To verify this instead of assuming simple roots, put eta'=eta/lambda and
tau'=tau/lambda. The normalized polynomial is

 a(eta',tau')+(1-|eta'|^2)^2,       |eta'|<=1.                 (4.3)

For all real tau' it is strictly positive, uniformly away from zero on
bounded tau': at |eta'|=1 the first term is positive, and at eta'=0 the
last term is 1. Its leading coefficient is bounded below. On this compact
parameter set all roots are bounded and stay a positive distance from
the real axis. The stable two-dimensional spectral subspace of its
companion matrix varies continuously (use a fixed contour separating the
upper and lower spectra). The injective trace map (4.2) therefore has a
uniformly bounded inverse. The matrix exponential on this subspace has
uniform bounds C_j exp(-c lambda r) for any fixed number j of scaled
derivatives. This follows, also at repeated roots, from the resolvent
contour formula on a contour uniformly separated from the spectrum.

For h(0)=g_0, h'(0)=g_1, integration of these exponential bounds gives,
for s=3,4, the tangential-frequency Sobolev estimate

 ||h||_{H^s_eta(r>0)} <= C[lambda^{s-1/2}|g_0|
                          +lambda^{s-3/2}|g_1|].             (4.4)

The ordinary trace estimates for v_p are obtained by Cauchy--Schwarz in
its normal Fourier variable: integration of
(lambda^2+tau^2)^-s, or tau^2 times that function, gives respectively the
weights lambda^{1-2s}, lambda^{3-2s}. Thus (4.4), integrated in eta,
controls h in H^s by ||v_p||H^s. The corrected v=v_p-h is the claimed H^s
solution with zero value and first derivative traces.

For completeness its weak uniqueness is coercivity, not a regularity
assumption. A clamped H2 function has an H2 zero extension, and the form
of A_0 on it is bounded below by c||v||H2^2 by the full-space Fourier
inequality (4.1) and the +1 term. Density of compact interior tests then
gives uniqueness of a weak H2_0 solution. Existence also follows from this
coercive form; the constructed H^s solution is that same weak solution.

### 4.2 Flatten, shrink, localize, and recover all derivatives

Use a smooth boundary chart, flatten it, and rescale its radius to a unit
halfball. Multiply by the positive Jacobian so that the transformed weak
operator B remains in Hermitian divergence form. Multiplication by the
fourth power of the original chart radius normalizes its principal part.
At the chart center its frozen principal operator is the rotated one in
4.1. As the chart radius tends to zero, all principal coefficient
differences and their first two derivatives in the RESCALED variables
are arbitrarily small. Terms from chart curvature have correspondingly
small coefficients; the original order-two and order-zero terms acquire
the factors radius^2 and radius^4. These statements follow directly by
the chain rule for a fixed smooth flattening map with derivative an
orthogonal map at the center.

Extend the coefficients from a slightly smaller halfball by blending
their Hermitian forms with the frozen constant form, using a fixed smooth
cutoff. The coefficient differences remain small in C2. Add the identity
operator and call the result A_tilde. On the halfball in question it
equals B+1. Its difference from A_0 is arbitrarily small both as

 X_3 -> H^-1, and X_4 -> L2,
 X_s={v in H^s(r>0):v|0=partial_r v|0=0}.                    (4.5)

For the first mapping, a principal divergence term
partial^alpha(a partial^beta v), |alpha|=|beta|=2, has H^-1 norm bounded
by C||a||C1||v||H3; for the second, expansion costs at most two coefficient
derivatives and has L2 norm bounded by C||a||C2||v||H4. Lower-order terms
have the same or better bounds. A Neumann series using 4.1 therefore gives
inverses H^-1->X_3 and L2->X_4 for A_tilde. Its Hermitian weak form is a
small perturbation of the coercive form of A_0, hence is still coercive on
H2_0. Thus these inverses agree with its weak H2_0 inverse whenever the
forcing is the same. This comparison prevents an unproved regularity
assumption about the original solution.

Let chi be a cutoff supported in this chart and equal to one on a smaller
chart. Its product with the flattened u is clamped, extended by zero
laterally, and satisfies as an interior distribution

 A_tilde(chi u)=chi u+[B,chi]u,               since B u=0.     (4.6)

The commutator has order at most three, with smooth bounded coefficients.
Starting with u in H2, its right side belongs to H^-1. Weak uniqueness
and the H^-1 inverse in (4.5) give chi u in H3. Choose a second cutoff
supported where the first is one. Now its commutator is L2, so the L2
inverse gives H4 on the still smaller chart. No derivative in the normal
direction has been omitted: (4.5) is an isotropic H^s estimate. The
clamped property used here follows either from the two traces or directly
from the H2_0 approximation under the smooth chart and cutoff. Interior
charts use the same multiplier and localization proof without Poisson
correction. A finite cover of the compact boundary and interior yields

                         T|B_kappa in H4(B_kappa).           (4.7)

The elementary Sobolev facts used in this proof have their usual weak
derivative meaning. In a halfspace, zero extension of a function with
zero traces through order m-1 is H^m, by integration by parts in each
normal derivative; approximation follows by inward translation followed
by mollification. Smooth coordinate changes give the corresponding
local statement on the sphere. The trace estimates themselves were
given above by the normal Fourier Cauchy--Schwarz calculation. This also
justifies their use at intermediate noninteger boundary Sobolev orders.

This completes the regularity proof actually needed. We do not invoke
global invertibility of L, do not discard its possible clamped eigenfunctions,
and do not need C-infinity regularity up to the boundary.

## 5. The full boundary distribution and the extra normal trace

All integrals in this section are in the Fourier variable xi. Let nu be
the OUTWARD unit normal of B_kappa. The H4 restriction in (4.7) has traces
through order three. Its value and first normal trace vanish, so all first
derivative traces vanish. Tangential differentiation of those zero traces
then shows that its Hessian trace is

          T_{ij}|boundary = T_{nu nu} nu_i nu_j.             (5.1)

This holds in the corresponding Sobolev trace spaces, not just formally.
The already existing global T is the zero extension of this restriction.
For a smooth test phi, integrating the FOURTH derivatives twice and then
twice again gives the complete boundary functional

 <LT,phi>=integral_boundary [sum_i nu_i T_{ii} phi_i
                               -sum_i nu_i T_{iii} phi] dS. (5.2)

The interior term is zero by (3.3). For the order-two term the boundary
terms are -T partial_nu phi+partial_nu T phi and vanish. The order-zero
term contributes none. Thus no lower-order contribution has been dropped.

Let a_4(nu)=sum_i nu_i^4>=1/3 and b=nu^{[3]}-a_4(nu)nu, a tangent vector
on the sphere. Substituting (5.1) and integrating only its tangential part
on the closed boundary rewrites (5.2) as

 <LT,phi>=integral_boundary [A partial_nu phi+B_0 phi] dS,
 A=a_4(nu)T_{nu nu},
 B_0=-div_boundary(T_{nu nu} b)-sum_i nu_i T_{iii}.            (5.3)

In particular derivatives of the variable normal and all tangential
coefficient derivatives are included in div_boundary. No sign convention
for a formal delta-prime is needed: (5.3) fixes the functional itself.

Put rho=|xi|^2-kappa^2. Since rho=0 and partial_nu rho=2 kappa on the
boundary, the exact multiplier equation in (3.3) and (5.3) give

 0=<rho LT,phi>=<LT,rho phi>
                  =2 kappa integral_boundary A phi dS.     (5.4)

Hence A=0 and T_{nu nu}=0. This step is valid for the original distribution
hat w even if it is a highly singular angular distribution. It does not
replace a plane delta by an L2 amplitude. All second derivative traces
now vanish by (5.1). Zero extension therefore has three weak derivatives
in L2: integrate by parts in the third derivative, whose possible boundary
term is precisely a trace of a second derivative, now zero. Thus

                         T in H3(R^3).                      (5.5)

This is the extra regularity unavailable merely from f=O(r^-4).

## 6. Strict dilation identity with all terms and signs

For H2 functions supported in the ball define the Hermitian form

 q(V,W)=sum_i integral V_{ii} overline{W_{ii}}
            +integral grad V.overline{grad W}-integral V overline W.

Set A4=sum_i||T_{ii}||2^2, A2=||grad T||2^2 and M=||T||2^2. Compact
interior H2 approximations and LT=0 in the ball give q(T,T)=0, or

                         A4+A2-M=0.                         (6.1)

For 0<s<1, T_s(xi)=T(xi/s) has support strictly inside the ball. Mollifying
there and testing the interior equation gives q(T,T_s)=0. Compact support
and (5.5) imply differentiability of s->T_s in H2 at s=1, with derivative
-xi.grad T. This follows first for smooth functions by the chain rule,
then for compact H3 functions by H3 approximation and continuity of
dilation near s=1; multiplication by xi on the fixed compact support is
bounded in the required norms. It follows that Re q(T,xi.grad T)=0.
Equivalently the derivative at 1 of q(T_s,T_s) is zero. Direct change of
variables in three dimensions gives

 q(T_s,T_s)=s^-1 A4+s A2-s^3 M,
                         -A4+A2-3M=0.                       (6.2)

Combining (6.1),(6.2) gives 4A4+2A2=0. Therefore grad T=0 and, since T
has compact support and is in L2, T=0. Fourier inversion and w=P f give
f=w=0. This proves statement A at every kappa>0. It is not positivity
of the indefinite original Helmholtz energy; the second dilation identity
and the additional normal trace are indispensable.

## 7. Full-Green J-period amplitude, both source terms and actual norms

For real theta on S^2 and complex y,v, elementary spherical integration
first for a real displacement and then entire continuation gives

 J_kappa(y-v)=i kappa/(8 pi^2)
                     integral_{S^2} exp(i kappa theta.(y-v)) dtheta.
                                                               (7.1)

Indeed integral exp(i kappa theta.z) dtheta=4 pi sin(kappa sqrt(z^2)) /
(kappa sqrt(z^2)); the power series removes the null divisor. This is
Phi_+-Phi_-, not the singular even-sheet sum.

Because C is fixed, compact and piecewise C^1 of finite area, and each
piece carries the paid holomorphic U and its derivatives on a neighborhood
of its compact image, differentiation and the finite sum of integrals
commute on each compact target set. At a geometric self-intersection the
specified lifted germs need not agree; only prescribed gluing edges require
compatibility. Every expression below is the signed sum over these pieces,
with the trace belonging to that piece. Keeping BOTH terms
of the Green form and the source derivative direction gives

 Pi_C(y)=integral_{S^2} A_C(theta) exp(i kappa theta.y) dtheta,
 A_C(theta)=i kappa/(8 pi^2) integral_C exp(-i kappa theta.v)
                  iota_{-i kappa theta U(v)-grad_v U(v)} Omega_v. (7.2)

The minus sign before i kappa theta is from grad_v, not grad_y. Chart
orientations are those of the original full form; matched boundary pieces
are counted with their signed multiplicities. This calculation neither
deforms a source cycle nor replaces its actual density by a free one.

For an explicit finite bound, parameterize the pieces by v=v(s,t) and put
N_C=sum_pieces integral (|U|+|grad_v U|)|v_s cross v_t| ds dt,
R_C=sup_C |v| and I_C=sup_C |Im v|. These are norms of the actual traces
on the paid compact cycle, and are finite. With the Euclidean norm on
complex vectors and the complex bilinear cross product, (7.2) gives

 ||A_C||infinity <= kappa(1+kappa)/(8 pi^2) exp(kappa I_C) N_C,
 ||grad_{S^2} A_C||infinity
 <= kappa/(8 pi^2) exp(kappa I_C)
                  [kappa R_C(1+kappa)+kappa] N_C.             (7.3)

Higher derivatives have the same finite polynomial bounds, so A_C is
smooth. In particular Pi_C is entire Helmholtz, bounded on real R^3 by
4 pi||A_C||infinity, and obeys
|Pi_C(y)|<=4 pi||A_C||infinity exp(kappa|Im y|).
No unknown analytic norm is renamed as a proven global transport bound:
N_C is explicitly a hypothesis-paid actual finite-cycle norm, and existence
of such a cycle in the later branch problem remains open.

For completeness the real far bound is uniform. For x=r omega write

 b_omega(t)=integral_0^{2 pi}
 A_C(t omega+sqrt(1-t^2)e_phi) dphi,  -1<=t<=1,

where e_phi parametrizes the perpendicular unit circle. This function is
absolutely continuous, with endpoint values 2 pi A_C(+/-omega) and
|b'_omega(t)|<=2 pi||grad_{S^2}A_C||infinity/sqrt(1-t^2).
One integration by parts in
Pi_C(r omega)=integral_-1^1 exp(i kappa r t)b_omega(t)dt gives

 |Pi_C(r omega)|<= [4 pi||A_C||infinity
                    +2 pi^2||grad_{S^2}A_C||infinity]/(kappa r). (7.4)

If Pi_C has zero trace on the quartic patch, statement A applies and
Pi_C=0. Finite sums have the same properties. If two actually continued
zero-wall germs differ there by such a sum, that sum has zero trace and
is zero, proving exactly statement B. A scalar period c(S_+-S_-)gamma
is one instance; it is not the definition of the whole class here.

## 8. Hostile tests, novelty correction and first unproved arrow

1. A sphere can be the zero set of a nonzero bounded entire spherical
   Helmholtz wave at special frequencies. This does not contradict the
   proof: division by a quadratic sphere polynomial yields only r^-2
   for a bounded wave (r^-3 for the radial O(1/r) wave), so the required
   fourth-order H2 quotient argument is absent. The actual quartic degree
   and its positive quadratic term are both used in (6.1),(6.2).
2. Replacing P by a reducible quartic with a sphere factor does not give
   this theorem. Vanishing on the real sphere need not imply vanishing
   on the other complex component; step1 would fail. Connectedness and
   smoothness of the actual complex quartic were explicitly proved.
3. A clamped fourth-order eigenfunction at eigenvalue 1 is not ruled out
   by (6.1) alone. Step5 uses the extra Helmholtz multiplier equation to
   kill its second normal trace. Resonance is retained through step4.
4. For a bounded plane-containing wave, f=O(r^-4) gives H2, not H3.
   The normal-trace argument cannot be skipped; no L2 assertion about
   the plane's angular delta is made.
5. An anti-invariant/vanishing-cycle kernel cos(kappa sqrt q)/sqrt q is
   singular at q=0 and need not yield a bounded entire wave after source
   integration. No assertion here makes every such singularity actual,
   or proves it removable. The theorem is not a cycle classification.
6. Packet001 section7 already proves that the actual E=2p-H_gamma has no
   open quartic zero patch for every kappa/delta. The application of A to
   E is OLD as a physical consequence, only an alternative derivation.
   Coordinator041 is retained as the correction to039's novelty phrase.
7. Coordinator042 records the polynomial/PDE and Paley--Wiener predecessor
   method of Rigat--Wielonsky. We claim no new general framework or global
   novelty. The candidate C143 increment is the complete all-kappa bounded
   class on THIS quartic and the stated full-Green J-period restriction.

Nothing in the proof equates an interior real-source formula with the
exterior physical germ. It assumes neither zero trace after an unpaid
crossing nor independently specifiable moved value data. Existence makes
analytic continuation unique; its later branch and cycle still need proof.
For an actual post005 difference, the first unproved arrow is precisely
membership in the bounded-entire/paid compact J-period class (or a different
paid own-cycle far estimate). No new arbitrary-D necessary condition is
asserted without that membership. Hidden-start accessibility is also not
supplied. T_Q1 and general CB remain UNRESOLVED.

All statements above concern the full three-variable field. They require
no new geometry family, parameter scan, full-product extension, universal
elliptic flow or assumption excluding interior eigenvalues. The original
coefficient-one plane p is unchanged whenever the result is applied to
the scattering problem; no artificial illumination is substituted.

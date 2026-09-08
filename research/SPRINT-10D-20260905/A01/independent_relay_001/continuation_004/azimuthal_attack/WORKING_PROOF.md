# Finite azimuthal content and the complete physical zero boundary

AUTHOR CANDIDATE, not yet independently verified. Original Goal unresolved.
This is a new whole-boundary argument, not an auxiliary source or operator test.

## 1. Complete scoped statement

Fix k>0 and d in S2. Let D be a nonempty bounded one-sided C-infinity open
obstacle in R3, with connected exterior G=R3\closure(D). Let
U(x)=exp(ik d dot x)+u^s(x) be its physical sound-soft total field, with
u^s outgoing and U=0 on the entire boundary. Let A(theta) be the complex
far field in the convention u^s(r theta)=exp(ikr)A(theta)/r+O(r^-2).

Choose any axis a+R d and define the far field centered at a by
A_a(theta)=exp(ik theta dot a)A(theta). Suppose its azimuthal Fourier series
around that axis has only finitely many integer frequencies. Then D is
invariant under every rotation about this axis. Consequently U and A_a are
axisymmetric, and all nonzero azimuthal modes actually vanish.

Conversely, an obstacle invariant under these rotations has axisymmetric
physical U and A_a by exterior Dirichlet uniqueness. The axis direction
parallel to d is essential to the stated incident-field invariance.

No connectedness of D or of its boundary is imposed. This theorem is a
necessary physical restriction for the stated finite-mode data; it is not
original full uniqueness, nor does it claim that an arbitrary original
far field has finitely many azimuthal modes.

## 2. Analytic and radiation foundations used

Real-frequency Helmholtz solutions are real analytic in their open domain.
For instance exp(kt)U(x) is harmonic in four variables, giving local
analyticity and the identity theorem. An outgoing solution outside a ball
with zero far field vanishes there (Rellich uniqueness); together with
connectedness and analytic continuation this gives exterior uniqueness
where used. The physical Dirichlet solution is continuous up to the smooth
obstacle boundary. The outgoing far field is real analytic on the sphere
and the far expansion is uniform on compact angular sets, with its
derivatives; a compact-source Green representation on an enclosing sphere
establishes these assertions. Only boundary continuity, not analyticity of
the obstacle boundary, is used below.

Let R_t denote rotation by t about direction d, and let
X=(d cross (x-a)) dot grad be its infinitesimal generator. X commutes with
the Laplacian. The incident plane p is invariant under rotations about
a+R d, independently of the offset a, so Xp=0.

## 3. The finite local differential decomposition is global in G

Choose a ball centered at a containing closure(D). Outside it every rotation
orbit lies in the physical exterior. The Fourier projection

 u_m^s(x)=(1/(2pi)) integral_0^(2pi) u^s(a+R_t(x-a)) exp(-imt) dt

is an outgoing Helmholtz solution there, with the corresponding m-th
Fourier projection of A_a as its centered far field. If this projection of
the far field is zero, Rellich gives u_m^s=0. Thus finite azimuthal far-field
content implies an exact finite Fourier expansion of U outside the ball;
smooth Fourier uniqueness justifies equality pointwise. Include mode zero.

Let I be the finite set of nonzero field modes together with zero. For

 P(z)=product_(m in I)(z-im)

we have P(X)U=0 outside the ball. Since P(X) commutes with Helmholtz,
analytic continuation on connected G gives P(X)U=0 throughout G. Define
the Lagrange polynomials

 Q_m(z)=product_(n in I,n!=m)(z-in)/(im-in),
 U_m=Q_m(X)U.

These are globally defined local differential expressions on G. They obey
sum_m U_m=U, the Helmholtz equation, and (X-im)U_m=0 throughout G: all
identities hold outside the ball and continue. Outside the ball they equal
the actual Fourier components. For m!=0 they are outgoing; U_0=p plus an
outgoing field. No rotation invariance of G is assumed in constructing them.

Discard identically zero modes other than zero. If there are any nonzero
azimuthal modes, set -N=min I and M=max I, with N,M>=0 and N+M>0.
Missing intermediate coefficients below are set to zero. Both extreme
coefficients are nontrivial, with the possible zero-index extreme supplied
by U_0, which cannot vanish identically because its incident term has
unit modulus at infinity.

On G with the axis removed, choose transverse orthonormal coordinates and
the globally single-valued integer gauge exp(im phi). Put

 b_m(x)=exp(-im phi(x))U_m(x).

The gauges are real analytic off the axis, so every b_m is real analytic,
and X b_m=0. These are globally defined functions; there is no need for a
single-valued real angle or a global meridional quotient of G.

The set G minus the axis is connected. To prove this, connect points by a
finite overlapping-ball chain in G. Each ball minus a line is path connected
by two straight segments through a generic intermediate point. Consecutive
ball intersections contain points off the line. Concatenating these paths
proves connectedness without a topological restriction on D.

## 4. A transverse boundary forces a resultant identity

If D is not rotation invariant about this axis, X must be transverse to
the boundary somewhere. Indeed, if X were tangent everywhere, its flow on
the compact smooth boundary would coincide, by uniqueness of ordinary
differential equations, with ambient rotations. The boundary would be
invariant. An interior point cannot cross that invariant boundary during
the continuous rotation flow, so D itself would be invariant.

Choose such a transverse point, which is off the axis. By the local
one-sided smooth boundary and transversality, there is a nonempty open
exterior flow tube O in G off the axis. For each x in O a short connected
rotation arc within G ends at a point of the obstacle boundary. Along that
arc all b_m are constant, while

 U(a+R_t(x-a))=sum_m b_m(x)exp(im(phi(x)+t)).

Boundary continuity and the complete zero trace imply that the Laurent
polynomial L_x(z)=sum_(m=-N)^M b_m(x)z^m has a zero on |z|=1.

Set

 H_x(z)=z^N L_x(z),
 H_x^#(z)=z^(N+M) conjugate(H_x(1/conjugate(z))).

The second expression is a polynomial whose coefficients are the reversed
conjugates of those of H_x. A unit-circle zero is a common zero of the two
polynomials. Their Sylvester resultant R(x) therefore vanishes on O.
The resultant is a polynomial in b_m and their conjugates, hence is a
globally real-analytic complex function on G minus the axis. This connected
domain and analytic continuation yield

                     R(x)=0 throughout G minus the axis.        (4.1)

There is no hidden claim that individual polynomial roots continue globally.
Only the determinant of their coefficients is continued. At points where
one of the extreme coefficients vanishes, the same determinant is still
analytic; later we evaluate it where both polynomial degrees are exact.

## 5. An elementary reciprocal-root asymptotic lemma

Consider a sequence epsilon_n>0 tending to zero and Laurent polynomials

 L_n(z)=b_(0,n)+sum_(m!=0) b_(m,n)z^m,

with fixed extreme indices -N,M, N+M>0. Suppose, after dividing by the
nonzero b_(0,n),

 b_(m,n)/b_(0,n)=epsilon_n tau_n (a_m+o(1)),  m!=0,

where |tau_n|=1, tau_n tends to tau, and both extreme a_-N (if N>0) and
a_M (if M>0) are nonzero. The o(1) may depend on m; there are only finitely
many indices. For n sufficiently large, both polynomial extreme
coefficients are nonzero.

If for every n, H_n(z)=z^N L_n(z) has a nonzero root z_n such that
1/conjugate(z_n) is also its root, then necessarily N=M=L>=1 and

                       tau^2 a_-L = conjugate(a_L).             (5.1)

Here and below passage to a subsequence is allowed in proving a necessary
condition. First, no roots can stay in a fixed compact annulus of C minus
zero: after dividing by b0, L_n converges uniformly there to 1. For any
choice of a root, a subsequence therefore tends to zero or infinity. If it
tends to zero, multiplication by z^N gives

 z_n^N = -epsilon_n tau_n(a_-N+o(1))                            (5.2)

when N>0. This identity follows directly by grouping the equation as
z_n^N plus epsilon times a bounded polynomial with nonzero constant
a_-N; every other term of that polynomial tends to zero. If N=0, a root
cannot tend to zero at all. Similarly, a root tending to infinity obeys

 z_n^M = -(epsilon_n tau_n a_M)^(-1)(1+o(1))                   (5.3)

when M>0, by dividing L_n by z_n^M; if M=0 no root tends to infinity.

Replace z_n by its reciprocal-conjugate partner if needed, so it tends to
zero. Its partner tends to infinity. The moduli in (5.2) and (5.3) then
force epsilon_n^(1/N) comparable to epsilon_n^(1/M), hence N=M=L>=1.
Taking the reciprocal conjugate of (5.3) for the partner yields

 z_n^L = -epsilon_n conjugate(tau_n a_L)(1+o(1)).

Comparison with (5.2) proves tau a_-L=conjugate(tau a_L), namely (5.1).
This elementary lemma uses no unproved root separation or Puiseux theorem.

## 6. Plane-wave and outgoing radial phases contradict (4.1)

Choose a polar angle theta in (0,pi) at which both nonzero extreme-mode
far-field profiles, when present, are nonzero. Such angles exist: a
nontrivial outgoing mode has nontrivial real-analytic far field; on this
open polar interval its nontrivial analytic meridional coefficient has
discrete zeros. Taking a point in the complement of the finite union of
these zero sets is possible.

Along the fixed azimuth phi=0 and this polar angle, write x=a+r omega.
The centered outgoing expansions give

 b_m(x)=exp(ikr)/r [a_m(theta)+O(1/r)] for m!=0,
 b_0(x)=C exp(ikr cos(theta))+O(1/r),  C=exp(ik d dot a),

with |C|=1. Therefore the ratios in section 5 take the form

 b_m/b0=(1/r) tau_r [a_m(theta)+O(1/r)],
 tau_r=C^(-1)exp(ikr(1-cos(theta))).                           (6.1)

Since 1-cos(theta)>0, for any prescribed tau in the unit circle one can
choose an unbounded sequence r_n on which tau_(r_n)=tau exactly. If N!=M
or one is zero, choose any tau. If N=M=L>=1, choose tau with
tau^2 a_-L(theta)!=conjugate(a_L(theta)); at most two choices are excluded.

At these far points both extreme coefficients of H_x and H_x^# are nonzero,
so both polynomials have exact degree N+M and have nonzero constant terms.
Identity (4.1) would give a common complex root z_n, necessarily nonzero.
The definition of the reversed conjugate polynomial says that its vanishing
is equivalent to H_x(1/conjugate(z_n))=0. Thus section 5 applies and forces
precisely the condition excluded by our choice of tau (or N=M when they
were unequal). This contradiction proves that no transverse boundary point
can exist if any nonzero azimuthal mode is present.

## 7. Conclusion, including the initially axisymmetric case

If any nonzero azimuthal mode is present, sections 4–6 prove that D is
rotation invariant. Since p is invariant and u^s is outgoing, exterior
Dirichlet uniqueness applied to rotations of the physical solution then
makes U invariant as well. That contradicts the presence of a nonzero
mode. Consequently finite azimuthal content means that U has only mode zero.

In this remaining case XU=0 on G. If X were transverse to the boundary,
the same exterior flow tube would make U constant along an arc ending at
a zero boundary point; U would vanish on that open tube. Analytic continuation
would give U=0 throughout G, contrary to its unit-modulus incident term and
O(1/r) scattered field. Thus X is tangent everywhere and D is invariant.

This proves the scoped statement in section 1.

## 8. Consequence for previously tested rotational nodal domains

Suppose additionally that there is a bounded nonempty rotationally invariant
open Omega wholly inside G with U|Omega in H10(Omega). Its finite-dimensional
Dirichlet eigenspace has a finite circle-representation spectrum, so the
polynomial differential identity P(X)U=0 holds in Omega and hence in G.
If the rotation axis is not parallel to d, the highest polynomial term of
P(X)p grows along a ray while P(X)u^s is O(1/r), a contradiction. For a
parallel axis, U has a finite azimuthal expansion outside a ball and the
theorem above forces the ORIGINAL obstacle D to be rotationally invariant
about this same axis and U to be axisymmetric. This strengthens the earlier
necessary-mode conditions; it still allows a nonrotational nodal domain and
does not resolve a meridionally multiple axisymmetric cavity.

This consequence's finite-eigenspace, nonparallel-ray and outgoing-derivative
facts are proved in full in the frozen continuation003 rotational-node
document and must be appended to any fresh submission if this consequence
is included in its statement. The standalone theorem sections 1–7 has no
dependence on that previous scoped verdict.

## 9. Verification boundary and immediate hostile tests

The main new bridge is the globally analytic Sylvester resultant, rather
than a global continuation of roots or an assumed meridional quotient.
The actual full Dirichlet boundary is essential to the unit-circle roots.
The oscillatory incoming-plane/outgoing-spherical phases are essential in
section 6. Real standing-wave incidence or freely chosen auxiliary source
fields do not satisfy that asymptotic ratio.

Potential audit points: exact finite Fourier projection from the far field;
global polynomial projectors despite a noninvariant exterior; transversality
and the exterior tube; connectedness after removal of the axis; exact
polynomial degrees at infinity; zero versus infinity root scales when M or N
is zero; the reciprocal-conjugate algebra and outgoing phase sign.

No numerical evidence or previously accepted PASS label is used as the
new theorem's proof. Primary standard-source verification and fresh full
mathematical review remain to be performed before this candidate is accepted.

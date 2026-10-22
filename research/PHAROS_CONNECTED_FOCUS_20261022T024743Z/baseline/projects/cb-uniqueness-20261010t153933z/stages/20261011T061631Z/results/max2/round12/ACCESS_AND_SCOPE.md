# Access and restriction audit for the finite cyclic consumer

Status: AUTHOR METHOD AUDIT, UNVERIFIED. These are explicit tests of
proposed transfer arrows, not target counterexamples. No matching far
fields, selected frequency, root, source, donor or arithmetic parameter
is produced. The complete conditional physical proof is in
CYCLIC_ACTUAL_FIELD_CONSUMER.md.

## 1. The finite-residue space cannot use C076's short-arc mechanism

Let r>=2 and let C be a nonempty proper subset of Z/rZ. Write M_C for
the closed subspace of L2(T) with frequencies in C+r Z. Choose c in C
and put a=2 pi/r. The subspace M_{c} consists precisely of functions
obeying f(theta+a)=exp(i c a)f(theta) almost everywhere. This follows by
taking Fourier coefficients of the translation identity.

For every angular interval I with length less than a, restriction from
M_c, hence from M_C, onto L2(I) is SURJECTIVE. Choose a fundamental
interval B of length a containing the closure of I in its interior.
Given q in L2(I), extend it by zero on B minus I and continue by the
displayed character identity to all r translates of B. This produces
an f in M_c, with f|I=q and ||f||_(L2(T))=sqrt(r)||q||_(L2(I)).

Restriction has an infinite-dimensional kernel: prescribe an arbitrary
function on B minus I instead. In particular take a nonzero smooth bump
compactly supported in B minus closure(I), and perform the same
character continuation. It is smooth on the full circle, vanishes on I,
and is not globally real analytic. Thus

    f in M_C and f analytic on a nonempty arc

does NOT imply full-circle analyticity. Nor is restriction injective or
bounded below, despite its range being closed (indeed the entire L2(I)).
There is no nontrivial one-box annihilator of this restriction range to
continue through a safe fluid box. This is the exact failure of the
C076 migration; saying only that a range is closed would miss it.

Even restricting to analytic trigonometric polynomials does not recover
a uniform L2 lower bound. Choose theta_0 so that theta_0+a Z avoids the
closed interval I. The functions

    f_N(theta)=exp(i c theta)[1+cos(r(theta-theta_0))]^N

belong to M_c. Their maximum base on I is some A<2. On intervals of
length comparable to N^(-1/2) around their peaks, Taylor's bound for
cosine gives a base at least 2(1-C/N); hence
||f_N||_(L2(T))>=c_1 2^N N^(-1/4) for all large N. On I their norm is
at most sqrt(|I|)A^N. Their normalized restrictions therefore tend to
zero. This is a written asymptotic estimate, not a numerical test.

The reachable-degree bandwidth in the Goursat candidate is more
structured than M_C, and its positive-measure lifting remains intact.
But that theorem ties angular complexity to the DEGREE of the normal
jet at the original loop. It does not assert the same structure after
moving an arbitrary base point through its own exterior. The argument
above prevents replacing that missing statement by M_C alone.

## 2. Why the C084 local differential consumer is also unavailable

Let L=partial_theta be the generator of rotations in a cylindrical
chart. If a polynomial Q(L) annihilated every function of M_C, it would
in particular annihilate exp(i(c+r m)theta) for every integer m. Hence
Q(i(c+r m))=0 for infinitely many distinct arguments and Q is the zero
polynomial. The exact finite cyclic relation is not an ordinary finite
order angular differential relation.

C084's physical Part I has the much stronger premise P_J(L)U=0 for
one fixed finite J. Its finite spectral projectors, actual extreme
Laurent degrees, reciprocal-conjugate resultant and exterior radial
phase all use that premise. The periodic residue classes in M_C do not
supply it. No finite-degree truncation is authorized by a finite number
of residue classes.

## 3. A concrete CB domain whose rotated exteriors trap a local collar

This construction tests only the proposed TOPOLOGICAL implication
"connected own exterior / connected material and boundary / exposed
local circular collar imply simultaneous rotated access". It is unrelated
to scattering data and does not claim the full exact wall model or a
missing spectral residue. All numerical geometric constants below are
fixed for this topology test; no physical parameter is being searched.

For q in R define the smooth nonnegative function

    psi(q)=0                          if q<=1/4,
    psi(q)=exp(4-1/(q-1/4))            if q>1/4.

It is flat at 1/4, strictly increasing above 1/4 and satisfies
psi(1/2)=1. For x!=0 let rho=|x| and q=x_1/rho. Set

    D={x: 100(rho-1)^2+psi(q)<1}.

All points of D have 9/10<rho<11/10, so the spherical expressions
are smooth near its closure. For q<1/2 its radial interval is

    1-(1/10)sqrt(1-psi(q)) <rho<
    1+(1/10)sqrt(1-psi(q));

for q>=1/2 it has no points. On the level defining its boundary the
radial derivative 200(rho-1) is nonzero unless rho=1. At rho=1 that
level has q=1/2, where psi'>0 and grad q!=0. Thus the boundary is a
complete regular smooth embedded one-sided surface.

D is path connected: every point can move radially inside D to rho=1,
and at rho=1 the angular set q<1/2 is path connected. Its whole boundary
is connected: it is the two continuous radial graphs over the closed
spherical disk {q<=1/2}, glued along their common edge {q=1/2,rho=1}.
The regular-level argument establishes smoothness also at that edge.

The own exterior G=R^3 minus closure(D) is connected. At a direction
q<1/2, each exterior point lies strictly below the inner radial graph
or strictly above the outer graph; radial motion connects it to the
inner ball or to the far exterior. At q>1/2 the whole radial ray is
fluid, so the inner ball connects to infinity through that aperture.
The limiting directions q=1/2 have only the excluded point rho=1 and
are handled by the same inner/outer paths. The origin belongs to the
inner ball. Hence every exterior point reaches the same component.
This D satisfies the CB connectivity conditions.

Let R be rotation by pi about the x_3 axis. It sends q to -q. Every
point on the unit sphere belongs to D union R D: either q<1/2 or
-q<1/2, and at least one inequality is strict for every q. Therefore

    H=G intersect R^(-1)G

contains the ball |x|<9/10 but no point of the unit sphere. No point
of that inner ball can be joined to infinity inside H, because the
continuous radial coordinate of such a path would pass through 1.

There is nevertheless an entire exposed locally rotational collar on
the inner wall. For example take the circle

    C={(9/100)cos theta,(9/100)sin theta,(9/10)sqrt(99/100)}.

Its radius from the origin is 9/10 and |q|<=1/10. On a full uniform
neighborhood of this circle, psi=0 and the inner boundary is exactly
the sphere rho=9/10. Its own-fluid side rho<9/10 is accessible to
infinity in the ACTUAL G, but its entire smaller circular collar is
in a bounded component of H. Thus even an analytic locally rotational
wall does not supply the rotated access condition.

The same audit can include an EXPOSED TRANSVERSE LOOP of two geometric
CB obstacles, still with no same-data assertion. Keep D_1=D. Let
c_0=sqrt(99/100), and choose a smooth function h(u) on the unit sphere,
supported in a narrow full latitude band about u_3=c_0, with
h(u)=lambda(u_3-c_0) in a smaller band, lambda!=0. Choose the band and
the amplitude so that |h| is small, the support lies in |u_1|<1/4,
and the support is away from the aperture q>=1/2. Let chi(rho) be a
smooth cutoff equal to one near rho=9/10, supported in a small interval
strictly below 1, with ||chi' h||_infinity<1. The map

    Phi_*(rho u)=[rho+chi(rho)h(u)]u

is a smooth ambient diffeomorphism, equal to the identity near zero,
near the unit sphere and outside a compact annulus. Set D_2=Phi_*(D).
It preserves material, whole-boundary and own-exterior connectivity.
Near C the inner wall of D_2 has radius 9/10+h(u), while the wall of
D_1 has radius 9/10. Their intersection C is transverse because the
spherical gradient of h on C is lambda grad_(S^2)u_3, nonzero there.

The common fluid on the radially inward side of both walls connects
radially to a smaller inner ball. That ball escapes to infinity through
the unchanged aperture along the positive x_1 axis, which avoids the
support of Phi_*. Hence the full local common sector at C is in the
unbounded component E of G_1 intersect G_2. Both original boundaries
are connected, and this is an exposed closed transverse circle.

The unit sphere remains contained in D_i union R D_i for each i,
because Phi_* is the identity near it. Their local inward sectors,
lying strictly inside the unit sphere, therefore have NO access to the
unbounded component of G_i intersect R^(-1)G_i. This explicitly refutes
the topological inference even after adding pair exposure and a closed
transverse loop. The example does NOT satisfy or claim equal far
fields, the prescribed third angle, quartic jets, a strict cone, or an
omitted residue. It is only a test of the proposed implication from
CB/exposure alone, and is not a target counterpair.

## 4. Exact surviving route

For the actual cyclic theorem, (A) is a simultaneous finite-orbit path
condition in the given original geometry. An explicit escape path or
an invariant fluid tube reaching the far exterior would pay it. Neither
separate paths in the individual exteriors nor continuation of a formal
jet pays it. The local boundary argument in the companion proof removes
one analytic assumption, but it does not cross the material sphere in
the topology audit or yield a new all-geometry continuation principle.

The current conditional consumer is therefore complete and usable only
when both a useful omitted residue and that actual access are supplied.
No such unconditional supply is claimed for the exact circular model,
and general smooth X has further unproved geometric scope transfers.

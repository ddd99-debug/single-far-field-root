# Filled mismatch, smooth escape channels, and conditional finiteness

RH_MODE=RETHLAS_ONLY. All geometry below is exact and auxiliary. None of
the constructed pairs is asserted to have equal scattering data. This
helper does not change the original fixed-frequency, fixed-direction,
coefficient-one plane-wave problem, call a verifier, or claim its solution.

## Definitions and imported dependency

An admissible D is bounded and open in R^3, with smooth one-sided boundary
and connected exterior G_D=R^3 minus closure(D). Disconnected D is allowed.
For two such obstacles let G_infty(D,E) be the unbounded connected
component of R^3 minus (closure(D) union closure(E)), and define

    K(D,E)=R^3 minus G_infty(D,E),
    Phi(D,E)=max{|K(D,E) minus closure(D)|,
                 |K(D,E) minus closure(E)|}.

Here |.| is three-dimensional Lebesgue volume. K is the closed filled
union, including its bounded complementary chambers. Boundary conventions
do not affect these volumes: the boundary of the filled union is contained
in the finite union of the two smooth boundaries, which has zero volume.
Phi is symmetric, and Phi(D,D)=0 for the admissible class. No triangle
inequality for Phi is assumed.

The sole imported scattering theorem is Stefanov--Uhlmann Proposition 1:
for compact obstacles O_1,O_2 in R^n, n>=2, with C^2 boundary and connected
complements, consider sound-soft scattering by exp(ik_0 theta_0 dot x),
where k_0>0 and theta_0 is fixed. If their full complex scattering
amplitudes agree for every observation direction and

    |K(O_1,O_2) minus O_i| < omega_n k_0^(-n),  i=1,2,

then O_1=O_2. The paper's Theorem 1 states the following related bracket
version: if admissible O_- subset O_+ obey
|O_+ minus O_-|<omega_n k_0^(-n), then two admissible obstacles between
them cannot have equal amplitudes unless they coincide.

Source: P. Stefanov and G. Uhlmann, *Local Uniqueness for the Fixed Energy
Fixed Angle Inverse Problem in Obstacle Scattering*, Proceedings of the
American Mathematical Society 132 (2004), 1351--1354.
paper_id=Stefanov-Uhlmann-2004-Local-Uniqueness;
theorem_id=Proposition 1 and Theorem 1; arXiv id=not applicable;
DOI=10.1090/S0002-9939-03-07363-5.
Primary author manuscript:
<https://www.math.purdue.edu/~stefanov/publications/obst.pdf>.
The complete local source was read:
`../sources/stefanov_uhlmann_2004.txt` and its associated PDF.

Applicability is exact with O_i=closure(D_i), since the current class is
smooth and regular open. The proof uses equality in the unbounded common
exterior, then a nonzero Dirichlet eigenfunction on a bounded filled
mismatch component and a Poincare volume lower bound. Its H^1_0 assertion
on a possibly nonsmooth mismatch is justified there by citing
Colton--Kress, Theorem 5.1 and Lemma 3.8. This note imports the stated
Stefanov--Uhlmann result; it does not claim to re-prove that cited
approximation result. The source calls R^n minus Omega_ext open at one
point, although as defined it is closed; the volume statement is unchanged
by taking its interior. The present K convention avoids that wording.

In dimension three its contrapositive gives, for distinct same-data
admissible obstacles,

    Phi(D,E) >= c_k,    c_k=(4*pi/3) k^(-3).                 (1)

This controls filled mismatch. It does not directly control ordinary
symmetric difference, Hausdorff distance, or a normal-graph norm.

# Lemma 1: an explicit smooth shell with one escape cap

## statement

For 0<epsilon<1/10 and a unit vector v, the construction below gives a
nonempty bounded connected smooth one-sided obstacle D_(epsilon,v) in
B_2, with connected exterior. Outside the angular cap of radius epsilon
about v it equals the shell 1<|x|<2. It has a channel through that cap
connecting B_1 to infinity.

## proof

For s in R define a smooth nonnegative function

    b(s)=exp(-s/(1-s))  if s<1,
    b(s)=0             if s>=1.

Only s>=0 is used below. On that half-line b(0)=1, it is strictly
decreasing on (0,1), and all its derivatives vanish at s=1. The smooth
extension at 1 follows by writing b(s)=e*exp(-1/(1-s)).

For x!=0 write r=|x| and omega=x/r. Set

    s_(epsilon,v)(omega)=(1-omega dot v)/(1-cos epsilon),
    g_(epsilon,v)(omega)=b(s_(epsilon,v)(omega)),
    f(r)=(r-1)(2-r)=1/4-(r-3/2)^2,
    F_(epsilon,v)(x)=f(r)-g_(epsilon,v)(omega),
    D_(epsilon,v)={x!=0: F_(epsilon,v)(x)>0}.

Since g>=0 and f<=0 outside [1,2], the obstacle is contained in the open
shell. Its closure is compact and avoids the origin, so the formula need
not define a smooth function at x=0. Since g=0 whenever the angular
distance from omega to v is at least epsilon, the whole shell away from
that cap belongs to D_(epsilon,v).

Every point where F=0 is a regular point. Indeed, the radial derivative
is f'(r)=3-2r, nonzero unless r=3/2. In that exceptional case g=1/4.
There is exactly one s_* in (0,1) with b(s_*)=1/4, namely

    s_*=(log 4)/(1+log 4).

The angular derivative of s is nonzero at this level: its direction lies
strictly between angular distances 0 and epsilon from v. Also b'(s_*)
is nonzero. Thus the angular derivative of F is nonzero. The implicit
function theorem proves that F=0 is a compact smooth embedded surface
with D on precisely one side. It is exactly the boundary: regularity of
the level ensures that both signs occur locally. This supplies smoothness
directly, with no unspecified rounding operation.

For fixed omega, the obstacle's radial section is either empty or the
single interval

    3/2-sqrt(1/4-g(omega)) < r < 3/2+sqrt(1/4-g(omega)).

The interval occurs when g(omega)<1/4. Consequently an exterior point
can move radially inward into B_1 or radially outward past B_2, without
crossing the closed obstacle. If g=1/4 and r=3/2 the point is on the
boundary and is not an exterior point; other points on that ray still
admit one of the two motions. On the central ray omega=v, g=1>max f,
so the entire ray lies in the exterior. It connects B_1 to the outside
of B_2. Thus all exterior points belong to one connected exterior.

For completeness D itself is connected. The directions where g<1/4
form the sphere minus one closed angular cap, a connected set. Every
nonempty radial interval contains r=3/2, so radial contraction to that
central surface connects the whole obstacle. QED.

# Lemma 2: close obstacles can close a fixed-volume chamber

## statement

There are admissible D_epsilon,E_epsilon in B_2, for every
0<epsilon<1/10, such that

    |D_epsilon symmetric-difference E_epsilon|
        <= (14*pi/3) epsilon^2,
    d_H(closure(D_epsilon),closure(E_epsilon)) <= 6 epsilon,
    d_H(boundary(D_epsilon),boundary(E_epsilon)) <= 6 epsilon,
    Phi(D_epsilon,E_epsilon) >= 4*pi/3.

Moreover their union is exactly the open shell 1<|x|<2, and its filled
union is the closed ball of radius 2. No same-data assumption is made.

## proof

Choose v=(0,0,1) and let R_epsilon be a rotation through angle 3 epsilon
in a fixed plane through v. Put

    D_epsilon=D_(epsilon,v),
    E_epsilon=D_(epsilon,R_epsilon v)=R_epsilon D_epsilon.

The two angular caps of radius epsilon are disjoint because their
centers have angular distance 3 epsilon. At every direction at least one
of the two g functions is zero. At every radius 1<r<2 the obstacle with
that zero g contains the point. Both obstacles are contained in the
shell, so their union is exactly that shell. The union of their closures
is the closed shell. Its unbounded complementary component is {|x|>2},
and its bounded component is B_1. Hence K(D_epsilon,E_epsilon) is the
closed B_2. Since neither obstacle meets B_1, both filled mismatches
have volume at least |B_1|=4*pi/3.

The obstacles differ from the full shell only inside their respective
caps. The cap area is 2*pi*(1-cos epsilon)<=pi epsilon^2, while
integral_1^2 r^2 dr=7/3. Therefore their symmetric difference has volume
at most twice (7/3)*pi epsilon^2, as asserted.

Rotation maps both the closure and the boundary of D_epsilon onto the
corresponding sets for E_epsilon. For |x|<=2,

    |R_epsilon x-x| <= 2|x| sin(3 epsilon/2)
                    <= 6 epsilon.

Matching each point with its rotation, and conversely, proves both
Hausdorff estimates. The same pair therefore defeats a proposed modulus
even when closure and boundary Hausdorff distances are required together.
QED.

## Consequence: no small admissible bracket for this pair

Suppose O_- and O_+ are compact smooth obstacles with connected
complements and O_- subset closure(D_epsilon) intersection
closure(E_epsilon), while O_+ contains their union. O_+ contains the
closed shell. Connectedness of its exterior forces it also to contain
B_1: otherwise an exterior point inside B_1 could not connect to infinity
without crossing the shell. O_- contains no point of B_1. Thus

    |O_+ minus O_-| >= 4*pi/3.

In particular neither metric closeness here guarantees the small
admissible bracket required by Stefanov--Uhlmann Theorem 1.

Scaling all lengths by a>0 gives chamber volume (4*pi/3)a^3 inside
B_(2a), volume difference <=(14*pi/3)a^3 epsilon^2 and Hausdorff distances
<=6a epsilon. Taking a>=1/k makes the chamber meet the threshold c_k.
This is not a test against small-ball uniqueness: it does not claim such
a chamber fits below every prescribed small-ball radius.

# Lemma 3: what fixed-ball compactness does and does not mean

## statement

The nonempty compact subsets of a fixed closed ball form a totally
bounded Hausdorff space. The admissible smooth connected-exterior
subclass need not be closed in this space. The unrestricted admissible
class in a fixed ball is not totally bounded for the metric
rho_1(D,E)=|D symmetric-difference E|.

## proof

For Hausdorff total boundedness, take a finite delta-net of the ambient
ball. Approximate each compact set by the finite subset of net points
whose delta-balls meet it. The Hausdorff error is at most 2 delta and
there are only finitely many such subsets. Hausdorff Cauchy sequences of
nonempty compact subsets of a complete compact ball have a nonempty
compact limit (for example by taking the intersections of closures of
tail unions). Thus the full hyperspace is compact. This ambient fact
does not say that its smooth connected-exterior subclass is compact.

For the failure of closedness, fix v and let epsilon tend to zero in
Lemma 1. The closures converge in Hausdorff distance to the closed shell
1<=|x|<=2. In fact, every shell point in the missing cap can be moved
along its sphere by at most angular distance epsilon to the cap's edge,
where it lies in the obstacle closure; this costs at most 2 epsilon.
The limit has a disconnected exterior, and so is not admissible. Its
connected inner cavity is precisely what the shrinking channel used
to connect to infinity. Smoothness of each member supplies no uniform
control on the size of such channels.

For failure of rho_1 total boundedness, use coordinates (x,y,z). For
m=0,1,2,... and j=0,...,2^m-1 set

    c_(m,j)=(j+1/4)/2^m,    a_m=1/(4*2^m),
    Q_(m,j)={((x-c_(m,j))/a_m)^2+y^2+z^2<1},
    D_m=union_(j=0)^(2^m-1) Q_(m,j).

Each D_m is a finite union of disjoint ellipsoids, with strictly positive
gaps between their x projections. Its boundary is smooth and one-sided.
It lies in 0<x<1, y^2+z^2<1, hence in one fixed ball. Its exterior is
connected: from any exterior point, increase sqrt(y^2+z^2) at fixed x
to a value above 1. Every ellipsoid section at fixed x is a concentric
disk, so this outward motion remains in the exterior; the region beyond
that cylinder connects to infinity. At a point on the axis in an x gap,
choose any radial direction for the motion.

Its volume is

    |D_m|=2^m*(4*pi/3)*a_m=pi/3.

Its x projection is

    A_m=union_j (j/2^m,(j+1/2)/2^m).

For n>m each active interval of A_m contains an integer number of complete
periods of A_n, and A_n occupies half of each period. Hence
|A_m intersection A_n|=1/4. Since every cross section of each D_m has
area at most pi,

    |D_m intersection D_n| <= pi/4,
    |D_m symmetric-difference D_n|
        >= 2*pi/3-2*pi/4=pi/6.

This infinite uniformly separated sequence has no rho_1-Cauchy
subsequence. Disconnected obstacles are expressly permitted in the
original class, so the construction respects its geometric hypotheses.
QED.

## A stronger filled-mismatch packing obstruction

An infinite admissible family can have Phi uniformly bounded below,
even though its closures form a Hausdorff Cauchy sequence. In Lemma 1
take cap centers at angular positions theta_j=2^(-j) along one fixed
meridian and radii epsilon_j=2^(-j-3), j>=1. For j<l the angular distance
between centers is at least 2^(-j-1), whereas the sum of the radii is
at most 3*2^(-j-4). Thus all caps are pairwise disjoint. Every pair's
union is the full shell, so Phi>=4*pi/3 for every pair. The closures
converge to the shell by the estimate in Lemma 3.

This does not assert that Phi is a metric. It proves exactly that the
class cannot be covered by finitely many subsets of Phi-diameter less
than 4*pi/3. Consequently treating (1) itself as a packing separation
does not provide a missing finite covering argument.

For any prescribed k>0, scale this infinite family by a=1/k. It lies
in B_(2/k) and every distinct pair obeys Phi>=c_k. Thus there is an
infinite auxiliary geometric family satisfying the numerical exclusion
that same-data physics would supply, along with all the stated geometric
conditions. The exclusion and ball containment, taken as properties
alone, do not imply finite cardinality.

# Lemma 4: honest conditional finite packing

## statement

Let A be a class of admissible obstacles that is totally bounded in a
metric rho. Assume the following uniform geometric property: for every
eta>0 there is a delta>0 such that

    D,E in A and rho(D,E)<delta imply Phi(D,E)<eta.

Then every fixed-k, fixed-direction full-complex-far-field fiber in A
is finite. It is enough that the displayed implication hold at eta=c_k.

## proof

Choose delta so that rho(D,E)<delta implies Phi(D,E)<c_k. By (1), two
distinct members of one fiber have rho distance at least delta. A finite
cover of A by rho-balls of radius delta/3 contains at most one fiber
member per ball. This proves finiteness and bounds the fiber cardinality
by that covering number. No continuity of the scattering map is needed.
QED.

## Concrete conditional class: uniformly Lipschitz radial graphs

Fix 0<a<=b and L<infinity. Consider smooth obstacles

    D_f={r omega: 0<=r<f(omega)},
    a<=f(omega)<=b,    |f(omega)-f(eta)|<=L dist_S2(omega,eta).

The r=0 notation includes the origin; D_f is an open radial domain.
Every member has connected exterior and smooth one-sided boundary.
The union of two such closed obstacles has radial function max(f,g),
so it has no bounded complementary chamber. Therefore

    Phi(D_f,D_g) <= (1/3) integral_S2 |f^3-g^3|
                  <= b^2 integral_S2 |f-g|
                  <= 4*pi*b^2 ||f-g||_infinity.             (2)

This class is totally bounded in the sup metric. To see it without a
compactness black box, choose a finite h-net {omega_i} of S^2 and place
the finitely many values f(omega_i) in bins of width q in [a,b]. Two
functions with the same bins differ by at most q at these points, hence
by at most q+2Lh everywhere. There are finitely many bin patterns.
Choosing one representative for each realized pattern gives arbitrarily
fine finite covers. Apply Lemma 4 with (2).

Equivalently, distinct same-data radial functions in this extra class
must be separated in sup norm by at least

    c_k/(4*pi*b^2)=1/(3*b^2*k^3).

This is a conditional consequence, with no novelty claim. The original
problem supplies neither a common radial graph nor a uniform Lipschitz
bound. The smooth subclass need not itself be closed under sup limits;
total boundedness plus uniform separation is sufficient here.

## Another conditional form: compact classes with local brackets

Suppose a class A is compact in a topology for which every D in A has
an open neighborhood N_D contained between two admissible compact
obstacles O_- and O_+ with |O_+ minus O_-|<c_k. The bracket theorem
makes every fixed-data fiber contain at most one member of N_D. A
finite subcover of A proves finite fibers. This states the exact local
property needed; compactness in the raw closure-Hausdorff topology
does not automatically supply these brackets.

## First false line and first open physical arrow

The proposed geometry-only line

    small symmetric difference or Hausdorff distance
        implies small filled mismatch

is false by Lemma 2. In the L^1 approach there is a second independent
failure: uniform ball containment does not give total boundedness by
Lemma 3. In the Hausdorff approach ambient total boundedness is true,
but the needed uniform separation from filled mismatch is unavailable,
and limits may leave the admissible class.

Exactly one first open arrow remains for this route:
**the original equal-data physical condition rules out the demonstrated
degeneration strongly enough to give finite packing in a totally bounded
shape metric**. No such additional physical mechanism is proved here.
The auxiliary constructions do not refute that physical assertion, nor
unrestricted finiteness or uniqueness. They refute the inference based
only on localization, smoothness, exterior connectivity, and (1).

## Reproducibility

The constructions, derivatives, angular distances, and volumes are exact
symbolic calculations. There is no numerical root, residual, certificate,
or executable mathematical claim. Read the explicit defining functions
and the regular-level and radial-fiber arguments. The local primary
source is frozen and its SHA256 is recorded in SOURCE_AUDIT.md. This
helper preserves its own files and memory only; native verification and
root adjudication, if sought, are separate.

# Theorem: obstruction to the geometry-only compactness route

## statement

Within the original geometric class of bounded smooth one-sided
obstacles with connected individual exteriors, even a fixed enclosing
ball does not make filled-mismatch volume uniformly controlled by
symmetric-difference volume or Hausdorff distance of both closures and
boundaries. The same unrestricted fixed-ball class need not be totally
bounded in symmetric-difference volume. Thus Stefanov--Uhlmann
filled-mismatch exclusion and uniform localization alone do not justify
the proposed finite-packing deduction. Conditional finite fibers do
follow under the metric and modulus hypotheses of Lemma 4, including
the explicitly stated uniformly Lipschitz radial-graph class.

## proof

Lemmas 1 and 2 give smooth admissible pairs approaching in all three
listed shape distances while their filled mismatches contain B_1.
Lemma 3 supplies the separate L^1 noncompactness example and describes
the Hausdorff limit obstruction. The infinite disjoint-cap construction
also prevents a finite cover in small Phi-diameter. These establish the
claimed failures without a scattering assertion about the examples.
Lemma 4 proves the conditional packing conclusion from the precisely
scoped external exclusion (1); the radial-graph estimates verify its
additional hypotheses in that class. No implication beyond those
conditional hypotheses is asserted. QED.

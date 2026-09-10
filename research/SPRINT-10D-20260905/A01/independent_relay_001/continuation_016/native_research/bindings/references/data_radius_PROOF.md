# Complete proof and attack on the compactness implication

## 1. Fixed conventions and basic PDE inputs

All coordinates and far-field phases use the same origin. The incident
coefficient is one, so |exp(ik d·x)|=1 for every real x. The scattered
field is outgoing, and its leading coefficient is defined by
s(r eta)=exp(ikr)F(eta)/r+O(r^(-2)), uniformly on the sphere.

We use the standard direct exterior Dirichlet problem for smooth bounded
obstacles, its boundary regularity, separation into spherical harmonics
outside a containing ball, Rellich uniqueness for outgoing fields with
zero far field, and unique continuation on connected open sets for
Delta+k^2. The last is applicable to a complex field by applying it to
its real and imaginary parts. No inverse-obstacle uniqueness result is
used in the radius proof.

The analytic facts behind these PDE inputs are constant-coefficient
elliptic regularity, the outgoing/incoming radial ordinary differential
equation, and the radiation condition. In particular a locally uniform
limit of Helmholtz solutions is a distributional solution (test against
a compactly supported smooth function), hence is a real analytic
classical solution by elliptic analytic regularity. This will avoid an
unjustified differentiation of an angular infinite series.

For the spherical-harmonic normalization, the addition theorem gives

    sum_{m=-l}^l |Y_lm(eta)|^2=(2l+1)/(4pi)=C_l^2.

Consequently, writing F_l=sum_m f_lm Y_lm,

    |F_l(eta)| <= A_l C_l.                                  (1)

The exact finite spherical-Hankel formula is

    h_l^(1)(z)=(-i)^(l+1) exp(iz)/z P_l(i/(2z)),             (2)

where P_l is defined in STATEMENT.md. For positive real z its absolute
value is at most P_l(1/(2z))/z. Formula (2) is consistent, in particular,
with h_0=-i exp(iz)/z and h_1=-exp(iz)(1+i/z)/z. This fixes the phase and
k factor in the proposed reconstruction. The formulas and their precise
primary-source locations are recorded in SOURCES_AND_SCOPE.md.

## 2. What the complete coefficient certificate proves

Assume T_F(R)<infinity. Formula (2) rewrites the reconstruction as

    s_F(r eta)= exp(ikr)/r
                  sum_{l=0}^infinity F_l(eta) P_l(i/(2kr)).  (3)

Each term in the sum is bounded by A_l C_l P_l(1/(2kR)) for r>=R.
The sum of these bounds is at most R T_F(R). Therefore (3) converges
absolutely and uniformly, after the displayed harmless factor 1/r,
on the entire closed exterior r>=R. It is continuous there. Its partial
sums solve the Helmholtz equation on r>0, so their locally uniform limit
is analytic and Helmholtz on r>R by the distributional argument in
Section 1.

The same positivity gives the pointwise bound

    |s_F(r eta)|
       <= (1/r) sum_l C_l A_l P_l(1/(2kr))
       <= T_F(R),                 r>=R.                    (4)

The extra factor l+1 in T_F was included to verify radiation without
assuming unproved derivative estimates. In differentiating an individual
term exp(ikr) r^(-j-1), applying partial_r-ik leaves
-(j+1) exp(ikr) r^(-j-2). Since j<=l, the differentiated series converges
uniformly on each closed interval of radii in [R,infinity), with

    |(partial_r-ik)s_F(r eta)|
       <= (1/r^2) sum_l (l+1) C_l A_l P_l(1/(2kR))
       = R T_F(R)/r^2.                                    (5)

This supplies both the legitimate radial differentiation and the
uniform Sommerfeld condition. As r tends to infinity, each P_l(i/(2kr))
tends to one. The summable majorant already given permits dominated
convergence uniformly in eta. Thus

    exp(-ikr) r s_F(r eta) -> sum_l F_l(eta)=F(eta).          (6)

Here the final equality follows from L2 completeness of spherical
harmonics and the uniform convergence of the right-hand series; the
given physical F is continuous. This establishes the correct far field.
There is also a uniform O(1/r) bound from (3). Nothing in this step
requires guessing where a competitor obstacle lies.

If T_F(R)<1, (4) proves the strict modulus gap needed in Section 4.

## 3. Why a physically realizable F has a finite certified radius

Choose one realizing obstacle only for this existence argument, and
choose b>0 with its closure strictly inside B_b. Let

    M=||s_D(b ·)||_{L2(S^2)}.

Outside B_b, projecting its Helmholtz equation onto Y_lm gives the radial
equation. Radiation removes the incoming solution. Comparison of its
leading coefficient at infinity with f_lm gives exactly
k i^(l+1) f_lm h_l^(1)(kr). In particular orthogonal projection of the
trace at r=b gives

    k A_l |h_l^(1)(kb)| <= M.                              (7)

For positive z, the exact positive sum-of-squares identity is

    |h_l^(1)(z)|^2
      =sum_{j=0}^l [(2j)!(l+j)!/(2^(2j)(j!)^2(l-j)!)]
                    z^(-2j-2).

Its j=l summand implies

    |h_l^(1)(z)| >= (2l)!/[2^l l!] z^(-l-1).

Thus (7) yields the all-degree envelope

    A_l <= M b (2kb)^l l!/(2l)!.                           (8)

This is a proof of the existence of a factorial envelope, not an input
requiring a known competitor size. It uses only a sphere where the
ordinary direct problem is already regular. M is finite by that direct
problem. If M=0, the same proof gives F=0; Section 4 below then precludes
a nonempty realizing obstacle, so there is no exceptional physical case.

For completeness, take any R>b and put q=b/R<1. Multiplying the factor
in (8) by P_l(1/(2kR)), and setting p=l-j in its finite sum, gives exactly

    [(2kb)^l l!/(2l)!] P_l(1/(2kR))
      = q^l sum_{p=0}^l
          [l!(2l-p)!/((2l)!(l-p)!)] (2kR)^p/p!.

For 0<=p<=l the bracket is

    product_{a=0}^{p-1} (l-a)/(2l-a) <= 2^(-p),             (9)

with the empty product equal to one. The inequality is valid also at
l=p=0. It follows that

    A_l P_l(1/(2kR)) <= M b exp(kR) q^l.                  (10)

The polynomial factor (l+1) C_l cannot defeat this geometric convergence.
Consequently T_F(R)<infinity for every R>b.

Fix any such R_0. Since each P_l has nonnegative coefficients, for R>=R_0

    T_F(R) <= (R_0/R) T_F(R_0).                            (11)

It follows that T_F(R) tends to zero. Therefore some member of the
dyadic sequence 2^n/k, n>=0, has T_F<=1/2; well-ordering gives the first
such n. This proves that the radius rule in T1 is finite. Its definition
contains only k and the actual measured full coefficient sequence.
b and M have disappeared from that definition.

### 3.1 An explicit all-tail condition for checking a proposed radius

Suppose, independently of a finite head computation, that numbers C>=0
and b>0 have been proved to satisfy

    A_l <= C (2kb)^l l!/(2l)! for every l>L.                (12)

For R>b, let q=b/R. The same calculation as (9)-(10), and the elementary
bound C_l<= (l+1)/sqrt(4pi), give the following bound on the omitted part
of T_F(R):

    Tail_L(R) <= C exp(kR)/(R sqrt(4pi)) * q^(L+1) *
       [ (L+2)^2/(1-q)
         + 2(L+2)q/(1-q)^2 + q(1+q)/(1-q)^3 ].             (13)

To verify the last expression directly, write l=L+1+n and sum
(n+L+2)^2 q^n, using the differentiated geometric series. The exact
finite head plus the right side of (13), if less than one, certifies R.
All finite arithmetic can be enclosed outwards. A bound of the form
(12) must itself be justified; checking finitely many coefficients is
not a proof of (12). Physical realizability proves existence of such an
envelope, but does not make its constants recoverable from a finite
sample without additional information. We make no algorithmic stability
or finite-oracle computability claim for the exact-data rule.

## 4. Maximum radius, disconnected intersections, and zero trace

This section proves T2 and applies to the field built above. Let D be
any competitor with far field F. As D is bounded, its closure is compact.
Its nonemptiness and openness imply that

    m=max_{x in closure(D)} |x| >0

exists. An attaining point x_0 cannot be in D: from a nonzero interior
point a sufficiently small movement in its outward radial direction
would remain in D and increase its radius. Thus x_0 lies on boundary D.
This also proves that the supremum over the boundary equals m. No
connectedness of the obstacle or its boundary is involved.

Assume for contradiction that m>=R, and set eta_0=x_0/m. For t>0, put
x_t=(m+t)eta_0. Every point of closure(D) has radius at most m, so

    distance(x_t,closure(D)) >= t >0.

The whole open ray t>0 therefore lies in G_D and, also, in {|x|>R}.
Let E=G_D intersect {|x|>R}. This open set can have bounded components.
Nevertheless all sufficiently large radii form a connected exterior
region contained in E; call its component E_infinity. Each x_t belongs
to E_infinity because the outward radial segment from x_t reaches that
large region while staying in E.

Choose a radius larger than both the containing radius of this particular
D and R. On its exterior, s_D and s_F are outgoing with the same F.
Rellich uniqueness makes them equal there. Unique continuation then
makes them equal on E_infinity. No equality on a bounded component of E
has been inferred. In particular s_D(x_t)=s_F(x_t) for every t>0.

Let t decrease to zero. Boundary regularity for the smooth exterior
Dirichlet problem makes s_D continuous at x_0 from G_D. The assumed
continuity of s_F on the closed exterior also covers the equality case
m=R. Hence

    s_D(x_0)=s_F(x_0).

But the zero total-field trace gives s_D(x_0)=-exp(ik d·x_0), of modulus
one, whereas (4) gives |s_F(x_0)|<=T_F(R)<1. This contradiction proves
m<R, and hence closure(D) subset B_R.

If only an open-exterior estimate had been given, without boundary
continuity at r=R, this argument would initially prove m<=R. The series
certificate here deliberately provides the missing closed-exterior
continuity, so the stated strict enclosure has no endpoint gap.

For F=0 the reconstruction is identically zero and any positive R
satisfies the certificate. The enclosure for every positive R is
incompatible with any nonempty open D. This is also a direct check that
the proof has not silently allowed an invisible nonempty sound-soft
obstacle.

## 5. A uniform volume gap for strictly nested equal-data obstacles

Let D strictly contained in D' belong to H(F). Smooth one-sided domains
are regular open (the interior of their closure equals the domain), so
Omega=D'\closure(D) is nonempty and open. It is bounded. It need not
have a regular boundary or finitely many components.

Because G_D' is connected and contained in G_D, Rellich followed by
unique continuation gives U_D=U_D' throughout G_D'. Extend U_D by zero
inside closure(D), obtaining V on R^3. Locally V is H1 and continuous:
U_D is smooth up to each smooth boundary and has zero trace, and its
zero extension across that boundary is H1. Compact pieces require only
finitely many boundary charts. Away from the boundary this is immediate.

V vanishes on boundary D'. Indeed a boundary point there either lies
on boundary D, where this is built in, or is in G_D, where the exterior
limit from G_D' and equality with U_D' give zero. It cannot be in the
interior of D, since D is a subset of D'. Therefore

    w = V on D', and w=0 outside D'

is a compactly supported continuous H1(R^3) function that is zero on
R^3\Omega. The zero extension across boundary D' is again justified by
the zero trace on that smooth boundary.

We spell out why w restricted to Omega belongs to H1_0(Omega), without
assuming that the difference domain is Lipschitz. For epsilon>0 take the
radial truncation

    w_epsilon=(1-epsilon/|w|)_+ w.

Its support is contained in the compact set {|w|>=epsilon} subset Omega.
It is H1 by the Lipschitz chain rule, and can be approximated by smooth
functions compactly supported in Omega. As epsilon tends to zero,
w_epsilon tends to w in H1: the truncation derivatives have uniformly
bounded norm and tend to the identity at w!=0, while the weak derivative
of w is zero almost everywhere on {w=0}. Dominated convergence proves
the assertion. Thus w is indeed an H1_0 test function on Omega.

On Omega, w=U_D and the latter solves (Delta+k^2)U_D=0. Testing first
with compactly supported smooth functions and then taking the H1_0
approximation to w gives

    integral_Omega |grad w|^2 = k^2 integral_Omega |w|^2.    (14)

The function is nonzero: otherwise U_D would vanish on the nonempty
open set Omega subset G_D, hence everywhere in the connected G_D by
unique continuation. That contradicts its incident-plane-wave plus
decaying-scattered-field asymptotics.

### 5.1 A self-contained volume bound

Normalize w so its L2 norm is one, and extend it by zero as above. Use
the unitary Fourier transform

    w_hat(xi)=(2pi)^(-3/2) integral exp(-ix·xi) w(x) dx.

Cauchy--Schwarz and its support give

    |w_hat(xi)|^2 <= (2pi)^(-3) volume(Omega).

Plancherel and (14) give integral |xi|^2 |w_hat|^2=k^2. The portion
with |xi|>sqrt(2)k has L2 mass at most 1/2. The complementary mass is
therefore at least 1/2, so

    1/2 <= volume(B_{sqrt(2)k}) (2pi)^(-3) volume(Omega).

Using volume(B_a)=4pi a^3/3 and rearranging proves

    volume(Omega) >= 3pi^2/(2 sqrt(2) k^3)=v_k.              (15)

This is intentionally a coarse constant; no spectral sharpness is
claimed. For a strict chain the successive difference domains are
pairwise disjoint and contained in B_R by T1. Summing (15) gives
(N-1)v_k<=volume(B_R), proving T3. An infinite increasing or decreasing
strict chain would have finite segments of unbounded length, which
violates the same inequality. The estimate does not assume that any
two arbitrary elements of the fibre are comparable by inclusion.

### 5.2 The exact filled-difference conclusion for a nonnested pair

Take any same-data pair D_1,D_2, and let E be the unbounded component of
G_1 intersect G_2. Define the OPEN filled differences

    C_j=G_j\closure(E),  j=1,2.

These are bounded open sets contained in B_R: outside B_R there are no
obstacles and every point belongs to E. The boundary of E is contained
in boundary D_1 union boundary D_2. To see this, a point outside these
two boundaries either has a neighbourhood inside one obstacle, which
cannot touch E, or has a ball in the common exterior; in the latter
case that ball lies in a single component and cannot be a boundary
neighbourhood of E unless it is already in E. This also verifies that
no unidentified interior interface has been omitted.

Rellich and continuation give U_1=U_2 in E. Let V_j be U_j extended
by zero across its own obstacle, as in Section 5. It is continuous and
H1 locally. At a point of boundary E lying on boundary D_j it is zero
by the physical trace. At another point of boundary E it is in G_j
and on boundary D_other; approaching along E and using equality gives
zero as well. Such a point cannot be interior to D_j, since it is
approached from E. Consequently V_j is zero on boundary E and on
boundary G_j, hence on boundary C_j.

Let Q be any nonempty connected component of C_j. Its boundary is a
subset of boundary C_j. Indeed if a boundary point of Q were in C_j,
a small connected ball in C_j around that point would intersect Q and
therefore belong to the same component, making the point interior to
Q. Thus V_j is zero on boundary Q.

Here the restriction step is justified without any smoothness of Q.
On a neighbourhood of closure(B_R) the function V_j is H1 and
continuous. The set

    {x in Q: |V_j(x)|>=epsilon}

is compactly contained in Q, because Q is bounded and V_j vanishes on
its boundary. Choose a smooth compactly supported cutoff in Q equal
to one on this set. Multiplying the cutoff by the radial truncation
(1-epsilon/|V_j|)_+ V_j gives exactly that truncation inside Q and zero
outside. Its gradient on Q is just the chain-rule gradient of the
truncation: the cutoff changes only where the truncation is zero.
It belongs to H1_0(Q). As epsilon decreases to zero, dominated
convergence, with the same zero-level-set derivative fact used in
Section 5, proves H1 convergence to

    w=U_j on Q, and w=0 outside Q.

Therefore w is H1_0(Q), its zero extension is H1(R^3), and it is nonzero
by unique continuation in connected G_j. Testing the Helmholtz
equation on Q with this w yields (14). The Plancherel proof gives
|Q|>=v_k. Distinct components are disjoint inside B_R, so each C_j
has at most floor(volume(B_R)/v_k) components; if there were more,
already a finite selection would contradict the volume bound.

The inclusion D_other\closure(D_j) subset C_j is immediate: an
interior point of the other obstacle has a ball disjoint from E. For
distinct regular-open obstacles at least one of these two differences
is nonempty, and for nonnested obstacles both are. This proves the
nonemptiness assertions, including all touching cases.

Finally let H be the union of all bounded components of G_1 intersect
G_2. Ignoring the smooth obstacle boundaries, which have volume zero,
every point of C_j is either inside D_other or in one of these bounded
components. Conversely both sets lie in C_j, and they are disjoint.
Thus the exact volume identity is

    |C_j|=|D_other\closure(D_j)|+|H|.                      (16)

The term H cannot be discarded. Even geometrically, individually open
channels through a shell can be blocked in the union of two obstacles,
creating a macroscopic bounded common-exterior cavity. No equal-data
claim about such geometric examples is needed for (16): the identity
itself identifies exactly the missing term in a proposed inference
to a symmetric-difference estimate. We neither prove nor disprove a
physical symmetric-difference lower bound by this argument.

This filled-difference conclusion agrees with the classical mechanism
of Stefanov--Uhlmann Proposition 1. It is not a new global uniqueness
theorem. In particular, for different competitors the corresponding
C_j need not be disjoint. A lower volume for each such set, and even a
bound on its number of components, does not by itself yield a packing
bound on the number of competitors in one bounded ball.

## 6. What the radius adds to the frozen local theorem

The previous local package establishes a nonlinear uniqueness
neighbourhood around each admissible smooth obstacle, including
nonnested normal-graph perturbations. Its explicit tubular estimate and
its complete proof are not altered here. The local conclusion is also
classical in the broader C2 setting; see Stefanov--Uhlmann as recorded
in the source note.

Taking that local conclusion as the named dependency, the fibre has no
accumulation at an admissible C2 geometric limit. Its intersection with
any compact subset of the admissible geometric space is finite, by a
finite subcover of uniqueness neighbourhoods. A continuous map from a
connected parameter space into a discrete fibre is constant. These are
topological deductions, not derivative-based inverse-function arguments.

The new information in this package is that any same-data sequence is
uniformly contained in a ball determined by F. Consequently an infinite
fibre, if one exists, cannot escape by translating or growing to spatial
infinity. It must still avoid every compact subset of the admissible
geometry space through internal geometric degeneration or loss of
admissibility of a limit. Radius control supplies no uniform reach,
curvature modulus, boundary atlas, or component-separation estimate.
Hausdorff compactness of bounded closed subsets is insufficient: its
limits can have touching components, zero thickness, or nonsmooth
boundary, and Hausdorff convergence does not imply the normal-graph
proximity required by the local theorem.

The inclusion-chain bound supplies an additional PDE restriction, but
an unbounded-cardinality family can be an antichain. No interpolation
between two equal-data obstacles is known here to preserve the data.
Thus path rigidity also does not imply that the fibre is connected.

## 7. An exact PDE test of the one-sided analytic compactness heuristic

We now construct T4's auxiliary example. This is not a mere collection
of arbitrary geometric surfaces: one fixed Helmholtz eigenfunction has
all of them as complete regular zero walls from their exterior side.
Its precise failure to be a physical counterpair is identified below.

Work first at an eigenfrequency to be determined. For n>=1 let

    c_n=(2^(-n),0,0),  a_n=2^(-n-4),
    K={0} union union_{n>=1} closure(B_{a_n}(c_n)),
    Omega_0=B_1(0)\K.

The closed balls are disjoint. For successive centres their distance is
2^(-n-1), larger than a_n+a_{n+1}=3*2^(-n-5); greater separation follows
for nonconsecutive indices. Every ball lies strictly inside B_1 and away
from the origin. Their only possible new limit point as n tends to
infinity is the origin, already included in K. Thus K is compact and
Omega_0 is open and bounded.

For an explicit connectedness check put epsilon_N=(3/4)2^(-N). The
central ball of radius epsilon_N contains every hole with n>=N+1 and
is disjoint from all holes with n<=N. The domains

    Omega_N=B_1\(closure(B_{epsilon_N}(0))
                   union union_{n=1}^N closure(B_{a_n}(c_n)))

are connected: the complement of finitely many pairwise disjoint closed
balls strictly inside a ball is path connected (a polygonal path can
be diverted along small outward sphere collars at each intersection).
They are increasing, nonempty, and their union is Omega_0. Any two
points of Omega_0 lie in some common Omega_N. Hence Omega_0 is connected.

Let lambda be the infimum of the Dirichlet Rayleigh quotient on
H1_0(Omega_0). It is finite because this open set contains a ball and
therefore nonzero compactly supported test functions. It is positive by
zero extension and the Poincare inequality on B_1. There is a minimizer:
normalize a minimizing sequence in L2, extend by zero to H1_0(B_1), use
weak H1 compactness and compactness into L2 on the ball, and use the weak
closedness of the zero-extension image of H1_0(Omega_0). The latter
image is a closed linear subspace because zero extension preserves the
H1 norm and H1_0(Omega_0) is complete. Thus the weak limit is in that
image and has L2 norm one. Lower semicontinuity gives the minimum.

Taking the absolute value does not increase the Rayleigh quotient, so
choose the minimizer u>=0. Its Euler equation is

    -Delta u=lambda u in Omega_0.

Interior elliptic regularity makes u real analytic. It is strictly
positive in the connected Omega_0: since Delta u=-lambda u<=0, the
strong minimum principle excludes an interior zero of a nonconstant
nonnegative solution. Normalization excludes the identically zero case.

Each individual hole sphere S_n=boundary B_{a_n}(c_n) is separated by a
positive distance from every other boundary component and from the
origin. In a fixed collar of this particular sphere, the boundary is
smooth and isolated. The H1_0 condition supplies zero local Dirichlet
trace. Local boundary elliptic regularity with the smooth homogeneous
boundary condition then bootstraps u to C-infinity up to the sphere.
The Hopf boundary lemma applies at every point of S_n, from Omega_0:
there is a local interior tangent ball, u is positive inside, and its
boundary value is zero. Therefore

    partial_{nu_Omega_0} u <0 everywhere on S_n.

No lower bound uniform in n is claimed. In particular each whole sphere
is a regular zero boundary, not merely a finite jet or a zero patch.

To obtain any prescribed frequency k>0, set alpha=sqrt(lambda)/k,
Omega=alpha Omega_0 and u_k(x)=u(x/alpha). Then

    (Delta+k^2)u_k=0 in Omega.

The spheres alpha S_n all lie in B_alpha, have zero trace and nonzero
one-sided normal derivative. Their radii alpha a_n tend to zero, their
principal-curvature magnitudes equal 1/(alpha a_n), and the reach of
each individual round sphere equals alpha a_n. This proves the stated
failure of any uniform curvature/reach inference from those hypotheses.

### 7.1 Exactly what this example does and does not attack

It has one fixed field, one fixed real k, complete compact smooth walls,
and pointwise nonvanishing boundary derivative. Analyticity is interior
analyticity on a common punctured domain, with no uniform analytic
neighbourhood across the accumulating holes. The ambient domain itself
has a nonsmooth accumulation point. These facts do not contradict the
claimed regularity of any individual wall.

The field is not asserted to solve Helmholtz in the full exterior of
any one individual ball: the other holes are excluded from its domain,
as is the region outside the enclosing ball. It has no prescribed
incident wave or outgoing radiation condition. Taking two of these
spheres as sound-soft obstacles does not establish their physical
far-field equality. Thus this is an exact counterexample only to the
intermediate analytic-wall compactness heuristic under its stated weak
assumptions. A compactness theorem using the complete physical exterior
and fixed far-field information remains logically possible and open in
this package.

## 8. Why a global analytic extension is not a missing free shortcut

Here is the opposite check. Suppose the total-field germ
U_F=exp(ik d·x)+s_F on r>R extends as a single-valued Helmholtz solution
W to a neighbourhood of closure(B_R), with agreement on a nonempty
outer annulus. Gluing gives an entire Helmholtz solution on R^3. Its
difference v=W-exp(ik d·x) is entire and is outgoing outside B_R.

An entire outgoing homogeneous Helmholtz solution is zero. One direct
proof projects onto each spherical harmonic: regularity at the origin
forces its radial coefficient to be a multiple of j_l(kr), while
radiation outside the ball forces a multiple of h_l^(1)(kr). The
Wronskian of these independent radial solutions is nonzero for r>0,
so the only coefficient satisfying both is zero. Completeness then
gives v=0 everywhere. Equivalently this is the standard no-source
outgoing uniqueness statement.

For any physical realizing obstacle, Rellich identifies s_D with this
zero field near infinity, and unique continuation on the connected G_D
identifies it with zero everywhere there. The total trace would be the
nonvanishing plane wave, contrary to the nonempty sound-soft boundary.
Thus this full-ball extension assumption is impossible for the present
physical data, even before one tries to count nodal components.

For a more modest analytic-set argument one would need to establish a
common single-valued continuation on an appropriate neighbourhood of
all candidate walls, together with control near its singular boundary.
Equality of two physical fields follows automatically only in the
unbounded component of their common exterior. Extending equality to
all bounded common-exterior components, or across a competitor's wall,
requires an additional argument. Nor does a C-infinity zero Dirichlet
wall alone make the exterior solution analytic through that wall with
a uniform neighbourhood. We assume none of these missing statements.

## 9. Exact endpoint and first open arrows

Proved here: a full-data finite outer radius for every competitor,
complete coefficient convergence and a verifiable tail criterion,
the maximum-point/component argument, a uniform volume gap for nested
competitors and a finite chain bound, the precise filled-difference
version for nonnested pairs, and the exact auxiliary PDE
limitations of the proposed analytic compactness shortcut.

With the separate local theorem, a hypothetical infinite fibre can
neither escape to infinity nor accumulate at an admissible geometric
limit, and cannot contain arbitrarily long nested chains. The remaining
finiteness arrow is to exclude an infinite family of nonnested obstacles
whose geometry degenerates within the same bounded ball. This package
does not establish the needed data-dependent reach/regularity estimate,
does not construct a physical degenerating fibre, and does not assert
that such an estimate is impossible.

Even compactness and hence finiteness would not by themselves prove
global uniqueness; exclusion of a separated two-point fibre is another
necessary step. The exact-data enclosure is an unconditional necessary
structure for the original class, not a solution of its inverse problem.

Run_id: 20260908T152614Z_b019ac02b378. Statement: Fix k>0 and d in S2. Let D be a nonempty bounded one-sided C-infinity open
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

Additional corollary, also to be checked with its complete appended proof:
Under exactly the physical assumptions of section 1, suppose there is a
nonempty bounded open Omega contained wholly in G, invariant under rotations
about some axis a+R e, with U|Omega in H^1_0(Omega). Then e is parallel to d;
D and U are invariant under rotations about that same axis; and the
axisymmetric Dirichlet eigenspace of Omega at k^2 has complex dimension at
least two. Neither Omega nor D nor either boundary is assumed connected.. Proof:
# Finite azimuthal content and the complete physical zero boundary

FROZEN COMPLETE AUTHOR CANDIDATE. Original Goal unresolved.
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


For clarity, the compact-sphere representation also gives an elementary
derivation of the analytic far-field facts used here. If S_B(a) encloses D,
the outgoing field outside it is the difference of the double and single
layer potentials with its smooth Cauchy data on that sphere. With radial
outward sphere normal, their kernel is Phi_k(x,y)=exp(ik|x-y|)/(4pi|x-y|).
For x=a+r omega and y on this fixed sphere, the leading term is
exp(ikr) exp(-ik omega dot (y-a))/(4pi r). The normal derivative contributes
the factor -ik omega dot nu_y. Taylor expansion of the distance is uniform
in y and omega and under any fixed angular derivative, so the remainder is
O(r^-2). Integrating gives the asserted far expansion. The integral formula
for its coefficient is analytic in omega, since its exponential and linear
factors are entire and the integration set is compact. Projection by a circle
integral preserves these facts. These statements concern the enclosing
sphere, not the analyticity of the physical obstacle boundary.

The Rellich step may equivalently be obtained by expanding any outgoing
solution outside a sphere in spherical harmonics: its radial coefficients
are multiples of spherical Hankel functions. Their asymptotics identify
each coefficient with the corresponding harmonic coefficient of the far
field. Zero far field therefore makes every coefficient zero, and local
analyticity continues this zero on the connected exterior. Homogeneous
physical exterior Dirichlet uniqueness follows by Green's identity between
the smooth obstacle and a large sphere: its imaginary boundary flux equals
zero, while its outgoing limit is k times the squared L2 far-field norm.
Rellich then applies. Finite many smooth boundary components cause no change.

Primary source checked directly: David Colton, Inverse Acoustic and
Electromagnetic Scattering Theory, MSRI Publications 47 (2003),
https://library.slmath.org/books/Book47/files/colton.pdf,
representation (2-5), far-field expansion (2-7), analyticity on printed p.72,
and Theorem 3.1 on printed p.80 (PDF p.14). No inverse uniqueness theorem
with multiple incidence or restricted obstacle geometry is imported.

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


## 8. Additional complete corollary: rotational nodal domains

Under exactly the physical assumptions of section 1, suppose there is a
nonempty bounded open Omega contained wholly in G, invariant under rotations
about some axis a+R e, with U|Omega in H^1_0(Omega). Then e is parallel to d;
D and U are invariant under rotations about that same axis; and the
axisymmetric Dirichlet eigenspace of Omega at k^2 has complex dimension at
least two. Neither Omega nor D nor either boundary is assumed connected.

Proof. The complete appendix below proves finite dimensionality of the
Dirichlet eigenspace for any such bounded open Omega, its finite circle
character spectrum, and continuation of the annihilating polynomial P(X)U=0
from Omega to G. It also proves that a nonparallel axis contradicts the
polynomial growth of P(X)p and O(1/r) decay of P(X)u^s. Thus the axis is
parallel; replacing e by -e does not change its rotations. The appendix's
global polynomial projectors show that U has finite azimuthal content
outside a ball and therefore so does its centered far field. Sections 1-7
now imply that D and U are invariant about this same axis. Finally the
appendix's m=0 argument proves dimension at least two: if this real
Dirichlet eigenspace were one-dimensional, U would have a constant phase
on Omega, hence throughout connected G, which contradicts the incident
plane phase along a ray. This uses the complete proof below, not a previous
verification verdict. It does not exclude arbitrary nonrotational nodal
domains or establish original unrestricted uniqueness.

## 9. Exact scope and verification boundary

Both the finite-content hypothesis in the main theorem and the rotational
nodal-domain hypothesis in the corollary remain explicit. Nothing asserts
that arbitrary original physical far fields have finite azimuthal content.
The full original problem is unresolved. No numerical input is a premise.
The appendix is reproduced with its historical status labels unchanged;
its mathematics, not those labels, is supplied for independent checking.

# Appendix: complete rotational-domain proof

# Physical closed-node obstruction from a local rotational eigenspace

RH_MODE: AUDIT_RH. This is a complete scoped author-side proof, with an independent child reconstruction of its representation and radiation steps. No fresh native verifier was called by this worker. The physical assumptions and incident normalization of the original A problem are retained.

## 1. Statement

Fix k>0 and d in S^2, and put p(x)=exp(ik d dot x). Let D be a bounded C-infinity one-sided open obstacle with connected exterior G=R^3\closure(D). Let U=p+u^s be its physical sound-soft total field, where u^s is outgoing. The argument only uses the exterior PDE, connectedness, and this incident/outgoing decomposition.

Let Omega be a nonempty bounded open subset of G that is invariant under every rotation about the axis

    A={a+t e:t in R},       e in S^2.

Assume U restricted to Omega belongs to H^1_0(Omega). In the usual application with smooth boundary and closure(Omega) contained in G, vanishing of U on the whole boundary supplies this condition. The H^1_0 condition is the actual hypothesis used; no boundary regularity of Omega is needed in the proof.

Let E be the complex Dirichlet eigenspace at eigenvalue k^2:

    E={v in H^1_0(Omega):
          integral grad v dot conjugate(grad psi)
             =k^2 integral v conjugate(psi)
          for all psi in H^1_0(Omega)}.

For m in Z, let E_m be its rotational character subspace, with convention

    v(a+R_t(x-a))=exp(imt) v(x).

Then the following necessary conditions hold:

1. The axis is parallel or antiparallel to d.
2. The axisymmetric subspace satisfies dim_C E_0>=2.
3. More generally, every azimuthal subspace in which the restriction U|Omega has a nonzero component has complex dimension at least two.

In particular, if e is not parallel to d, no such Omega exists. If e is parallel to d, it is already enough to assume dim_C E_0<=1 to obtain impossibility; no simplicity assumption on the other m subspaces is needed. The initially proposed assumption dim_C E_m<=1 for every m is therefore more restrictive than necessary.

The standard plus/minus m doublet consists of two different character subspaces. A one-dimensional E_m and one-dimensional E_-m do not provide the required two-dimensional meridional space within either character.

These are obstructions to a bounded rotationally invariant zero-boundary domain wholly in the physical exterior. They do not prove obstacle uniqueness or exclude arbitrary nonrotational closed nodal domains.

## 2. A finite rotational spectrum inside Omega

The eigenspace E is finite dimensional. Indeed, zero extension places H^1_0(Omega) isometrically in H^1_0 of a containing ball. Its embedding into L^2 is compact. Every v in E satisfies

    ||grad v||_L2^2=k^2 ||v||_L2^2.

An infinite L^2-orthonormal sequence in E would be bounded in H^1_0 of that ball and would have an L^2-convergent subsequence, a contradiction.

The pullbacks

    T_t v(x)=v(a+R_t(x-a))

preserve H^1_0(Omega), its Dirichlet form, and E. They form a strongly continuous unitary representation of the circle on the finite-dimensional space E. Commuting unitary matrices are simultaneously diagonalizable; on each common line their continuous, 2pi-periodic scalar character is exp(imt) for an integer m. Thus

    E=direct sum_(m in M) E_m

for a finite set M of integers. The sign convention agrees with

    L=(e cross (x-a)) dot grad,

since d/dt at t=0 of T_t is L.

The restriction U|Omega is a nonzero element of E. It solves the weak eigenvalue equation by its exterior Helmholtz equation and the assumed H^1_0 membership. It cannot vanish on all of the nonempty open Omega: analyticity and connectedness of G would force U=0 in G, contradicting |p|=1 and u^s=O(1/|x|) near infinity.

Interior regularity identifies the finite-dimensional generator with the classical differential operator L. Therefore the nonzero monic polynomial

    P(z)=product_(m in M) (z-im)                            (2.1)

satisfies P(L)U=0 on Omega.

The rotational Killing field commutes with the Laplacian:

    [Delta,L]=0.

Consequently P(L)U solves the Helmholtz equation on all of G. Unique continuation gives

    P(L)U=0 throughout G.                                 (2.2)

Only Omega was required to be rotation invariant. Applying a local differential operator and then unique continuation in G does not require the full physical exterior G to be invariant under rotations.

## 3. Rotation derivatives preserve radiation and O(1/r) decay

For every fixed polynomial Q, Q(L)u^s is outgoing and uniformly O(1/|x|) at infinity. Here the axis may be offset by a, and no differentiation of an unspecified asymptotic remainder is needed.

Choose a sphere S_B(a) enclosing closure(D). The field and its normal derivative are smooth there. Outside this sphere the outgoing representation is

    u^s(x)=integral_(S_B(a))
        [u^s(y) partial_(nu_y) Phi_k(x,y)
              -Phi_k(x,y) partial_nu u^s(y)] dS_y,

where Phi_k(x,y)=exp(ik|x-y|)/(4pi|x-y|), and nu_y points radially outward from B_B(a).

Both kernels are invariant under simultaneous rotations of x and y about A; for the normal-derivative kernel this uses the covariance of the sphere's normal. Hence

    L_x K(x,y)=-L_y K(x,y).

On S_B(a), L_y is tangential and has zero surface divergence. Integration by parts transfers every factor L_x onto the fixed smooth density. Repeating yields a representation for L^n u^s with the same two kernels and densities L_y^n u^s and L_y^n(partial_nu u^s).

If r=|x-a|>=2B, those kernels are bounded by constants times

    1/(r-B),       k/(r-B)+1/(r-B)^2,

respectively. Integration against each fixed smooth density proves L^n u^s=O(1/r), uniformly in direction. The resulting compact-source layer potentials are outgoing and have the usual smooth far-field expansion. Finite linear combinations prove the claim for Q(L)u^s.

## 4. Nonparallel axes contradict the incident plane wave

Write y=x-a and

    b(y)=(e cross y) dot d=(d cross e) dot y.

If L^n p=p Q_n, then

    Q_0=1,
    Q_(n+1)=L Q_n+ik b Q_n.

The operator L preserves polynomial degree in y, while multiplication by b raises it by one. If e cross d is nonzero, Q_n has degree n and top homogeneous term (ik)^n b^n.

For a nonzero polynomial P of degree N with leading coefficient c_N,

    P(L)p=p Q,

where Q has top homogeneous term c_N(ik)^N b^N. Choose omega=(d cross e)/|d cross e| and x=a+t omega. Then b=t|d cross e| and Q grows as a nonzero constant times t^N. In fact p is constant on this ray because d dot omega=0.

But (2.2) and section 3 give

    P(L)p=-P(L)u^s=O(1/t),

a contradiction. A nonzero constant P would give the same contradiction with a nonzero constant left-hand modulus. Thus the axis must be parallel or antiparallel to d.

## 5. Global polynomial projectors for the parallel axis

Suppose now e is parallel to d. Then Lp=0, independently of the position a. Enlarge the finite weight set M to M'=M union {0}, if necessary, and define its Lagrange polynomials

    Q_m(z)=product_(n in M', n!=m) (z-in)/(im-in).

They satisfy Q_m(in)=1 if n=m and zero otherwise, and sum_m Q_m(z)=1 as a polynomial identity. Define on all of G

    U_m=Q_m(L)U.

On Omega this is exactly the m-character component of U|Omega. Since the polynomial operator commutes with the Helmholtz operator, U_m solves that equation on G. Also (L-im)U_m=0 on Omega and hence, by unique continuation,

    (L-im)U_m=0 on G.                                     (5.1)

The identity sum_m U_m=U holds globally. If an m-character component is absent on Omega, U_m=0 throughout G by unique continuation.

Since Q_0(0)=1 and Q_m(0)=0 for m!=0, section 3 gives

    U_0=p+an outgoing O(1/r) field,                        (5.2)
    U_m=an outgoing O(1/r) field for m!=0.                 (5.3)

These global components need not satisfy sound-soft data on the original obstacle boundary. No such assertion is used. Their global PDE, radiation properties, and local eigenspace restrictions are sufficient.

In particular U_0 cannot be zero. Thus its restriction to Omega is a nonzero member of E_0, and E_0 has positive dimension.

## 6. The stronger m=0 multiplicity obstruction

If dim_C E_0=1, it has a real generator f_0. Complex conjugation preserves E_0, and the real or imaginary part of a nonzero generator supplies such a nonzero real eigenfunction. Consequently

    U_0=c f_0 on Omega

for a nonzero complex c. Let beta=arg c. The real Helmholtz solution Im(exp(-i beta)U_0) vanishes on the nonempty open Omega. Unique continuation gives

    Im(exp(-i beta)U_0)=0 throughout G.                    (6.1)

At points x=t_n d with

    k t_n=beta+pi/2+2pi n,

chosen positive and tending to infinity, (5.2) instead gives

    Im(exp(-i beta)U_0(t_n d))=1+O(1/t_n).

This contradicts (6.1). Dimension zero was already excluded in section 5, so

    dim_C E_0>=2.

This proves the proposed parallel-axis exclusion under the weaker hypothesis dim_C E_0<=1. The gauge argument for nonzero m is not needed for this strongest immediate conclusion.

## 7. The nonzero-m gauge argument also works

We give the additional assertion for every active nonzero character, including the topology and phase issues.

### 7.1 Simple character spaces have real meridional generators

Choose a meridional plane through A and let S be reflection in that plane. Rotational invariance of Omega implies S(Omega)=Omega: in cylindrical coordinates membership depends only on rho and z. The antilinear involution

    Jv(x)=conjugate(v(Sx))

preserves E_m, since S R_t=R_-t S. If dim_C E_m=1, a change of phase makes a nonzero generator psi_m fixed by J.

For rho>0, rotational covariance writes this generator as

    psi_m(rho,phi,z)=exp(im phi) f_m(rho,z).

At phi=0, J psi_m=psi_m shows that f_m is real. Thus the extra assumption in the proposed argument that a simple meridional eigenspace admit a real meridional eigenfunction is automatic for this rotationally invariant Dirichlet problem.

### 7.2 The punctured physical exterior is connected

The set G\A is connected. One elementary proof uses a finite overlapping-ball chain inside G joining any two points off A. A ball minus a line is path connected: choose an intermediate point avoiding the two planes spanned by A and each endpoint, so that the two joining segments avoid A. Consecutive ball intersections are open and contain points off A. These paths concatenate to a path in G\A.

Thus no pairwise obstacle connectivity or rotational invariance of G is being assumed.

### 7.3 The integer gauge is single-valued and has a real equation

Take orthonormal coordinates transverse to A, so rho=(x_1^2+x_2^2)^(1/2). Although a real angle phi has no global single-valued branch, exp(-im phi) does: for integer m it is a power of (x_1-i x_2)/rho, or its conjugate for negative m. Define

    g=exp(-im phi) U_m on G\A.

This is a globally defined smooth function. Equation (5.1) gives Lg=0. Local differentiation, independent of the choice of angle branch, gives

    (Delta+k^2-m^2/rho^2)g=0.                             (7.1)

Indeed the angular cross term is 2im Lg/rho^2 and vanishes. All coefficients in (7.1) are real analytic on G\A.

If E_m is one dimensional and the component is nonzero, section 7.1 gives g=c f_m on Omega\A for a nonzero c and real f_m. Therefore Im(g/c) solves the real equation (7.1) and vanishes on a nonempty open set. Unique continuation on the connected G\A makes g/c real everywhere there.

There is also a direct way to avoid any concern about the coefficient singularity on the removed axis. U_m is real analytic on G, and the integer gauge factor is real analytic on G\A. Hence Im(g/c) is a globally defined real-analytic function on that connected open set. Its vanishing on a nonempty open subset gives the same conclusion by the real-analytic identity theorem. No continuation across A is required.

This continuation is a statement about the globally defined gauge. It does not assume that one can rotate every point of G through a full orbit inside G.

### 7.4 Fixed meridional phase is incompatible with a nonzero outgoing mode

For m!=0, U_m is outgoing by (5.3). On every sufficiently large sphere S_r(a) contained in G, write

    U_m=c exp(im phi) h,

where h=g/c is real. Along radial rays from a, phi is independent of r. Thus, away from the two axis points,

    Im(conjugate(U_m) partial_r U_m)
       =|c|^2 Im(h partial_r h)=0.

The actual U_m is smooth at those axis points, so the same flux identity holds by continuity there and after integration over the sphere. For an outgoing Helmholtz field with far field F_m normalized by exp(ikr)/r, its large-sphere flux tends to

    k integral_(S^2) |F_m|^2.

The flux is zero, so F_m=0. Rellich's theorem makes U_m zero outside a large sphere, and unique continuation on connected G makes U_m=0 throughout G. This contradicts an active component.

Therefore every active nonzero character subspace must also have complex dimension at least two. More precisely, the actual meridional real and imaginary parts cannot be real-linearly dependent, whether or not the whole eigenspace is simple.

## 8. Consequences and exact limits of the conclusion

A spherical nodal ball whose interior lies in G is impossible without any eigenspace-simplicity condition: the ball is invariant under rotations about every axis through its center, so choose one not parallel to d and apply section 4. The same argument applies to a concentric spherical annular nodal domain wholly contained in G and with H^1_0 total field.

Accordingly, a radial-resonance nodal sphere in a leading cavity model cannot persist as an exact spherical closed zero surface bounding an exterior nodal ball for the true physical plane-wave field. This is an exact obstruction, not a perturbation-size estimate.

It is essential that the entire candidate nodal domain Omega lie in G. A zero sphere lying as a surface in G while surrounding part of the original obstacle does not automatically supply such a ball; that case is not covered by the nodal-ball conclusion without a separately verified rotational nodal domain in G.

For a rotational shape with its axis parallel to the incident direction, a prospective construction must arrange at least a two-dimensional m=0 meridional eigenspace at the exact same k^2. The usual degeneracy between m and -m is insufficient, and multiplicity confined to nonzero m does not repair the forced m=0 component. These necessary multiplicities are not sufficient conditions for physical realization.

The proof supplies no obstruction for a general nonrotational nodal domain. It also supplies no second physical obstacle and no original equal-far-field counterexample. It only removes the stated symmetric closed-node mechanisms.

## 9. Dependencies, checks, and first remaining arrow

The analytic foundations are compact Sobolev embedding for H^1_0 of a bounded domain by zero extension, the finite-dimensional unitary representation of the circle, interior Helmholtz regularity and unique continuation, outgoing Green representation on a sphere, the outgoing flux identity, and Rellich's theorem. The domain geometry, finite polynomial projection, offset-axis radiation estimate, integer gauge, and connectedness after deleting the axis are proved above.

No numerical approximation, installation, paid API, native verifier call, or B activity was used. No smoothness or finite-cell hypothesis was imposed on Omega beyond the exact H^1_0 condition.

There is no identified gap in this scoped obstruction proof. The first open realization arrow remaining is the existence of a nonrotational, or suitably meridionally multiple parallel-axis, closed zero-boundary domain inside a physical exterior. This document neither establishes nor refutes that arrow.


Use AGENTS.md to verify the above proof for the statement.
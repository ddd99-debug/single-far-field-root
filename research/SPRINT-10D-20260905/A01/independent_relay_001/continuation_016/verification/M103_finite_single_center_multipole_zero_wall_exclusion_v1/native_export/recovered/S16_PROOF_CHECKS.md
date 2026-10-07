# Complete independent proof checks for the finite-multipole theorem

AUTHOR CROSS-CHECK. This is an independent reconstruction of the stated
finite ansatz exclusion, not a native/fresh-verifier verdict and not a
global obstacle uniqueness result. Every multipole sum below is finite.

## 1. Exact amplitude, including arbitrary complex coefficients

Let r=|x|>0, q=x_1^2+x_2^2+x_3^2, and let H_lm be the homogeneous
harmonic polynomial whose restriction to the unit sphere is Y_lm.
The polynomials H_lm and all multipole coefficients may be complex.
Homogeneity gives Y_lm(x/r)=r^(-l)H_lm(x); no real basis is required.

Here is an independent check of the finite spherical-Hankel formula.
The elementary base functions are
  h_0(z)=-i exp(iz)/z,
  h_1(z)=-exp(iz)/z-i exp(iz)/z^2.
They follow by combining j_0=sin(z)/z, y_0=-cos(z)/z and
j_1=sin(z)/z^2-cos(z)/z, y_1=-cos(z)/z^2-sin(z)/z.
The spherical recurrence is h_(l+1)=(2l+1)h_l/z-h_(l-1).
Set
  C(l,j)=(l+j)!/[2^j j!(l-j)!], 0<=j<=l,
and set C(l,j)=0 outside that range. The formula to prove is
  h_l(z)=exp(iz)sum_(j=0..l)i^(j-l-1) C(l,j)z^(-j-1).
It holds at l=0,1. The recurrence is equivalent coefficient by
coefficient to
  C(l+1,j)=(2l+1)C(l,j-1)+C(l-1,j).
For the interior indices, factor
(l+j-1)!/[2^j j!(l-j+1)!] from the right side. The residual factor is
  2j(2l+1)+(l-j+1)(l-j)=(l+j+1)(l+j),
which gives the left side. The endpoint indices j=0,l,l+1 follow
from the same factorial formula with the absent terms set to zero.
Thus the identity is exact for every finite degree. This uses the
usual elementary recurrence/base characterization of spherical
Hankel functions, not a large-radius asymptotic or an external
complex-order assertion.

Consequently the entire finite outgoing sum is exp(ikr)A(x,r),
where A is a finite sum of
  constant * H_lm(x) r^(-l-j-1).
The constants include arbitrary a_lm, powers of i and fixed k>0.
With N=2L+1>=1, A=B(x,r)/r^N for a complex polynomial B.
Uniformly for real unit omega,
  A(t omega,t)=O(t^(-1)),
since its jth radial term has degree t^(-j-1).
Finiteness is used here: all harmonic polynomials are bounded on
the sphere, and finitely many coefficient bounds can be summed.
There is no claim uniform as L or the coefficients vary.

## 2. Real elimination cannot collapse to the zero polynomial

For polynomial coefficients let # mean complex conjugation; leave the
indeterminates x,r unchanged. For real x,r it agrees with conjugation
of values. The product BB# has real coefficients because applying #
leaves the whole product unchanged. Hence
  F(x,r)=B(x,r)B#(x,r)-r^(2N)
is real. Divide by the monic polynomial r^2-q to obtain the unique
remainder U(x)+rV(x), with U,V real polynomials.

This remainder is nonzero. Otherwise substitution r=t, x=t omega
on every physical positive-radius point would give
  |A(t omega,t)|^2=1.
It contradicts the uniform decay just proved as t tends to infinity.
This argument does not assume that the modulus constraint is
automatically nontrivial for an arbitrary algebraic amplitude.

The polynomial q is irreducible in R[x_1,x_2,x_3]. Any nontrivial
factorization of its degree-two homogeneous expression would consist
of two homogeneous real linear forms. To justify homogeneity, the
lowest and highest nonzero homogeneous degrees in each factor add
under multiplication, since the homogeneous polynomial ring is an
integral domain. Their sums both equal two, forcing each factor to
have a single homogeneous degree. A product of two linear forms
has associated symmetric matrix (ab^T+ba^T)/2, with rank at most
two; q has the rank-three identity matrix. This is impossible.

Unique factorization now makes q nonsquare in the fraction field
R(x). Indeed a rational square has even exponent at every irreducible
polynomial, including q. Thus
  P_0=U^2-qV^2
is a nonzero real polynomial: if V=0 its vanishing forces U=0;
if V!=0 it would make q=(U/V)^2. This also checks the possible
negative-radius sheet. The norm of a nonzero quadratic-field
element cannot vanish; no elimination component is being assumed
away.

If the given total field vanishes at a real point, put
  f(x)=r-d.x.
The exact phase relation is
  exp(-ik f)=-A(x,r).
As f is real, |A|=1 there, so F and P_0 vanish there. If P_0 is
constant this already rules out any point. Otherwise replace it
by the product P of its distinct nonconstant real irreducible
factors. This square-free P has exactly the same real zero set
as P_0. All hypothetical surface points therefore lie in {P=0}.
Repeated factors, including any unnecessary power of q from
clearing radius denominators, have now been removed.

## 3. Dense regular points on an arbitrary smooth embedded surface

This step must not assume that the surface is semialgebraic or
appeal without proof to the dimension of an algebraic singular set.

Suppose a nonempty relatively open surface patch W lay in
P=0 and grad P=0. Write P=c product P_j with distinct irreducibles.
For each nonconstant P_j, vectors v with D_v P_j identically zero
form a proper linear subspace of R^3: all three coordinate
derivatives cannot vanish in characteristic zero. At one p in W,
choose a vector transverse to T_p M and outside the finite union
of these subspaces. The transverse vectors form a nonempty open
set, and a finite union of proper linear subspaces cannot cover
an open set. Use orthogonal coordinates (y_1,y_2,t) in that direction.

Each partial_t P_j is nonzero of strictly smaller total degree.
Modulo the prime polynomial P_j,
  partial_t P = c(partial_t P_j) product_(i!=j)P_i
is nonzero. Primality follows from irreducibility in the polynomial
unique factorization domain. Thus gcd(P,partial_t P)=1.

View these polynomials in K[t], K=R(y_1,y_2). Coprimeness persists
upon this localization. More explicitly, every P_j has positive
t-degree by construction and is primitive over R[y_1,y_2];
a common K[t] factor would clear to a common primitive polynomial
factor by Gauss's lemma, a contradiction. Factors depending only
on y cannot be hidden here, since partial_t P_j!=0.

The Euclidean algorithm over K yields bP+c partial_t P=1.
Clear the finitely many denominators to obtain polynomial B,C
and a NONZERO D(y_1,y_2) with
  BP+C partial_t P=D.
No division at a surface point is made in this final identity.
By the smooth inverse function theorem, transversality makes
a smaller patch of W a graph t=g(y) over a nonempty open plane set.
Substitution into the identity makes D vanish on that open set,
which is impossible for a nonzero polynomial. Restrict to a small
rectangle and apply the ordinary one-variable polynomial identity
in each coordinate to verify the last assertion.

It follows that regular points grad P!=0 are relatively dense.
They are also relatively open by continuity. This proves precisely
the density needed on the given arbitrary smooth surface.

## 4. The actual real patch and its local complexification

At a regular real point choose affine orthogonal coordinates
(s,t,z) with partial_z P!=0. The real analytic implicit function
theorem gives a unique analytic graph z=g(s,t) for the local
hypersurface. The given smooth surface coincides with an OPEN
part of that graph: P restricted to M has zero differential,
T_p M=ker dP by equal dimensions, and projection of M onto (s,t)
is a smooth local diffeomorphism. Its graph must be the unique
implicit graph, after shrinking the neighborhood. It is not
merely a thin subset of an algebraic hypersurface.

The holomorphic implicit theorem complexifies g on a small bidisc.
The physical radius at the base point is positive, so the equation
r^2=q has a unique local holomorphic square root agreeing with it,
with r nonzero on a still smaller bidisc. No global square-root
branch or passage through the origin is needed.

On the complex graph, f=r-d.x and A=B/r^N are holomorphic.
The original phase relation holds on a real open rectangle.
To extend it holomorphically, fix real t and use the identity
theorem in s, then fix complex s and use it in t. This proves
the identity on a bidisc. It does not incorrectly use an
arbitrary real set as a uniqueness set in two complex variables.

Suppose a real tangential derivative of f there were nonzero.
Some parameter derivative, say partial_s f, is nonzero. Freeze
t=t_0 at that real value. The polynomial P(s,t_0,z) is nonzero:
its z derivative at the selected point is nonzero. Thus g(s,t_0)
is algebraic over C(s). All affine ambient coordinates are algebraic
over that field; adjoining the radius adds at most a quadratic
extension. Hence both f and -A are algebraic over C(s) and
holomorphic as one-variable germs. This specialization has not
destroyed the algebraic relation, and all denominators remain
nonzero near the selected point.

## 5. Full local exponential/algebraic argument

Let F,G be one-variable holomorphic germs algebraic over C(s),
and suppose G=exp(cF), c!=0. Assume F is nonconstant.
It is transcendental over C: a constant-coefficient polynomial
relation would confine its continuous values to a finite set.
A nonzero polynomial R(s,F)=0 has positive degree in s, since
a relation of degree zero in s is just the excluded one over C.
When R is viewed as a polynomial in the abstract variable s
with coefficients in C(F), it remains nonzero: evaluation of
polynomial coefficients at the nonconstant F is injective.
Thus s is algebraic over C(F).

The field C(s,F) is finite over C(F). Since G is algebraic over
C(s), adjoining G gives another finite extension, so G is
algebraic over C(F). Clearing denominators gives a NONZERO
polynomial Q(w,z) with Q(F,G)=0. Its coefficients really are
polynomials in w, not arbitrary entire functions.

A nonconstant holomorphic representative has a point where its
derivative is nonzero. The holomorphic inverse function theorem
there makes its image contain an open set. The ENTIRE function
  H(w)=Q(w,exp(cw))
therefore vanishes on an open set and hence everywhere.
Write Q=sum_(j=0..J) q_j(w)z^j with q_J nonzero. If J=0,
H is a nonzero polynomial, contradiction. Otherwise put w=T/c,
T positive real, and divide by exp(JT):
  q_J(T/c)=-sum_(j<J)q_j(T/c)exp(-(J-j)T).
The right side tends to zero. The left side cannot tend to zero:
its nonzero leading coefficient is a nonzero constant times a
nonnegative integer power of T. This is a contradiction.

This proves that F must be constant. It uses no algebraic-curve
compactification or global continuation of either germ. In our
application c=-ik!=0, F=f and G=-A. It contradicts the nonzero
parameter derivative in Section 4. Consequently d(f|M)=0 at
every regular point.

## 6. Crossing singular points and multiple components

The ambient f=|x|-d.x is smooth away from the origin. In every
smooth surface chart its first derivatives are continuous.
They vanish on the dense regular-point set from Section 3,
so they vanish everywhere, including the algebraic singular
locus. This is stronger than merely being constant on dense
pieces, which would not be a sufficient continuity argument.

In a connected small coordinate ball, integrate the zero
derivative along straight coordinate segments to see that f
is constant. Hence it is locally constant on M and constant
on each connected component K. Components of a manifold are
open (each point has a connected coordinate neighborhood),
and connected components are always closed. Thus any chosen
nonempty component is itself a smooth boundaryless surface,
closed in compact M and therefore compact. No assumption that
all components have the same constant is used. Even the standard
additional fact that a compact manifold has finitely many
components is unnecessary.

## 7. The exact compact-paraboloid contradiction

Cauchy-Schwarz gives f>=0. If its value on K is zero, equality
forces x=td with t>0. A smooth embedded surface cannot be contained
in that ray, because the differential of its inclusion has rank
two, whereas a map into a line has rank at most one.

If its constant value is c>0, write x=y+zd with y perpendicular
to d. The equation |x|-z=c is equivalent to
  z=(|y|^2-c^2)/(2c).
There is no spurious branch from squaring: the right side gives
z+c=(|y|^2+c^2)/(2c)>0. Thus the whole phase level is a smooth
global graph over R^2.

The tangent plane of K is contained in that of the graph and
has the same dimension. Projection to y is consequently
invertible on each tangent plane. The inverse function theorem
on the boundaryless surface makes the nonempty image pi(K)
open in R^2. Compactness makes it compact and closed. Since
R^2 is connected, a nonempty open-and-closed subset is all of
R^2; but the latter is not compact. This contradiction excludes K.

This conclusion uses no orientation, convexity, topology of
the enclosed regions, or relationship between different
components. It proves the full stated theorem for arbitrary
complex finite multipole coefficients and arbitrary compact
smooth embedded boundaryless M disjoint from the center.

## 8. Scope of the corollary and translation

For a nonempty bounded smooth obstacle with the expansion center
strictly inside it, the boundary is compact, nonempty, smooth
and disjoint from that center. If the displayed u were its total
field, its Dirichlet condition would give exactly the forbidden M.
Connected exterior is not used in this DIRECT boundary theorem.

If one has specified a finite expansion only outside an enclosing
sphere, extending equality with the physical field down to the
boundary requires the usual connected-domain Helmholtz continuation.
That interpretation is distinct from the displayed theorem, which
states the formula for every x!=0. In the original connected-exterior
subclass that additional interpretation has the needed connectivity;
it was not needed for this direct proof.

For a center x_0 set x=x_0+y. The incident field is the nonzero
constant exp(ik d.x_0) times exp(ik d.y); division by that constant
only changes the arbitrary outgoing coefficients. A unit vector d
and k>0 remain unchanged. The theorem therefore has the claimed
translated version.

No assertion here concerns infinite multipole sums, several centers,
a changed incident field, or general equality of full far fields.


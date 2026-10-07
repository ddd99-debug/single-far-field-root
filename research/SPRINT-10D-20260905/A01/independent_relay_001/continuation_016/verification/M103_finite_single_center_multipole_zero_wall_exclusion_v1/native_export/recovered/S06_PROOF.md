# Complete author proof of Statement T

This is an AUTHOR_PROOF_CANDIDATE, not a fresh-verifier acceptance. All sums
below are finite. The original full physical uniqueness problem remains open
in this work.

## 1. Exact algebraic amplitude and a nonzero polynomial modulus constraint

Write q(x)=x_1^2+x_2^2+x_3^2 and r=sqrt(q(x))>0 on real x!=0. Every spherical
harmonic Y_lm is the restriction of a homogeneous harmonic polynomial H_lm
of degree l. Thus Y_lm(x/r)=H_lm(x)/r^l. No real-valued or special normalization
of the basis is required; all its constants are allowed to be complex.

The exact, not asymptotic, identity is

    h_l^(1)(z) = exp(iz) sum_{j=0}^l
                    i^(j-l-1) (l+j)!/[2^j j! (l-j)! z^(j+1)].             (1)

This follows from DLMF 10.49.1 and 10.49.6:
https://dlmf.nist.gov/10.49.E1 and https://dlmf.nist.gov/10.49.E6.
In particular the outgoing part of u is exp(ikr) A(x,r), where

    A(x,r) = sum_{l,m} sum_{j=0}^l
       a_lm i^(j-l-1) (l+j)! H_lm(x)
          /[2^j j! (l-j)! k^(j+1) r^(l+j+1)].                            (2)

Consequently A belongs to C[x_1,x_2,x_3,r,r^(-1)] subject to r^2=q(x).
There is a polynomial B(x,r) and an integer N>=1 with A=B/r^N; for example
N=2L+1 works, including L=0. Formula (2) also gives

    sup_{omega in S^2} |A(t omega,t)| = O(t^(-1)) as t -> +infinity,       (3)

because H_lm(t omega)=t^l H_lm(omega), each finite j-term is O(t^(-j-1)),
and every H_lm is bounded on S^2. Constants may depend on all fixed data.

Conjugating polynomial coefficients, while leaving x and r as indeterminates,
is denoted by #. For real x,r this agrees with numerical complex conjugation.
The polynomial

    F(x,r)=B(x,r) B#(x,r)-r^(2N)

has real coefficients. In the real ring with r^2=q reduce it uniquely to
U(x)+r V(x), where U,V are real polynomials. This reduced element is nonzero:
if it were zero, substitution r=t>0, x=t omega would give |A|^2=1 for every
t>0, contrary to (3).

The polynomial q is irreducible in R[x_1,x_2,x_3]. For completeness, a
factorization of this homogeneous quadratic into nonconstant polynomials
would be into homogeneous linear forms. A product of two linear forms has
symmetric matrix rank at most two, whereas q has rank three. Homogeneity of
the factors also follows by comparing lowest and highest homogeneous degrees
in their product. Since this polynomial ring is a unique factorization
domain, q is not a square in R(x_1,x_2,x_3): the exponent of the prime factor q
in a square of a rational function is even. Therefore

    P_0(x) = U(x)^2-q(x)V(x)^2                                      (4)

is a nonzero real polynomial. Indeed, if V!=0 and P_0=0, q=(U/V)^2; if V=0,
then P_0=0 forces U=0. Equivalently (4) is the norm under r -> -r of the
nonzero element F of the quadratic function field. This argument addresses
the possible spurious component from the negative-radius sheet directly.

If u=0 on M, division by exp(ikr) gives, on M,

    exp(-ik f(x)) = -A(x,r),       f(x)=r-d.x.                         (5)

Here f is real, so |A|=1. Hence F=0 and P_0=0 on M. If P_0 is a nonzero
constant there is already a contradiction. Otherwise let P be the product
of its distinct nonconstant real irreducible factors. It is a nonzero
square-free polynomial and has the same real zero set as P_0. In particular

    M is contained in {P=0}.                                          (6)

The square-free step is essential; keeping repeated factors would make their
gradients vanish artificially.

## 2. A smooth surface cannot have an open patch entirely in this singular locus

We prove the following elementary lemma without a stratification assumption.

LEMMA 1. If a C-infinity embedded surface M in R^3 is contained in the zero
set of a nonzero square-free real polynomial P, its points with grad P!=0
are relatively open and dense in M.

Proof. Openness is immediate. To prove density, suppose a nonempty relatively
open smooth surface patch W is contained in {P=0, grad P=0}. Factor
P=c product_{j=1}^J P_j into distinct nonconstant real irreducibles. For each
j the real vectors v satisfying D_v P_j=0 as a polynomial form a proper
linear subspace: this condition is linear in v, and all three coordinate
derivatives cannot vanish for a nonconstant polynomial in characteristic
zero. Choose p in W. There is a vector v transverse to T_p M and outside
the union of these finitely many proper linear subspaces. This is possible
because transversality is an open nonempty condition and a finite union of
proper linear subspaces has empty interior. Normalize v and use orthogonal
coordinates (y_1,y_2,t) with t-direction v.

For each j, D_v P_j is nonzero and has strictly smaller total degree than
P_j, so P_j does not divide D_v P_j. Reducing D_v P modulo P_j gives

    (D_v P_j) c product_{i!=j} P_i,

which is nonzero in the integral domain R[x]/(P_j). Here irreducible elements
are prime in the polynomial unique factorization domain. Thus no P_j divides
D_v P, and P and D_v P have no common nonconstant factor in R[x]. They
remain coprime when viewed as polynomials in t over K=R(y_1,y_2): Gauss's
lemma, or clearing denominators of a common primitive factor, proves this.
The choices D_v P_j!=0 ensure no factor P_j depends only on y_1,y_2, so P
has positive t-degree and the preceding argument has not hidden a factor
in the coefficient field.

The Euclidean algorithm in K[t] therefore supplies b,c in K[t] with
b P+c partial_t P=1. Clearing their finitely many coefficient denominators
produces B_1,C_1 in R[y_1,y_2,t] and a nonzero polynomial D(y_1,y_2) with

    B_1 P+C_1 partial_t P=D(y_1,y_2).                                  (7)

By transversality and the smooth inverse function theorem, a smaller patch
of W is the graph t=g(y_1,y_2) over a nonempty open set of R^2. Both terms
on the left of (7) vanish on that graph, so D vanishes on the whole open
base. A nonzero real polynomial cannot vanish on a nonempty open set (apply
the one-variable polynomial identity consecutively to a rectangle there).
This contradiction proves the lemma. QED.

At any regular point p of M, choose local orthogonal coordinates (s,t,z)
with partial_z P(p)!=0. The analytic implicit function theorem expresses
{P=0} locally as z=g(s,t), with g real analytic. The surface M coincides with
an open part of this graph near p, not merely with an arbitrary subset of it:
differentiating P|M=0 gives T_p M=ker dP, the projection onto (s,t) is a local
smooth diffeomorphism of M, and the unique implicit solution of P=0 identifies
its graph with g. After shrinking, this holds throughout the chosen patch.

The same polynomial implicit function theorem over C supplies a holomorphic
g(s,t) near the real point, satisfying the identical polynomial equation.
Moreover q(x(p))=r(p)^2>0, so the positive real radius extends uniquely to a
holomorphic square-root germ of q on this small complex graph. It is algebraic
and nonzero after another shrinking. No continuation through r=0 is being
assumed.

## 3. An elementary exponential/algebraic-germ lemma

LEMMA 2. Let f and g be holomorphic germs in one complex variable s, each
algebraic over C(s). If c is a nonzero complex number and g=exp(c f), then
f is constant.

Proof. Suppose f is not constant. It is transcendental over C itself: any
nonzero constant-coefficient polynomial vanishing at f would force the
continuous nonconstant germ to take values in a finite set. A nonzero
polynomial relation R(s,f)=0 exists by algebraicity over C(s), after clearing
denominators. R must have positive degree in s, since otherwise it would
give the excluded relation over C. When viewed as a polynomial in s with
coefficients in C(f), it is nonzero: evaluation from C[w] to C(f) is injective.
Thus s is algebraic over C(f). Since g is algebraic over C(s), transitivity
of finite algebraic extensions shows g is algebraic over C(f). Clearing
denominators gives a nonzero Q(w,z) in C[w,z] such that Q(f,g)=0.

To spell out the transitivity step, C(s,f) is finite over C(f), because it is
generated by the algebraic element s, and g satisfies over that field the
same polynomial it satisfies over C(s). The tower has finite degree.

Consequently Q(f,exp(c f))=0 as a germ. A nonconstant holomorphic function
has a point with nonzero derivative in every sufficiently small nonconstant
representative; otherwise its derivative vanishes identically and it is
constant. At that point the holomorphic inverse function theorem shows that
its image contains an open set. Therefore the entire function

    H(w)=Q(w,exp(c w))

vanishes on an open set and then on all of C by the identity theorem. Write
Q(w,z)=sum_{j=0}^J q_j(w) z^j with q_J a nonzero polynomial. If J=0 the
identity already contradicts q_0!=0. If J>=1, evaluate w=T/c, T real, and
divide H(T/c)=0 by exp(JT):

    q_J(T/c) = -sum_{j<J} q_j(T/c) exp(-(J-j)T).                         (8)

The right side tends to zero as T tends to +infinity. A nonzero polynomial
q_J(T/c) cannot tend to zero along this ray: its nonzero highest coefficient
gives growth of a nonnegative integer power of T, including a nonzero
constant when its degree is zero. This contradiction proves the lemma. QED.

Thus no compactification, global branch choice, logarithmic branch, pole
claim, or multivalued global exponential is needed. The initial compact-curve
argument is a valid alternative route but is not a premise of this proof.

## 4. The phase has zero tangential derivative on every regular patch

Use the graph and complex square-root germ of Section 2. Define f=r-d.x and
A by (2) on it. Both are holomorphic in the complex parameters (s,t), and
(5) holds for all real (s,t) in an open rectangle of the surface patch.
It follows that (5) holds holomorphically on a smaller complex bidisc:
first fix a real t and apply the one-variable identity theorem in s; next
fix a complex s and apply it in t. This explicit iterated argument is needed;
an arbitrary real subset would not be an identity set in two complex variables.

Suppose the tangential differential of f at a real point of this patch were
nonzero. At least one of partial_s f or partial_t f there is nonzero. Rename
the parameters if necessary and freeze t at that real value t_0. The germ
z=g(s,t_0) is algebraic over C(s), because it satisfies P(s,t_0,z)=0; this
specialized polynomial is nonzero since partial_z P at the point is nonzero.
The radius germ is algebraic over C(s,g), satisfying its quadratic equation,
and therefore algebraic over C(s). Every coordinate of x, and consequently
f and A, is algebraic over C(s). Formula (2) has only powers of the nonzero
radius in its denominator on the germ, so it remains holomorphic there.

Apply Lemma 2 to g_*= -A, c=-ik and this f. Equation (5) and k>0 give all its
hypotheses. It says f is constant on this one-variable germ, contradicting
the chosen nonzero derivative. Hence

    d(f|M)=0 at every point of M where grad P!=0.                        (9)

This argument only uses a single algebraic curve germ through a point, so
it neither assumes that the entire C-infinity boundary is algebraic nor
chooses one global complexification of it.

## 5. Passing through singular points and between local pieces

The ambient function f(x)=|x|-d.x is C-infinity on R^3 minus {0}. Its
restriction to M has a continuous tangential differential in every smooth
chart. Lemma 1 makes the set where (9) is proved dense in each chart; taking
limits shows d(f|M)=0 everywhere on M, including all points in the singular
locus of P.

In a small connected coordinate ball on M, zero derivative implies f is
constant by integrating along straight segments in the coordinate domain.
Thus f is locally constant on M and consequently constant on each connected
component K. This neither assumes finitely many algebraic strata nor asserts
that constants from unrelated components agree. Each component K is a closed
subset of compact M, hence compact, and is itself a nonempty smooth surface
without boundary. A component can be chosen since M is nonempty.

## 6. No compact closed surface lies in one phase level

By Cauchy-Schwarz, f(x)>=0. Let c be its constant value on the chosen K.
If c=0, equality in Cauchy-Schwarz gives x=t d with t>0 (x=0 is excluded).
The image of a two-dimensional embedded surface cannot lie in this line:
the differential of its inclusion would have rank at most one, contradicting
rank two. Thus c>0.

Write x=y+z d with y in d-perp, identified with R^2. The equation f=c is

    sqrt(|y|^2+z^2)-z=c,

which, without squaring ambiguity, is equivalent to

    z=(|y|^2-c^2)/(2c).                                                (10)

Indeed the latter implies z+c=(|y|^2+c^2)/(2c)>0 and hence the original
square-root equation. This is the whole smooth graph over R^2. At any point
of K its tangent space is the two-dimensional tangent space of this graph,
because the former is included in the latter and both have dimension two.
Projection pi(x)=y therefore has invertible derivative on T K. The inverse
function theorem implies pi(K) is a nonempty open subset of R^2. On the other
hand K is compact, so pi(K) is compact and thus closed. The connected plane
has no nonempty subset both open and compact: an open-and-closed nonempty
subset is the entire plane, which is not compact. This is the contradiction.

Statement T follows. The proof excludes even a single compact boundary
component and hence allows arbitrary disconnected obstacle or boundary
configurations in the stated admissible class. It does not use connected
exterior, so certainly does not replace that original condition by a stronger
one. It says nothing about an infinite multipole expansion, a multi-center
ansatz, or the equality of general full far fields. QED.

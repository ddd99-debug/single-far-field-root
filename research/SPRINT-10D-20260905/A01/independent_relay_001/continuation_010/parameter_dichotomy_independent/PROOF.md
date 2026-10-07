# Elementary proof and hostile checks

## 1. Conventions and exact analytic dependencies

We prove the full statement in STATEMENT.md, including arbitrary finite
index sets I_l. A nonnegative sequence with limsup zero converges to zero.
The l=0 coefficients, if present in an application, have no role in this
asymptotic assertion.

The proof uses only continuity of measure for increasing measurable sets,
countable subadditivity, the Cauchy residue formula, the maximum principle
and the identity theorem for holomorphic functions, and compactness of
closed bounded subsets of C. The required measure selection, interpolation
estimate and three-circles inequality are proved below. In particular no
unquoted assertion about polar sets or almost-everywhere limits of
subharmonic functions is needed. No external research theorem or earlier
verifier verdict is a premise.

For each compact K, (G) implies

    limsup_l M_l(K)^(1/l) <= A_K < infinity.                (1.1)

The values C_K,A_K,p_K need not be uniform as K varies.

## 2. A fixed positive-measure set with uniform decay

Choose a real x0 and r>0 such that the closed disc Bbar(x0,8r) lies in D
and E0=E intersect [x0-r,x0+r] has positive measure mu. Such a choice
exists: the real trace of D is covered by countably many intervals of
this form, each with its eight-times larger closed complex disc in D.
If the intersection of E with every interval in the cover had measure
zero, E would have measure zero. This also handles an unbounded E.
The chosen E0 has finite measure.

For t in E0 put

    b_l(t)=(max_j |a_(l,j)(t)|)^(1/l).

These functions are measurable (indeed continuous on the real trace of
D) and b_l(t)->0 for every t in E0. For positive integers s,L define

    E_(s,L)={t in E0: b_l(t)<=1/s for every l>=L}.

For fixed s these sets increase with L and their union is E0. Select
L_s so that |E0 minus E_(s,L_s)|<mu/2^(s+1). The measurable set

    F=intersection_{s>=1} E_(s,L_s)

has measure lambda>=mu/2>0, by countable subadditivity. On this one fixed
set F, b_l tends uniformly to zero: for each s and l>=L_s its supremum
is at most 1/s. Thus

    delta_l=sup_{t in F} b_l(t) -> 0,
    sup_F max_j |a_(l,j)| = delta_l^l.                    (2.1)

The suprema are finite, because F is contained in the compact interval
[x0-r,x0+r] and the index set is finite. No closedness or nonempty
interior of E or F was used. The thresholds L_s can depend arbitrarily
on s; no convergence rate is assumed.

## 3. An explicit interpolation estimate on a measurable real set

Let F subset [x0-r,x0+r] be any measurable set of measure lambda>0, and
let f be holomorphic on a neighborhood of Bbar(x0,8r). Put

    B=max(1,16 e r/lambda),       q=2/7.

For every integer n>=1, we claim

    sup_{Bbar(x0,r)} |f|
       <= B^n sup_F |f| + (8/7) q^n sup_{Bbar(x0,8r)}|f|. (3.1)

To choose interpolation nodes, put d=lambda/(2n). After j<n nodes have
been chosen, the union of their open real intervals of radius d has
measure at most 2dj=j lambda/n<lambda. A further point of F remains
outside this union. Induction gives n distinct nodes separated by at
least d. List them increasingly as x1<...<xn. Then

    |xi-xj| >= d |i-j|.

Let omega(z)=product_{j=1}^n (z-xj), and let P be the Lagrange
interpolation polynomial at these nodes. For |z-x0|<=r and n>=2,

    sum_{j=1}^n |product_{i!=j}(z-xi)/(xj-xi)|
      <= (2r/d)^(n-1) sum_{j=1}^n 1/[(j-1)!(n-j)!]
       = (8rn/lambda)^(n-1)/(n-1)!
      <= (16 e r/lambda)^(n-1)
      <= B^n.                                             (3.2)

Here the factorial lower bound (n-1)!>=((n-1)/e)^(n-1) and
n/(n-1)<=2 suffice. For n=1 the sum is exactly one, so the same final
bound holds. Consequently |P(z)|<=B^n sup_F|f|.

On the circle |zeta-x0|=8r, the Cauchy residue formula gives

    f(z)-P(z)
      = omega(z)/(2 pi i)
          integral f(zeta)/[omega(zeta)(zeta-z)] d zeta.   (3.3)

For z equal to a node, the identity follows by continuity; otherwise
the residues at z and the nodes give it directly. On this circle

    |omega(z)| <= (2r)^n,
    |omega(zeta)| >= (7r)^n,
    |zeta-z| >= 7r.

Its length is 16 pi r. Thus the absolute value of (3.3) is at most
(8/7)(2/7)^n sup_{Bbar(x0,8r)}|f|. This proves (3.1).

This bound is uniform over f and requires no degree bound on f. The
nodes may vary with n, but depend only on F and n, not on f or its
coefficient index j. Their possibly irregular placement within F is
fully controlled by (3.2).

## 4. Decay on the first complex disc

Use the fixed F obtained in section 2. Apply (3.1) to every a_(l,j),
with the same nodes. The uniform growth assumption on Bbar(x0,8r)
gives constants C,A,p such that, for all n>=1,

    M_l(Bbar(x0,r))
       <= B^n delta_l^l + (8/7) q^n C A^l (1+l)^p.        (4.1)

Fix an arbitrary real alpha>0 and set n_l=ceil(alpha l). Since
n_l/l->alpha, taking l-th roots in (4.1) yields

    limsup_l M_l(Bbar(x0,r))^(1/l) <= A q^alpha.           (4.2)

Indeed the l-th root of the first summand is B^(n_l/l) delta_l->0.
The l-th root of the second tends to A q^alpha; its constant and
polynomial factors have l-th roots tending to one. The root of a sum
is bounded by 2^(1/l) times the larger root. All these assertions remain
valid if some summands are zero.

The same left side in (4.2) is bounded in this way for EVERY fixed
alpha>0. Since 0<q<1, taking alpha to infinity after the limsup gives

    lim_l M_l(Bbar(x0,r))^(1/l)=0.                        (4.3)

There is no exchange of an l-dependent alpha limit here. Constants from
(G) are fixed on Bbar(x0,8r) throughout. No parameter-uniform rate beyond
(2.1) has been assumed.

## 5. Three-circles propagation and connectedness

We first record the precise scalar inequality. If f is holomorphic on
a neighborhood of Bbar(y,R2), and 0<R0<R1<R2, then

    M_f(R1) <= M_f(R0)^theta M_f(R2)^(1-theta),
    theta=log(R2/R1)/log(R2/R0) in (0,1),                 (5.1)

where M_f(R)=sup_{|z-y|<=R}|f(z)|. If M_f(R0)=0, the identity theorem
gives f=0 on the entire connected domain, so the inequality is trivial.
Otherwise log|f| is bounded above on the two circles by the harmonic
function which interpolates log M_f(R0) and log M_f(R2) linearly in
log|z-y|. The maximum principle on the annulus gives that upper bound
inside. At zeros of f, log|f| tends to minus infinity, which cannot
cause a positive interior maximum. Taking the maximum on the middle
circle and using the disc maximum principle proves (5.1).

Applied separately to each coefficient and then maximized, (5.1) gives

    M_l(Bbar(y,R1))
       <= M_l(Bbar(y,R0))^theta
          M_l(Bbar(y,R2))^(1-theta).                      (5.2)

This does not multiply the bound by the number of coefficient indices.

Let P be the set of points y in D for which some closed disc centered
at y, contained in D, satisfies uniform root decay (U). Section 4 shows
that P is nonempty. It is open: every point inside such a disc has a
smaller closed disc contained in it and hence inherits (U).

It is also relatively closed in D. If x belongs to its closure in D,
choose R>0 such that Bbar(x,3R) is contained in D, and choose y in P
with |x-y|<R/4. There exists 0<r0<R/4 such that (U) holds on
Bbar(y,r0). The closed disc Bbar(y,2R) is contained in Bbar(x,3R).
Use (5.2) with radii r0,R,2R. Its inner l-th root tends to zero and
its outer l-th root is bounded by (1.1). The positive fixed exponent
theta therefore gives root decay on Bbar(y,R). This disc contains a
neighborhood of x, so x belongs to P.

Since D is connected, the nonempty relatively open and closed set P
is all of D. Each point of a compact K contained in D has one of these
local discs, and finitely many of their interiors cover K. The maximum
of the finitely many disc bounds gives (U) on K. Neither convexity nor
simple connectedness of the parameter domain is required.

## 6. Equivalent estimates and derivatives

If (U) holds, then for any eta>0, M_l(K)<=eta^l for all sufficiently
large l. The finitely many remaining l can be bounded by increasing a
constant C_(K,eta). Conversely these bounds for all eta give (U).

For a fixed nonnegative integer h and compact K contained in D, choose
delta>0 so that its closed delta-neighborhood K_delta lies in D and is
compact. The Cauchy derivative estimate gives

    sup_K max_j |a_(l,j)^(h)|
        <= h! delta^(-h) M_l(K_delta).

The prefactor has l-th root tending to one. Thus all fixed parameter
derivatives have the same uniform supergeometric decay. This does not
assert uniform bounds in an unbounded derivative order h.

## 7. The exact parameter dichotomy

The real parameter set

    S={t in D intersect R: b_l(t)->0}

is Borel measurable. For example it is expressed using the countable
conditions: for every positive integer n there exists L such that for
all l>=L, b_l(t)<1/n. Each b_l is continuous on D intersect R.

If S has positive one-dimensional measure, the proved theorem applied
with E=S gives (U) on every compact subset of D. In particular every
real parameter belongs to S, and in fact every complex parameter has
the pointwise root-decay property. If S does not have positive measure,
its measure is zero. This proves the stated all-or-null dichotomy.

Equivalently, if just one complex parameter fails the root-decay
criterion, the real parameters satisfying it form a measure-zero set.
This conclusion needs the holomorphy and local uniform growth assumption
on the entire connected parameter domain; it cannot be inferred from
data at unrelated parameter values.

## 8. Precise limitations and relation to a coefficient application

The theorem concerns whatever coefficient array is supplied. If an
application uses a_(l,m)=z_(l,m)/(2l-1)!!, it must separately establish
holomorphy, (G), and the exact equivalence between root decay of this
normalization and globally entire incidence. No such equivalence about
an unspecified physical family is presumed in this proof.

Once a particular globally entire basis expansion has a compactwise
geometric bound in l (including the summation over its finite angular
indices), (U) does give local normal convergence of that expansion on
the product of the parameter domain and every spatial complex compact.
To see this, if the sum of the basis magnitudes on a spatial compact is
at most C B^l (1+l)^q, choose eta<1/B in section 6. The resulting scalar
majorant C' (eta B)^l (1+l)^q is summable. If the basis and coefficients
are holomorphic in their respective variables, the normally convergent
sum is jointly holomorphic. These basis bounds and the representation
of the particular incident field remain application hypotheses.

This argument does not replace a distribution-Herglotz polynomial growth
criterion by root decay. It says neither that the parameter family
solves the original fixed-plane problem nor that the entire-admissible
set of a yet-unchecked coefficient representation has positive measure.

## 9. Exact hostile countertests of tempting weakenings

### 9.1 A real accumulation set does not suffice

Take D={z:|z|<2}. Enumerate the rational numbers in [-1/2,1/2] without
repetition as t1,t2,... . Set

    a_(l,0)(z)=product_{j=1}^l (z-tj),
    a_(l,m)(z)=0 for m!=0.

Every coefficient is entire, and on any compact K in D,

    max_m sup_K |a_(l,m)|
       <= (sup_K |z|+1/2)^l,

so (G) holds. At each t_j the coefficients vanish for every l>=j,
so (P) holds on a dense countable real set with many interior
accumulation points. But at z=i every factor has magnitude at least
one; thus |a_(l,0)(i)|^(1/l)>=1. The conclusion fails. This is not a
counterexample to the theorem, because the real exceptional set used
has measure zero. It rules out replacing positive measure by a mere
accumulation-point condition in this asymptotic problem.

### 9.2 The local growth restriction is necessary for this claim

Again take D={z:|z|<2}, and set

    a_(l,0)(z)=exp(-l^2 z),    all other a_(l,m)=0.

For every t in (0,1), the l-th root is exp(-lt)->0. On the other hand,
at z=-1 the l-th root equals exp(l)->infinity. The coefficients are
holomorphic and the good real set has positive measure, but (G) fails
on any compact containing -1. Thus holomorphy alone is insufficient.

Neither countertest uses floating-point evidence. Every displayed bound
is exact, and neither is claimed to describe the canonical scattering
coefficient family.

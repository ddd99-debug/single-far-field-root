# Independent proof of the whole convex-domain and C0 theorem

AUTHOR_UNVERIFIED. All new steps below belong to this one proof, not to
separately accepted lemmas. The native inputs and all symbols are stated
in S.md. No step cites a49597edbc8a3010 as a fact.

## 1. Identify the limit space before taking limits

We first work in real H¹(Q). Complexification will always mean applying
the real argument to both components, never selecting one physical phase.

An H¹ function has a quasi-continuous representative. The elementary
capacity estimate

    Cap_(1,2)({|v-tilde|>s}) <= s^-2 ||v||_H¹(R³)^2

follows by truncating |v|/s. Apply it to smooth approximants whose H¹
differences decrease sufficiently fast, with summable exceptional
capacities. Off the tail exceptional sets the approximants converge
uniformly; this constructs the representative and gives q.e. convergence
along a sufficiently fast subsequence. Apply this locally after a fixed
extension/cutoff for functions on Q. Consequently the defining smooth
approximants of V(K) show that every v in V(K) vanishes q.e. on K.

The equivalence of the capacity-null conventions on closure(B_R) does not
use boundary regularity. Dropping the L² term gives one direction. For the
other, multiply a Newtonian capacity test by a fixed compact cutoff equal
to one near closure(B_R); the inequality ||eta||_6²<=C||grad eta||_2²
bounds both its resulting L² norm and the cutoff-gradient term. We use
this same convention for all lower-dimensional sets.

Here is a direct density proof with the outer trace free. A function
already zero on an open neighborhood of K can be extended across the
smooth outer sphere, approximated by mollification, and multiplied by a
fixed smooth cutoff zero on a smaller neighborhood of K. Choose that
cutoff to equal one wherever the original function may be nonzero.
Multiplication is continuous in H¹, so these approximants converge and
are in the smooth class defining V(K). Nothing in this procedure forces
the trace on S_L to vanish.

### 1.1 Edges, segments, points

For the image E of a bounded interval under a Lipschitz map into R³,
cover the parameter interval by O(r^-1) intervals of length r and cover
their images by balls of radius C r. It follows that

    |{x:dist(x,E)<r}| <= C_E r².

The same holds for finite unions of such arcs. A compact convex planar
set with relative interior has boundary locally given by Lipschitz
graphs, hence covered by finitely many such arcs. To see this graph
property, fix an interior disk. The cone from a smaller concentric disk
to a boundary point supplies a direction and a bounded slope for a local
boundary graph. A finite subcover follows from compactness. The identical
interior-ball construction in dimension three proves that a compact
convex body has a finite Lipschitz boundary atlas. These are estimates
for the particular limit K; no common chart constant is asserted.

For rho(x)=dist(x,E), let eta_epsilon be one on rho<=epsilon², zero on
rho>=epsilon, and linear in log rho between them. The tubular bound gives

    ||eta_epsilon||_2² <= C epsilon²,
    ||grad eta_epsilon||_2² <= C/log(1/epsilon) -> 0.       (1)

For the second estimate divide (epsilon²,epsilon) into dyadic intervals.
On each, the integral of rho^-2 is bounded; there are O(log(1/epsilon))
intervals, and the logarithmic slope contributes log(1/epsilon)^-2.
Slightly enlarge the inner tube and mollify at a smaller radius to obtain
smooth tests still equal to one near E with these limiting bounds.
Segments and points satisfy the same construction (a point also has the
stronger O(r³) tubular bound). Thus they and planar convex edges have
zero capacity.

For v in H¹(Q), truncate v at levels +/-M before using these cutoffs.
The truncated functions converge in H¹. For bounded v,

    (1-eta_epsilon)v -> v in H¹(Q),                       (2)

because v grad eta_epsilon is small by (1), and all terms containing
eta_epsilon v or eta_epsilon grad v are supported in shrinking
neighborhoods of a zero-volume set. This proves V(K)=H when K is a
segment or point, after the final smoothing described above. It also
allows a screen edge to be removed before dealing with either face.

### 1.2 Both screen traces, including their density implication

Put the affine plane of a two-dimensional K at z=0, with y in R².
On every compact cylinder inside Q a global H¹ function has equal
upper and lower traces at z=0: approximate it by smooth functions and
use continuity of the two half-cylinder trace maps. Denote this common
trace by gamma_0 v. We prove

    V(K)={v in H: gamma_0 v=0 a.e. on relint K}.           (3)

The forward inclusion is trace continuity. For the converse, truncate
the real and imaginary parts and apply (2) at the whole edge. For each
fixed approximation v, the remainder of K is compactly inside relint K;
v is identically zero near the edge. Cover the remainder by finitely
many cylinders whose planar bases lie in relint K, and take a smooth
chi supported in these cylinders and equal to one near that remainder.

For a sliced H¹ function f with f(0)=0, integration by parts gives

    integral_0^h |f(z)|²/z² dz <= 4 integral_0^h |f'(z)|² dz.    (4)

Indeed the boundary term -|f(h)|²/h is nonpositive, while the term at
zero disappears by approximation, and Cauchy–Schwarz bounds the remaining
integral 2 Re integral f' conjugate(f)/z. Density gives (4) for the
stated slices. It applies on the negative half-interval as well.

Let zeta_t(z) be one for |z|<=t, zero for |z|>=2t, and have derivative
at most C/t. Replace v by v_t=(1-chi zeta_t)v. This is zero near all K.
Every term of v_t-v tends to zero in H¹ by absolute continuity of
integrals on shrinking slabs, except potentially chi v zeta_t'. On its
support t<|z|<2t we have t^-2<=4/z². Equation (4) makes |v|²/z²
integrable on each of the finitely many upper and lower cylinders;
its integral over these shrinking slabs tends to zero. Therefore
v_t->v in H¹. Finish by smoothing without changing the free outer trace.
This proves (3) with both faces and the capacity-zero edge accounted for.

### 1.3 Bodies and the q.e. description

For a full-dimensional compact convex K, the Lipschitz atlas gives

    V(K)={v in H: v=0 a.e. in int K}.                     (5)

For the reverse inclusion, a global H¹ function zero in the interior
has zero interior trace and the same exterior trace in every chart.
Write the chart as x_3=g(x_1,x_2), use s=x_3-g(y) on the exterior side,
and apply (4) in that coordinate. The change of coordinates is
bi-Lipschitz with volume Jacobian one; its derivative bounds depend only
on the one chart. Cutting off s<t costs at most C|v|/t on t<s<2t,
which tends to zero in L² by the integrable Hardy expression. A finite
partition of unity, the already zero interior, and the free-trace
smoothing argument yield (5). The same proof works for each individual
smooth legal body, without convexity, using its own finite smooth atlas.

In particular partial K has volume zero and each nonempty relatively
open patch of its boundary has positive two-dimensional Hausdorff measure:
its graph projects onto an open planar patch. These facts do not require
strict convexity or smoothness of K.

To complete the q.e. characterization, a capacity-zero set has volume
zero and also surface measure zero in every fixed planar interior chart.
The latter follows by applying the bounded H¹-to-L² planar trace map
to capacity cutoffs. The quasi-continuous representative agrees a.e.
with that planar trace: choose one sufficiently fast smooth subsequence
converging q.e. and, by trace continuity, a further subsequence converging
a.e. for planar area. The exceptional capacity-zero set has planar area
zero by the preceding observation. Thus q.e. vanishing implies (5) for
bodies, (3) for screens, and no condition for segments or points. The
reverse direction was proved at the start. This establishes the claimed
description of V(K). A screen with relative interior has positive
capacity because a fixed positive-area trace patch cannot equal one for
cutoffs whose H¹ norm tends to zero.

The standard capacitary characterization in Daners (2003), §7 (7.1),
paper_id Daners2003, DOI 10.1016/S0022-0396(02)00105-5, is consistent
with this argument. His H¹_0 spaces impose zero trace on the entire
complement; they have not been substituted for our free-outer-trace
space. His withdrawn Proposition 7.3(2) is not used.

## 2. The two actual domain convergence conditions

Let K_j=closure(B_j), epsilon_j=d_H(K_j,K)->0. Strong recovery first:
for v in V(K) choose smooth v_n zero in a neighborhood of K and
converging in H¹. Each fixed v_n vanishes near K_j for all sufficiently
large j. A diagonal n(j)->infinity produces v_n(j) in V(B_j) converging
strongly to v. This direction uses the defining density, not a volume
or capacity estimate for the moving bodies.

For weak closure let v_j in V(B_j) converge weakly in H¹ along any
subsequence. If dim_aff K=3, the support functions satisfy

    sup_(|n|=1)|h_Kj(n)-h_K(n)| <= epsilon_j.              (6)

Every compact T in int K has a rho>0 with B_rho(x) contained in K
for x in T. Hence h_K(n)-n·x>=rho for all these x,n. If x were not
in the interior of K_j, a separating supporting plane would give
h_Kj(n)<=n·x for some n, contradicting (6) for epsilon_j<rho.
Thus T is eventually contained in B_j. Weak L² convergence gives
v=0 there, and exhaustion with (5) proves v in V(K).

For a screen choose the coordinates of (3). Every K_j lies in the slab
|z|<=epsilon_j. The orthogonal projections of K_j are compact planar
convex sets converging to K. Applying (6) in that plane shows that each
compact planar T in relint K is eventually inside the projection of
the open B_j. Equivalently, for each such y the vertical fiber of B_j
is a nonempty open interval. One can also check this last assertion by
noting that the open convex projection has closure equal to the
projection of K_j and hence equals its interior.

For almost every y the sliced representative v_j(y,.) is absolutely
continuous and zero on that interval, since v_j=0 a.e. in B_j. Choose
any z_j in the interval; no measurable selection is needed because the
following upper bound is independent of its choice:

    |gamma_0 v_j(y)|²
       <= epsilon_j integral_(-epsilon_j)^(epsilon_j)
                                  |partial_z v_j(y,z)|² dz.

The local cylinder lies in Q for all large j. Integrating in y gives

    ||gamma_0 v_j||_L²(T)² <= epsilon_j ||partial_z v_j||_L²(Q)² ->0.   (7)

The trace map on this fixed cylinder is continuous, so the weak limit
has zero trace on T. Exhausting relint K and using (3) proves weak
closure. The equality of the two traces and the edge cutoff are both
needed; zero volume of the screen alone would prove nothing.

For dim_aff K<=1, V(K)=H and weak closure is automatic. Thus both
Mosco conditions hold for every subsequence in real H¹. Applying them
to real and imaginary parts proves the complex statement.

## 3. Full outgoing operator and limit invertibility

We supply the operator proof on the actual whole H¹(Q) spaces, before
deriving any uniform inverse. No bound is inferred from channel data.

### 3.1 Bounds on every angular degree

For real z>0 the Wronskian j_l y_l'-j_l' y_l=z^-2 implies h_l(z)!=0.
Consequently

    Im tau_l=1/(k L² |h_l(kL)|²)>0 for every l>=0.          (8)

The finite outgoing radial formula and its positive modulus identity are

    h_l(z)=(-i)^(l+1) exp(iz) Q_l(i/z)/z,
    Q_l(w)=sum_(m=0)^l (l+m)! w^m/[m!(l-m)!2^m],
    |h_l(z)|²=sum_(m=0)^l
        (2m)!(l+m)! z^(-2m-2)/[4^m(m!)²(l-m)!].           (9)

The first follows from the radial recurrence and the l=0,1 values.
For the second, put |z h_l(z)|²=sum b_m z^-2m in the differentiated
radial ODE. The recurrence

    b_0=1,
    b_m=(2m-1)[l(l+1)-m(m-1)]b_(m-1)/(2m)

gives exactly the positive coefficients in (9). These are also the
full-mode identities in the fixed C139 source §2.1, equation (6).

Comparison of equal powers in the l-1 and l sums gives
|h_(l-1)(z)|<=|h_l(z)|. From h_l'=h_(l-1)-(l+1)h_l/z,

    |tau_l+(l+1)/L|<=k;                                 (10)

for l=0 this follows directly from tau_0=ik-1/L. Logarithmically
differentiating the positive sum (9) also gives Re tau_l<=-1/L.
Thus Lambda_k is bounded H^(1/2)(S_L)->H^(-1/2)(S_L).
The map Lambda_0 Y_lm=-(l+1)Y_lm/L has a remainder
E=Lambda_k-Lambda_0 bounded on L²(S_L) with norm at most k.

The Hermitian form

    a_0(u,v)=integral_Q(grad u·grad conjugate(v)+u conjugate(v))
                    -<Lambda_0 gamma u,gamma v>

is bounded and satisfies a_0(u,u)>=||u||_H². The difference

    a-a_0=-(k²+1)(u,v)_L²(Q)-<E gamma u,gamma v>

is compact H->H', using compact volume embedding H¹->L² and compact
trace H¹(Q)->L²(S_L). We will also use the direct inequality

    ||v||_H² <= Re a(v,v)+(k²+1)||v||_L²(Q)².             (11)

No frequency, degree, or angular multiplicity has been excluded.

### 3.2 The full extension, with a summable far-region estimate

For outer trace g=sum g_lm Y_lm its outgoing extension is

    E_k g(r,omega)=sum_(l,m) g_lm h_l(kr)Y_lm(omega)/h_l(kL).   (12)

Integrating (10) in r gives, on fixed exterior annuli,

    |h_l(kr)/h_l(kL)| <= exp(k(r-L))(L/r)^(l+1),
    |partial_r[h_l(kr)/h_l(kL)]|
       <= [k+(l+1)/r] exp(k(r-L))(L/r)^(l+1).             (13)

Angular derivatives have squared eigenvalue l(l+1). Integrating the
square of the radial power gives O((l+1)^-1); the radial and angular
energies are therefore bounded by C(l+1)|g_lm|². Summing proves the
bounded extension H^(1/2)(S_L)->H¹ on each finite outer annulus and
identifies its weak normal trace as Lambda_k g.

Here are explicit bounds justifying the radiation and far-field claims,
including the infinite tail. Fix s>L. The new trace coefficients g_lm(s)
are bounded by C(L/s)^(l+1)|g_lm|. Their sums against every fixed
polynomial weight in l and the sup norms of spherical harmonics converge
absolutely, by Cauchy–Schwarz and the geometric factor. For r>=s, (9)
gives

    |r h_l(kr)/h_l(ks)|<=s,
    |r partial_r[h_l(kr)/h_l(ks)]|<=ks+l+1.              (14)

For each fixed degree the finite Q_l formula gives the Sommerfeld
condition and leading coefficient (-i)^(l+1)/(k h_l(ks)). Equation
(14) and the summable trace at s justify dominated summation uniformly
in angle for radiation.

One can also get the stated O(r^-2) far-field remainder directly.
Write c_lm=(l+m)!/[m!(l-m)!2^m]. The top coefficient and (9) show

    |Q_l(i/(ks))|>=c_ll(ks)^-l.

For p=l-m the coefficient ratio is

    c_(l,l-p)/c_ll
      =2^p/p! product_(q=0)^(p-1)(l-q)/(2l-q) <=1/p!.

It follows that Q_l(1/(ks))<=exp(ks)|Q_l(i/(ks))|. Since each
nonconstant term of Q_l(i/(kr)) gains at least s/r for r>=s,

    |[Q_l(i/(kr))-1]/[k h_l(ks)]|<=s² exp(ks)/r.        (15)

Multiplying (15) by exp(ikr)/r and summing the absolutely convergent
trace at s gives the uniform O(r^-2) remainder. Every mode remains
present. This proves that (12) is the complete outgoing solution,
not just a local weak extension.

### 3.3 Zero limiting kernel, then the full inverse

The complement of any compact convex K is connected. For x outside K,
let y be a nearest point in K. Convexity gives
(x-y)·(z-y)<=0 for z in K. The ray x+t(x-y), t>=0, stays outside K
and reaches a fixed large enclosing sphere. Such rays are joined on
that sphere. This proof covers bodies, screens, segments, and points.

Suppose v in V(K) satisfies a(v,w)=0 for every w in V(K). Taking w=v
and using (8) gives

    sum_(l,m) Im tau_l |(gamma v)_lm|²=0.                (16)

This identity follows by partial-sum approximation in the bounded DtN
pairing. All summands are nonnegative and all weights are positive,
so gamma v=0. A lower bound uniform in l is not asserted or needed.
Smooth tests in a collar of S_L belong to V(K); their variational
identities, with the DtN term now zero, give zero weak normal trace
there. Extend v by zero outside Q. The zero Dirichlet trace gives an
H¹_loc extension, and the zero weak flux proves Helmholtz across S_L.
Every compactly supported test off K inside Q is in V(K), so the
extension solves Helmholtz on the whole connected R³\K.

Weak Helmholtz solutions are real analytic in their open domain:
interior regularity followed, for example, by the harmonic lift
exp(kt)v(x) proves this. The extension vanishes in the exterior of Q,
so unique continuation makes it zero on R³\K. For a body it was
already zero a.e. in int K by (5); for lower-dimensional K the set
has volume zero. Thus v=0 as a whole H¹(Q) vector.

Restrict a_0 to the closed subspace V(K). Lax–Milgram makes it an
isomorphism onto the full anti-dual. Its compact perturbation a has
Fredholm index zero and zero kernel, hence is invertible onto V(K)'.
This establishes limit invertibility independently of any moving-domain
estimate. The same proof applies to each smooth legal C with connected
complete exterior, using its own zero-material space.

For the load ell_p, glue the variational u_K to p+E_k(gamma(u_K-p)).
The outer normal derivatives agree because the load is exactly
(partial_r-Lambda_k)p, so the result is H¹_loc and solves Helmholtz
off K with an outgoing scattered part. For a smooth C the physical
zero extension satisfies this same variational identity by Green's
formula. The inverse just proved identifies the two fields. This
retains the original coefficient-one illumination throughout.

## 4. Uniform inverses, actual responses, and entire ambient sources

First fix one Hausdorff-convergent sequence from §2. If the inverses on
V_j=V(B_j) were not uniformly bounded, their individual invertibility
would provide v_j in V_j satisfying

    ||v_j||_H=1,
    sup_(w in V_j, ||w||_H=1)|a(v_j,w)| ->0.              (17)

Extract a weakly convergent subsequence. The weak Mosco condition places
its limit v in V(K). For every w in V(K), choose the strong recovery
w_j in V_j. Boundedness of a and (17) give a(v,w)=0. The independently
proved limit inverse gives v=0. Compactness gives ||v_j||_2->0, while
(17) gives a(v_j,v_j)->0. Inequality (11) then contradicts their unit
H norm. This proves the uniform bound for this sequence on the entire
anti-dual, not only on ell_p.

To obtain one bound over all confined smooth convex bodies, suppose it
fails and choose bodies with inverses tending to infinity. Nonempty
compact subsets of closure(B_R) are sequentially Hausdorff compact:
use finite 2^-n nets of the compact ball and a diagonal choice of the
finitely many visited cells at each scale. The resulting limit is
nonempty. Convexity passes to it by approximating both endpoints of
each segment. The preceding contradiction applies to this subsequence,
and proves C_inv(k,R,L)<infinity.

Let F in H' be fixed and let u_j in V_j solve a(u_j,.)=F|V_j. The bound
gives weak subsequential compactness. The two Mosco conditions and strong
recovery tests identify every limit with the unique u in V(K) solving
the limit equation. Thus u_j converges weakly to u. For e_j=u_j-u,

    a(e_j,e_j)=F(u_j)-a(u_j,u)-a(u,u_j)+a(u,u) ->0.       (18)

Indeed a(u,u)=F(u), and each fixed-argument pairing is continuous for
weak convergence. This does not test the j-th equation by u, which
need not lie in V_j. Compact volume convergence and (11) now give
u_j->u strongly in H. Loads F_j->F are handled by the uniform inverse
on each V_j applied to their difference.

This is the actual setting of Chandler-Wilde, Hewett, Moiola, and Besson
(2021), Boundary element methods for acoustic scattering by fractal
screens, arXiv:1909.05547v2, DOI 10.1007/s00211-021-01182-y, §2.3,
Definition 2.2 and Lemma 2.5. In their terminology H is a complex
Hilbert space, the dual is the anti-dual, and a compactly perturbed
coercive form on H that is invertible on the Mosco limit of closed
subspaces is eventually uniformly invertible on those subspaces;
solutions for any fixed ambient load converge strongly. The proof of
that lemma was read in full. Our §§1–3 supply the physical domain
and limit-inverse hypotheses before (17)–(18) reconstruct its argument.
The word convex in the abstract Mosco definition concerns subspaces;
it supplies no physical-domain theorem. Daners' Theorem 3.3 likewise
retains its resolvent qualification, including the uniform resolvent
bound in its condition (1); it is not used to infer (17).

Apply (18) to F=ell_p. By §3.3 these are the actual u_Bj and u_K.
Their glued sources are supported in closure(B_R), since the equation
holds on the entire complement. Fix chi in C_c^infinity(Q) equal to
one on a neighborhood of closure(B_R). For any phi in H¹(R³),

    <T_Bj-T_K,phi>
      =-integral_Q grad(u_Bj-u_K)·grad(chi phi)
          +k² integral_Q (u_Bj-u_K)chi phi,
    |<T_Bj-T_K,phi>|
      <=C_(chi,k)||u_Bj-u_K||_H¹(Q)||phi||_H¹(R³).        (19)

The distributional pairing is bilinear; conjugating the tests gives
the same anti-dual norm estimate. Initially compute (19) for smooth
tests and extend by continuity. The fixed support cutoff makes it an
estimate on every ambient test, not merely on V_j or V(K).
It proves strong convergence in H^-1(R³) of the entire sources.
At a screen, this is the distribution defined by the entire H¹ field,
including the two face reactions and all behavior near its edge.
No surface conormal norm, mode projection, or source splitting is used.
General ambient F need not give an obstacle-supported source; (19) is
asserted here for the physical load, where that support was proved.

## 5. The exact sphere continuation at every convex limit

The material-zero u_A and the mathematical continuation U_tilde_A are
different objects inside A. The following argument only uses the latter
where its P1 domain permits it, and derives traces of the former limit
from the spaces already proved in §1.

### 5.1 Common zero germs give the required area-zero statement

For clarity we reconstruct the local analytic step used from C139 §2.2.
A nonzero holomorphic function near a point of a complex surface can
be written, after a local coordinate choice and removal of a nonvanishing
factor, as a monic polynomial in one coordinate with holomorphic
coefficients in the other. Its finite root count follows from the
argument principle. Remove repeated factors over meromorphic germs.
On a punctured small base disk its distinct roots have finite
monodromy; a power substitution in the base makes each root single
valued. Each root is bounded and tends to the central root, so extends
holomorphically across the puncture. Thus the zero set has finitely
many local parametrized branches. Restricting another holomorphic
function to a branch either leaves the whole branch or only an isolated
zero, by the one-variable identity theorem. In particular a proper
common holomorphic zero set which is nonisolated at a point contains a
nonconstant holomorphic disk germ through that point. Ramification is
allowed in this statement.

Consider a real pair (t,mu) with t>0, t!=alpha, |mu|<=1, and
W_alpha(t,mu)=0. It is also a zero of W_alpha^sharp. The common complex
zero set is proper, since P1 makes W_alpha nonzero somewhere. If it
were nonisolated at this pair, the preceding local construction would
give precisely a nonconstant common disk germ forbidden by P2 at that
positive initial radius. Hence every such pair is isolated even in the
common complex zero set.

These real pairs are countable: in a second-countable space assign to
each isolated point a basis neighborhood containing no other point of
this set; two distinct points cannot be assigned the same neighborhood.
The real inverse image of each pair under x->(k|x-c|,mu(x)) is a
circle if |mu|<1, and one point if mu=+/-1. Consequently

    H²({x outside ({c} union S_a(c)): U_tilde_A(x)=0})=0. (20)

Here H² denotes two-dimensional Hausdorff measure.

No regular zero or meridional wall parametrization is assumed. The poles
mu=+/-1 are interior values of the full complex mu-plane, so the same
local branch argument applies there. Radial values tending to alpha
or zero cause no change to the countable-union conclusion. At alpha
the whole reference sphere is deliberately excluded from (20). At
t=0 no continuation or trace is asserted. Thus no endpoint has been
silently crossed and no center removability was used.

Fact f0504a2b98a31670, part 5, supplies the sphere's condition (W) from
these precise P1/P2. One can also see its relevance directly from this
description. In the connected sphere exterior the zero set is covered
by countably many smooth circle arcs and points. Inside a ball, the
set of intermediate vertices z for which a segment from a fixed
nonzero point hits any one such arc lies in countably many Lipschitz
images of two-dimensional parameter rectangles (the arc parameter and
the extension factor of the ray). It has three-dimensional measure
zero. Avoid the corresponding sets for both endpoints to join them by
two zero-free segments. A finite chain of overlapping balls in the
exterior gives polygonal connectedness of its nonzero set. By P1 the
field has no zeros sufficiently far away, so the complete component is
unbounded. This direct explanation uses no statement about nonsmooth
competitor walls; their treatment comes next.

### 5.2 Identify the entire punctured complement before taking a trace

Suppose the capacitary field of a nonempty compact convex K agrees
with U_A on an outer open annulus. By §3 it solves Helmholtz off K;
by P1 the continuation solves it off c. Their common open domain is

    O=(R³\K)\{c}.

It is connected. We already proved connectedness of R³\K. Every
connected open subset of R³ is polygonally path connected: reachable
points form an open and relatively closed nonempty subset. Removing
one point preserves path connectedness. If a polygonal path passes
through that point, replace its part between the first entry and last
exit of a small ball compactly contained in the domain by an arc on
the sphere of that ball. The replacement avoids the center. If c was
not in the domain, nothing was removed.

Unique continuation on O therefore gives

    U_K=U_tilde_A throughout (R³\K)\{c}.                 (21)

This includes every fluid region of that punctured complement. It
does not select only a local visible component or assume the position
of c relative to K.

If K is a body, choose any Lipschitz boundary chart avoiding c.
The whole H¹ function u_K is zero in int K by (5), so its trace from
the exterior is zero. Equation (21) identifies the exterior field with
a function analytic across the chart. That function's trace is its
pointwise restriction to the graph; it is thus zero at almost every
surface point. By continuity and positive area of every open graph
patch, it is zero at every point of the chart.

A boundary point away from both c and S_a(c) would give a small
positive-area patch of zeros contradicting (20). The center cannot be
an exceptional boundary point: a boundary patch in a small ball about
c, disjoint from S_a(c), has positive area even after deleting c, and
would give the same contradiction. Thus partial K is contained in
S_a(c).

This determines the material without assuming c is inside K. Choose
x in int K. Every line through x meets K in a closed interval with
two endpoints in partial K, hence both on S_a(c). That interval is
exactly the chord of the reference ball on that line. In particular
x belongs to A. Each point of A lies on such a chord through x, and
each point of K also lies on one of these chords. Therefore

    K=closure(A).                                       (22)

If K is a screen, choose an open planar patch compactly in relint K,
away from c. Equation (3) gives zero trace from both sides. By (21)
both sides equal the same analytic continuation, so its pointwise
restriction vanishes on the patch. A planar relative interior has
positive area, whereas its intersection with S_a(c) and with {c}
has area zero. We can choose a positive-area subpatch avoiding both,
contradicting (20). This also excludes screens through the center.

Finally if dim_aff K<=1, §1 gives V(K)=H. Integration by parts for the
entire plane wave gives a(p,v)=ell_p(v) for every v in H. The inverse
then implies u_K=p and T_K=0. It cannot agree with U_A on an outer
annulus: that agreement would make the actual outgoing s_A vanish
there and hence everywhere in G_A. Its zero wall trace would then
be the trace of p, whose modulus is one, a contradiction.

Thus agreement on an outer annulus forces (22) for every compact
convex capacitary limit. We did not apply the historical smooth-obstacle
uniqueness theorem to K. The new weak-wall inference used the paid
Lipschitz or two-face trace and (20).

## 6. Full matched-pair consumer, including the remaining ball limit

Use fact f0504a2b98a31670 at parts 1 and 5, exactly as stated in S.md.
The hypothesis is the joint whole-response and material-volume
neighborhood about the actual sphere. Its conclusion is first that
O_D=G_D\closure(E(D,B)) is empty, with all hidden common fluid
included, and then that every distinct matching legal B has
closure(B) compactly contained in D. No C1 map hypothesis is used.

For an independent scope check, the carrying native proof Part R was
read in full. R.1 bounds the known outgoing tail from its full response
on an outer annulus and uses a farthest competitor boundary point to
derive a common enclosing ball; it assumes no competitor response bound.
R.2 forms the complete one-sided restriction 1_(O_D)u_D, including all
hidden fluid, rather than replacing it by u_D-u_B. R.3 uses a per-pair
eigenfunction support-volume bound and the material-volume error to keep
positive limiting mass in the reference exterior. R.4 proves the full
gradient identity for the binary mask, including the zero set; its
quotient is constant on each complete nonzero component, and (W)
contradicts compact support. Only after O_D is empty does R.5 use the
accepted original CB alternatives to obtain strict inner nesting.
Thus the cited fact has the exact entry needed here, including the
initially arbitrary size and hidden-fluid issue. These observations
describe its carrying proof; its native fact_id is the correctness input.

Suppose the asserted response-and-volume conclusion were false.
For each j choose a legal D_j and a distinct convex legal B_j with
equal complete data, closure(D_j) contained in B_R, and

    ||u_Dj-u_A||_H ->0,  |D_j triangle A|->0.             (23)

For all large j, the cited entrance gives

    closure(B_j) compactly contained in D_j.             (24)

This is where confinement of B_j in B_R is obtained, not an initial
assumption on competitors. Choose a Hausdorff-convergent subsequence
of their nonempty convex closures, with limit K. Sections 1–4 give

    u_Bj->u_K in H¹(Q),  T_Bj->T_K in H^-1(R³).          (25)

The convergence uses the actual original-plane load. It rules out an
unbounded competitor response along the sequence without any extra
response hypothesis and identifies its entire possible source limit.

The equal far fields give equality of outgoing fields outside a large
sphere: the full outgoing spherical-harmonic expansion has its every
coefficient determined by the far field. By (24), G_Dj is contained
in G_Bj and is connected. Unique continuation gives U_Bj=U_Dj throughout
G_Dj, in particular on the fixed outer annulus B_L\closure(B_R).
Passing to (23),(25) yields U_K=U_A there. Section 5 forces

    K=closure(A).                                       (26)

This did not infer containment in A from volume convergence and permits
thin protrusions of the known D_j in the response neighborhood.

It is essential to handle (26) without assuming a nonzero limiting
shell field. Define for each remaining index

    Omega_j=D_j\closure(B_j),
    w_j=U_Bj restricted to Omega_j.

The shell is a nonempty bounded smooth open set because (24) gives a
positive separation for this individual pair. No separation bound
uniform in j is asserted. Its inner trace is zero by the physical
boundary condition. Near its entire outer wall U_Bj is analytic, since
that wall has positive distance from B_j; its trace equals the exterior
trace of U_Dj and is also zero. Thus w_j belongs to H¹_0(Omega_j).
Its zero extension is exactly u_Bj-u_Dj in the whole space.

The field w_j is nonzero. If it vanished on the nonempty shell, it
would vanish on an open part of the connected complete exterior of
B_j, hence on that entire exterior. The far behavior p+O(1/r), with
|p|=1, rules this out. Every shell component may be retained; no chosen
component or normalization of the physical field is required.

Testing the Helmholtz equation by w_j gives

    ||grad w_j||_2²=k²||w_j||_2².

Choose C_S in the squared Sobolev inequality
||v||_6²<=C_S||grad v||_2² for compactly supported complex H¹ functions
in R³. Hölder and the zero extension give

    0<||w_j||_2² <= |Omega_j|^(2/3)||w_j||_6²
       <=C_S k² |Omega_j|^(2/3)||w_j||_2².

Cancel this nonzero number at the same index to get the independent
volume lower bound

    |Omega_j| >= (C_S k²)^(-3/2)>0.                      (27)

This is the C043 actual-shell volume mechanism, reproduced here in
full. It remains valid when every norm of w_j tends to zero; no
nonzero limit, uniform amplitude, or changed incidence was inserted.

By convex support functions and (26), if e_j=d_H(closure B_j,closure A),

    B_(a-e_j)(c) subset B_j subset B_(a+e_j)(c)

for e_j<a, with endpoints interpreted by open interiors. In particular
|B_j|->|A|. Equation (23) gives |D_j|->|A|. Strict nesting therefore
implies

    |Omega_j|=|D_j|-|B_j|->0,

contradicting (27). This proves the existence of the fixed two positive
tolerances: otherwise choosing both proposed tolerances to be 1/j
would have produced precisely the sequence (23).

## 7. Ordinary C0 squeeze supplies the actual response and volume

This last step is independent of convexity of the known obstacle.
Choose once R>|c|+3a/2 and L>R. Let legal D_j satisfy

    B_(a-e_j)(c) subset D_j subset B_(a+e_j)(c),
    0<e_j<a/2,  e_j->0.                                 (28)

We prove directly that V(D_j) Mosco-converges to V(closure A) in H.
For strong recovery, a defining smooth function zero near closure A
is zero on D_j for all sufficiently large j by the outer inclusion;
diagonal approximation gives the condition for every vector in the
limit space. For weak closure, each compact subset of A is contained
in D_j eventually by the inner inclusion. A weakly converging
sequence of material-zero functions is therefore zero in A. Formula
(5) for the ball identifies it as a vector of V(closure A).
The outer trace stays free in both arguments.

The limit inverse for this ball has already been proved. Each D_j
has a connected complete exterior, so the individual inverse exists
by the kernel argument in §3.3. Repeating (17) for this sequence of
spaces gives an eventual uniform inverse. Repeating (18) for the
unchanged load ell_p yields

    ||u_Dj-u_A||_H¹(Q)->0.                              (29)

These are the actual material-zero fields in the fixed coordinates,
with all their weak derivatives; no composition or derivative bound
on a parametrization occurs. Also

    |D_j triangle A|
       <=|B_(a+e_j)(c)\B_(a-e_j)(c)| ->0.               (30)

For the two fixed tolerances of §6 there must consequently be one
delta>0 for which every legal D in the delta-squeeze meets both
tolerances. If not, choose a violating D_j for widths below 1/j;
(29),(30) contradict that choice. Decrease delta below a/2.
Section 6 proves uniqueness against every convex legal competitor.

For a smooth radial graph r=a+f(omega) with ||f||_C0<delta, the radius
is positive and the boundary is a smooth embedded sphere, with
connected material and exterior. It satisfies (28) with delta.
No derivative of f was bounded. If D=Phi(A), with Phi a smooth
ambient diffeomorphism and sup|Phi-I|<delta, the outer inclusion is
given by |Phi(y)-c|<=|Phi(y)-y|+|y-c|<delta+a for y in A.
For |x-c|<a-delta take y=Phi^-1(x); then |y-x|<delta,
so |y-c|<a and x lies in Phi(A). This proves the inner inclusion.
The image is legal by the ambient diffeomorphism. Its derivative
need not be close to the identity.

The whole proof is now complete at author level within the exact
convex-competitor scope. Its new steps are not verified graph facts.

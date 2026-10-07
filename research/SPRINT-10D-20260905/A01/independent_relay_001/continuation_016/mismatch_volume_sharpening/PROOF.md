# Complete applicability proof

All measures are three-dimensional Lebesgue measure. All Sobolev spaces
and weak tests in this proof are real unless stated otherwise. "Domain"
means a nonempty connected open set; a general open set may be disconnected.
An equality assertion below explicitly says whether it is pointwise,
almost everywhere, or an equality of sets modulo measure zero.

## 1. The precise standard spectral input

For a bounded nonempty open set O define

    lambda_1(O) =
        inf { integral_O |grad f|^2 / integral_O f^2 :
              0 != f in H^1_0(O) }.

The Faber–Krahn inequality says that lambda_1(O) is no smaller than the
first Dirichlet eigenvalue of a ball having volume |O|. We use its standard
equality implication for a bounded connected open O:

    equality implies |O symmetric_difference B|=0
    for some ball B of volume |O|.                              (FK-eq)

These are Theorem 5.1.2 and Remark 5.1.14 of Levitin–Mangoubi–Polterovich,
*Topics in Spectral Geometry*, the author-hosted version TSG230529.pdf,
printed pp.152 and 159. The full intervening proof, including its
coarea/rearrangement steps and the critical-set warning, was actually read.
The stronger capacity characterization is not needed here.

For clarity about rough boundaries, even the inequality on smooth bounded
domains suffices to deduce the following variational version:

    integral_O |grad f|^2 >=
        pi^2 (4 pi/(3 |O|))^(2/3) integral_O f^2,
        f in H^1_0(O).                                         (FK)

Here O is any nonempty bounded open set, with no boundary assumption.
Indeed, first take f in C^\infty_c(O). There is a bounded smooth open
set S compactly contained in O and containing supp f. One construction
takes a compactly supported smooth bump in O equal to one near supp f,
and a regular superlevel between zero and one. Its boundary is a compact
smooth manifold; S has finitely many components. Apply the smooth-domain
inequality to each component of S. Every component has volume at most
|O|, so adding the resulting energy inequalities proves (FK) for f.
For arbitrary f in H^1_0(O), take C^\infty_c(O) approximants and pass to
the limit in the H^1 and L^2 norms. This argument uses neither a trace
operator on partial O nor approximation of the boundary of O.

The value of the constant can be checked independently. On B_a in R^3,
the function

    phi(x) = sin(pi |x|/a)/|x|,
    phi(0) = pi/a,

is positive inside, smooth at zero, zero at the sphere, and satisfies
-Delta phi=(pi/a)^2 phi. It is in H^1_0(B_a). For compact smooth f inside
the ball, integration by parts gives the ground-state identity

    integral |grad f|^2 - (pi/a)^2 integral f^2
       = integral phi^2 |grad(f/phi)|^2 >= 0.

Density, together with the admissible test phi, proves
lambda_1(B_a)=pi^2/a^2. Since |B_a|=4 pi a^3/3, this gives (FK) exactly.
The use of the standard trace characterization on the smooth ball is
harmless; no such characterization is used on O.

The input (FK-eq) concerns the variational eigenvalue on a possibly rough
bounded connected domain. This is not a claim about a classical trace.
A first variational eigenfunction exists there: extend a normalized
minimizing sequence by zero into a containing ball, use weak H^1
compactness and the compact H^1_0(ball) to L^2(ball) embedding, and use
closedness of the zero-extension image of H^1_0(O). Absolute value yields
a nonnegative minimizer. Interior elliptic regularity and the strong
maximum principle make it positive on connected O. This is precisely
the Dirichlet setting to which the source's Faber–Krahn equality discussion
applies. We import its equality implication as a standard theorem; we
do not claim to have re-proved the Euclidean isoperimetric rigidity
underlying that implication.

## 2. Sobolev facts needed at zero sets

If f_n tends to f in H^1, then |f_n| tends to |f| in H^1. Here is a useful
justification of the only subtle gradient step. After passing to an
almost-everywhere convergent subsequence,

    grad |f_n| - grad |f|
      = sign(f_n)(grad f_n-grad f)
        + (sign(f_n)-sign(f)) grad f

almost everywhere, with sign(0)=0. The first term tends to zero in L^2.
In the second, signs converge where f is nonzero; where f=0, grad f=0
almost everywhere. Dominated convergence applies to |grad f|^2.
Every subsequence has such a further subsequence, so convergence holds
for the original sequence. The identity grad f=0 almost everywhere on
{f=0} is the Sobolev level-set chain rule.

Consequently positive part, negative part and the operation
min(a,b)=(a+b-|a-b|)/2 are continuous in H^1. Positive and negative parts
of an H^1_0 function remain in H^1_0, by approximation and this continuity.
Also (v-epsilon)_+ tends to v in H^1 as epsilon decreases to zero when
v is nonnegative. Its gradient is 1_{v>epsilon} grad v, and the same
zero-level-set fact justifies dominated convergence.

We need the following restriction fact without assuming continuity at
the outer boundary. If v is nonnegative, v in H^1_0(Q), and v is continuous
inside Q, put O={x in Q:v(x)>0}. Then the restriction v|O belongs to
H^1_0(O), and its zero extension back to Q is v.

To prove this, choose phi_n in C^\infty_c(Q) tending to v in H^1(Q), and
put b_n=min(v,(phi_n)_+). These are nonnegative H^1 functions supported
in the compact set supp phi_n, and b_n tends to v in H^1(Q). For fixed
n and epsilon>0, (b_n-epsilon)_+ has compact support in

    supp phi_n intersect {v>=epsilon},

which is compactly contained in O, because v is continuous inside Q.
A compactly supported H^1 function in O is in H^1_0(O): extend it by
zero where it already vanishes near the complement and mollify inside
O. Thus (b_n-epsilon)_+ is in H^1_0(O). First let epsilon decrease to
zero and then let n tend to infinity. The zero extensions are Cauchy
in H^1(Q), and hence their restrictions are Cauchy in H^1(O).
Closedness of H^1_0(O) proves the assertion. No assertion about the
regularity or the number of components of partial O is involved.

## 3. Zero-mean eigenfunction and its two signs: proof of T1

Let W be the real span of the independent u_1,u_2. Integration
I(w)=integral_Q w is a well-defined real linear functional on W:
boundedness of Q and Cauchy–Schwarz give

    |I(w)| <= |Q|^(1/2) ||w||_L2(Q).

Since dim W=2 and the codomain has dimension one, its kernel contains
a nonzero w. Every such w is still an eigenfunction at k^2. Its integral
is zero. It cannot be nonnegative or nonpositive almost everywhere unless
it is zero, so both

    w_+=max(w,0),  w_-=max(-w,0)

are nonzero in L^2(Q). Interior Helmholtz regularity supplies a smooth
representative of w on Q. Therefore O_+={w>0} and O_-={w<0} are bounded
nonempty open sets. Section 2 proves w_+ in H^1_0(O_+) and
w_- in H^1_0(O_-), without requiring a classical trace on either.

They are also admissible tests in the weak equation for w on Q. Testing
with w_+ gives

    integral_{O_+} |grad w_+|^2 = k^2 integral_{O_+} w_+^2.        (3)

Testing with w_- gives the same identity with minus signs on both sides,
which cancel:

    integral_{O_-} |grad w_-|^2 = k^2 integral_{O_-} w_-^2.        (4)

There is no integration by parts over a nodal boundary in this argument.
Applying (FK) to (3) and (4), and using the nonzero L^2 norms, yields

    k^2 >= pi^2 (4 pi/(3 |O_+|))^(2/3),
    k^2 >= pi^2 (4 pi/(3 |O_-|))^(2/3).

Thus each of the two sign sets has volume at least

    V_k := 4 pi^4/(3 k^3).

Because they are disjoint subsets of Q, |Q|>=|O_+|+|O_-|>=2V_k.
No estimate on the measure of the zero set was needed. In particular,
the proof does not assume it has measure zero and does not count
connected nodal components. This proves T1.

The constant is sharp for the abstract, possibly disconnected statement.
Take two disjoint balls of radius a=pi/k and the positive radial first
eigenfunction on each ball, extended by zero onto the other component.
These are two independent real H^1_0 eigenfunctions at k^2. Their
integrals agree by translation; their difference has mean zero.
The total volume is exactly 2V_k. This is solely an interior spectral
example. No physical exterior field, incident plane wave, or equal-data
obstacle pair is supplied by it.

## 4. Check of the native physical input, including all restriction steps

Write p(x)=exp(ik d·x). The full equal-far-field hypothesis makes the
outgoing difference s_1-s_2 zero outside a ball by exterior Rellich
uniqueness. Interior unique continuation then yields U_1=U_2 on E, the
unbounded connected component of the common exterior, and only on E.
Both uses are for the physical solutions in the original class.

The real and imaginary parts of each U_j are independent on every
nonempty open subset of its connected G_j. In fact, a nontrivial real
relation gives Im(z U_j)=0 there for a nonzero complex z. Unique
continuation for this real Helmholtz solution extends that relation to
all G_j. Along x=r d, however,

    Im(z U_j(r d)) = Im(z exp(ikr)) + O(1/r).

Choose r tending to infinity with arg z+kr=pi/2 modulo 2pi. The first
term is then |z|, a contradiction. The connectedness used here is that
of G_j, not of D_j, its boundary, or the whole common exterior.

All sufficiently distant points belong to E, so C_j=G_j\overline(E)
is bounded and open. Every nonempty component Q of C_j is open and
connected. The boundary of E is contained in partial D_1 union partial
D_2. To see this, a point away from those two boundaries has a small
connected ball either disjoint from the common exterior or contained
in one of its components; it cannot be a boundary point of E.

Let V_j equal U_j on G_j and zero on overline(D_j). Smooth original
boundaries and the zero Dirichlet condition give a continuous,
locally H^1 function V_j on R^3. On partial E it is zero: on its own
boundary this is the prescribed value; at a point on the other
boundary lying in G_j, take a sequence from E, use U_1=U_2 there,
and pass to the continuous boundary values. Points on both original
boundaries also have value zero.

For a component Q of an open set C_j one has partial Q subset partial
C_j. Indeed, a point of C_j has a connected ball in C_j, so cannot be
a limit point of a different component. In addition,

    partial C_j subset partial G_j union partial E.

It follows that V_j vanishes on partial Q.

Here is a detailed H^1_0(Q) argument. For epsilon>0, let

    K_epsilon={x in Q: |V_j(x)|>=epsilon}.

This set is compact in Q: it is bounded, and a convergent sequence
in it cannot have its limit on partial Q, where continuity forces
|V_j|=0. The radial truncation

    T_epsilon(z)=(1-epsilon/|z|)_+ z,   T_epsilon(0)=0,

is a Lipschitz map on R^2 identified with C. Choose a smooth cutoff
compact in Q which is one near K_epsilon. Multiplying
T_epsilon(V_j) by this cutoff yields the same function on Q and a
compactly supported H^1 function in Q, since V_j is locally H^1.
It therefore lies in H^1_0(Q). The differential of T_epsilon is uniformly
bounded, tends to the identity at every z!=0, and the two component
gradients of V_j vanish almost everywhere on {V_j=0}. The Sobolev
chain rule and dominated convergence show that these truncated
functions tend to U_j|Q in H^1(Q). Hence U_j|Q is in complex H^1_0(Q).
Its real components are in real H^1_0(Q).

The Helmholtz equation holds against compact tests in Q. By density,
continuity of the energy pairing and the L^2 pairing extends it to
all H^1_0(Q) tests. The independence already proved on every exterior
open subset applies to Q. This verifies all hypotheses of T1 and
recovers the non-strict bound for each physical Q.

For completeness, a distinct pair has such a Q. Smooth one-sided
obstacles are regular open: D_j=int(overline(D_j)). If both differences
D_2\overline(D_1) and D_1\overline(D_2) were empty, their closures
would agree, and regular openness would give D_1=D_2. Thus at least
one difference is a nonempty open set. It is contained in G_j and
disjoint from overline(E), since its points lie in the interior of the
other obstacle. It is consequently contained in C_j. This does not
assert that all of C_j is such a difference; filled cavities remain
included.

## 5. Equality is impossible for the physical connected Q: proof of T2

For the mean-zero w obtained from the real components of U_j, Section 4
gives a continuous global representative before restricting to Q. Its
restriction vanishes on partial Q. Choose any connected component
A of {x in Q:w(x)>0} and any connected component B of {x in Q:w(x)<0}.
Both exist by Section 3 and are nonempty bounded open sets.

The boundary of A can meet Q only where w=0. Indeed a boundary point
in Q with w>0 has a connected small ball in {w>0}, which would lie
in a single component, and could not be a boundary point of A.
Continuity excludes w<0 at such a boundary point. On partial Q
the value is also zero. Therefore w is continuous and zero on
partial A; the analogous statement holds on partial B.

The same compact-superlevel truncation argument from Section 4,
now for the real function w on A or B, proves

    w|A in H^1_0(A),    w|B in H^1_0(B).

Their weak equations and tests give Rayleigh quotient k^2 on each.
Applying (FK) shows |A|>=V_k and |B|>=V_k. This selects just one
component of each sign, and never assumes that there are only finitely
many components.

Suppose for contradiction that |Q|=2V_k. Since A and B are disjoint
subsets of Q, necessarily

    |A|=|B|=V_k,   |Q\(A union B)|=0.

Their test functions give lambda_1(A)<=k^2 and lambda_1(B)<=k^2.
Their exact volumes and Faber–Krahn give the reverse inequalities.
Thus both attain Faber–Krahn equality. By (FK-eq), there are equal
balls B_+ and B_- with

    |A symmetric_difference B_+|=0,
    |B symmetric_difference B_-|=0.

Their interiors must be disjoint: an intersection of two open balls,
if nonempty, has positive measure, contradicting A intersect B empty
and the two null symmetric differences.

It follows that Q is contained in overline(B_+) union overline(B_-).
If a point of the open set Q lay outside that closed union, a small
ball around it in Q would have positive measure outside A union B,
contradicting the displayed exhaustion up to measure zero.

For two balls with disjoint interiors, the interior of the union
of their closures is precisely the union of their open interiors.
When their closures touch, the only additional candidate is their
single point of tangency, but no full neighborhood of that point
is contained in the closed union (a perpendicular displacement leaves
both balls). Since Q is open, it is therefore contained in
B_+ union B_-. As Q meets both balls and is connected, this is
impossible. We have proved strict inequality (2).

This proof neither upgrades equality modulo a null set to literal
equality of A and a ball, nor imports a Lipschitz boundary for A.
Only the null-set rigidity of Faber–Krahn is required; capacity
theory is not used in the topological argument.

## 6. Comparison, independent cross-check, and limitations

The new lower constant 8 pi^4/3 exceeds the former
12 pi^2 (3/5)^(3/2). Their ratio is

    (2 pi^2/9) (5/3)^(3/2) > 1.

The calculation is exact and does not depend on a numerical scan.
For comparison only, two independent eigenfunctions at k^2 imply
lambda_2(Q)<=k^2 by min-max; the classical Krahn–Szego theorem
(source Theorem 5.1.20) gives the same non-strict volume constant.
Its Remark 5.1.21 also states nonattainment on connected domains.
The proof above does not use Courant's theorem or infer a finite
number of nodal components from that cross-check.

The inequality is a necessary condition on the full component Q.
It is not a lower bound on an arbitrary symmetric difference, does
not remove bounded cavities, and does not yield a contradiction for
all possible large or geometrically complicated competitors.
No quantitative gap above 2V_k is claimed for connected Q, and no
optimality claim is made for the physical multiplicity-constrained
class. The disconnected equality example is not a counterpair for
the prescribed plane-wave scattering problem.

No numerical or native verification was run in this independent
derivation. The candidate and its source interface remain subject
to fresh verification. The original alternatives remain unresolved.

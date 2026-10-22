# Strict complete-wall current cost for the actual phase connection

Main personal derivation, 2026-10-13 04:22 UTC. UNVERIFIED candidate.
This uses the explicit whole-source tensor reconstructed in MAIN02 and
C2 continuation01(C2c.41), whose scope is checked below. It adds a strict
compact-wall gap to C2's non-strict nuclear-norm bound, not a uniqueness
claim or an asserted novel theorem. Fact_search was performed before
this derivation. No mathematical computation was used.

Fix the ORIGINAL smooth compact complete wall Gamma, own connected fluid,
unit plane p, and q=partial_nu U. Set j=Im(conjugate(q)grad_Gamma q).
All vectors are real; sym(a tensor b)=(a tensor b+b tensor a)/2.
The complete derivative Green identity and complete pressure-force identity
give, retaining their plane/source terms,

 C=int_Gamma sym(nu tensor j)
  =k^3/(16pi^2) int_S2(omega tensor omega-d tensor d)|F|^2.       (M7.1)

This identity is the exposed entrance, not an accepted new fact. The
pressure-force entrance is accepted edce6d1507222d53 at its stated scope;
MAIN02 derives the derivative identity without any additional illumination.
No cut wall, new response, or hidden-fluid identification is made.

## 1. Exact nonnegative deficit

Nonzero continuous physical F implies that the restriction of C to d-perp
is positive definite, while d.C.d=-k Fgap<0 and tr C=0. Thus C has two
positive eigenvalues and one negative eigenvalue -r. Fix a unit negative
eigenvector e. Let t(x)=e.nu(x), e_T=e-t nu, and h(x)=|e_T|.
Since j is tangential,

 2r=-2 int t(e_T.j),
 Delta_Gamma:=int|j|-2r
   =int [|j|+2t(e_T.j)]
   >=int [1-2|t|sqrt(1-t^2)]|j|>=0.                          (M7.2)

Every term is integrable and continuous; no phase chart or division by q
is used. The bracket vanishes only when |t|=1/sqrt(2). The equality
condition additionally requires j to point against t e_T wherever j!=0.

## 2. Compact original geometry forces strictness

The linear height e.x has a maximum on the compact smooth wall. At any
maximizer the normal is parallel to e, so |t|=1. Choose an open wall
neighborhood O on which |t|>sqrt(3)/2. Then

 1-2|t|sqrt(1-t^2)>1-sqrt(3)/2=:c0>0.                       (M7.3)

The actual current j cannot vanish identically on any nonempty wall open
set. Indeed q cannot vanish on such a set, by zero Dirichlet plus zero
Neumann Cauchy uniqueness and the nonzero unit plane at infinity. If j=0
there, choose a connected smaller patch where q!=0; the smooth local phase
of q has zero tangential gradient, hence is constant. For that phase theta,
w=Im(exp(-i theta)U) has zero Cauchy data on this patch. Local zero extension
and elliptic uniqueness imply w=0 in the connected own fluid. But at
infinity w=sin(k d.x-theta)+O(1/|x|), which cannot vanish identically.
This is the open-patch source-rigidity mechanism, not a claim that every
pointwise source jet has already passed the current native review.

Consequently int_O|j|>0. Combining with (M7.2)--(M7.3) gives

 Delta_Gamma >= c0 int_O|j|>0,
                    int_Gamma|j|>2r.                       (M7.4)

If the source-rigidity entrance is taken from an accepted statement, its
precise hypotheses must be retained. The elementary Cauchy argument above
explains its use and does not assume analytic boundary. No bound uniform
over all geometries/fields is claimed: the positive integral in O depends
on the actual complete wall and actual source.

## 3. Paid phase-connection consumer and limits

For the specific normalized-phase vector H_epsilon=J_U/[k(|U|^2+epsilon^2)]
with fixed smooth base/scalar, MAIN04 and C2c.38--39 derive the actual
wall-layer lower cost. If its multiplier coefficient c equals one on the
whole wall, (M7.4) yields

 liminf N_epsilon >= r/k+Delta_Gamma/(2k)>r/k>=Fgap.          (M7.5)

If c=1-eta with the actual collar cutoff, the honest bound is

 liminf N_epsilon >=r/k+Delta_Gamma/(2k)
                         -(1/(2k))int eta|j|.              (M7.6)

No sign or smallness is inferred for the subtraction without estimating
it for the actual field. Interior vortices, if in the counted region, add
MAIN05's conditional costs; they are not assumed to exist. Critical wall
points remain covered only by a global lower bound from exhaustion.

For a two-wall same-data pair, the SAME measured C and r occur, but each
wall has its own positive Delta_Gamma. These are same-sign necessary
costs, not contradictory signs. This strengthens the diagnosis of the
specific phase-vector architecture. It neither supplies the independent
upper comparison for the accepted84c2 budget nor excludes nonsingular
current/angular interpolation. N/X/CB/SC remain OPEN.

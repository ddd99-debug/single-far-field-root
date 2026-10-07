# Root exploration: polynomial graphs and finite atoms

Status: independently derived candidate, not fresh-verifier accepted and
not a premise of M79, M80 or the already-running graph-trace author input.
This note records actual mathematical work while those processes run.
It is an auxiliary specialization, not an original-goal result.

Proposed exact claim. Let f be a real polynomial in two variables with
degree at least two. A nonzero finite sum of distinct real plane waves

    W(y,z)=sum_{j=1}^N c_j exp(i[y dot xi_j+z p_j])

cannot vanish on an open patch of z=f(y), provided the distinct frequency
pairs (xi_j,p_j) give pairwise nonconstant polynomial phase differences on
that graph. This condition holds for all distinct pairs when f has degree
at least two: if p_j differs, the nonlinear highest-degree part survives;
if p_j agrees, the nonzero xi difference gives a nonconstant linear part.
In particular this includes finite atomic strict-cap Helmholtz waves.

Candidate proof. The trace is entire in y in C^2. Its vanishing on a real
open patch implies its entire vanishing, by the real-analytic identity
theorem followed by holomorphic continuation. For each pair of phases,
let H_jl be the highest nonzero homogeneous part of their polynomial
difference. Choose a real vector v avoiding all the finitely many sets
H_jl(v)=0. Such a vector exists because each is the zero set of a nonzero
real polynomial and a finite union cannot cover R^2. Restrict y=t v.
The resulting phase polynomials P_j(t) have pairwise nonconstant differences.

For every pair, write a_jl t^m_jl for the leading term of i(P_j-P_l), with
a_jl nonzero complex. Choose theta so
Re(a_jl exp(i m_jl theta)) is nonzero for every pair. Only finitely many
angles are forbidden. Along t=s exp(i theta), s positive and tending to
infinity, the real parts of all exponent differences have fixed nonzero
eventual signs and divergent magnitudes. Consequently there is a unique
maximal real exponent, and the ratio of every other exponential to it
tends to zero. Divide the identically zero finite sum by that exponential
and take the limit to obtain that its coefficient is zero. Remove that
term and repeat. All c_j are zero, a contradiction.

This argument also gives independence over polynomial amplitudes, by
using that an exponential separation dominates every polynomial ratio
along the same generic ray. For a finite angular jet distribution the
amplitude of each exponential is polynomial before graph restriction.
The conclusion would then only be that each restricted amplitude is zero.
It does not automatically exclude a polynomial amplitude divisible by
z-f(y) while satisfying the shifted Helmholtz equation

    Delta A+2 i (xi,p) dot grad A=0.

That additional divisibility/PDE step is unproved here. Nor is any passage
from finite atoms to general finite-order angular distributions supplied:
arbitrary finite-prefix annihilators from M80 do not give an exact full
trace kernel by a bounded compactness argument.

The proof uses the global polynomial phase, permitting complex rays of
unbounded size. A merely local real-analytic graph need not extend to all
those rays. Thus even an accepted finite-atom polynomial-graph result would
not establish LG for a general analytic critical graph, a bounded complete
strict-cap wall, or the physical exterior-field bridge. No supporting
finite scan or fitted asymptotic is being promoted into an infinite claim.

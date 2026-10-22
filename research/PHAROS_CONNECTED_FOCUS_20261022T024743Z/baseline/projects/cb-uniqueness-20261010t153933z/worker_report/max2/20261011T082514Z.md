# max2 controlled round 9 — complete formal recurrence and convergence barrier

Timestamp: 2026-10-11 08:25:14 UTC.
Project: cb-uniqueness-20261010t153933z.
Stage: 20261011T061631Z. Execution backend: PHAROS.
Assignment: complete circular recurrence for the exact analytic fourth/fifth walls.
Status: AUTHOR_COMPLETE_CANDIDATE, UNVERIFIED, NOT_SUBMITTED.
New accepted facts this round: **0**. Current route worth continuing: **yes**.

## Work completed

Independently checked MAIN_05 against native fact 9186596065d1c965, after
fact_search and complete fact_get proof readback. The proposed support
cone survives the entire triangular block, every power in nonlinear wall
substitution, and every actual periodic kernel. The construction is now a
complete author proof, not a finite-jet extrapolation.

For the exact walls f_1=a_1 t^4 and
f_2=a_2 t^4+epsilon cos(r theta)t^5, with D=a_2-eta a_1<0, set
b=-8D/(kappa^3 zeta) and mu(x)=sqrt(1/4+b(x+1)(x+2)).
If n in 3N has integral m=mu(n) and
mu'(x)>=r/3+delta on [n,infinity), delta>0, the candidate gives a unique
normalized formal solution with leading e^(im theta)H_n and support
m+qr, |q|<=floor((degree-n)/3).

At l=n+3j, varying the new H_l amplitude produces exactly
K_l T_l A_l in the compatibility at l+3, where
K_l=cos(l alpha)kappa zeta l/[8(l+1)(l+2)].
All other terms are already determined. A p-displacement wall term with
a fifth factors costs 3p+a degrees and shifts at most ar. At degree
l+3 its full shift count is at most j. Thus every true periodic kernel
lies outside the forcing cone and is unforced before its coefficient
is set to zero. The retained denominator is at least
3kappa^2 delta j mu(l).

The complete formal solution space above this threshold is also described:
it is the coefficientwise product of two complex seed parameters for
every later admissible degree q. Each true periodic kernel is therefore
retained as an independent seed, not silently eliminated. Earlier seeds
have no degree-q Fourier component at +/-mu(q), so those coefficients are
exactly the two new seed constants times H_q.

## What the convergence work actually establishes

A simultaneous Fourier/polynomial l1 majorant controls all of the following:
canonical transverse inversion, fixed-ray reconstruction, every nonlinear
wall substitution, full tangential differentiation, and the delayed
resonant solve. It gives, for each tau>=0,

  ||V_(n+s)||_(tau,m) <= [C_tau(n+1)^2]^s s!,

with C_tau independent of n when the printed parameters and delta are
fixed. The full theta-strip norm additionally costs exp(tau mu(n)).
This is a Gevrey-one coefficient bound. The radius
1/[C_tau(n+1)^2] belongs to the factorially divided series, not to V.
No positive ordinary transverse radius, even for a single normalized
seed, has been proved.

An exact test isolates the loss left by this estimate. If the independent
preceding input V_(l-1) is varied by e^(iell theta)H_(l-1), the unchanged-
frequency coefficient of the new A_l is multiplied by

  Q_l(ell)=[(k^2+lambda_ell)^2+6kappa^2 lambda_ell]
           /[4kappa l*kappa^2(mu(l)^2-ell^2)],
  lambda_ell=kappa^2(1/4-ell^2).

For ell=m+r(j-1), l=n+3j, and c=r/3,

  Q_l(ell)/l -> kappa c^4/[4(b-c^2)]>0.

This is an unbounded raw row even on the strict cone and at one fixed
analytic radius. It is NOT a divergence lower bound for the actual
sequence: the preceding coefficients obey polynomial correlations,
and an immediate earlier free amplitude produces T0 H_(l-3), rather
than an independent H_(l-1). The exact correlated block estimate is
the first missing analytic step.

A second direct attempt flattens both walls by
u=Y-a_1X^4 and v=-zeta X+cos(alpha)Y-a_2t^4-g(theta)t^5.
The complete transformed PDE is written, retaining all principal,
mixed theta-normal, and g'' terms. After W=uvH, its leading homogeneous
operator has growing polynomial kernels. No bounded analytic elimination
of their complement or applicable finite scalar Fuchsian theorem has
been obtained.

If there are infinitely many admissible q, the completed formal basis
also shows that unrestricted formal seed sums need not converge:
c_(q,+)=exp(q^2) has an uncancelled degree-q Fourier coefficient
exp(q^2)H_q. Such series fail uniform normal convergence on every positive
full-circle sector. This is conditional on arithmetic infinitude and
does not settle convergence of a single normalized seed.

## Deliverables and published evidence

All research artifacts are in
stages/20261011T061631Z/results/max2/round9/:

- STATEMENT.md and PROOF.md: complete coherent formal-space candidate,
  including the factorial estimate, all kernels and conditional consequences.
- CANDIDATE.json: exact reviewable payload with predecessor
  9186596065d1c965 and no external theorem dependencies.
- CONVERGENCE_BARRIER.md: exact raw row, its logical limitations,
  and the full flattened PDE.
- SCOPE_SOURCES.md, CANDIDATE_READY.json, PREDECESSOR_READBACK.json:
  source/scope ledger, canonical hashes and actual accepted-premise readback.
- INITIAL_DERIVATION.md: promptly saved initial independent block audit.
- downloads/1810.06349v1.pdf and .txt: exact source and one extraction.
- BACKEND_EVIDENCE.json: real tool provenance and the unsupported CLI
  version-query response; no installed version is invented.

Global findings:
f53b54020521bc1a (initial block audit),
e4cf94e457a440fb (raw-norm countertest),
a62b56dfacf73c0d (two analytic-attempt failure synthesis),
1aa5f2a21d3f0528 (full candidate statement and proof).

Canonical SHA256:
STATEMENT.md a931dff247bef91d120a0e272d07d04ff5112c08c2c13d15c25c0b6d6a60159f
PROOF.md cf9218805fe8222ea81e611a7e070d06be6ed4acadfd80de1033245f1cab800c
CANDIDATE.json eb2d0b63daa77ed3f77111c8ca607e177fdda6b0cde0665fc5f0533126fdb750

## Source and correctness status

Read the binding problem/guidance/stage packet and four companions.
MAIN_05 was author-exposed advice and was re-derived; this is not a blind
review. Native fact 9186596065d1c965 is the only consumed verified premise.
The Lastra--Tahara arXiv:1810.06349v1 definitions and Proposition 3 proof
were read to compare majorant mechanisms. Their theorem is not invoked:
the requisite scalar reduction and regular-singularity hypothesis have
not been established. C076/C084 are not newly imported or newly credited
as full reads.

No native fact_submit call was made, exactly as this round's TASK requires.
No verifier verdict, accepted fact, formalization, expert review or
independent nonauthor reconstruction is claimed. Main may allocate a
later native submission turn for the complete candidate.

## What this changes for X, and what remains open

The local model has no later algebraic compatibility obstruction under
the strict support-cone hypothesis. If infinitely many admissible degrees
exist, this candidate pays the FORMAL existence premise in the accepted
compact-space limitation. It does not pay its actual-germ premise.

The next work should estimate the correlated entire three-degree block,
retaining radial and harmonic components, in an analytic scale with
explicit n dependence. A uniform family synthesis estimate is a further
question after individual convergence; even that would still need an
actual fluid-slice relation, legitimate restriction/continuation, and a
consumer excluding the fixed coefficient-one plane wave in the common
incoming channel. A proper abstract space alone does not supply that
consumer.

Route worth continuing: **yes**. The formal algebra is now sharply
separated from the remaining analytic problem, and all genuine kernel
freedoms have an explicit description. This is a useful bounded
intermediate candidate, not a general bridge. The small
n=3,b=3/80,r=1 diagnostic is not covered. No new arithmetic/root/mode/donor
search or physical matching construction was performed.

General N, X, CB and SC remain **OPEN**.

## Round boundary

This is the one authorized controlled native round 9. No helper,
mathematical computation, verifier or process is in flight. No model,
account, Git, project or Goal state was changed; no outward messages
were sent. This report closes this worker assignment and does not stop
the main stage, reset its clock, or authorize another round.
Original shutdown reserve remains 2026-10-11T14:18:05.888300+00:00;
absolute stop remains 2026-10-11T14:21:05.888300+00:00.

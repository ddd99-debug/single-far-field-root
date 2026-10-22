# Self-audit and targeted falsification

AUTHOR_UNVERIFIED. These are author checks, not a verifier verdict.
One integrated statement/proof is proposed; none of its internal steps
has been separately promoted or treated as an accepted fact.

| Obligation | Exact treatment | Author assessment |
|---|---|---|
| Original data | S definitions; P §§3.2, 4.1, 5 retain fixed \(k,d\), exactly unit \(p\), complete complex FF4 | Retained |
| Real material space | S (D1); P real density/Mosco proof is complexified componentwise | No one-phase substitution |
| Strong recovery | P §2.1, smooth-neighborhood diagonal approximation | Paid internally |
| Weak body condition | Support-function compact-interior inclusion, P §2.2 | Uses actual convexity |
| Weak screen condition | Nonempty projected fibers plus estimate (2.2) | Both traces retained |
| Edge of screen | Explicit logarithmic tubular capacity cutoffs (1.2)--(1.4) | No a.e.-only edge shortcut |
| Capacity versus volume | P §1.4; screen has positive capacity although zero volume | Correct space distinguished |
| Line/point limits | Zero capacity proved using the same cutoff argument | Free field handled separately |
| All outgoing modes | (3.1)--(3.4) at every degree; full extension (3.8) | No resonance exclusion |
| Limit inverse | Coercive-plus-compact form and actual zero-kernel proof precede uniformity | No circular inverse assumption |
| Connected complement | Nearest-point separating ray proof, P §3.2 | Valid for all convex dimensions |
| Uniform unknown budget | Contradiction after compact convex Hausdorff extraction, (3.11) | Independent of matching data |
| Whole field | Full \(H^1(Q)\) strong convergence (3.12) | Includes material and gradients |
| Entire source | All ambient tests in (3.13), fixed support cutoff | Includes both face and edge reactions |
| Native entrance | f0504 parts 1 and 5, exact response/volume hypotheses | Unknown confinement derived |
| Sphere continuation | Exact P1/P2, \(\mathbb C^*\times\mathbb C\), all positive radii, both axis values | No smooth-limit assumption |
| Nonsmooth wall | Lipschitz convex boundary trace of the analytic continuation; positive area of patches | P §4.3 |
| Screen consumer | Identical analytic field on both sides, zero traces, positive planar area | Not inferred from old smooth-obstacle theorem |
| Center location | Compare off \(c\); connected open complement minus a point | No trace at the singular center |
| Reference-ball limit | Per-index nonzero shell eigenfunction, universal volume lower bound | No nonzero limit silently inserted |
| Ordinary topology | Both Mosco conditions from filled-core spherical squeeze | Relative C0 proved internally |
| Known topology | Squeeze theorem still requires legal CB; smooth radial and ambient-image cases explicitly checked | No claim for arbitrary closed sets |
| Global scope | Only convex unknown competitors near a fixed sphere | General CB remains open |

## Concrete stress tests

**Flattened ellipsoids refute the a.e.-only substitute.**
Take
\[
B_\epsilon=\{(y,z)\in\mathbb R^2\times\mathbb R:
                    |y|^2+z^2/\epsilon^2<1\},
\quad K=\{|y|\le1,\ z=0\}.
\]
These are smooth convex bodies and their closures converge to the disk.
The condition “zero a.e. on \(K\)” is vacuous and would allow \(v=1\).
But on the fixed disk \(|y|\le1/2\), every weakly bounded
\(v_\epsilon\in V(B_\epsilon)\) satisfies
\(\|\gamma_0v_\epsilon\|_2^2
\le\epsilon\|\partial_zv_\epsilon\|_2^2\to0\).
It cannot converge weakly to 1, whose trace is 1. Thus the naive
substitute is refuted. This is not a physical matched-pair example.
The theorem's capacitary space passes this test.

**Ellipsoids collapsing to a segment do not leave a screen condition.**
For \(B_\epsilon=\{x_1^2+(x_2^2+x_3^2)/\epsilon^2<1\}\), the limit is
a line segment. The logarithmic tube cutoff has vanishing \(H^1\)
cost, and the limiting variational space is all \(H^1(Q)\).
No positive-capacity conclusion is transferred from the disk case.

**A tiny shell field cannot defeat the final volume argument.**
Multiplying any nonzero Dirichlet eigenfunction by an arbitrarily small
complex scalar preserves (5.5). The factor \(\|w_j\|_2^2\) cancels at
each fixed index in (5.6). Thus the argument survives sequences of
nonzero actual shell fields tending strongly to zero, without
altering their incident normalization or declaring a nonzero limit.

**Highly oscillatory smooth known walls test the topology.**
The spherical squeeze proof never estimates \(D\Phi\), curvature,
surface area, or analytic width. Even when those quantities diverge,
the inner ball gives weak closure and the outer ball gives recovery.
An arbitrary Hausdorff-near material without the inner filled core
would not supply this proof; that broader topology is not asserted.

**Historical nonconvex or altered-load constructions remain in scope
as warnings, not counterexamples to this theorem.**
The task's thin-channel/hollow-body diagnostics lack convexity.
R019 auxiliary entire incident fields are not the fixed original
\(p\); its full pure-plane construction retains common extra materials
and is not a convex strictly inner competitor. No part of those
constructions is deleted to claim a contradiction. This comparison
uses the supplied scope cards, not a new review of their original files.

Status of the proposed complete theorem after these checks:
**not_refuted by the author checks; still AUTHOR_UNVERIFIED.**
This status is not evidence of verifier acceptance.

## Execution boundaries

No fact_submit, verifier invocation, retry, new agent, mathematical
computation, Goal/model/account change, private memory access, direct
root/fact/GM backing-file edit, other-project/C158 access, or external
communication/publication. Public mathematical literature queries were
read-only. New files are confined to this author packet and the required
timestamped worker report; a native GM finding carries the complete
author evidence and is read back through gm_get.

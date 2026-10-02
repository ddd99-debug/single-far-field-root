# C099 / T004 / bounded AUTHOR A

Terminal verdict: CHECKPOINT.

CB: UNRESOLVED. SC: UNRESOLVED. Contribution class: NO_NEW_TERMINAL_BRIDGE. Reviewer/verifier status: NOT_SUBMITTED. All scattering numbers are UNCERTIFIED.

The assigned joint-wall construction was attempted on a concrete finite, nonspherical, asymmetric two-lobe radial family. Both complete materials were varied by real controls. The coefficient-one incident plane was fixed, and the inner response was recomputed at every geometry using a small outgoing ring-source approximation to the exact PDE/BIE. There was one24-step nine-parameter experiment, resolution checks on its two endpoints, and one pointwise outer-wall countertest at those endpoints; no parameter scan or large scattering optimization.

| subgoal | outcome |
|---|---|
| finite legal nonspherical SC geometry, whole-path gap and real cost | proved by elementary inequalities and exact rational bookkeeping; PROOF.md |
| complete original-plane forward equation and matching meaning | specified and reconstructed; standard supporting interface, not a new theorem |
| actual nonlinear second-phase attainability | not proved; sampled response reductions only |
| whole boundary/mode error, contraction threshold and distinct exact zero endpoint | not obtained |

At401 angular samples, trace RMS changed from .98235858435 to .79188675490; perpendicular-phase RMS changed from .78337396589 to .59167135517. This was a finite nonlinear update of the approximate physical response, not a derivative-only claim. The maximum trace grew from1.36160 to1.41875, and the separately computed physical far-field mismatch moment grew from336.38129202 to390.66386443. The lead's two flux identities agreed to the reported numerical accuracy. Thus the chosen trace objective gave misleading progress toward physical matching.

Even a relaxed pointwise real outer adjustment over radial gaps[2.3,5.5] left endpoint RMS about .5276 and maximum .9686. It selected a range endpoint on62/81 rays and had adjacent jumps about3.2. It is neither a legal smooth outer wall nor a proved global minimum. This is a useful failure of this attempted mechanism, not an exclusion of the whole family or of analytic/weighted actual-residual control.

All trial paths stay in a box with exact Euclidean wall separation >.12/k. Exact decimal-rational bookkeeping gives cumulative integrals of maximum normal speed <6.989/k for the inner wall and <8.233/k for the outer wall. These substantial finite costs do not establish small-control correction or convergence. Seven endpoint controls lie on box faces.

The missing link in the computational evidence is a rigorous complete boundary residual and boundary-to-field error estimate. Resolution agreement, tiny sampled inner-wall errors, and flux consistency are not replacements. No numerical root, exact same-data pair, global obstruction, new inverse, nonzero degree or full one-phase collar has been asserted.

First open arrow: controlled nonlinear elimination of the WHOLE actual second-phase residual at a legal, distinct, positive-gap endpoint. The bounded family attempt has not closed it.

Reproduce from RESUME.md. Exact scripts, source coefficients, raw residual arrays, numerical inputs/outputs, failed command records, public sources, read hashes and geometric arithmetic are retained. No authors/reviewers were launched by A and no requests remain owned by A. The lead retains all stage and pause decisions.

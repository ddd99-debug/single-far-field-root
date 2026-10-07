# A substantive finite checkpoint — 2026-10-02

Terminal verdict for this checkpoint: CHECKPOINT. Research remains bounded and author-side; no new terminal bridge. All numerical values below are UNCERTIFIED floating-point diagnostics, not a near-root or exact obstruction.

## Concrete geometry, source and controls

See INITIAL_DERIVATION.md and code/joint_mfs.js. Initial dimensionless walls are R_-=4(1+.45P2+.12P3), R_+=R_-+3.5. The actual source is the coefficient-one exp(iX_z) sound-soft problem on the entire INNER wall, with only its scattered part outgoing. A complete combined-potential BIE is specified; MFS approximations solve -p on the inner wall anew at every shape.

Joint real control box: a in [3,6], alpha in [.25,.65], beta in [-.25,.25], delta in [-.15,.15], g0 in [3.3,4.5], g1..g4 in [-.25,.25]. R_-=a(1+alpha P2+beta P3+delta P4), R_+=R_-+sum(g_l P_l). Its whole-domain bounds are R_->=.825, radial gap >=2.3, and |d_t R_-|<=29.7. Both walls are positive smooth radial spheres and hence SC. Euclidean separation is at least

    2.3/sqrt(1+29.7^2/(.825*3.125)) > .12

in scaled coordinates. This bound applies to every point of every piecewise-linear control path in the box; there are no shared walls or diagonal endpoints.

## First nonautomatic computation and its outcome

A bounded 24-step, nine-real-control experiment reduced the complete sampled complex trace angular RMS. Independent 401-angle response checks give:

| diagnostic | initial | after joint changes |
|---|---:|---:|
| complex trace RMS | .98235858435 | .79188675490 |
| maximum trace | 1.36160376 | 1.41874925 |
| perpendicular phase RMS using actual inner-field q | .78337396589 | .59167135517 |
| physical relative-flux/far-field-energy moment | 336.38129202 | 390.66386443 |

The geometric endpoint is z=(5.6102224336505575,.6228378347626219,.25,-.15,3.3,-.25,.25,-.25,-.25). Its sampled radial gap is 2.8..3.8. Six real controls are on box faces. The cumulative scaled parameter path length is 5.10800277183. No contraction factor, full second-phase inverse, small correction cost relative to residual, or exact limit has been established.

## Strongest countertests

The lead's flux diagnostics were tested using TWO separately recomputed actual-obstacle MFS solves. The actual-inner current moment is about 1.2e-13 initially and -7.7e-10 at the endpoint. The relative identity defects are about 2.2e-12 and -1.5e-9. Its nonnegative physical mismatch INCREASES by roughly16.1%, while angular trace RMS decreases. Thus the observed descent is not evidence of approach to complete same-data matching. These agreement values are numerical consistency tests, not exact certificates.

Allowing independent pointwise real radial adjustment on every sampled ray in the much larger gap interval [2.3,5.5] gives a relaxed endpoint RMS .5275964 and maximum .9686367. It chooses a range endpoint on62 of81 rays and jumps almost3.2 between neighboring rays. This is not a smooth complete outer wall and not a verified one-phase branch. The second-phase residual remains order one even in this relaxation. The minimization is not an exact global lower bound.

## Error and scope boundary

Source placement/resolution checks at64/72/80 rings agree at the reported trace digits. A96-ring final flux solve has sampled inner-wall max error2.98e-9. Nonetheless no rigorous whole-boundary C1 residual bound, ring-quadrature tail bound or boundary-to-field error propagation has been assembled. Numerical results remain UNCERTIFIED. In particular no sampled q minimum is a whole-wall nonvanishing certificate; q=0 always retains the full complex equation.

The newly staged MATH-004 MASTER_DERIVATION and PREN2_MEMBERSHIP_AUDIT have been read. Its density distinction is respected and not claimed new. No historical inverse, degree, PRE-N2 membership/collision equivalence or source-specific continuation is imported.

First open arrow: obtain a controlled nonlinear correction of the WHOLE actual second-phase residual to zero at a legal positive-gap endpoint for this family. This experiment has not closed it. Reproducible code and raw values are in code/ and logs/; the finite branch is being closed with its limitations preserved, not extended into an optimization scan.

Append correction: the endpoint has SEVEN controls on box faces (indices2..8), not six. The reported radial geometry and numerical values are unchanged. The exact upper-bound formulas for integrated maximum normal speed evaluate diagnostically to6.98894/k for the inner wall and8.23208/k for the outer wall; these are substantial finite control costs, not a small-control estimate or convergent iteration bound.

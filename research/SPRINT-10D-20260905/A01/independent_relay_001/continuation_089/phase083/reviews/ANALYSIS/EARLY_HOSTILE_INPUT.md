# Early concrete analysis review — 2026-09-30

This note reviews the actual A2 numerical packet saved before the full certificate. It does not review a nonexistent theorem or promote a sampled solve. Source and data bytes are frozen in `early_snapshot/` and bound by `A2_EARLY_DIAGNOSTIC.json`.

## Concrete checks

The A2 geometry is the complete radial solid about each own center. For the claimed full coefficient box, the stated estimates give a strictly positive origin-star numerator 5.9241, positive own/exclusive clearances and Hausdorff separation at least1.69 in normalized coordinates. The actual saved candidates have zeta=0 and their beta values stay in the box. This is a family restriction for discovery, not a reduction of arbitrary obstacles.

The outgoing trial sources lie only at their own centers, inside their own solid. The local incident wave, center phase and translated far field are consistent, and all reported f norms carry the required 4pi factor. Independent reconstruction from the saved arrays reproduces 190.42327482006064 → 187.99937052100984 → 185.2287577033116 → 183.27943179385613. This arithmetic consistency is UNVALIDATED physical evidence: the same quadrature samples do not certify a continuous norm.

## Exact first open implication in the early code

At `current_response.py:31`, `ur.append(...)` computes the radial derivative of the finite outgoing trial. At line35, the column right-hand side uses this trial derivative. The first unproved implication would be:

> These columns equal, or rigorously enclose, the true current physical shape Jacobian.

To make that implication valid, a physical column error must account for both the primal normal-trace error and the derivative trial's continuous complete-wall residual. An L2 bound on the primal normal-trace error is not automatically an H1 bound on the derivative boundary discrepancy. A separate valid mapping estimate can close this, but is not provided in the early numeric packet. The code's UNVALIDATED label correctly avoids the unsupported implication; this is a missing certificate, not a refuted mathematical claim.

Direct disjoint old/new full physical norm enclosures can instead certify a step without first claiming a uniform Jacobian inverse or a global Hessian bound. An explicit outgoing predictor is a valid trial on a new wall if all its singularities remain inside that wall; this does not evaluate an unknown physical field inside material. This is the same analytic feedback mechanism as phase074, with new geometric/numerical inputs still requiring their own enclosures.

## A1/A3 early algorithm boundaries

The nascent A1 derivative certificate explicitly distinguishes the exact whole-wall defect of its finite source from the remaining primal error and reciprocal mapping estimate. That scope is appropriate; no complete A1 proof has yet been reviewed.

The A3 adjoint probe is explicitly UNVALIDATED. Its direct radial-control check has consistent sign and conjugation. If its decimal w coefficients become a carrying test function, their actual norm must be enclosed rather than set to1 because a floating normalization was used. The full density bound must include both primal and adjoint normal-trace errors, including their product. No full-space obstruction has yet been accepted.

Reviewer wrote no author proof or repair. All proposed carrying bridges must be supplied by authors and reviewed on frozen bytes.

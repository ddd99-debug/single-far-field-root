# Dependency boundary

AUTHOR_RESEARCH, pending independent native review of the WHOLE candidate.

1. `carried_candidate_001/` contains the exact unchanged statement, proof,
   dependencies, scope, unproved boundary, carrying foundation, and freeze
   receipt of candidate_001. Its complete proof is consumed for the actual
   regional source estimate and the Green pairing. Every carrying old
   physical result and its assumptions are included there. Old correctness
   labels and the author's conclusions are not proof premises.
2. The only further mathematical input is the complete spherical harmonic
   decomposition on the unit sphere, with eigenvalues \(\ell(\ell+1)\).
   Its precise consequence used here is: an \(H^1(S^2)\) function
   orthogonal to degrees 0 and 1 has Dirichlet energy at least six times
   its squared \(L^2\) norm. This follows by expanding its energy and norm
   in the full orthonormal spherical harmonic basis.
3. Zero extension of \(H^1_0(\Omega)\) belongs to \(H^1(\mathbb R^3)\);
   this follows by extending compactly supported approximants by zero.
   Fubini and the polar-coordinate energy formula apply here because
   the shell is bounded away from the origin.
4. The group projections and their nonzero incident fields are proved
   in `PROOF.md`. They use only symmetry covariance and linearity of the
   same actual exterior problem. There is no uncontrolled inverse,
   missing eigenspace, spectral truncation, or high-frequency asymptotic.

The conditional source-cycle construction, analytic-density premise L,
and multipole estimate W in the research notes are NOT dependencies.
No external paper retrieval declined by the activation client is consumed.

Reproduce the new corollary by checking the two explicit projections and
adding the angular energy to the radial-only inequality already proved.
The source identities and threshold polynomial checks can be reproduced
with `node results/c154/scripts/exact_checks.cjs`; those checks are
author-side exact algebra, not independent proof verification.

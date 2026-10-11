# Round12 whole-candidate audit and freeze

Status: AUTHOR AUDIT ONLY. UNVERIFIED; no fact_submit is authorized this
round. The sole verifier allocation belongs to max9. No independent
reconstruction, expert review, or formalization is claimed.

The complete round11 source manuscript was copied unchanged into
round11_frozen/. Its SHA256 is
c6c260572ca180e61d13e54d447ae644fd3f5126d419b3bd8cec4f99a0d1e164,
matching TASK.md. The matching statement, proof, payload, source ledger,
scope tests and boundary screen were also frozen. The original round11
files remain unchanged. ROUND11_FREEZE_MANIFEST.json records exact bytes.

## Author correction in the next eligible payload

One factor-two bookkeeping error was found in the positive-measure proof.
On the closed level set E_j the pointwise bound is

    |h_d^+(theta)|+|h_d^-(theta)| <= j^(d+1).

It implies that EACH separate supremum is at most j^(d+1), and therefore
their SUM is at most 2j^(d+1). The last application of hypothesis (7)
must use M=2j and R=1/j, rather than M=j. The pointwise sum does not in
general bound the sum of two suprema by the same number.

GOURSAT_REACHABLE_ANALYTIC_LIFT_v2.md and GOURSAT_PROOF_v2.md contain
only this correction and its one-sentence justification. The complete
statement, all five conclusions, explicit estimates, predecessors,
external_refs and mathematical scope are unchanged. This is an author
repair before submission, not a verifier rejection. The v2 payload is
GOURSAT_CANDIDATE_v2_UNSUBMITTED.json; its SHA256 is
869bff7d83ed827be2e3cfc07bc08e3d5547e0f92cc6cb3303a862cb2d93510d.
The integrated v2 manuscript SHA256 is
827019f28c46983e4906ec11e57436590b3a8bffc6e79c0e98f18b9e1a4eb721.

## All assertions audited

1. Formal synthesis: every application of I raises both nonnegative
   complex transverse exponents. Fixed-degree coefficient extraction is
   finite, even for initially smooth angular data. Applying 4 partial_z
   partial_w to the integrated equation recovers the original circular
   PDE. The pure projection is an inverse on the solution space.
2. General analytic estimate: a convolution path starting at z^a w^b
   has denominator at least 4^j(a+1)_j(b+1)_j. Summation with the full
   variable coefficient gives the two-factorial estimate, the stated
   angular strip loss sigma_rho, and convergence of derivatives on
   smaller products. No projected zero-wall inverse is used.
3. Both complete wall maps: polynomial substitution retains every
   displacement multiplicity and every fifth-wall Fourier shift. The
   coefficient l1 algebra yields the stated bounded maps at the precise
   radii (3). Their joint Banach kernel is closed. This is not a fixed
   angular L2 restriction relation.
4. Reachable estimate: the COMPLETE all-seed classification in fact
   c3b12ad171482057 gives |ell|<=mu(d) at each degree, including both
   signs and every later kernel. On a pure degree q source the improved
   denominator is j!(q+1)_j, yielding the exponential bound (13).
   The displayed D_(rho,n), chi_rho and c_b bound every term of (14),
   uniformly in truncation order. This is not inferred from Gevrey-one.
5. Arc and positive-measure lifting: at m=2N interpolation nodes,
   chord spacing is at least 2L|j-h|/(pi m), and the denominator product
   is at least [2L/(pi m)]^m j!(m-j)!. The numerator is at most 2^m.
   The factorial estimate gives A_E^(2N), with A_E=2 pi e/|E|.
   Quantile nodes exist in the compact E, including endpoints when the
   distribution function has a plateau; its 1-Lipschitz property gives
   the required separation. The countable closed level sets E_j have
   union C(H). Positive measure supplies one such level set in a closed
   semicircle; the corrected M=2j is sufficient. No uniform radius over
   all angles was assumed beforehand.

The entire proof was reread, including the exact formulas (9)-(10), all
norm estimates, quantile argument and dichotomy. Native full readbacks of
9186596065d1c965 and c3b12ad171482057 were obtained and their full statements
and proofs read. Scope of f86e3c9327b099ee and baseline b94bf5a4f5a56f58 was
checked separately. No new accepted analytic fact was found in fact_search.

## Actual-source ledger

No claim that a normalized seed converges is added. No infinite seed
array is bounded without an input norm. No full-circle L2 restriction
lower bound follows from bandwidth or from this lifting theorem.

The round11 Morrey boundary-analyticity screen remains conditional. This
round does not use its unexamined primary theorem or CK with unknown
normal data. The new finite-character physical candidate uses an actual
smooth projected solution and a self-contained finite-boundary-order
argument instead. Its proof therefore does not depend on accepting the
Goursat candidate first. It also does not upgrade that candidate to a fact.

The analytic candidate remains valuable for full reachable jets and their
quantitative convergence. Its first unpaid producer for general X is
still the initial positive-measure exponential pure-data bound, together
with the scope transfer from this exact circular model. For the finite
cyclic consumer, actual local cyclic symmetry supplies a different route;
the remaining residues and global common-fluid access are explicit.

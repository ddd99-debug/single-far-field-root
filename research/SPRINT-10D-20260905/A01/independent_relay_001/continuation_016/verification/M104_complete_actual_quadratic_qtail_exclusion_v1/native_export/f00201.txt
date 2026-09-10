# Preliminary author-side audit, before any verdict

The full native SOURCE_DEFINITION was read first (c76032), then
PROOF_KERNELS (82dbdb), PROOF_BOREL (2b4436), and PROOF_TELESCOPES
(1c0b99). SOURCE_BINDINGS was read as provenance in 2c3a74.
The audit does not take strong-angular/strong-algebra author claims,
any historical verdict, or a numerical residual as a premise.

Initial reconstruction finds the B13 normalizing coefficient consistent:
V_l/F_3 has leading 128 a^4 l^10/[b^10 r(1-c)^2]; conversion gives
16 pi a^4 n^9/[b^10 r(1-c)^2]; two derivatives give
pi a^4/[b^2 r^3(1-c)^2] times n^5. The B12 two-term ratio yields
the stated degree-five cancellation and the negative kappa in B14.

The main scrutiny is not limited to that coefficient:
- reconstruct one uniform weighted Laplace-moment bound closing K12;
- retain the ENTIRE spectral j sum, the u<=1/2 subtraction, and compact
  parameter ranges in B8--B10;
- distinguish finite spectral heads, derivative subtraction polynomials,
  and finite radiation heads multiplied by an endpoint exponential.

ADVERSE_CHECKS item 12 says fixed-order poles 'are bounded'. Read as
bounded near zeta=b, this is false: B(exp(bw))=1/(zeta-b).
The core proof's B3 cutoff argument instead absorbs every fixed pole
in an exponentially growing H_d. This must be stated as an estimate
clarification, not silently treated as zero or automatically accepted.
No fatal B16/B17 counterexample has yet been found at this preliminary
stage. Subsequent detailed elaborations and exact finite tests are
separate from any future fresh verification.


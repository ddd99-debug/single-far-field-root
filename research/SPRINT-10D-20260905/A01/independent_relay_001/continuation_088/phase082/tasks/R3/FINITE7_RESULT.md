# R3 actual finite-seven correction result

The actual seven-coordinate nonlinear correction exists for all sufficiently small nonzero real epsilon near the explicit radial seed. Its kernel parameter has size O(|epsilon|), and its seven fixed real reference resonant residual coordinates vanish exactly. Rotation equivariance and local uniqueness make the correction zonal about the incident axis.

The proof uses the full actual outgoing scattering map. R1's uniform projected residual is O(epsilon²). The actual moving-cutoff derivative is −epsilon B3+O(delta²+|epsilon|delta), with B3 invertible. Spherical parity makes the degree-three projection of the pure kernel quadratic derivative vanish. Consequently the actual nonlinear map contracts a ball of radius M|epsilon|, with contraction factor O(delta+|epsilon|), independently of the growing cutoff.

The corrected real smooth obstacles remain distinct and admissible. Their full residual remains bounded by |epsilon|^(3/2−o(1)) and is strictly nonzero by the proved local static rate barrier. Exact cancellation applies to seven real coordinates, not the full complex degree-three data. The incidence is an auxiliary radial-plus-plane family near epsilon=0, not the original unit plane at epsilon=1.

Proof: `ACTUAL_FINITE7_CORRECTION_PROOF.md`. Exact input hashes, scope and preserved packet checks: `FINITE7_STATE_DELTA.json`. Reproduction uses the literal analytic estimates in the proof and the earlier exact rational rank certificate; no numerical PDE solve or numerical kernel value is claimed. No verifier was invoked for this follow-through, and the independently reviewed rank-seven input does not automatically verify this new theorem.

First open arrow: control the remaining complete projected residual at the actual nonspherical geometry with real admissible corrections able to escape the excluded local graph-size rate.

Original problem: UNRESOLVED. Terminal verdict: CHECKPOINT.

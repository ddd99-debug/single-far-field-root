# N11 final statement/proof reconciliation

AUTHOR_UNVERIFIED. This is the author's completeness audit, not a verifier verdict. The frozen N10 files remain untouched. Exact textual changes are in STATEMENT.diff and PROOF.diff.

| Statement claim | Carrying proof | Audit result |
|---|---|---|
| Unchanged p, entire E, canonical e_a/phi_a/f_a, original v_a | Accepted ddd197/a47/ccec interfaces; proof 2 and 11 | Complete source, conormals and outgoing response retained. |
| Actual finite-type coordinates | Proof 1, Std1–Std2 | Rank one and the additional sheet order are separate; no model field is substituted. |
| Half-ray loads, representative independence and H_sigma regularity | Proof 2–4 | Both signs, exact phase substitution, tails, longitudinal terms and metric errors retained. |
| Quantitative tangent-source error (3.1) and bound (3.2) | Proof 3–4 | O(R³) test error and O(R⁴) gradient error proved before potential use. |
| Full 3D value and c_y (3.3)–(3.4) | Proof 5 | Near potential controlled by all-center mass; far error summed over annuli. |
| C¹ trace, log-Lipschitz derivative and limited gradient bounds (3.5)–(3.7) | Proof 6 | Smoothed curve derivatives handled separately; no derivative of the O(r) remainder or rough phase. |
| Fixed-vector regulator power (4.1) | Proof 7 | Filled core, k², actual metric and all nonprincipal current terms included. |
| Entire-E boundedness equivalence (4.2) | Proof 8 | Coefficients bounded on an off-curve positive form only after a bounded-energy sequence; then Fatou. Reverse implication uses an explicit integrable majorant. |
| Odd-type obstruction (4.3), ell=2 sufficiency | Proof 8 | Actual substrip lower bound; H¹ ordinary derivative cannot cancel its nonintegrable quotient term. |
| ell=2 sharp leading minimum (4.4) | NEW proof 8A | Full invisible block positive and convergent, mixed blocks/load O(log), complete square with O(log²)=o(epsilon^-1/2). Repairs N10's missing proof. |
| ell=3 entire-E lower bound (4.5) and conditional upper order | NEW proof 8B | Growth O(L^(3/2)), paired strips, derivative/remainder losses o(L³), exact linear-log variance; no curve matching for lower bound. |
| Canonical first moment, entire Gram system and BOTH q/r (5.1)–(5.4) | Proof 2 and 9 | Full p-e_a retained; equality of wall formulas is not treated as an independent sign restriction. |
| Source-defined curve correlation (5.5) | Proof 10 | Actual anisotropic weighted Schur bounds; no point-pole H_a projection or abstract H¹ line trace. |
| Full line radiation and original return (5.6)–(5.7) | Proof 11 | Incoming/outgoing distinction, FF4 coefficient, both walls, all E compatibility and inner conormals retained. |
| Whole-shell wall/nodal formula (5.8) | Proof 11 and accepted ddd197 C/a47 part 5 | Both walls and complete regular nodal measure are explicit; signed spectral reconstruction remains. |

The nonzero-cutoff hypothesis is now explicit; with chi identically zero the stated uniqueness would fail. Empty H or K blocks in proof 8A are handled without singular inverses. H_C, its projection and d_C are defined before the energy conclusions; E conormals and the outgoing Dirichlet-to-Neumann operator are explicit. The proof's final scope sentence now excludes only sharp minima for ell>=3, consistent with the new ell=2 proof and the nonsharp ell=3 lower bound.

Genuinely unfinished components remain: full layer-uniform bounded gradient remainder (even type included); sufficiency of higher sheet-jet conditions; exact higher-type resonance minima, including sharpness of pi/324 at ell=3; actual existence of these arcs; and the independent physical upper bound/sign/radiation condition needed to exclude the original pair. None is asserted as a conclusion of this theorem. General N/X/CB/SC remain open.

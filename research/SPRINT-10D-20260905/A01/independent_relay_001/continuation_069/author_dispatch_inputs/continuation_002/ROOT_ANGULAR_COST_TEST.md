# Additional actual-direction cost test — author proposal, not accepted

This continues ROOT_CONCRETE_DESIGN_TEST's finite-group spectral design. It is not a new independent family, a claim that arbitrary C is impossible, or a replacement for the full physical response. Check and improve the constants as appropriate. No numerical work is requested.

If the proposed actual A/B design is valid, A is a centered ball, B is star-shaped about that center, the finite orthogonal group G has order m=8 and fixes the original incidence, and the complete E has no invariant vector. Consider a common C consisting of a FINITE collection of retained disjoint closed balls with centers p_j, positive radii a_j, all separated from B. Actual A/C and B/C exteriors are connected. All transformed centers have the same modulus. Write q_j=a_j/|p_j|<1.

The exact finite-group argument says that T=0 requires the union of all images gC to prevent the shell's common-fluid component from reaching infinity. In particular EVERY ray from the center must meet this union outside B: a missed ray starts in the connected shell, stays outside A, and reaches infinity. The directions intercepted by a ball have spherical cap area

    2*pi*(1-sqrt(1-q_j^2)) <= 2*pi*q_j^2.

By the union bound, covering the entire direction sphere requires

    m * sum_j (1-sqrt(1-q_j^2)) >= 2,
    hence sum_j q_j^2 >= 2/m.

This is a necessary geometric cost for the ACTUAL complete second zero wall in this design. It makes no claim that satisfying it supplies matching or a barrier. A strict failure of the exact cap-area inequality leaves an OPEN angular set of unblocked rays for finite balls, not just a measure-zero path. The shell is connected, so it supplies the required common-fluid continuation. All actual rotated fields and the original plane coefficient must remain in the proof.

Consequently, if every retained relative radius is at most delta, any exact endpoint of this finite-ball architecture requires

    sum_j a_j/|p_j| >= 2/(m*delta).

This compares with req1's ACTUAL weighted-radius response cost. It is not a comparison of arbitrary worst-case target data: it is forced by the required T=0 itself. For a family with a fixed strict angular deficit, quantitative lower control on clearance along at least one ray may be extractable from the deficit by inflating caps; derive it only if the bound follows. The exact endpoint obstruction already applies to every finite configuration below this total angular budget, regardless of the fields' H1 norm or eigenprojection loading.

Do NOT conclude that this proves all physical correction costs diverge, that individual exterior channels close, or that a finite admissible non-ball/large-ball escape is impossible. The positive-aperture shield in the accompanying note explicitly tests a finite legal escape. Nor does positive density of the first-variation cone overcome this finite-amplitude threshold. If relating it to the full small-ball operator perturbation bound, retain the actual all-pair and old-wall Green terms; never replace the operator norm by a guessed free-space sum.

The useful terminal-facing question is whether the complete-T local ball construction can remain in its uniformly controlled response regime long enough to cross this necessary finite geometric threshold. A proof that it cannot for a specified regime would justify changing that construction. A bounded sum of radius variations by itself is neither this crossing nor a legal endpoint. This proposal must be independently derived and, if used as bearing, included in a full fresh submission.

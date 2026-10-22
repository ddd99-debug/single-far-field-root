# Whole-unit author audit: exact lift repair

Status: AUTHOR SELF-AUDIT, UNVERIFIED. This is not an independent verdict.
No fact_submit was authorized, attempted, or called. No native predecessor
is used to justify the new estimates.

## What changed mathematically

The old scalar pairing was sound as a forced L2 pairing but its general
physical interpretation skipped a boundary lift. The correction is

    u_sc=-ell+S*(partial_t^2-Delta)ell, ell=chi psi v.

It is the exact scattered wave for boundary data -Tr ell. Its nonzero-boundary
part is not put in Dom(P). Both first-order commutator sources remain O(1)
in L2, while their original odd lifts can jump. The exterior time derivatives
are included as Q and are proved rapidly small after transform.

A second issue appears when the corrected wave is extracted through its
actual boundary flux rather than only a named volume pairing. The compact
local time cutoff makes (P-kappa^2)M=N nonzero. The complete physical term is

    B_R=<F_+,M F_->-<L_+,N F_->,
    N=-M_(rho'')-2i kappa M_(rho').

The original volume-volume component K_vol is preserved. The added J_rho
has size O(kappa^-1), not arbitrary decay. This term is part of the claimed
local theorem and is not deferred to a full inverse. It uses L=O(kappa^-1)
and N=O(1), preserving the required point-kernel rate.

## Carrying checks

1. **Operator and geometry.** The original finite short-edge model, both rays,
   the end variants, all sector copies, and the 4pi free-tip double are
   retained. P is the closed-form Friedrichs Laplacian. Neither a full
   resolvent nor a trace principal symbol replaces S(t).

2. **Source data.** Every v is the original free point wave or a supplied
   actual unfolded word with its exact image, sign and sector. The lift is
   an explicit multiplication of that v. It has no new coefficient or
   selected density. The complete retarded response is determined by the
   trace and zero past. For the original direct source, the UNTRUNCATED
   finite boundary partition sums exactly to its actual scattering problem.
   The original outgoing-leg local term B_out is explicit in (11a). Exterior
   time truncation is compared only through the bounded local M and N,
   never through an unproved whole-graph inverse.

3. **Inherited exterior scope.** As in the old assignment, the supplied
   exterior word must be an actual cone-free leg on its specified charts.
   This theorem does not certify visibility of a new word, a whole-graph
   catalogue, or a free-wave representation of the entire exterior field.
   A proposed use with different branch fields on overlapping charts must
   first identify them as the same developed word or retain them as distinct
   summands. Relabelling two unequal chart fields as a single v is forbidden.
   This is an explicit boundary of the local theorem, not an assertion that
   its finite signed sum is the complete original scattering field.

4. **Two faces meeting.** The incident lift is a smooth ambient restriction
   on each physical sector and need not vanish at either face. The solution
   -ell+S*f has exactly the negative trace on both faces; the local total
   field v+u is zero wherever chi=1. There is no need to close the reflection
   words under two nonparallel mirrors. The two sectors are not glued by
   a pointwise equality of their source assignments.

5. **No delta-prime omission.** A discontinuous odd extension of ell would
   produce a seam distribution. The proof instead retains -ell explicitly,
   takes its Laplacian only on the physical sides, and imposes the homogeneous
   domain on u+ell. The wrong identity ell=S*C v is never used.

6. **Cauchy evolution.** The velocity in (8) contains -partial_t ell and the
   cosine convolution. The proof does not multiply sine propagators as a
   semigroup. Time mollification is removed by a polynomial-transform bound.

7. **Gate cover.** The complete doubled annulus is compact and away from
   vertices. A finite reflection-invariant chart cover and normalized bump
   partition cover its seam points as well as its interior. Formula (21)
   is an exact operator identity, including eta derivatives on transposition.
   No small neighborhood of a front or seam has been removed.

8. **Transposition sign.** With incoming cutoff chi_A and extraction cutoff
   1-chi_B, the old C_+=D_+^t equals C_B. Radial cutoffs have zero normal
   derivative on each incident straight face, so the first-order transpose
   has no boundary integral even for raw nonzero-trace input.

9. **Exit boundary functional.** The weak conormal sign is checked with nu
   pointing OUT of fluid. For h in Dom(P),
   <b,partial_nu h>=<(-Delta-kappa^2)L,h>-<L,(P-kappa^2)h>.
   A zero-trace change of lift gives zero, so this is a well-defined weak
   boundary pairing, including the corner. No normal point evaluation or
   discarded corner flux is involved.

10. **Disjointness.** The direct input lift and its velocity vanish on the
    entire output disk. This is an exact support statement, not a decay
    assertion. For off-diagonal boundary Green entries, the known-input
    Dirichlet-data contribution is also zero there. Diagonal and other
    partition entries remain separate graph terms.

11. **Exterior time profiles.** The input force is psi C v plus BOTH temporal
    derivatives of psi. The same holds at extraction. Their transforms are
    Q=chi(-Delta-kappa^2)g; equation (27) proves their arbitrary-decay L2
    bound without placing them in D_1. Profiles are identical in all charts
    representing the same wave. The total cutoff Theta is one everywhere
    on the threefold convolution support.

12. **Local time edges.** N=(P-kappa^2)M is derived by two integrations by
    parts. Its sign is -rho''-2i kappa rho'. The order kappa multiplying
    M_(rho') is balanced by one uncommuted outer lift. J_rho cannot be
    dismissed as a harmless smoothing remainder. Its frequency off-band
    part, by contrast, is rapidly small.

13. **Full curvature.** The free transform keeps r=|q-Q| exactly, uses
    w=u-r/kappa to move the front to zero, and obtains amplitude kappa^-1
    with every fixed r/kappa derivative. It never freezes a planar phase
    or Taylor expands the weak Fresnel direction.

14. **Physical controls.** The two endpoints translate together. The local
    P, time windows and material cutoffs are therefore genuinely fixed.
    Image velocities are O(kappa^-1), so their kappa r phase derivatives
    are bounded. The proof differentiates both legs, including reflected
    image positions and the Q and J terms. No second control derivative
    is advertised.

15. **Raw domains withdrawn.** The explicit chi=n^2 countercheck defeats the
    old H-in-D_1 claim. The new raw spaces are L2 and ordinary physical
    half-chart smoothness. A compact-frequency equivariant A provides the
    D_j estimate after smoothing the odd L2 input. Arbitrarily small tail
    trace is never treated as exactly zero.

16. **All frequency directions.** A has compact xi support and need not
    vanish at a geometric frontier. A is not presumed to sum to I. Its
    exact complement is retained and receives the same scalar estimate;
    no false rapid-smallness claim about that complement is made.

17. **All domain differences.** For M:D_s->D_t, the negative t-s case needs
    extra low-frequency decay to obtain kappa^(t-s-1), not merely kappa^-1.
    The proof makes that choice. It also proves the N exponent t-s and
    both off-band claims by the same spectral split.

18. **Interfaces.** A generic seam derivative can destroy Dirichlet
    compatibility. Only C:D_d->L2 is used. The first block gains d_1-s,
    the middle blocks gain d_i, and the last gains t. Their exponents add
    to t-s+sum d_i-N_b exactly, including negative gains. N-type insertions
    have their extra power explicitly charged. No growing-N bound follows.

19. **Source circle.** All coordinate derivatives are taken before duality.
    Derivatives of the source normal itself are retained in (29). The C2
    circle bound yields summable Fourier weights for the complete compatible
    H^(1/2) x H^(-1/2) trace pair. This is a local C^m consumer, not a claim
    of the complete analytic Y-valued feedback map.

20. **Free tails.** In two dimensions the time tail does not vanish. Its
    frequency error is estimated by repeated integration by parts only
    after the front neighborhood has been removed. Raw tails are controlled
    in L2 and physical C^h; filtered or propagated tails gain the stated
    actual domains with a finite kappa cost absorbed by reserve.

21. **Scaling.** Two gate commutators each contribute kappa^-2 in physical
    coordinates and two area integrations each contribute kappa^2. For the
    boundary version arclength and normal derivative have reciprocal
    kappa factors. Both checks give the same physical R^-1/2 kernel rate.

22. **Locality.** Comparison with the actual graph uses the whole T_2
    neighborhood of the DISKS because L and Q are not restricted to annuli.
    Form energy gives exact equality of full finite-time blocks there.
    No equality of the separately nonlocal projectors is asserted.

23. **Four fronts and repeated visits.** The middle S is exact. No half-axis
    parameter is truncated and no angular gap is required. Every local
    visit fitting inside rho is present. This remains a fixed O(sqrt(R))
    physical window and not the macro O(R) window.

24. **Unpaid consumers.** Whole-graph late smoothing, full errors E_R/E'_R,
    Neumann inversion, full outgoing W_a/Y feedback, original-plane loading,
    M rank, positive thickness, central connected ports and the final
    obstacle pair remain unpaid. Native7408 and b878 concern other geometry.
    The growing-window T/kappa countercheck is retained with its exact
    restriction: its packets are not gate-confined.

## Recommended independent review

Review (8), (10)-(12), (20)-(22) together, not just the scalar multiplier.
In particular verify that the downstream consumer wants the boundary-flux
unit (10) or the selected volume component (16), and retain J_rho when
passing between them. For actual word assemblies check the inherited
exterior-word identification and the complete chart/sector assignment;
the local proof supplies a lift for each given actual branch, not a new
proof of the global word catalogue. Then audit all finite composition
orders and the filtered/raw distinction. Only a later authorized native
gate could promote the complete unit to a fact.

# Independent scope review of the selected R5 radial-offset baseline

CHECKPOINT

RH_MODE=RETHLAS_ONLY. NONAUTHOR geometry/scope review. No R5 or root author file was modified. This is an old-tool application, not a new general inverse theorem or a numerical certificate.

## Bound inputs and review scope

Read in full:

- `phase_082/ROOT_SELECTED_GEOMETRY_SCREEN.md`, SHA256 `72e738f41ecf79048f0faa8dc665ad5c5f488cfa0cf7ec54861d2ccbac782bbb`.
- `phase_082/tasks/R5/GEOMETRY.md`, SHA256 `97f9ced9f3ceb0fe0146a400baab3be1e86f85f45ec6a48b8616c70758221cfd`.
- `phase_082/tasks/R5/ERROR_BOUND.md`, SHA256 `6a85a597c214f03a3ae52209be028f591d91452235ddb3d0b9037f7433bc01d8`.
- `phase_082/tasks/R5/RESULT.md`, SHA256 `e23effb6843ca681377d09de77498c5d9582d8a32092f82b8cd39411e105bb36`.
- `phase_082/tasks/R5/bounded_result.json`, for identifying the reported numerical scope.

The assigned carrying question is the radial-layer exclusion and its exact application to this baseline. This report does not certify the floating linear solve, Gram evaluation or reported error-bound integers.

## Exact geometry and applicability

In dimensionless coordinates k=1, the chosen inner radius is

    R(n)=5+(3/5)(3z^2-1)/2+(2/5)x(x^2-3y^2)+(1/4)xz,

and the outer radius is R(n)+pi. The decimal coefficients in the geometry specification are these exact rational numbers. On S², |P2(z)|<=1, |Re(x+iy)^3|<=1 and |xz|<=1/2. Therefore

    31/8 <= R <= 49/8,
    max R-min R <=9/4<pi.

In particular there is a nonempty complete spherical band

    max R < r < min R+pi

contained in the entire comparison shell. The radius is demonstrably nonconstant: R(e3)=28/5 while R(e1)=51/10. The positive smooth radial graphs give bounded real-analytic one-sided obstacles with connected exteriors. Their closures are strictly nested and their boundaries are disjoint. The full shell is smooth and connected. None of this depends on a collocation grid.

## Independent equality audit at the critical width

Let Omega={R(theta)<r<R(theta)+pi}. For v in H¹_0(Omega), set w=r v on each ray. Start with smooth compactly supported v. Expanding gives

    r²|partial_r v|²=|partial_r w|²-partial_r(|w|²/r).

The endpoint term vanishes. The exact interval Dirichlet inequality on length pi gives

    integral_R^(R+pi) r²|partial_r v|² dr
       =integral_R^(R+pi)|partial_r w|² dr
       >=integral_R^(R+pi)|w|² dr.

Density and Fubini extend the assertion to H¹_0(Omega). In spherical coordinates the remaining energy is the nonnegative integral of |grad_S v|² with radial measure dr. Hence the complete Rayleigh quotient is at least1; no angular mode has been omitted.

Suppose that a nonzero v were a Dirichlet eigenfunction at1. Its energy identity forces equality in both nonnegative contributions. Thus grad_S v=0 throughout the shell in the weak sense, and for almost every theta the interval equality condition is

    w(r,theta)=C(theta) sin(r-R(theta)).

The equality condition is valid for complex v too, by applying the sine-series decomposition to its complex coefficients. The eigenfunction is smooth on interior compact sets. On the common complete spherical band, grad_S v=0 implies v is independent of theta, because S² is connected. Therefore the two coefficients

    C(theta) cos R(theta),  -C(theta) sin R(theta)

of sin r and cos r are independent of theta. If both common coefficients vanish, C=0 on every ray and v=0. Otherwise compare to one theta with C nonzero. The real unit vectors (cos R,sin R) are proportional; their proportionality is real and has modulus one, so R(theta) agrees modulo pi. Continuity of R and connectedness of S² force one constant value, contradicting the explicit nonconstancy above. The almost-everywhere identities extend using continuity; equivalently C can be read from v at the smooth interior radial midpoint and is smooth.

Thus the full eigenspace at1 is zero. The bounded smooth shell has compact Dirichlet resolvent and an attained first eigenvalue. Since lambda1>=1 and equality is impossible, lambda1>1. This is stronger than merely ruling out one selected angular sector or showing that a numerical eigenvalue approximation misses1.

The common spherical band is an explicitly checked hypothesis in the root proof; it must not be assumed for an arbitrary oscillatory radial graph. It is present here with a positive margin. No extra hypothesis beyond the actual R5 geometry was silently imposed.

## Return to the true physical far field

Under a hypothetical equal-far-field relation for these nested obstacles, their difference is outgoing with zero far field, so Rellich and continuation identify the total fields throughout the connected exterior of the larger obstacle. The actual smaller-obstacle total field is defined on the whole shell and smoothly through the outer wall. Its trace on that wall is therefore zero, as is its own inner-wall trace. Its shell restriction belongs to H¹_0(Omega) and solves Helmholtz at1.

That restriction cannot be identically zero: continuation from the open shell through the connected actual exterior would make the total field identically zero, contradicting its coefficient-one plane plus outgoing O(1/r) remainder at infinity. It would therefore be a nonzero member of the eigenspace just shown to be zero. Contradiction.

The exact coordinate transformation y=k O^T x, O e3=d, preserves incident coefficient one. Dirichlet eigenvalues multiply by k², and the shell ray width becomes pi/k. Consequently the original fixed-k shell has lambda1>k² and E(k²)=0. The physical far amplitude scales by1/k and rotates; qualitative nonzero full far-field difference is preserved.

The root screen's qualitative conclusion is correct for the complete exact baseline: its actual full complex far-field difference Delta is nonzero.

## Old prerequisite and the equality distinction

The precise local antecedent is `phase_075/tasks/C2/PROOF.md`, SHA256 `4795662665dd50c9ca022b341b6b9e1364a1c4d4bd82bc4abba86c1e21b124ae`. Its Lemmas3–5 were read in full. Lemma3 derives the same all-mode raywise Poincare estimate. Lemma5 already excludes actual coefficient-one-plane same-data pairs with positive directed radial width at most pi/k: at equality the connected ground eigenspace is simple, while the two real physical phases are independent on any nonempty open fluid set.

The generic implication “width <=pi/k gives E(k²)=0” would be false. A concentric shell of width pi/k has its nonzero radial first eigenfunction at k². The selected R5 geometry gets the stronger E=0 conclusion from its nonconstant radius and the verified equality argument. The old physical phase argument alone would already exclude a same-data pair at the critical width, even in that concentric equality case. These are distinct implications and the root screen keeps them separate.

Accordingly this screen is a correct application of established local tools to an actual new numerical baseline. It should not be counted as a new main theorem or generalized to arbitrary nonradial obstacle pairs.

## Numerical and control scope

The reported approximate norm about21.896 is a floating computation for chosen finite outgoing source fields. The reported combined physical error upper bound is8,122,553, and is separately conditional on its full multiplier/arithmetic audit. Even if all those values were certified, the reverse triangle inequality would give no positive lower bound from this enormous error bar. Conversely the exact shell proof gives Delta nonzero without assigning any numerical lower bound to ||Delta||. It does not validate the solver, certify the displayed norm, or prove that a small nonzero norm is impossible.

The qualitative screen is independent of the error estimate in ERROR_BOUND.md. Reading that estimate is not a blanket acceptance of its numerical implementation. The residual-to-far-field bound and the spectral nonvanishing argument answer different questions.

The proposed a0+a2 P2+a3 cubic outer-wall controls were not executed. The positive-gap restriction alone does not preserve the upper width pi condition: controls increasing some ray widths can leave the screened class. The baseline proof does not exclude every such deformation, prove that one succeeds, or justify a Newton correction. A rigorous physical error estimate and complete nonlinear control remain absent. Preserve the original diagnostic and append this scope correction rather than rewriting the unexecuted controls as completed work.

## First open arrow and evidence

First open physical arrow: construct or exclude a legal distinct original-plane pair after leaving this explicitly excluded baseline class, retaining the complete physical response and all wall conditions. The numerical baseline and this old-tool screen do not close it.

No native verifier, descendant, runtime installation, service change or formalization was performed. Native theorem search and a web fallback returned no applicable imported theorem; the proof uses the fully reconstructed interval equality argument and exact local antecedent. A recursive old-tool search unintentionally returned short mathematical matches from an old raw-log path; no full transcript was opened and those matches are not premises. That exposure is recorded in native memory, and subsequent reading was restricted to the precise carrying proof above.

# Reviewer-authored specialization, not independently accepted

2026-10-21, SAME R. This is NEW reviewer-authored mathematics arising after FIRST_REPORT_004 was frozen. It is not a supplied author proof, an independently accepted repair, a correction of the published theorem in full generality, or a source-event certificate.

## Scope and exact dependency

Let Gamma be the smooth positive radial graph in the original normalized event rectangle, k=eta=1 in two dimensions, with outward material normal nu. Set

    A = (1/2)I + K' - iV,
    Phi(x,y) = (i/4) H_0^(1)(|x-y|),
    K' phi = integral partial_nu_x Phi phi ds,
    V phi = integral Phi phi ds.

Use the supplied Chandler-Wilde--Monk paper, DOI 10.1137/060662575, Section 4's single-layer jumps, Green/Rellich identities and the two-dimensional outgoing sphere inequality in Lemma 2.1. Their proofs in the supplied extracted text were inspected, with the amplitude properties in Section 2 retained as the paper's explicitly cited Watson premise. This does not independently prove Watson's theorem. Smoothness here avoids the paper's corner approximation issue. Standard single-layer continuity, Fredholmness on a smooth wall and exterior uniqueness have the same scopes used in earlier R stages.

Define delta_-, delta_+, delta_* and R0 as in note 009, alpha=delta_+/delta_-, beta=delta_*/delta_-, c=1+2R0. A proposed sufficient bound is

    ||A^(-1)|| <= 1 + 2 sqrt(S_special),
    S_special = (alpha+4 beta^2)(alpha+2 beta^2)
                  + c^2/(2 delta_-^2).                    (R.1)

This particular specialization is the reviewer's addition and awaits independent checking.

## Derivation

Initially take smooth density phi and its undoubled spatial single-layer potential u. Let z=partial_nu^- u, w=partial_nu^+ u, g=z-iu=A phi. The jump is phi=z-w. Write U=||u||_2, Y=||z||_2, X=||grad_T u||_2, W=||w||_2, G=||g||_2, always with physical arclength ds.

The imaginary part of interior Green's identity is Im integral conjugate(u) z ds=0. Since eta=1 is real,

    G^2 = Y^2 + U^2.                                    (R.2)

In dimension two the interior Rellich identity, dropping the nonnegative volume integral, gives

    delta_- X^2 <= delta_+(U^2+Y^2) + 2 delta_* X Y
                 <= delta_+ G^2 + 2 delta_* X G.

Young's inequality with its coefficients retained gives

    X^2 <= (2 alpha + 4 beta^2) G^2.                    (R.3)

The exterior Rellich calculation in the paper's proof, first on the region between Gamma and a circle of radius R>R0, uses its outgoing sphere inequality and Im boundary-flux conservation. Since n=2, the dropped bulk energy is nonnegative. Cauchy--Schwarz gives

    delta_- W^2 <= delta_+ X^2 +(1+2R) U W+2 delta_* X W.

Bound the last two terms separately by

    (1+2R) U W <= delta_- W^2/4 +(1+2R)^2 U^2/delta_-,
    2 delta_* X W <= delta_- W^2/4 +4 delta_*^2 X^2/delta_-.

Let R decrease to R0. Then

    W^2 <= 2(alpha+4 beta^2)X^2 +2c^2 U^2/delta_-^2
         <= 4 S_special G^2.

Consequently ||phi||_2<=Y+W<=(1+2sqrt(S_special))||A phi||_2. Density extends the inequality to L2. For these smooth walls A is identity/2 plus a compact weakly singular operator. Its kernel is zero: A phi=0 makes the interior impedance solution zero by the imaginary Green identity and then boundary Cauchy continuation; continuity gives zero exterior Dirichlet data, exterior uniqueness makes the outgoing potential zero, and the normal jump gives phi=0. Fredholm index zero gives surjectivity. These facts justify (R.1), subject to independent review of this new derivation.

## Exact constants and distinction from the imported proof

The independent Node cross-check uses the author geometry bounds delta_->4.6, delta_*<4.85, delta_+<=R0<8.621. All expressions increase with the positive ratios used. It obtains

    S_special < 188959459771/5596820000 < 42.25,

and hence the same strict ordinary-operator inverse budget <14. This is a proposed independent specialization; it is not an author-approved patch.

In contrast, the inequality immediately before (4.28), as represented in the supplied text, reads algebraically

    (delta_-/2)X^2 <= [delta_+(k^2/eta^2+1)
                  +(n-2)/|eta|+2delta_*^2/delta_-] G^2.

Dividing by delta_-/2 produces a coefficient 4beta^2, while the extracted (4.28) has 2beta^2. Continuing literally from the former, without the improved identity (R.2), yields at n=2,k=eta=1

    S_literal = (alpha+4beta^2)(2alpha+2beta^2)
                      +c^2/(2delta_-^2),
    S_literal_upper = 510517304981/11193640000 >42.25.

Thus that literal chain does not pay <14 with the advertised coarse constants. This identifies an apparent proof/display discrepancy, not a counterexample to Theorem 4.3 or to the numerical bound. Visual PDF inspection failed with EPERM and was not bypassed; the possibility of a supplied-text layout defect remains explicit. The published theorem's displayed formula agrees with note 009. The stronger identity (R.2) is exactly why this special case can be recovered without adopting the disputed intermediate line.

## First open arrow and reproduction

First open arrow for this addition: an independent checker must audit (R.1)--(R.3), their normal conventions and the cited outgoing sphere inequality. R does not self-accept the addition. The rational comparisons can be reproduced with `node results/cb2d/CB2D-R001-20261016/R004/RATIONAL_CROSSCHECK_004.js`; its stdout is write-free and the saved return records exit 0. No continuum source residual is computed by that program.

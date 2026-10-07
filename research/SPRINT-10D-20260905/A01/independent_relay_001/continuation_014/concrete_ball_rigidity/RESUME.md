# Concrete ball-field follow-up: handoff

2026-09-09. All new work is confined to `.runtime/c014_halfspace_followup/`. The earlier `.runtime/c014_halfspace_test/` package remains untouched.

## Stable candidate outcome

For the SAME coefficient-one plane-wave scattered field of a radius a=1/k ball centered at c:

* The exact full infinite series gives |s|<19/20 whenever k|x-c|>=2. Therefore every zero point lies inside B_{2/k}(c).
* Every complete bounded smooth zero boundary of the punctured continued field is the original ball boundary. Domains avoiding c are impossible; domains containing c must equal the ball. No symmetry or sphere assumption is imposed on a competing wall.
* Every admissible physical equal-far-field competitor is the original ball, including when c lies on the putative competitor's boundary. The competitor is first forced into B_{2/k}; then two explicit zero-extension energy arguments settle it.

This is a scoped result for the concrete ka=1 ball and all arbitrary admissible competitors. It does not settle the original problem for arbitrary obstacles.

## Proof to verify

Read STATEMENT.md and PROOF.md. The argument uses exact spherical identities, not numerical evidence:

    l=0 contribution <17/40;
    l=1 contribution <2/5;
    l=2 contribution <3/40;
    complete l>=3 tail <1/20.

The tail comes from |b_l|<1/[(2l-1)!!]^2 and |h_l(2)|<=e^2(2l-1)!!/2^(l+1). Its remaining positive series starts at 1/120 and has ratio at most 1/14. Radial monotonicity transfers the x=2 estimate to all x>=2.

The positive function psi=sin(kr)/(kr) is bounded away from zero on closure B_{2/k}. Its ground-state identity excludes any nonzero H^1_0 function with Helmholtz energy zero.

## Topology and H^1 points not to skip

1. Removing c from a connected open three-dimensional exterior preserves connectedness; this permits equality of the physical competitor field with the continued ball field on its full punctured exterior.
2. At every competitor boundary point except c, exterior traces force the ball total field to vanish. The exceptional point c is already in the small containing ball. Compactness and the maximum-distance argument put all of D inside that ball.
3. For D outside the original ball, use the continued field away from its source and its Lipschitz zero extension on D\closure B. The boundary lies in two smooth surfaces, although their intersection can be rough.
4. After proving D subset B, use the PHYSICAL field U_D on B\closure D. Its extension is tested in the original smooth G_D, with an explicit distance-cutoff density argument. No trace theorem is imposed on the rough mismatch and no removability assumption is made at c.

## Meaning for the earlier cap

The cap counterexample remains valid. This particular retracted source cannot be realized by a distinct lower sound-soft obstacle, since it carries the original ball's far field. Above H it also has no complete bounded smooth zero domain of any shape. Thus the present concrete mechanism does not produce either the original physical counterexample or a CLOSED counterexample.

No claim is made that the complete zero set is just the sphere; point, curve, and incomplete-sheet zeros have not been classified. General compact-source CLOSED remains unresolved. No M8 phase-winding argument was used or rederived.

## Status

Author-side complete proof candidate, ready for fresh controller verification. No native verifier or Lean run was made. No final verification label or original-goal PASS is asserted.

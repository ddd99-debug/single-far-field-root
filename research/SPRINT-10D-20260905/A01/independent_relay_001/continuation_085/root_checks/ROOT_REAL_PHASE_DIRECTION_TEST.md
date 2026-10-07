# Root author exploration: generic common-ball destruction of an entire nearby real wall

AUTHOR_RESEARCH, NOT ACCEPTED. New proposed C085 arrow, to be independently attacked and history-deduplicated. Does not exclude the original isolated hypothetical pair. Root derived this after reading complete R1v1,R2v1,R3proof. It is optional for lead selection and may fail; no verdict is inherited.

## Actual hypothetical setup

Let distinct original D1,D2 have equal full fixed-unit-plane far field, actual U1=U2=U on E. Choose labels so there is a strict exposed smooth patch P subset Gamma1 intersect G2 with its G1-side collar in E; the R2/R3 complete exposed-patch proof supplies one. Choose x0 in P where q=partial_nu1 U1(x0) is nonzero (no open zero normal patch). Since U2 is genuinely smooth THROUGH this patch in its own fluid and agrees with U1 on its actual exterior collar, U2(x0)=0 and grad U2(x0)=q nu1(x0). No evaluation through a solid occurs.

Fix arbitrary nonempty open O subset E, and for a source center z in O define

  B(z)=Im( U(z) G2(x0,z) conjugate(q) ).

G2 is the COMPLETE outgoing Dirichlet Green kernel of D2, including all retained background. x0 is in its actual exterior. Proposed claim: B is real analytic on E, is not identically zero on ANY nonempty open O, and therefore its nonzero centers are open dense.

## Proposed nonconstant-phase proof, requiring scrutiny

If B vanished on an open O, real analyticity and connected E give B=0 throughout E. Reciprocity gives G2(x0,z)=G2(z,x0). Its nonzero far field b2(theta,x0) follows from the genuine source singularity and exterior Rellich. Choose theta with b2(theta,x0)!=0 and 1+d dot theta>0; such theta exists by continuity because a nonzero far field cannot be supported at the single point -d. Along z=r theta for all large r:

 U(z) G2(x0,z) conjugate(q)
   = exp(ik r(1+d dot theta)) b2(theta,x0) conjugate(q)/r + O(r^-2).

The fixed coefficient is nonzero and the positive oscillation frequency lets r run through a sequence for which its imaginary part is bounded away from zero after multiplication by r. This contradicts B=0. This uses the ORIGINAL plane rather than freely loaded fields. No issue at z=x0, because x0 is on boundary E and not in E. Analytic continuation here is only a real-analytic scalar identity within E, not a product Helmholtz assertion.

## Proposed actual nonlinear local wall exclusion

Choose a fixed good center z (B(z)!=0), sufficiently separated from x0 and both old obstacles. Put D2,a=D2 union B_a(z), keeping the whole D2 fixed and adding an actual sound-soft sphere. Existing full scaled-sphere argument, with local field derivatives on a compact ball around x0 in G2, should give

 U2,a(x)=U2(x)-4pi a U(z) G2(x,z)+O(a²)

uniformly there, with enough first derivatives (not just far-field norms). All background/wall responses are in G2. This follows from the solved sphere density, not a free Green load.

Along the FIXED normal fiber x(s)=x0+s nu1(x0), for small real s:

 U2,a(x(s))=q s-4pi a U(z)G2(x0,z)+R(s,a),
 |R(s,a)|<=C(s²+a|s|+a²).

Suppose this field were zero. Taking the real part after multiplication by conjugate(q), and absorbing s² and a|s| for |s|,a sufficiently small, gives |s|<=C1 a. Taking the imaginary part then gives

 4pi a |B(z)| <= C2 a²,

impossible for every sufficiently small positive a. Hence there should be fixed delta>0,a0>0 such that U2,a has NO zero anywhere on this one real normal segment |s|<delta, 0<a<a0. The argument does not need s=O(a) as an assumption; it derives that bound from the real equation. Equivalently, the real implicit-function theorem solves one real zero condition near s=0 and the remaining imaginary condition has a nonzero coefficient of a. Bounds/continuity at a=0 must be justified from the actual scaled operator; negative sphere radii are not required.

If valid, this defeats ANY sufficiently nearby complete normal-graph competitor D1,rho union B_a(z), with D2,a fixed, that preserves this exposed patch and true common-exterior access. A full graph over Gamma1 necessarily meets the fixed normal fiber at x0+rho(x0)nu1; equality of full far fields would force U2,a=0 at that boundary point, impossible. This is not a finite-chart claim and requires no inverse estimate on an infinite-dimensional derivative. Arbitrary common C remains in both fields and must not be removed. Active material deformation can be confined away from C; original differentness and admissibility can be retained by the existing witness-ball/collar arguments.

## Critical review obligations / possible failure points

1. Prove the moved point is still a boundary point of the unbounded common exterior for all sufficiently small admissible normal graphs. Use a fixed compact E-side path to infinity with positive clearance plus the local exposed half-chart, not an assertion that any old pocket stays accessible. Need a uniform small C1 (or suitable C2) graph neighborhood; do not infer from arbitrary C0 set proximity.
2. Keep D2 fixed except the inserted common ball. Allowing BOTH old walls to move can destroy the prescribed scalar transverse coefficient; no exclusion for that larger control is presently proved.
3. The second member's field is evaluated only in its genuine fluid near x0; pick neighborhood and a,z with uniform separation. The added ball must not intersect the normal segment or escape the exterior.
4. Derive uniform LOCAL O(a²) remainder and needed derivatives from R2/R3 sphere equation. A far-field-only expansion is insufficient.
5. A small nonzero transverse coefficient B(z) still gives a positive geometry-specific radius; no global uniform lower bound is claimed. Moving z with a to a zero of B falls outside the fixed-good-center assertion.
6. This remains CONDITIONAL on an original hypothetical pair. It obstructs a specified entire one-member-nearby-wall repair after a common insertion, not existence at a=0, not isolated distant endpoints, not topology-changing or nonnormal-graph limits, and not all two-member nonlinear controls.
7. Targeted history check needed: old phase-local arctan/phase conditions and small-ball descent are antecedents. Potential new input is generic transverse coefficient forced by true U and full G2 for every source open set, combined with actual no-zero normal segment and complete exposed-wall access. Do not count the real implicit-function algebra itself as new.

If a flaw remains, save the exact first failed implication rather than treating lack of proof as falsehood. If valid and substantially new, integrate with the lead's selected two-arrow packet and seek separate nonauthor review/fresh; do not let this unreviewed note inherit R1/R2/R3 acceptance.

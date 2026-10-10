# B001 — an explicit lawful exposure-to-hidden comparison geometry

Status: AUTHOR_RESEARCH. This is a geometry/PDE scope test, not an attained same-data pair and not a new radius-search seed. The two physical forward fields exist individually; equality of their far fields is only a hypothesis when invoked.

## Exact hypotheses and domains

Fix the original k>0, d in S2 and p(x)=exp(ik d.x). Choose a unit axis e (it may be the already fixed d). Write r=|x|, t=e.x/r, a=1/k, c=1/4 and R=a(sqrt(3)-1/2). Thus R>a sqrt(1+c)>0. Define, away from the origin,

    u=(r-R)/a,
    D_+={u^2<c+t},          D_-={u^2<c-t}.

Both sets are separated from the origin; no definition at r=0 is needed. Put F_+=u^2-c-t and F_-=u^2-c+t. Their actual material-to-fluid unit normals are nu_+=grad F_+/|grad F_+| and nu_-=grad F_-/|grad F_-|. The entire original zero walls are Gamma_+=F_+^{-1}(0) and Gamma_-=F_-^{-1}(0).

## Complete topology verification

The domains are bounded because |u|<sqrt(1+c). On a wall, a zero gradient would require u=0 and grad t=0. At a pole t=+/-1 this is incompatible with u^2=c+/-t=0 because 0<c<1. Thus both boundaries are smooth, one-sided and real analytic.

Use stereographic coordinates y in R2 on S2 minus its south pole, so t=(1-|y|^2)/(1+|y|^2). D_+ never meets the south radial direction. Its inequality is exactly

    u^2 + (1-c+u^2)|y|^2 < 1+c.

The smooth change v=sqrt(1-c+u^2)y identifies its closure with u^2+|v|^2<=1+c, a closed 3-ball. The radial factor R+au stays strictly positive on this ball. The same argument after reflection proves the claim for D_-. In particular the material and its whole boundary are connected, and both are SC/CB in the stated sense.

Each own exterior is connected by a direct path construction. On every ray the material occupies at most one interval centered at r=R. A point inside that interval's inner endpoint can move to a fixed sufficiently small radius, then around to the missing polar cap and radially to infinity. A point beyond the outer endpoint moves directly outward. A ray without material is unobstructed. Points at the cap transitions are treated by an arbitrarily small true-fluid path. Thus no bounded component of either own exterior is suppressed.

The union and common fluid are especially explicit:

    D_+ union D_- = { u^2<c+|t| },
    E={r>R+a sqrt(c+|t|)},
    H={r<R-a sqrt(c+|t|)},
    G_+ intersect G_- = E disjoint-union H.

H includes the origin and is star shaped; E is connected by outward rays and a large sphere. The positive inner radius makes H nonempty. The complete common-fluid domain therefore has exactly one hidden bounded component even though both materials are balls and both entire boundaries are spheres.

The only original-wall intersections are the two equatorial circles

    C_out: t=0, r=R+a sqrt(c)=sqrt(3)a,
    C_in:  t=0, r=R-a sqrt(c)=(sqrt(3)-1)a.

The defining gradients 2u grad r/a -/+ grad t are independent there. Hence the intersections are transverse, there are finitely many Lipschitz cells, and no relatively open wall patch is shared.

## Exact transition along one connected whole boundary

On Gamma_+, F_-=2t. Therefore its t>0 part is true G_- fluid, its t<0 part is inside D_-, and t=0 gives the two intersection circles. The t>0 part itself has TWO components:

    X_+ = {t>0, r=R+a sqrt(c+t)} on boundary E,
    Y_+ = {t>0, r=R-a sqrt(c+t)} on boundary H.

The remaining open belt B_+={Gamma_+, -c<t<0} lies inside D_-. It joins the outer and inner pieces through the rim t=-c,u=0. Thus a path on the connected Gamma_+ from X_+ to Y_+ passes through a place where U_- is not a physical field. Analogous statements hold on Gamma_- with t<0 and an intervening belt inside D_+.

This explicitly defeats the topology-only implication 'whole original boundary connected => the boundary portion lying in the opponent fluid is connected'. It does NOT refute the task's stronger actual-same-p implication, since no matching pair is supplied.

## Actual fields and the conditional exposed equalities

For each sign let U_+=p+s_+ in G_+, U_-=p+s_- in G_-, with Helmholtz, zero trace on its WHOLE Gamma, and s outgoing. They are the actual two forward responses; their traces are H^{1/2} and conormal traces H^{-1/2} on every bounded Lipschitz cell, and smooth on each open smooth wall piece. Let q_+=partial_nu+ U_+ and q_-=partial_nu- U_- be their actual normals, never freely assigned densities.

Conditionally assume the full complex far fields agree. The full outgoing expansion and unique continuation give U_+=U_- only on E at this step. Hence on X_+,

    U_- = 0,       partial_nu+ U_-=q_+.

On Y_+, only U_+=0 is initially known; the opponent value U_- and its nu_+ derivative are not identified with 0 or q_+. On B_+, U_- has no physical value. On all Gamma_+, q_+ is the one actual source normal and cannot vanish identically on any open patch. The symmetric statements hold with signs swapped.

With mathematical zero extensions W_+,W_- into OWN material and V=W_+-W_-, the actual pointwise cell restrictions are

    V=0 on E;   V=U_+-U_- on H;
    V=-U_- on A_{+-}=D_+ intersect G_-;
    V= U_+ on A_{-+}=D_- intersect G_+;
    V=0 on O=D_+ intersect D_-.

These values retain the entire hidden field and never evaluate a physical field inside its own solid.

## Nearest-prior exposed-angle check

The FULL local predecessor inputs/c107/C033/EXPOSED_COMPONENT_COMPLETE.md proves for any actual matched pair that an exposed transverse circle has a constant rational-pi normal angle. Its hypotheses are fixed original coefficient-one plane, complete zero walls, connected OWN exteriors, smooth one-sided materials, and exposed equality; it makes no claim on a hidden circle. Its proof includes finite boundary vanishing, common boundary jets, and the harmonic-polynomial two-plane argument. No historical verdict is a premise here.

For this geometry the exact cosine at a circle of radius r is

    nu_+.nu_- = (4c/a^2-1/r^2)/(4c/a^2+1/r^2).

At C_out it is 1/2, so the exposed angle is pi/3. This diagnostic geometry already passes that OLD necessary exposed-angle screen. At C_in its cosine is (3-4 sqrt(3))/13. That hidden angle is not a rational multiple of pi: twice its cosine has primitive minimal polynomial 13 z^2-12 z-12, whose conjugate sum is 12/13, so it is not an algebraic integer; twice the cosine of a rational multiple of pi is an algebraic integer.

Consequently, IF hidden equality were established as an additional premise, the same finite-jet proof at C_in would contradict the geometry. This is a conditional test of the contested arrow, not a proof that it holds, and not a counterexample to it. No hidden exposed-angle condition is imposed without hidden equality.

## Dependencies, first open arrow, reproducibility

Dependencies: elementary stereographic coordinate algebra and path connectivity; local physical regularity, full outgoing equality and finite-jet argument as supplied in the completely read C033 proof. The fixed-p forward problems themselves are not solved in closed form or numerically; no claimed value or near-root is invented.

First unproved arrow: does actual same-p exposed equality force equality (or a genuinely restrictive substitute) for the two different true-fluid continuations into H? The connected wall has an intervening buried belt, so ordinary propagation along the wall does not supply that step.

Reproduce by substitution into F_+,F_-, the displayed ball diffeomorphism and cell inequalities, and then the exact material-to-fluid normals. No perturbation of an assumed exact pair, angular truncation, numerical solve, source modification or tube is used.

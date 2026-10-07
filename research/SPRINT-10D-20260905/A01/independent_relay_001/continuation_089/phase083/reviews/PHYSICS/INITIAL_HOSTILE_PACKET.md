# C089 first substantive physical/geometry audit packet

NONAUTHOR_REVIEW, issued on the concrete A2 family, not a verdict on an empty framework. RH_MODE=RETHLAS_ONLY. Exact read inputs are bound in `INPUT_BINDING_INITIAL.json` and `INPUT_BINDING_GEOMETRY_V1.json`. Requested Astra/ultra; effective backend UNVERIFIED. This report does not author a replacement proof.

## Actual object and incidence

A2 freezes two complete radial solids about the distinct centers +/-2e3, radius 6 plus nine real Bernstein degree8 coefficients and a small real nonzonal term. Each beta lies in [-1/5,9/5]; the active starting pair is the exact second endpoint of phase074 REQ2(C), with all zeta zero. This is a pair of separate physical scattering problems, not two components within one problem. The old endpoint has known nonzero complete data and is not a same-data Newton base.

The transformation y=k O^T x with Oe3=d preserves the coefficient-one incidence exactly: exp(iy3)=exp(ik x.d). The f=4pi FF1 far field scales by 1/k and rotates; old phase074 FF1 norm numbers must additionally be multiplied by 4pi before comparison to C089 f norms. The exact original k is never optimized.

## Reconstructed geometric checks

The displayed Bernstein derivative estimates follow from convex combinations of first and second coefficient differences. At zeta=0, r is in [5.8,7.8], |grad_S r|<=8, and the second derivative along every unit-speed great circle is <=64. These give ||X''||<=87.8<88. The old complete chord/normal proof then gives reach >=5.8^2/(22pi^2)>3/20. This is a global nearest-point bound, not merely a curvature bound.

For the full declared zeta allowance, the stated amplitude and first-derivative bounds imply r in[5.79,7.81], |grad_S r|<=8.01. Direct exact rational checks give the normal numerator about the origin >=59241/10000>0; inward exclusive-ball clearance >=1/25; clearance from that ball to the opposite obstacle >=36/25; exclusive-center distance to the opposite closure >=169/100; own origin core radius>=379/100; support radius<=981/100. The union contains B5.4 with squared radial margin3641/10000. These checks support the claimed protected distinctness and radial exterior access. The full nonzonal reach is explicitly NOT CLAIMED by A2, so this report does not import the old zonal reach to that larger set.

Each obstacle is a complete embedded analytic radial solid. Positivity of the origin radial normal, with the origin inside, means an origin ray cannot reenter after exiting. Hence both individual and common exteriors have radial access: this selected pair has no hidden bounded common-fluid component. This scope fact does not license dropping wall pieces in a general pair or claim the selected family covers the original class.

For the radial increment eta, the physical normal speed is h=eta(omega.nu)/k and q_phys=k partial_nu_y U, so -h q_phys=-eta partial_r U. This matches the real Eulerian shape source on the same complete actual wall. Neither the derivative nor outgoing trial field needs evaluation on a wall segment inside the opposite solid.

## Hostile findings requiring current author response

1. The frozen starting beta is on boundary faces: plus indices2--8 and minus indices0,2--6 equal-1/5; minus index8 equals9/5. For a positive straight parameter step, their eta values must respectively be nonnegative or nonpositive. An unconstrained Jacobian cancellation can fail this requirement for every positive step. Authors must use a feasible tangent cone or separately freeze and prove an enlarged geometric neighborhood. This is an actual finite-family issue, not a theorem of impossibility for physical shapes.
2. The nonzonal extension lacks a stated proved uniform reach; preserve the active zonal scope until an author supplies the missing estimate. No falsity is asserted merely because the estimate is absent.
3. Old endpoint certification does not certify a current Jacobian or a new endpoint. A new full-response error bound must apply to the exact updated complete geometry and its real -hq source. Truncated outgoing trial coefficients and holdout values remain diagnostics unless their continuous whole-wall residual is transferred through a proved full exterior estimate.
4. A control-space witness can be broader than the feasible finite family, but a successful free linear fit cannot be called an admissible step until its family constraints are checked. The two directions of this implication must not be confused.

## Exact old-exclusion scope

Read the full phase074 permitted-family screen and statement. The origin core and union core prevent the named containing-domain small-eigenvalue sufficient criteria from covering this entire family. That does not prove absence of every other exclusion. The old sphere/contact checks refer to their exact base or hypotheses and cannot automatically classify the changed Bernstein endpoint. Conversely, its old certified positive norm already rules out the current starting pair itself as an exact collision. No literature or contact criterion is promoted to original uniqueness.

## First presently unsupported physical arrow

For a proposed new author step: a finite fitted trial/Jacobian direction at this exact constrained starting pair -> a feasible real complete-wall motion with a certified strict decrease of the two actual original-plane full far fields. No current packet has yet supplied that arrow, and this report does not claim it has failed mathematically.

## Reproduction

Run the installed interpreter on `geometry_exact_checks.py`; it uses only exact standard-library Fractions and emits `geometry_exact_checks.json`. Recheck the displayed global reach proof in phase074 `P_CORE_REQ2.md` section4. No environment changes, author code execution, verifier, Git, Goal, or outside reads occurred. This is the first hostile packet; a bound full-result review will follow the actual author result.

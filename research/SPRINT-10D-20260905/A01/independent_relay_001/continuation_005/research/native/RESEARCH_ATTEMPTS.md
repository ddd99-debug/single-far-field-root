# Actual continuation005 research attempts

RH_MODE=RETHLAS_ONLY; same history-aware lead and one bounded Astra/ultra helper. Original fixed-plane-wave uniqueness or an exact distinct physical pair remains the objective. This file records attempts, not automatic claim promotion.

## 1. Boundary Cauchy data and phase current

Proposed step: a closed exposed crossing curve, on which the physical boundary normal derivative vanishes, should conflict with the phase prescribed by the plane wave at infinity.

Direct calculation gives the current J=Im(conj(U) grad U), div J=0, and zero boundary flux. These identities impose no sign on the current or its circulation and do not by themselves exclude a critical curve. Writing U=rho exp(i phi) and testing div(rho^2 grad phi)=0 against phi on a bounded nodal domain would force constant phase only after proving a single-valued phase with controlled behavior at all zeros. The staged physical vortex constructions prevent assuming a global no-vortex premise. The previous exact flat-sector example also already rules out an unrestricted analytic continuation step through a crossing. No new physical counterexample or phase theorem results from this attempt.

First unsupported line: current conservation and the far-field phase imply a single-valued controlled phase on the relevant bounded region. Status: unsupported; the original physical uniqueness claim is not refuted.

## 2. Propagation into bounded common-exterior pockets

Proposed step: connectedness of both individual exteriors, their matching fields on the unbounded common exterior, and the exposed crossing classification should propagate equality into every bounded common-exterior pocket.

The helper derived a positive separation collar: physical exposed tangency rigidity and local transverse wedges imply that no bounded pocket can approach the exposed boundary, uniformly over all pockets. Each pocket has an open boundary patch of each obstacle inside the other's exterior. On those patches the difference field has trace minus the other total field or plus the first total field; these are not known to be zero.

The actual countertest uses two explicit smooth cap-shell obstacles, each with connected exterior, whose common exterior is an inner pocket plus an outer component. Their exposed intersection is one orthogonal closed circle. A smooth partition of a constant spherical single-layer density produces two outgoing fields with the SAME coefficient-one incident plane wave and exactly the SAME full far field, agreeing on the outer component but differing by a nonzero spherical eigenfunction throughout the pocket. The fields are analytic across their complete individual boundaries. Their own Dirichlet traces have modulus at least 3/4, so they deliberately fail the sound-soft condition and are not an original counterexample.

Complete formulas, support checks, spherical integration, geometry, and the precise missing implication are preserved in crossing_helper/GLOBAL_POCKET_TEST.md. This is a global path-continuation countertest; it does not reuse the old local flat-crossing construction as a new result.

## 3. Finite exposed envelopes for the full physical class

New proposal: encode every unbounded common exterior E(D,H) by nodal domains of one fixed real part v=Re U_D. At a boundary point of E lying in G_D, matching from E and the zero trace for H force U_D=0. Thus a nodal domain of v cannot straddle that boundary.

The fixed coefficient-one incident wave and O(1/r) outgoing decay first give one common ball containing every same-data obstacle. Every excluded nodal domain is therefore contained in this ball. Compact truncations prove that its restriction of v, extended by zero, lies in H_0^1 of a fixed larger cube and has energy quotient k^2. Different restrictions are orthogonal both in L^2 and in energy. The explicit sine basis bounds their number by the cube eigenvalue count M. Relative regular-openness, proved using the competitor's one-sided smooth boundary inside G_D, reconstructs E from the excluded finite set. Hidden pockets are included among excluded regions; no equality there is used.

Consequences in the complete candidate finite_envelopes_v1/blueprint.md: at most 2^M common exteriors for each reference; at most 2^M same-data supersets; every inclusion chain has at most M+1 members; finitely many actual competitors generate a possibly nonsmooth filled outer union containing the whole fiber. The original full smooth class is retained throughout these assertions. No finite physical-field span or finite azimuthal content is assumed.

Fresh native verification was requested with complete exact statement and proof. The independent helper separately reconstructed the nodal truncation, relative topology, common-radius argument, finite representatives, and chain bound.

## 4. Attempts to turn finite envelopes into full uniqueness

The encoding is of E(D,H), not H. If H is contained in D, then E(D,H)=G_D, so that single envelope contains no information distinguishing different such H. Even purely geometrically there is a continuum of distinct concentric balls H inside one larger D with that same envelope. Those balls do not have the same physical far field and are not counterexamples; they identify the noninjectivity of the geometric encoding, which an additional physical argument would have to overcome.

In crossing cases, exposed patches may fix entire boundary components by the previously verified common-component propagation theorem, but other components can be hidden behind the union. A blanket gluing argument fails at the pocket continuation step tested in section 2. The quadratic form of zero-extended fields on a putative maximal outer envelope has individual diagonal energy k^2 but uncontrolled cross terms supported by hidden pocket boundaries. Thus the already failed finite-physical-span shortcut is not recovered by the new envelope theorem.

## 5. Bounded boundary-component finiteness: a further actual derivation

Proposed new implication: for every integer m, the original same-data obstacles with at most m boundary components form a finite set. This would imply that any infinite full fiber must have unbounded boundary-component counts; it would not prove full uniqueness or finiteness.

Assume an infinite such subfamily with j whole boundary components already common to all members. Partition by the finite list E(D,H) relative to one member D and retain an infinite cell. If the cell is G_D, all its members are proper subsets of D after dropping D, producing a strictly descending reference step. The new chain bound prevents more than M+1 consecutive reference objects. If the cell is a proper subset of G_D, a relative boundary point q inside G_D lies on a shared exposed patch for every member. The earlier whole-component propagation theorem fixes a new common boundary component through q; it is new because all the previously common components lie in partial D. After at most m such gains, the common boundary exhausts every member's boundary and hence determines the obstacle, contradicting infinitude. The bounded helper was asked to test and fully write this argument. Its dependence on the complete c004 propagation proof must remain explicit in any verification input.

## Source use

Native theorem search was used for pocket continuation and nodal-domain spectral bounds, followed by public web search. KSS2023 arXiv:2301.04965v2 was downloaded under this continuation, extracted, and read in full. Its first-eigenvalue/Runge positivity construction changes the incident wave and is not a premise. The new finite-envelope proof instead includes its elementary cube spectral calculation. Search results about partial data, Maxwell fields, penetrable coefficients or added source measurements were not used as original uniqueness theorems.

## First open arrow for the original target

Exclude, or exactly realize with the prescribed physical field, distinct admissible smooth fillings behind the finitely many possible exposed envelopes. Neither finiteness of these envelopes nor a correct scoped verifier report makes that arrow valid.

## Final verification and subsequent concrete repair test

Both actual native runs returned correct with zero critical errors and zero gaps: finite_envelopes_v1 and the complete global_structure_v2 packet. The latter embeds the full finite-envelope, c004 geometry, component-stratum and pocket proofs; its report accepts all four scoped conclusions. The prepared global_structure_v1 request was never submitted and is retained as a pre-submission line-ending packaging revision.

Two later exact diagnostics are outside that frozen packet. FINITE_FIBER_TO_UNIQUENESS_TEST.md supplies a proper analytic polynomial immersion with finite fibers but T(-1)=T(1), blocking a generic local-to-global uniqueness inference. CAP_SHELL_PHYSICAL_REPAIR_TEST.md executes a first physical repair attempt: for every common complex amplitude, the reflection-balanced layer fields vanish exactly on the exposed equatorial circle and the plane wave equals 1. No amplitude can satisfy its required zero trace. These are preserved attempts with explicit scope and no invented native reports.

# Developed continuation006 research

RH_MODE=RETHLAS_ONLY. Original target: full fixed-plane-wave inverse uniqueness or an exact distinct admissible same-data physical pair. This research stays in the complete original class; the current first remaining arrow is stated once at the end.

## 1. A bounded monotone test repairs the old uncontrolled-phase argument

The prior phase-energy attempt could not justify a bounded globally defined real phase. The new test does not assume boundedness: if a lift theta exists on a bounded nonzero component, test the conserved current with arctan(theta) chi(|U|/epsilon). The error is at most a constant times the gradient energy on epsilon<|U|<2epsilon and tends to zero. Fatou's lemma makes the nonnegative integral |U|^2|grad theta|^2/(1+theta^2) vanish. This contradicts the actual plane's two real field directions.

Closed-one-form path integration therefore forces a nonzero integer phase period. This is stronger than the old statement that a complex Dirichlet eigenspace can have two independent real directions: it excludes every real phase lift, including unbounded ones, on the arbitrary rough complex nonzero component.

The same cutoff extends the current by zero as a compact divergence-free field. Its integral and every incident-normal slice flux vanish. Analyticity and the far limit j dot d -> k force forward and backward current within the component, and on all but countably many nonempty incident-normal slices.

The equal-far-field argument is used only on the unbounded common exterior. Its relative boundary in G_D is a zero set for U_D, so each nonzero component stays wholly in or out. If H is not contained in D, a nonzero point of H\closure(D) produces an excluded bounded component. Thus every distinct same-data pair forces the new circulation obstruction in at least one orientation, regardless of crossings or hidden pockets. For a nested pair every nonempty added material component contains such a loop. A member with no bounded phase-period component contains all competitors; this is a maximality statement, not a singleton conclusion.

Complete proof and first fresh accepted report: circulation_v1/. The native verdict is correct with zero errors/gaps. It is scoped, author-side verification; original uniqueness is not asserted.

## 2. Incident-current positivity fails for an actual smooth physical obstacle

The natural next bridge was j dot d>=0 for every physical plane-wave field. This would exclude the compulsory backward current. The helper first tested spheres with the exact infinite-series formula truncated for floating exploration. Those scans did not find backflow; they neither prove positivity nor certify their truncations. Scripts and raw outputs remain in current_helper/.

An exact construction then removed numerical dependence. The displayed smooth cup has a blind fluid cavity. A cylinder under each mouth disk has its side and bottom inside the material. Because the full Dirichlet condition makes the current zero on material and its boundary, the zero-extended current has exactly zero aperture flux. A single sign on any whole mouth slab would force current zero on an open fluid set; real analyticity and the far limit k contradict this. Both signs therefore occur at every positive frequency for the actual coefficient-one plane, outgoing solution and complete smooth boundary.

The countertest retains all physical hypotheses for a single obstacle. It refutes the universal sign bridge, not original uniqueness. The aperture-bounded cavity is not a bounded component of {U!=0}.

## 3. Exact physical backflow does not even imply a field zero

The next test asked whether the cup's backflow necessarily indicates phase topology. The completed answer is negative. For any fixed smooth obstacle, a directly derived static-layer inverse and small-frequency perturbation bound give a uniform scattered-field estimate C/r. On a fixed large outer sphere the real part of the total field is positive for small frequency. The negative-part energy identity, with an elementary cube Poincare bound, makes the real part positive throughout the bounded fluid region. Outside it the scattered field is smaller than one quarter of the unit-modulus incident wave. Thus the field has no exterior zero.

The inner principal argument agrees with the outer incident phase plus the principal argument of the small scattered correction on a common annulus. This constructs a global real phase without assuming simple connectivity. Scaling this actual cup back to the originally prescribed k,d preserves the exact boundary and outgoing conditions. It has backward current, no zeros, no bounded nonzero components, and zero phase periods on every loop.

This is a sharper actual physical failure of a converse to the necessary current condition. It does not provide an ambiguity-producing component. All layer inversion, kernel estimates, trace consistency, positivity and scaling are included in the complete second verifier input. The source survey was diagnostic only; its cited results were not substituted for these proofs.

## 4. Infinite phase powers do not force an infinite low-energy span

After discovering nontrivial phase topology, another direct attempt was to exploit the infinitely many trial fields rho f(q), q=U/|U|, to contradict finite spectral capacity. This was tested by computing the complete form, including mixed terms.

The pushforward of A dx, A=rho^2|Im(dU/U)|^2, under q is exactly uniform measure on the circle, by current conservation tested against periodic primitives. The amplitude equation and justified modulus cutoffs give

    Q[rho f(q)] = E/(2pi) integral_0^(2pi) (f'^2-f^2).

If the phase-period subgroup is mZ, the primitive root q0 satisfies q0^m=q and gives

    Q[rho f(q0)] = E0/(2pi) integral_0^(2pi) (f'^2-m^2 f^2).

The trial space consequently has exact negative index 2m-1, radical dimension two, and maximal nonpositive dimension 2m+1. Degrees above m have positive energy. Infinitely many phase powers therefore fail to produce infinitely many nonpositive directions. This is a complete newly computed failure mechanism, not the older unsupported cross-energy span claim or a repetition of the initial eigenvalue-multiplicity observation.

The full derivation is preserved in PHASE_POWER_ATTEMPT.md and included in bridge_tests_v2 with all complete dependencies. No spectral refinement is presented as the original result.

## 5. Exact separable zero-cell construction is also excluded

After the first bridge failures, a further direct attempt tested a closed straight waveguide cell with complete zero caps and side walls. For any nonempty physical obstacle, a local nonzero constant-coefficient directional ODE for its total field is impossible. Analytic continuation makes the ODE global; derivative decay forces it to annihilate the incident plane too. The scattered field then solves the same ODE on complete lines lying outside the obstacle's transverse projection. Its decay at both ends kills every exponential-polynomial solution, forcing zero scattered field and contradicting the full sound-soft boundary.

A bounded straight product zero cell has only finitely many longitudinal sine modes: every coefficient lies in H_0^1 of its arbitrary bounded cross-section, and modes with longitudinal frequency at least k vanish by energy and Poincare. Thus it supplies precisely the forbidden ODE. The complete proof handles interior zeros in the cutoff, the equality-frequency case, rough cross-sections, and all orientations relative to the fixed incident direction. The fresh input is product_cell_v1/.

This directly rules out an exact full-boundary separable cavity construction. It is not a finite Green-source extension and does not assert that general hidden cells are products. The attempted extension to arbitrary curved cells fails: the auxiliary spherical Dirichlet field sin(k|x|)/(k|x|) is analytic and has a whole spherical zero boundary but no local constant-coefficient directional ODE. CURVED_CELL_EXTENSION_TEST.md preserves this supplementary exact diagnostic, which is not separately native verified and is not a premise of the product theorem. The general curved physical separator remains outside this reduction.

## 6. What remains mathematically open

The conserved-current constraints prove a new necessary condition on every possible distinct pair. The apparent upgrades have now been tested: a sign law is false for actual physical fields, phase powers have a finite explicitly computed nonpositive index, and finite longitudinal separation excludes product cells but does not carry over to general curved cells. Even zero-free physical scattering can have backward current, so the latter alone does not detect the needed topology.

First open arrow: **exclude, or exactly realize as a distinct same-data pair, an ambiguity-producing bounded complex nonzero component with nonzero integer phase period under the full original plane-wave and whole-boundary conditions.**

No full uniqueness or exact same-data pair has been obtained. The full geometry, boundary field and outgoing constraints remain necessary; no source statement, numerical scout or scoped verification changes that target.

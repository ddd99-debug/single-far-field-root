# C3 finite-window block: author audit

This is an author self-check, not a verifier verdict or an independent review.
The whole result remains UNVERIFIED, and no fact_submit is authorized.

1. **Exact object.** Equations (7)-(8) are a retarded convolution of the exact
   local Friedrichs sine propagator with two actual unfolded free-sine legs,
   gate commutators and microlocalizers. The outgoing commutator is explicitly
   transposed. Ordinary Dirichlet reflection signs and odd-lift signs are
   fixed, not selectable complex coefficients.

2. **Time windows.** The exterior legs have cutoffs psi(time/R); local travel
   has rho(time/sqrt(R)); total time has Theta(time/R). For the standard
   annular gates T_1=4(1+b_+) and T_2=T_1+1 are fixed. The cutoff covers
   every front of the two-node passage and all additional local paths within
   this window. It does not restrict the exact kernel to just two events.

3. **No omitted frontier.** The microlocalizers can be one at the geometric
   frontier. Their supports do not depend on an angular gap. No moving-cone
   half-axis variable is expanded or truncated in the proof. The full
   exterior distance, including its Fresnel curvature, is retained in (18).

4. **Both fluid sides.** The Friedrichs domain is on the whole slit model,
   including the direct sum of components when the infinite rays separate
   them. Internal sector copies are not identified. The free-tip variant
   retains its 4pi double and permits passage around that tip.

5. **Point sources are physical.** Each input to the local propagator is
   C applied to a free point-source sine wave on a given actual unfolded
   leg. There is no independent prescription of the two tip densities or
   reuse of C1's original-plane currents.

6. **Leg normalization.** In cluster coordinates distance is O(kappa) and
   frequency is kappa, so the free scalar leg has size O(kappa^-1). A gate
   derivative costs kappa. A single first-order commutator therefore makes
   an O(1) L2 source on a fixed gate. Two-dimensional dilation introduces
   no additional scalar Green-kernel factor.

7. **Core norm.** At the resonant spectral variable sigma=kappa, the compact
   time transform is of size C/kappa. At sigma<=kappa/2 the mean-value
   formula avoids an artificial 1/sigma singularity. At sigma>=2kappa its
   rapidly decreasing Fourier numerator controls every required domain gain.

8. **Domain orders.** D_s is the actual Friedrichs power scale. The core
   bound is D_s -> D_(s+r) with kappa^(r-1), not a frequency-independent
   arbitrary gain. Compact gate microlocalizers are uniformly bounded in
   this scale because their supports avoid vertices and their kernels have
   an explicit integrable Schur bound. Ordinary H^s is only used in those
   smooth charts.

9. **Smooth remainder.** The local decomposition retains the exact band
   propagator and puts only its spectral off-band part in E_kappa. Formula
   (17) proves D_-J -> D_(J+2) with kappa^-A for all preselected A,J.
   The exterior free-tail difference has a separate integration-by-parts
   bound with all fixed source/gate derivatives. No geometric-parametrix
   remainder with an unproved uniform constant is introduced.

10. **Finite composition.** N blocks with N-1 first-order interfaces retain
    kappa^(r-1) from D_s to D_(s+r). If a proposed assembly inserts different
    interface orders, the exponent is r+sum d_i-N. An off-band remainder
    can absorb any fixed list of these losses. N is not allowed to grow
    with R in this conclusion.

11. **Control derivative.** Both panel endpoints translate together. The
    exact local operator and all material gate cutoffs are constant after
    that translation. Actual developed source/target coordinates move by
    O(kappa^-1). Their physical phase derivatives are O(1), including
    reflection-line offset derivatives. The proof differentiates these
    formulas; it does not infer differentiability from uniform estimates.

12. **Source derivatives.** Fixed source-coordinate derivatives are included
    before forming the L2 pairing. A fixed normal extension gives the
    requested source-normal derivatives as explicit finite combinations;
    when a tangential derivative is applied, its normal-vector coefficients
    are differentiated too. No source circle is growing with R.

13. **Finite propagation.** Equality with the actual M graph is proved for
    the whole compact-time sine block using local form energy. The local
    model may be disconnected at infinity, while the finite graph is not:
    paths around distant ends need time of order kappa in cluster units,
    beyond T_2. Separately nonlocal spectral projectors are not asserted
    equal between the two geometries.

14. **Three tempting false extensions are excluded.** The local off-band
    E_kappa is not the graph's late-time weak-Huygens error. The time window
    T_2 is fixed in cluster units, not of order kappa. The point estimate is
    not automatically the complete W_a/Y feedback norm until all actual
    paths and late returns have been assembled.

15. **Concrete growing-window countercheck.** With rho_0(t/T), evaluation
    at sigma=kappa is asymptotic to T integral(rho_0)/(2kappa). For T~kappa
    the unrestricted L2 norm is order one, witnessed in Euclidean space
    by Fourier-supported L2 packets. This refutes the proposed unrestricted
    spectral bound, not the spatially localized return bound of the actual
    graph. No nondecaying physical output was found.

16. **FHH comparison.** The complete Section 4 proof was read, including its
    midpoint composition, joint length phase, and elimination of the three
    internal stationary variables. It provides the correct four-front
    representation. This author proof does not claim its unquantified
    long-leg smooth remainder has been uniformly bounded; it avoids that
    remainder by retaining the exact local band operator.

17. **Earlier native result.** Fact 7408e92180c4a7e1 is accepted for its other
    two-arm screen. Its fixed cone separation and strict angular margins
    are not assumed here. The earlier central-delta/full-resolvent error
    177dc is avoided: no bare full resolvent is applied as a smoothing map.

18. **Unpaid whole-graph analysis.** A uniform finite-gain weak-smoothing
    construction for all macro transitions and arbitrary late repetitions,
    its first material derivative, both Euclidean-end free tails, a small
    error for a Neumann inverse, and same-order polynomial full-resolvent
    bounds remain. The right-angle connector's geometric mirror branches
    remain present; the old no-three-cone condition is not reused.

19. **Project scope.** Original-plane illumination, actual M-rank, positive
    thickness, central connected ports and the final two obstacles are
    separate. The result does not establish the original problem or a
    counterexample. It is a candidate solution of the bounded local kernel
    interface, at the exact fixed local time scale stated.

20. **Workflow.** TASK, fixed PROBLEM/current GUIDANCE, both full supplied
    geometry notes, the native carrying proof, relevant rejection, and the
    exact cited paper portions were read. No other worker's private memory,
    no new actor, no mathematical computation, no external message, and no
    native gate were used. The whole proof is to be published as one GM
    proof_attempt, with the required full timestamped round report.

Recommended next action: independently review the exact attachment and domain
bookkeeping of this whole candidate, then use it only after the project's
authorized native gate accepts it. Its first substantive downstream task is
the whole-graph late-time estimate, not further scalar Fresnel expansion.

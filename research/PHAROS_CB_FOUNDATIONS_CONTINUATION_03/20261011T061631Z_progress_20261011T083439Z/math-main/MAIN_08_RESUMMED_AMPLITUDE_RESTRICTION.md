# Main derivation08 — a resummed amplitude can destroy uniform short-arc restriction

2026-10-11T08:05UTC. UNVERIFIED main method test. No assertion that the actual two-wall recurrence has the asymptotic form below. The test separates three questions: formal solvability, individual convergence, and degree-uniform restriction. It is not a physical counterpair or a separate spectral project.

Let I be a nonempty proper arc of the circle. Suppose a continuous real function h has max_I h < max_T h. Let h_max=max_T h, and choose delta>0 so that sup_I h <= h_max-3delta. A small arc J around a maximizing point has h>=h_max-delta and positive length. For any real phases phi_j and positive integers n_j tending to infinity, consider

    u_j(theta)=a_j(theta) exp(n_j h(theta)+i phi_j(theta)).

Assume |a_j|<=C everywhere and |a_j|>=c>0 on J, uniformly in j. Then

    ||u_j||_(L2(I)) <= C |I|^(1/2) exp(n_j(h_max-3delta)),
    ||u_j||_(L2(T)) >= c |J|^(1/2) exp(n_j(h_max-delta)),

so the normalized restriction ratio is at most

    (C/c) sqrt(|I|/|J|) exp(-2delta n_j) ->0.

Any linear space containing all these normalized functions fails a lower bound ||f||_(L2(I))>=c_I||f||_(L2(T)). No Fourier-density or completeness assertion is used. A relative perturbation e_j with ||e_j||_2=o(||u_j||_2), and even with only the corresponding small restricted norm, preserves this failure by the triangle inequality.

By contrast a REAL diffeomorphism theta->psi(theta), with derivative bounded above/below and a fixed nonvanishing bounded multiplier, transfers a valid restriction inequality from the original function space to its pullback, by a change of variables. It changes the observed arc to psi(I). This is the reason that a large first variation of phase transport does not alone defeat a resummed restriction mechanism.

MAIN_03's leading fifth-wall coupling has both a real amplitude generator n h_q and a phase-transport generator i m v_q. In its notation a=sqrt(b), c=2/(kappa eta zeta),

    h_q=c(6a^2-q^2)/(9a^2-q^2) g_q,
    v_q=i c q/(9a^2-q^2) g_q,

away from q=+/-3a. For a real cosine wall perturbation, the leading amplitude function is generally nonconstant. This finite Taylor coefficient does NOT prove that full solutions have the exponential envelope above: later terms, normalization, the two transverse branches and changed PDE may alter it. A valid WKB/resummation argument with controlled errors would be required. At the accidental coefficient zero q^2=6a^2, even this first amplitude diagnostic changes and cannot be extrapolated.

Therefore the concrete follow-up after a convergence theorem is to determine whether the actual normalized angular slices behave as a bounded real pullback of sparse phases, or develop a degree-growing nonconstant envelope. The former could preserve a C076-type restriction mechanism; the latter would require a different norm/consumer or a different route. Individual local analyticity supplies neither alternative. General X remains open, and this test does not invalidate a restriction theorem with additional hypotheses.

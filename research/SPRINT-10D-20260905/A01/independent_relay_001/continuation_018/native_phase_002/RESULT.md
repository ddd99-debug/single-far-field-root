# C018 phase 002: full dipole range and researched nonlinear impasse

Terminal verdict: **CHECKPOINT**.

Original problem status: **UNRESOLVED**. Neither original alternative A nor B has been established. RH_MODE=RETHLAS_ONLY; exposure=FRESH_CONTEXT_POST_REVEAL_REASSESSMENT with subsequent explicit continuation exposure. Required model identity gpt-6-astra/ultra; effective backend identity UNVERIFIED. This native lead does not make a root publication or global claim-promotion decision.

## Strongest new result

The suggested complex dipole q0=j1(kr)(x+i y)/r on its first two zero spheres admits the full smooth first-order insertion of the exact coefficient-one plane. The result includes every angular degree, both complete boundary traces, smooth real velocities at the critical poles, and an actual outgoing Helmholtz correction. It is not inferred from the root's stable finite sections.

The root reduction was checked independently: K=(1-mu^2)d_mu^2, the conjugation and associated-Legendre normalization, two parity-tail equations, gauge freedom, and the residual-decay condition are all retained. A 110-digit directed-interval finite-core inverse was combined with exact uniform estimates for every degree above the core. Its preconditioned infinite perturbation norm is below 4e-96. The complete proof and executable source are in FIRST_ORDER_PROOF.md and certify_tail_core.py.

The actual native first-order verifier returned `correct`, with empty critical_errors and gaps. Its immutable request, raw response, structured response, and exact verified proof are in first_order_verification/. This verifies a genuine physical tangent at an auxiliary incidence; it does not construct original single-plane obstacles.

## Actual second-order attack

SECOND_ORDER_REDUCTION.md and the complete proof in second_order_verification/ establish the following exact reduction. Every smooth first-order homogeneous freedom is the one real radial selfmode. All other azimuthal pairs are excluded by the all-order connection identity and certified infinite inverses. At second order, the degree-one self row cancels exactly by shell flux conservation. The paired sectors reconstruct smoothly, including the extra critical-pole divisibility. The only remaining range condition for the affine incidence path is rapid decay of

    x_l=[h_(b,l)-Re(t_l)h_(a,l)]/Im(t_l), l>=2,
    t_l=h_l^(1)(b)/h_l^(1)(a),
    h_R=Im[2(conjugate(f_R)A'_R+f_RB'_R)/(j1'(R)sin(theta))].

Every denominator here is nonzero. The same criterion covers every allowable real radial homogeneous parameter. If it holds, real accelerations and a common outgoing second field reconstruct on both whole spheres. The explicit density-area jets rho=W_r and sigma=V_r+(1+Delta_Gamma)(v^2 partial_r q0) prove BOTH full interior source-reproduction equations and the equality of the full second-derivative far fields. No boundary-phase condition was substituted for those source identities.

The nonlinear calculation was actually upgraded from finite diagnostics to interval enclosures including the full plane and every omitted tail. It certifies x_20>7e14 and, for any smooth second jet along the fixed affine incidence path, ||eta_a||_infinity>7e13 in k=1 coordinates (7e13/k for physical length coordinates with the same parameter). The bound remains valid for the entire allowed first-order affine family. These are finite magnitude statements. They do not prove that a smooth second derivative fails to exist, and the numerical size depends on the fixed incidence normalization and parameter.

The actual native second-order verifier independently reran BOTH corrected interval programs and returned `correct`, with empty critical_errors and gaps. The exact selected statement is the range equivalence and necessary magnitude bound; its verdict expressly leaves rapid decay, second-jet existence, nonlinear continuation and the original problem undecided. See second_order_verification/{REQUEST.json,RESPONSE_RAW.json,RESPONSE.json,blueprint_verified.md}.

## Executed repairs and the first unsupported implication

The real radial freedom and scalar reparametrization do not change the higher self range condition. Rescaling the auxiliary dipole can shrink a finite curvature bound but does not change rapid-decay membership. The putative positive degree-one quadratic obstruction was rejected because its row is identically zero by flux.

A more substantive repair was derived and tested: let the auxiliary dipole tilt along

    q_t=(1-t)[q0+t j1(r)c dot omega]+t p.

This still ends at the exact fixed plane p. TILT_REPAIR.md gives the exact effect: modulo rapidly decreasing sequences, the axial tilt changes x by the real span of

    E_(2n)=(4n+1)(-1)^n y_(2n)(a), E_(2n+1)=0,
    O_(2n+1)=-(4n+3)(-1)^n y_(2n+1)(a), O_(2n)=0.

Transverse tilts add only smoothly solvable paired sectors. The complete unabridged correction, including its rapidly decreasing terms, is preserved. This tilt derivation was checked independently by the bounded support role; it was not part of either native verifier submission. The executed finite quotient probe does not certify membership in this infinite affine space.

A further noncancellation attempt identified formal exponential scales b^2/a and a. Its first unsupported implication is the passage from a larger-scale coefficient asymptotic to an uncancelled smaller exponential contribution in the complete quadratic, two-wall expression. Opposite complex phases, continuous transform support, and subexponential corrections prevent that inference without additional proof. The actual forcing's transform singularities have not been established. The downloaded primary Borel-method paper and its proof discussion were inspected; they do not supply this missing physical analysis. No heuristic exponential-type conclusion is used as a theorem.

**Exactly one first open arrow:** determine whether the exact self sequence x belongs to span_R{E,O} plus the rapidly decreasing sequences. This includes the affine path as the zero-tilt case. A positive resolution would only supply second-order jets for the corresponding repair; the later nonlinear path and exact pure-plane endpoint would still require proof. A negative resolution would exclude this local route, without deciding the original arbitrary-obstacle problem.

## Reproduction, evidence and preserved revisions

Run certify_tail_core.py with the permitted installed interpreter. The complete nonlinear reproduction is support_second_order/NONLINEAR_INTERVAL_CERT.py; its final actual log is NONLINEAR_INTERVAL_ATTEMPT4.log. The earlier N=20,32,48,64,80 diagnostic runs remain explicitly noncertifying for the infinite nonlinear sequence. TILT_REPAIR_PROBE.py is likewise marked diagnostic.

An author audit found that composite scalar rounding expressions for an optional tiny solution enclosure were not automatically outward. The original source/output/proof were preserved in preserved_interval_v1; the existence inverse caps did not depend on that optional enclosure. The expressions were replaced by full interval operations, the first certificate was rerun, and the nonlinear certificate was recopied and rerun. All old nonlinear versions and real failures remain in the support folder. The second independent verifier checked the corrected versions successfully. Actual verifier JSON was never edited to manufacture a verdict.

All new task-controlled outputs are in this phase folder. Native memory entries use the original problem_id and remain append-only. Phase-1 terminal files and manifests were not overwritten. Only the one existing support role was reused; no Device B, new model controller, Git/Goal operation, installation, service modification or external paid API was used. The optional physical_degenerate_base documents were not read or treated as premises. Public source provenance and the narrow explicitly authorized continuation-file exposure are recorded separately.

CHECKSUMS.sha256 and FINAL_CHECKS.json cover this phase packet. The original working blueprint remains unverified. Only the two explicitly scoped proofs have blueprint_verified.md files.

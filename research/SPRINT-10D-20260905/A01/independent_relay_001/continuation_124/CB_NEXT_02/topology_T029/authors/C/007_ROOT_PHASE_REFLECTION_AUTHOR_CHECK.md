# C007 — bounded author reconstruction of the complete phase/mirror-defect proposal

Terminal verdict for this author follow-up: CHECKPOINT.

Assessment: no mathematical gap found in the stated CONDITIONAL estimate. It is a sound whole-surface quantitative consequence of actual transversality, full tangential residual control, a full fluid-neighborhood Hessian bound, reflection symmetry and connectedness. Its local mechanism is standard quantitative zero-sheet separation; the connectedness step makes the conclusion global without assumed initial Hausdorff closeness. It does NOT establish the hypotheses on a constructed torus wall, a state/coverage gain, a real inverse, or CB/SC.

This is an AUTHOR check in the SAME owned context, not a fresh nonauthor report or service acceptance. No future nonauthor report was read. No repair is required for the proof as scoped below; the extra scope comparisons are author observations and carry no independent acceptance.

## 1. Exact input and provenance

FULL input: results/c018_topology/T029/owner_inputs/ROOT_PHASE_REFLECTION_PROPOSAL_001.md and its adjacent ROOT_PHASE_REFLECTION_PROVENANCE_001.md. The provenance says M reconstructed the mathematical text from ROOT's visible message using ordinary newlines. It does not assert external-byte equality, and C did not read the external path. The staged proposal's actual bytes are bound in this addendum's input record.

FULL comparison input: A004_ACTUAL_REFLECTION_AND_CRITICAL_SEPARATOR.md; C003 and C005 reread. Relevant complete priors retained from earlier FULL reads in this SAME context: phase059 submitted statement/proof including its fixed-obstacle appendix and parent LITERATURE_COMPARISON; C081 B4 proof and foundations. No new bibliography search or corpus sweep was performed. The local direct-proving skill was read FULL; its memory/search procedures remain superseded by the current no-retry instruction, with new local append records only.

## 2. Exact conditional statement being checked

Let S be an affine Euclidean reflection in a plane Pi. A is the nonempty smooth bounded connected material in the actual problem, with connected own exterior G_A, S(A)=A and the SAME coefficient-one incident plane p satisfying p(Sx)=p(x). The actual solution U=U_A therefore obeys U(Sx)=U(x) in G_A. For A001 these are its two specified reflections, not arbitrary rotations.

Let B be a smooth bounded connected material with connected complete boundary Sigma and connected own exterior, with closure(A) strictly inside B. Require the ACTUAL whole real-wall condition

    Re(eta U)=0 on Sigma,       P=Im(eta U),       U=iP/eta,

with eta a smooth nonzero test multiplier transported to the actual surface. It changes no physical source. A prescribed ACTUAL unit direction n0 on Sigma obeys

    D=Re(eta grad U.n0)>=kappa>0.

Set a0=min_Sigma |eta|>0, a1=max_Sigma |eta|, L_eta=||grad_Sigma eta||_infinity,
P0=||P||_infinity and P1=||grad_Sigma P||_infinity, all with the actual surface metric. Define

    T0=P1/a0+L_eta P0/a0^2,       lambda=kappa/(2a1)>0.

Assume T0<=lambda. Put g=dist(Sigma,closure A)>0. Choose delta>0 with delta<g/2. Let H bound the FULL complex Hessian of U on the CLOSED delta-neighborhood of S(Sigma), and assume H delta<=lambda. A sufficient precise Hessian convention is

    |D^2U(z)[v,w]|<=H |v| |w| for all real vectors v,w

on that entire neighborhood. A larger real Euclidean operator norm of the full complex Hessian also suffices. A bound only for Re U, only for tangential derivatives, or only at sampled points would not suffice.

Put K=4P0/(a0 lambda), and s=d_H(Sigma,S(Sigma)). The checked conclusions are

    K<delta  =>  s<=K,                                         (C7.1)
    P0 >= (a0 lambda/4) min(s,delta) in all cases.              (C7.2)

No actual numerical values, parameter-uniform bounds, second wall or favorable residual are assumed to have been attained by the current torus research.

## 3. Full tangential estimate and the true normal

Differentiate U=iP/eta along Sigma, not on an old reference wall:

    grad_Sigma U=i eta^{-1}grad_Sigma P
                   -i P eta^{-2}grad_Sigma eta.

The ordinary norm triangle inequality gives ||grad_Sigma U||<=T0. Let nu be B's actual outward unit normal and q=grad U.nu. Orthogonal decomposition of the real unit vector n0 into its normal and tangential parts gives

    kappa <= |eta| |grad U.n0|
           <= a1 (|q|+|grad_Sigma U|).

Thus |q|>=kappa/a1-T0>=lambda. No equality between n0 and nu, no angle bound, and no substitution of an old normal are used. A purely tangential n0 cannot satisfy these inequalities under the displayed smallness budget; the proof does not silently grant it a normal component.

For y=Sz, z in Sigma, the reflected material's outward normal is the linear orthogonal part of S applied to nu(z). Differentiating the ACTUAL identity U(Sx)=U(x) gives q_y=q_z, with no complex conjugation. Hence the same lambda bound holds on ALL S(Sigma). The absence of critical normal points is derived from the hypotheses, not imposed on general CB.

## 4. Gap and Hessian domain

Because S preserves A and Euclidean distances,

    dist(S(Sigma),closure A)=g.

Every point within closed distance delta of S(Sigma) has distance at least g-delta>g/2 from A. That whole closed neighborhood is true G_A. It is compact; for any fixed such neighborhood U is smooth there. The proposal still needs a value or protected bound H when used quantitatively; compactness alone supplies no useful uniform constant over changing geometries.

The neighborhood may lie inside B or inside S(B). That is legal because the ONLY field evaluated is the already-defined U_A in G_A. No unknown U_B is evaluated through its solid. No comparison-fluid component or physical source is erased. The proof does not require that this neighborhood be a tubular coordinate chart or have a unique nearest-point projection.

## 5. An actual intersection anchors the local estimate

Choose x in nonempty A. Since S(A)=A and A is connected and open, a path in A from x to Sx crosses Pi, unless x is already in Pi. Thus A intersects Pi in a nonempty planar open set. Since A is strictly inside B, B intersects Pi in a nonempty bounded planar open set. The latter has a nonempty boundary in Pi, and each of those boundary points belongs to Sigma: it lies in closure B but cannot be an interior point of B.

Hence some x_star in Sigma is fixed by S, and Sigma intersects S(Sigma). This step does not require star-shapedness, spherical topology or an exposed common wall. The specific torus is nonempty; empty material is not an object in this application.

## 6. Nearest-point and Taylor step, independently rebuilt

For x in Sigma put rho=dist(x,S(Sigma))<delta. If rho=0 there is nothing to prove. Otherwise compactness of S(Sigma) gives a minimizing y. There may be several minimizers; ANY one suffices. Differentiating squared distance along every tangent at this smooth surface point shows

    x-y=epsilon rho nu_{S(B)}(y),       epsilon in {+1,-1}.

Choose one unit complex number c with Re(c q_y)=|q_y|. This c is held CONSTANT along this one segment; it is a scalar proof device, not an incident-wave control or a globally chosen phase. Every point y+t(x-y) has distance at most t rho<delta from S(Sigma), so the whole segment lies in the already paid true-fluid neighborhood.

Taylor's integral formula and the full Hessian bound give

    U(x)-U(y)=epsilon rho q_y+R_xy,
    |R_xy|<=H rho^2/2.

Therefore, with either normal orientation,

    |Re(c(U(x)-U(y)))|
      >=rho|q_y|-H rho^2/2
      >=lambda rho/2.

The last inequality uses rho<delta and H delta<=lambda. The lower bound is not invalidated by nonzero tangential derivatives, because the minimizing displacement is EXACTLY normal at y.

At x, |U(x)|<=P0/a0. At y=Sz with z in Sigma, |U(y)|=|U(z)|<=P0/a0. The second estimate uses actual source symmetry, not a value of eta at an unassigned reflected point. Thus

    lambda rho/2 <= |U(x)|+|U(y)| <= 2P0/a0,
    rho <= 4P0/(a0 lambda)=K.                                (C7.3)

No finite-mode, flux-only or point-sampling residual has replaced the full P0 or P1.

## 7. Whole-wall propagation and both directions of Hausdorff distance

Define E={x in Sigma:dist(x,S(Sigma))<delta}. It is nonempty by section5, and open by continuity of distance to a closed set. If K<delta, section6 gives distance<=K at EVERY point of E. Any limit in Sigma of such points still has distance<=K<delta; therefore E is also closed in Sigma. The assumed connectedness of the WHOLE Sigma gives E=Sigma.

This proves sup_{x in Sigma}dist(x,S(Sigma))<=K. The reverse directed supremum is identical by the involutive isometry S: dist(Sx,Sigma)=dist(x,S(Sigma)). Hence C7.1 follows. No prior global closeness, local graph reach or hidden continuation is being smuggled into this step.

If K>=delta, P0=a0 lambda K/4>=a0 lambda delta/4, which implies C7.2 immediately. If K<delta, C7.1 gives s<=K<delta, and the same identity implies C7.2. The equality case K=delta is handled by the first case; an open-and-closed argument at equality is not needed. At P0=0 the result gives exact reflection symmetry, with normal noncriticality already paid above.

## 8. Explicit uniform-family reading

For a family of attempted corrections, the claimed obstruction to P tending to zero requires genuinely uniform protected constants. For example suppose

    a0>=a_*>0, a1<=a^*, kappa>=kappa_*>0, g>=g_*>0,

the actual T0 condition holds, and a single H^* bounds the full Hessian on every actual closed delta_* neighborhood, with

    0<delta_*<g_*/2,       H^* delta_*<=kappa_*/(2a^*).

Then any preserved asymmetry s>=s_*>0 entails the explicit lower bound

    P0 >= [a_* kappa_*/(8a^*)] min(s_*,delta_*).

Without those uniform quantities, pointwise existence of some delta for each surface does NOT yield a uniform phase floor. If norms are supplied on a reference surface, the actual inverse differential of its graph map must bound transport of both grad P and grad eta. This is exactly the cost caveat in the proposal, not a newly available geometry estimate.

## 9. Comparison with C003, A004 and the FULL relevant priors

C003 already supplies exact reflection inheritance for a complex zero wall under its regular-part/fixed-point criterion, including finite critical sets. A004 strengthens the qualitative route using connected regular parts and the full-side/volume argument, and also treats regular real walls of reflection-invariant scalar tests. ROOT's P=0 case is a quantitative-proof presentation of that already available noncritical consequence, not a new exact-wall exclusion.

The additional printed content relative to those author files is C7.1-C7.2 for a NONZERO whole phase, with explicit eta, tangential, normal, gap and Hessian budgets and no initial global closeness. It is a standard local quantitative separation argument propagated to the whole connected surface; mathematical validity does not imply worldwide or whole-corpus novelty. Novelty remains UNKNOWN. C081's full proof handles phase periods and actual zero sets; none of its phase-lift or vortex exclusions is silently used here. Phase059's full proof requires a continuous rotational chamber action; this reflection estimate supplies no such action.

There is an important already-covered special case. If eta is a nonzero CONSTANT, w=Re(eta U) is reflection invariant, and D>=kappa makes its complete real zero wall regular. A004 already forces EXACT mirror inheritance without any small P, P1 or Hessian budget. In that case the quantitative bound is weaker than the existing qualitative conclusion.

For the natural physical demodulation eta=p^{-1}, w=Re(p^{-1}U) is also reflection invariant. On its real wall, p^{-1}U=iP, so the ACTUAL directional derivative is

    grad w.n0 = D+kP(d.n0).

Thus P0<kappa/k guarantees regularity and A004 again yields exact mirror inheritance, without using the quantitative small-tangential/Hessian argument. This observation does not replace D by a full demodulated derivative silently; the extra plane term is explicitly retained. The proposed tool's genuinely broader stated situation is an arbitrary transported eta for which no reflection-invariant scalar test or its regularity has been established. Neither eta choice creates illumination freedom.

## 10. First unpaid application, status and reproducibility

Within the exact conditional proof, first unsupported implication found: NONE. That is an author reconstruction finding, not a nonauthor or service verdict.

The first unproved actual application arrow remains: construct a complete real wall for the SAME actual torus response and establish its full residual/transversality/neighborhood budgets in a regime useful for original-p phase realization. No current source read supplies that wall or those useful bounds. A mirror-symmetric nonrotational B can still differ from A; critical transitions, loss of a protected budget, and nonnested configurations remain allowed.

Reproduce sections3–7 with the exact actual surface norms, physical normal and full Hessian; use section8 only with uniform hypotheses explicitly supplied. No computation, external theorem service, verifier, model role, numerical search, or nonauthor report is needed or was used. Old RESULT, RESUME and CHECKSUMS are unchanged; this follow-up is recorded through separate addenda and a new checksum file.

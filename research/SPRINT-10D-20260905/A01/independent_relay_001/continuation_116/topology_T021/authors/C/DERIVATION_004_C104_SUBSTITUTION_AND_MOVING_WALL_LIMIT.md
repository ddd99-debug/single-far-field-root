# C116 author C — C104 substitution and the remaining moving-wall obstruction

AUTHOR_RESEARCH, not independently reviewed or submitted. This follows the root's targeted C104 discovery and preserves DERIVATION_001–003 unchanged. It does not re-register C104 radiation rigidity as new. The complete source read is `inputs/c107/corpus_text/80e2fef5e381da2dcf779d69a439a0db9c0715e1.txt`, with its companion statement `d194f26eef2c0c8ca96812ce057fb7f70edfda35.txt`.

## 1. Exact reused proposition and state boundary

The C104 author-C PROOF sections 2–4 establish the following conditional statement. Let A,B be actual smooth strictly nested axisymmetric materials with connected shell and connected complete exteriors. Let the COMPLETE axisymmetric Dirichlet eigenspace at normalized eigenvalue 1 have complex dimension two. Suppose the actual inner total field has complete zeros on both walls for g=t p+h, t>0, with h a smooth axisymmetric entire Herglotz wave and only its scattered remainder outgoing. Then:

* The only matched smooth axisymmetric Herglotz incidence is zero.
* Every matched incidence f=tau p+h_f with smooth Herglotz h_f equals (tau/t)g; tau may be complex for this mathematical diagnostic.

Its proof uses independence of Re U_g,Im U_g by transverse rays in actual A-fluid, the COMPLETE two-dimensional shell eigenspace, fluid unique continuation and the fact that an entire outgoing wave is zero. It does not require h=q0 alone. Consequently it applies unchanged to

    g=I=(1-t)q0+tp+c dot Q,

because all Q_j are finite regular waves with smooth Herglotz densities. Nonzero c does not invalidate that proof. This is the correct controlled-family substitution, not a new theorem.

Applicability remains state-specific. The supplied C104 author-C text states full rank two as a hypothesis and explicitly distinguishes the full three-dimensional dimension-eight seed. This role did not reproduce a spectral certificate, did not prove the original unchanged t_b lies in a newly shrunken spectral neighborhood, and does not apply rank two to an unspecified new state. The root's statement that a separate complete C104 spectral argument exists is recorded as navigation, not used to certify t_b. The conclusions below are conditional wherever actual rank two has been established.

## 2. Fixed-wall controlled tuple comparison: old rigidity with all terms

Suppose the SAME walls match I(t,u,chi,c) and I(t',u',chi',c') with t,t'>0. By the reused proposition,

    I(t',u',chi',c')=(t'/t)I(t,u,chi,c).             (R1)

For 0<t,t'<1, compare the independent entire regular degrees 0,3,1,2 after cancelling the equal plane terms. The degree-zero coefficient gives

    (1-t')e^(i chi')=(t'/t)(1-t)e^(i chi).

The positive real coefficients and unit phases imply t'=t and chi'=chi modulo 2pi. The nonzero degree-three template then gives u'=u. The unchanged nonzero degree-one and degree-two templates give c'=c. This retains both real controls and does not assume they are zero.

An interior t<1 state cannot match any t'=1 member, even with nonzero terminal controls: the terminal source lacks degree zero, whereas the right side of (R1) has its nonzero degree-zero coefficient. If both t=t'=1, equality is precisely equality of the complex coefficient vector e^(i chi)(u+iv)c. The genuine u/phase/rescaling redundancy of DERIVATION_001 therefore survives. At c=0 all lambda label the SAME source; uniqueness of the lambda tuple is not claimed there.

## 3. Actual differential with controls, before allowing wall cancellation

At an attained interior rank-two state, take real rates delta t,delta u,delta chi,delta c and differentiate the complete source. If its actual fixed-wall response M(delta I) is zero, subtract (delta t/t)I using the reused proposition. Comparing the m coefficient gives

    -delta t/t+i(1-t)delta chi=0.

Thus delta t=delta chi=0. The h coefficient gives (1-t)delta u=0, and the two r_j coefficients then give delta c=0. Every c-dependent term has been included before this cancellation. The full fixed-wall source response on the five real variables (t,u,chi,c1,c2) is injective for 0<t<1. This is a direct controlled version of C104 section 5, not a joint real shape inverse or a new physical obstruction.

At a HYPOTHETICAL actually attained original-p endpoint t=1,c=0 with rank two, finite real parameter rates give

    M(delta I)=-delta t M q0+sum delta c_j M Q_j.     (R2)

The direct u,chi terms vanish, but the full tangent equation remains

    L(H_A,H_B)-delta t M q0+Gamma delta c=0.          (R3)

The C104 smooth-Herglotz injection makes M q0, M Q1, M Q2 complex-linearly independent, because their incident templates have disjoint nonzero degrees {0,3}, {1}, {2}. Thus controls alone cannot cancel the endpoint time load on fixed walls. This is the actual source obstruction after ALL allowed finite controls, not a discarded-controls argument.

## 4. A necessary moving-wall cost and why it does not solve the task

Use the actual real Hilbert trace norm L2(partial B;C), with true area. At an endpoint satisfying the explicit preceding hypotheses, let V=span_R{M Q1,M Q2}, let P_V be its physical orthogonal projection, and put

    kappa_S=||(Id-P_V)M q0||>0.

The positivity follows from (R2), not from a numerical residual. It is a state-specific existence constant at a hypothetical endpoint, not an evaluated quantity at a constructed one. Let K_S be the actual finite norm bound for L from L2(partial A) plus L2(partial B) normal speeds to L2(partial B): multiplication by the smooth actual field normals and the separated complete outgoing transfer supply such a bound. Apply Id-P_V to (R3):

    ||H|| >= (kappa_S/K_S)|delta t|.                (R4)

This holds even when delta c is chosen freely to help. It includes both moving walls, their true normals and true surface measures. It requires finite differentiable endpoint rates and a complete rank-two endpoint; it does not apply to an assumed endpoint without those hypotheses. No uniform positive lower bound on kappa_S/K_S along a new family is known.

The attempted stronger conclusion fails here: a strictly positive necessary wall speed per unit t does NOT imply nonintegrable total cost, loss of separation or impossibility of continuation. A finite interval has finite length. Moreover (R4) is a lower bound; it gives no attainable real normal correction. The old complete shell equations force the entire spectral moment constraints on H, but these moment constraints do not solve the full radiative trace equation. C104 section 6 already identifies this exact failed inference and gives the genuine translation countertest to confusing nonzero source response with distance from the real shape range. It must not be repeated as a new D result.

## 5. Terminal degree with the actual lambda dependence

The rank-two fixed-wall proposition does NOT make the terminal selected c(lambda) constant, since its walls may vary. At c=0 the correct identity is L D_lambda Phi+Gamma D_lambda c=0. If D_lambda c is nonsingular, its two parameter directions give control-changing homogeneous augmented tangents, exactly as in DERIVATION_002; C104 does not exclude those coupled directions.

The lead's separate local-uniqueness hypothesis does yield an open terminal zero set, because one fixed geometry with c=0 solves the equation for every nearby lambda and uniqueness identifies it with a continuous selected branch. Connected-domain/boundary avoidance then conflicts with uniqueness at every zero. That is a conditional topological test only. Neither source rank nor C104 fixed-geometry uniqueness supplies uniqueness of the full moving-geometry augmented solve.

## Outcome and first open arrow

No physical estimate beyond the whole old sufficient state coverage follows from these comparisons. The degree-seven local physical test remains valid at its stated independent scope, but it and the controlled C104 substitution are preparation/diagnostics. They do not create a new state or close the terminal control map.

First open arrow: a source-specific estimate that actually resolves the full real moving-wall/control equation outside the whole old section coverage, with useful accumulated source, analytic and geometry budgets. The current role has neither established it nor refuted it.

Reproduction uses the exact source coefficients and the complete C104 radiation argument. No spectral replay, new search, verifier call, formalization or numerical model is used. All normalized calculations restore the fixed original k,d by x=Oy/k.

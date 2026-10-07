# 004. A full-tail constraint on geometry and the phase of its actual source

## Statement

Fix the original k>0, d in S2 and unit p=exp(ik d.x). Let D be any lawful nonempty bounded smooth one-sided material with connected own exterior G, and let U=p+s be its actual entire-wall Dirichlet field. Put q=partial_nu U, with nu directed from material into fluid. All handles and interior Dirichlet resonances are allowed; no pointwise lower bound on q is assumed.

Consider a differentiable lawful deformation at this actual D, with smooth REAL normal velocity h. Let dotq_perp denote the derivative of the actual normal under pure normal transport, and let K=P_D(hq) be the complete outgoing solution on G with boundary hq. Use K(r theta)=exp(ikr) f_K(theta)/(4pi r)+O(r^-2). Then the exact source-phase work identity is

    -Im integral_Gamma h conjugate(q) dotq_perp dS
       = k/(16pi^2) integral_S2 |f_K|^2 dtheta.        (004.1)

Its right side is strictly positive for every nonzero h. Hence there is no nonzero real wall velocity for which the actual normal keeps its local phase on the moving part of the whole wall:

    Im(conjugate(q)dotq_perp)=0 wherever h is nonzero
       implies h=0.                                (004.2)

This excludes a smooth normal-transport rule q_t(x_t)=a_t(x)q_0(x), with a_t REAL, a_0=1, for any nontrivial first wall motion, even when the real amplitude is arbitrary in space. It concerns actual source phase, not a real scalar multiplication of a compact difference field.

## Hypotheses needed for the derivative

This is a necessary condition for a genuine differentiable family of complete fixed-p forward solutions, with enough smoothness for the boundary traces and derivatives below. It does not assume the existence of an equality-preserving family or an inverse. At a fixed smooth body it also describes the usual forward shape derivative. It does not cover topology change through a singular limit or unproved endpoint convergence.

## Proof

M001 records the full source transport, including the moving double layer. In the present notation it is

    dotq_perp+kappa hq=-Lambda_D(hq),

where kappa=div_Gamma nu and Lambda_D is the COMPLETE outgoing exterior Dirichlet-to-Neumann map. For completeness its wall derivation is short: v=dot U=-K has trace -hq; differentiating the actual q gives dotq_perp=partial_nu v+h partial_nunu U. The full Dirichlet wall and Euclidean Helmholtz equation give partial_nunu U=-kappa q. The derivative of nu pairs with grad_Gamma U=0, so it supplies no omitted tangential term in normal gauge. This proves the displayed formula without a single-layer inverse.

Multiply by h conjugate(q), integrate, and take imaginary parts. Since h and kappa are real, the curvature term has zero imaginary part. Thus

    -Im integral h conjugate(q)dotq_perp
       =Im integral conjugate(hq)Lambda_D(hq).

Green's identity on the complete true exterior truncated by a sphere gives

    Im integral_Gamma conjugate(K)partial_nu K
       =Im integral_sphere conjugate(K)partial_r K
       =k/(16pi^2)||f_K||^2

in the limit. The inner boundary sign is -nu in the exterior divergence theorem. This proves (004.1), with ALL outgoing angular modes present.

For strictness, if h is nonzero it is nonzero on a nonempty open wall patch. Actual q is not identically zero on any such patch: otherwise the homogeneous zero extension through that patch and unique continuation would make the entire actual U vanish in connected G, contradicting its fixed unit incident plane. Thus hq is not identically zero. If f_K=0, all outgoing modes and then K throughout G vanish, contradicting its trace. No division by q, noncritical-normal hypothesis, simple spectrum or symmetry is used.

Under (004.2), the integrand of (004.1) vanishes everywhere; at q=0 the product is automatically zero. Its strictness yields h=0. This proves the complete author claim.

## Local phase and sign interpretation

On any open patch with q nonzero, write dot theta_perp=Im(dotq_perp/q). Then

    -integral_Gamma h |q|^2 dot theta_perp
       =k/(16pi^2)||f_K||^2.                        (004.3)

The quotient is only a local interpretation; (004.1) remains the globally defined equation at every normal zero. If h>=0 is nonzero, somewhere on its moving region the local source phase must decrease. This is an exact weighted sign, not a pointwise monotonicity assertion, uniform coercivity or inversion theorem.

## Tangential transport is essential

For a supplied material parametrization with velocity h nu+tau, the actual derivative is dotq_material=dotq_perp+tau.grad_Gamma q. The correct formula is therefore

    -Im integral h conjugate(q)(dotq_material-tau.grad_Gamma q)
       =k/(16pi^2)||f_K||^2.                        (004.4)

Deleting tau would make the claim false; exact translations supply a physical countertest in 005. Tangential relabeling does not create a new physical shape degree of freedom. This normal-gauge condition must not be restated as a claim about arbitrary transported phases.

## Application to phase/amplitude correction in J031

For EACH material of a lawful pair, a proposed real wall motion and accompanying source correction must satisfy (004.1) with its OWN actual q and full exterior operator. Reassigning arbitrary complex loads or adding an interior resonance kernel does not satisfy this relation or the internal-p identities. The source normal's amplitude alone cannot be tuned along a nonzero normal motion while its local phase is held fixed on that moving region.

This is a needed constraint on a plausible phase/amplitude construction, not a counterexample to A001: A001 has not supplied a correction rule with these properties. Genuine phase changes remain available, and equality of phase periods is far weaker than phase preservation. In a matched pair with matched first exterior variations the right sides agree, so this identity does not by itself conflict with the full J031 system.

## Scope, dependencies and first open arrow

Correctness: complete direct author derivation under its differentiable-family hypotheses; no independent acceptance. Method: standard source derivative plus outgoing positive flux. Targeted novelty: no world/corpus-firstness claim; exact closest read comparisons are recorded separately. Actual physical state/range: none. Terminal CB/SC contribution: excludes this specific phase-frozen normal-source transport rule, not general construction or uniqueness.

The first unpaid arrow is a genuinely phase-changing, complete source/geometry correction whose two actual internal-p conditions and complete exterior Cauchy data close off the diagonal. Positive work alone gives neither its existence nor its impossibility.

Reproduction requires only the source derivative, Green flux sign, all-mode radiation limit and open-patch non-silence proved above. No numerical computation, external proof service, formalization or hidden hypothesis is used.

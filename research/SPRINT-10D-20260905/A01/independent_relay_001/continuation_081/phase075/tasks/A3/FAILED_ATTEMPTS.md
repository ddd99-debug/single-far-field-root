# Complete failed implications and repairs

## Attempt 1: feed the differentiated boundary condition directly into the old H1 trace estimate

At the actual current wall, write e=U-V and z=w-W. For normal velocity h, z|Gamma=-[W+h partial_nu V]-h partial_nu e. The inherited signed-layer far-field estimate bounds z^infinity by an H1 norm of this trace. Differentiating h partial_nu e tangentially introduces grad_Gamma partial_nu e. The inherited wall data certify V and grad_Gamma V only; the outgoing Rellich bound certifies partial_nu e in L2 only. Thus that route has a missing derivative, not a numerical rounding issue.

The attempted unsupported line would be a uniform bound of ||grad_Gamma partial_nu e||_2 by ||g||_H1 alone. Even the auxiliary radius6 sphere rejects that line: for L2-normalized degree-n spherical harmonic Y_n, take g_n=Y_n/n and its exact outgoing solution h_n(r)Y_n/[n h_n(6)]. Its H1 boundary norm stays bounded, whereas the tangential derivative of its normal trace grows linearly in n, because h_n'(6)/h_n(6)=-(n+1)/6+O(1/n). This follows from the full large-degree outgoing formula in the carrying AppendixF. This is an auxiliary test of an estimate, not a physical counterpair or a replacement of beta2.

Repair: prove the reciprocal L2 boundary-to-far-field map, Lemma1(3), and apply it directly to the undifferentiated source residual. The actual current radial error then uses only b,bmu, plus the necessary tangential contribution in partial_r e. It is fully evaluated in CURRENT_GEOMETRY_FEEDBACK.json, including the actual translation candidate, so this repaired implication is no longer open.

## Attempt 2: use old sphere radial velocities at the current endpoint

For a translation sigma e3, the sphere expression is eta=sigma mu. At the actual current beta2 radial wall, implicit differentiation gives eta=sigma[mu-(1-mu^2)r'/r]. The exact-fraction test gives inward eta at the equator equal to approximately-.03547816904 and-.04331263519 on the plus and minus walls; both are nonzero. Therefore the sphere expression is not the current direction. At trial-field level its omission also loses the -(1-mu^2)g_mu/r term in the complete source residual. Formula(12) in PROOF.md preserves it. The old sphere derivative is not used in any new norm or derivative certificate.

## Attempt 3: continue the successful inward translation to a zero inside protected F

The complete actual response covariance, full-angle integrals, whole-wall errors and nonlinear remainder were computed. The step tau=1/40 is legal and contracts. The outward step of the same size increases the actual norm above15.2226, confirming that sign matters. At tau=1/20 the actual norm is still near15.052 and the two protected balls touch their own walls exactly; beyond that point their axial endpoints lie outside their own solids. Hence this same protected straight direction is exhausted before equality.

The first executed uniform residual bound used full weighted far-field norms and gave>13.8; it was valid but weaker than the current argument. Its exact result and actual raw logs remain preserved. The repair computed the actual J''(0) enclosure and a complete J''' bound. It proves J'(t)>39.35 for every |t|<=1/20, strengthening the entire protected inward-path lower bound to>15.05. No conclusion is inferred for continued translations after leaving F, different controls, arbitrary topology, or the original whole class.

## Source and computation failures

No executable failed or package was installed. Initial terminal reads of large prior proof material were truncated; the carrying analytic Sections1-7, complete AppendicesF0/F, exact current data and the complete consumed programs were subsequently read separately. No unobserved part of a truncated output is represented as reviewed. Newly strengthened calculations were executed after each mathematical change, preserving their raw outputs; the unchanged old certificates and solver were not rerun.

The first remaining construction implication is sufficient accumulated complete-response decrease to zero with a distinct admissible endpoint. The finished local mechanism and this fully tested direction do not prove it.

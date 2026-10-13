# Concrete correction in the separate source test

Checker sub42, 2026-10-13. Advice, not fact submission.

In the preserved SOURCE_CURRENT_TEST.md (SHA256
42929f8503fe6fd8da4df83444aed50e38150bd4364f3313c4453da5ebeea37a),
Fgap is defined as k/(16pi^2) times the sphere integral of
[1-(d dot omega)^2]|F|^2, while (S1) asserts the whole-wall current
is -k Fgap. The coefficient is inconsistent with its cited accepted fact.

Accepted edce6d1507222d53 statement part 3 and full carrying proof (5.5),
read directly in the actual fact graph, give

 Fwd-E_D/k = gamma*k*integral [1-(d dot omega)^2]|F|^2
          = -(1/k) integral_Gamma delta j_d,
 gamma=k/(16pi^2).

Therefore, if (S1) and (S5) are kept as printed, replace the definition by

 Fgap=k^2/(16pi^2) integral [1-(d dot omega)^2]|F|^2 > 0.

Alternatively keep the existing Fgap definition and replace -k Fgap by
-k^2 Fgap in (S1), (S5), and their textual uses. This matters for arbitrary
fixed k>0; it is hidden at k=1. The strict negative sign, the limit of the
remaining-wall integral, and the conclusion that this test produces no
contradiction are unchanged. The main two-term-period proof does not use
this source normalization.

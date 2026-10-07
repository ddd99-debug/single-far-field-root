# B001 — actual-source phase constraint and its exact scope

Status: author derivation; no independent review or service submission. RH_MODE=RETHLAS_ONLY; history visibility=the prescribed T031 packet, baseline, shared object, and own work. Requested gpt-6-astra/max, fork_context=false; actual backend UNKNOWN. No descendants.

## Joint object and hypotheses

Use exactly J031: lawful smooth bounded materials with each material, entire boundary, and own exterior connected; fixed k>0, d in S2, p=exp(ik d.x) of coefficient one; H_j=S_j q_j=p throughout its entire mathematical material, and H_1=H_2 on the entire exterior of an enclosing sphere. The layer convention is (Delta+k^2)Phi=-delta. The complete internal identity and normal jump identify U_j=p-H_j in its true exterior and q_j=partial_nu U_j. No first-kind inverse or resonance removal is used.

## Statement

For each j, every nonempty relatively open wall patch P and every constant phase theta, Im(exp(-i theta) q_j) cannot vanish identically on P. Equivalently, the actual density cannot take its values in a fixed real line in C on any open wall patch.

## Proof

Put w=Im(exp(-i theta)U_j) on its own connected exterior. This is a real Helmholtz solution with zero Dirichlet trace. The proposed phase restriction gives zero normal trace on P. Its mathematical zero extension across a smaller wall patch has zero distributional Helmholtz source because both Cauchy traces vanish. Elliptic regularity and interior unique continuation give w=0 near the patch, then throughout the connected own exterior. But U_j=p+O(|x|^-1) at infinity. Along x=t d choose t tending to positive infinity with kt-theta=pi/2 modulo 2pi. Then w=1+O(t^-1), a contradiction.

This argument uses connectedness of the OWN EXTERIOR. It does not use connectedness of the entire boundary and must not be advertised as a new whole-CB mechanism based on that condition. The result also applies to one obstacle, so equality between the two full exterior fields has not yet supplied a new obstruction.

## First attempted implication

Test whether two simultaneous zero sheets force the forbidden constant phase on a wall patch. They do not do so at the local Helmholtz level: B002 supplies an exact local test. A local example is not a lawful original-plane obstacle counterpair. The remaining required step is a genuinely global implication from BOTH entire internal-p identities plus complete exterior equality to an incompatible actual-source relation.

## Dependencies and reproducibility

Only the explicit layer/jump closure from the current task, local elliptic regularity, and real Helmholtz unique continuation are used. For unique continuation, the harmonic lift exp(kt)w is harmonic in one additional variable, hence analytic. The zero-extension calculation can be checked against test functions by integration by parts. The infinity contradiction is the displayed sequence. No C033/C084/C088/C097 theorem or old verdict is used as a premise.

## Limits

No pointwise nonzero normal, fixed lower bound, controlled state, new geometric range, CB uniqueness, or exact pair follows. This is an initial source-specific screen, not the stage output.

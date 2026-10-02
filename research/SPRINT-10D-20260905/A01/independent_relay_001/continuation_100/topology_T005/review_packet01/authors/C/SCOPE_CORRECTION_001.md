# Preserved exploratory-filter refinement

LEAD_CHECKPOINT_001 and append-only memory first used the heat multiplier `exp(-tau*l(l+1))`. That path is a valid entire spatial Helmholtz input for tau>=0, with all one-sided parameter derivatives bounded at tau=0 in every X_L. It is not asserted to have a two-sided analytic parameter extension there: for negative tau, its quadratic exponential growth defeats the factorial radial coefficient decay. No geometric or acceptance claim relied on such an extension.

The final complete alternative in INCOMING_AND_ALTERNATIVE.md instead uses the Poisson angular multiplier `exp(-tau*l)`. This retains every angular order, the same endpoints and initial derivative, and is entire in tau as an X_L-valued field. The original heat-filter draft and memory record remain unchanged. This is a regularity refinement, not evidence of a solved return.

# Author correction and current self-check

This supersedes SELF_CHECK_001's no-gap statement for the global-support claim. It is not an independent review.

The author found a missing hypothesis in the first global combination: a sequence of mixed arrivals may approach a corner with a shrinking true-fluid collar. The old negative-orientation result is for actual good corner arrivals. Therefore the A001 support restriction to the finite Ecrit set was not justified. A001 global sections 6-7 and the height conclusion are withdrawn as unestablished, with the exact failed line preserved. No actual source counterexample has been constructed.

The new A002 correction was read completely from disk. The following signs and limits were checked explicitly:

- With material normal nu=-i tau and conjugate normal bar nu=i bar tau, the second signed-distance derivatives of the H-zero graph are a_s=Im lambda_H and a_r=-Re lambda_H.
- Nonreal lambda_H gives a uniformly invertible real map (s,r)->(r,a_n), hence a connected positive quadrant leading to a common ambient-fluid compact. Negative real lambda_H gives the old compatible epigraph and common strip.
- Positive real lambda_H gives opposite inequalities 0<r<h_n(s), where the width can be of order 1/|n|. This case is retained, not excluded by genericity.
- The coefficient v1=-2i u0/H_w uses the full original reference. Its width contribution is Re(v1 overline(bar nu))/lambda_H; no source sign is assigned to it.
- For each FIXED derivative order, source derivatives are bounded to the wall, so epsilon times those derivatives vanishes. Limiting graph jets identify the analytic H# trace on the analytic H-zero graph. This does not assert a uniform analytic radius for the smooth source or a moving-history jet closure.
- The local factor H#=h_ent H gives v0-h_ent u0=0 on the actual sequence and V#-(H#_w/H_w)V=0 at its limit. No division by an actual zero value of H is made in this argument.
- Weak weighted support now includes the constrained corner set as well as infinity. That corner set is not assumed finite. Global weighted moments cannot be restricted to a Delta!=0 submeasure without an additional argument.

The original-disk lower comparison and the physical two-wall Gram/Green calculation remain as written in their A001 bodies. Their proofs do not depend on the withdrawn global-support assertion.

No further gap was identified in these stated conditional results during this author check. All new results remain AUTHOR_DERIVATION; no independent audit, full M proof, whole-target verifier, or formalization has occurred. The current mathematical entry is RESULT_002.md and STATE_DELTA_002.json.

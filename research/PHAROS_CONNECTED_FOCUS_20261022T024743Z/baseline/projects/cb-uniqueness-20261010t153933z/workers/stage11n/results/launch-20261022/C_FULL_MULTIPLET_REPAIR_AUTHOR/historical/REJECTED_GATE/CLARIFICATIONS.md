# Submission clarifications and source binding

This packet submits the whole fixed-finite-l actual-source theorem. The original
n29 packet and its n27 carrying appendices are preserved byte for byte under
original_n29/ and sources/. They are supplied proof, not accepted predecessors.
The independent whole review is advice only. No historical verdict or author
finding is used as an accepted premise.

The following conventions govern the assembled statement and proof, including
the unchanged historical appendix text.

1. In N27_P equation (10A.8), the blow-up is of the dimensionless function
   u_j(z)=w_j^phys(z/k), defined at the start of §10A. Thus its left side is
   h^(-1)u_j(z_inner+a_p z); equivalently, in physical coordinates it is
   h^(-1)w_j^phys(x_inner+(a_p/k)z). The slope is q/k and physical surface
   measure supplies k^(-2). No power of k is changed.
2. In N27_P after (10A.12), “all six columns” means all THREE lift columns
   at all SIX ports. In the n29 construction there are n=2l+1 lift columns
   and n ports; n27's six-dimensional B parameter space is also distinct
   from its three lift columns.
3. The normalized aperture measures converge weakly to their stated finite
   sum of Dirac masses. Their total variations have a SEPARATE uniform bound.
   The error modulus tending to zero controls mass errors and complete output
   errors. It does not bound total-variation distance to the Dirac limit.
   In particular, ||output error|| <= K*(mass error)
   + O(h/k)*K'*(uniform total-variation bound), as in main P §7.
4. Every physical forcing density is the full pullback:
   rho_j(x)=phi_j(T_f^(-1)x)/J_f(T_f^(-1)x)
           =(phi_j/J_f) composed with T_f^(-1)(x).
   The same convention applies to T_B in the n27 appendix.
5. The final conditional equal-FF4 implication requires an ACTUAL positive-h
   geometry and its ACTUAL coefficient-one total field U_(h,e) to vanish on
   the ENTIRE boundary Sigma of a complete legal enclosing obstacle, with
   positive separation. A model root Tr_Sigma(V_e+Hc)=0 plus convergence
   alone is insufficient. With that actual zero trace, exterior uniqueness
   identifies the actual field outside Sigma with the enclosing obstacle's
   field, giving exact full complex FF4 equality under the same p. This is
   a conditional consumer only; existence of such a wall is not asserted.

The four notation clarifications and the final consumer condition do not
change the fixed-finite-l source theorem. The new main S expands definitions;
the new main proof directly clarifies its Jacobian, measure, and consumer
wording. The verbatim n27 appendices retain their original historical status
lines; those describe their creation, not the status of this new submission.
Their internal S.md/P.md references are to the paired N27_S/N27_P blocks.
The main proof's section numbers refer to the new n29 main-proof block.

No joint l/h bound, arbitrary analytic width, arbitrary real phase inverse,
infinite-port body, n30 certification, original counterexample, or general
uniqueness conclusion is submitted.


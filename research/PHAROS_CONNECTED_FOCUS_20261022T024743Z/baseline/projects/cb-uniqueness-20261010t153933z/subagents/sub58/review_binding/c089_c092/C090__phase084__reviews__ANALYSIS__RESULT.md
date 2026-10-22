# C090 final independent nonauthor analysis review

Terminal verdict: CHECKPOINT.
Review completion: complete for the exact final REQ1 bytes below.
Mathematical review conclusion: the complete proof supports the exact scoped forward-response statement; no critical error or proof gap found.
This is not a verify_proof_service verdict. The original inverse problem remains UNRESOLVED.

## Role, evidence and exact binding

RH_MODE=RETHLAS_ONLY; visibility HISTORY_AWARE_WITH_FROZEN_DEPENDENCIES.
Requested model gpt-6-astra/ultra; effective backend UNKNOWN.
The reviewer independently read the entire final combined statement and proof, reconstructed the whole analytical chain, inspected the complete V1-to-REQ1 delta, and then checked the exact final symbol correction against the preserved preceding bytes. Neither another reviewer conclusion nor an author verdict was used as a proof premise.

Actual independently computed final SHA256 values:

| File | Bytes | SHA256 |
|---|---:|---|
| SUBMITTED_STATEMENT_REQ1.md | 3015 | 61e903e4884af125597a85ac680e3df560e716b2a5f7891143625d236032447b |
| SUBMITTED_PROOF_REQ1.md | 27317 | 558c36a711140730d7dfc07f5ffd36b13c487f0497ab969e9abcd9727418d4db |
| req1.json | 30611 | fa23d4c8391c5f0e27354c393d9ca242912d43adb08f7d577ed7735bba889924 |
| INPUT_BINDING_REQ1.json | 733 | 3d253e37ad3a176d79e496d214334e62e8a3178c59dd87bf086cc0fc1fbce54d |

The request's complete statement and proof strings agree with the corresponding files after newline normalization. FINAL_REBOUND_BINDING.json preserves these actual checks. FINAL_SYMBOL_DELTA.diff proves the last change is only the unambiguous Weingarten expression (D_Γν)τ in place of the colliding Wτ. The final proof also fixes the earlier physical/coercive-form notation and explicitly preserves Hausdorff distinctness.

## Exact supported theorem

For each fixed admissible nonempty smooth one-sided obstacle and original fixed k,d, with the coefficient-one incident plane, a sufficiently small finite C^{6,1/2} normal-graph neighborhood has uniform complete physical outgoing bounds. For all real smooth base graphs in that neighborhood and every real smooth direction, the actual chart Hessian is bounded in full angular L2 by a uniform constant times the fixed-wall H1/2 norm squared. The constant may depend on the fixed obstacle, k and geometric construction; it is independent of the direction's oscillation frequency and higher smooth norms. Every actual smooth segment inside the neighborhood has the stated integrated quadratic remainder. Subtracting two own-exterior instances yields the stated two-sided forward estimate.

The H1/2 extension is a response-form extension only. No rough physical obstacle class, uniform bound across arbitrary geometries, small numerical Taylor constant, actual residual-direction solution, controlled iteration or original terminal theorem is established.

## Complete proof reconstruction

The final proof's complete core chain was rechecked, not accepted merely from its V1 status:

1. The compactly supported extension is linear in the graph and small in C1, giving a global ambient diffeomorphism. It preserves full exterior connectedness and component topology. Fixed chart curvature bounds together with nonlocal sheet separation supply positive uniform reach. The H1/2 pullback keeps both distance distortion and surface Jacobians; uniformly bounded collar lifts follow from the displayed Fourier construction.
2. All spherical outgoing modes are retained. The Hankel Wronskian and high-mode expansion give a bounded exact outgoing DtN with compact difference from the Laplace reference. Coercivity of the reference form, compact perturbation and complete outgoing uniqueness yield the physical fixed inverse. The original plane forcing is present and remains fixed at the outer sphere.
3. The explicit L-infinity coefficient perturbation bounds the V-to-V* physical operator difference. The stated Neumann-series radius gives a common inverse bound on the finite regularity ball. Lift subtraction and the signed fluid-domain Green identity give the actual complete DtN estimate H1/2 to H-1/2.
4. The finite-order collar argument uses W^{3,infinity} coefficients, not hidden uniform C-infinity bounds. Its H4 conclusion supplies physical q and reciprocal kernel C1 bounds, uniformly over all graph basepoints and observation directions.
5. The full Green formula and the outgoing-outgoing bilinear identity give the exact reciprocal kernel with the specified far-field normalization and no missing conjugation. These auxiliary testing fields are not additional measured incidences.
6. The actual affine original-graph motion has tangential and normal components. Twice differentiating the zero wall trace, with zero material acceleration, gives the displayed full Hessian boundary trace. The two tangential-q derivative terms cancel explicitly. The second fundamental form and speed transport terms remain.
7. Pairing with the actual kernel before integration by parts converts the h grad h term into an L2-squared term on each closed component. The fixed-wall version retains Jsurf inside the divergence. Uniform C1 multiplication on H1/2 and actual DtN duality bound the remaining term. No frequency or higher directional derivative enters the constant.
8. Actual finite smooth parameter differentiability justifies Banach-valued Taylor integration along every allowed segment. The two-sided corollary retains each own normal trace/exterior and all original-chart a factors. Hausdorff distinctness uses the correct metric, and no cross-domain continuation or nesting is assumed.

REVIEW_V1.md records the longer reconstruction of this core chain. That record is supplemented, rather than substituted for the full final reading, by the new checks below.

## Independently checked additions in final REQ1

### Weighted conormal continuity

The fixed-trace solution W_g=Lb-a_g^{-1}a_g(Lb,.) is correct. The form and inverse differences give its H1/2-to-H1 Lipschitz dependence under C1 graph changes. The weighted weak conormal C_g=-a_g(W_g b,Lψ) is lift-independent because the difference is in the zero-inner-trace space and W_g is the outgoing homogeneous solution. For smooth data, C_g=Jsurf P_g Λ_g P_g^{-1}; this is the correct density convention. Removing Jsurf costs a C1 multiplier, hence the stated C2 graph continuity of the unweighted pulled operator. Its H-1/2 multiplier action follows by duality from the H1/2 estimate.

### Detailed H4 bootstrap and trace continuity

After one tangential derivative, div((∂A)∇z) is L2 using A in W2,infinity and z in H2. Applying the local H2 estimate controls every third derivative with a tangential index; the differentiated normal-solving equation supplies the pure normal derivative. After two tangential derivatives, the analogous source requires A through order three and the already controlled H3 derivatives, yielding all fourth derivatives with at least two tangential indices. One tangent/one normal differentiation of the normal-solving equation supplies the exactly-one-tangent case; two normal differentiations supply the remaining pure-normal case. Thus the derivative count closes with finite coefficient bounds.

For a difference of two pulled total fields, the source div((A_g-A_f)∇Z_f)+k²(J_g-J_f)Z_f has H2 norm bounded by the C4 graph difference times a uniform collar H4 bound. The earlier H1 inverse difference supplies the low-order term. Consequently the stated C4-to-C1 continuity of physical normal traces and reciprocal kernels is justified. The fixed smooth incident forcing also justifies each specified finite angular derivative bound, with constants allowed to depend on derivative order.

### Spectral interpolation

For μ=1+λ, the displayed quadratic K-functional is correct. Its exponent-1/2 integral is
int_0^infinity μ/(1+t²μ) dt = (pi/2) sqrt(μ).
Uniform endpoint L2 and H1 pullback bounds therefore yield the claimed spectral H1/2 equivalence. No unstated spectral continuity theorem is needed.

### Material derivatives and hostile physical checks

The material identities νdot=-gradΓw+(DΓν)τ, wdot=A·ν-τ·gradΓw+II(τ,τ), and Jdot/J=Hw+divΓτ follow by differentiating tangent orthogonality, velocity and area. The qdot formula follows from differentiating the physical gradient and uses νdot·(qν)=0. Together they reproduce the full second trace, including the nonaffine acceleration term.

For actual translations the phase factor exp(ikt c·d) restores exactly the original coefficient-one incident field, and the far field acquires exp(ikt c·(d-θ)). Normal differentiation gives the displayed Λ(vq) identity and hence the exact translated second far-field derivative. The corrected (D_Γν)τ notation is mathematically consistent.

A genuine tangential reparametrization has A·ν=-II(τ,τ), cancelling the second-trace curvature term; its straight tangent map has zero acceleration and a genuine second-order normal displacement. The sphere normal check has H=2/r with the correct sign.

The periodic density example evaluates exactly to -2pi: cos(t)(1+cos(t))² integrates to 2pi. It correctly detects omission of the Jacobian derivative, while explicitly remaining an auxiliary chart test.

The q-zero, multiple-component and high-frequency qualifications are accurate. In particular the nonlocal DtN contribution need not vanish at a q zero, and order-n Hessian growth is consistent with an H1/2 norm squared of order n.

## Source, novelty and audit boundaries

All theorem-bearing mechanisms are reproduced in the candidate. The final contextual references are not used as unverified finite-regularity or critical-norm black boxes. I did not independently certify the author's entire source-read history or infer priority from the bibliographic section. My own actual native search and reads are recorded in the earlier review files and memory. Historical numerical A–E certificates were not replayed; the current analytical theorem has no new numerical scattering premise.

No mathematical repair was supplied by this reviewer. Requested changes were notation and scope wording, and the final exact bytes implement them. The independent PHYSICS reviewer identified the last W collision; the mathematical identity was then checked directly here.

## First open arrow and final disposition

No unsupported implication was found within the exact scoped theorem after the final corrections. The first original open arrow is actual residual-direction reachability by real physical smooth controls with sufficient cost and persistent high-regularity safety. The theorem does not prove that arrow, so the original uniqueness/exact-counterpair problem remains unresolved.

This lane is complete. No service return, formal proof or root adjudication is asserted. No further research expansion is recommended from this review alone.

## Reproducibility and operational notes

Run check_final_binding_v2.py with the existing installed Python and -X utf8. The original check_final_binding.py is preserved: it failed because the reviewer typed DΓ rather than the actual D_Γ in the exact replacement literal. A subsequent default-stdout run passed every binding assertion and wrote the evidence files but failed printing Unicode under gbk; rerunning the identical script with -X utf8 exited zero. Both limitations are recorded separately and are not mathematical findings. No runtime replacement, package installation or outside-workspace source inspection occurred.


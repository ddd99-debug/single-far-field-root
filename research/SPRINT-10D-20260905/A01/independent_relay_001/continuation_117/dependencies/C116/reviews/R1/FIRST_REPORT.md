# R1 independent first report — C116 / c018_topology/T021

Terminal verdict: `CHECKPOINT`.

This is a completed bounded NONAUTHOR findings review, not a new carrying theorem or original-target acceptance. Requested model/effort: `gpt-6-astra` / `ultra`; actual backend: `UNKNOWN`. No descendants; no fork. RH_MODE: `AUDIT_RH`, restricted to the local review authorized in this dispatch. Same lead reference: `01a0fb2c-a632-7ac3-bb69-45d6ec7d9611`.

## Finding and first unsupported implication

**B003's launch contradiction is supported in the inherited real analytic response class, relative to the explicitly reused old finite-certificate premises.** I reconstructed the physical projected inverse and its uniqueness, rather than assuming uniqueness of an arbitrarily selected nonlinear section. At the specified actual positive root, the prescribed rates require a nonzero control derivative although the prescribed damping gives zero. The strict bound `>355/72` follows on C111's parameter-cylinder interpretation of its disjoint radius-`2r` neighborhoods, as detailed below. No radius or time has been retuned in this review.

There is a separate, non-carrying overstatement in **B003.md line 114**, in the sentence: “Extending u past that limit requires new inverse constants and common complex-parameter domains”. Crossing `u=9/100` establishes exit from the stipulated compact real cylinder, but does not by itself establish exit from the **whole** old analytic domain: C105 III.1 and III.7 expressly construct a fixed complex neighborhood of `[.08,.09]`. Its real slice contains a neighborhood beyond the endpoint. The narrow justified substitute is: the source path exits the stipulated cylinder at the displayed time; use past that point must be checked against the actual old domain and constants, and use outside that whole domain needs new estimates. This qualification does not change the launch contradiction, nor the formal wrong-source endpoint. I have not edited B003 or supplied a new continuation theorem.

No unsupported implication was found in the core launch argument under the old premises and the precise class below. If “disjoint Euclidean balls” were instead meant only as disjoint balls about arbitrary nonadjacent lifts in the universal cover, line 62's deduction of `r<1` would require an additional radius convention. The valid unconditional algebraic estimate is then `50/9-5r/8`, not automatically the numerical strict bound. The old statement's objects are points of `I x S1`, so disjoint neighborhoods of those actual parameter points is the natural reading used here; separation of artificial cover copies is not evidence.

Exactly one first open arrow toward the original target remains: a source-specific complete real nonlinear continuation estimate outside the whole old sufficient domain, with the actual geometry, source, analytic-width, flux and exterior bounds. Its absence is missing evidence, not an impossibility result.

## 1. Physical class and the complete inverse

All calculations start uncentered, at normalized `k=1`, with the fixed plane `p(y)=exp(i y3)`. Restoring `x=Oy/k`, `Oe3=d_original`, rescales lengths and speeds by `1/k`; it does not choose a different incident plane. The source is

`I=epsilon exp(i chi)(m+zeta h)+t p+exp(i chi)zeta sum c_j r_j`,

where `epsilon=1-t`, `zeta=u+i/10`, and all `t,u,chi,c_j` are real. The two `r_j` are the old degree-one/two regular templates, not freely chosen loads. In particular `Q_j=exp(i chi)zeta r_j`, with no `epsilon` on the controls. Both whole walls are retained. `A` is strictly inside `B`, and every evaluation on `B` is in `A`'s actual fluid.

Put `U=I+P_A[-I|A]`, `E=Tr_B P_A`, and `M f=f|B-E(f|A)`. Only `U-I` is outgoing. With material-outward normals, the Eulerian differentiated field for total incident variation `f` is

`W=f+P_A[-f|A-(partial_nuA U)H_A]`.

At a full zero the outer differentiated equation is `M f-E((partial_nuA U)H_A)+(partial_nuB U)H_B=0`. This fixes the minus inner / plus outer signs by differentiation of the actual inner zero. The full inhomogeneous outer sphere condition is `(partial_r-Lambda_out)W=(partial_r-Lambda_out)f`; all DtN degrees remain. There is no evaluation of a field in an opponent's solid.

Here is my reconstruction of the actual real solve. Phase-normalize `a=exp(-i chi)partial_nuA U`, `b=exp(-i chi)partial_nuB U`, and set

`R F=Re F-(u/v)Im F`, `S F=Im F/v`, `b_R=R b`, `b_I=S b`,

`J F=S F-(b_I/b_R)R F`, `c0=v alpha/gamma`,

`A_S h=c0 J E(a h)`, `e_S(f)=c0 J M(exp(-i chi)f)`.

These are real-linear operations. Complex source scalars must be applied before them. The chart requires the old bounded reciprocal of `b_R` on the full complex ellipse, not just nonvanishing of `b` on the real wall. It never divides by an individual possibly vanishing complex normal.

The inner real domain, in the unnormalized Legendre convention, has norm squared

`sum exp(2 sigma n)(n+1)^(-1/2)|h_n|^2`, `sigma=H-log(1/Q)>sigma_min>0`.

The outer width is `H`. Normalize every high physical row `n+3` by `D_n(Q,u)=(Q/qbar)^(n+1)D_n(u)` and retain low rows 1 and 2. C095's full shifted inverse is obtained from the head preconditioner **including head-to-tail columns**, the all-degree radial tail bound, and a two-sided Neumann argument. Its Hilbert completion uses a late weighted tail contraction with the bounded solution's finite head fixed; it does not infer an ell2 inverse from an ell-infinity inverse. C105 III.1–4 then perturbs the whole normalized operator, including both incoming/reflected and outgoing slots of the same real geometry. Its `Q^-N` multiplier transport, actual control-column remainders, actual normals, and both low rows give U11. The two slots are a complexification device, not independent physical fields or controls. The corrected conormal signatures are only `A_H^(r+1/4) -> A_H^(r-3/4)` for `r=0,4`, with the full differentiated input.

Writing `H_S=N_Q P_ge3 A_S`, define

`h(f)=H_S^-1 N_Q P_ge3 e_S(f)`,

`C_S(f)=(A_S h(f)-e_S(f))_(1,2)`,

`K_Q=[C_S(Q_1),C_S(Q_2)]`, `Pi_S=K_Q^-1 C_S`.

At the seed `K_Q=-Id`; the old full perturbation keeps it invertible. Away from the seed neither the high response of `Q_j` nor its two low rows are frozen. For the explicit source rate `f0`, the exact solution is

`c_dot=-Pi_S(f0)`,

`H_A=h(f0)-sum Pi_S(f0)_j h(Q_j)`,

`H_B=-R[M(exp(-i chi)(f0+sum c_dot_j Q_j))-E(a H_A)]/b_R`.

Equivalently, the low Schur block includes `B_L-L H_S^-1 B_H`. The entire infinite high-to-low return is essential.

The constant is also present. Decompose the actual shell field as `exp(-i chi)U=U_R+zeta U_I`. Green's identities with the two real zero-wall fields give

`integral_B b_R e_S(f)dS=integral_B b_R A_S h dS=0`.

For the source response the inner trace vanishes. For the propagated inner normal load, the inner antisymmetric pairing is `(a_R a_I-a_I a_R)h=0`. Thus a high-solved residual `C0+C1 P1+C2 P2` has

`C0=-omega1 C1-omega2 C2`, `omega_j=integral_B b_R Pj dS/integral_B b_R dS`.

The denominator has the old nonzero flux margin. With outer real recovery, the whole physical residual is `-exp(i chi)zeta/c0 sum Cj(Pj-omega_j)`. Solving both low rows therefore kills the **actual weighted** constant. No constant row was silently removed, and this argument is for genuine physical source variations, not arbitrary complex traces.

This also proves the uniqueness needed by B003. Subtract the derivative of the actual C105 section from any other full-zero tangent at the same state and with the same `t_dot,lambda_dot`. The homogeneous augmented projected isomorphism gives `Delta H_A=0` and `Delta c_dot=0`; the nonzero `b_R` recovers `Delta H_B=0`. Thus the control derivative is the section derivative. No global nonlinear solution-set uniqueness is asserted.

This applies to C1 paths whose normal derivatives lie in a common admissible positive-width old space. The selected section has that property by C105's common external parameter domain and fixed smaller widths. It is not a theorem for arbitrary smooth or singular-launch paths. At the axisymmetric anchor, axial averaging commutes with the actual forward solve and normal multiplication. The stated nonaxisymmetric extension is therefore valid **only when the averaged tangent belongs to this same old analytic domain**; it does not presume a nonaxisymmetric inverse.

## 2. Gauge, means, center and correction notes

In the real-symmetric meridian chart, the exact factors are `partial_log(r)X_r=r sqrt(J_r)nu_r` and `dS_r=r^2 M_r sqrt(J_r)dOmega`. Put `g_A=H_A/(Q sqrt(J_Q))`, `g_B=H_B/sqrt(J_1)` and use their real even Fourier coefficients `A_n,B_n`. The reconstruction is

`Q_dot=Q(A0-B0)`, `f0=B0`,

`f_n=2(B_n-Q^n A_n)/(1-Q^(2n))`,

`f_-n=2(Q^n A_n-Q^(2n)B_n)/(1-Q^(2n))`, `Xi=w Phi' sum f_n w^n`.

Both means are retained. Their difference sets the modulus; neither is a control source. Real symmetry fixes the tangential angular gauge. The old reconstruction pays the positive-width loss `C delta^-15`; it is not a license to reset widths along a new path.

For the uncentered true inner barycenter `z`, `z_dot=Vol(A)^-1 integral_(partial A)(y3-z)H_A dS`. Translate **both** walls by `-z e3` and the whole source/field by `exp(-iz)F(x+z e3)`. At a centered wall the functional is instead `ell(H_A)=Vol(A)^-1 integral x3 H_A dS`; `ell(e3.nu_A)=1`. Subtract the recovered `z_dot e3.nu_i` from both speeds and add the source rate `z_dot(partial3-i)I_z` once. The identity `L(tau_A,tau_B)=M((partial3-i)I_z)` verifies the sign. The plane is invariant; both controls translate too. The equal translation changes both Laurent means equally and leaves `Q_dot` unchanged. This center is not another available control.

I read A002 together with its exact correction note 2: the Eulerian field used in **both** wall-normal variations is `W_A[f]-P_A[(partial_nuA U)H_A]`. The inner normal variation must retain the derivative of this outgoing inner-normal source, just as the outer one does. The source-only term in A002 is not a complete normal derivative. Its fixed-state R1–R8 formulas survive this clarification. Off-zero transport, actual normal/area derivatives, and source derivatives remain in any nonlinear use; neither A002 nor B003 proves their new-domain bounds. C112's off-zero translation correction is not replaced by the zero-wall identity.

## 3. Independent launch and exact radius calculation

Differentiating the full source before using the zero equation gives

`I_u=epsilon exp(i chi)h+exp(i chi)sum c_j r_j`,

`I_chi=i[epsilon q0+sum c_j Q_j]`, `I_t=p-q0`.

From `M I=0` one obtains `M I_u=-(epsilon exp(i chi)M m+t M p)/zeta` and `M I_chi=-i t M p`. With `t_s=epsilon,c_s=-c`, the unprojected physical equation becomes

`L(H)=[-1+t u_s/zeta+i t chi_s]M p+epsilon exp(i chi)u_s M m/zeta`.

The real and imaginary parts of the scalar coefficient of `M p` vanish uniquely at

`u_s=(u^2+v^2)/(t u)`, `chi_s=v/(t u)`.

This is coefficient cancellation only; `M m` is the full changed-obstacle response, not a constant trace.

At the attained root `(t_b,lambda_b)` with `t_b=tau_old/4`, `d=0` and `c_sec=t d`, uniqueness just proved requires

`c_s=t_b epsilon_b d_t+G_b V_b`,

`G_b=D_lambda d(t_b,lambda_b)`, `V_b=((u_b^2+v^2)/u_b,v/u_b)`.

The prescribed damping instead gives `c_s=-c_b=0`. The old C111 bounds imply `||G_b^-1||_2<=1/5` and `t_b B_t<=5r/8`, since `(1/10)B_t tau_old<=r/4`. Also `u_b<=9/100` and `v=1/10`, hence `|V_b|>=v/u_b>=10/9`. Therefore

`|c_s|required >=5|V_b|-t_b epsilon_b B_t >=50/9-5r/8`.

For clarity, the old finite-data-to-Jacobian bridge was also checked: rank one at the simple determinant root gives two antipodal unit kernel vectors; `det[C'e,CJe]=F'(u*)`. The quoted entry and determinant bounds give adjugate row sum `<240000`, inverse infinity norm `<1/20`, and Euclidean norm `<sqrt(2)/20<1/10`. Neumann perturbation by `<=5` gives the displayed `1/5` inverse. These depend on the old exact finite enclosures, not on a verdict.

C111 §5 chooses disjoint radius-`2r` parameter neighborhoods of the two seed phases, whose common `u` coordinate agrees and whose separation on `S1` is `pi`. Choose adjacent representatives only to compute that cylinder separation. If `4r>pi`, their phase-midpoint belongs to both neighborhoods, a contradiction. Thus `4r<=pi<4`, so the already chosen `r<1`. Consequently

`|c_s|required >50/9-5/8=(400-45)/72=355/72>0`.

The radius of each neighborhood is `2r`, so using only `2r<=pi` would miss a factor two. This argument concerns actual disjoint cylinder neighborhoods; disjoint nonadjacent universal-cover copies alone do not imply it. B003 also correctly records the weaker radius-dependent bound, positive if `r<80/9`.

Thus the particular B003 law cannot launch a C1 full-zero path in the declared class at that actual anchor. This excludes that prescribed rate vector, not other feedback laws, other classes, or all physical continuations.

## 4. LEAD002's different OLD-only family

Let `B*=D_lambda d(0,lambda_seed)`, `M=1/10`. In the old radius-`r` ball, `||Id-B*^-1 D_lambda d||<=1/2` and `|B*^-1 d(t,lambda_seed)|<=r/4`. For labels `eta` in a disk of radius `rho` about `lambda_b`, the complete actual derivative bound `K` gives `|d(t_b,eta)|<=K rho`. Choosing this initial label disk with `K rho<=r/(8M)` changes no coverage claim.

For `t_b<=t<=tau_old<1`, set `y=(1/t-1)c_b/epsilon_b`. Since `c_b=t_b d(t_b,eta)`, the multiplier of `d(t_b,eta)` lies in `[0,1]`, so `|y|<=r/(8M)`. The map `T(lambda)=lambda-B*^-1[d(t,lambda)-y]` has contraction constant `1/2` and center displacement at most `r/4+r/8`. Its image has radius at most `7r/8`, within the same closed ball. Existence, uniqueness, and analytic dependence follow there. At `t_b`, uniqueness gives `lambda=eta`.

Composing with the full old physical section realizes exactly `c=(1-t)c_b/epsilon_b`. Its label-boundary map is a positive scalar multiple of `c_b`, with margin `(1-t)m_b/epsilon_b` and degree `-1` in the stated ordered coordinates. The sign follows from `det B*=F'(u*)<0`; the preconditioned half-ball homotopy preserves nonsingularity. The zero labels realize precisely the same old C111 root graph.

Differentiating the actual equation gives

`lambda_t=(D_lambda d)^-1[-c_b/(epsilon_b t^2)-d_t]`,

`|lambda_t|<=(1/5)[|c_b|/(epsilon_b t^2)+B_t]`.

This is finite on the positive old interval. Common-width geometry/source/field derivatives and both means/center are supplied by the same old section. It yields neither constants nor actual walls past the whole old domain. B003 fixes a different `lambda_s`; its rejection does not contradict this family. A fixed-lambda test would not refute it either.

## 5. The distinct A005 and B003 full-source laws

Write `Acal=exp(i chi)zeta` to avoid confusing this coefficient with the material. A005 has **no** `1/t` in its parameter rates. Direct differentiation gives `Acal_s=Acal`, while `epsilon_s=-epsilon` and `c_s=-c`. Hence

`I_A=epsilon exp(i chi)m+t p+Acal_b[epsilon_b h+sum c_b,j r_j]`,

`(I_A)_s=epsilon[p+(-1+i v/u)exp(i chi)m]`.

The source rate loses its `h/Q` terms; the source itself does not. Its shape equation `L(H)=-M(I_A)_s` has not been solved. Also `u^2+v^2=(u_b^2+v^2)exp(2s)`, giving

`s_exit=(1/2)log[((9/100)^2+v^2)/(u_b^2+v^2)] <=(1/2)log(181/164)`

and `|c(s_exit)|>=sqrt(164/181)|c_b|`. This is exit from the stipulated compact `u` cylinder, potentially later than exit from a smaller label disk, not proof of a physical singularity.

B003 has **with** `1/t`: `Acal_s=Acal/t`, whence

`Acal(t)=Acal_b epsilon_b t/(t_b epsilon)`, `c(t)=epsilon c_b/epsilon_b`,

`I_B=epsilon exp(i chi)m+t[p+(Acal_b/t_b)(epsilon_b h+sum c_b,j r_j)]`.

Its exact cylinder exit is `t_exit=t_b R/(epsilon_b+t_b R)`, where `R=sqrt[(U^2+v^2)/(u_b^2+v^2)]`, `U=9/100`, and `1<=R<=sqrt(181/164)<2`. Since the denominator is `1+t_b(R-1)>=1`, `t_exit<=t_b R<2t_b`; the upper boundary case is immediate. This verifies the exit arithmetic but not the overstatement about the entire old domain identified above.

If continued merely as source formulas, A005 tends to `p+Acal_b[epsilon_b h+sum c_b,j r_j]`, whereas B003 tends to `p+(Acal_b/t_b)[epsilon_b h+sum c_b,j r_j]`. The nonzero degree-three term cannot be canceled by degree-one/two controls, including at `c_b=0`. Scalar controls tending to zero therefore do not remove the full illumination. B003's `c_j Q_j=(t/t_b)Acal_b c_b,j r_j`; in A005 the same product is constant. Both full uncentered incidences are bounded in each fixed `X_L`; separate divergent source-coordinate factors do not establish incidence blowup.

Finite synchronized translation and phase are invertible on entire fields and leave `p` invariant. For bounded center sequences, any putative vanishing residual limit has a convergent-center subsequence, contradicting the nonzero translated limiting entire residual. This statement does not cover unbounded centers, where finite regular waves can become small on recentered compacts. No such matched geometry or its costs have been constructed. Neither source formula alone is a wall family.

## 6. Dependence, exposure, and reproduction boundary

The exact packet checksum file has SHA256 `0c6434320dfab92871e0f278ba10112e947ed3175181256557c4aa6cd6b64643`, matching the dispatch. All 19 checksum entries and all 18 manifest entries matched; all 17 copied originals matched their source hashes and byte counts. `REVIEW_OBJECT.md` is bound as a lead-authored scope document, not as a copied external original. Full hashes, sizes and source paths are recorded in `INPUT_HASH_VALIDATION.json`.

Principal input SHA256s: B003 `308f5ac3a0629bbfe1081eb3ce9904aca99ba0f92c2ef83627aff991afcfd6a7`; A005 `42eb12d967ebcec9f7ef3fdf39c500d42506e080dcdf542f0000b05654757198`; LEAD002 `1c195fa20eb9cbe832893e30874bd428409d69552c7f14d5a5cdcf0070307d53`; SHARED_FAMILY `c7e133a6bf94aeb3d3c140ce04c36d14fe8d502cc382865530ec4cdb663ba0e2`. Hashes bind the object; they do not prove its mathematics.

I read the authorized `REVIEW_PROVENANCE_CLARIFICATION_001.md` in full, SHA256 `18050f7b94d5810aea5a4570c63a392323ddae0f354652193dfec66b23bef502`. It changes no frozen mathematics. The inherited DEPENDENCY_SCOPE_OLD's third-jet/secant/Part-I/File004/M1 language describes C115 and is not a current C116 dependence claim. No C115 predictor, public arc theorem, torus implementation or full-corpus-firstness assertion is used here.

Old finite preconditioner, radial, endpoint and C111 signed derivative enclosures are explicitly **reused premises**, not newly executed or independently certified numerical outputs. I checked the written complete tail/Hilbert/analytic arguments and their substitution into this review. I did not replay their executables, inspect service returns, or treat their scope/status labels as evidence. The unrelated C111 collar-norm conclusion is not needed for the launch or damping derivations and is not independently accepted here. READ_SCOPE.md distinguishes full text inspection from current mathematical use and from unread computational/other dependencies.

Unavoidable exposure: the supplied mathematical originals contain author scope/status assertions, and C110/C105's correction prose mentions historical acceptance/editorial classifications and report names. I read those only in the mathematical originals, never the underlying reviewer reports or service verdicts, and did not use them as premises. No current author RESULT, lead RESULT, peer reviewer directory/report, or historical reviewer/service artifact was read before this report.

Reproduction needs only the bound texts: differentiate the complete source first; solve the full projected high/low equations; recover the weighted constant and outer normal speed; differentiate `c_sec=t d`; substitute C111 §5 with the precise radius convention; then integrate the two distinct coefficient ODEs. No floating scattering calculation, search, optimization or new certificate is part of this review. An auxiliary local text-correspondence command failed once with exit code 1 and empty output; the corrected text-only command succeeded and confirmed the four embedded C095 mathematical texts agree after line-ending/trailing-whitespace normalization. This is recorded without representing it as mathematical verification.

No attained region outside the whole old section, new zero-control range, new protection, original-p pair or near-root, general uniqueness theorem, all-feedback obstruction, current proof-service acceptance, or formalization follows. Owned pending requests at return: **0**. The unrelated stale handle 34478 remains uninspected and `UNKNOWN`.

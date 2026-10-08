# B — initial complete-mode equations on J034/v1

2026-10-08. Independent AUTHOR; RH_MODE=RETHLAS_ONLY; HISTORY_AWARE limited to assigned packet and mandatory baseline. Requested model gpt-6-astra/ultra, fork_context=false; backend UNKNOWN, FAST_UNCONFIRMED. No descendants. This is author research, not a review or promoted theorem.

The current T034 task supersedes archived execution instructions. No native memory/search/fresh call was made: the current task explicitly prohibits retrying those denied services and permits ordinary evidence. The local obtain-immediate-conclusions and construct-counterexamples skills supply the organization of deductions and stress tests; their MCP persistence rules are superseded by the current task's assigned-output-only rule.

## Fixed object and normalization

Use y=k O^T x, c=2, a1=5/4, a2=3. Let p_a=a^2-1, h_a(t)=c sqrt((a^2-t^2)/p_a), and w_a(t)=c^2 sqrt(p_a) sqrt(a^2-t^2). Then ds_y=w_a dOmega, partial_nu=h_a^-1 partial_xi, and w_a/h_a=c p_a. No physical field is evaluated inside a material.

Let Phi_n(t)=S_n(t)/sqrt(2pi), where S_n is real, unit L2(-1,1), S_n(1)>0, and solves A_0 S_n=lambda_n S_n with A_0=-partial_t((1-t^2)partial_t)+c^2 t^2. Let H_n solve partial_xi((xi^2-1)H_n')+(c^2 xi^2-lambda_n)H_n=0, normalized H_n~exp(ic xi)/xi. Its conserved flux is (xi^2-1) Im(conj(H_n)H_n')=c, so H_n has no real zero.

The coefficient-one plane projection P_n=sqrt(2pi) integral exp(ic xi t)S_n(t)dt satisfies EXACTLY

    P_n=alpha_n H_n+beta_n conj(H_n),
    alpha_n=-i sqrt(2pi)S_n(1)/c,
    beta_n=i(-1)^n sqrt(2pi)S_n(1)/c.

These follow from the incoming and outgoing endpoint coefficients of the plane integral, followed by radial ODE uniqueness, not an asymptotic replacement of the physical plane.

Write Z_n(a)=conj(H_n(a))/H_n(a), H_n=|H_n|exp(i theta_n), and omega_n(a)=theta_n'(a)=c/(p_a|H_n(a)|^2)>0. With the project's 1/(4pi r) farfield convention,

    F^y_(a),n=-4pi c [alpha_n+beta_n Z_n(a)],
    R^y_n=-4pi c beta_n[Z_n(a1)-Z_n(a2)],
    Q_(a),n=(partial_xi U_a)_n=-2ic beta_n/(p_a H_n(a)),
    q^y_a=h_a^-1 sum_n Q_(a),n Phi_n.

Physical farfield is F^x=F^y/k and q^x=k q^y. Every axial degree is present. The actual source g=conj(R^x) is fixed by this pair.

## First real diagnostic: the two full level speeds

For xi_j(s)=a_j+s v_j, initial physical normal speed is eta_j/k with eta_j=v_j h_aj. Let Delta_n=theta_n(a2)-theta_n(a1), using continuous phases. Then

    E=32pi^2 c^2/k^2 sum_n |beta_n|^2 sin^2(Delta_n),
    E'=32pi^2 c^2/k^2 sum_n |beta_n|^2 sin(2Delta_n)
                      [v2 omega_n(a2)-v1 omega_n(a1)].

First nonautomatic gap: the sign/size of this ACTUAL joint phase sum relative to its full source tail and strong geometry cost. omega_n>0 does not decide sin(2Delta_n). No finite-mode calculation has been substituted for this sum; no sign or near-root is claimed.

The full level path and its initial straight normal graph share the first derivative but not generally the second derivative; this distinction must be retained when defining B.

## Complete nonsymmetric first and second variations at the same pair

Use the full normalized spherical eigenbasis Phi_nm of -Delta_S2+c^2 t^2, decomposed by azimuth m. The radial equation is

    ((xi^2-1)H_nm')'+[c^2 xi^2-lambda_nm-m^2/(xi^2-1)]H_nm=0,

with the same outgoing normalization. At xi=a, for arbitrary complete Dirichlet datum f,

    (T_a^y f)_nm=4pi c f_nm/H_nm(a),
    Lambda_a f=h_a^-1 sum_nm [H_nm'(a)/H_nm(a)]f_nm Phi_nm.

For the straight normal graph y_s=y+s eta(y)nu(y), the Eulerian derivative w has boundary -eta q. The second Eulerian derivative has boundary

    f2=2eta Lambda_a(eta q)+kappa_a eta^2 q,

where kappa is div(nu), the sum of principal curvatures, and Delta U=0 at the zero trace means partial_nu^2 U=-kappa q (Helmholtz trace term also vanishes). Thus

    R_y'=-T1(eta1 q1)+T2(eta2 q2),
    R_y''=T1 f2_1-T2 f2_2,
    E''=k^-2[||R_y'||^2+Re<R_y'',R_y>].

If eta=sum_m eta_m(t)exp(im phi), the m=0 component of f2 is

    2 sum_m eta_-m Lambda_(a,m)(eta_m q)
       +kappa q sum_m eta_-m eta_m.

All azimuths therefore return to the axial residual at second order. A calculation using only m=0 cannot certify the cost of an unrestricted real direction. A finite-parameter remainder still requires moving-domain estimates; the baseline Hessian alone is not B.

## Read and command scope

FULL reads: data/c018_topology/T034.md; T034.refs/{USER_TASK.md,INPUT_MANIFEST.json,INPUT_READ_RECEIPT.json,ROOT_MAIN_DISPATCH.md}; T034/ACTUAL_OBJECT_AND_SPACES.md; T033/{RESULT.md,REVIEW_COVERAGE.md,BRIDGE_MAP.md,ACTUAL_STATE_DELTA.md}; T033/final_candidate002/{STATEMENT.md,READ_ORDER_AND_SCOPE.md,PROOF_S_SOURCE_CHAIN.md}; T025/review_packet005/{STATEMENT_A.md,PROOF_A.md,ENDPOINT_DETAIL_A.md,DEPENDENCIES_AND_DELTA_A.md}; .agents/skills/{obtain-immediate-conclusions,construct-counterexamples}/SKILL.md. Exact prolate equations above reconstruct the read original; historical verdicts are not premises. No current peer file or S/F review report read.

Commands were PowerShell Get-Content -Raw on precisely these files, plus Get-ChildItem on the exact prior packet and assigned output directory. The first assigned-directory inventory returned exit1 because B/ did not yet exist; all preceding file reads returned content in full. No tool service denial was retried, no external search or numerical scattering performed.

Reproduction: solve the regular angular eigenproblem and the outgoing radial ODE with the displayed normalization; retain all degrees/m. Plane endpoint asymptotics fix alpha,beta; the conserved radial Wronskian fixes q and phase derivative. Algebraic substitution gives both derivatives.

Status: CHECKPOINT. Missing evidence is not a false-claim finding. The first open arrow is the quantitative favorable full joint response with a paid finite strong step on J034/v1.

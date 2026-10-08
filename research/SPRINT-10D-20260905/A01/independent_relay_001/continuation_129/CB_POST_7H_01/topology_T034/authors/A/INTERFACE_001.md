# Role A early response interface — J034/v1 unchanged

AUTHOR_RESEARCH, RH_MODE=RETHLAS_ONLY, HISTORY_AWARE with targeted originals; requested gpt-6-astra/ultra, backend UNKNOWN, FAST_UNCONFIRMED, no descendants. This is a derivation interface, not a reviewed theorem or numerical certificate. Normalized coordinates y=k O^T x, c=2, t1=5/4, t2=3. Every equation below concerns the complete own-exterior solution, with original p=exp(i y3).

## Normalizations and complete operators

P(t)=t^2-1, M_t(mu)=c sqrt((t^2-mu^2)/P(t)). The material-outward normal is M_t^-1 partial_xi; dS_y=c P(t) M_t dmu dphi. Axial angular eigenfunctions are real, integral_-1^1 S_n S_l=delta_nl, S_n(1)>0, S_n(-mu)=epsilon_n S_n(mu), epsilon_n=(-1)^n, for A_c=-partial_mu((1-mu^2)partial_mu)+c^2 mu^2. These are spheroidal functions, not Legendre polynomials.

Let H_n solve (P H_n')'+(c^2 xi^2-lambda_n)H_n=0, normalized H_n(xi)=exp(i c xi)/xi+O(xi^-2). Then P Im(conj(H_n)H_n')=c and H_n has no positive-real zero. Put alpha_n=S_n(1)/(i c), r_n(t)=conj(H_n(t))/H_n(t). Projection of the original plane is exactly

    I_n(xi)=int exp(i c xi mu)S_n(mu)dmu
           =alpha_n[H_n(xi)-epsilon_n conj(H_n(xi))].

The equality follows from the incoming/outgoing coefficients of two integrations by parts and ODE uniqueness, with fixed c and fixed n. Consequently, on each own exterior,

    U_t=sum_n [I_n(xi)-I_n(t) H_n(xi)/H_n(t)]S_n(mu),
    (F_t)_n=-4 pi c I_n(t)/H_n(t)
             =4 pi i S_n(1)[1-epsilon_n r_n(t)],
    R_n=4 pi i epsilon_n S_n(1)[r_n(t2)-r_n(t1)],
    q_t=M_t^-1 sum_n Q_tn S_n,
    Q_tn=2 epsilon_n S_n(1)/(P(t) H_n(t)).

Here F_y uses s=exp(i|y|)F_y/(4 pi |y|); F_x=F_y/k. The 4 pi convention therefore differs from T025's main proof by the stated factor, not by an arbitrary incident coefficient. The flux identity above proves the Q formula directly.

For all azimuths use Y_nm=S_nm(mu) exp(i m phi)/sqrt(2 pi), integral |S_nm|^2 dmu=1, eigenvalues of A_cm=A_c+m^2/(1-mu^2). The radial equation is (P H_nm')'+[c^2 xi^2-lambda_nm-m^2/P]H_nm=0 with the same outgoing amplitude. For complete Dirichlet datum f=sum f_nm Y_nm,

    T_t f=4 pi c sum_nm f_nm/H_nm(t) Y_nm.

Set v_j=k h_j, the normalized REAL normal speeds. The physical paired first response is

    L_x(v)= (4 pi c/k) sum_nm [-b_1,nm/H_nm(t1)+b_2,nm/H_nm(t2)]Y_nm,
    b_j,nm=int_S2 v_j q_j,y conj(Y_nm) dOmega.

Every b includes every product of v_j with the complete actual q_j. Azimuthal m!=0 coefficients are retained in ||L||; only their pairing with axial R is zero. For axial v_j=M_tj w_j (real smooth w_j),

    b_j,n=sum_l Q_jl W_j,nl,
    W_j,nl=int_-1^1 w_j S_n S_l dmu.

A nonconstant w generally gives a full matrix. No finite-band Legendre recurrence is asserted.

## Same actual adjoint source and real functional

Take g_y=conj(R_y), g_n=conj(R_n). The spheroidal integral transform is

    int_S2 S_n(theta3) exp(-i theta.y) dtheta
       = [2 pi epsilon_n/S_n(1)] I_n(xi) S_n(mu).

It follows by separation (or commuting the angular operator through the plane kernel) and evaluation on the axis; its regular solution is unique. Hence the actual zero-wall H_g response has

    a_t,y=M_t^-1 sum_n A_tn S_n,
    A_tn=4 pi g_n/[P(t)H_n(t)].

The exact full axial functional is

    a_y(v)=int_Gamma1 v1 Re(q1 a1)dS-int_Gamma2 v2 Re(q2 a2)dS,
    int_Gammaj v_j Re(q_j a_j)dS
       =2 pi c P(tj) Re sum_nl Q_jn A_jl W_j,nl.

No two testing sources were independently chosen. Physical a_x=a_y/k^2, E_x=E_y/k^2. With the task's norm ||v||_X=sum ||v_j||_C^{6,1/2}, normalizing a nonzero v divides a by exactly ||v||_X. Multiplication by M_t and its inverse is smooth in sphere charts (including poles) and has the usual finite product-norm constants on these fixed t1,t2. Such constants alone do not pay a useful gain.

An exact mode-resolved norm interface, not a truncated estimate, is

    ||L_x(v)||_L2^2=(4 pi c/k)^2 sum_nm
          |-b_1,nm/H_nm(t1)+b_2,nm/H_nm(t2)|^2,
    ||R_x||_L2^2=(2 pi/k^2) sum_n |R_n|^2.

If a finite head is used later, the omitted terms in the first identity are its exact squared error, including all azimuths. No numerical forward solution or scan has been performed.

## First tested sign and first unpaid arrow

Write H_n=|H_n|exp(i delta_n) continuously along [t1,t2]. Then delta_n'=c/[P|H_n|^2]>0 and

    E_y=64 pi^3 sum_n S_n(1)^2 sin^2(Delta_n),
    Delta_n=delta_n(t2)-delta_n(t1)>0,
    partial_t1 E_y=-64 pi^3 sum_n S_n(1)^2 delta_n'(t1) sin(2 Delta_n),
    partial_t2 E_y= 64 pi^3 sum_n S_n(1)^2 delta_n'(t2) sin(2 Delta_n).

Thus radial phase monotonicity does NOT itself prove a favorable sign: sin(2 Delta_n) must be controlled with the actual weights. A real nonconfocal w cannot simply assign independent diagonal modal weights. The first unpaid arrow is a source-correlated, all-mode lower bound for a_y(v)>0 with a controlled strong norm on this fixed pair. Even its success would still require B and s_geom from the same path, and would not solve CB/SC.

## Read/provenance scope at this interface

FULL: T034.md; T034.refs/USER_TASK.md, INPUT_MANIFEST.json, INPUT_READ_RECEIPT.json, ROOT_MAIN_DISPATCH.md; T034/ACTUAL_OBJECT_AND_SPACES.md. FULL baseline: T033/RESULT.md, REVIEW_COVERAGE.md, BRIDGE_MAP.md, ACTUAL_STATE_DELTA.md, final_candidate002/STATEMENT.md, READ_ORDER_AND_SCOPE.md, PROOF_S_SOURCE_CHAIN.md. FULL nearby original: T025/review_packet005/STATEMENT_A.md, PROOF_A.md, ENDPOINT_DETAIL_A.md, DEPENDENCIES_AND_DELTA_A.md. The first aggregate read display truncated; a separate full read of both proof-bearing groups repaired that display before this file was written. Four S/F reports and current peer work were not read. The T025 proof supplies equations and fixed-domain facts only; old verdicts are not premises. Its old injectivity conclusion is not a new Role A result.

Local skills read in full: obtain-immediate-conclusions, construct-counterexamples, search-math-results. Current explicit task supersedes their denied MCP retry and output-location defaults: ordinary append-only records here; no memory service initialization claimed. Tool discovery only listed available names; no denied service was called. No Goal/Git/account/configuration/service or exterior-workspace file access. No descendants, owned asynchronous requests, or proof-service submission.

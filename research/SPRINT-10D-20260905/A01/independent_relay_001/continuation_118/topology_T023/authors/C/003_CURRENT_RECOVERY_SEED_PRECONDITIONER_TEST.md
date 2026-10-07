# Distinct trial: full old reduced inverse, current outer recovery

AUTHOR_RESEARCH. This is a concrete analytic trial on the SAME actual S_b, after the mean trial failed to supply a useful complete-defect estimate. It is not the seed physical inverse applied to an arbitrary current trace. All signs below are checked against B_S(v,k)+rbar, not inherited from a matrix convention.

## 1. Current complete reduced equation

Let a,b be the unnormalized physical including-c normals; tilde denotes multiplication by exp(-i chi). Keep c0=v alpha/gamma and the actual R,S,J projections in the shared object. Put

    g(F)=c0 J(exp(-i chi)F), A h=c0 J E(tilde a h),
    T=N_Q P_ge3 A, L_low=P_12 A,
    z=(N_Q P_ge3 g(rbar), P_12 g(rbar)),
    V_Q,j=N_Q P_ge3 g(MQ_j), q_Q,j=P_12 g(MQ_j),
    C_S(h,k)=(T h+V_Q k, L_low h+q_Q k).                 (P1)

The PLUS control columns in (P1) follow from the original physical MINUS sign in L v-Gamma k+rbar=0: applying J gives A v_A+g(Gamma)k=g(rbar). Both Q high columns and low columns are the current ones. In particular V_Q is not reset to zero at S_b. All high degrees are present and N_Q divides row n+3 by the exact D_n(Q_b,u).

For ANY real h,k in these spaces, set

    v_B(h,k)=-R{exp(-i chi)[rbar-E(a h)-Gamma k]}/b_R.     (P2)

This is an actual infinite outer profile. Only the already paid CURRENT b_R reciprocal occurs. No additional inner normal reciprocal, arbitrary two-phase field, or zero high tail is introduced.

## 2. Definite trial and its full physical defect

Use the old COMPLETE reduced seed operator C_0 at the SAME label u and identified Hilbert width sigma_b. Its normalization is the old one transported exactly as in C105 U1. At the seed V_Q,0=0 and q_Q,0=Id under the PLUS convention (P1). The full infinite high seed inverse and both low rows define the known operator P_0=C_0^-1. The Neumann inverse of the actual old certificate, its Hilbert completion and complete low recovery make this an exact analytic operator. It is not an unknown X_S(rbar) renamed, and it is not a finite-section solve.

Choose, once,

    (hhat,khat)=P_0 z,
    vhat_A=hhat, vhat_B=v_B(hhat,khat),
    d_red=z-C_S(hhat,khat)=(C_0-C_S)P_0 z.                (P3)

Equation (P3) explicitly uses the entire current load and both current Q columns. Its components are

    eta=z_high-T hhat-V_Q khat,
    xi=z_low-L_low hhat-q_Q khat.

This is a one-application trial; no iterative quota consumption, new source scan, or Taylor-order escalation is proposed. Its defining infinite expressions have their convergence furnished by the old proof on the matched spaces. No numerical coefficients or source-specific smallness values have been manufactured.

The FULL physical defect is exactly

    e=rbar-E(a hhat)-Gamma khat+b vhat_B.                 (P4)

It has real projection zero. Its scalar phase residual g(e) has high rows D_n eta_n and low rows xi_1,xi_2. It also has a generally nonzero weighted constant. The complete physical Green constraint applies because rbar is compatible and every added term is an actual source/geometric tangent at the exact state. Thus define

    F_d=sum_(n>=0)D_n eta_n P_(n+3)+xi_1 P1+xi_2 P2,
    avg_b(F)=int_B b_R F dS / int_B b_R dS.

Then

    e=exp(i chi) zeta/c0 [F_d-avg_b(F_d)].                (P5)

The denominator is the actual weighted flux quantity: beta=-v int_B b_R dS. Formula (P5) restores the WHOLE weighted constant and retains the entire high residual in that average. It is not C0=-omega_1 C1-omega_2 C2 unless the high residual is already zero. This is a relevant omission test for finite trials: the high residual also contributes to the constant.

## 3. An exact-expression complete defect bound

Use the unnormalized Legendre norm

    ||f||_h^2=sum_l exp(2hl)(l+1)^(-1/2)|f_l|^2.

It agrees with the specified A_h^(1/4) norm up to its fixed normalization constants. Write d_n(u)=D_n(u)/qbar^(n+1), so D_n(Q_b,u)=Q_b^(n+1)d_n(u). The high de-normalization in (P5) has norm at most

    K_D=Q_b exp(3H) sup_(n>=0) |d_n(u)|[(n+4)/(n+1)]^(-1/4). (P6)

This follows by dividing the exact output weight in row n+3 by the exact input weight in row n. The full old radial bounds make the supremum finite; no exponential decay is left unaccounted for. The two low-row injection norm is at most

    K_low=[exp(2H)/sqrt(2)+exp(4H)/sqrt(3)]^(1/2).

Let C_emb be the actual Y_H-to-C0 pullback bound. A safe norm for F->F-avg_b(F) is

    K_avg=1+||1||_H C_emb ||b_R||_L1(dS)/|int_B b_R dS|.

Hence with the product SUM norm on the high-plus-low data,

    ||e||_H<=K_lift ||d_red||,
    K_lift=|zeta/c0| K_avg max(K_D,K_low).                (P7)

Every factor uses current Q, actual area and the whole flux scalar. (P7) is preferable to declaring the constant absent. It still needs actual quantitative values to certify a useful step.

Let M0=||P0|| and kappa_b=||C_S-C0|| in the SAME identified full Hilbert product spaces. C105 U1 supplies kappa_b<=C_state epsilon_b on its WHOLE complex state neighborhood. There, if M0 kappa_b<1, the complete current inverse has norm <=M0/(1-M0 kappa_b). Thus

    ||e||_H<=K_lift kappa_b M0 ||z||,                    (P8)
    ||(h,k)-(hhat,khat)||
       <=[M0/(1-M0 kappa_b)] ||d_red||.                  (P9)

The outer error is recovered from

    delta v_B=R{exp(-i chi)[E(a delta h)+Gamma delta k]}/b_R.

Consequently a current weak reconstruction constant can be bounded by

    K_rec=1+||b_R^-1||_Mult ||R||
                         max(||E a||,||Gamma||).

It bounds the sum of both normal errors and both control errors by K_rec times the reduced error. Strong meridian recovery of this ERROR then uses C_geo delta^-15 at the declared smaller width; both means/modulus are included. Its complete trial part is recovered directly by 002(S1) applied to Jhat=-W+vhat, before estimating any separate term. With the same scale identification,

    ||Xi(Y_full,wall)||_(12,H-3delta)
       <=||Xi(Jhat)||_(12,H-3delta)
          +C_geo delta^-15 K_rec M0/(1-M0 kappa_b)||d_red||,
    |k_actual|<=|khat|+M0/(1-M0 kappa_b)||d_red||.          (P10)

Use the exact signed sum for the modulus and both means as well. No small control output bounds the first term of (P10). The radial version additionally multiplies by the paid real/complex omega.nu reciprocals; centering and the entire source are as in 002.

## 4. Concrete step comparison at t_b

The old selected section gives epsilon_b<=C_sec t_b in the fixed smaller state norm, with its actual cb included. This is old analytic factorization, not a decimal evaluation of S_b. Substituting this into (P8) gives the actual full estimate

    ||e||<=K_lift C_state C_sec M0 t_b ||z||.             (P11)

The trial physical tangent is EXACTLY 001(C1), now with both computed khat coordinates. Thus the first physical residual term at step s is bounded by

    s t_b ||e||
       <=s t_b^2 K_lift C_state C_sec M0 ||z||.           (P12)

This is an evidenced alternative to the mean-only trial's unsuppressed normalized defect. The factor t_b is an operator DEFORMATION bound on the old domain, not a spurious square of e. The whole finite residual remains

    e0<=s t_b^2 K_lift C_state C_sec M0 ||z||
                                  +2M_R(s/r_path)^2.     (P13)

The second term and the trial strong speed in (P10) can still dominate. Reconstruct the physical Xi_H,q_H,chat=d_b+t_b khat, source fhat=p-q0+chat.Q and exact current path. Inserting (P13) in 002(S11)–(S13) gives the concrete sufficient restriction

    s<=min{r_path/2,
       e_cap/[2t_b^2 K_lift C_state C_sec M0||z||],
       r_path sqrt(e_cap/(4M_R))},                      (P14)

plus each real/complex geometric and source margin in 002. This expresses a testable upper allowance; it is NOT a constructed interval. It does not provide a lower bound showing the allowance is large or outside old coverage.

## 5. Actual limitation and failed improvement step

The first normalized source-specific quantity not evaluated by the read evidence is d_red=(C0-C_S)P0 z together with the canceled strong sum Xi(-W+vhat). U1 only yields (P8)/(P11) with old constants. Applying that generic estimate closes, at most, an OLD local step with the same complete C095 delta^-40 and cumulative losses. It neither proves a better full budget than the already selected SECTION nor pays a region where U1 is unavailable.

In particular no bound was found for the CORRELATED current defect smaller than kappa_b M0||z||, nor for its strong trial term that beats the old complete response. The source has not become finite-band, and the two actual Q high returns have not become zero. This is UNKNOWN useful improvement, not a proof of impossibility. A finite truncation of P0 z would require a further full-tail residual, its deformed head/tail return, and restoration (P5); none is asserted computed.

Nearest old propositions are C095 an:hilbert-inverse/an:real-inverse/an:projected-correction, C105 U1/U11/U13–U18, and C111's finite-trial/full-defect method within its actual seed source class. The preconditioning order gain here is OLD_APPLICATION. The explicit lifting (P5)–(P7) and full physical scale (P12) make the requirements more concrete but do not establish novelty, new response capability, or any original-plane endpoint.

Reproduction: apply J to (P4) to check signs, use the actual shell Green pairing for its constant, compare exact coefficient weights for (P6), use the old complete operator perturbation bound, then insert into the exact physical derivative 001(C1). No public search, numerical solve, service, new agent, new state or canonical action occurred.

# C112 A — actual full real linearization at the prescribed state

Status: AUTHOR_RESEARCH / CHECKPOINT. RH_MODE=RETHLAS_ONLY, HISTORY_AWARE.
Requested math model gpt-6-astra; reasoning ultra; fork_context=false; backend UNKNOWN.
No descendant, memory, search, verifier, Goal, Git, account, or configuration calls.
This is the early synchronization record, not a new section or acceptance claim.

## Actual object and unchanged domain

Take C111 packet001's positive phase graph (cos chi_+(0)>0), t0=tau/4, lambda0=lambda_+(t0), and its exact full geometry (Phi0,Q0), centered once by its recovered inner barycenter z0. Tau is the existence radius of that proof, not a number. c1=c2=0. The actual incident is I0=(1-t0)q_z0(lambda0)+t0 p. The auxiliary term remains. No previously guaranteed OLD SECTION domain is shrunk or rebranded here. The original OLD SECTION includes the C095 local X_L input ball uniformly over the entire lambda cylinder; C105 supplies one common complex parameter domain, and C111 selects smaller graph boxes inside it.

For now every new expression is at THIS state, within its already justified forward/domain margins. Put D0=log(1/Q0), p*=1/4; choose fixed sigma>0 with H=sigma+D0 strictly below the retained meridian width, paying any extra collar width explicitly. The angular Hilbert space is A_sigma^(p*) in normalized Y_l0 coefficients, and A_H^(p*) at the outer wall. Physical normal graphs are real. The meridian map norm has twelve logarithmic derivatives. The exact complete exterior outgoing solver P_A0 and transfer E=Tr_B0 P_A0 act in the actual fluid. Their incoming reflected companions are analytical coordinates only.

## Operator, source, and real/reflected coupling

Use phase-normalized actual normal derivatives a=e^(-i chi0)partial_nuA U0 and b=e^(-i chi0)partial_nuB U0, where U0=I0+P_A0[-I0|A0]. Let M f=e^(-i chi0)(f|B0-E f|A0). The full Eulerian outer-wall derivative at a zero state is

    V=-E(a hA)+b hB+M f+sum_j dc_j F_j,
    F_j=e^(-i chi0)Tr_B0 U_A0[Q_j,z0].                       (A1)

hA,hB,dc_j are REAL, and

    f=dt(p-q_z0)+(1-t0)(q_z0,u du+i q_z0 dchi+dz(partial3-i)q_z0).

At c=0 there is no term c_j DQ_j; at off-zero iterates it must be restored. The incident parameters u,chi are external section parameters and dz is recovered, not an extra control. Define zeta=u0+i/10, v=1/10,

    R f=(zeta f#-zeta# f)/(2iv), S f=(f-f#)/(2iv),
    bR=R b, bS=S b, m=bS/bR, J_b=S-m R, c0=v alpha/gamma.

The inherited OLD domain proves bR nonzero on the full H ellipse. It does NOT imply either individual b or b# has a holomorphic reciprocal there. At the seed bR=alpha; no seed value is substituted at S0.

The exact augmented projected map is

    A_S h=c0 J_b E(a h), G_j=c0 J_b F_j,
    L_S(h,dc)=P_{>=1}(A_S h-sum_j dc_j G_j).               (A2)

To cancel a physical forcing F=M f, solve L_S(h,dc)=P_{>=1}c0 J_b F and recover

    hB=-R[F+sum_j dc_j F_j-E(a h)]/bR.                    (A3)

Retain physical low rows1,2 and every high row n+3 (n>=0), with OLD normalizer D_n(Q0,u0)=(Q0/qbar)^(n+1)D_n(u0), as a coordinate identification only. These old denominators do not assert any current estimate. Reflected E# and a# enter J_b E(a h), so a complex inverse of E is insufficient.

## Exact geometry and all remaining rows

The physical normal/area are (r sqrt J_r)^(-1)partial_s and r^2 M_r sqrt J_r dOmega. Both poles use the removable meridian divided difference. Set gA=hA/(Q0 sqrt J_Q), gB=hB/sqrt J_1, with even real Laurent coefficients A_n,B_n. BOTH means remain:

    dQ=Q0(A0-B0), f0=B0,
    f_n=2(B_n-Q0^n A_n)/(1-Q0^(2n)),
    f_-n=2(Q0^n A_n-Q0^(2n)B_n)/(1-Q0^(2n)),
    Xi=w Phi0' f.

The corrected center row in the CURRENT centered coordinates is

    s=ell_c(hA)=Vol(A0)^(-1) integral_boundaryA0 x3 hA dS,
    X_A=hA-s nuA,3, X_B=hB-s nuB,3, dz=s.

The incident obtains s(partial3-i)I0 once; the translation identity L(nuA,3,nuB,3)=M((partial3-i)I0) proves exact consistency. If centered speeds X are used directly, impose ell_c(X_A)=0 and retain the recovered source-center coordinate as the same reconstruction, not a third free source.

Solving nonconstant rows leaves V=zeta c*. For a physical tangent at a full zero, shell Green flux gives

    0=integral_boundaryB0 Im(conj(V)b)dS
      =c* integral_boundaryB0 Im(conj(zeta)b)dS
      =-v c* integral_boundaryB0 bR dS.

Thus the actual nonzero weighted integral, paid in the old domain, recovers c*=0. Off zero its differentiated transport, normal, and area terms remain; no spherical row is discarded. On any enclosing sphere U obeys (partial_r-Lambda_out)U=(partial_r-Lambda_out)I, with the complete DtN.

## Actual factorization trial and first missing inequality

C108's full coefficient proof already derives (with corrected center convention)

    W_sigma B_S W_sigma^-1=T_Lambda+K_S,
    Lambda(z)=Q0^2 exp(-3sigma)/d_infty * z^-3 * c0 Q0
       * M_1(mu_H(z))^-1/2 * M_Q(mu_sigma(z))^1/2
       * [aI(mu_sigma(z))-m(mu_H(z))aR(mu_sigma(z))],
    mu_w(z)=(exp(w)z+exp(-w)/z)/2,
    aR=R a, aI=S a,
    d_infty=(5v/16)(alpha qbar^3-beta).

K_S is the complete compact remainder, not omitted high frequencies. This known identity and abstract Fredholm/Toeplitz inversion alone are NOT this lane's new result. The current attempt is to extract a quantitative state-dependent tail and finite feedback estimate with the actual coefficients.

The first missing inequality for that attempt is a paid actual-state inverse estimate, for a proposed principal/core preconditioner P0 on the complete augmented real space,

    ||I-P0 Ltilde_S0|| <= q0 < 1

with the actual reflected multiplier tails and finite-core feedback bounded independently of invoking MC epsilon_seed<1/2. Equivalently one may pay a genuine two-sided actual Schur inverse plus a controlled complete tail. Symbol nonvanishing or finite-head rank alone does not discharge this inequality. Existing seed Neumann inversion proves old local solvability but not the requested new estimate/range. I am testing whether the actual multiplier/pole structure supplies the missing bound or obstructs the proposed simplification.

## Current proof/read boundary

Fully read: current T017.md, USER_TASK.md, BOUNDARY_C112; manifest top-level and all263 path entries; C111 STATEMENT/PROOF/COLLAR_LEMMA/DEPENDENCIES/SOURCE_BINDINGS; center repair007; C111 RESULT/RESUME/REVIEW_COVERAGE and actual denied service return. C105 currently read Part I and III.1–4; C095 central complete; analytic foundations selected exact forward, normal, real inverse, flux, Laurent, iteration scopes; C108 H operator complete and multiplier countertest complete. Full scope/byte binding will be recorded in final registry; no claim of full omnibus C105 reading or seed certificate re-execution.

Owned mathematical requests: none. Pending tool/background/descendant requests:0. Service NOT_EXECUTED/NO_MATHEMATICAL_VERDICT. Global queue UNKNOWN. No FINAL_READY marker is authorized for this author.

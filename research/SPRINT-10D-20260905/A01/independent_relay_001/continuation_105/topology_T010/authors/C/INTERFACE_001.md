# AUTHOR C — actual control and physical derivative interface

Status: AUTHOR_RESEARCH, algebraic interface under explicitly stated old local inverse premises. This is not a branch theorem, G1, G2, or a submitted carrying result. Requested role model gpt-6-astra/ultra; backend UNKNOWN. RH_MODE=RETHLAS_ONLY; history-aware within current workspace. Predecessor T009; same native/Goal 01a0fb2c-a632-7ac3-bb69-45d6ec7d9611.

## State and operator domain

Use the actual C095 meridian configuration (Phi,Q) in its fixed twelve-derivative analytic neighborhood with H-log(1/Q)>sigma_*>0, fixed v=1/10, u in [2/25,9/100], and phase chi. Q is the geometric modulus, whereas Q_j are the two entire incidence controls. The actual section solves both complete walls for

    I=(1-t)q0(u,chi)+t p+sum_j c_sec,j Q_j(u,chi), p=exp(ix3).

There is NO factor (1-t) in front of c_sec,j in this convention. Some C102 source coordinates instead use I=(1-t)(q0+sum c_j Q_j)+t p; there c_sec=(1-t)c. Do not transfer a derivative matrix between these conventions without the factor and its derivative.

Let E=Tr_B P_A be actual whole-boundary outgoing propagation, M f=f_B-E f_A, a_S=e^(-i chi) partial_nuA U, b_S=e^(-i chi) partial_nuB U. Normals point out of each material. Surface measure is the actual dS, not dOmega. Define

    R F=Re F-(u/v)Im F, S F=Im F/v,
    b_R=R b_S, b_I=S b_S, J F=S F-(b_I/b_R)R F,
    c0=v alpha/gamma,
    A_S h=c0 J E(a_S h), e_S(f)=c0 J M(e^(-i chi)f).

Only b_R is inverted, with its proved full complex-domain lower bound. Neither complex normal a_S nor b_S is divided out. At the seed b_R=alpha, and a_S=gamma(1+zeta P3), b_S=alpha+beta zeta P3.

On the current common meridian coordinate, normalize row n+3 by D_n(Q)=(Q/Qbar)^(n+1)D_n(u). Assume the actual shape high operator B_S=N_Q P_ge3 A_S is the full isomorphism proved on the old local neighborhood. For any entire incident variation f, define

    h(f)=B_S^(-1)N_Q P_ge3 e_S(f),
    C_S(f)=(A_S h(f)-e_S(f))_(1,2),
    k(f)=-R[M(e^(-i chi)f)-E(a_S h(f))]/b_R.

Every high degree is solved. C_S is real-linear, generally not complex-linear. After radial reparametrization the profiles Pj,S are the actual transported P_j, not new freely chosen spherical profiles.

## The Q response and section derivative

The actual 2x2 real matrix is

    K_Q(S,lambda)=[C_S(Q_1), C_S(Q_2)].                 (C1)

At the exact seed, e_S(Q_j)=P_j, the high solution is zero, so K_Q=-I. This follows directly from

    Q_j=e^(i chi) gamma zeta/[alpha v Delta_j] j_j(r)P_j(mu),
    Delta_j=j_j(b)-E_j j_j(a),
    e^(-i chi) M Q_j=gamma zeta P_j/(alpha v),
    Im((alpha+beta bar(zeta)P3)zeta)=alpha v.

Delta_j is nonzero for j=1,2 by the explicit radial formulas in an:controls. On the proved old small neighborhood, the complete normalized operator perturbation gives K_Q=-I+O(eta), where eta includes geometry, modulus, input, and center after translation. If ||K_Q+I||<1/2 then ||K_Q^(-1)||<=2 in that same chosen Euclidean operator norm. The bound requires the actual operator estimate, not entrywise numerical resemblance.

Suppose, separately, that this selected section is differentiable in a real parameter direction v_par=(dot t,dot u,dot chi). The explicit incident derivative before dot c_sec is

    f0=dot t(p-q0)+(1-t)(partial_u q0 dot u+i q0 dot chi)
         +sum_j c_sec,j(partial_u Q_j dot u+i Q_j dot chi).

Here partial_u Q_j=Q_j/zeta is an explicit complex-valued entire field multiplied by the REAL dot u; it does not grant a complex control. Differentiating the complete two-wall zero and solving its unique high rows gives exactly

    C_S(f0)+K_Q D c_sec[v_par]=0.                     (C2)

Thus D c_sec=-K_Q^(-1)C_S(f0), with the full high-row solution inside each column. Parameter derivatives of projections, profiles, or row normalization multiply the original zero residual and do not add a term to this first derivative equation. Derivatives of Q_j multiplied by nonzero c_sec must remain.

At c_sec=0 and t>0 set d=c_sec/t. Then

    t K_Q Dd[v_par]=-C_S(dot t(p-q0)
                          +(1-t)(partial_u q0 dot u+i q0 dot chi)). (C3)

This is the precise bridge to the C104 compatibility core. Neither c_sec nor d equals C104's C_S. Equation (C3) becomes a physical branch tangent only when the selected map's differentiability and the actual zero branch have been proved. K_Q being invertible permits augmented incidence corrections; it does not solve the u/chi zero-control problem.

## Weighted constant, actual area, and outgoing reconstruction

At a complete zero state write e^(-i chi)U=U_R+zeta U_I with real shell solutions. Green against U_R,U_I gives

    integral_B b_R e_S(f)dS=integral_B b_R A_S h dS=0.

If A_S h-e_S(f)=C0+C1 P1,S+C2 P2,S, then

    omega_j=integral_B b_R Pj,S dS / integral_B b_R dS,
    C0=-omega_1 C1-omega_2 C2.

The nonzero denominator is inherited from the actual local normal/flux margin. Outer real recovery consequently gives the whole function identity

    M f+L_S(h,k)=sum_j Cj psi_j,S,
    L_S(h,k)=-E(e^(i chi)a_S h)+e^(i chi)b_S k,
    psi_j,S=-e^(i chi)zeta/c0 (Pj,S-omega_j).          (C4)

This uses actual normals, both complete walls, and every angular mode. The outgoing Eulerian correction is exactly

    dot w=P_A[-f_A-partial_nuA U h].                 (C5)

Its full exterior field, including fixed-sphere Cauchy data and all far-field modes, comes from the same physical inverse. Total dot U=f+dot w is not called outgoing.

## Center, plane normalization, and source motion

For the uncentered inner material let z be its true axial volume barycenter. Translate coordinates by -z e3 and multiply the field by exp(-iz). Then p remains coefficient-one, q_z=exp(-iz)q0(x+ze3), Q_j,z=exp(-iz)Q_j(x+ze3), and I_z=(1-t)q_z+t p+sum c_sec,j Q_j,z.

At the centered state, set tau_i=e3.nu_i. A pre-centering real speed pair (h,k) has

    s=|A|^(-1) integral_A x3 h dS,
    X_A=h-s tau_A, X_B=k-s tau_B, ell(X_A)=0.

The divergence theorem gives ell(tau_A)=1. With D=partial_3-i,

    L_S(tau_A,tau_B)=M(D I_z)
      =(1-t)M(Dq_z)+sum c_sec,j M(DQ_j,z).            (C6)

Hence (C4) is

    M(f0+sum dot c_sec,j Q_j,z+s D I_z)+L_S(X_A,X_B)
       =sum Cj psi_j,S.                              (C7)

On a zero-control branch the sum with c_sec and dot c_sec vanishes, but s(1-t)Dq_z remains. One may use (h,k) with f0 or (X_A,X_B) with f0+s D I_z; adding s twice is wrong. The source-center response has zero core because its complete response is -tau, yet its physical coordinate cost is not zero.

## First nonautomatic calculation and scope

The first open arrow is a quantitative C2/C1 parameter estimate for the COMPLETE selected iteration on a fixed retained spatial width. The scalar superexponential real residual bound alone is insufficient. Conditional identities (C1)-(C7) cannot establish that regularity, a simple root, a branch, an upper nonlinear budget, or an enlarged region. C104's positive lower cost does not supply an upper estimate.

Sources read directly: C095 central.tex; infinite_inverse.tex (an:matrix through an:controls); analytic_foundations.tex (actual inverse, real projection, complex-Q and iteration); ERRATUM_1364.md; newly staged editorial_scope.tex; C104 STATEMENT and PROOF section6; C102 B SOURCE_SPECIFIC_LOCAL_ESTIMATE and SOURCE_LAMBDA_CLOSURE_TEST. No verdict is used as a premise. No new numerical computation, certificate replay, public proof upload, or service request.

Reproduction: substitute the displayed definitions, solve the same normalized whole high-row equation, apply the two real Green identities, and differentiate the actual incident and barycenter formulas. All assertions here are exact symbolic identities under the written inverse and differentiability hypotheses.

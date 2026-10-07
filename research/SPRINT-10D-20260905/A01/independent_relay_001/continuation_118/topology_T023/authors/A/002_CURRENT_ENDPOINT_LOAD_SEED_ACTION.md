# A002 — complete current endpoint load, exact seed action, and physical defect

AUTHOR_RESEARCH. Same actual S_b, t=t_b=tau_old/4, fixed lambda, actual including-c U. This is a bounded trial construction, not a new state, new inverse domain, review, or acceptance. It is distinct from the lead's two-wall pointwise phase division: no inner normal reciprocal is used, and the inner response is nonlocal.

## 1. Source-specific input and conventions

Use unphased physical a,b and phase-normalized a~=e^(-i chi)a,b~=e^(-i chi)b. Let R,S,J_b,c0,b_R be exactly the shared current real projection; c0=v alpha/gamma. Define

    F=R_*/t^2=(-r_B+E r_A)/t^2,
    rbar=F-LW,
    g(F)=c0 J_b(e^(-i chi)F),
    A_b h=c0 J_b E(a~ h),
    G_b,j=c0 J_b(e^(-i chi)M Q_j).

The original full response convention is L X+R-Gamma k=0. Hence its reduced equations have PLUS control columns:

    A_b h + sum_j G_b,j k_j = g(R).

This is d=-k relative to C105's A_b h-sum G_b,j d_j convention. Both columns remain actual, including their full high parts.

Let N_b divide physical row n+3 by the current D_n(Q_b,u). Retain low rows 1,2. Set

    T_b=N_b P_ge3 A_b,  Llow_b=P_12 A_b,
    V_b=[N_b P_ge3 G_b,1, N_b P_ge3 G_b,2],
    Qlow_b=[P_12 G_b,1, P_12 G_b,2],
    mathcalT_b=[[T_b,V_b],[Llow_b,Qlow_b]],
    f_b=(N_b P_ge3 g(F),P_12 g(F)).

Qlow is a matrix, not the modulus or the incident functions. All vectors are in the matched old A_sigma^(1/4) Hilbert space plus R^2; sigma=H-log(1/Q_b)>0. No arbitrary trace is granted a physical inverse.

## 2. Explicit exact seed action as the trial

Let T_0,Llow_0 be the FULL seed matrices at the SAME real u, expressed on the same identified weighted sequence space. The plus-control seed block is

    mathcalT_0=[[T_0,0],[Llow_0,Id]].

Its explicit action on the actual current f_b=(v_f,q_f) is

    z_A=T_0^(-1) v_f,
    kappa=q_f-Llow_0 z_A.                              (A2.1)

This is an old SEED inverse applied to current reduced coordinates; it is not X_b(rbar) in disguise and is not a seed physical inverse on an arbitrary current physical residual. Its exact analytic definition can be taken from the C095 preconditioned series

    T_0^(-1)v_f = sum_(m>=0)(Id-P T_0)^m P v_f,

with P=diag(R_certificate,Id), the original exact rational finite head, ALL remaining rows/columns, and the old normalization. The old unweighted contraction establishes coefficientwise/ell-infinity convergence; the separately read Hilbert-completion proof establishes that the same solution is in the required A_sigma^(1/4). It does NOT transfer the ell-infinity inverse bound 8 or the unweighted contraction factor into a weighted Hilbert error bound. The series is not numerically truncated here.

Recover the outer real speed using CURRENT data:

    z_B=-R{e^(-i chi)[F-Gamma_b kappa-E_b(a z_A)]}/b_R.    (A2.2)

The paid outer b_R reciprocal is used; no reciprocal of a_R, a, or b is needed. Generally z_B has infinitely many modes even if an inner approximation were finite. Set

    yhat=(W+(z_A,z_B),kappa).

Before ANY norm estimate,

    (-W+vhat,khat)=((z_A,z_B),kappa).                    (A2.3)

## 3. Actual complete Eulerian field and source

The exact raw trial defect is

    e=B_b yhat+rbar=F+L_b(z_A,z_B)-Gamma_b kappa
      =M_b(q0/t^2-kappa.Q)+L_b(z-h^rho/t^2).             (A2.4)

Thus it has the explicitly reconstructed actual field

    f_trial=q0/t^2-kappa.Q,
    H_trial=z-h^rho/t^2,
    Psi=f_trial+P_A[-f_trial|A-a H_trial,A].             (A2.5)

On A, Psi=-a H_trial,A; on B its material trace plus b H_trial,B is exactly e. Only Psi-f_trial is outgoing. Its full enclosing-sphere condition is (partial_r-Lambda_out)Psi=(partial_r-Lambda_out)f_trial. Every evaluation uses A's actual complete fluid, and B is strictly inside that fluid. Formula (A2.5) is used for provenance; numerically subtracting two t^-2 terms would be a poor way of estimating e. Bounds below use the stable endpoint expression F instead.

## 4. Entire high/low defect and weighted constant

Write d_b=(eta,xi)=f_b-mathcalT_b(z_A,kappa). Because (A2.1) solves the full seed equations,

    eta=(T_0-T_b)z_A - V_b kappa,
    xi=(Llow_0-Llow_b)z_A+(Id-Qlow_b)kappa.              (A2.6)

In particular BOTH current high columns V_b kappa remain. At the current geometry neither term is replaced by its seed value.

Set, in the current transported Legendre coordinate,

    phi_nc=sum_(n>=0) D_n(Q_b,u) eta_n P_(n+3)
                  +xi_1 P1+xi_2 P2,
    beta_b=int_B b_R dS,
    phi=phi_nc-[int_B b_R phi_nc dS]/beta_b.             (A2.7)

Then the WHOLE physical defect is

    e=e^(i chi) zeta phi/c0.                            (A2.8)

Proof: (A2.2) gives R(e^-i chi e)=0 and c0 J_b(e^-i chi e)=phi. Formula (A2.6) supplies every nonconstant coefficient. Green's identity applied to (A2.4), a genuine source-minus-real-tangent combination, gives int b_R phi=0 and hence the missing constant in (A2.7). This is not an arbitrary-physical-trace surjectivity claim. For a nonzero high defect, the constant is NOT merely -omega_1 xi_1-omega_2 xi_2: the weighted integral of the ENTIRE high tail is present.

## 5. First actual estimate to test

With matched weak norms let M_0=||mathcalT_0^-1|| on this Hilbert space and eps_b be the WHOLE old strong geometry/modulus/paired-source distance. C105 U1 gives ||mathcalT_b-mathcalT_0||<=C_op eps_b. Therefore

    ||(z_A,kappa)||<=M_0 ||f_b||,
    ||d_b||<=C_op eps_b M_0 ||f_b||.                    (A2.9)

Let C_rest,b be the norm of the explicit reconstruction (A2.7)--(A2.8), including beta_b^-1, actual b_R area density, the full diagonal unnormalizer, and zeta/c0. Then

    ||e||_(H,1/4)<=C_rest,b C_op eps_b M_0 ||f_b||.      (A2.10)

This is an all-mode defect, not the residual of a finite matrix. Current outer recovery and meridian recovery remain to be estimated. The source-specific endpoint substitution and comparison with the strongest C117 bound are the next test. Merely quoting (A2.9) would be the old complete perturbation theorem, not a new useful response certificate.

## Dependencies and scope

Full used proof scopes read: C095 infinite_inverse including complete-tail, linfty-inverse, hilbert-inverse and controls; C095 analytic_foundations normal-bounds through complex-Q; C105 III.1--7, IV.1--3, V, VII, IX.7--8; A002 complete response. C117 A009/A010 were checked directly for the distinction between full shape response and finite control pairing. No verdict is used as a premise. Finite certificate bytes defining R remain an imported old premise until bound in the source ledger; no claim of rerunning that certificate is made.

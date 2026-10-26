# Focused check: transported housing subtraction and the actual observed load

AUTHOR/UNVERIFIED, max, 2026-10-26. This is the focused mathematical continuation requested in TASK.md, not a review or a fact. The conclusion remains NO_NEW_CARRYING_ESTIMATE. The calculation recovers a genuine aperture-support gain for the background under a stated complementary-inverse hypothesis; it does not pay the complete paired increment at the frozen amplitude. All equalities and conditional estimates used below are derived here. The source statements inspected for comparison are recorded in section 7.

## 1. Complete normal-stress pairing

Keep the same actual inner bodies E_lambda=Xi_lambda(E1), original outer comparison bodies B_lambda, fixed physical reference B_a, unit incident plane, and complete Y observation. Write mathcalB_lambda for the inner pulled bilinear form, D_lambda=mathcalB_lambda-mathcalB_0, and O for outgoing observation from the unchanged sphere. The symbol B_lambda always denotes a material body. Write W_mac for ambient velocity and mathscrW for the three-moment nullspace. No physical coefficient is deleted.

The full weak problem and its transpose have solutions u_lambda and z_lambda,zeta with

    mathcalB_lambda(u_lambda,t)=L_p(t),
    mathcalB_lambda(t,z_lambda,zeta)=zeta(Ot).

Here t has zero trace on every material wall and zeta ranges over the complex continuous dual Y*, with norm at most one. In current physical coordinates both fields are homogeneous on the collar support; the adjoint load acts through the unchanged outer sphere. The strain-divergence calculation in the complete proof therefore gives

    zeta(d_lambda F_lambda)
      = integral_(partial E_lambda) a_lambda q_E_lambda q_z_lambda,zeta dS
        - zeta(V_lambda),                              (FS1)
    a_lambda=W_mac . nu_E_lambda.

The sign follows also from d_lambda u_lambda=-mathcalB_lambda^(-1)mathcalB'_lambda u_lambda and F_lambda=Obs(U_B_lambda-U_E_lambda). The material normal points into fluid. All housing, moved lips, transition walls and full adjoint modes are in (FS1). The normal-stress cancellation has already occurred; a tangential transport artifact is not estimated as a new physical load.

No norm of three lift conormals can replace the supremum over zeta in (FS1). The sufficient response estimate would be

    sup_(||zeta||<=1) |integral_0^a [the right side of (FS1)] d_lambda| <= S/48.

Taking the integral of the supremum is a stronger sufficient estimate. Neither is established here. The question is whether actual housing subtraction supplies a favorable bound for this pairing.

## 2. Exact aperture residual on the transported undrilled housing

Let C^H_0 be the original solid undrilled housing C_delta and let C^H_lambda=Xi_lambda(C^H_0). Its full boundary Gamma^H_lambda includes imaginary caps across the mouths. Put

    A_lambda=Gamma^H_lambda intersect G_E_lambda,
    U^H_lambda=U_(C^H_lambda),
    V^H_lambda=U^H_lambda outside C^H_lambda, and 0 inside it.

The rounded source lies inside C^H_0: the defining mollified minimum satisfies m_epsilon<=G_C, so material positivity implies G_C>0, and the original control map is the identity near the housing. Ambient transport preserves this containment. Consequently A_lambda=Xi_lambda(A_0). It contains the complete aperture intersections, including the rounded fringe; no ideal flat disk is substituted. The zero extension V^H_lambda is H1 on the truncated complete inner fluid because U^H_lambda has zero housing trace. It vanishes on the fixed physical moment supports, which are strictly inside C^H_lambda, and hence has zero moments.

Use the physical bilinear form on the current inner fluid for this paragraph. Integration by parts over the complete exterior of C^H_lambda gives

    mathcalB^phys_lambda(V^H_lambda,t)
       = L_p(t)-mathfrak r_lambda(t),
    mathfrak r_lambda(t)
       = integral_(A_lambda) q^H_lambda t dS,
    q^H_lambda=partial_(nu_H_lambda) U^H_lambda.        (FS2)

The minus sign is the exterior-domain inner normal -nu_H_lambda. On Gamma^H_lambda outside A_lambda the test trace is zero. Equation (FS2), with its physical surface measure, is an exact aperture-supported residual for the full plane-loaded field. It does restore the support feature of BE009 (5.4). It is not a claim that the Eulerian collar derivative itself has only aperture wall data.

After pullback, all domains and A_0 are fixed and

    mathfrak r_lambda(t)
       = integral_(A_0) [q^H_lambda composed Xi_lambda] J^H_S,lambda t dS,
    J^H_S,lambda=|cof(DXi_lambda) nu_H_0|.             (FS3)

Here and below the pulled notation includes this Jacobian. Put s_lambda=u_lambda-V^H_lambda in reference coordinates. Full invertibility, without a complement assumption, gives

    mathcalB_lambda s_lambda=mathfrak r_lambda,
    s_lambda=mathcalB_lambda^(-1)mathfrak r_lambda.    (FS4)

The field s_lambda is outgoing outside the housing, and is the complete cavity/channel/mouth correction inside. It is not a three-mode surrogate.

## 3. What the aperture gain really bounds

Suppose on an explicitly specified interval I containing zero the restriction of mathcalB_lambda to mathscrW has inverse T_lambda. Let M_lambda be its physical H1-dual-to-H1 norm. Let K_tr,lambda be the norm of the ambient H1-to-L4 trace on the complete smooth Gamma^H_lambda, for functions extended by zero across the material, and let K_P,lambda be the L1(Gamma^H_lambda)-to-Y norm of the separated outgoing Poisson observation for the undrilled housing. These are defined norms, not paid bounds for I=[0,a]. Geometry supplies the trace comparison under Xi; it supplies no quantitative resonance inverse or calibrated Poisson comparison.

Set Aarea_lambda=area(A_lambda) and Q_H,lambda=||q^H_lambda||_L-infinity. Holder's inequality and the ambient trace give

    ||mathfrak r_lambda||_(mathscrW')
       <= Q_H,lambda K_tr,lambda Aarea_lambda^(3/4).   (FS5)

The exact area transport implies Aarea_lambda<=J_S,max,lambda Aarea_0. The original aperture-area estimate Aarea_0<=C_A h^2 includes physical k scaling in C_A and the entire rounded fringe. Thus (FS5) retains the h^(3/2) gain, with all transported constants explicit as named norms.

The complementary background is v_lambda=T_lambda L_p. Since V^H_lambda has zero moments, (FS2) implies

    e^bg_lambda=v_lambda-V^H_lambda=T_lambda mathfrak r_lambda.

On Gamma^H_lambda this field has trace supported in A_lambda. Outside C^H_lambda it solves the outgoing homogeneous Helmholtz equation: its possible moment forcing is supported strictly inside the housing. A second trace/Holder estimate and the complete Poisson formula therefore give

    ||e^bg_lambda||_H1
       <= M_lambda Q_H,lambda K_tr,lambda Aarea_lambda^(3/4),
    ||Obs e^bg_lambda||_Y
       <= K_P,lambda M_lambda Q_H,lambda
                         K_tr,lambda^2 Aarea_lambda^(3/2).  (FS6)

This derives the source's h^(3/2) times h^(3/2) mechanism on each transported geometry where the stated inverse exists. It neither charges C epsilon/h nor assumes that this inverse continues to a. If the right side is denoted C_bg,lambda h^3, an actual increment can be bounded by (C_bg,lambda+C_bg,0)h^3; consumption at a still requires proving those constants and that their price fits the frozen error allowance.

A direct continuation attempt uses the original inverse norm M_0 and the pulled form difference on mathscrW. If

    M_0 ||D_lambda|_(mathscrW x mathscrW)|| < 1,

the Neumann series gives M_lambda in reference H1 norms at most

    M_0/[1-M_0||D_lambda|_(mathscrW x mathscrW)||].     (FS7)

Physical norm conversions use the exact flow Jacobians. The elementary bound
||D_lambda||<=C(k) max(||C_lambda-I||_infinity,||j_lambda-1||_infinity)
does not have the old weight's 1/h factor. It also has not been checked against the fixed M_0 over [0,a]. The old compact-box theorem holds for unchanged housing/routes and its six cavity controls; it does not assert (FS7) on this new path. A new compactness argument could produce a smaller h threshold depending on the collar family, but a new uncalibrated threshold cannot certify the already frozen h. These statements locate the range issue; they do not show (FS7) fails numerically or that another continuation cannot work.

## 4. Complete resonant and adjoint terms survive the subtraction

On I use the exact complete lifts w_lambda,i and matrix Z_lambda. Since V^H_lambda belongs to mathscrW and the lifts are mathcalB-orthogonal to it, symmetry and (FS2) imply the additional exact identity

    b_lambda,i=L_p(w_lambda,i)
       =mathfrak r_lambda(w_lambda,i).

Let tau_lambda,i be the complete housing trace of w_lambda,i, and let P^Y_lambda be the above physical Poisson observation. The full correction is

    s_lambda=T_lambda mathfrak r_lambda
                   +w_lambda Z_lambda^(-1)b_lambda,
    J_lambda=O s_lambda
       =P^Y_lambda[Tr e^bg_lambda+tau_lambda Z_lambda^(-1)b_lambda],
    b_lambda,i=integral_(A_lambda) q^H_lambda tau_lambda,i dS.       (FS8)

This keeps the actual linked load, all three physical coefficients, the complete reflected modes in tau, every mouth and the background. Define G_lambda=Obs(U_B_lambda-U^H_lambda). The paired observation obeys exactly

    F_lambda=G_lambda-J_lambda,
    F_lambda-F_0=(G_lambda-G_0)-(J_lambda-J_0).         (FS9)

The initial cancellation F_0=epsilon_1 is preserved. In particular, the housing subtraction has not granted a new independent port load or dropped the non-aperture comparison G_lambda-G_0.

The support gain in (FS5) does not itself make the resonant output small. Even granting, solely to test the proposed inference, the old-type bounds

    ||tau_lambda/t_h||_(C^3 to L1) <= C_tau,
    ||Zhat_lambda^(-1)|| <= 1/(k g),

one obtains |b_lambda|<=Q_H,lambda C_tau t_h and

    ||P^Y_lambda tau_lambda Z_lambda^(-1)b_lambda||_Y
       <= K_P,lambda C_tau^2 Q_H,lambda/(k g).        (FS10)

All factors t_h cancel. The estimate is of order one in this normalization; it controls neither the paired increment (FS9) nor S/48. This is a stress test of the *inference* from aperture support, not a scalar model of the scattering field and not a counterexample at the frozen member. It leaves possible correlated cancellations open. The actual continuation of the assumed normalized trace/Gram estimates is itself unpaid.

There is a full observed version that requires no complement. By the transpose equation and (FS4),

    zeta(J_lambda)=mathfrak r_lambda(z_lambda,zeta).

Consequently the precise unpaid composed norm after housing subtraction is

    sup_(||zeta||_(Y*)<=1)
      | zeta(G_a-G_0)
        -mathfrak r_a(z_a,zeta)+mathfrak r_0(z_0,zeta) | <= S/48. (FS11)

The dual field depends on the full current resonator. A small aperture functional in unweighted H1 dual does not bound its action on that field without a compatible adjoint/cell estimate. Formula (FS6) handles only its complementary contribution. The old Poisson operator is for Gamma^H_0; estimates comparing P^Y_lambda, q^H_lambda and the outer response V_lambda on the whole frozen interval have not been supplied by the source transfer theorem.

## 5. Differentiating the aperture representation: the exact load to estimate

The full operators and the undrilled-housing field are smooth at fixed positive h. In a fixed pullback the zero extension V^H_lambda is differentiable in H1: its zero housing trace holds for all parameters and its exterior Dirichlet domain is fixed. Differentiating (FS3) gives the true moved-aperture derivative

    dot(mathfrak r)_lambda(t)
      = integral_(A_0) J^H_S,lambda
        [(partial^bullet q^H_lambda)
          +(div_(Gamma^H_lambda) W_mac) q^H_lambda]
          composed Xi_lambda t dS.                   (FS12)

partial^bullet denotes the material derivative of the actual housing conormal, including the changing normal and field. All physical surface factors are retained. This derivative is supported on A_0. Its dual norm is bounded as in (FS5) using the L-infinity norm of the bracket in (FS12). The needed quantitative bound for that bracket is an additional actual housing-field price, not a transported prescribed q value.

Differentiating (FS4) before any separate norm estimate gives

    dot(s)_lambda=mathcalB_lambda^(-1)mathfrak f_lambda,
    mathfrak f_lambda=dot(mathfrak r)_lambda
                         -mathcalB'_lambda s_lambda,
    zeta(dot(J)_lambda)=dot(mathfrak r)_lambda(z_lambda,zeta)
                         -mathcalB'_lambda(s_lambda,z_lambda,zeta). (FS13)

The second term has the actual complete collar coefficients and acts on s_lambda, including its physically loaded resonant part. It is not supported only on the caps. Unlike u_lambda, s_lambda has an interface source on those caps, so applying a homogeneous stress identity to s_lambda across them would omit the interface terms. Equations (FS12)-(FS13) keep those terms without making that omission. Recombining the housing and outer variations returns (FS1), including its nonzero full normal wall load.

For example the direct unweighted estimate is

    |mathcalB'_lambda(s_lambda,z_lambda,zeta)|
      <= [||C'_lambda||_infinity+k^2||j'_lambda||_infinity]
                             ||s_lambda||_H1 ||z_lambda,zeta||_H1. (FS14)

This has no almost-critical-weight absorption factor, but a complete resonant inverse price remains in both fields. Neither (FS6) nor the source's limiting-cell inverse bounds this product or its correlated difference with dot(G). This is the second direct attempt, after the finite subtraction estimate (FS6)-(FS11); it does not repackage an unproved small quantity as a constant.

The exact sufficient integrated estimate in this representation is

    sup_(||zeta||<=1) |integral_0^a
       [zeta(dot(G)_lambda)-dot(mathfrak r)_lambda(z_lambda,zeta)
                +mathcalB'_lambda(s_lambda,z_lambda,zeta)] d_lambda|
       <= S/48.                                     (FS15)

Uniform control of the norm of the bracket by v_0/(48b) would suffice because a=bS/v_0. No unnecessarily stronger O(S) derivative requirement is imposed.

## 6. Why the forced cell and receiver inputs do not yet close (FS15)

BE009's limiting trace energy is

    ||varphi||_E^2=sum_j sqrt(lambda_j)|<varphi,psi_j>|^2
      +integral_(R^2) |xi| |Fourier(E_0 varphi)(xi)|^2 d_xi.

D_0+Lambda_H has quadratic form exactly this norm squared. Hence its limiting-cell solution for a forcing ell in E' satisfies ||varphi||_E<=||ell||_E'. This follows by testing with conjugate(varphi); the positive energy controls both terms, including all transverse and reflected modes. This is a useful forced inverse, with a precisely specified domain and codomain.

It does not estimate the E' norm induced by mathfrak f_lambda in (FS13). For clarity, under isotropic physical scaling x=x_p+rho_p t and field scaling u=A_p U, three-dimensional gradient energy is A_p rho_p times the corresponding scaled bilinear energy when the test value is unscaled. Thus an actual physical forcing ell_phys induces the normalized functional

    varphi -> (A_p rho_p)^(-1)
        ell_phys[the complete physical rescaling of an extension of varphi].

Localization also retains every cut trace/conormal term from Green's identity; in a straight circular segment these are the full H^(1/2)/H^(-1/2) modal sequence pairings, with the physical area factors. For the transported cells the actual metric, rounded geometry and changed trace chart also enter. Their discrepancy from the limiting disk/half-space form is an additional operator acting on the actual cell trace. No uniform bound for this induced E' functional, for the discrepancy, or for their coupling to the observation adjoint has been proved at the frozen h. Choosing a different amplitude A_p changes both this input norm and the reconstruction of the physical output; it cannot remove a price from the composed map.

The BE009 receiver estimate (6.2) is proved for homogeneous outgoing receiver solutions with zero material trace and arbitrary admissible cut traces. The material derivative in (FS13) is forced. The Eulerian derivative has nonzero wall data -(W_mac.nu)q_E. Lifting those data creates exactly another priced forcing. In the source proof the weak limit solves the homogeneous exterior equation, which is used to make it zero; an uncontrolled normalized residual or nonzero wall trace defeats that step. The weighted test then has the additional actual functional evaluated on e^(2psi) conjugate(u). Its needed norm is the dual of that weighted energy, together with any cut data, and is not supplied by (FS5) for the surviving term mathcalB'_lambda s_lambda.

The source's relative Wronskian also estimates a comparison-function residual against a controlled homogeneous solution. It does not estimate the new actual-force/comparison-function pairing. The complete mouth identification uses vanishing rescaled lift forcing and vanishing incoming high tail. Neither conclusion has been established for mathfrak f_lambda or its adjoint. These are the exact places a new forced-cell/receiver argument is required. Merely observing that the limiting cell accepts every E' functional does not show that the present functional has a useful norm.

No counterexample to the actual desired collar bound is produced. The broad shortcut “aperture support alone pays the complete response” fails as an implication of the inspected inequalities: (FS10) retains an order-one price and (FS13) has the additional collar term. This is insufficient information, not a physical lower bound. The possible success of a correlated forced estimate remains open.

## 7. Scope, source comparison and handoff

The attempt has done more than restate the old inverse: it has constructed the actual moving-housing subtraction, kept its exact physical residual and dual norm, reproduced the two aperture factors for the complementary field, exposed the exact aperture identity for the linked three-component load, and differentiated the complete correction with all moved-cap terms. The next unpaid quantity is (FS11), equivalently (FS15), on a certified interval reaching useful amplitude. In the earlier full pulled notation it is precisely

    ||O mathcalB_a^(-1)D_a u_0-Q||_Y <= S/48.

It requires quantitative complement/range, actual tube/cell/receiver and observation-adjoint control, and the undrilled-housing-versus-outer response comparison. No scalar weight search, extra control, parameter change, new endpoint, half-block, or endpoint reentry is supplied. The proposed phase-D outcome remains NO_NEW_CARRYING_ESTIMATE; it does not assert physical impossibility or an unavoidable C epsilon/h loss.

Direct source comparison in this round used W7-local BE009 lines 505-1013, especially the uniform complementary inverse (575-607), full linked load and aperture background (645-706), homogeneous receiver proof and full weighted/relative transmission (710-892), and limiting-cell inverse/identification (896-1013). AFFC lines 763-903 were reread for the exact fixed-housing, fixed-route compact-box range; its original full inverse prices in section 8 retain their original scope. The expanded geometry/source-support ranges delegated to max2 are retained separately in the final dependency and reading ledgers. No arXiv theorem or external-interface paper is used as a mathematical premise. The forced-source and architecture audits were advice; the mathematical attempt and limitations above are the author's responsibility.

No fact_submit or review was called. All additions are internal to the one candidate proof awaiting main's frozen single-review release.

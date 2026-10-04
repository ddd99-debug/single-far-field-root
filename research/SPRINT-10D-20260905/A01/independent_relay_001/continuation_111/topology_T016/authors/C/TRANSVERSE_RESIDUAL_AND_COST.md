# Actual nonlinear residual and complete physical cost interface

AUTHOR C, C111/T016. Corrected packet002/repair007 throughout. This is a scoped interface and failure boundary, not a newly executed zero-control correction.

## 1. A genuine physical residual class

In the old small meridian neighborhood, take REAL (Phi,Q,t,u,chi) with complete strictly nested walls Ahat,Bhat, actual embeddings X_Q,X_1, and source

    Ihat=(1-t)q0(u,chi)+t p, p=exp(i x3).

There are no Q_j controls in this residual class. Solve the ACTUAL whole exterior inner problem

    what=P_Ahat[-Ihat|Ahat], Uhat=Ihat+what.

Its outer defect is the entire trace Uhat|Bhat in the physical exterior of Ahat. Recover z=barycenter_3(Ahat), center both bodies by -z e3, and set

    U(x)=exp(-iz)Uhat(x+z e3),
    I(x)=(1-t)q_z(x)+t p(x), q_z=exp(-iz)q0(x+z e3).

The phase-normalized complete residual is F=e^(-i chi)U|B. This defines its class as an image of actual geometry/source/forward data, not as arbitrary freely prescribed complex angular coefficients. The actual normal b=e^(-i chi)partial_nuB U belongs to the same state.

C095 an:variational, an:propagation, an:complex-Q and C105 Parts III-V prove analyticity into fixed smaller angular spaces for this local map: Phi has twelve controlled annular derivatives; H-log(1/Q)>sigma_min>0; log Q and the normal multipliers have their actual margins; both pole divided differences are removed; the source compact has strict margin. The outgoing field is solved in a fixed pulled-back truncated exterior with the WHOLE outgoing outer-sphere DtN, then recovered on the complete exterior. These are old local-domain facts, not a global fixed-lens assertion.

F=0 is exactly two complete zero walls, because the inner value is zero by the actual forward solve. The restriction of U to the exterior of B has the same entire incidence and an outgoing remainder; exterior uniqueness identifies it with B's solution. Thus the two full complex auxiliary far fields agree. No opponent's solid is used, and only the scattered remainder is outgoing. Small real C2 chart bounds, positive radii and strict nesting preserve the ball-like materials, their connected full boundaries and connected exteriors. For t<1 these are still auxiliary-source conditions, not the original-p endpoint.

## 2. Weighted constant is a physical compatibility identity

Use Rf=Re f-(u/v)Im f, Sf=Im f/v,

    b_R=Rb, b_I=Sb, J_b f=Sf-(b_I/b_R)Rf,
    c0=v alpha/gamma, e(F)=c0 J_b F.

Only b_R is inverted, on its proven full complex domain. Direct algebra gives

    b_R e(F)=-(alpha/gamma) Im(conjugate(F)b).

Green's identity in the ACTUAL shell, whose inner value trace is zero, yields

    integral_B b_R e(F) dS=0.                     (R1)

The area is the true pulled-back density r² M_r sqrt(J_r), evaluated at the current wall, not dOmega. This is a necessary constraint on genuine residuals. It is not source-rank nondegeneracy.

At a complete zero state, define the actual full scalar wall operator A_S h=c0 J_b E(a h), with phase-normal inner a, full transfer E and actual high normalizer N_Q. The frozen weighted relation also gives integral b_R A_S h=0. If the high residual is zero, then

    A_S h-e(F)=C0+C1 P1,S+C2 P2,S,
    C0=-omega1 C1-omega2 C2,
    omegaj=integral_B b_R Pj,S dS/integral_B b_R dS.       (R2)

Both low rows and the constant are therefore restored using the actual transported profiles and nonzero actual denominator. The spherical identity 'row0=0' is not used on moving walls.

At a nonzero residual the derivative of (R1) contains, in addition to the delta-F term, the actual variations of b and dS multiplied by F. Dropping them is not a nonlinear correction. The old valid update instead leaves Fnew=zeta c_*+R2 and applies the EXACT updated flux to bound c_* by the complete Taylor remainder. Its coefficient stays separated from zero only on the proved local neighborhood. It uses the actual new field and surface; it is not a frozen-mean assertion.

## 3. Full linear residual response at an actual zero

Let F be a boundary defect in the tangent physical residual class at an actual zero state. Let B_S=N_Q P_high A_S be the full high inverse. Put

    H_F=B_S^-1 N_Q P_high e(F),
    C_F=P12(A_S H_F-e(F)).

For real source-parameter rates delta lambda=(delta u,delta chi) at fixed t, before centering,

    f_lambda=(1-t)(q0,u delta u+i q0 delta chi).

Use the source variations transformed to the current centered frame after recovery below. Denote their two high responses H_lambda and full core matrix A_lambda. Then the entire first-order equation

    F+L(h,k)+M f_lambda=0

has high solution h=H_F+H_lambda delta lambda and the actual low condition

    C_F+A_lambda delta lambda=0,
    A_lambda=-t K_Q D_lambda d                      (R3)

on a c_sec=0 point of the old analytic section. K_Q is the actual full response to the diagnostic profiles; using it in this identity does not add those profiles to the physical source. The correct outer real speed is recovered by R/b_R from the complete total trace. Formula (R2) restores the constant.

If D_lambda d is actually invertible, (R3) gives

    delta lambda=t^-1 (D_lambda d)^-1 K_Q^-1 C_F.      (R4)

The factor t^-1 is unavoidable for the raw core. The high residual has not disappeared merely because this two-dimensional formula is written.

On the SAME old analytic section and fixed paid widths, H_lambda=O(t): at t=0 the geometry is independent of lambda and the actual seed mismatches of q0,u and i q0 are zero; analytic division by t gives this estimate for the full high response and outer recovery. This argument does not supply it for an arbitrary new state outside that section. Thus conditional local linear bounds have the form

    ||(h,k)|| <= C[||F||_actual_output + t|delta lambda|],
    ||delta geometry||_(12,H-3delta)
          <= C delta^-15 [||F||_actual_output+t|delta lambda|].  (R5)

The first term is the direct high-mode response and its constant/low bookkeeping; it cannot be replaced by a low scalar residual. The operator norm here is the actual analytic weighted norm from the separately proved Hilbert completion and deformed inverse, not a silent ell2 reinterpretation of the seed l-infinity dual certificate.

## 4. Correct center, source, means and second-order loads

On current CENTERED A, barycenter zero,

    s=ell_c(h)=Vol(A)^-1 integral_boundaryA x3 h dS,
    X_A=h-s tau_A, X_B=k-s tau_B, z_dot=s,
    tau_i=e3.nu_i.

The expression (y3-z) belongs only to the UNcentered Ahat. Its use on centered A would leave z V'(h)/V, even though both erroneous and correct rows take value1 on tau_A. Repair007 supplies the actual identity

    L(tau_A,tau_B)=M(DI), D=partial3-i, DI=(1-t)Dq_z.

Hence the physical incident derivative is exactly

    f_true=t_dot(p-q_z)+(1-t)
       [q_z,u u_dot+i q_z chi_dot+z_dot Dq_z].        (R6)

The center term is recovered ONCE, not a free source column. If a high kernel is present outside the invertible local setting, the full kernel-coordinate transformation in repair007 is required; no core-null shortcut across a changing kernel is assumed here.

The two Laurent means survive normal recovery. With A_n,B_n from h/(Q sqrt J_Q), k/sqrt J_1, respectively,

    Qdot=Q(A0-B0), f0=B0,
    f_n=2(B_n-Q^n A_n)/(1-Q^(2n)),
    f_-n=2(Q^n A_n-Q^(2n)B_n)/(1-Q^(2n)), Xi=w Phi' f.

Subtracting s translation subtracts the same translation mean from A0,B0 and leaves Qdot unchanged. All coefficients, both poles, normal/area multipliers and source centering remain. At second order the centered normal graph must satisfy

    integral_boundaryA [x3 j+(nu3+H x3)X²]dS=0.

Under translation of an uncentered normal graph, its centered acceleration is

    j=jhat-z''tau+2z' Ttan.grad_surface eta-(z')² II(Ttan,Ttan).

The field and source carry the full z'', (z')²D² and mixed 2z'D first-variation terms. The physical two-wall quadratic forcing includes BOTH R_B and -E R_A, where R_i=2h_i partial_nu_i W-H_i partial_nu_i U h_i² in the applicable base normal chart, plus actual incident accelerations and tangential transport. Cancelling the known arc's acceleration does not solve an arbitrary transverse forcing.

## 5. Nonlinear cost boundary

Repair007 gives, at an actual fixed state,

    |s|<=C_ell ||h||,
    ||X_A||<=(1+C_ell||tau_A||)||h||,
    ||X_B||<=||k||+C_ell||tau_B||||h||,
    ||f_true||<=||f0||+C_ell||h||||DI||.

C_ell pays the actual volume, area density and coordinate norm. Uniformity is only on an actual compact chart with these margins. The full outgoing derivative is P_A[-f_true|A-partial_nuA U X_A]; both its source norm and the enclosing-sphere Cauchy/far-field norm generally pay |delta lambda| with NO automatic t factor.

For a finite nonlinear step, C095's actual Taylor/flux construction requires positive residual widths, real embedding/source margins, all high equations, both low equations and the updated weighted constant. Its Taylor radius pays geometry AND source increments; mixed shape-source terms and source quadratic terms cannot be bounded solely by the small geometry contribution t|delta lambda|. One needs a complete remainder estimate with these rates and actual operator/domain margins before asserting contraction or summable costs. The old bounds delta^-15 for geometry and delta^-40 for the complete augmented residual do not on their own prove a zero-control iteration with the new potentially singular parameter inverse.

Rank one of C_seed is insufficient already at (R4), because the required inverse D_lambda d is unproved. Even after that inverse is established, executing the finite nonlinear step and comparing its protected region to OLD SECTION remain separate tasks. No full real transverse step, new protected region, or original-p near-root is asserted here.

## First open arrow and reproduction

First open arrow: actual quantitative invertibility of the remaining scalar parameter derivative at a positive zero, as specified in FULL_OPERATOR_PHYSICAL_COUNTERTEST.md. The nonlinear residual class and costs above state what a subsequent proof must carry; they do not assume it solved.

Reproduce from the full physical residual map, C105 Part VII equations C1-C7, C095 projected-correction/conformal-correction/complex-Q proofs and repair007 equations C1-C8. All source fields and spaces are the actual ones. No new scattering computation, altered geometry family, free diagnostic incidence, or finite-mode PDE was introduced.

Terminal verdict: CHECKPOINT.

## Later specific residual mechanism
The new derivative candidate enables the narrowly defined SECTION-generated residual correction reconstructed in SECTION_RESIDUAL_CORRECTION_BOUNDARY_006.md. It does not solve the arbitrary residual class discussed above. The actual source/field cost there is proportional to raw residual divided by t; only geometry gains the t factor.

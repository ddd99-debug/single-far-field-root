# Mathematical repair: one physical frame for barycenter, field and source

This is a lead-authored MATH_REPAIR of packet001, not a typographical correction and not an accepted result. The packet001 originals, B001/C002, all earlier sources and first independent reports are immutable. This record is to be included in a new exact packet and independently checked after both first reports freeze. It does not create a new state or a new real inverse.

## 1. The two frames and the actual error

Use hats only for the uncentered C105 section. Its inner material has axial barycenter z. The current physical coordinates are x=y-z e3, with A=Ahat-z e3, B=Bhat-z e3, barycenter(A)=0. At each actual parameter value,

    U(x)=exp(-iz) Uhat(x+z e3),
    q_z(x)=exp(-iz) q0(x+z e3),
    exp(-iz) p(x+z e3)=p(x).

Thus the centered incident remains (1-t)q_z+t p and the scattered part remains outgoing. Normals and area are translated, not multiplied by a Jacobian other than 1. Normal field derivatives acquire the same exp(-iz) phase. No continuation into a solid is used.

For any smooth material Omega with axial barycenter b, its shape derivative under real normal speed h is

    D barycenter_Omega[h] = Vol(Omega)^(-1) integral_boundaryOmega (x3-b) h dS.

Proof: differentiate M=integral_Omega x3 dx and V=Vol(Omega), obtaining M'=integral x3 h and V'=integral h, then differentiate M/V. Therefore the functional on the CURRENT centered A is

    ell_c(h)=V^(-1) integral_boundaryA x3 h dS.                 (C1)

On the UNcentered Ahat it is instead

    ell_hat(hhat)=V^(-1) integral_boundaryAhat (y3-z) hhat dS.

They agree after the actual translation pullback of the same speed. B001:112 and C002:66 instead write (x3-z) on centered A, giving

    ell_bad(h)=ell_c(h)-z V'(h)/V.

For tau_A=e3.nu_A, divergence gives integral tau_A=0 and integral x3 tau_A=V, so both functionals happen to take value 1 on tau_A. This does not validate ell_bad. Its proposed X=h-ell_bad(h)tau_A obeys ell_c(X)=z V'(h)/V, which need not vanish. No zero-volume or z=0 hypothesis is available at a general positive state. This is the precise mathematical failure.

## 2. Synchronized physical reconstruction, including high kernels

Fix the actual centered state, L(h,k)=-E(a h)+b k, M f=f_B-E f_A and D=partial3-i. The SAME total field gives

    D U = D I + P_A[a tau_A-(D I)|A],
    L(tau_A,tau_B)=M(D I),      D I=(1-t)Dq_z.               (C2)

Indeed D U has traces a tau_A and b tau_B, and D of the scattered field is outgoing. The plane satisfies Dp=0. This proves the sign and the full exterior provenance.

Let a pre-centering solution satisfy L(h,k)+M f0=0, where f0 contains precisely the allowed t,u,chi rates, without a separate center rate. Set

    s=ell_c(h),  X_A=h-s tau_A,  X_B=k-s tau_B,
    z_dot=s,     f_true=f0+s D I.                           (C3)

Then ell_c(X_A)=0 and L(X_A,X_B)+M f_true=0 exactly. The outgoing derivative is P_A[-f_true|A-a X_A]. The recovered s is not a free incident control. Formula (C3) replaces the erroneous centered recovery in B001/C002 and any same-frame reading of C109 H-full002. The accepted C109 forward theorem does not use that author-side center row and is unchanged.

For the full real high block B, let Pi be its full cokernel projection, P_K its kernel projection, Gamma its inverse on the complementary range, and J its entire real kernel basis. Write q_c for the high source of D I and l_c for its two low source rows. From (C2),

    q_c=-B tau_A,   l_c=-L_low tau_A,
    Pi q_c=0,      Gamma q_c=-tau_A+P_K tau_A.

If h=Gamma q0+J n' is an uncentered response coordinate, the centered one with source q0+s q_c is

    X_A=Gamma(q0+s q_c)+J n,
    J n'=J n+s P_K tau_A,
    s=ell_c(Gamma q0+J n').                                 (C4)

The low row of the center column is L_low P_K tau_A and is canceled by this SAME kernel-coordinate shift. All cokernel and low rows remain. There is no assumed fixed kernel dimension and no claimed smooth kernel projection through a degeneracy. With an invertible high block this is the familiar core-null center column, with the CORRECT recovered center rate. Algebraic source compatibility is not new solvability.

## 3. The two Laurent means and modulus are preserved

For pre-centering speeds set g_A=h/(Q sqrt(J_Q)), g_B=k/sqrt(J_1), with real even Laurent coefficients A_n,B_n. The exact reconstruction remains

    Qdot=Q(A0-B0), f0=B0,
    f_n=2(B_n-Q^n A_n)/(1-Q^(2n)),
    f_-n=2(Q^n A_n-Q^(2n)B_n)/(1-Q^(2n)),
    Xi=w Phi' f.

A unit axial translation has Xi_tau=1 and f_tau=1/(w Phi'), with Qdot_tau=0. Its two means agree, A0_tau=B0_tau=(f_tau)_0. Subtracting the recovered s translation changes every relevant Laurent coefficient by -s(f_tau)_n, including the two means equally; their difference, and hence Qdot, is unchanged. The centered map derivative is Xi-s. One cannot discard a mean or replace it by an incidence Q_j. The bounded constant meridian subtraction in the fixed-lens countertest is now explicitly computed with ell_c; its high-mode conclusion is unchanged.

## 4. Second moment and graph acceleration

For a centered path written as normal graphs over its centered base wall, with first speed X and second graph acceleration j, differentiation of its identically zero first moment gives

    integral_boundaryA [x3 j+(nu3+H x3)X^2]dS=0.            (C5)

This is the already correctly written B002/C002/A003 condition. If the coordinates are uncentered and the normal-graph speed/acceleration are eta,jhat, then the distinct correct formula is

    z''=V^(-1) integral_boundaryAhat
            [(y3-z)jhat+(nu3+H(y3-z))eta^2]dS
          -2(V'/V)z',      V'=integral_boundaryAhat eta dS. (C6)

It follows by differentiating M=zV twice. Thus substituting an uncentered integrand into (C5), or omitting the quotient cross term in (C6), is invalid.

For completeness the chart conversion can be made explicit. At the base identify the translated walls, write tau=nu3, T=e3-tau nu, and II(V,V)=D_V nu.V (positive for the outward normal of a sphere). An uncentered normal-graph path translated by -z(s)e3 has centered normal speed X=eta-z' tau and normal-graph acceleration

    j=jhat-z'' tau+2z' T.grad_surface eta-(z')^2 II(T,T).   (C7)

To verify this, its vector velocity is X nu-z'T and its vector acceleration has normal component jhat-z''tau. For a parametrized surface with tangential velocity V_T and normal speed X, normal-graph acceleration is A.nu-2 V_T.grad X+II(V_T,V_T). Insert V_T=-z'T and T.grad tau=II(T,T), obtaining (C7). This retains all tangential reparametrization terms. It is consistent with the exact moment identities and cannot be replaced by a bare conformal second derivative.

The field transformation also keeps every source term:

    U_dot=exp(-iz) Uhat_dot(x+ze3)+z' D U,
    U_ddot=exp(-iz) Uhat_ddot(x+ze3)
             +2z' D[exp(-iz) Uhat_dot(x+ze3)]
             +z'' D U+(z')^2 D^2 U.                       (C8)

The same formula applies to the incident and outgoing parts separately. It gives exactly the center derivatives and all mixed u/chi/t derivatives already listed in B002 when differentiated in the centered frame. Center acceleration remains in the physical field and in (C5); its projected source column is core-null only after (C2) and the complete high/low solve.

## 5. Costs and unaffected finite calculations

At a fixed actual centered geometry,

    |ell_c(h)| <= V^(-1)||x3||_(L2(dS)) ||h||_(L2(dS))
                <= C_ell ||h||_X,

where C_ell pays the ACTUAL positive volume and pulled-back area density in the real analytic space X. On the compact early-arc chart these and ||tau_i|| at the paid widths have uniform bounds from A's existing margins. Hence

    ||X_A|| <= (1+C_ell||tau_A||)||h||,
    ||X_B|| <= ||k||+C_ell||tau_B|| ||h||,
    ||f_true|| <= ||f0||+C_ell||h|| ||D I||.

Second-order costs follow from (C5)–(C8), with a paid spatial derivative for grad eta, actual curvature, V^-1 and V'/V; they are finite combinations of first/second geometry and source norms. No real inverse or source-range upper bound is created. The old G=Gseed+t W_G bounds come directly from C105's actual correctly centered analytic section, not ell_bad, and remain old-arc bounds. A new nonlinear iteration remains unproved.

The B004 raw-source calculations, the endpoint full-feedback calibrations, B005/B006's arithmetic and failed majorant, and C003/C004's SEED pairings have z=0 and are unaffected. C004's explicit hat/center transform already uses the correct two frames. Nonconstant phase, Laurent symbol, far-lens geometry and topology are unchanged by replacing the erroneous functional; no new state/range conclusion follows. The constant weighted flux identity is a physical field identity and is not a barycenter formula.

## Repair boundary

Affected: B001/C002 center functional, their identification of source-center rate, downstream recovery/cost uses of that functional, and the same author-side antecedent in C109_HFULL002. Unaffected: accepted C109 forward S/P, old C105 proof, seed exact arithmetic, and the explicitly open rank/nonlinear conclusions. Packet001 as a complete literal object is not declared correct. This repair must be independently bound with its full affected source context in packet002; no current service acceptance is asserted.

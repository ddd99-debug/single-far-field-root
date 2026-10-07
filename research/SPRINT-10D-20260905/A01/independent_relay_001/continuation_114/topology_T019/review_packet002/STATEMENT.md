# Limited actual-coefficient and physical-coordinate estimates

## Declared object and scope

This packet concerns two local statements on a GIVEN actual smooth analytic axial wall pair, plus an exact diagnosis of their use in the complete real equation. It does not prove the existence of that pair as a double-zero state, a new inverse, enlarged state range, a protected nonlinear step, or either global CB/SC target. The particular application under study is the already attained old state S(t0); the old state-existence proof is not re-proved by this conditional statement. No historical verdict is a premise.

Use fixed normalized k=1,d=e3,p(x)=exp(i x3). Original k,d are restored by x=Oy/k, Oe3=d; amplitude one remains fixed. Let 0<Q<1. Let A and B be smooth bounded axial materials, each with connected whole exterior, with closure(A) contained in B and positive boundary separation. Thus the whole exterior of B is contained in the exterior of A. Their complete boundaries are X_Q and X_1. Both walls use material-outward normals. On a real conjugation-symmetric holomorphic meridian Phi define X_Q=boundary A and X_1=boundary B with

 M_r=(Phi(re^(i theta))-Phi(re^(-i theta)))/(2ir sin theta),
 J_r=Phi'(re^(i theta))Phi'(re^(-i theta)),
 Z_r=(Phi(re^(i theta))+Phi(re^(-i theta)))/2,
 X_r=(r M_r sin theta cos phi,r M_r sin theta sin phi,Z_r).

Assume ALL real levels Q<=r<=1 form a regular embedded outward-nested foliation of the intervening shell, and explicitly require partial_s X_r=r sqrt(J_r) nu_r for s=log r, where nu_r is the MATERIAL-OUTWARD unit normal and sqrt(J_r)>0 on real angles. This independently checkable geometric orientation is a hypothesis; it is not inferred from positivity of the unsigned metric. Assume M,J have the stated nonzero analytic branches on the required ellipses, M,J are positive on real angles, and both polar continuations are regular. Assume the full axisymmetric field and its traces below have the declared analytic continuations. No field is evaluated inside A. Define the actual complete outgoing solution s=P_A[-p|A] and P=c(p+s), c=exp(-i chi*)/zeta*, zeta*=u*+i/10. Put fP=P|B and bP=partial_nuB P.

Define A_tau^q by sum_l exp(2tau l)(l+1)^(2q)|f_l|^2 in normalized zonal harmonics Y_l0. All l remain. For coefficient reflection # set Re_a f=(f+f#)/2 and Im_a f=(f-f#)/(2i). Let H>0, epsilon>0, sigma=H-log(1/Q)>0, q=17/4. The geometry/trace analytic domains contain E_(H+3epsilon) and the corresponding inner domain, with a genuine spare margin where needed. **The following are supplied conditional bounds for these actual operators, not conclusions of ordinary forward uniqueness:**

 E=Tr_B P_A: A_(sigma+3epsilon)^q -> A_(H+3epsilon)^q has norm <=K_E;
 T_B: A_(H+2epsilon)^q -> A_(H+2epsilon)^(q-1) has norm <=L_B.

T_B is the physical material-normal map for B's OWN complete outgoing problem; its area conversion is included in L_B. Set Gp=||p|A||_(A_(sigma+3epsilon)^q). No numeric or favorable value of these bounds is asserted.

### Claim I: complete scattered coefficient and conditional upper estimate

On B write M=M_1, J=J_1, Z=Z_1, rho=M sqrt(1-mu^2), and let s_n,s_mu,s_z denote the actual normal, pulled angular and physical axial derivatives. The scalar A_perp=s_rho/rho extends at both poles and satisfies

 Im_a(bP# fP_mu)=|c|^2 M sqrt(J)
             [Re_a(p_B# A_perp)+Im_a(A_perp# s_z)],       (I1)

 A_perp=Z_mu/(M sqrt(J))s_n
           +[(1-mu^2)M_mu/M-mu]/J s_mu,
 s_z=nu_d s_n+(1-mu^2)Z_mu/J s_mu,
 nu_d=[mu M-(1-mu^2)M_mu]/sqrt(J).                       (I2)

In particular the direct quadratic plane product cancels; the other terms are from the actual outgoing response and are not freely prescribed.

Let Cemb(epsilon,r)^2=sum_l(2l+1)/(4pi)(l+1)^(-2r)exp(-2epsilon l). Define

 Ms=Cemb(epsilon,q) K_E Gp,
 Ts=2Ms exp(-H-epsilon) z(1+z)/(1-z)^3, z=exp(-epsilon),
 Ns=Cemb(epsilon,q-1)L_B K_E Gp.

On E_(H+epsilon) take suprema

 C1=sup|Z_mu/(M sqrt(J))|,
 C2=sup|[(1-mu^2)M_mu/M-mu]/J|,
 C3=sup|(1-mu^2)Z_mu/J|,
 Cnu=sup|nu_d|, G=sup|M sqrt(J)|,
 P0=sup|p_B#|,
 Amax=C1 Ns+C2 Ts, Zmax=Cnu Ns+C3 Ts.

Then, for p0=1/4, multiplication by T2=Im_a(bP# fP_mu) satisfies

 ||M_T2||_(A_H^p0 -> A_H^p0)
 <= |c|^2 [2/(1-exp(-(H+epsilon)))]
    [sum_j(2j+1)^2(j+1)^p0 exp(-epsilon j)]
    G Amax(P0+Zmax).                                   (I3)

This is a conditional all-mode upper bound with no pure-plane-squared contribution. It is not smallness or a lower bound for a complete real shape operator.

### Claim II: original-coordinate center cost

Let 0<t0<1 and t in [t0/2,(1+t0)/2]. Define beta=(1-t)/(1-t0), ell=(t-t0)/(1-t), and work in the product Hilbert norm on two real normal input spaces and four real source coordinates. The fixed attained background and its true whole-field source columns are assumed to give C_chi=-i t0 fP in the fixed-denominator normalization. Let ell_c be the bounded real actual inner-center derivative on the identified inner normal h_A:

 ell_c(h_A)=Vol(A)^-1 integral_boundaryA x3 h_A dS,

where A is centered and dS is the actual area. Define S_ell by adding (ell/t0)ell_c(h_A) to the phase input, leaving all other inputs fixed. Let physical restoration D_t^-1 divide both wall and u inputs by beta, multiply the phase input by t0/t, and leave dc unchanged. Then

 ||D_t^-1 S_ell^(+/-1)||<=2+2||ell_c||.                 (II1)

The corresponding off-zero center term is -i ell fP ell_c(h_A), so this is a same-fixed-output-frame shear in the stated NORMALIZED physical-coordinate spaces, not a new source column. On returning to dimensional x=Oy/k, normal displacements and the center scale by 1/k, normal derivatives by k, areas by k^-2 and volumes by k^-3; the displayed norm constant is not asserted unchanged for an independently chosen dimensional product norm. It does not pay any changed output quotient, flux reserve or physical shape inverse. On a residual (r,0) the original output rescaling R_t=diag(I,t/t0) acts identically; this applies only when the control residual really is zero and the correction enforces dc=0.

### Exact application limitation, not a new solvability claim

The complete pencil is
 B_ell=-E[(a0+ell aP)h_A]+(b0+ell bP)h_B+C_*eta
                          -ell fP_mu(D_Bh_B-D_Ah_A).
For gamma=(cp_B)^-1, its direct incident outer/transport part is purely imaginary, but gamma fP=1+s_B/p_B. The remaining real row, full source/tail/core, transported omitted line and nonlinear reconstruction are given and proved in PROOF Part III. If the old graph supplies x0 with J0x0=-fP, its actual next forcing K0=JPx0 is not removed by (I1) or (II1). The conditional old-anchor reduction used for the source-cost diagnosis is fully defined in DEFINITIONS.md, including its real spaces, reduction map, actual columns, complete augmented inverse and the assumed C1 section. Under those additional explicitly stated OLD-domain hypotheses, Part III derives the finite input identity and its Kcompat(K0)/t0 source cost; neither those hypotheses nor a favorable bound is proved at a new state. No enlarged state, protected tube or original-plane endpoint follows from the claims above.

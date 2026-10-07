# Complete flux and center reconstruction

AUTHOR_RESEARCH. These deductions are written out, but their local inverse premises are inherited only in the exact C095 domain. No beyond-section result is claimed.

## Actual operator and phase

At a real exact full-zero state use U=g+w, w outgoing on the entire exterior of A; A is strictly inside B. Write a=e^{-i chi} partial_nuA U, b=e^{-i chi} partial_nuB U. Normals point out of each material. E=Tr_B P_A and M f=Tr_B f-E Tr_A f use that same exterior. On the reference outer sphere the physical area is J_B dOmega. Define v=1/10, zeta=u+iv, Rf=Re f-(u/v)Im f, Sf=Im f/v and J_b f=Sf-(Sb/Rb)Rf. A complexified angular chart is used only where b_R=Rb has a bounded reciprocal. Let c0=v alpha/gamma with the frozen nonzero seed constants alpha,gamma.

Define A h=c0 J_b E(a h), e(f)=c0 J_b M(e^{-i chi}f). The complete linear wall equation is A h=e(f); its outer normal speed is k=-R[M(e^{-i chi}f)-E(a h)]/b_R. Real h gives real k if and only if the scalar equation holds in ALL modes. Derivatives of the phase normalization or the state-dependent projector multiply the zero base residual and vanish here only because this is a full zero. This simplification is not valid at a nonzero residual.

## Weighted zero row

For W_f=e^{-i chi}(f+P_A[-f|A]), second Green identity with e^{-i chi}U on the actual shell gives

    integral_boundaryB conjugate(b) W_f dS=0.

For W_h=P_A[a h] it gives

    integral_boundaryB conjugate(b) W_h dS
       =integral_boundaryA |a|^2 h dS, a real number.

Indeed the shell outward normal is -nu_A on the inner boundary, and both value traces of U are zero. No outgoing assumption on U or W_f is used in this shell identity. Taking imaginary parts and using J_b f=Im(conjugate(b)f)/(v b_R) proves

    integral_S2 J_B b_R e(f) dOmega=0,
    integral_S2 J_B b_R A h dOmega=0.                 (F1)

Thus the constant coefficient of A h-e(f) is determined by all nonconstant coefficients when integral J_B b_R is nonzero. In the C095 neighborhood that integral stays close to 4 pi b_seed^2 alpha, which is nonzero. More explicitly, if q=A h-e(f), q=q0+q_perp in the unnormalized Legendre basis,

    q0=- integral J_B b_R q_perp / integral J_B b_R.   (F2)

It is not generally legitimate to set the deformed row zero identically to zero before this weighted identity. The product J_B b_R and its high modes are retained. This calculation is the differential form of C095 an:projected-correction/an:source-flux, not a new physical obstruction. Testing it against any true source f yields zero on both sides; no sign contradiction remains.

## Actual center and its source column

Use the normalized physical barycenter Z(A)=|A|^{-1} integral_A y3 and

    ell(h)=|A|^{-1} integral_boundaryA (y3-Z(A))h dS.

With tau_A=e3 dot nu_A, tau_B=e3 dot nu_B, the divergence theorem gives ell(tau_A)=1. In a pulled chart the density is J_A(X_A,3-Z(A))/|A|, not the spherical degree-one coefficient.

Set epsilon=1-t, H=q_z+sum c_j Qj,z, g=epsilon H+t p. Translation covariance of the true outgoing problem, applied to e^{i s}U(y-s e3), gives

    -E(a tau_A)+b tau_B=epsilon M(e^{-i chi} partial_z H).

The source-center derivative is f_z=epsilon partial_z H, so

    A tau_A=-e(f_z).                                  (C1)

This identity is exact at every actual state where the displayed projection is legal. It includes every angular mode and every c_j partial_z Qj,z. No freely added R-column has been introduced.

## After the FULL tail solve

Use input modes n<N as the head and modes n>=N as the tail. The tail outputs are the normalized physical rows l=n+3, n>=N; the finite output head is l=1,...,N+2. With T=A_TT, L=A_HT and T invertible in the specified infinite weighted space, set

    K=A_HH-L T^{-1} A_TH,
    r_f=e(f)_H-L T^{-1}e(f)_T,
    ell_K=ell_H-ell_T T^{-1} A_TH.

Every finite equation and the exact center condition are

    K h_H=r_f,
    ell_K h_H=-ell_T T^{-1}e(f)_T.                   (C2)

For f=f0+z_dot f_z all right-hand sides in (C2) contain both corresponding complete source-tail feedbacks. Applying (C1) to the two blocks gives

    r_z=-K tau_H,
    ell_K tau_H-ell_T T^{-1}e(f_z)_T=1.              (C3)

Consequently, if y solves A y=e(f0) before centering, the centered solution with the genuine source-center parameter is

    h=y-tau_A ell(y),  z_dot=ell(y),
    k=k_y-tau_B ell(y).                              (C4)

Conversely any centered solution with z_dot maps to y=h+tau_A z_dot. This retains every finite row: centering and the source center exchange one geometric coordinate, rather than adding a new compatibility response. With the rescaled coordinate s=epsilon z_dot, (C4) reads s=epsilon ell(y); z_dot=s/epsilon must still be integrated. The parameter cost is separate from the centered normal-wall cost.

If the entire shape high-row operator (all l>=3) is invertible, solving it for f_z gives exactly -tau_A. Its two remaining row residuals are therefore identically zero. This is the source-specific cancellation that a truncated tail or frozen seed core can miss. It is an explicit consequence of the C100 translation/range mechanism, not a new global range theorem.

## Endpoint and scope

At epsilon=0 the source-center column is zero and (C1) becomes a true translation kernel. One cannot retain an inverse on the old uncentered full shape domain at such an endpoint. An invertible late tail is not itself contradicted: the translation kernel can reside in the finite core after its tail is reconstructed. If T were invertible and tau_H were zero, (C1) would force tau_T=0, contradicting ell(tau_A)=1; hence a genuine endpoint kernel has nonzero head in such a chart. This is a conditional localization of a known kernel, not a demonstrated endpoint or tail obstruction.

The original endpoint still requires epsilon H ->0 in the actual source topology, convergent distinct legal materials, and U=p+w with w outgoing. Neither (F1) nor (C4) supplies those facts. The physical inverse similarity is x=Oy/k; all lengths and normal speeds scale by 1/k, surface measure by 1/k^2, and the original incident remains exp(ik d dot x).

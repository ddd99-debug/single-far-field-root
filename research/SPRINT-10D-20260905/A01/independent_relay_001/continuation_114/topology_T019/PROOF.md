# Complete proof and application boundary of the declared limited claims

## I. Actual plane/scattered coefficient, including poles and full tails

On B the original coefficient-one plane satisfies p_n=i nu_d p_B and (p_B)_mu=i Z_mu p_B. Hence

 bP=c(i nu_d p_B+s_n), fP_mu=c(i Z_mu p_B+s_mu).

Expanding the reflected product gives

 Im_a(bP# fP_mu)=|c|^2[Z_mu Re_a(s_n# p_B)
       -nu_d Re_a(p_B# s_mu)+Im_a(s_n# s_mu)].             (1)

The omitted direct term is nu_d Z_mu p_B# p_B=nu_d Z_mu, reflection-real. No independence of densities, modal cutoff or approximation was used.

On the open meridian let L_mu=sqrt(J)/sqrt(1-mu^2). The conformal meridian orientation gives

 nu=(Z_mu/L_mu)e_rho-(rho_mu/L_mu)e_z,
 s_n=(Z_mu s_rho-rho_mu s_z)/L_mu,
 s_mu=rho_mu s_rho+Z_mu s_z,
 L_mu^2=rho_mu^2+Z_mu^2.

Differentiate the actual conformal meridian. Its partial_s vector is the displayed orthogonal direction times the positive r sqrt(J_r). The explicit material-outward orientation hypothesis in STATEMENT identifies its sign. Thus the normal here is the actual outward normal without appealing to a round example or silently selecting one of two metric normals. Therefore

 Z_mu s_n-nu_d s_mu=L_mu s_rho,
 Im_a(s_n# s_mu)=L_mu Im_a(s_rho# s_z).                  (2)

All geometric factors in these equations are reflection-real. Combining (1)-(2) and using L_mu rho=M sqrt(J) proves (I1) away from the poles.

Solving the same two real geometric derivative equations yields

 s_rho=(Z_mu/L_mu)s_n+(rho_mu/L_mu^2)s_mu,
 s_z=-(rho_mu/L_mu)s_n+(Z_mu/L_mu^2)s_mu.

Divide the first identity by rho and substitute rho=M sqrt(1-mu^2). Since rho_mu/rho=M_mu/M-mu/(1-mu^2), these become exactly (I2). Their coefficients contain no singular division by 1-mu^2, and M,J are nonzero on the specified domains. Thus the right sides of (I2) provide holomorphic continuations through both poles. On the real physical axis an analytic rotationally invariant Helmholtz field has local power series in rho^2 and z, so s_rho/rho has precisely this regular limit. Equivalently this follows from the nonsingular expression (I2) and equality on a punctured neighborhood. Identity (I1) therefore extends at both poles and throughout the common complex ellipse by holomorphic identity. Pointwise complex conjugation off the real axis was never substituted for #.

We now prove the bounds in (I3), retaining all angular degrees. For mu=(w+w^-1)/2 on E_tau, |w|=exp(tau), the integral expression

 P_l(mu)=pi^-1 integral_0^pi [mu+sqrt(mu^2-1)cos v]^l dv

is a polynomial identity. The expression in brackets is a convex combination of w and w^-1 and has modulus at most exp(tau). Hence |P_l(mu)|<=exp(tau l); the maximum principle gives the same estimate inside the ellipse. Consequently Cauchy-Schwarz in normalized Y_l0 proves

 sup_Etau |f|<=Cemb(epsilon,r)||f||_(A_(tau+epsilon)^r).  (3)

The actual scattered trace is s_B=-E(p_A); the first supplied operator bound and (3) give sup_E(H+2epsilon)|s_B|<=Ms. A Chebyshev expansion s_B=sum a_j T_j has |a_j|<=2Ms exp(-(H+2epsilon)j), j>=1, from the Laurent Cauchy estimate. On E_alpha,

 |T_j'(mu)|=|j U_(j-1)(mu)|<=j^2 exp((j-1)alpha),

because U_(j-1) is a sum of j Laurent monomials with largest modulus exp((j-1)alpha). Taking alpha=H+epsilon and summing j^2 exp(-epsilon j)=z(1+z)/(1-z)^3 proves sup|s_mu|<=Ts. This uses the actual extra epsilon of field analyticity, not real-wall bounds.

The restriction of s to B's exterior is outgoing with its determined trace s_B. Uniqueness of that actual exterior problem therefore identifies its physical normal with T_B s_B. It does not evaluate a B-field inside B. Restricting the first bound from H+3epsilon to H+2epsilon, applying the second supplied physical-normal bound and (3), gives sup_E(H+epsilon)|s_n|<=Ns. L_B includes the actual conormal-to-normal area reciprocal. This step is conditional on that analytic operator bound; mere physical uniqueness or an L2 estimate does not prove it.

Equation (I2) yields |A_perp|<=Amax, |s_z|<=Zmax. Reflection preserves the supremum on a conjugation-symmetric ellipse, and Re_a/Im_a do not increase the corresponding paired supremum. Thus (I1) is bounded on E_(H+epsilon) by

 B2=|c|^2 G Amax(P0+Zmax).                              (4)

For completeness expand any multiplier f of supremum B2 on E_beta, beta=H+epsilon, in ordinary Legendre polynomials f=sum_j f_j P_j. The degree-(j-1) Chebyshev partial sum approximates f on [-1,1] with error <=2B2 exp(-beta j)/(1-exp(-beta)). Orthogonality gives

 |f_j|<=[2B2/(1-exp(-beta))](2j+1)exp(-beta j), j>=0,    (5)

enlarging the same bound at j=0. In normalized zonal coefficients, multiplication by P_j has bandwidth j: product orthogonality implies both l<=n+j and n<=l+j. Each entry has modulus at most one by Cauchy-Schwarz and |P_j|<=1 on the real sphere. There are at most 2j+1 entries in any row or column. Weight ratios for A_H^p0 are bounded by exp(Hj)(j+1)^p0. Schur's bound gives operator norm at most (2j+1)exp(Hj)(j+1)^p0. Summing this against (5) proves (I3). The exponential epsilon makes the entire series converge. All tail and low coefficients, including the constant, remain.

This conditional upper bound has no direct pure-plane-squared term, but its actual scattering and plane multiplier costs can be large. There is no t0 factor in s=P_A[-p_A]. No lower margin, useful smallness or complete real correction has been derived.

## II. Actual center and restoration in the original physical coordinates

For centered A with a smooth real normal variation H_A, transport of its first moment gives

 dz/dtau=Vol(A)^-1 integral_boundaryA x3 H_A dS.

The volume derivative makes no extra term because the current first moment is zero. This is the actual shape derivative, not a freely chosen source speed. Under the identified h_A=beta H_A, its value is ell_c(h_A)/beta. A sufficient norm bound on ell_c in the pulled angular space is Vol(A)^-1||x3 j_A||_L2(dOmega), since the A_sigma^p0 norm dominates that L2 norm. Here j_A=Q^2 M_Q sqrt(J_Q), with its actual geometry and frame.

Centering translates the physical field and multiplies it by exp(-iz), preserving the same plane. The derivative of that phase on the fixed-slice residual beta ell fP is

 -i[ell_c(h_A)/beta] beta ell fP=-i ell fP ell_c(h_A).

By the stipulated actual phase column C_chi=-i t0 fP this is exactly its shear addition (ell/t0)ell_c(h_A). It changes no other column or lower control equation. Applying S_ell twice or its inverse uses the same unchanged h_A, so the inverse has the opposite sign; no independent center coordinate is introduced.

The diagonal restoration has norm at most2: beta>=1/2 and t>=t0/2. Composing it with the shear makes the additional PHYSICAL phase coordinate +/- (ell/t)ell_c(h_A), not ell/t0. For t<=t0, (t0-t)/(t(1-t)) is decreasing; direct differentiation has numerator -[(t-t0)^2+t0(1-t0)]. For t>=t0 its absolute-value counterpart is increasing with the positive of this numerator. Therefore

 |ell|/t<=max{2/(2-t0),2/(1+t0)}<2.

Triangle inequality in the product Hilbert norm proves (II1). This pays precisely this composed coordinate operation. Any subsequent normal-to-meridian derivative loss, finite parameter clearance, new residual, output rotation, or nonlinear shape reconstruction remains separate. In particular the actual output rescaling acts as identity on (r,0), but not on arbitrary residuals with a nonzero control block. A physical fixed-t zero-control correction has dc=0 because its lower equation is dc/t=0.

## III. Application to the complete actual source and the unchanged gap

Let beta,ell and the full upper pencil be as in the statement, with C_u=(1-t0)Msrc h/zeta*, C_chi=-i t0 fP and all actual D_B,D_A transports. Here h is the old regular source, distinct from the wall speeds. Set w=D_Bh_B-D_Ah_A and gamma=(cp_B)^-1. Then

 gamma[bP h_B-fP_mu w]
     =i(nu_d h_B-Z_mu w)+p_B^-1(s_n h_B-s_mu w).         (6)

Thus, after dc=0, the COMPLETE real row is

 Re_a{gamma[-E(a0 h_A)+b0 h_B+C_u eta_u]}
  +t0 Im_a(r)eta_chi
  +ell[-Re_a{gamma E(aP h_A)}
         +Re_a{p_B^-1(s_n h_B-s_mu w)}], r=s_B/p_B.       (7)

Its actual source is -beta ell[1+Re_a r]. Centering adds ell Im_a(r)ell_c(h_A) in the same fixed frame. The incident outer part in (6) is purely imaginary, but inner transfer, background and scattered/source columns are not. Equations (6)-(7) neither assert that the real right side is nonzero nor that it is outside their full range. They show exactly why an incoming-only range calculation does not answer the actual question.

Multiplication by gamma has a finite but nonunitary critical norm. On E_(H+epsilon), |gamma|<=|zeta*|exp(sup|Im Z|), with inverse bound |zeta*|^-1exp(sup|Im Z|). The bandwidth proof (5) bounds their full multipliers. If Pi f=f-mean(Re f) implements the original fixed projection, its lawful transform is gamma Pi gamma^-1 with kernel span_R{gamma}; deleting ordinary real constants again changes the finite equation. A varying gamma adds Dgamma times the nonzero residual. The physical constant recovery also needs its actual nonzero flux coefficient; the seed sign alone is not its fixed-anchor reserve.

For the available OLD graph tangent x0 with J0x0=-fP, define K0=JPx0 using the COMPLETE same-field pencil. Its real return is exactly

 Re_a(gamma K0)=-Re_a{gamma E(aP x_A)}
  +Re_a{p_B^-1[s_n x_B-s_mu(D_Bx_B-D_Ax_A)]}.            (8)

The trial beta ell x0 leaves beta ell^2 K0 before nonlinear reconstruction. Claim I bounds one actual coefficient in this problem, not this entire signed correction or its finite compatibility. Claim II changes its coordinate cost but not its uncentered defect. For the separately specified OLD-domain hypotheses and exact maps in DEFINITIONS.md put F=the complete fixed real reduction, T(h_A,c)=F[-E(a0 h_A)+C_c c], Kcompat(g)=pi_c T^-1 Fg, and Y_lambda=-T^-1 F C_lambda. These are maps on the full indicated trace/shape spaces, not a truncated matrix. Differentiating the assumed actual augmented C1 section at fixed t0 yields T times its normal/control derivative plus F C_lambda=0. Since d(lambda)=c_sec(t0,lambda)/t0, this gives pi_c Y_lambda=t0 G with G=D_lambda d. The cancelling reduced equation is

 T(h_A,eta_c)+F C_lambda eta_lambda=-F K0, eta_c=0.

Applying T^-1 and then pi_c proves 0=-Kcompat(K0)+t0 G eta_lambda. Thus, under the explicit given invertibility of G,

 eta_lambda,1=G^-1 Kcompat(K0)/t0.

For the second identified term beta ell^2 times this input, D_t^-1 divides its u entry by beta. Its physical normalized u contribution is therefore ell^2 e_u^T G^-1 Kcompat(K0)/t0, with lambda=(u,chi) and e_u=(1,0). This derives the sign and normalization from the complete stated finite relation; existence and bounds of T, F and the assumed section remain OLD-domain hypotheses, not conclusions for a new geometry. The reduced equation does not itself recover a deleted real constant. None of (I1)-(II1) bounds this source cost favorably. Real-linearity alone does not justify commuting Kcompat with gamma or i; no blanket prohibition on special commuting cases is asserted. A next individual old-anchor input may exist without an affordable nonlinear continuation.

Finally, if a nonlinear state reconstruction is Delta=Delta_lin+r_chart, with the exact linear derivative identification, its true Taylor residual is

 beta ell^2 K0+R_x r_chart
       +integral_0^1(1-s)R_xx(x*+s Delta,t)[Delta,Delta]ds. (9)

The R_x r_chart term cannot be hidden by merely using Delta instead of Delta_lin inside the Hessian. A condition on ||ell K0|| concerns only linearized improvement; nonlinear cancellation can change it. Neither a failed triangle bound nor a local cost proves unreachability. Geometry/source clearances, all tail/core rows and cumulative analytic width must still be paid for any new physical step. At ell=1, t=(1+t0)/2<1 and auxiliary illumination remains. No endpoint or enlarged state is contained in this packet.

## Reproduction and dependency boundary

Reconstruct (1)-(2) from actual metric/normal derivatives and coefficient reflection; use (I2) to inspect both poles. Derive the norm estimates from the two explicit actual-operator hypotheses and complete coefficient series, not a historical verdict. Recompute the original-coordinate shear and its interval maximum. Then test the whole source row (7), actual forcing (8), and Taylor remainder (9). No numerical field, certificate replay, formal proof or external theorem is necessary. These are limited conditional coefficient/coordinate conclusions, not a complete continuation theorem.

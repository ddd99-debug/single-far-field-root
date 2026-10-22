# Actual analytic-shell source estimate on expanding balls

Normalize k=1, d=e_z. Let a<b be the first two positive roots of j_1, kappa_R=j_1'(R), e_j=j_1(r)theta_j, and u_0=e_x+i e_y. Let real velocities v_R=theta_x A_R(theta_z)+theta_y B_R(theta_z) satisfy the factorial angular bound ||Pi_l v_R||_{H^6(S^2)}<=B L^l/l! for some finite B,L, where Pi_l is orthogonal projection onto ALL harmonics of degree l. Assume a complete smooth Helmholtz first field W, defined on r>a-epsilon, with W(R)=-kappa_R(theta_x+i theta_y)v_R on BOTH whole spheres and W=p-u_0+S_1 there, p=exp(ix_z) with coefficient one and S_1 outgoing. These are full field, gauge and regularity hypotheses, not a historical-verdict assumption.

Consider the actual analytic six-control family rho_a=a+t v_a, rho_b=b+t v_b+theta^T C(t)theta, C(0)=C'(0)=0, obtained by setting the exact three by three symmetric Dirichlet Schur matrix at eigenvalue 1 to zero. Its full real eigenspace has dimension three. Choose an analytic real basis psi_j(t) after radial pullback, psi_j(0)=e_j, and the analytic complex combination phi_t with phi_0=u_0 and Eulerian derivative W. The carrying proof of this exact nonlinear family is included below.

Use outward SHELL normals and the ACTUAL outer densities sigma_j=partial_nu psi_j. Define
 q_j(x)=integral_{Gamma_b(t)} exp(i|x-y|)sigma_j(y)/(4pi|x-y|) dS_y,
 Q_{l,mj}=i integral_{Gamma_b(t)} h_l^(1)(|y|) conjugate(Y_lm(yhat))sigma_j(y)dS_y,
where Y_lm are orthonormal harmonics. Put E_l=(2l+1)!!, c=3b/4. There are constants eta,K,C>0, independent of delta,l,t, such that for every delta>=0 and every real |t|<eta exp(-K exp(sqrt(3)delta)),

 ||Q_l(t)||_{op}/E_l <= C exp(C delta) c^{-l-1} exp(-delta sqrt(l(l+1)))/(2l+1).   (A)

The same bound, with altered C, holds for the selected phi_t. It controls all degrees and all column cancellations in the actual source integral; no finite angular truncation or freely chosen residual is used.

Consequently the actual incidences extend as Helmholtz functions to the whole real ball B_{c exp(delta)} for these parameters. On each compact subball the extensions depend real analytically on t in every fixed C^m norm. In particular there are constants c_1,c_2>0 for which every sufficiently small nonzero t has an actual incident extension to B_{R(t)}, R(t)=c_1 [log(c_2/|t|)]^{1/sqrt(3)}, which tends to infinity. Equivalently, for EVERY prescribed finite R there is an epsilon_R>0 such that all three incidences extend to B_R for |t|<epsilon_R. The selected extension has q_0=u_0 and q'_0=p-u_0 on every such fixed ball. The exact outgoing inner source has derivative S_1 and is nonzero for all sufficiently small nonzero t on its true physical exterior.

The full canonical field reconstructed in the included F/core derivation satisfies these hypotheses; its complete infinite inverse, conjugations, endpoint divisibility, outgoing convergence and a fresh unchanged-arithmetic core replay are supplied as carrying evidence, not as a new first-order claim.

This is a growing-radius estimate for the ACTUAL nonlinear analytic family. It does NOT interchange 'for every R there exists epsilon_R' with 'there exists epsilon for every R', does not prove membership in A_t at any nonzero t, and does not prove general uniqueness or an original exact plane counterpair. The original goal remains UNRESOLVED. Scaling y=k O^T x with Oe_z=d transports the estimate and exact coefficient-one first direction to the original fixed k,d.

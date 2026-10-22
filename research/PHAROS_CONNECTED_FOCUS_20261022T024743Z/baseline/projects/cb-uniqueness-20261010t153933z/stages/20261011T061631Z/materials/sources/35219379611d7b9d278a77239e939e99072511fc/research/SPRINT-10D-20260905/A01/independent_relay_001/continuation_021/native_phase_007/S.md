# Actual source localization and an exponential-gap coupled repair

Normalize k=1,d=e_z. Let a<b be the first two positive j_1 zeros, kappa_R=j_1'(R), e_j=j_1(r)theta_j and u_0=e_x+i e_y. Assume real velocities v_R=theta_x A_R(theta_z)+theta_y B_R(theta_z) with ||Pi_l v_R||_{H^6}<=B L^l/l!, and a COMPLETE smooth Helmholtz field W on r>a-epsilon satisfying W(R)=-kappa_R(theta_x+i theta_y)v_R on BOTH whole spheres and W=p-u_0+S_1, where p=exp(ix_z) has coefficient one and S_1 is outgoing. The supplied canonical F/core construction satisfies these full hypotheses, with no historical verdict used as a premise.

(1) Besides the actual affine six-control shell rho_a=a+t v_a, rho_b=b+t v_b+theta^T C_A(t)theta, there is an actual analytic coupled shell

 rho_a=a+t v_a,
 rho_b=rho_a+(b-a) exp((t(v_b-v_a)+theta^T C_E(t)theta)/(b-a)).       (E)

In each case the exact Dirichlet eigenspace at eigenvalue 1 has real dimension three; the real analytic symmetric matrix C_A or C_E is O(t^2). These are exact nonlinear bounded-shell PDE families, not finite jets. Each admits an analytic selected eigenfield phi_t with phi_0=u_0 and complete Eulerian derivative W. For small real t both walls are whole analytic embedded spheres, the bounded radial obstacles are strictly nested and have connected exteriors. In (E) the two entire angular radius functions have NO common value at any theta in Q={theta in C^3:theta dot theta=1}, because their difference is a nonzero exponential. Complex zeros of an individual radius are allowed; no global nonvanishing-radius hypothesis is imposed.

(2) For either actual family let psi_j be the real analytic eigenbasis, sigma_{a,j} its INNER outward-SHELL normal density, and define the ACTUAL outgoing multipole matrices

 Z_{l,mj}=i integral_{Gamma_a} j_l(|y|) conjugate(Y_lm(yhat)) sigma_{a,j}(y)dS_y.

Here Y_lm are orthonormal harmonics and E_l=(2l+1)!!. Put A_*=5a/4 and c_*=3b/4. There are eta,K,C>0 such that for every delta>=0 and |t|<eta exp[-K exp(sqrt(3)delta)],

 ||Z_l(t)||op <= C exp(C delta) A_*^l exp[-delta sqrt(l(l+1))]/E_l.   (I)

Thus the SAME physical outgoing source continues as a Helmholtz solution to the real exterior r>A_* exp(-delta). On the radial cover C* times Q its outgoing Hankel series is holomorphic in

 |r|>A_* exp(-delta) B(theta),
 B(theta)=sqrt(theta dot conjugate(theta)+sqrt((theta dot conjugate(theta))^2-1)).

This is a statement on the specified outgoing radial branch, not a single-valued entire function of complex x. The actual outer regular source has the corresponding complete bound ||Q_l||op/E_l<=C exp(C delta)c_*^(-l-1) exp[-delta sqrt(l(l+1))]/(2l+1), for BOTH families. It extends on the cover where |r|B(theta)<c_* exp(delta). In particular, at small nonzero t, the actual total shell field extends to an annulus whose inner excluded radius is at most C_1[log(C_2/|t|)]^(-1/sqrt(3)) and whose outer reached radius is at least C_3[log(C_2/|t|)]^(1/sqrt(3)). These are actual nonzero-parameter extensions. The selected outgoing field satisfies s_0=0,s'_0=S_1!=0 and is nonzero at all sufficiently small nonzero t; the regular source satisfies q_0=u_0,q'_0=p-u_0 on every fixed compact ball after shrinking the parameter interval.

(3) For the CANONICAL affine family there are two exact complex crossings at latitude theta_z=0 with theta_x+i theta_y=w_+(t)/t or w_-(t)/t, where w_+ and w_- tend to distinct nonzero constants and their common radii tend to nonzero finite constants. At both crossings the two normals span a nondegenerate plane and their squared bilinear angle invariant is nonreal. A nonzero holomorphic Helmholtz germ cannot vanish on both wall germs there. The full signed second-control moment, both infinite harmonic tails, and a fresh directed core replay are supplied. These crossings lie OUTSIDE the outgoing domain certified by (I) with the displayed logarithmic choice of delta; no singularity or failure of physical entire incidence is inferred from that fact. Family (E) removes this entire crossing condition while preserving the complete first field and the exact bounded-shell PDE.

No assertion here supplies an entire incidence at a fixed nonzero parameter for either family. The original fixed-plane goal is UNRESOLVED. The first open physical implication is a globally entire incident continuation with the complete prescribed first field, or a further justified coupled repair. The exact coefficient-one-plane endpoint remains downstream. Scaling y=k O^T x, Oe_z=d, transports these statements to the same original k,d with plane coefficient unchanged; source and continuation radii divide by k.

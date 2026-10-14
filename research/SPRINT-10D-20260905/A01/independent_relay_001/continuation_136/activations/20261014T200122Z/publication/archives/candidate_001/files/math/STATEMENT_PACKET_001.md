# C136 packet001: complete confocal-shell source separation

AUTHOR CANDIDATE FOR INDEPENDENT REVIEW. No verification result is a premise.

Fix k>0, a real unit direction d, and exactly p(x)=exp(ik d·x) with coefficient one. Choose any center c, orthonormal frame, real a_1,a_2,a_3, and s_-<s_+ with s_-+a_i>0 for i=1,2,3. In these coordinates write y=x-c and retain d's components in the same frame. Set

    rho_s(y)=sum_i y_i²/(s+a_i)-1,
    D_s={rho_s<0}, Gamma_s=boundary D_s,
    Omega=D_(s_+) minus closure(D_(s_-)), L=Delta+k²,
    E={e in H1_0(Omega;C):Le=0 weakly}.

E is the entire complex Dirichlet eigenspace, including every multiplicity. Normals nu_s point outward from the material D_s. For the same e put q_e=partial_nu_- e and r_e=partial_nu_+ e. Define the full single layers by Phi_k(x)=exp(ik|x|)/(4pi|x|), LPhi_k=-delta, and let g_e=(S_+r_e)|D_+.

Let K=sum_(i<j)(y_i partial_j-y_j partial_i)²+sum_i a_i partial_i². Then K preserves all of E. Let m=dim_C E, P(z)=det(zI-K|E), with P=1 if m=0. For ANY real unit v perpendicular to d set

    Q=partial_v^(2m) P(K), gamma_m=(2m)!(-k²)^m.

The following assertions hold.

(A) For every e in the whole E, the actual correlated sources obey

    q_(Ke)=D_- q_e, r_(Ke)=D_+ r_e, K g_e=g_(Ke) on all D_+.

Here on Gamma_s, lambda_s=|y|²-s, B_s=sI+diag(a_i)-y tensor y, y_T=y-(y·nu_s)nu_s, and the explicit whole-wall operator is

    D_s t=div_Gamma(B_s grad_Gamma t)
            -div_Gamma(y_T t)-k² lambda_s t.

It satisfies the distributional identity

    K(t delta_Gamma_s)=(D_s t)delta_Gamma_s
                         +L(lambda_s t delta_Gamma_s)

for every smooth complex whole-wall density t. The displayed contact term is part of the assertion.

(B) On all D_+, Qg_e=0 for every e in E, whereas Qp=gamma_m p and gamma_m is nonzero. Thus no e in E has S_+r_e=p on D_+. More explicitly, for every ball B compactly contained in D_- and every x0 in B, the order-at-most-4m operator Q gives a finite row c_beta such that

    sum_beta c_beta partial^beta g_e(x0)=0 for all e,
    sum_beta c_beta (ikd)^beta=gamma_m !=0.

If chi is any nonzero nonnegative smooth function compactly supported in B, then phi=Q^dagger(p chi) is compactly supported in B and

    integral_B g_e conjugate(phi)=0,
    integral_B p conjugate(phi)=gamma_m integral_B chi !=0.

In particular the exact distance eta_B=inf_(e in E)||g_e-p||_L2(B) is at least |gamma_m| integral_B chi/||phi||_L2(B)>0. No uniform bound over geometries is asserted.

(C) Let C_ext be empty or any bounded smooth common obstacle whose closure is disjoint from closure(D_+). Assume the own exteriors of D_- union C_ext and D_+ union C_ext are connected. Their actual sound-soft solutions for this same p have different complete complex far fields. More strongly the actual total field for D_- union C_ext cannot vanish on the whole Gamma_+.

This is a confocal subclass theorem, including three unequal axes and arbitrary d, not general N or CB. K and ellipsoid boundary preservation are C012 reuse; aligned prolate coverage is C048/C106 reuse. The source intertwining, explicit nonzero witness and arbitrary-direction triaxial conclusion are the candidate increment relative to those exact supplied statements. No worldwide or full-archive novelty claim is made.

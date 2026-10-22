# Physical monopole and general real-rate cost estimates at small affine double-zero states

Use the Helmholtz equation (Delta+1)U=0 in R3, the coefficient-one plane p(y)=exp(iy3), spherical Bessel functions j_l,y_l, outgoing H_l=j_l+i y_l, and Legendre polynomials P_l(1)=1. Set

 T=(-15+sqrt(160 pi^2-375))/4,
 a=-pi+sqrt(pi^2+T), b=a+2pi,
 phi_l(r)=j_l(r)y_l(a)-y_l(r)j_l(a),
 h0(y)=-i H0(a)j0(|y|),
 h3(y)=-i H3(a)j3(|y|)P3(y3/|y|),
 h_l,z(y)=exp(-iz)h_l(y+z e3), l=0,3.

The regular solid expansions define the entire incidents at the origin. Fix v=1/10, u in [2/25,9/100], chi in R/(2pi Z), zeta=u+iv, q_z=exp(i chi)(h0,z+zeta h3,z), epsilon=1-t, and g=epsilon q_z+t p. There are no additional incident controls. Only scattered parts, not total fields, are outgoing.

For a fixed finite K>0 consider real smooth axisymmetric radial graphs

 A={r theta:theta in S2,0<=r<a+rho_A(theta)},
 B={r theta:theta in S2,0<=r<b+rho_B(theta)},

including the origin, with true volume barycenter of A equal to zero,

 ||rho_A||_C3+||rho_B||_C3+|z| <= K t, 0<t<1,

and the COMPLETE physical zero condition M_S g=0 on all of boundary B. Here P_A is the actual outgoing exterior Dirichlet operator, E_S=Tr_B P_A, M_S f=Tr_B f-E_S Tr_A f, and U=g+P_A[-Tr_A g]. All norms use the radial pullback to S2 unless an actual surface measure is displayed. No angular cutoff, reflection symmetry, smooth selection in parameters, or finite-harmonic restriction on either actual wall is imposed.

For sufficiently small t depending on K the radial materials are smooth ball-like, strictly nested and different, with connected complete exteriors. In particular they belong to the selected SC class and hence the CB class. These selected classes are not a reduction of the original quantified targets. At t<1 the illumination is auxiliary.

Define the phase-reduced normal data a_S=exp(-i chi)partial_nuA U and b_S=exp(-i chi)partial_nuB U with MATERIAL-outward normals. For complex functions on the real walls put

 R_zeta F=(zeta conjugate(F)-conjugate(zeta)F)/(zeta-conjugate(zeta)),
 S_zeta F=(F-conjugate(F))/(zeta-conjugate(zeta)),
 b_R=R_zeta b_S, b_I=S_zeta b_S,
 J_b F=S_zeta F-(b_I/b_R)R_zeta F,
 gamma=-a^(-2), alpha=-(ab)^(-1), c0=v alpha/gamma=v a/b.

For small t, b_R has no real zero and its integral over boundary B is nonzero. The following optional response definition uses only this real physical projection, not an assumed analytic inverse.

Let P0,S=1 and let P1,S,P2,S be real smooth axial profiles on boundary B whose radial pullbacks differ from P1,P2 in C2 by at most Kt. They may be the exact angular profiles of a complete meridian high-row solve. For the determined load f=exp(i chi)h0,z/zeta, a complete high-row response is any pair of real smooth speeds (y,k) satisfying

 k=-R_zeta[M_S(exp(-i chi)f)-E_S(a_S y)]/b_R,
 A_S y-e_S(f) in span_R{P0,S,P1,S,P2,S},
 A_S y=c0 J_b E_S(a_S y), e_S(f)=c0 J_b M_S(exp(-i chi)f).

The span condition is an equality of whole functions; it retains every high row. It does not assert that such a response exists on every state in the displayed class. Write C1,C2 for its nonconstant residue coefficients and

 omega_j=(integral_B b_R Pj,S dS)/(integral_B b_R dS),
 ell_S(y)=|A|^(-1) integral_A y y3 dS,
 s=ell_S(y), tau_i=e3.nu_i,
 X_A=y-s tau_A, X_B=k-s tau_B.

In the ell formula, the first y denotes the scalar speed and y3 the third spatial coordinate. Thus X is the centered physical wall pair; s is the recovered real source-center rate. No center rate is discarded from the governing equation. The same definition of a complete high-row response, with the same actual state, profiles and operators, applies to any other entire incident variation f by replacing f in those equations. Existence or uniqueness of such responses is not presumed outside their stated equations.

**Theorem.** For each K there are c_K>0 and t_K>0 such that every actual state above with 0<t<t_K satisfies

 ||M_S(h0,z/zeta)||_L2(S2) >= c_K t.

For every complete real high-row response defined above, possibly with nonzero core C=(C1,C2), one also has

 ||X_A||_L2(S2)+||X_B||_L2(S2) >= c_K t.

The constants can be reduced so both conclusions use the same c_K,t_K. Actual surface L2 norms give equivalent conclusions, uniformly in this state class. In particular the full centered wall/core vector Z(f)=(X_A,X_B,C) cannot be o(t); this is not a core-only lower bound. Any stronger analytic norm with a fixed continuous embedding into these L2 spaces also dominates the stated wall lower bound.

In addition, consider arbitrary REAL rates dotu,dotchi, with v fixed, unit t speed, and the exact incident variation before recovered centering

 f_all=p-q_z+epsilon(dotu partial_u q_z+dotchi i q_z).

Write D_u=u^2+v^2 and define the REAL scaled rates

 A_rate=epsilon t u dotu/D_u,
 B_rate=epsilon t(v dotu/D_u-dotchi).

There are delta_K>0 and a possibly smaller t_K>0 such that every complete high-row response (X,C,s) to this f_all satisfies

 ||X_A||_2+||X_B||_2+|C|
       >= delta_K sqrt(1+A_rate^2+B_rate^2+s^2).       (R)

No boundedness is imposed on dotu,dotchi or their scaled versions. In particular, if BOTH actual compatibility coordinates C1,C2 vanish, the centered physical wall norm is at least delta_K per unit t speed. This conclusion does not assert that those two equations can be solved. It permits legitimate nonzero-cost tangents and makes no integrability or nonlinear realization assertion.

The theorem makes no existence assertion beyond its actual-state hypotheses. The old selected zero-control set satisfies a fixed such K by its complete summed iteration budget, and its full high solver supplies responses, under its original exact premises. That application is distinguished from the theorem's independent physical proof. No certificate determinant or old acceptance is used as a premise of the theorem.

For the particular legal fixed-v source-rate trial whose total response is -(u^2+v^2)Z(f)/(tu), the centered wall cost is bounded away from zero. Estimate (R) also rules out uniformly negligible wall/core cost for arbitrary legal real u/chi rates on this stated local class. It does not rule out order-one-cost continuation, give a new zero-control state or t interval, provide a nonlinear correction or analytic inverse upper bound, imply a bound on the normal residual (I-Pi)q_B, or settle t=1/2, t=1, CB or SC. Restoring original k,d uses y=k O^T x with Oe3=d and x=Oy/k.

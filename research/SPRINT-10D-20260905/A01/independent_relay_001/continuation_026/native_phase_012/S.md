# Exact nonlinear positive-azimuth limit of the actual canonical affine pair

## statement
Set k=1,d=e_z by the exact scaling and rotation given in the proof. Let a,b be the first two positive j_1 zeros, kappa_R=j_1'(R), Psi=theta_x+i theta_y, Psi_-=theta_x-i theta_y, mu=theta_z. Use the COMPLETE canonical G and W constructed in Appendix D: G_0=G_1=0, its rapidly decaying coefficients solve the original infinite equation (T_2-conjugate(T_0)) K G=conjugate(p_b)-conjugate(T_0)conjugate(p_a), K=(1-mu^2)partial_mu^2, p=exp(iz), T_m P_l^m=(h_l(b)/h_l(a))P_l^m. The complete tail inverse, finite directed certificate and W reconstruction are included, not assumed from a verdict.

Put A_a=-G''/kappa_a and A_b=-(T_0G)''/kappa_b. The ACTUAL affine shell has rho_a(t)=a+t(Psi A_a+Psi_- A_a#), rho_b(t)=b+t(Psi A_b+Psi_- A_b#)+theta^T C(t)theta. Here # conjugates fixed coefficients only; C(t) is the unique analytic symmetric six-control function near zero making the entire Dirichlet kernel at eigenvalue one three dimensional, as defined by the exact complemented Schur equation in Appendix D. C(0)=C'(0)=0. Write D for the coefficient of Psi^2 in theta^T(C''(0)/2)theta. Let phi_t be the actual analytic selected shell field with phi_0=j_1(r)Psi and full Eulerian derivative W, including its prescribed kernel gauge. Let q_t,s_t be its actual outer regular and inner outgoing normal layers with outward SHELL normal signs. Their coefficients are Q_lm(t),Z_lm(t) in orthonormal spherical harmonics and regular j_l/outgoing h_l radial functions; E_l=(2l+1)!!.

There is epsilon>0 such that, for every 0<|w|<epsilon, the complex azimuthal rotation R_lambda:(Psi,Psi_-,mu)->(lambda Psi,lambda^-1 Psi_-,mu), lambda=w/t, followed by field normalization lambda^-1, has an ACTUAL all-order limit as t->0. The convergence is in X_4 on the fixed pulled-back shell, in H^4 for both signed normal densities, and normally for all source moment series on compact subsets of |r|>5a/4 (outgoing) and |r|<3b/4 (regular), uniformly for real theta and compact w sets. The limiting radii are
 rhohat_a=a+w Psi A_a(mu),
 rhohat_b=b+w Psi A_b(mu)+D w^2 Psi^2.
The limiting field fhat_w is holomorphic in w including zero, solves the FULL pulled-back Helmholtz equation with both zero Dirichlet traces, and has base-kernel projection exactly e_+=j_1(r)Psi. It is independent of higher finite coefficient choices c(t) with c(0)=e_+; in particular the full prescribed W is retained before taking the limit. These complex limiting walls are not asserted to be real physical obstacles.

For every l,m its complete limiting moments have the exact form
 Qhat_lm(w)=w^(m-1) q_lm, Zhat_lm(w)=w^(m-1) z_lm when 1<=m<=l,
 Qhat_lm=Zhat_lm=0 when m<=0.
At m=1 the regular field is exactly u_0 and the outgoing coefficients are zero. At m=2 every q_l2 is zero; the outgoing m=2 field is Psi^2 K(r,mu), K=sum_(l>=2) G_l h_l(r)P_l''(mu)/h_l(a). The complete moments, including every higher m and every polar degree, are specified by the actual limiting densities in the proof.

The limiting regular field is globally entire at one nonzero w if and only if it is globally entire at every nonzero w, in the precise sense of the regular harmonic series with these monomial coefficients. Moreover, if an ANALYTIC coefficient selection in the same actual three-dimensional kernels, starting at e_+ (in particular one with the prescribed full W), has globally entire q_t for every real t in a neighborhood of zero, then this limiting regular field is globally entire for every w. No uniform-in-radius assumption is added to that hypothesis; it is proved as a consequence on a common smaller complex t disk. Merely smooth selections are not covered by this last implication.

For l>=m>=1 set N_lm=sqrt((2l+1)(l-m)!/(4pi(l+m)!)) and use P_l^m=(-1)^m(1-mu^2)^(m/2)partial_mu^m P_l. On -1<mu<1 define the ACTUAL outer density by gammahat_b(w,theta)=Psi beta(mu,w Psi). Then the exact full signed coefficient is
 q_lm=2pi i N_lm integral_(-1)^1 P_l^m(mu)(1-mu^2)^(m/2) [xi^(m-1)]{h_l(b+A_b(mu)xi+D xi^2) beta(mu,xi)} dmu.
Endpoint values mean the smooth spherical Fourier coefficients, without dividing by Psi at a pole. The full finite Hankel expression must be retained. The first two actual density coefficients are beta_0=b^2 kappa_b and beta_1=b^2 partial_r K(b,mu). This exact formula does not assert any high-m lower bound or classify entireness.

Thus non-entireness of this single actual resummed source, if subsequently proved, would obstruct all analytic entire-incidence paths in this affine family starting at the dipole. No such non-entireness, no exclusion of smooth paths, and no original uniqueness or exact prescribed-plane counterpair is claimed here. The original whole coefficient-one plane obligation remains unchanged.

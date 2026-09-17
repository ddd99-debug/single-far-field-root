# Complete proof of the half-space test

## Dependency and scope boundary

All fields and norms are as in S. The only frozen carrying mathematical text is Appendix F, reproduced in full after this argument. It gives the actual fixed-obstacle outgoing inverse, all spherical modes, local elliptic estimates, analyticity/unique continuation and radiation. No prior verdict is a premise. We also give the nonzero-boundary-data extension needed in(C). No moving-obstacle estimate is asserted. Standard Hilbert-space orthogonal-complement duality, smooth trace extension, Fourier transform and compact Sobolev embedding are used with the concrete roles below. There is no numerical cutoff or numerical existence claim.

The primary sources in LIT are diagnostic context, not black-box hypotheses of this proof. In particular the whole-plane boundary uniqueness of Rathsfeld is not applied to an internal compact surface. The convex scattering support of Kusiak--Sylvester is not equated with the actual obstacle. The Runge argument here is proved for the specified volume sources, not imported from an incident-Herglotz approximation theorem.

## 1. Actual source sign and the complete half-space spectrum

For a fixed smooth D write U_D=p+s_D and let nu point from D into its connected exterior. Extend U_D by zero through D. Since its whole boundary trace is zero, two integrations by parts against a test function give

 (Delta+k^2)(1_(G_D)U_D)=(partial_nu U_D) delta_(boundary D).

For example, the normal to the exterior integration domain on its inner boundary is -nu, so the surviving term is PLUS partial_nu U_D. The extended field minus p is outgoing and has this compact surface source. Since (Delta+k^2)Phi=-delta, outgoing uniqueness gives in G_D

 s_D(x)=-integral_(boundary D) Phi(x-y) partial_nu U_D(y) dS_y.             (1)

This also follows from Green representation. Smoothness up to the fixed boundary, supplied by F, makes the density smooth and integrable. No component source has been discarded.

Use the transverse Fourier transform fhat(xi)=integral exp(-i xi dot x') f(x') dx'. For z not0 the transformed fundamental equation is

 (partial_z^2+gamma^2) Phihat(xi,z)=-delta(z).

The outgoing/decaying solution is i exp(i gamma|z|)/(2gamma): its derivative jump is 2i gamma times i/(2gamma)=-1. The branch has gamma>0 for |xi|<k and Im gamma>0 for |xi|>k. One can justify the transform first with k replaced by k+i eta, eta>0; it is the ordinary decaying fundamental solution, and the jump fixes the constant. Inverting the transverse transform and taking eta down to0 yields the formula as a distribution and, away from the source plane, as the convergent integral described next.

For y in boundary D, y_3<-h. When |xi|>k and gamma=i alpha, the integrand in (1) contains exp[-alpha(z-y_3)], bounded by exp[-alpha(z+h)]. After any fixed spatial derivative there is only an additional polynomial in |xi| and |gamma|. This proves absolute convergence of the high-frequency tail uniformly on compact subsets of z>0. At |xi|=k, the only adverse factor is |gamma|^-1=|k^2-|xi|^2|^-1/2, integrable in two-dimensional polar coordinates. All other factors, and any fixed x derivative, are bounded there. The disk |xi|<k is bounded. These estimates also justify the limiting-absorption passage, for example by separating a narrow threshold annulus and bounding its integral by a constant times the square root of its width, then using dominated convergence on its complement. Integrating the compact smooth surface density in (1) is justified by the same estimates. This proves(A) with the stated signs and constants.

The incident plane is exactly exp(ik d' dot x'+ik d_3 z). Its transverse spectrum is a point mass at xi=k d'. Its vertical factor is the upward branch only when d_3>=0; for d_3<0 it is the incoming branch. At d_3=0 it is a separately retained grazing plane, not a density divided by gamma. No L2 assertion for this point mass is made.

## 2. Separated-source density for the actual outgoing potential

Let A f=(Phi*f)|_(K_+), initially for f in C_c^infinity(V). We prove that the restriction of EVERY entire Helmholtz solution q belongs to the L2(K_+) closure of this range.

Let g in L2(K_+) annihilate it in the complex Hilbert pairing. Set

 w(y)=integral_(K_+) Phi(y-x) conjugate(g(x)) dx.

The kernels are smooth for y in V, so Fubini implies integral_V f(y)w(y)dy=0 for every smooth compact f. Hence w=0 on V. The function w solves Helmholtz on R3 minus closure(K_+). This set is connected, and V lies in it. Unique continuation gives w=0 on that entire complement. Local elliptic regularity for a volume potential gives w in H2_loc(R3), and distributionally

 (Delta+k^2)w=-conjugate(g) 1_(K_+).

In particular w is compactly supported in closure(K_+). To see the asserted local regularity without a surface jump assumption, Phi is locally integrable; its convolution with a compact L2 function is locally L2 by the local Young bound plus the smooth remote part. The equation and the interior Fourier cutoff elliptic estimate then give H2_loc. Both zero traces at boundary K_+ are consequences, not assumed conditions.

For an entire q with (Delta+k^2)q=0, insert a smooth cutoff equal1 on a neighborhood of closure(K_+) in the distributional integration by parts. Since w and its equation are supported there, all cutoff derivatives pair with zero. Therefore

 integral_(K_+) q conjugate(g)
 =-< (Delta+k^2)w,q >
 =-< w,(Delta+k^2)q >=0.                                      (2)

Every annihilator of the range thus annihilates q. The Hilbert-space orthogonal-complement characterization of a closed linear subspace proves the claim. The argument used the FULL volume source space, not finite point sources, a finite harmonic expansion or an approximate radiation condition.

Apply it to q=v-p, an entire Helmholtz solution. Entire regularity of v follows directly from

 v(x)=sum_(j>=0) (-1)^j k^(2j) [sum_i(x_i-c_i)^2]^j/(2j+1)!.

Choose f_n in C_c^infinity(V) with ||A f_n-(v-p)||_(L2(K_+))<1/n. The errors e_n=p+Phi*f_n-v solve the HOMOGENEOUS Helmholtz equation on K_+. Interior elliptic estimates on nested concentric balls give, for each fixed m, ||e_n||_(C^m(closure K))<=C_(m,k,delta)/n. Such estimates follow by cutoff Fourier ellipticity and Sobolev embedding, iterated a finite number of times for each m; they apply to the same sequence for every fixed m. There is no interchange with a radius tending to infinity. This proves the convergence in(B).

Each f_n is smooth and compactly supported below the plane. Its potential is a genuine outgoing Helmholtz solution off that support, with the usual full far-field integral (4pi)^-1 integral exp(-ik xhat dot y) f_n(y)dy. This follows by uniform Taylor expansion of |x-y| on compact source support. The coefficient-one p was never adjusted.

Since v vanishes on the whole sphere r=R=pi/k, the C0 boundary convergence proves J_n->0. L2 convergence proves M_n->integral_K |v|^2. Direct integration gives

 integral_K |v|^2=(4pi/k^2) integral_0^(pi/k) sin^2(kr)dr=2pi^2/k^3.       (3)

## 3. Necessary divergence of the volume source norms

Suppose a sequence as in(B) had a subsequence bounded in L2(V). Extend by zero in the fixed closed ball closure(V), and select a weakly convergent subsequence f_n->f in L2(V). For every fixed x outside closure(V), the kernel y->Phi(x-y) is in L2(V). Thus Phi*f_n(x)->Phi*f(x). In K this identifies p+Phi*f=v. Unique continuation on the connected set R3 minus closure(V) identifies the fields on that entire set. But Phi*f=O(1/|x|) uniformly at infinity, since f has compact support and is in L1; v=O(1/|x|) as well. The identity would give p=O(1/|x|), contradicting |p|=1. A bounded subsequence is impossible, which is exactly ||f_n||_L2->infinity. This proof also shows that no single compact source in L2(V) attains v on an open target subset.

## 4. The complete physical old-wall condition

Fix D as in(C); its actual coefficient-one scattering solution U_D exists by F. For nonzero boundary data b in H^(1/2)(boundary D), define E_D b to be the unique OUTGOING homogeneous exterior Helmholtz solution with Dirichlet trace b. Here is the boundedness needed below. Choose a fixed large sphere S_L enclosing D and K_+ with positive separation. A finite boundary-chart extension gives an H1 lifting ell_b, supported in a collar of boundary D away from S_L, with ||ell_b||_H1<=C||b||_H1/2. Subtract this lift. The remaining unknown has zero inner trace and solves precisely the invertible variational operator a_k of F, with right-hand side -a_k(ell_b, .). The bounded inverse bounds its H1 norm on B_L minus closure(D). Its outer Cauchy data satisfy the complete outgoing DtN and hence reconstruct the genuine outgoing extension. This constructs E_D, proves uniqueness and bounds it linearly from H1/2 to H1 on that fixed truncated exterior. No arbitrary-load uniform bound on moving geometries is asserted.

In particular E_D is compact from H1/2(boundary D) to L2(K): its values are bounded in H1 on a neighborhood of closure K, and compact Sobolev embedding there applies. Equivalently one may use interior estimates and a finite-cover Arzela--Ascoli argument. Bounded linearity also makes weakly convergent boundary data converge weakly to the solution with the limiting data.

For U_f=p+Phi*f with supp f in V compactly inside D, the difference U_f-U_D solves Helmholtz on the WHOLE connected exterior of D, is outgoing, and has boundary trace b_f=U_f|boundary D. Thus, by actual exterior uniqueness,

 U_f=U_D+E_D b_f throughout G_D.                              (4)

Every old-wall value, not just finitely many moments, occurs here.

Suppose ||b_n||_H1/2 had a bounded subsequence for approximants in(B). Extract b_n weakly convergent to b. Compactness gives E_D b_n->E_D b strongly in L2(K) after a subsequence. Equation(4) then gives

 v=U_D+E_D b on K.

Both sides solve Helmholtz on connected G_D; v is entire. Unique continuation gives this identity on all G_D. The right side is p plus an outgoing O(1/r) field and the left side is O(1/r), the same impossible incoming-coefficient cancellation as before. Consequently ||b_n||_H1/2->infinity.

Finally, if the asserted infimum for a fixed finite B were zero, choose f_n with errors tending0 and ||b_n||<=B. The identical compactness argument, which requires only L2(K) convergence, is a contradiction. This proves the quantitative assertion in(C). If the admissible set is empty no minimizing sequence is asserted.

## 5. First unsupported physical implication

The fields in(B) have arbitrary active volume sources and fail the actual old-wall condition by(C). They are therefore NOT sound-soft scatterers or physical counterpairs. They specifically rule out estimating a positive lower target trace from only the fixed plane, one-sided source support, outgoingness and a nonzero bounded local target mass, with no source or old-wall control. They do not refute a qualitative no-wall theorem for actual obstacles. Conversely the physical condition in(C) is for a FIXED D; it does not give a constant uniform under degenerating or unboundedly varying D.

The exploratory claim in NEXT_ACTION remains unproved and unrefuted. Neither the upward spectrum nor the cited whole-plane uniqueness theorem has produced the missing control of the actual normal density. No source has been removed using its moments and no smooth limiting obstacle is supplied. This is a diagnostic carrying object for that attempted physical bridge, not an original general uniqueness increment.

## Appendix F: complete fixed-obstacle outgoing foundations

[Materializer appends the exact inspected phase040/F.md bytes here.]

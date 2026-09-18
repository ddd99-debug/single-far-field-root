# Explicit full-response feedback for a controlled construction family

Fix k>0 and the SAME coefficient-one plane p_d(x)=exp(ik x dot d). This is a supporting construction statement, not uniqueness on the original full obstacle class.

(A) Let D be a bounded smooth radial solid containing the origin, with connected exterior G, boundary Gamma and normal nu into G. Assume a0=min_Gamma x dot nu>0 and R=max_Gamma |x|. Let e be any smooth-up-to-Gamma outgoing solution of (Delta+k^2)e=0 in G. Set g=e|Gamma, h=partial_nu e, q=||g||_L2(Gamma), G1=||grad_Gamma g||_L2(Gamma), and

 C1=2R/a0+sqrt(R/a0),   C0=2(1+kR)/a0.

Then the ACTUAL full outgoing field satisfies

 ||h||_L2(Gamma) <= C1 G1+C0 q.                                      (1)

If K is any compact subset of G with distance(K,Gamma)>=delta>0, and A is the surface area of Gamma, then

 sup_K |e| <= sqrt(A)/(4pi) [ (C1 G1+C0 q)/delta
                              +(k/delta+1/delta^2)q ].              (2)

These are explicit all-mode bounds. No discrete inverse, analytic continuation through D, nonresonance of an interior Dirichlet problem, or unproved moving-domain inverse is assumed. Strict star-shapedness is a real hypothesis for this supporting estimate only.

(B) Let V=p_d+s where s is any smooth outgoing homogeneous Helmholtz field in G (for example an exact finite sum or exact azimuthal average of Green sources strictly inside D). Let U_D be the actual original unit-plane Dirichlet solution. Apply (1)--(2) to e=U_D-V, with whole trace g=-V|Gamma. Thus the actual target trace is V|K+e|K, and the right side of (2) is an explicit error bound B. In particular, if |V(x0)|>B at some x0 on a proposed exterior wall Sigma, that Sigma is not a zero wall of U_D. If instead a rigorously controlled V has small full target trace, the same bound controls the actual trace. Neither implication asserts a zero or a physical pair from smallness.

Both signed layer terms are retained: in distributions,

 (Delta+k^2)(1_G V)=(partial_nu V)delta_Gamma+div((V|Gamma)nu delta_Gamma),
 (Delta+k^2)(1_G e)=(partial_nu e)delta_Gamma-div((V|Gamma)nu delta_Gamma).

Their sum is the actual normal source (partial_nu U_D)delta_Gamma. The full old-wall correction changes the full target trace.

(C) The constants can be chosen uniformly for the following actual moving construction family at k=1,d=e3. Let P_l be the Legendre polynomials, mu in[-1,1], and

 r_a(mu)=exp(a0coef+sum_(l=1)^4 a_l P_l(mu)),
 r_b(mu)=r_a(mu)+1+exp(b0coef+sum_(l=1)^4 b_l P_l(mu)),

where log(6/5)<=a0coef<=log5, |a_l|<=7/25, log(1/4)<=b0coef<=log4, and |b_l|<=2/5. Define D_a and D_b by these positive radial graphs. They are smooth analytic admissible solids with connected exteriors and closure(D_a) compactly contained in D_b. Define

 rmin=(6/5)exp(-28/25), Rmax=5exp(28/25), M=28/5,
 astar=rmin/sqrt(1+M^2), Astar=4pi Rmax^2 sqrt(1+M^2),
 gamma=1+(1/4)exp(-8/5),
 deltastar=gamma/(1+pi Rmax M/rmin).

For the old wall Gamma_a and target Sigma_b, (1)--(2) hold with Rmax,astar,Astar,deltastar in place of R,a0,A,delta. This supplies a uniform quantitative COMPLETE inner-boundary feedback estimate in this selected construction family. It supplies no right inverse for the coupled real-wall problem and no root of its residual.

Scope: the classical outgoing multiplier and representation are reconstructed completely. No novelty is claimed for these foundations. The new numerical searches, finite boundary samples, least-squares fits, source/ring refinements and radial minima are NOT part of this theorem or certificates of its norm hypotheses. No numerical field is identified with U_D. No exact second wall, original counterpair, unrestricted uniqueness or final original-scope audit is claimed. Original Goal remains unresolved.

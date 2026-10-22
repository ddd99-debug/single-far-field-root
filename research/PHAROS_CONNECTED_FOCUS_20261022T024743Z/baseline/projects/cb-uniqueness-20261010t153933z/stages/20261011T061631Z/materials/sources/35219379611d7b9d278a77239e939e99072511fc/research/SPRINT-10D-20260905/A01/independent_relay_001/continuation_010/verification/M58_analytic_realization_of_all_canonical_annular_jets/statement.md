# Analytic annular realization of the entire fixed canonical jet

New author-side candidate arising from the exploratory root proposal.
It has not been submitted to a native verifier by this worker.

Fix wavenumber one, the first two positive zeros a<b of j_1, and
Psi(theta)=theta_x+i theta_y. Put U_0=j_1(r)Psi. Retain, without any
reselection, the actual canonical coefficients

    U_1=W_p-U_0, U_2=v_2+Z^s, U_3=v_3+T^s,
    rho_(R,1)=f_R, rho_(R,2)=g_R, rho_(R,3)=h_R.

Here U_2 and U_3 are TOTAL fields, not the incident coefficients v_2 and
v_3. The third graph coefficient h_R is the full direct M48 coefficient,
including 2 f_R g_R/R - (8/R^2-1) f_R^3/6. For n>=4 retain the fixed-prefix
canonical M48/M55 recursion: rho_(b,n)=0, rho_(a,n) lies in the real span Q
of

    q_1=1, q_2=theta_x^2-theta_y^2, q_3=2theta_x theta_y,
    q_4=2theta_x theta_z, q_5=2theta_y theta_z,

and all regular l=1 coefficients of the total U_n in its j_l/y_l radial
expansion are zero. The regular l=1 coefficients of U_2 and U_3 are also
zero, by their actual fixed constructions. This specifies one consistent
infinite jet, rather than separate choices for separate truncation orders.

There exist epsilon_0>0 and a unique small real analytic five-vector
beta(t)=O(t^4), with graphs

    r_b(t,theta)=b+t f_b+t^2 g_b+t^3 h_b,
    r_a(t,theta)=a+t f_a+t^2 g_a+t^3 h_a+sum_j beta_j(t)q_j,

and a complex field U(t) on the resulting annulus Omega_t, such that:

1. Both graphs are positive strictly nested real analytic embedded
   spheres. U(t) is smooth on the closed annulus and solves
   (Delta+1)U(t)=0 with zero trace on both entire boundaries.
2. Re U(t) and Im U(t) are independent. Thus the exact Dirichlet
   eigenvalue one has real multiplicity at least two. Its base
   multiplicity is three; no assertion of exactly two is made.
3. In an explicit smooth radial pullback, U(t) is real analytic in t in
   every fixed C^m norm. On each compact subset of the base open annulus
   it is also analytic as a physical Eulerian field near t=0, with a
   possibly compact-dependent parameter radius. One fixed interior
   annular band admits one such radius for all fixed seminorms.
4. Every graph coefficient and every physical Eulerian field coefficient
   at zero equals the specified canonical rho_(R,n) and U_n. Thus the
   graph series converges in its finite-dimensional higher-order span,
   and the canonical total-field series converges on each fixed compact
   subset of the base open annulus for sufficiently small parameter.
   Equivalently its formal material pullback is the Taylor series of the
   analytic pulled-back field in every fixed C^m norm.
5. If Y_i=sqrt(3/(4 pi)) theta_i, its regular l=1 coefficient vector is

       A_seed(t)=L(U_0)+t L(U_1)+t^2 L(U_2)+t^3 L(U_3)
               =L(U_0)+t L(U_1),

   where, on any interior homologous sphere with outward radial normal,

       L_i(V)=integral [V partial_nu(y_1(r)Y_i)
                              -y_1(r)Y_i partial_nu V] dS.

   Uniqueness is local among small beta and nearby complex Dirichlet
   fields satisfying this exact gauge and these seeded graph formulas.

The proof uses a real analytic rank-three spectral frame, an analytic
Cauchy pairing matrix invertible at the base, and five real symmetric
matrix constraints. It includes the full first-different-order argument;
no formal implicit-function theorem or uniform estimates in the original
finite-order recursion are assumed.

This is a theorem candidate about the actual canonical jet on a bounded
annulus. No analytic family of globally entire incidences, outgoing
continuation, same far fields, nonzero-parameter coefficient-one plane,
or continuation to t=1 is asserted. Separate entire incident and outgoing
Taylor series can fail to have a common global parameter radius even
when their total annular series converges. The original fixed-plane
uniqueness problem remains unresolved.

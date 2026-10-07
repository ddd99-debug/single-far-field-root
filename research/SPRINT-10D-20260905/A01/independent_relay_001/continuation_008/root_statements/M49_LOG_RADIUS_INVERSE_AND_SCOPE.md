# Exact statement: log-radius inverse test in all-growth holomorphic spaces

Let k=1, let a<b be the first two positive zeros of j_1, and set
Psi(theta)=theta_x+i theta_y, U_0=j_1(r)Psi,
kappa_R=j_1'(R), and tau=y_1(b)/y_1(a).
Use the exact canonical first velocity f_R and first outgoing
field V_p from the complete carrying construction.

Let Q={theta in C^3:theta.theta=1}, let O(Q) have its compact-open
topology, and take real log-shapes g_R in its subspace of functions
real on S^2. Write D_l=(2l-1)!! and E_l=(2l+1)!!.
For sequences define p_T(c)=sup_(l,m) T^l|c_lm| and require
p_T(c)<infinity for every T>0. The incident space consists of
the regular series with coefficients A_lm such that A_lm/E_l
satisfies these bounds; the outgoing space has coefficients
gamma_lm such that gamma_lm D_l satisfies them. The regular
series is entire on C^3; the outgoing series is holomorphic on
C* times Q, smooth on all real r>0, and radiating.

The following are exact assertions, with complete proofs in
PROOF.md and FRECHET_INVERSE_COUNTERMODEL.md.

1. **Actual nonlinear map and linear inverse.** The full pair map

       rho_R=R exp(g_R),
       B_R(g,v,s)=v(rho_R theta)+s(rho_R,theta)

   takes values in O(Q)^2, is continuous, and has continuous
   iterated differentials and holomorphic finite-dimensional
   complex parameter families. Real shapes near zero give
   positive nested smooth radial graphs. O(Q) is topologically
   equivalent to the supergeometric spherical coefficient space,
   including every azimuthal order.

   At (g,v,s)=(0,U_0,0), its real differential is

       L_R=delta v(Rtheta)+delta s(R,theta)
                                      +R kappa_R Psi delta g_R.

   Its range is exactly ker ell, where

       ell(F)=Im int bar(Psi)(F_b-tau F_a)dOmega.

   On that hyperplane it has a continuous real-linear right
   inverse with the explicitly proved geometric seminorm
   rescalings for normalized j/y interpolation. The missing
   component has real dimension one. The fixed canonical
   direction (f_R/R,p-U_0,V_p) belongs to the kernel.

2. **Exact nonlinear removal of the missing equation.** Set
   e=(0,i Psi) and Pi F=F-ell(F)e/ell(e), where ell(e)=8pi/3.
   For the actual trial field U=v+s and real log-shapes define

       A_R=rho_R^2(theta-grad_S g_R).grad_x U(rho_R theta),
       J_(g,U)(F)=Im[int bar(F_b)A_b-int bar(F_a)A_a].

   These are the exact radial-graph normal and area factors.
   The true moving-shell flux satisfies J_(g,U)(B)=0. At the base,

       J_(0,U_0)(e)=-b^2 kappa_b ||Psi||^2 !=0.

   Consequently in a sufficiently small real neighborhood of
   the base, Pi B=0 is equivalent to B=0. This equivalence does
   not assert that the projected equation has been solved.

3. **Failure of the specified polynomial tame estimate.** For every
   open neighborhood U of zero in the real compact-open shape
   space, there is one fixed output compact K in Q for which no
   estimate

       P_K(h_0(R exp(g)))
          <=C[1+sum_(i=1)^j P_(M_i)(g)]^d, g in U

   holds for any finite collection of input compact seminorms,
   finite power d, and constant C. Here
   h_0(r)=-i exp(ir)/r is the actual outgoing monopole.
   The same failure holds for its Taylor remainder after
   subtracting h_0(R)+R h_0'(R)g. Allowing finitely many fixed
   derivative seminorms does not change the conclusion.

   The test is realized by real polynomials g_n=c(t/B)^n,
   tending to zero with all fixed derivatives on S^2. On a
   fixed complex compact the exact output can have magnitude
   R^(-1)exp(R exp(x_n)-x_n), with
   x_n>=c(A/B)^n/2 and A>B. Every finite polynomial in the
   chosen input seminorms grows only geometrically in n.

   The same contradiction applies to the actual projected pair
   map Pi B on an open product neighborhood: compare its field
   values with and without an arbitrarily small independent
   outgoing monopole. The finite-rank projection cannot remove
   that output growth. The failure also holds about fixed
   log-shape backgrounds and along trial parameter paths
   g_R(epsilon)=epsilon f_R/R+epsilon^2 eta_R, which preserve
   the canonical first radial velocity. These are trial inputs
   testing a uniform estimate, not zero-boundary solutions.

   The quantifier is essential: for each open neighborhood
   there exists a sufficiently large fixed output compact.
   It is not claimed that local control on every preassigned
   compact fails after controlling a suitable input compact.

4. **Exact Frechet method countermodel.** Separately, fix R and
   g=f_R/R. The explicit model equation

       u-epsilon g exp(u)=0 in O(Q)

   has identity u-linearization at (0,0) and prescribed derivative
   u'(0)=g. Its log-radius tangent R u'(0)=f_R is canonical.
   Nevertheless it has no O(Q) solution for every sufficiently
   small nonzero real epsilon. On the actual canonical latitude
   curve, a coordinate w makes g=w+C/w with C>0; the zero of g
   forces the local inverse branch, and at its first positive
   critical value differentiation gives a contradiction.

   Every fixed-order jet still exists:
   u_N=sum_(n=1)^N [n^(n-1)/n!]epsilon^n g^n has residual
   O(epsilon^(N+1)) in every compact seminorm. Each coefficient
   has finite azimuthal support and A1 angular decay. The
   parameter-series radius in the P_M seminorm is
   1/(e P_M(g)); its infimum over all compacts is zero.

   This is a scalar inverse-method countermodel, not the
   physical boundary equation and not a scattering counterexample.

These conclusions disprove the proposed inference from a continuous
Frechet right inverse and all finite jets to convergence, and rule
out the specified finite-seminorm polynomial tame/Newton estimate
for the actual log-radius map in the natural compact grading.
They do not rule out other weighted scales, nonlinear input-dependent
losses, a correlated exact solution manifold, or another convergence
argument. No exact physical equal-data family or physical
nonexistence theorem is asserted. There is no continuation to
epsilon=1 and no resolution of the original fixed coefficient-one
plane Goal. No native verdict is used as a mathematical premise.



# Additional exact scope countertest for the outgoing class

With the same smaller radius a, for any fixed real y with 0<|y|<a/2, the exact translated outgoing monopole s_y(x)=exp(i|x-y|)/|x-y| solves the Helmholtz equation and the Sommerfeld condition on the full exterior of both base balls and all sufficiently small radial perturbations. It is smooth on full collars of both boundaries and can be made arbitrarily small in each finite collection of physical exterior norms by nonzero scalar multiplication. Nevertheless its exterior restriction cannot have a spherical outgoing expansion with gamma_lm D_l supergeometric in every T: that expansion would extend smoothly to R3 minus {0}, and unique continuation on R3 minus {0,y} would contradict the true pole at y. This proves the proposed all-positive-radius outgoing space is a proper restriction of the relevant physical exterior trial-field class. It does not assert any zero total boundary or same-data pair. The complete proof is appended in ROOT_OUTGOING_SPACE_SCOPE.md.

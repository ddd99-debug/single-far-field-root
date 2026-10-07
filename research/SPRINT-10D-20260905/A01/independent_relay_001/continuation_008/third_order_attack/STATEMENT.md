# Exact statement: third order and every fixed finite-order curved incident jet

Let k=1, d=e_z, let a<b be the first two positive zeros of the
spherical Bessel function j_1, and put

    Psi(theta)=theta_x+i theta_y, t=theta_z,
    U_0(x)=j_1(|x|)Psi(x/|x|), p(x)=exp(ix_z),
    kappa_R=j_1'(R), tau=y_1(b)/y_1(a), R=a,b.

The origin value of U_0 is its entire extension. All perturbation
coefficients below are coefficients of epsilon^j, not raw derivatives.

Fix the canonical complete first-order construction W_p=p+V_p,
its real analytic real velocities f_R, and exactly the quadratic
construction g_R,v_2,Z=v_2+Z^s in
continuation_008/curved_incident_test/PROOF.md, including its zero
regular degree-one coefficient. Its full carrying first-order
proof, numerical certificate and analytic infinite-tail proof are
included as sources; no prior verification verdict is a hypothesis.
Write W=W_p-U_0. These fixed fields obey on both whole spheres

    W_R+kappa_R Psi f_R=0,
    Z_R+f_R W_R'+kappa_R Psi(g_R-f_R^2/R)=0.

The incident v_2 is holomorphic on all of C^3 and solves Helmholtz.
The prescribed fields have finite azimuthal support and the
factorial angular estimates stated in the complete carrying proofs.

The following conclusions hold.

1. **Exact third-order load and all shell resonances.** Define

       Q_R=f_R Z_R'+g_R W_R'+(f_R^2/2)W_R'',
       c_R=(8/R^2-1)/6,
       P_1(Q_b-tau Q_a)=delta_+ Psi+delta_- bar(Psi)+delta_0 t.

   Here P_1 is the complete orthogonal projection onto degree one.
   The exact moving-shell flux implies Im delta_+=0. The real map
   eta -> P_1(Psi eta) has real rank five, and the following global
   real polynomials resolve all three complex degree-one equations:

       eta_b=0,
       eta_a=1/(tau kappa_a) {
          delta_+ +(5/4)[delta_- bar(Psi)^2+bar(delta_-)Psi^2]
                   +(5/2)[delta_0 t bar(Psi)+bar(delta_0)t Psi] }.

   Put h_R=eta_R+2f_Rg_R/R-c_R f_R^3. There is a globally entire
   Helmholtz v_3 and one common outgoing T^s, smooth for every r>0,
   such that T=v_3+T^s has the whole traces

       T_R+Q_R+kappa_R Psi eta_R=0.

   The functions h_R are real-valued and real analytic. The frozen
   f,g,v_2,Z are unchanged. Under the cubic incident
   (1-epsilon)U_0+epsilon p+epsilon^2v_2+epsilon^3v_3,
   the cubic radial graphs R+epsilon f_R+epsilon^2g_R+epsilon^3h_R
   define genuine nested smooth obstacles for sufficiently small
   real epsilon, with scattered far-field difference O(epsilon^4)
   in every fixed C^m(S^2) norm.

2. **Realization at every fixed finite order.** Retain all choices
   in conclusion 1. For every fixed integer N>=3 there are further
   entire Helmholtz v_4,...,v_N and real-valued real analytic
   rho_(R,4),...,rho_(R,N), with rho_(R,1)=f_R,
   rho_(R,2)=g_R and rho_(R,3)=h_R, for which

       I_epsilon^(N)=(1-epsilon)U_0+epsilon p
                                      +sum_(j=2)^N epsilon^j v_j,
       r_R^(N)=R+sum_(j=1)^N epsilon^j rho_(R,j)

   give actual full complex scattered far-field difference
   O(epsilon^(N+1)) in every fixed C^m(S^2) norm. For some
   epsilon_N>0 both radial obstacles are positive, bounded,
   one-sided, smooth deformed balls, strictly nested, with
   connected individual exteriors whenever |epsilon|<epsilon_N.

   At each fixed order the common total coefficient has a
   spherical expansion sum(alpha_lm j_l+beta_lm y_l)Y_lm with
   finite azimuthal support and constants C,H satisfying

       |alpha_lm|<=C H^l, |beta_lm|<=C H^l/(l!)^2.

   Its incident part is sum(alpha_lm+i beta_lm)j_lY_lm, normally
   convergent on every compact subset of C^3. Its outgoing part
   is sum(-i beta_lm)h_lY_lm and extends smoothly to all r>0.
   The only shell resonance is l=1; the finite-step flux supplies
   its one missing real compatibility condition and the rank-five
   polynomial correction supplies the others.

3. **Endpoint-preserving finite polynomial.** For each fixed N the
   same graphs still have O(epsilon^(N+1)) far-field difference for

       I_epsilon^(N,end)=I_epsilon^(N)
                              -epsilon^(N+1)sum_(j=2)^N v_j.

   This incident polynomial is exactly p at epsilon=1. Only its
   algebraic incident value is asserted at that endpoint.

All constants, allowable small-epsilon intervals, and finite
azimuthal bands may depend on N. No uniform control as N tends to
infinity, common globally entire norm for the coefficient sequence,
convergence of a shape or incident series, or graph control at
epsilon=1 is asserted. The endpoint-preserving polynomials for
different N are not asserted to be one fixed analytic incident path.
Entire incident fields here are not claimed to have finite-measure
Herglotz representations or bounded real-space growth.

No exact equality of far fields at a nonzero perturbation, fixed
coefficient-one plane pair, or resolution of the original uniqueness
Goal is asserted. The frozen linear-incident-path obstruction is
unchanged. The direct third-order proof is PROOF.md; the complete
finite-order extension and actual boundary-residual error argument
are FINITE_ORDER_REALIZATION.md. The exact source bytes and their
roles are bound separately. No native verdict is used as a premise.

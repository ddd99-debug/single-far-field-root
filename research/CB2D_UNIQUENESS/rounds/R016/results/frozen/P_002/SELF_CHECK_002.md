# P002 author reconstruction checks

These are author checks, not an independent rebuild or proof-service result.
The entire saved derivation was reread at 2026-10-21 02:36:23 UTC. The
following are the potentially fragile calculations checked explicitly.

1. **Stream sign.** j=J grad psi gives psi_x=j_y and psi_y=-j_x.
   For the plane alone j=kd, so psi=-k(Jd)·x. At a zero wall, every
   partial_a j_b=Im(conj(q)q nu_a nu_b)=0, validating the C^1 mathematical
   current extension and its global stream construction.
2. **Wall jet.** Write U=tq+bt^2+ct^3. The PDE coefficients give
   b=-kappa q/2 and 6c=(2kappa^2-k^2)q-q_ss. The imaginary cubic term in
   conj(U)U_t is 2 Im(conj(q)c)=-omega_s/3. In the tangential current the
   metric factor supplies an additional -kappa t^3 omega, giving the
   total -2kappa t^3 omega. Thus the stream coefficient is -kappa/2 at t^4.
3. **Regularized quotient.** d(u dv-v du)=2du wedge dv, while
   d(u^2+v^2) wedge (u dv-v du)=2(u^2+v^2)du wedge dv. Subtracting the
   quotient terms leaves exactly 2epsilon^2 det(grad u,grad v)/denominator^2.
4. **Square current.** u v_x-v u_x=-4sin^3 x sin^2 y cos y and
   u v_y-v u_y=4sin^2 x sin^3 y cos x. At the center the determinant is
   0*0-(-2)*(-2)=-4. No opposite interior zero is hidden in the factorization.
5. **Outgoing flux sign and size.** Inner domain normal is -nu.
   The material-to-fluid wall imaginary flux is positive and equals
   k/(8pi k)||F_e||^2. It is 1/(8pi), whereas the polarized source
   cross-flux in (7.8) has coefficient i/(4pi).
6. **Source force algebra.** The trace of e·grad s is
   (e·nu)q-ik(e·d)p, so its pairing with conj(q) has the term
   +ik(e·d)conj(F(d)). The optical identity therefore gives
   Q_D=k/(4pi)integral(theta-d)|F|^2 with the displayed sign.
7. **Tensor algebra.** (a-b)^2+2b(a-b)=a^2-b^2. The right-hand tensor
   has trace zero, as does sym(nu tensor tau). Its transverse diagonal is
   strictly positive; the longitudinal one is its negative.
8. **Inner wall.** n=-nu, t=-tau, q_V=-q. Then
   partial_t q_V=partial_tau q and omega_V=-omega. Both tensor factors
   reverse, so the complete inner tensor contribution has one remaining
   minus sign. No false sign opposition of the two physical source moments
   survives this check.
9. **Limit order.** The outer-circle degree is zero for sufficiently large
   fixed R because p+t s never vanishes there. Only then is epsilon sent
   to zero. No interchange with R tending to infinity is used.
10. **Scope.** Neither an original scattering realization of the square
    nor absence of zero-wall concentration is proved. All two-wall
    cancellation remains explicit. The original kernel ranks remain
    arbitrary, and hidden-fluid fields remain separate.

No critical error was found in these author calculations. This statement
does not promote them to independent acceptance or to a complete branch.

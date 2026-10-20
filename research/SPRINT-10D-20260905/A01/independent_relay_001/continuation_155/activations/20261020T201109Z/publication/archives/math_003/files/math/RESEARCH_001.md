# C155 author research log 001

RH_MODE=RETHLAS_ONLY; HISTORY_VISIBILITY=V2_FULL_HISTORY. Author derivations,
not an independent acceptance. The original fixed k, d, coefficient-one p,
quartic K and its strict dilate are retained. No secondary model or verifier
is invoked. The old frozen input is read-only.

## Actual identities (reconstructed)

Let gamma=partial_nu U_D with obstacle-outward normal, and let U^0 be U_D
outside D and zero inside. Integration by parts gives
(Delta+k^2)U^0=gamma delta_Gamma. Since (Delta+k^2)Phi=-delta,
U^0-p+S_Gamma gamma is entire and outgoing, hence zero. Thus S gamma=p in D
and U_D=p-S gamma outside. A collision adds S gamma=p on the entire Sigma.
This uses the actual exterior solution, not a single-layer boundary inverse.

The spherical addition coefficient is ik. Comparing analytic radial
coefficients in r<rho r_* (without dividing at a j_n zero) gives

    integral_Gamma gamma h_n^(1)(ks) conjugate(Y_nnu) =
        (4 pi i^(n-1)/k) conjugate(Y_nnu(d)).

Consequently integral gamma t^-_nnu=c_n conjugate(Y_nnu(d)),
c_n=4 pi i^n k^n/(2n-1)!!, and
b_lm=-i k^(l+1) M_lm/(2l+1)!!. All m and the finite head remain.

## Exact two-phase linkage with an infinite tail

Write s(theta)=rho R(theta), J_Gamma(theta) for the positive surface
Jacobian and g(theta)=gamma(s(theta)theta)J_Gamma(theta). Let F be the full
unitary spherical harmonic transform, and set x_q^+=F[s^q exp(iks)g]
and x_q^-=F[s^q exp(-iks)g], for every integer q.

Let G=F A F^-1, where A=sum theta_j^4. This is the complete Gaunt matrix,
a positive self-adjoint operator with spectrum [1/3,1]. It is finite band
in degree, but its inverse and nonlinear functions are not finite band.
Define

    B=rho^2 * 2/(1+sqrt(1+4G)),
    T=B^(1/2).

These are bounded spectral-calculus operators on the complete angular
L2 space. In physical coordinates B is multiplication by s^2, T by s.
Their positive branches are fixed by the real wall. Exactly,

    G B^2 + rho^2 B - rho^4 I=0,
    x_(q+2)^+ = B x_q^+,  x_(q+2)^- = B x_q^-,
    x_q^- = exp(-2ikT) x_q^+.

Thus the phases are correlated, not independent unknown sequences.
exp(-2ikT) is unitary for real k. Its polynomial expansion has the rigorous
operator-norm tail, with S=rho Rmax,

    ||exp(-2ikT)-sum_(j=0)^N (-2ikT)^j/j!||
       <= exp(2kS)(2kS)^(N+1)/(N+1)!.

Equivalently x_q^-=sum_j (-2ik)^j x_(q+j)^+/j!, absolutely in the full
angular L2 space. The same estimate multiplied by ||x_q^+|| controls its
tail. This is a new explicit linkage and tail calculation, not a proof of W:
ordinary norms of T^l still have root S. The inner Hankel equations give
only degree-diagonal combinations of different q rows. Recovering positive
moments from those combinations still requires a weighted estimate and
the actual outer trace. No recurrence inversion has been assumed.

## Coordinator characteristic input: checked consequence and limitation

For Z=(a+ib,a-ib,0), f(z)=4z^3+2z. Differentiating P(Z)=0 gives
2 Re[f(a+ib)(a'+i)]=0. At the stationary point of a-b, a'=1, so
Re f=Im f. Therefore sum P_j(Z)^2=2 Re(f^2)=0. Smoothness of the
complex quartic implies f is nonzero there. If f=c(1+i), the characteristic
line Z+t grad P meets real space at t=-b/c and at the point
(a-b,a-b,0)=(c_*,c_*,0), of radius r_c. This is a real focal-point
interpretation of the path constant, not a density singularity theorem.

Under scaling the corresponding point has radius rho r_c. An independently
proved upper bound limsup ||M_l||^(1/l)<=rho r_c would pay strict W because
rho<1; at rho=1 it supplies no strict inequality. The characteristic-point
calculation itself contains neither a bound on the actual Cauchy density,
a proof of global continuation, nor a summable all-mode tail.

## Screened ideas not promoted

1. A polynomial surface recurrence alone permits both radial algebraic
   branches. The actual positive s fixes the positive branch. Selecting it
   does not improve the ordinary operator radius rho Rmax.
2. Analytic boundary regularity gives a local collar, not the specific
   radius rho r_c. Globalizing from a characteristic point would require
   a separate continuation theorem for this quartic and these actual data.
3. A possible angular-energy improvement using the nonconstant radial
   function was noticed: f=A-1/3, Delta_S f=16/3-20f, and
   |grad_S f|^2=16(sum theta_j^6-A^2). This is parked, not substituted for
   the main two-wall task. No new physical exclusion is claimed from it.

## Next carrying step

Insert the full outer-wall trace as an equation on this same g and obtain
an actual correlated estimate with root smaller than r_c. This has not
been done in this log. The domain remains the curved region (R), not a
rectangular relaxation.

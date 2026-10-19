# R009 B — saved intermediate calculations

RH_MODE=RETHLAS_ONLY. History-aware; only supplied input and copied references in this workspace. Requested gpt-6-astra/ultra; actual backend weights UNKNOWN. No new model, subagent, verification service, Goal, Git, control, or shared configuration action.

## A. Actual loop calculation

Let sigma be the lifted exchange-conjugation on the original S, s0 a physical outer-wall point, gamma the positively oriented physical outer-wall loop, and s1 an interior point of the given actual mixed collar. Choose a piecewise smooth path alpha:s0->s1 within S. Then c=alpha^{-1}*gamma*alpha is an actual closed loop based at s1; both original phases vanish throughout and the normalized germ returns. Since a0 is inside the inner and outer materials,

    wind_c(z-a0)=1, wind_c(w-bar a0)=-1,
    integral_c dR=0.

The analogous path beta=alpha^{-1}*gamma*(sigma alpha) joins s1 to sigma(s1), not s1 to itself. beta*(sigma beta) is homotopic through actual paths to alpha^{-1}*gamma^2*alpha, since sigma gamma=gamma pointwise. Its winding is (2,-2). The bounded-base bound is compatible with every one of these compact paths. It does not close a projected traversal of the inner wall or identify its root/germ.

## B. Exact outgoing annihilator computation

On each real original wall use positive arclength, outward material normal nu, tangent tau, tau'=-c nu, nu'=c tau. Put a=d.nu, b=d.tau, q=partial_nu U. Since U=0 and (Delta+k^2)U=0,

    Hess U(tau,tau)=c q,
    Hess U(nu,nu)=-c q,
    Hess U(nu,tau)=q'.

For V=(d.grad-ik)U, the exact original p satisfies (d.grad-ik)p=0; V is outgoing, with far field ik(d.theta-1)F. The actual traces are

    V=a q,
    partial_nu V=b q'-c a q-ik q.

With the project's far-field normalization, Green's identity gives, separately on each wall,

    integral [a b Im(bar q q')-k a |q|^2] ds
      = k^2/(8 pi) integral_(S^1) (1-d.theta)^2 |F(theta)|^2 dtheta >0.

The right side is strictly positive since the original scattered far field is nonzero and continuous. On the true annulus, the same V has these two nonzero boundary traces. Its flux equality exactly subtracts the two displayed identities. No homogeneous Dirichlet radiation uniqueness can be applied to V. The angular factor a changes sign on every smooth Jordan wall, and the density-phase term has no supplied sign.

This is a substantive second computation but only method diagnosis (D), not a new exclusion or an improved common-source estimate. The final derivation will retain the associated nonlocal boundary equation rather than claim the common positive quantity is contradictory.

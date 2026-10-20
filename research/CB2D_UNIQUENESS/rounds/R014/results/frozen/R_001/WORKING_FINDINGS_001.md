# R014 R: immediate calculation record

RH_MODE=RETHLAS_ONLY. History visibility: supplied targeted packet only; no P/C drafts received. Evidence: AUTHOR/PARTICIPATING, not independent final acceptance. MODE=TERMINAL_DUAL_TRACK. Original fixed k,d and coefficient-one plane retained. Backend weights UNKNOWN. No memory/search retry, nested role, Git, Goal, service or configuration operation.

## A concrete actual-rhs adjoint obstruction

Let D lie strictly inside the Jordan interior of Sigma. Write Gamma=boundary D, U=U_D, T=U|Sigma, b=partial_nuSigma U, q=partial_nuD U. Let E send a complex Dirichlet datum on Gamma to the trace on Sigma of its outgoing exterior solution. Let Lambda=Lambda_out,Sigma, with the material normal pointing into the exterior, and let Lambda*=Lambda_in,Sigma be its complex L2(ds) adjoint.

Green's identity, with all boundaries retained, gives for every outgoing solution w with inner trace f:

    (E f, b-Lambda* T)_Sigma = (f,q)_Gamma,
    E*(b-Lambda* T)=q.                         (A1)

Here (u,v)=integral u conjugate(v). Thus for the actual real shape derivative A h=E(-h q),

    phi0=i(b-Lambda* T),
    Re(A h,phi0)=0 for every real h.            (A2)

The original current flux gives Im(T,b)=0. The outgoing field with trace T on Sigma is U_D-U_Sigma outside Sigma, so

    Q(T):=Im(Lambda T,T)
        =||F_D-F_Sigma||^2/(8 pi) >= 0,
    Re(T,phi0)=Im(T,b-Lambda* T)=-Q(T).          (A3)

Q(T)=0 iff T=0 by exterior uniqueness. Consequently:

    A h=-T with real h is impossible whenever T is nonzero. (A4)

This is an exact obstruction for holding the trial wall fixed while asking one real inner-shape Euler derivative to cancel the entire finite residual. It does NOT exclude a nonlinear shape path, a projected nonlinear iteration, or jointly moving walls.

For the full equation A h+g b=-T, real g must instead pay

    integral_Sigma g Im[b conjugate(Lambda* T)] ds=-Q(T).   (A5)

This is a necessary scalar condition, not a complete range criterion. It may be soluble for g. At a true zero wall T=0, (A2) reduces to phi0=i b, and the projected derivative has the familiar zero-mean compatibility. Away from a zero wall, replacing phi0 by i b deletes the Lambda* T term.

## All annular resonances

For every psi in the entire Dirichlet kernel of A=interior(Sigma)\closure(D), let alpha=partial_nuD psi and beta=partial_nuSigma psi. Green gives

    (T,beta)_Sigma=0,  E* beta=alpha.            (B1)

The first equation is identically forced by the existing U, whether or not T vanishes. It cannot alone obstruct the actual rhs. A candidate correction must satisfy

    integral_Gamma h q conjugate(alpha)
      - integral_Sigma g b conjugate(beta)=0.   (B2)

No resonance is deleted; (B2) is necessary for a local annular solution and still does not supply outgoing matching. For an exact zero wall, psi=i U|A supplies beta=i b and alpha=i q, the flux cokernel already included above.

## Next calculations

Complete the phase/divisibility treatment at b=0, the full real adjoint, the all-mode disk radius/shape calibration, and the exact scope of the C095 transfer failure. The initial disk formulas already retain every Hankel mode; no numerical root or terminal pair is claimed.

Terminal verdict for this record: CHECKPOINT.

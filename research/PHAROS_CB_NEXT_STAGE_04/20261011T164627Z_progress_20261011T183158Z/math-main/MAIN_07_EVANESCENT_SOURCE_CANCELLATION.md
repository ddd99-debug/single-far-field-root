# Main: what inserting the actual inner source does to the cap moment

2026-10-11 18:12 UTC. EXPOSED / UNVERIFIED main synthesis, not a fact.
Same original hypothetical strictly nested pair and notation of the complete
N19 SUPPORT_PLANE_PROBE. This note uses that author manuscript as advice;
it does not promote its trace or Fourier claims to accepted premises.

Let z=t-t0, E be the whole regular bottom slice, K the whole upper material
cap and Sigma its original outer wall, with outward material normal nu.
For a horizontal unit vector e and tau>k put

    alpha=sqrt(tau^2-k^2),
    v_tau(y,z)=exp(-i tau e.y) sinh(alpha z)/alpha.

Then (Delta+k^2)v_tau=0, v_tau=0 on the bottom and its bottom outward
normal derivative is -exp(-i tau e.y). This is a mathematical test only,
not an additional physical incident field. Green's identity with any smooth
Helmholtz solution w on a neighborhood of the whole closed cap gives

    integral_Sigma v_tau partial_nu w
      = integral_Sigma w partial_nu v_tau
          - integral_E w(y,0) exp(-i tau e.y)dy.                 (1)

The finitely many local edge charts can be handled by the same piecewise
smooth cap formula; all components and every bottom piece are retained.
For the actual U, its zero outer trace reduces (1) exactly to S_Sigma=-hat u.

There is a useful check BEFORE claiming an exponential lower bound from the
new source insertion. The positive separation from Gamma_- means that each
w(X)=Phi_k(X-Y), Y in Gamma_-, is smooth and homogeneous near this entire
cap. The actual plane p has the same property. Apply (1) separately to p
and to every such kernel and integrate the latter against the COMPLETE q.
For each fixed tau all integrals are finite and source separation justifies
the interchange. With U=p-integral_Gamma- Phi_k q and r=partial_nu U,

    integral_Sigma v_tau r
      = integral_Sigma [p-integral_Gamma- Phi_k q] partial_nu v_tau
          - integral_E [p-integral_Gamma- Phi_k q] exp(-i tau e.y)
      = -hat u(tau e).                                        (2)

Thus inserting the actual q/r relation does not itself add an independent
moment constraint: the putative large cap terms cancel through the actual
outer zero trace. It is possible that a NEW quantitative estimate using
source separation excludes this cancellation, but that estimate must be
proved independently. Pointwise sinh growth, one favorable cap patch, or
an assumed fixed-sign conormal density cannot supply it. Smoothness of the
original wall does not guarantee a nonvanishing complex stationary-phase
contribution; even a unique real height maximum retains tangential
oscillation. No such assumption may be added silently.

This is not a proof that the physical separation estimate is false. It
identifies the exact cancellation any proposed lower bound must overcome.
Neither SP nor the whole-component TW inequality is proved or refuted.
General N/X/CB/SC remain OPEN. No physical counterpair or new geometry,
frequency, direction, density, radius, mode or root is introduced.

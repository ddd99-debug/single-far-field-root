# Timely working derivation: signed actual-field gauge

AUTHOR / UNVERIFIED. This is separate from the frozen N11 submission.
Accepted predecessors used: ccec61f8b1a236b2 and9777c4cd61c4e2fd.
MAIN21 supplies the question, not a correctness premise. Same smooth
real h in ker A, same complete actual U and v=v_h, original full Omega.

Set S=|U|^2, T=|v|^2, J=Im(conjugate(U)grad U),
J_v=Im(conjugate(v)grad v), and S_tau=S+tau^2, tau>0.
Define P_tau=grad S/(2S_tau), Q_tau=J/S_tau, and

 F_tau=Re(conjugate(v)grad v)-T P_tau,
 E_tau=|grad v-v(P_tau+i Q_tau)|^2,
 C_tau=-2Q_tau dot J_v+2T|Q_tau|^2,
 D_tau=tau^2 T[|grad U|^2/S_tau^2+k^2/S_tau].

Direct expansion using Delta S=2|grad U|^2-2k^2 S gives the exact
smooth identity ON THE COMPLETE CLOSED SHELL

 div F_tau=E_tau-C_tau-D_tau.

At U=0, grad S=J=0, so F_tau dot nu_Omega is exactly
Re(conjugate(v)partial_nu_Omega v) on BOTH original walls.
For every real smooth psi on closure(Omega),

 integral psi^2 E_tau
  =integral_boundary psi^2 Re(conjugate(v)partial_nu_Omega v)
    -2integral psi F_tau dot grad psi
    +integral psi^2(C_tau+D_tau).

For psi=1 the combined left integral E_tau-C_tau-D_tau equals
integral(|grad v|^2-k^2|v|^2), independently of tau. Neither C_tau nor
D_tau is removed. Their full physical source kernels follow by putting
v=-integral hqP and grad v=-integral hq grad P everywhere in these formulas.

Unlike a zero-free-patch quotient, this regularization is smooth at every
interior zero and at every point of both original walls. For fixed smooth
h all terms are L1, bounded explicitly by C(1+tau^-2)||v||_H1^2.
Boundary-distance cutoffs rho_±/sigma have an exact flux error
-2integral psi_sigma F_tau dot grad psi_sigma. In a fixed collar it tends
to the sum of BOTH actual wall fluxes with O(sigma(1+tau^-2)) error.
Thus sigma=o(tau^2) is a controlled simultaneous boundary cutoff.

For an interior distributional limit, log(S+tau^2)->log S in L1_loc.
This can be proved by a finite-order real-analytic sublevel estimate at
each point, without assuming regularity or capacity of the zero set.
Therefore F_tau -> (grad T)/2-(T/2)grad log S in distributions and the
COMBINED E_tau-C_tau-D_tau has that divergence limit. Individual terms
need not converge. No boundary trace for that limiting distribution is
inferred; the actual full-shell flux is fixed by the finite-tau identity.

At a noncritical outer patch, write n<0 for material-normal distance,
U=n r-(H_geom/2)n^2 r+O(n^3), v=w+n zeta+O(n^2).
The unregularized real quotient flux is

 F_n=-|w|^2/n-Re(conjugate(w)zeta)+(H_geom/2)|w|^2+O(n).

Its truncated-wall singular flux is |w|^2/sigma. At an actual regular
divisor w=r0 c, c_j=-integral h M_j; hence this term retains the real
source quadratic |r0|^2 c^2. The phase equation makes c real but does
not remove that term. Expansions here are uniform only away from r=0;
the global tau regularization, not an illicit interchange of limits,
handles the critical set.

Still to finish: fully justify the cutoff error and distribution topology,
derive the normal-current coefficient retaining all reciprocal-unit terms,
and calibrate E_tau/D_tau and the source traces on actual translations.
No new fact or automatic source-annihilation result is claimed.

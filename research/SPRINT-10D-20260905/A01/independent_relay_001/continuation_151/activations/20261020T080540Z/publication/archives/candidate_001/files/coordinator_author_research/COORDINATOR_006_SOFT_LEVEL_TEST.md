# Coordinator 006 — test the actual soft level rather than impose P on it

COORDINATOR_RESEARCH. This is a concrete repair to the level-surface mismatch in the same period test, not a new accepted source domain.

On an unchanged analytic soft-graph region, in the original real orthonormal coordinates about A, write

    F_e(h,xi,eta)=(h, xi+i theta_e(h), eta),
    theta_e(h)=(h+sqrt(h^2+e^2))/2, e>0 fixed.

Its Jacobian has determinant one. On compact real h intervals, `0<theta_e'(h)<1`.
The analytic complexification is taken only in an actually justified neighborhood of that real interval; it is not entire (the square-root branch points are retained).
If the original real level is `P(A+h nu+xi t+eta l)=-mu`, its ACTUAL complex soft level is

    P_e(S)=P(A+F_e^{-1}(S))=-mu,

with all translations/frame changes accounted for. It is not `P(S)=-mu`.
At its real-parameter points, let n be the real nonzero gradient of the original real level and put `n_e=(DF_e)^(-T)n`.
Directly,

    (DF_e)^(-1)(DF_e)^(-T)
      = [[1,-i theta',0],[-i theta',1-theta'^2,0],[0,0,1]],
    Re(n_e dot n_e)=n_h^2+(1-theta'^2)n_xi^2+n_eta^2>0.

Thus at those actual finite-e soft-level points its complex normal is NOT null. A nonzero null q-incidence vector cannot be proportional to it. On a fixed compact real soft patch there is consequently a calculable positive angle margin for the two-row horizontal system. This only treats the fixed positive softening, not the hard limit.

Please test whether this repaired surface, together with the actual two-wall traces supplied by the full old atlas, helps construct or continue the COMPLETE period representative. It may only pay an old local region; that must be stated.
Do not apply this analytic level to N's arbitrary smooth strip cutoffs, rim transitions or nonanalytic source patches without constructing their separate charts/comparison chains. All of those remain required.
The original gamma_D, actual fields, fixed disk and prescribed boundaries do not change.
The source radius, all complex critical points reached later, accumulated displacement and branch jumps still need payment.

This algebra repairs the invalid substitution `soft graph subset {P=-mu}`. It does not by itself provide the desired initial cycles or a new carrying interval.

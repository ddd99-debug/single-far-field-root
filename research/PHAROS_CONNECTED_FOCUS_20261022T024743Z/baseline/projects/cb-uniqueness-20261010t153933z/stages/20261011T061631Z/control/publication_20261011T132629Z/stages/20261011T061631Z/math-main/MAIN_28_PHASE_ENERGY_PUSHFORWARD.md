# Main28 — an actual phase-energy measure and its unpaid source variation

MAIN / UNVERIFIED proposed next global-consumer probe, same stage.
This uses the ORIGINAL double-Dirichlet field U, not a newly prescribed
shell eigenfunction. No novelty, accepted fact or uniqueness is claimed.

Let C be a connected component of {U!=0} in the original bounded shell.
Put S=|U|^2, J=Im(barU gradU), and omega=U/|U| on C. Define the finite
positive phase-energy measure by

    nu_C(E)=integral_(x in C, omega(x) in E) |J|^2/S dx.

Finiteness is immediate from |J|^2/S<=|gradU|^2 on C. The integrand
is set to0 outside C; no assertion about regularity of its boundary
or zero-set measure is needed. Its total mass is nonzero for an ACTUAL
pair: otherwise J=0 on C, so U has constant phase locally, and connected
actual exterior continuation contradicts the fixed unit plane at infinity.

For any smooth real periodic function f on the phase circle, use the
whole-shell divergence test

    phi_epsilon=chi(S/epsilon^2) f(omega) on C, zero off C.

Here chi is the same cutoff0 below1 and1 above4 as the component-period
argument. It vanishes near both complete walls and near the boundary
of C. Its derivative has finite norm for fixed epsilon because
|grad argU|<=|gradU|/epsilon on the support. The exact test gives

    integral_C chi(S/epsilon^2) f'(argU) |J|^2/S
      =-integral_C f(omega) J.grad chi(S/epsilon^2).       (1)

The right side is bounded by C_f integral_{epsilon<=|U|<=2epsilon}
|gradU|^2, tending to0 by dominated convergence. The left integrand
is bounded by ||f'|| |gradU|^2. Therefore

    integral_circle f'(theta) dnu_C(theta)=0.              (2)

Every smooth periodic function of zero mean is a derivative of a smooth
periodic function, by direct integration over one period. Hence

    nu_C = [nu_C(circle)/(2pi)] dtheta.                    (3)

For completeness equality against smooth tests implies equality of
finite measures: continuous periodic tests can be uniformly approximated
by piecewise-linear interpolation followed by periodic smoothing; their
integrals converge uniformly against finite measures. No unexamined
spectral or harmonic-analysis theorem is being invoked. Formula(3)
is thus a complete elementary original-field necessary condition at
AUTHOR status. In particular every phase arc receives strictly positive
phase energy; nonzero phase winding is compatible with this conclusion.

The proposed NEW question is whether varying this quantitative identity
in the ACTUAL source v_h can produce a constraint beyond the fixed-loop
identity d Im(v_h/U). That does NOT follow from(3). U+epsilon v_h is
not asserted to stay double-Dirichlet, to have fixed nodal components,
or to be an exact equal-data shape path. A lawful first variation must
retain both original boundary fluxes, the cutoff near every zero and
the complete qP source. Regularized identities can be differentiated
before a limit, but interchange of variation and the |U|-cutoff limit
requires estimates, especially on N13's critical layer.

For a prospective calculation, on U!=0 write v_h=U(A+iB).
Then delta S=2SA, delta J=W_h=S gradB+2AJ, and direct algebra yields

    delta(|J|^2/S)=2A |J|^2/S+2J.gradB,
    delta f'(argU)=f''(argU) B.                          (4)

These are pointwise identities only. Their integrability at zeros,
domain changes and boundary terms are NOT assumed. A cancellation
leaving an identity for all sources is an admissible negative outcome;
it must be shown with the actual errors, not inferred by a formal
global integration by parts. No extra standalone spectral lemma,
source construction or submission of this advice is requested.

## Additional main identity13:14UTC — pointwise on U!=0 only

Let mu=|J|^2/S and W=S gradB+2AJ. Since divW=divJ=0, the entire
first-variation density from(4) is exactly

    f'(theta)[2A mu+2J.gradB]+f''(theta)B mu
      =div[f(theta)W+f'(theta)B J].                    (5)

Indeed gradtheta=J/S, so W.gradtheta=J.gradB+2A mu;
differentiating the second product adds J.gradB and f''B mu.
The flux BJ satisfies |BJ|<=|gradU| |v_h| wherever U!=0. This is
a boundedness estimate, not proof that its flux across every shrinking
zero cutoff vanishes. At an original noncritical wall, phase compatibility
makes B bounded and J->0; at a critical wall point gradU=0, the displayed
bound tends to zero. Thus for smooth phase-compatible sources BJ extends
continuously by0 to both original walls. Interior zeros and the exact
cutoff limit still need treatment; no dominated derivative/limit
interchange is assumed. The flux form is a useful precise starting point
for the same existing N14 probe, not an additional task or submission.

Same T0/Goal/project/model. Research reserve14:18:05.888300UTC;
absolute STOP14:21:05.888300UTC. General N/X/CB/SC OPEN.

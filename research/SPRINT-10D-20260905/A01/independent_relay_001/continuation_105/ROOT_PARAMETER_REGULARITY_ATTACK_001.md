# Author-level regularity attack, not a proved premise

Current C105 root notes, 2026-10-03. No independent acceptance is attached.

The original analytic_foundations complex-Q lemma and selected iteration give the
full step estimate e_next <= C delta^-40 e^2, geometry increment <= C delta^-15 e,
and delta_n=delta0 2^(-n-1). Their explicit convergence proof establishes only
continuity. A genuine parameter-regularity upgrade needs additional bounds.

Two possible proofs deserve a direct test on those actual operators:

1. Complexify the REAL parameters/geometry coefficients, extending coefficient
reflection by its formal real-analytic continuation (not by conjugating a moving
complex parameter). Check whether one fixed small external (t,u,chi) polydisk can
support EVERY iteration. The apparent obstruction is the complex-Q local disk
|log Q-log Q_center|<c delta_n. A shrinking disk at each iteration does not suffice.
One must either prove that its center can be the complex current Q_n, with uniform
complete normalized inverse bounds and real-projection/flux continuation, or avoid
this route. The exact normalized spherical multiplier has uniformly bounded
Q derivative; the complete reflected high operator, not that single multiplier,
must satisfy the required holomorphic bound. Uniform analytic convergence on a
proved common disk would then imply true analytic parameter limits by Banach-valued
Cauchy integrals. It is not legitimate to invoke this conclusion first.

2. Stay on real parameters and establish finite-order differentiated recurrences.
In a fixed smaller limiting positive width, show actual residual/step derivatives
have finite polynomial delta losses. Schematically, with state x_n and residual R_n,
the target is a bound of the form
|D R_next| <= C delta^-K (e_n |D R_n| + e_n^2(1+|D x_n|)),
with the analogous second-order quadratic recurrence and
|D increment_n| <= C delta^-K(|D R_n|+e_n(1+|D x_n|)).
The exponent K and coefficients must be derived from the complete physical step,
not postulated. Its cancellation is a differentiated full first-order restoration
identity, with transported tangential residual and weighted flux retained. The
double-exponential e_n can dominate any fixed 2^(Kn) loss, but that summability
alone does not prove these recurrences or parameter differentiability.

Either route must retain variable Q, actual controls Q_j(u,chi), physical outgoing
inner solution, both whole walls, normals/area/coordinate factors and actual center.
This note identifies the precise nonautomatic arrow; it is not a generic
analytic-iterate argument and does not assert G1, a simple core root, G2 or an endpoint.

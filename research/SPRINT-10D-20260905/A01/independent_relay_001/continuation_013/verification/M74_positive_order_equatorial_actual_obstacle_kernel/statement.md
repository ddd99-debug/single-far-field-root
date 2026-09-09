# Hemisphere spectral support and whole bounded zero boundaries

Date: 2026-09-09. Device A, bounded author-side research. Required preset: Astra / ultra. The orchestration context required this preset; this worker has not independently audited the backend identity. No Device B, additional native verifier, nested team, goal, Git, or publishing operation was used.

## Assigned question: unresolved in its stated generality

Fix the original k > 0. Let g be a nonzero complex distribution on S^2, acting complex-linearly, with support in {omega dot v >= a}, where |v|=1 and a>0. Set W_g(x)=g(exp(i k x dot omega)). Can W_g vanish on the entire boundary of a nonempty bounded C-infinity domain?

This packet does not prove impossibility or give a counterexample under that strict-hemisphere hypothesis. In particular it does not settle the case of arbitrary Dirichlet multiplicity, or the general finite-measure/finite-atomic cases. It proves the following exact condition tests.

## T1. Closed-hemisphere distributions admit whole analytic zero boundaries

Put N=100. In the equatorial chart

    omega(s,phi)=(sqrt(1-s^2) cos(phi), sqrt(1-s^2) sin(phi), s),

define the finite-order distribution

    g_N(psi) = (1/(2pi)) integral_0^{2pi}
        sum_{m=0}^N [partial_s^{2m} psi(omega(s,phi))]_{s=0}/(2m+1)! dphi.

This definition only uses derivatives at s=0, so no chart choice at the poles occurs. The distribution has mass one, support exactly the equator {omega_3=0}, and is not a finite complex measure. In particular its support lies in a closed hemisphere, but in no strict hemisphere.

Its entire Helmholtz field W_N=W_{g_N} is real on R^3. There exist two real-analytic radial graphs

    |t_j(theta)-j pi|<1/4,    W_N((t_j(theta)/k)theta)=0, j=1,2,

bounding nested bounded analytic star-shaped domains O_1 and O_2 with connected exteriors. W_N is strictly negative in O_2 minus closure(O_1). These are complete zero boundaries, not local zero patches.

## T2. The same construction gives a precise actual geometric kernel test

For the physical sound-soft far-field operators at this same k, extended linearly to angular distributions,

    ker_{D'(S^2)}(F_{O_1}-F_{O_2}) = span_C{g_N},
    ker_{finite complex measures}(F_{O_1}-F_{O_2}) = {0}.

Thus actual analytic obstacle pairs can have a closed-hemisphere-supported distributional difference-kernel vector of positive order, while no nonzero finite measure lies in that kernel. Every coefficient-one plane wave, in every direction d, distinguishes these particular obstacles. This is not an original equal-data counterpair.

## Reusable facts, not new terminal successes

1. A whole zero boundary at a one-dimensional Dirichlet eigenspace forces W_g to have constant real phase and supp(g) to be antipodally symmetric. It excludes strict-hemisphere distributions. For finite measures it also excludes closed-hemisphere support, since the remaining equatorial measure gives a field independent of x dot v.
2. Every fixed bounded Dirichlet eigenspace has zero compressed momentum. Strictly positive directional plane-wave spectrum does not imply nonnegative momentum on an arbitrary bounded region: an exact two-atom example below has negative momentum throughout a ball.
3. Strict-hemisphere finite measures can have smooth local zero patches: exp(i k a z) sin(k sqrt(1-a^2) x), 0<a<1, has whole zero planes. The bounded-whole-boundary condition cannot be replaced by a local zero patch.

## Original-target limitation

An entire W_g and a physical exterior total field U_D^g are different objects. Equality of two obstacle far fields yields a Dirichlet eigenfunction by restricting U_D^g to a bounded difference region; it does not make that physical total field an entire strict-hemisphere wave. Even if the assigned strict-hemisphere conjecture were proved, that missing extension would remain. In fact an entire Helmholtz extension of a coefficient-one physical total field agreeing on the whole connected exterior would make its scattered difference an entire outgoing field, hence zero, contradicting the nonvanishing plane wave on the obstacle boundary. This packet gives no new exclusion of delta_d from every original difference kernel.

The complete proof, failed implications, source-reading scope, execution record, and resumable state accompany this statement. All claims remain author-side candidates until separately checked by the controller; no native verification is claimed.

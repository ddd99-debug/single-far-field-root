# Main27 — fixed-loop phase periods do not constrain the linear source

MAIN / UNVERIFIED, same stage. This is an exact check of the current
original-pair period consumer, not a detached spectral lemma or a new
physical construction. No novelty, fact or general exclusion is claimed.

## Actual data and complete source

Use the original strict nested pair and actual U from accepted
ccec61f8b1a236b2. For any real smooth inner control h, let v_h be its
actual outgoing shape-response field, retaining the COMPLETE qP source
and every original wall. It need not lie in the phase-compatible kernel
H, and no outer control or equal-data shape path is assumed below.
On compact fluid sets the source integral and its derivatives are
bounded by a constant times the source norm, as in the accepted control
and analytic lifting facts. Let gamma be a closed piecewise C1 curve
in the actual shell with U nonzero along gamma.

Define, only in a neighborhood of this fixed curve,

    U_epsilon=U+epsilon v_h,    epsilon real.

This is a local PDE linear combination used as a test. It is NOT asserted
to be the exact total field of a deformed obstacle or a matching pair.
Since min_gamma|U|>0 and max_gamma|v_h|<infinity, U_epsilon is nonzero
on gamma for |epsilon| sufficiently small. These statements hold for
every h, before imposing A h=0 or analytic divisor compatibility.

## Exact variation and integer period

The phase form is alpha_epsilon=Im(dU_epsilon/U_epsilon). Direct
quotient differentiation gives

    d/depsilon alpha_epsilon|_0
      =Im(dv_h/U-v_h dU/U^2)
      =d Im(v_h/U).                                 (1)

The function v_h/U is single-valued near the entire curve. Consequently

    d/depsilon integral_gamma alpha_epsilon|_0=0.     (2)

More strongly, integral_gamma alpha_epsilon lies in2pi Z and is
continuous in epsilon while U_epsilon remains nonzero on gamma, so it
is exactly constant on that interval. The integer assertion follows by
covering the curve by finitely many local phase charts and summing the
argument increments. No global real phase on the nodal component is
needed; its nonzero period is fully compatible with(1).

For h in a bounded source ball, compact-source estimates give a common
small epsilon interval on a chosen curve. This does not give a uniform
interval for curves approaching U=0: min_gamma|U| may tend to zero.

## What this pays and what remains

The operator's complete componentwise necessary condition says that
EVERY nonzero component of an actual bounded double-Dirichlet U carries
some nonzero integer phase period. That statement is not contradicted.
But its fixed-loop infinitesimal period tests vanish for ALL h, even
outside H. They therefore cannot establish the missing real qP moment

    c_h(s,0)=-integral h Re(qP/r0)(s,0)=0

on H0 at an actual regular divisor, nor the all-factor remainder
inclusion of9777c4cd61c4e2fd. A test with identically zero variation for
all controls supplies no source-selective restriction.

Any useful topological transfer must instead control what happens near
the entire zero set or on moving loops, with explicit uniform errors,
or obtain an independent constraint on the original component periods.
N13's actual critical imaginary layer is relevant precisely there; its
matching energy/current coefficient cannot be discarded. No global
bound follows from (2), and no actual equal-data family is supplied by
the equality of first shape derivatives in ccec. The latter would be an
additional unpaid nonlinear continuation arrow.

This check uses no external theorem beyond elementary phase charts and
the already accepted actual-source setup. It preserves every source,
both complete walls and every interior zero by limiting its fixed-loop
claim to its explicitly nonzero neighborhood. It deletes no global
error and proposes no new submission or author task.

N/X/CB/SC remain OPEN. Same reserve14:18:05.888300UTC and absolute
STOP14:21:05.888300UTC; no subsequent stage.

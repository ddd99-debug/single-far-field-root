# Main03 — lowest order and finite-jet endpoints

Stage09, 2026-10-13 07:22 UTC. Exposed main hand calculation; not an
independent reconstruction or accepted fact. No computational experiment.

## Lowest allowed origin n=2

The column construction never requires inversion by n-2. Its inverse
Laplacian denominators are 4(n+1), 4(n+2), and 8(n+1); the period row also
uses n+2, n+3 and the nowhere-zero tau. All are lawful at n=2.

The frequency n-1 in W_(n+3) is then 1, so both its real harmonic modes
still exist. At the final projection, frequency n-2 is 0: H_0=0 but C_0=1.
This constant cosine mode must be kept. Direct integration gives

    integral_0^(pi/2) sin(6 theta) C_0 dtheta = 1/3
        = (n+4)/(6(n+1)) at n=2.

For arbitrary positive even n, product-to-sum gives

    integral sin((n+4)theta) C_(n+2) dtheta
        = 1/2 + 1/[2(n+3)] = (n+4)/[2(n+3)],
    integral sin((n+4)theta) C_(n-2) dtheta
        = 1/6 + 1/[2(n+1)] = (n+4)/[6(n+1)],

where every integral has endpoints 0 and pi/2. The second computation
continues to n=2 without dropping or halving C_0. The projections of H_n,
C_n and H_(n+2) vanish. Falling-factor coefficients containing n-2 vanish
when they encode nonexistent higher derivatives; they are not denominators.
The odd degree n+3 harmonic ray-value map remains invertible because its
sine endpoint is -(-1)^(n/2), never zero. Thus no low-order exception is
licensed by the displayed finite-section operations.

## A finite transverse origin does not assume analytic walls

For a nonzero physical real projection, let u_alpha(s) be each transverse
Taylor coefficient along the whole smooth closed curve. If every such
coefficient were identically zero, every tangential derivative of every
u_alpha would be zero at any fixed curve point. The smooth coordinate map
then makes the full ambient one-sided jet zero there. This contradicts the
accepted finite-boundary-order entrance from 2c98210dc59fde04. Consequently
the set of transverse degrees with a nonzero coefficient section is a
nonempty subset of the nonnegative integers, and it has a minimum.

At that minimum, lower coefficient sections vanish identically, including
all of their tangential derivatives. The leading transverse polynomial is
therefore harmonic and zero on both perpendicular rays. Degree zero and
one are excluded, and precisely positive even degrees admit a nonzero
multiple of H_n. The e134 transport, after the frame conversion in MAIN01,
then makes its scalar amplitude either identically zero or nowhere zero.
This is an argument about finite derivatives, not convergence of a Taylor
series, realization of a formal solution, or extension across material.

For two physical projections of the same least degree, real constant
cancellation eliminates their common h_n coefficient section everywhere
on the curve, not only at one point. The difference remains a nonzero
physical projection by the fixed unit plane-wave asymptotics. Applying
the preceding minimum argument afresh gives a strictly higher finite
origin. This is the precise reason one-dimensional kernels at each degree
can be used here without assuming the entire formal tower has dimension one.

## Scope of this check

These endpoint checks supplement MAIN01–02. They do not establish the full
all-n lower-jet coefficient collection; that remains the author/independent
comparison obligation. No claim is made for the double-degenerate branch,
twist zeros, other angles, N, or general CB/SC.

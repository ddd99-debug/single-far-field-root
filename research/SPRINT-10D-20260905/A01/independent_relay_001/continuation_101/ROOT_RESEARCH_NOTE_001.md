# Author input: a physical countertest for large-centre escape near the seed

Exploration only, not an accepted theorem and not the main C101 success. This tests the zero-extra-control centred source on an actual exact state; it does not posit a positive-t state or a plane endpoint. No numerical computation.

Let M_0 be the complete mismatch operator for the concentric C095 seed balls and let p_-=exp(-ix3). For degree l its diagonal regular mismatch is D_l=j_l(b)-H_l(b)j_l(a)/H_l(a). The radial energy argument shows D_l is nonzero if l(l+1)>b^2. Choose one such even degree and one such odd degree. The two projections of M_0(C_+p+C_-p_-) are nonzero multiples of C_++C_- and C_+-C_-. Therefore this actual two-plane response has a positive lower bound c_0 (|C_+|^2+|C_-|^2)^(1/2) in any declared trace Hilbert norm retaining both projections. This is not a freely assigned matrix: both entries come from the exact physical spherical mismatch.

In a fixed separated analytic chart where the complete forward operator is continuous, the same lower bound persists, with c_0/2, on sufficiently small actual deformations of the two balls. Only a forward bound is needed; no full real shape inverse is assumed. A uniform M bound in the source-to-trace norm is also needed and is only asserted within that chart.

For the true finite l=0,3 source, the fixed-complex-ball expansion for either sign of real z is

    q_z=z^(-1)[A_+p+A_-exp(-2iz)p_-]+O_XL(|z|^(-2)).

The sign-negative expansion is obtained from r=|z|-x3+O(1/|z|) and P3=-1+O(|z|^-2). The constants are those in C100 SOURCE_CENTER_COST_CHECK. In the prescribed lambda cylinder |A_-| has a uniform positive lower bound. This is a complete-field expansion, with its actual response remainder bounded by the chart's M bound.

At an actual zero-extra-control affine state, 0<t<1, epsilon=1-t, M_Phi[(epsilon q_z)+tp]=0. Hence

    (t+epsilon A_+/z) M_Phi p
      +(epsilon A_-exp(-2iz)/z) M_Phi p_-
      =-epsilon M_Phi[O_XL(|z|^-2)].

The response lower bound is at least c epsilon |A_-|/|z|; the right side is at most C epsilon/|z|^2. Thus |z| is bounded by C/(c inf|A_-|) for every such actual state within this fixed seed chart. No condition on the ratio t/epsilon or the phase chi was discarded. At t=1 the same chart has M_Phi p nonzero, so it contains no plane zero.

This excludes unbounded source-centre escape while keeping this particular near-seed geometry. It supplies neither an upper geometric correction cost nor a new nonlocal return range. Arbitrary finite auxiliary controls may cancel A_-; they are outside this zero-control calculation unless their actual amplitudes are small enough to preserve the displayed lower bound. Other geometries need a newly proved two-plane bound and forward constants. This cannot be the main result if it merely reconfirms the old local chart boundary; its purpose is to keep any large-centre mechanism tied to actual responses.

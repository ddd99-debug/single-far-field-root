# Source-variable versus target-holomorphic Laplacian at the actual kernel cut

AUTHOR_RESEARCH; coordinator calculation, not a new accepted theorem or a terminal constraint. All identities below are local on the interior of the negative-q cut, away from q=0; no unproved global pullback or endpoint extension is claimed.

Put q=(Y-v).(Y-v)=x+i y, with v real and Y complex, and Phi_pr(q)=exp(sigma i kappa sqrt_pr(q))/(4 pi sqrt_pr(q)). On x<0 the upper-minus-lower jump is

 J(x)=-i cosh(kappa sqrt(-x))/(2 pi sqrt(-x)),

independent of sigma. Distributional Wirtinger differentiation on this regular cut gives

 partial_q Phi_pr = (Phi_pr')_off - (i/2) J delta(y),
 partial_q^2 Phi_pr = (Phi_pr'')_off -(3i/4) J' delta(y) -(1/4) J delta'(y).

Consequently the TARGET-HOLOMORPHIC operator is

 (4q partial_q^2+6 partial_q+kappa^2)Phi_pr
   = -x J delta'(y) - i(3x J'+2J)delta(y).             (H)

The factor q delta'(y)=x delta'(y)-i delta(y) is retained. There is no endpoint assertion here.

This is NOT the source operator needed in real-shell Green integration. Write a=Re Y-v and b=Im Y. Then grad_v x=-2a, grad_v y=-2b, Delta_v x=6 and Delta_v y=0. Using the ordinary real-variable chain rule on distributions in a regular source chart yields

 (Delta_v+kappa^2)Phi_pr((Y-v)^2)
   =4|b|^2[J(x)delta'(y)+i J'(x)delta(y)].           (V)

For example, Phi_yy=-(Phi'')_off+iJ'delta(y)+Jdelta'(y), Phi_xy=i(Phi'')_off+J'delta(y); the mixed cut term is multiplied by 8a.b=4y and vanishes. This verifies (V) separately from (H). Both expressions are generally nonzero and have different coefficients.

When applying two-wall Green identities to the reset principal kernel, use (V), not (H), and retain the complete interior cut contribution against the SAME actual shell field e and all resulting interface traces. If one integrates over a real region intersecting the edge q=0 or pulls back to a critical wall/one-dimensional target curve, existence and endpoint terms still need proof; this local computation cannot silently supply them.

Thus a common per-target principal representation does not make the real-shell pairing a homogeneous Helmholtz test. This is an audit of a proposed calculation, not evidence that the actual fixed-label continuation fails or that T_QN holds.


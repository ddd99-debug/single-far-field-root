# Physical order law turns every finite twist zero into a regular-singular matching problem

New AUTHOR_RESEARCH extension, outside req1 and not yet submitted. This follows through the physical order law, rather than accepting the earlier scalar irregular examples as a final boundary.

At a twist zero of order ell, req1's formal physical argument forces delta to have order ell-1. Let x=s-s0, tau=x^ell t, t0!=0. For EVERY even degree j, define b_j=(j+1)delta-tau'/2. Then

 beta_j=b_j/(x^(ell-1)t)=lambda_j+x h_j,
 lambda_j=(j+1)[delta]_(ell-1)/[tau]_ell-ell/2,

is smooth. In particular b_j/tau has only a SIMPLE pole even when tau itself has a higher-order zero. The incompatible scalar example tau=x^3,delta(0)!=0 cannot be used to infer irregular behavior after actual physical compatibility has been imposed.

For the actual inhomogeneous equation tau A_j'-b_j A_j=F_j, smoothness first requires F_j to vanish through order ell-2. Conversely, if this divisibility holds, the exact gauge A_j=exp(H_j)B, H_j'=h_j, gives

 x B'-lambda_j B=G_j,
 G_j=exp(-H_j)F_j/(x^(ell-1)t),

with G_j smooth. The full smooth remainder integral proved for simple zeros now applies VERBATIM to this genuinely derived equation. Thus there is a unique smooth germ for noninteger/nonnegative lambda, and for lambda=m in N0 there is a smooth germ exactly when [G_j]_m=0, with one common complex free coefficient across both sides. Together with the divisibility of F_j, these conditions are necessary and sufficient for smooth local scalar matching at every FINITE-order zero under the stated physical geometry order law.

If all twist zeros on a closed contact curve have finite order, they form a finite set: each is isolated, and an infinite compact zero set would have a nonisolated zero. The finite affine interval-gluing criterion therefore applies at every degree exactly as in the simple-zero proof, now retaining the extra divisibility tests.

For the globally first amplitude A, F=0. A nonzero solution propagates across every finite zero by this regular-singular classification; its exponent must be a nonnegative integer, and it cannot be flat. Hence the same global n works at all zeros, with

 (n+1)[delta]_(ell_i-1)/[tau]_(ell_i)=m_i+ell_i/2.

The closed leading-amplitude criterion is still M=sum m_i even and integral h=0, using R=product[2sin(pi(s-s_i)/L)]^m_i and h=((n+1)delta-tau'/2)/tau-R'/R. This h is genuinely smooth after the local order cancellations. No principal value is introduced.

Flat twist zeros are NOT included in this reduction. Physical flatness of delta there is necessary, but a quotient of two flat functions need not have a regular pole or even controlled growth. The scalar flat examples remain relevant at that boundary. Further actual PDE information is required for complete flat-set matching; no all-route impossibility is inferred.

# Coordinator input, after the actual main-theorem acceptance gate

AUTHOR_RESEARCH only. Same single quartic probe; no additional model or geometry.

The proposed branch can be made explicit on the positive tail. Let

    b(z)=(1-z^2-epsilon*z^4)/(2 epsilon*z^4).

Its only zeros are +/-rho and +/-i*sigma, where
rho^2=(-1+sqrt(1+4epsilon))/(2epsilon) and
sigma^2=(1+sqrt(1+4epsilon))/(2epsilon). On Re z>rho it has no zero or pole and has a holomorphic logarithm. A fourth root can be selected so that for real z>rho,

    lambda(z)=exp(i*pi/4) [(1+1/(epsilon z^2)-1/(epsilon z^4))/2]^(1/4).

The initial fourth-order ramification is handled using the local wall equation's nonzero z derivative at (rho,0), not a nonexistent nonzero derivative in lambda. A local z(lambda) germ contains every sufficiently nearby point of the above chosen branch. The identity theorem then continues the two zero identities on Re z>rho.

There is a useful exact finite-angle budget on the entire positive ray:

    sup_(z>rho) |lambda(z)|^4 = 1/2 + 1/(8epsilon),
    attained at z=sqrt(2),
    ||omega(lambda(z))|| <= sqrt(1+2 sqrt(1/2+1/(8epsilon))).

This follows by maximizing (1+(t-t^2)/epsilon)/2 for t=1/z^2 in (0,rho^-2), which contains 1/2. At infinity lambda^4 tends to -1/2. The angular budget grows like epsilon^(-1/4) as epsilon decreases; there is no uniform epsilon-to-zero constant here. This concrete budget may sharpen the actual continuation test beyond simply renaming the failed condition.

For the complete scattered field S, keep g=-p on the whole physical boundary and h=partial_nu(U-p), not a free density. In normalized physical coordinates v=(y-c)/a, |v|<=1. For ||omega||<=M and |w|<=1/[8(M+1)],

    H^2=1-2w omega.v+w^2 v.v, H(0)=1,
    |H^2-1|<1/2,
    Psi=a(H-1)/w, |Psi|<=a(2M+1).

Thus both scaled Green kernels and their required source derivatives are bounded with the true source norms, at large |z| on that angular compact. Do not assert this real-source integral extends through the material. It identifies only the exterior complex germ; its relation to a hypothesized global product extension must use holomorphic identity.

If total H=P+S, then at a zero the normalized outgoing amplitude is -exp(iqa z(mu-1)) with the correct normalization q=ka (i.e. the exponent is i*q*z*(mu-1), not i*q*a*z). The two minus signs cancel in the product. Prefer writing the normalized exponent explicitly to avoid a scale typo. Both amplitudes are O(1/|z|), whereas their product at a common zero equals one.

Scope caution: failure of a single-valued product extension does not by itself locate a pole, prove failure on every real inward continuation region, or exclude continuation on a branched/angle-cut domain. The actual physical field exists. If a bounded-angle corollary is stated, pay the connected complex neighborhood and the return to the physical outgoing germ; a bound on the path alone does not prove a particular singular point.

# N22 standard Fourier audit — supplementary source accounting

2026-10-11 19:28UTC. This supplements the frozen accepted fact
d3f5f9ce49d040a2 without changing its bytes or external_refs and without
another submission. It is source/hypothesis accounting, not a new verdict.

## Precise standard statements and original location

[John K. Hunter, PDE notes, Appendix5.A](https://www.math.ucdavis.edu/~hunter/pdes/ch5A.pdf),
Definition5.59, printed p157; Theorems5.61--5.62, p158; §5.A.6 and
Theorem5.66, p160 (PDF pages3,4,6, counting from1).

In Hunter's convention F_H f=(2pi)^(-n) integral exp(-i xi.x)f(x)dx.
Theorem5.61 makes F_H a continuous bijection of the Schwartz space,
with inverse integral exp(i xi.x)F_H f(xi)dxi and the usual derivative
multipliers. Theorem5.62 gives its Schwartz Parseval identity.
Theorem5.66 extends the transform by Schwartz L2 approximation to a
bounded bijection on L2 and states
||f||_2^2=(2pi)^n||F_H f||_2^2. Thus in N22's UNNORMALIZED convention,
||hat f||_2^2=(2pi)^n||f||_2^2 and inversion has factor(2pi)^(-n).

The appendix explicitly summarizes results and refers elsewhere for
complete proofs. Main read these original statements and the density
construction through the web PDF reader, not the referenced full proof books.
A direct curl download failed with SSL_ERROR_SYSCALL, so no local complete
PDF is claimed. The original link above and exact printed/PDF locations
identify the passages; reading them does not assert reading all ten pages.

## Checks against the actual proof, independently stated here

N22 uses dimension n=2 on the complete compact slice. Its u=1_E f and
the piecewise derivatives to which the difference-quotient argument is
applied are compactly supported and square integrable: the actual trace is
smooth on the bounded slice closure and E has a smooth compact boundary.
They are also L1, so the integral transform agrees with the L2 extension.
Translation preserves L2; applying the displayed norm identity to
u(.+h)-u gives its Fourier multiplier exp(i xi.h)-1 with exactly the
same normalization. The proof's nonnegative difference integral may be
infinite; no finiteness assumption is used to rule out the endpoint.
The fractional difference identity and the rim jump test are derived
inside the accepted proof, rather than imported from this appendix.

For the proposed exponential-decay contradiction, the proof assumes a
positive exponentially weighted Fourier L2 norm. Cauchy--Schwarz then
makes hat u and every polynomial multiple integrable on any strictly
smaller exponential weight. Absolute Fourier inversion defines a
holomorphic extension there; its restriction is the original L2 function
by Fourier uniqueness. Compact support and continuation then contradict
nonzero u. No sharp directional exponential lower bound is imported.

The full verifier independently consulted a fractional-Sobolev source;
that is verifier activity and does not credit main/author with reading it.
This supplement does not assert that the entire proof uses no other
elementary integration theorem, nor replace its internal demonstrations.
Acceptance remains at the exact cap/rim method scope, not N/CB uniqueness.

# Scope tests for the analytic-lifting candidate

UNVERIFIED author reasoning. These tests concern mathematical inference,
not physical obstacle pairs. They introduce no new admissible resonance
parameters or arithmetic examples and require no computation.

## 1. Positive measure cannot be replaced by one angle in the full formal class

Assume the printed hypotheses of fact c3b12ad171482057 and, additionally,
that its set A_n of admissible leading degrees is infinite. This infinitude
is not proved or instantiated here. Write V^(q,+), V^(q,-) for the two
accepted normalized formal seeds at each q in A_n.

The PDE and both walls are invariant under theta -> -theta, because the
only varying wall coefficient is epsilon cos(r theta). The reflected
positive seed has leading exp(-i mu(q)theta)H_q and the negative support
cone. The accepted uniqueness in that cone implies

 V^(q,-)(theta,X,Y)=V^(q,+)(-theta,X,Y).

Define the coefficientwise formal sum

 W=sum_(q in A_n) exp(q^2)(V^(q,+)-V^(q,-)).

The accepted complete classification ensures both original formal walls
and every PDE coefficient hold. Each homogeneous coefficient is odd in
theta and hence W_d(0,X,Y)=0 for every d. At theta=0 both pure series and
the complete transverse series converge as the zero series.

Nevertheless W has no full-circle analytic germ. At degree q, its Fourier
coefficient at +mu(q) is exactly exp(q^2)H_q: lower seeds do not reach
that frequency by the strict-cone gap, and higher seeds have not started.
The pure z^q coefficient therefore has Fourier coefficient exp(q^2)/(2i).
Any full-circle holomorphic germ would bound it by C R^(-q) for some
positive C,R, by Cauchy and the real-circle Fourier integral. This is
impossible along q tending to infinity. Thus one-angle convergence does
not replace the positive-measure hypothesis. No divergence of a single
normalized seed is inferred.

## 2. Bandwidth alone gives no uniform short-arc L2 lower bound

For N>=1 the trigonometric polynomial p_N(theta)=(1+exp(i theta))^N
has degree N. Choose a fixed arc J at positive distance from theta=0
modulo2pi. Then |p_N(theta)|<=2^N c^N on J for a fixed c<1. On a
fixed neighborhood of zero, after reducing its length, |p_N|>=2^N a^N
for a fixed a with c<a<1. Consequently

 ||p_N||_(L2(J))/||p_N||_(L2(T))<=C(c/a)^N ->0.

For arbitrarily large q, take N=floor(beta q), beta=sqrt(b)>0. Then
these polynomials satisfy the degree-linear frequency bound used in the
lifting proof, but their L2 observation ratio degenerates. Their
multiplication by z^q gives admissible PURE DATA for the synthesis map,
not necessarily data in BOTH wall kernels. Thus this tests only an
inference from bandwidth and analytic synthesis alone; it is not a
counterexample to a possible stronger property of the actual two-wall
kernel. The exponential interpolation loss in the candidate is therefore
structural for its presently used information.

## 3. Why the current formal bound does not pay the arc hypothesis

The accepted estimate [C_tau(n+1)^2]^s s! is an upper bound. Its
factorial can neither supply an exponential estimate (7) in the new
candidate nor prove an actual coefficient lower bound. Summing repeated
raw I_d bounds loses the second integration denominator; the new Goursat
map repairs that loss for prescribed pure data, but does not estimate the
pure data selected by all wall constraints. The first-row derivative-free
formula likewise controls one step, not growing-order coupled rows.

The precise remaining task is therefore an exponential bound or a
noncancellation lower bound for the ACTUAL pure data of normalized seeds
(or a usable quantitative constraint on the analytic wall kernel).
Neither arbitrary-input projected inversion nor an unproved CK assertion
can replace that task. Fact f86e3c9327b099ee now verifies the former method
failure. This file introduces no new fact-graph premise.

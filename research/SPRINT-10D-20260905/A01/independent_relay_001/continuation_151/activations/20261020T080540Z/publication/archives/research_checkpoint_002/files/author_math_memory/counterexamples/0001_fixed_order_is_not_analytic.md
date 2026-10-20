# Exact hostile test for the finite-order-to-analytic implication

Skill used: workspace-local construct-counterexamples.
Status: the WEAKER implication below is refuted. This is not a same-data D/K counterexample.

## Claim being tested

A holomorphic Helmholtz solution on one side of a smooth characteristic
front, with every derivative having a finite smooth one-sided limit at
that front, must have a holomorphic germ across it.

## Construction and proof

For Re w>0 let

    F(w)=sum_{n>=1} exp(-sqrt(n)) exp(-n w).

For every integer m>=0, sum n^m exp(-sqrt(n)) is finite, as follows by
comparison with the integral after x=t^2. Thus the series and every
derivative converge uniformly on Re w>=0. They give C-infinity
one-sided boundary values. In the open half-plane F is holomorphic.

At w=0,

    |F^(m)(0)| = sum n^m exp(-sqrt(n))
                 >= m^(2m) exp(-m),    m>=1,

by the term n=m^2. For any fixed M,A>0 the ratio of this lower bound to
M A^m m! is at least M^(-1)(m/(e A))^m, using m!<=m^m.
It diverges. Therefore no holomorphic extension near w=0 exists:
such an extension would give the contradicted Cauchy estimate.

For the ORIGINAL positive kappa, define

    V(z)=exp(i kappa z_2) F(z_3-i z_1).

The vector (-i,0,1) is null and orthogonal to e_2. Direct differentiation
therefore gives (Delta+kappa^2)V=0. The domain is
Re(z_3-i z_1)>0, with a smooth characteristic boundary. At every point
z0=(-i a,0,a), a>0, this is a nonreal interface and V has the same
nonextendible one-sided germ.

## Scope and impact

This exactly defeats promotion of finite-order Helmholtz regularity to
positive analytic radius. It does NOT have the fixed D/K geometry,
original plane/radiation input, actual density compatibility or paid Q
zero germ. It therefore cannot refute the desired physical continuation.
It tells us which additional physical hypothesis must do work: an
argument must actually use that hypothesis to exclude the displayed
derivative growth, rather than merely repeat finite-order estimates.

Reproduction uses only differentiation of a uniformly convergent series
and the displayed one-term lower bound. No external result is imported.

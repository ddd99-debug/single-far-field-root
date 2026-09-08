# A positive test for smooth parameter dependence

This auxiliary example separates divergence of a formal parameter series from nonexistence of actual smooth-parameter solutions. It does not provide the inverse needed for the physical annular problem.

# proposition prop:entire-smooth-resolvent-with-divergent-jets

## statement

For real t and complex z, the formula

\[
 y(t,z)=\int_0^\infty e^{-s}e^{-(z-ts)^2}\,ds
\]

defines a smooth real-parameter curve with values in the Fréchet space of entire functions. It solves exactly

\[
 y+t\partial_z y=e^{-z^2},\qquad y(0,z)=e^{-z^2}.
\]

Its unique formal Taylor series at t=0 has entire coefficients but diverges at z=0. Thus even entire angular solutions with smooth parameter dependence can exist when their unique formal parameter expansion diverges.

## proof

For |z|<=R and real t, write z=x+iq. Then

\[
 |e^{-(z-ts)^2}|=e^{-(x-ts)^2+q^2}\leq e^{R^2}.
\]

This gives an integrable majorant independent of t on every complex compact set. Each fixed t derivative is s^j times a polynomial in z-ts multiplied by the same Gaussian. For bounded q, a polynomial times e^{-(x-ts)^2} is uniformly bounded over real x-ts. Thus its absolute value is at most C_(j,R)s^j e^{-s}, uniformly for all real t. The same reasoning permits any fixed number of z derivatives. Differentiation under the integral is therefore justified in every compact-holomorphic seminorm, giving an entire-valued smooth curve.

With f(z)=e^{-z^2}, one has d_s f(z-ts)=-t f'(z-ts). Integration by parts yields

\[
 y+t y_z=\int_0^\infty e^{-s}(f(z-ts)-\partial_s f(z-ts))\,ds=f(z).
\]

The term at infinity is zero by the same Gaussian bound. Formal recursion gives the Taylor coefficient $y_n=(-1)^n f^{(n)}$. At z=0, the even coefficients are

\[
 y_{2m}(0)=(-1)^m\frac{(2m)!}{m!}.
\]

Their $2m$th roots are unbounded: $(2m)!/m!$ is the product of m integers each at least m+1, so its root is at least sqrt(m+1). Hence the parameter series at zero has radius zero, while the exact real-parameter curve constructed above exists.

The equation is linear in y, with a parameter multiplying an unbounded spatial derivative; at t=0 its linearization is the identity. Its inverse is supplied here by a specific real transport integral preserving Gaussian bounds. The original scattering problem currently has no corresponding positive integral or graph-transform estimate. That missing structure is the point of the example.

# Current next direction

The three generic nonlinear implications have been refuted: full composition does not automatically cure divergence; a flat residual need not be removable; finite-dimensional branch radii may tend to zero. The positive resolvent example shows why it would still be premature to infer physical nonexistence from divergent jets alone. The next mathematical obligation is a concrete nearby-state inverse on controlled finite complex angular domains, or an actual physical obstruction to such an inverse. No general Fréchet implicit theorem is assumed.

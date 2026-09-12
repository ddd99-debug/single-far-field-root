# Lemma: the second Dirichlet eigenvalue of B4 is greater than one

## Statement
For the open radius-four ball in R3, lambda2(B4)>1, with Dirichlet eigenvalues counted with multiplicity. In contrast lambda1(B4)=pi²/16<1. A radius-four reference therefore cannot be treated by the radius-three first-eigenvalue argument.

## Proof
Write a real H_0^1 function v as its spherical mean v0(r) plus vperp(r,omega), whose spherical mean is zero at almost every r. These summands are orthogonal both in L² and in the Dirichlet form. For smooth compactly supported v, put w=r v. Integration by parts gives

 integral_0^4 r²|v_r|² dr=integral_0^4 |w_r|² dr,

because the boundary correction -[w²/r]_0^4 vanishes. The identity extends by H_0^1 density. The angular contribution is integral_0^4 r^-2 integral_S2 |grad_S2 w|² dr.

The sphere inequality for a mean-zero function f is integral_S2 |grad f|²>=2 integral_S2 f². Here is its usual spectral justification with the relevant constant explicit. Restrictions of homogeneous harmonic polynomials of degree l have spherical eigenvalue l(l+1), by applying the polar-coordinate Laplacian to r^l Y(omega). Polynomial restrictions decompose into their harmonic homogeneous restrictions by successively subtracting multiples of |x|² times lower-degree polynomials. They are dense in continuous functions on the sphere, hence in L²; orthogonality of different eigenvalues follows by integration by parts. Expansion and density give the claimed inequality, since the first nonconstant degree is l1 with eigenvalue2. This also supplies its H^1 extension.

Define g(r)=r j1(r)=sin(r)/r-cos(r). It satisfies -g''+2g/r²=g and is positive on (0,4]. Indeed h(r)=r g(r)=sin r-r cos r has h(0)=0 and h'=r sin r. It increases on (0,pi), and decreases on [pi,4]. The elementary bounds 3<pi<4 imply pi<4<4pi/3; therefore cos4<-1/2 and sin4>=-1, so h4>1. This proves the positivity everywhere claimed. Near zero g=r²/3+O(r4).

For smooth mean-zero vperp, w=r vperp=O(r²) at zero. The elementary ground-state identity, obtained by expanding the right side and integrating its cross term, is

 integral_0^4 (|w'|²+(2/r²-1)|w|²)dr
 =integral_0^4 g² |(w/g)'|² dr.                                      (A)

The boundary correction [g' w²/g]_0^4 vanishes: w is zero near4, and at0 it is O(r²) while g'/g=2/r+O(r). Integrate this identity in omega and use the sphere inequality. It follows that

 integral_B4 (|grad vperp|²-|vperp|²)>=0.

The inequality is strict unless vperp=0. To justify both the inequality and this equality assertion for general H_0^1 functions, approximate by smooth compactly supported functions and subtract their spherical means. The left form converges; on each closed radial interval contained in (0,4), multiplication and division by the positive smooth g are bounded H^1 operations. Lower semicontinuity applied to (A) yields the corresponding nonnegative integral bound for the limit. If the left form is zero, partial_r(w/g)=0 on every such interval, hence w(r,omega)=C(omega)g(r). The H_0^1 trace at r4, together with g4>0, makes C=0. This argument keeps the nonnegative angular remainder and cannot lose a nonzero equality vector at zero. The radial mean has been removed throughout.

Let phi(r)=sin(pi r/4)/r, with its removable value at0. Suppose v is L²-orthogonal to phi. Then w0=r v0 is orthogonal in L²(0,4) to sin(pi r/4), belongs to H_0^1(0,4), and satisfies the second one-dimensional Dirichlet inequality

 integral_0^4 |w0'|² >=(pi/2)² integral_0^4 |w0|².

For completeness, extend w0 oddly to (-4,4), use its Fourier sine expansion, and apply Parseval to the function and its weak derivative. Orthogonality removes the n1 coefficient, leaving n>=2 and (n pi/4)²>1. Approximation gives the assertion in H_0^1. Consequently every nonzero v orthogonal to phi has Rayleigh quotient STRICTLY greater than1, by combining this strict mean-sector inequality with (A) in the mean-zero sector.

If lambda2(B4)<=1, the span of the first two Dirichlet eigenfunctions is two-dimensional and has Rayleigh quotient at most1 on every vector. It contains a nonzero vector orthogonal to phi, contradicting the previous paragraph. The Dirichlet form has compact resolvent, since bounded-domain H_0^1 embeds compactly into L², so these first two eigenfunctions exist. This proves lambda2>1. The first-eigenvalue identity follows from the same radial identity and the first one-dimensional sine inequality, with nonnegative angular energy, and equality for phi. No numerical Bessel-zero approximation is being used.

## Use and limitation
The two-real-field mismatch space in the general criterion has exactly the dimension required by this inequality. The result does not assert that k² is below the first eigenvalue of every possible mismatch. It controls all arbitrary competitors after zero-free exterior has forced actual inclusion.
